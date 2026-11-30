# Security Policy

## Supported versions

This fork tracks upstream `ggerganov/ggwave`. Security fixes should preferably land upstream first; this fork will cherry-pick when practical.

## Reporting a vulnerability

Please **do not** open a public GitHub issue for security-sensitive reports.

1. Prefer reporting to the **upstream** maintainers via their preferred private channel if one is published.
2. For issues unique to this fork's changes, email the fork operator: `corey@slidphilabs.com` with subject `ggwave fork security`.
3. Include: affected commit/tag, reproduction steps, impact assessment, and any suggested patch.

We will acknowledge receipt within a reasonable time and coordinate disclosure.

## Non-goals

ggwave transmits data over an acoustic channel that is **eavesdroppable in-room**. Confidentiality requires end-to-end encryption of payloads; that is an application concern, not a PHY guarantee.
