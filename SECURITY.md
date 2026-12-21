# Reporting a security concern

Use [GitHub private vulnerability reporting](https://github.com/lakshitpareek0/Federated-IDS/security/advisories/new). If unavailable, request a private channel in a public issue **without technical details**. Wait for a private reply before sharing sensitive information. Never send credentials, real traces, database dumps or executable checkpoints.

Include the revision, affected component, impact, environment and a minimal synthetic reproduction. Maintainers should acknowledge privately, confirm scope using isolated fixtures, rotate exposed credentials immediately, test a fix and coordinate a disclosure date with the reporter. Publish affected versions and remediation after the fix. No response SLA or supported stable release exists yet.

## Operating boundaries

Use loopback with synthetic traffic. The dashboard shares one database across callers. A bearer secret grants full access. A remote installation needs TLS, a gateway that controls HTTP and WebSocket access, per-user authorization, quotas and storage cleanup. Never expose Vite, trust arbitrary forwarded headers or embed a bearer key in browser code. A proxy terminating on loopback must use key mode.

Only use artifacts from a trusted revision. Compare digests with a separately trusted source before starting. The manifest detects local drift and cannot establish authorship. Keep the scaler and checkpoint directories inaccessible to uploaders. Input limits apply to stored upload bytes. Enforce request and decompression limits upstream. Uploaded files, features and exports may contain sensitive data.

The legacy database and log were untracked on main. Earlier Git history and branches may still include them. Review any historical exposure privately. Do not attach these files to issues or images.
