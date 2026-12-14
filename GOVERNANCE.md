# Governance

DocChrono is maintainer-led. The [current maintainer](MAINTAINERS.md) makes
release, repository access, and design decisions and records decisions with
consequences for users in the relevant issue, pull request, or
[architecture decision record](docs/adr/).

## Review and decisions

1. Report a reproducible problem or propose a specific change in an issue.
   Use the [private channels](MAINTAINERS.md) for security or conduct reports.
2. Discuss changes to case schemas, identity, security, licensing, or public
   APIs before implementation. Record expected behavior, alternatives,
   compatibility implications, and tests.
3. Open a focused pull request with evidence from relevant tests. The
   maintainer reviews behavior, provenance, compatibility, and passing checks
   before merging. The maintainer resolves disagreements after considering
   feedback and records the reason for the decision.

The maintainer aims to triage the queue weekly, subject to availability.
Triage can identify a next step or reviewer before the change is ready for
approval. If you step away from an assignment, leave a comment with any
remaining work so someone else can pick it up. Reports can stay open while
they await a reviewer or implementer.

## Roles and handoff

Contributors who repeatedly provide accurate reproductions or reviews can
volunteer for a defined review area. The maintainer can invite a reviewer
who shows sustained judgment and interest to take on maintenance. Record
the role and area in [MAINTAINERS.md](MAINTAINERS.md) after the person agrees.

If a maintainer steps down or becomes unavailable, a repository administrator
can appoint a willing successor. Record the new responsibilities and
reporting contacts, transfer release and repository access, and remove access
the outgoing maintainer no longer needs.
