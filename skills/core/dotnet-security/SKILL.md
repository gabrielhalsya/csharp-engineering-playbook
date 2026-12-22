---
name: dotnet-security
description: Apply security controls to .NET APIs, Blazor, MAUI and Hybrid apps.
---
# .NET Security

## Trust boundaries
Treat all client input, route/query values, local storage, deep links, imported files, API payloads and external service responses as untrusted. UI validation improves usability; server-side validation and authorization enforce security.

## Authentication and authorization
- Authenticate identity using supported platform/provider mechanisms; do not invent a custom password or token scheme.
- Authorize every protected operation on the server, not only by hiding UI controls.
- Enforce tenant/user ownership in data queries and mutation paths.
- Use least privilege and explicit policies/roles/claims.
- For cookies, review SameSite, Secure, HttpOnly, antiforgery and CSRF exposure based on hosting model.
- For bearer tokens, validate issuer, audience, signature, expiry and scopes; do not store tokens in browser local storage by default.

## Secrets and storage
- Never commit secrets or embed server credentials in MAUI/Blazor client binaries.
- Use development secret stores locally and managed secret configuration in deployment.
- MAUI SecureStorage protects data according to platform capabilities; it is not a server-side secret vault and can be affected by backup/restore/device behavior.
- Avoid storing long-lived refresh tokens unless the platform's supported secure authentication flow requires it.

## Input and output
- Validate length, range, format and business invariants server-side.
- Parameterize SQL. Allowlist dynamic identifiers and sort expressions.
- Encode output and avoid rendering untrusted HTML. If HTML rendering is required, sanitize with a maintained sanitizer.
- Limit upload size/type, validate file content, generate server-side filenames and store outside executable web roots where possible.
- Apply rate limits and abuse controls to sensitive endpoints.

## Logging and privacy
Never log passwords, access/refresh tokens, API keys, session IDs, full payment details or unnecessary personal data. Redact identifiers where possible. Avoid logging request bodies by default.

## MAUI and Hybrid specifics
- Client apps are inspectable and can be modified; never trust a client-side permission check.
- Use platform permission APIs and request permissions just in time with an explanation.
- Validate deep links and navigation parameters; do not let them bypass authorization.
- Treat WebView content, JavaScript bridges and local files as security boundaries. Restrict navigation/origins and expose only minimal native functionality to JS.
