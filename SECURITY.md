# Security

## Reporting a vulnerability

Report privately through GitHub: **[Security → Report a vulnerability](https://github.com/volkanncicek/volkancicek.com/security/advisories/new)**. Please do not open a public issue for a security problem.

This is a one-person site. Expect an acknowledgement within a week, and a fix deployed to volkancicek.com once the problem is confirmed. The advisory is published with the fix; if nothing has shipped 90 days after your report, you are free to disclose it yourself.

## Scope

The site is static: no login, no forms and no server-side code. What is in scope is the pages it serves, the response headers in `content/extra/_headers`, the third-party scripts the pages load, and the build and its dependencies. Cloudflare, which hosts the site, takes reports about its own platform.
