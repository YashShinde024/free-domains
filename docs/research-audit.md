# Research audit — 2026-12-06

This audit summarises public information reviewed on 2026-12-06. It is a research snapshot, not a promise that a provider will accept a new application. No test account was created and no test subdomain was registered.

## How to interpret this audit

- **Registration route documented** means the official website or repository explains how an applicant can apply.
- **Live claim interface** means a public claim/check page is presented, not that a completed claim was submitted.
- **Active** is an editorial status based on published information and a visible application path.
- **Technical PASS** (from the automated checker) only means selected endpoints and DNS checks respond. It does not verify account creation, name availability, approval, successful DNS activation, or permanence.
- A maintainer announcement that a service is unavailable is stronger evidence than a failed automated HTTP probe.

## Provider findings

| Provider | Current research finding | Practical note |
|---|---|---|
| [is-a.dev](https://is-a.dev/) · [is-a-dev/register](https://github.com/is-a-dev/register) | Active public registration repository; GitHub PR workflow and current documentation. | Strong option for eligible developer websites. Read current terms. |
| [is-a.bot](https://is-a.bot/) · [free-domains/is-a.bot](https://github.com/free-domains/is-a.bot) | Public website and registration repository document a PR-based flow. | Check host compatibility and current rules. |
| [is-a-good.dev](https://is-a-good.dev/) · [register](https://github.com/is-a-good-dev/register) | Public site, docs and actively maintained registration repository. | Restricted to personal websites/portfolios/blogs; commercial/public projects are excluded by its rules. |
| [thedev.id](https://thedev.id/) · [upsetdev/thedev.id](https://github.com/upsetdev/thedev.id) | Registration repository moved from the older owner to upsetdev. Website points to the current identity project. | Use the moved repository, not a stale link to the prior owner. |
| [JS.ORG](https://js.org/) · [js-org/js.org](https://github.com/js-org/js.org) | Official website and repository are active. | Intended for JavaScript-related projects; not a generic domain for every personal page. |
| [js.cool](https://js.cool/) · [willin/domain](https://github.com/willin/domain) | Older repository points to the newer Willin domain application; current portal is available. | Approval-based. README describes project-completion and site-content expectations. |
| [Intent](https://int.yt/) · [intentfreedomain/FreeDomain](https://github.com/intentfreedomain/FreeDomain) | Public website, terms and dashboard are documented. | The README and terms differ in their suffix descriptions. Key Zones require an IFP Key according to published terms; verify the suffix in the dashboard. |
| [Open Domains](https://open-domains.com/) · [old registry](https://github.com/open-domains/register) | The old GitHub registry is archived and directs users to the new platform. | Registration has moved to open-domains.com; do not direct new applicants to the archived repo. |
| [cluster.ws / wip.la](https://github.com/Olivr/free-domain) | The maintainer README explicitly says the service is currently not working due to Cloudflare DNS record limits. | Do not list as accepting registrations unless the maintainer posts a clear reopening notice. |
| [runs-on.dev](https://runs-on.dev/) · [zordhalo/runs-on.dev](https://github.com/zordhalo/runs-on.dev) | Full self-service developer registry with GitHub sign-in, public JSON records and automated DNS deployment described in its docs. | Useful model for transparent claiming and registry architecture. One account limit and policy apply; no test claim performed. |
| [runs-at.dev](https://runs-at.dev/) · [preetmendpara/runs-at.dev](https://github.com/preetmendpara/runs-at.dev) | Separate operator with a live claim interface and repository describing a similar registry model. | Repository identifies the runs-on.dev code lineage and AGPL-3.0 licensing; comply with license and notices before reuse. |
| [is-a.ceo](https://is-a.ceo/) · [HisokaLabs/open-subdomains](https://github.com/HisokaLabs/open-subdomains) | Registry repository, public name checker and DNS status page are documented. | Good model for public status and automated publishing. PR rules still apply; no test claim performed. |
| [OpenRepos](https://openrepos.org/) · [openrepos-org/register](https://github.com/openrepos-org/register) | One JSON registry covers seven OpenRepos / Sourcepage namespaces; CI checks repository ownership, license, naming, target and README badge. | Open-source projects only; one namespace per project and target restrictions. |
| [The Domains Project](https://getyourfree.space/) · [domainsproject/register](https://github.com/domainsproject/register) | PR-based JSON registry under owns.it.com with hosting guides. | Wildcard requests require justification; manual review. |
| [rweb.site](https://rweb.site/) · [katorlys/rweb.site](https://github.com/katorlys/rweb.site) | CNAME-based PR registry with records stored in records.json. | README says CNAME-only. Domain ownership/renewal remains the operator's responsibility. |
| [foo.ng](https://foo.ng/) · [Pokymon/foo.ng](https://github.com/Pokymon/foo.ng) | Public repository describes subdomains for web projects and services. | A or CNAME only. README says Vercel needs TXT, Netlify and Cloudflare Workers are unsupported, while Cloudflare Pages is supported. |
| [part-of.my.id](https://part-of.my.id/) · [partofmyid/register](https://github.com/partofmyid/register) | Website and registry publish quickstart, JSON record references and terms. | README says Vercel, Netlify and other providers requiring PSL support are unsupported. |
| [til.my.id](https://github.com/til-my-id/register) | Public PR-based registry with a per-subdomain JSON record and Gcore DNS. | Supports A, AAAA, CNAME, NS, MX and TXT. CI passing does not guarantee approval. |
| [DNSHE Free Domains](https://www.dnshe.com/) · [dnshe/DNSHE-FreeDomains](https://github.com/dnshe/DNSHE-FreeDomains) | Public signup, dashboard, DNS and API documentation are presented. | Published guide says one-year default term and free renewal during the 180-day pre-expiry window. Check exact suffix availability in dashboard. |
| [DigitalPlat FreeDomain](https://domain.digitalplat.org/) · [DigitalPlatDev/FreeDomain](https://github.com/DigitalPlatDev/FreeDomain) | Public guide and dashboard are available. Actual application source is separated into [Domain-OSS](https://github.com/DigitalPlatDev/Domain-OSS). | Provider-managed delegated namespaces, not independent ICANN TLDs. Dashboard and signup were not exercised. |
| [DEVS.LI](https://devs.li/) | Website publishes a name checker, claim/sign-in links, DNS guidance and says the service is free without renewal fees. | These are provider claims. A completed claim was not tested; no public registration repository was confirmed in this review. |
| [is-a.software](https://github.com/is-a-software/is-a-software) | Public repository describes a Java/Spring Boot backend and Next.js frontend for a domain service. | A working public signup/claim portal was not confirmed. Keep as a candidate, not a verified open provider. |

## Additional candidate repositories

These may be useful to investigate, but should not automatically be promoted to the main provider list:

- [dnshe/DNSHE-FreeDomains](https://github.com/dnshe/DNSHE-FreeDomains) — account-based provider information and API docs.
- [DigitalPlatDev/Domain-OSS](https://github.com/DigitalPlatDev/Domain-OSS) — self-hostable domain/DNS management application; a management platform, not itself proof of free namespaces.
- [is-a-software/is-a-software](https://github.com/is-a-software/is-a-software) — full-stack domain-registration application code; public hosted availability was not confirmed.

## Directory and discovery repositories

These projects are useful for discovering names. They are **not themselves providers**, and their status labels must be independently checked against each provider's official pages.

| Repository | What it contributes | Caution |
|---|---|---|
| [harys722/free-domains](https://github.com/harys722/free-domains) | Large directory; README claims 105 services and has manual availability labels. | Treat as discovery, not authoritative uptime or signup status. |
| [nurmantg/awesome-free-subdomains](https://github.com/nurmantg/awesome-free-subdomains) | Developer namespaces, Dynamic DNS and hosting subdomains in separate sections. | Verify provider claims and current terms independently. |
| [lukemccrea/FreeSubdomains](https://github.com/lukemccrea/FreeSubdomains) | Curated list of free subdomain providers. | Some entries are old; manually check live registration. |
| [alperugurca/freedomains](https://github.com/alperugurca/freedomains) | Broader list mixing free subdomains, hosted addresses and DDNS. | Preserve category distinctions. |
| [wdhdev/free-for-life](https://github.com/wdhdev/free-for-life) | Large multi-category free services directory with a Domains section. | Not focused only on subdomains. |
| [WebSnifferHQ/subdomain-providers](https://github.com/WebSnifferHQ/subdomain-providers) | Mix of developer namespaces, Dynamic DNS and hosting-provided addresses. | Contains incomplete and historical entries; do not bulk-import. |
| [abint7/free-domains](https://github.com/abint7/free-domains) | Original compact, hand-maintained directory that inspired this project. | Manual checkmarks can become stale; cluster.ws / wip.la is a concrete example. |

## Architecture patterns worth learning from

1. **Transparent registry:** runs-on.dev stores each claim as a public JSON record and uses CI to publish DNS.
2. **Anti-squatting checks:** OpenRepos checks repository ownership, license, naming, allowed targets and README badge.
3. **DNS validation and status:** is-a.ceo publishes a checker and DNS status surface alongside its registry.
4. **Simple PR workflow:** rweb.site, foo.ng, til.my.id and the is-a.dev family show how maintainers can review contributions before changing DNS.
5. **Self-hosted control plane:** DigitalPlat Domain-OSS demonstrates a more complete user/admin DNS management application.

These are architectural references, not permission to copy source code. Check each repository's license and preserve notices before reusing implementation code.

## Recommended scope for this directory

Keep four classes distinct:

1. **Free delegated namespaces / subdomain registries** — e.g. is-a.dev, runs-on.dev, OpenRepos.
2. **Free domain dashboards** — e.g. DNSHE and DigitalPlat, with renewal/eligibility conditions disclosed.
3. **Hosting-generated addresses** — e.g. github.io, vercel.app and pages.dev. These are attached to hosting platforms, not interchangeable with provider-owned delegated namespaces.
4. **Dynamic DNS** — e.g. DuckDNS and Dynu. These serve a different purpose, often mapping a hostname to changing IP addresses.

For each entry, keep the homepage, real registration URL, namespace, record support, use restrictions, renewal conditions, evidence links, last human review and confidence. Automated checks can establish reachability; only provider confirmation or a completed, legitimate user registration can establish that new registration is currently being accepted.
