# Security Policy

## Reporting a vulnerability

Please **do not** open a public GitHub issue for security-sensitive reports.

1. Contact the maintainers privately (GitHub Security Advisories on this repository are preferred when enabled).
2. Include: affected commit/tag, reproduction steps, impact assessment, and any suggested patch.

## Non-goals

ggwave transmits data over an acoustic channel that is **eavesdroppable in-room**. Confidentiality requires end-to-end encryption of payloads; that is an application concern, not a PHY guarantee.
