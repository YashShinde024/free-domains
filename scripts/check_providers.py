#!/usr/bin/env python3
"""Run conservative public reachability checks for the provider directory.

These checks do not register test names and cannot prove that a provider is
accepting new applications. A technical PASS is not a registration guarantee.
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import json
import os
import re
import socket
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
PROVIDERS_FILE = ROOT / "data" / "providers.json"
STATUS_FILE = ROOT / "data" / "status.json"
README_FILE = ROOT / "README.md"
START_MARKER = "<!-- AUTO-CHECKS:START -->"
END_MARKER = "<!-- AUTO-CHECKS:END -->"
USER_AGENT = "FreeDomainsDirectory-HealthCheck/1.0"
TIMEOUT_SECONDS = 15


def http_check(url: str) -> dict:
    request = Request(
        url,
        headers={"User-Agent": USER_AGENT, "Accept": "text/html,application/json,*/*"},
        method="GET",
    )
    try:
        with urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            code = response.getcode()
            return {
                "reachable": 200 <= code < 400,
                "http_status": code,
                "final_url": response.geturl(),
                "error": None,
            }
    except HTTPError as exc:
        return {
            "reachable": False,
            "http_status": exc.code,
            "final_url": exc.geturl(),
            "error": "HTTP response from server (may be bot protection or rate limiting)",
        }
    except (URLError, TimeoutError, socket.timeout, OSError, ValueError) as exc:
        return {
            "reachable": False,
            "http_status": None,
            "final_url": None,
            "error": str(exc)[:240],
        }


def dns_check(hostname: str) -> dict:
    try:
        answers = socket.getaddrinfo(hostname, None, type=socket.SOCK_STREAM)
        addresses = sorted({answer[4][0] for answer in answers})
        return {"resolves": bool(addresses), "addresses": addresses[:8], "error": None}
    except socket.gaierror as exc:
        return {"resolves": False, "addresses": [], "error": str(exc)[:240]}


def parse_github_repo_url(repo: str) -> str | None:
    """Accept owner/name or github.com URLs; reject unrelated hosts."""
    repo = repo.strip()
    if not repo:
        return None
    if "github.com" in repo:
        parsed = urlparse(repo if "://" in repo else f"https://{repo}")
        if parsed.hostname not in {"github.com", "www.github.com"}:
            return None
        path = parsed.path.strip("/")
    else:
        path = repo.strip("/")
    parts = path.split("/")
    if len(parts) < 2:
        return None
    owner, name = parts[0], parts[1]
    if not re.fullmatch(r"[A-Za-z0-9_.-]+", owner):
        return None
    if not re.fullmatch(r"[A-Za-z0-9_.-]+", name):
        return None
    return f"{owner}/{name}"


def github_repo_check(repo: str, token: str | None = None) -> dict:
    parsed_repo = parse_github_repo_url(repo)
    if not parsed_repo:
        return {
            "configured": False, "reachable": None, "archived": None,
            "pushed_at": None, "error": "Invalid repository identifier",
        }

    headers = {"User-Agent": USER_AGENT, "Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = Request(f"https://api.github.com/repos/{parsed_repo}", headers=headers)
    try:
        with urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            payload = json.loads(response.read().decode("utf-8"))
            return {
                "configured": True,
                "reachable": True,
                "archived": bool(payload.get("archived", False)),
                "pushed_at": payload.get("pushed_at"),
                "html_url": payload.get("html_url"),
                "error": None,
            }
    except HTTPError as exc:
        return {
            "configured": True, "reachable": False, "archived": None,
            "pushed_at": None, "http_status": exc.code,
            "error": "GitHub API returned an HTTP error",
        }
    except (URLError, TimeoutError, socket.timeout, OSError, ValueError, json.JSONDecodeError) as exc:
        return {
            "configured": True, "reachable": False, "archived": None,
            "pushed_at": None, "error": str(exc)[:240],
        }


def check_provider(provider: dict, token: str | None = None) -> dict:
    homepage = http_check(provider["website_url"])
    registration = http_check(provider["registration_url"])
    host = urlparse(provider["website_url"]).hostname
    dns = dns_check(host) if host else {
        "resolves": False, "addresses": [], "error": "Invalid homepage URL",
    }
    repo_name = provider.get("github_repo")
    repository = github_repo_check(repo_name, token) if repo_name else {
        "configured": False, "reachable": None, "archived": None,
        "pushed_at": None, "error": None,
    }

    checks = [homepage["reachable"], registration["reachable"], dns["resolves"]]
    if repository["configured"]:
        checks.append(repository["reachable"] is True and repository["archived"] is False)

    return {
        "id": provider["id"],
        "name": provider["name"],
        "editorial_status": provider["status"],
        "website": homepage,
        "registration": registration,
        "dns": dns,
        "github_repository": repository,
        "technical_check": "PASS" if all(checks) else "REVIEW",
        "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }


def build_report(providers: list[dict], token: str | None = None) -> dict:
    # Provider probes are independent. Run a bounded number concurrently so a
    # slow or bot-protected host does not delay every other provider in the list.
    with ThreadPoolExecutor(max_workers=min(10, max(1, len(providers)))) as executor:
        results = list(executor.map(lambda item: check_provider(item, token), providers))

    return {
        "schema_version": 1,
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "scope": "HTTP reachability, homepage DNS resolution, and public GitHub repository state only",
        "warning": (
            "PASS does not prove name availability, end-to-end signup, approval, "
            "DNS propagation, or future permanence."
        ),
        "providers": results,
    }


def _short_result(check: dict) -> str:
    if check.get("reachable") is True:
        code = check.get("http_status")
        return f"OK ({code})" if code else "OK"
    code = check.get("http_status")
    return f"Review ({code})" if code else "Review"


def render_status_markdown(report: dict) -> str:
    rows = [
        "| Provider | Curated status | Website | Registration page | DNS | GitHub repo | Technical check |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for item in report["providers"]:
        website = _short_result(item["website"])
        registration = _short_result(item["registration"])
        dns = "OK" if item["dns"].get("resolves") else "Review"
        gh = item["github_repository"]
        if gh.get("configured"):
            if gh.get("reachable") is True and gh.get("archived") is False:
                repo_status = "OK"
            elif gh.get("archived") is True:
                repo_status = "Archived"
            else:
                repo_status = "Review"
        else:
            repo_status = "—"
        rows.append(
            f"| {item['name']} | {item['editorial_status']} | {website} | "
            f"{registration} | {dns} | {repo_status} | **{item['technical_check']}** |"
        )
    rows.extend([
        "",
        f"_Last technical scan: {report.get('generated_at', 'unknown')}_",
        "",
        "A `REVIEW` result can mean a temporary outage, bot protection, rate limiting, "
        "or a changed endpoint. It is not automatic proof that the provider has shut down.",
    ])
    return "\n".join(rows)


def update_readme(markdown: str) -> None:
    content = README_FILE.read_text(encoding="utf-8")
    if START_MARKER not in content or END_MARKER not in content:
        raise RuntimeError("README is missing the automatic-check marker pair")
    before, remainder = content.split(START_MARKER, 1)
    _, after = remainder.split(END_MARKER, 1)
    README_FILE.write_text(
        f"{before}{START_MARKER}\n{markdown}\n{END_MARKER}{after}",
        encoding="utf-8",
    )


def main() -> int:
    data = json.loads(PROVIDERS_FILE.read_text(encoding="utf-8"))
    providers = data.get("providers", [])
    if not providers:
        print("No providers configured", file=sys.stderr)
        return 2

    report = build_report(providers, os.getenv("GITHUB_TOKEN"))
    STATUS_FILE.write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    update_readme(render_status_markdown(report))

    passed = sum(item["technical_check"] == "PASS" for item in report["providers"])
    print(f"Scanned {len(providers)} providers: {passed} PASS, {len(providers) - passed} REVIEW")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
