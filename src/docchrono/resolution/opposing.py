from __future__ import annotations

from collections import defaultdict
from itertools import product

from docchrono.domain import Claim, Mention, Modality, Polarity, ReviewItem
from docchrono.domain.ids import stable_id
from docchrono.errors import ResourceLimitError


def overlap(left: Claim, right: Claim) -> bool:
    if not left.temporal or not right.temporal:
        return True
    return any(
        a.resolved
        and b.resolved
        and a.start
        and b.start
        and a.start <= (b.end or b.start)
        and b.start <= (a.end or a.start)
        for a, b in product(left.temporal, right.temporal)
    )


def opposing_items(
    claims: tuple[Claim, ...],
    mentions: tuple[Mention, ...],
    *,
    limit: int,
    separate: set[frozenset[str]] | None = None,
) -> tuple[ReviewItem, ...]:
    """Propose a comparison only for matching roles, scope and asserted accounts."""
    observations = {m.id: m for m in mentions if m.accepted}
    groups: dict[tuple[str, ...], dict[Polarity, list[Claim]]] = defaultdict(
        lambda: defaultdict(list)
    )
    for claim in claims:
        if (
            not claim.accepted
            or claim.modality != Modality.ASSERTED
            or claim.polarity == Polarity.UNKNOWN
        ):
            continue
        roles: list[str] = []
        for p in claim.participants:
            if p.role == "description":
                continue
            mention = observations.get(p.mention_id or "")
            if mention:
                roles.append(
                    stable_id(
                        "role",
                        p.role,
                        mention.entity_type,
                        mention.normalized_text,
                        mention.issuer,
                        mention.identity_attributes,
                    )
                )
            elif p.literal:
                roles.append(stable_id("role", p.role, p.literal.casefold()))
            else:
                break
        else:
            if len(roles) >= 2:
                groups[(claim.kind, claim.predicate, *sorted(roles))][claim.polarity].append(claim)

    result: list[ReviewItem] = []
    for group in groups.values():
        yes, no = group[Polarity.AFFIRMED], group[Polarity.NEGATED]
        limit -= len(yes) * len(no)
        if limit < 0:
            raise ResourceLimitError("opposing-claim candidate budget exceeded")
        for left, right in product(yes, no):
            if not overlap(left, right):
                continue
            if separate and any(
                a.mention_id
                and b.mention_id
                and frozenset((a.mention_id, b.mention_id)) in separate
                for a, b in product(left.participants, right.participants)
            ):
                continue
            time = (
                "overlapping time"
                if left.temporal and right.temporal
                else "time not fully specified"
            )
            result.append(
                ReviewItem(
                    id=stable_id("review", "opposing", left.id, right.id),
                    kind="opposing_claims",
                    target_ids=(left.id, right.id),
                    reason=(
                        f"{left.predicate} has matching participant roles and {time}. "
                        "One account affirms and one denies. Check identity and event scope."
                    ),
                    evidence_span_ids=tuple(
                        dict.fromkeys((*left.evidence_span_ids, *right.evidence_span_ids))
                    ),
                )
            )
    return tuple(sorted(result, key=lambda item: item.id))
