# Contributing

We welcome corrections and new free-domain providers. Please keep the directory factual and evidence-based.

## Add or update a provider

1. Edit `data/providers.json`.
2. Include the provider's official homepage and the actual registration URL (not just a marketing page).
3. Include the current eligibility rules, fees (if any), registration method, zones, and meaningful limitations.
4. Add public evidence URLs. Prefer the provider's own documentation, terms, registration repository, or official status page.
5. Set `reviewed_at` to the date you checked the information (`YYYY-MM-DD`).
6. Run `python -m unittest discover -s tests -v`.

## Status rules

- **Active**: official information and a registration path are currently documented.
- **Active — restricted**: the service is active, but eligibility, namespace, record-type, or use-case restrictions matter.
- **Migration**: the provider is changing its registration process or the new path still needs a manual check.
- **Unavailable**: use only when the provider itself has announced that registrations/service are unavailable, or when strong evidence supports that conclusion.
- **Unverified**: evidence is inconclusive. Do not label a provider dead merely because a monitoring request failed.

Automated checks are technical reachability checks. They do not verify that a requested name is free, that an account can be created, that a pull request will be accepted, or that DNS will be configured correctly.

## No unsupported claims

Do not promise that a domain is permanent, guaranteed free forever, safe for commercial use, or available to every applicant unless the provider's current official rules clearly say so. A subdomain is not ownership of the parent domain.
