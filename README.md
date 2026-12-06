# Free Domains Directory

A community-maintained index of free domains and subdomains for developers, students, personal sites, and open-source projects — with a transparent provider audit and automated technical checks.

> This is a **directory**, not a registrar. We do not own these namespaces, approve registrations, provide DNS hosting, or guarantee that a requested name will be available. Most offers below are **subdomains**, not independently registered top-level domains.

## Developer subdomain registries

| Provider | Namespace(s) | Registration | Notes / restrictions |
|---|---|---|---|
| [is-a.dev](https://is-a.dev/) | `*.is-a.dev` | [GitHub PR](https://github.com/is-a-dev/register) | Developer sites/projects; reviewed applications. |
| [is-a.bot](https://is-a.bot/) | `*.is-a.bot` | [GitHub PR](https://github.com/free-domains/is-a.bot) | Bot/developer namespace; check current host support. |
| [is-a-good.dev](https://is-a-good.dev/) | `*.is-a-good.dev` | [GitHub PR](https://github.com/is-a-good-dev/register) | Personal-use only; no commercial/public projects. |
| [thedev.id](https://thedev.id/) | `*.thedev.id` | [Moved repo](https://github.com/upsetdev/thedev.id) | Registration repository moved from the old owner. |
| [JS.ORG](https://js.org/) | `*.js.org` | [GitHub PR](https://github.com/js-org/js.org) | For JavaScript-related projects. |
| [js.cool](https://js.cool/) | `*.js.cool` | [Application portal](https://domain.willin.wang/en) | Approval-based; project/site-content rules apply. |
| [runs-on.dev](https://runs-on.dev/) | `*.runs-on.dev` | [Claim portal](https://runs-on.dev/) | GitHub sign-in; public JSON registry; one per account according to site. |
| [runs-at.dev](https://runs-at.dev/) | `*.runs-at.dev` | [Claim portal](https://runs-at.dev/) | Separately operated service based on an AGPL-licensed registry project. |
| [is-a.ceo](https://is-a.ceo/) | `*.is-a.ceo` | [Registry / GitHub PR](https://github.com/HisokaLabs/open-subdomains) | JSON registry, automated DNSControl, public checker/status page. |
| [rweb.site](https://rweb.site/) | `*.rweb.site` | [GitHub PR](https://github.com/katorlys/rweb.site) | CNAME-only; check current review rules. |
| [foo.ng](https://foo.ng/) | `*.foo.ng` | [GitHub PR](https://github.com/Pokymon/foo.ng) | A or CNAME only; several host restrictions. |
| [The Domains Project](https://getyourfree.space/) | `*.owns.it.com` | [GitHub PR](https://github.com/domainsproject/register) | JSON-based registration; wildcard claims require justification. |
| [part-of.my.id](https://part-of.my.id/) | `*.part-of.my.id`, `*.is-my.id` | [GitHub PR](https://github.com/partofmyid/register) | Check host compatibility; Vercel/Netlify restrictions are documented. |
| [til.my.id](https://github.com/til-my-id/register) | `*.til.my.id` | [GitHub PR](https://github.com/til-my-id/register) | Gcore DNS; A, AAAA, CNAME, NS, MX and TXT. |
| [OpenRepos](https://openrepos.org/) | Seven OpenRepos / Sourcepage namespaces | [GitHub PR](https://github.com/openrepos-org/register) | Open-source projects only; ownership and README badge checks. |
| [DEVS.LI](https://devs.li/) | `*.devs.li` | [Claim portal](https://devs.li/) | Homepage offers self-service claims and says no renewal fees. |
| [Intent](https://int.yt/) | `.int.yt` and other zones | [Dashboard](https://panel.int.yt/) | Zone-specific access / IFP key restrictions; consult current terms. |

## Free domain dashboards / delegated namespaces

| Provider | Listed namespaces | Registration | Notes |
|---|---|---|---|
| [DNSHE](https://www.dnshe.com/) | `.de5.net`, `.us.ci`, `.cc.cd`, `.bot.cd`* | [Signup](https://my.dnshe.com/register.php) | One-year default term; free renewal window. Confirm suffix availability in dashboard. |
| [DigitalPlat FreeDomain](https://domain.digitalplat.org/) | `.dpdns.org`, `.us.kg`, `.qzz.io`, `.xx.kg`, `.qd.je`* | [Dashboard](https://dash.domain.digitalplat.org/) | Public guide plus separate open-source management platform; check current eligibility. |

*Suffix lists are taken from provider documentation and can change. Verify the exact available zones and conditions inside each provider's live dashboard before applying.

## Restricted / moved / currently unavailable

| Provider | Current finding |
|---|---|
| [is-a.software](https://github.com/is-a-software/is-a-software) | Candidate only: public code exists, but a working public signup/claim flow was not confirmed in this review. |
| [Open Domains](https://open-domains.com/) | Registration moved from the archived [old GitHub registry](https://github.com/open-domains/register) to the new platform. |
| [cluster.ws / wip.la](https://github.com/Olivr/free-domain) | Maintainer says the service is not working due to a DNS record limit. Do not recommend as currently available. |

**Verification policy:** “Website reachable” is not the same as “registration works.” The dataset distinguishes public instructions, live claim interfaces, restricted services, moved services, and candidates that still need an end-to-end test. We do not call a provider “fully verified” unless someone has recently confirmed the registration route and its rules.

See [the research audit](docs/research-audit.md) for the additional repositories discovered and the exact limits of each check. Use [SETUP.md](SETUP.md) to publish this as a new GitHub repository.

## Automated provider checks

GitHub Actions runs the checks twice a day and when provider data or the checker changes. It records homepage and registration-page HTTP reachability, homepage DNS resolution, and public GitHub repository state where a repo is listed.

<!-- AUTO-CHECKS:START -->
| Provider | Curated status | Website | Registration page | DNS | GitHub repo | Technical check |
|---|---|---:|---:|---:|---:|---:|
| is-a.dev | Active | OK (200) | OK (200) | OK | OK | **PASS** |
| is-a.bot | Active | OK (200) | OK (200) | OK | OK | **PASS** |
| is-a-good.dev | Active — restricted use | OK (200) | OK (200) | OK | OK | **PASS** |
| thedev.id | Active | OK (200) | OK (200) | OK | OK | **PASS** |
| JS.ORG | Active — JavaScript projects only | OK (200) | OK (200) | OK | OK | **PASS** |
| js.cool / Willin Free Domains | Active — approval-based | OK (200) | OK (200) | OK | OK | **PASS** |
| Intent FreeDomain | Active — zone restrictions apply | OK (200) | OK (200) | OK | OK | **PASS** |
| Open Domains | Migration — registration moved | OK (200) | OK (200) | OK | Archived | **REVIEW** |
| cluster.ws / wip.la | Unavailable — maintainer notice | OK (200) | OK (200) | OK | OK | **PASS** |
| runs-on.dev | Active — claim page published; no test claim | OK (200) | OK (200) | OK | OK | **PASS** |
| runs-at.dev | Active — claim page published; no test claim | OK (200) | OK (200) | OK | OK | **PASS** |
| is-a.ceo | Active — registration instructions published | OK (200) | OK (200) | OK | OK | **PASS** |
| OpenRepos | Active — open-source projects only | OK (200) | OK (200) | OK | OK | **PASS** |
| The Domains Project | Active — PR-based registration documented | Review | OK (200) | OK | OK | **REVIEW** |
| rweb.site | Active — CNAME-only | OK (200) | OK (200) | OK | OK | **PASS** |
| foo.ng | Registration instructions found — acceptance needs confirmation | OK (200) | OK (200) | OK | OK | **PASS** |
| part-of.my.id | Active — host restrictions apply | OK (200) | OK (200) | OK | OK | **PASS** |
| til.my.id | Registration instructions published — no separate portal confirmed | OK (200) | OK (200) | OK | OK | **PASS** |
| DNSHE Free Domains | Active — signup page documented; no test registration | OK (200) | OK (200) | OK | OK | **PASS** |
| DigitalPlat FreeDomain | Active — dashboard documented; no test registration | Review (403) | Review (403) | OK | OK | **REVIEW** |
| DEVS.LI | Active — live claim interface; provider claims no renewal fees | OK (200) | OK (200) | OK | — | **PASS** |
| is-a.software | Candidate — live registration not confirmed | OK (200) | OK (200) | OK | OK | **PASS** |

_Last technical scan: 2026-12-06T13:39:14+00:00_

A `REVIEW` result can mean a temporary outage, bot protection, rate limiting, or a changed endpoint. It is not automatic proof that the provider has shut down.
<!-- AUTO-CHECKS:END -->

### What a PASS means

`PASS` means only that configured public endpoints responded, the homepage hostname resolved, and a listed GitHub repository was reachable and not archived. It **does not** prove a name is available, a new account can register, the provider is accepting applications, a PR will be accepted, or DNS will propagate. `REVIEW` can be caused by a bot challenge, rate limit, temporary outage, or changed URL; it is not automatic proof of shutdown.

## Useful discovery repositories

These are lists and research resources — **not themselves domain providers**. Use them to discover candidates, then independently verify every listing:

- [harys722/free-domains](https://github.com/harys722/free-domains) — a larger directory with a website and manual availability labels.
- [nurmantg/awesome-free-subdomains](https://github.com/nurmantg/awesome-free-subdomains) — separates developer namespaces, Dynamic DNS, and hosting subdomains.
- [lukemccrea/FreeSubdomains](https://github.com/lukemccrea/FreeSubdomains) — curated list with several newer providers and restrictions.
- [alperugurca/freedomains](https://github.com/alperugurca/freedomains) — broader catalog of free subdomains, hosted addresses, and DDNS.
- [wdhdev/free-for-life](https://github.com/wdhdev/free-for-life) — broad free-software/services list with a Domains section.
- [WebSnifferHQ/subdomain-providers](https://github.com/WebSnifferHQ/subdomain-providers) — includes DDNS and hosted subdomains as well as developer namespaces; keep those categories separate.

## Add a provider

1. Read [CONTRIBUTING.md](CONTRIBUTING.md).
2. Add the official website, actual registration URL, zone(s), registration method, eligibility, restrictions, evidence, and review date to [`data/providers.json`](data/providers.json).
3. Do not infer active registration from a green badge or a successful homepage response.
4. Run `python -m unittest discover -s tests -v`, then open a PR describing what was manually verified.

## Local health check

Requires Python 3.10+ and no third-party packages:

```bash
python -m unittest discover -s tests -v
python scripts/check_providers.py
```

The checker writes `data/status.json` and refreshes the README technical table. It only performs public HTTP, DNS, and GitHub API lookups; it does not create accounts, claim test names, or submit registrations.

## License

MIT. See [LICENSE](LICENSE).
