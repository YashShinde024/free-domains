import sys
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import check_providers  # noqa: E402


class GitHubRepoParserTests(unittest.TestCase):
    def test_owner_repo(self):
        self.assertEqual(check_providers.parse_github_repo_url("is-a-dev/register"), "is-a-dev/register")

    def test_github_url(self):
        self.assertEqual(
            check_providers.parse_github_repo_url("https://github.com/upsetdev/thedev.id"),
            "upsetdev/thedev.id",
        )

    def test_rejects_non_github_host(self):
        self.assertIsNone(check_providers.parse_github_repo_url("https://example.com/a/b"))

    def test_rejects_invalid_value(self):
        self.assertIsNone(check_providers.parse_github_repo_url("not-a-repo"))


class ProviderDataTests(unittest.TestCase):
    def test_provider_catalog_has_required_fields_and_unique_ids(self):
        data = json.loads((ROOT / "data" / "providers.json").read_text(encoding="utf-8"))
        providers = data["providers"]
        ids = [provider["id"] for provider in providers]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertGreaterEqual(len(providers), 1)
        for provider in providers:
            for field in ("id", "name", "zones", "website_url", "registration_url", "registration_method", "status", "reviewed_at", "evidence_urls"):
                self.assertTrue(provider.get(field), f"{provider.get('id')} is missing {field}")


class MarkdownTests(unittest.TestCase):
    def test_status_markdown_includes_all_providers(self):
        report = {
            "generated_at": "2026-12-06T10:00:00+00:00",
            "providers": [{
                "name": "Example Domain",
                "editorial_status": "Active",
                "website": {"reachable": True, "http_status": 200},
                "registration": {"reachable": False, "http_status": 403},
                "dns": {"resolves": True},
                "github_repository": {"configured": False},
                "technical_check": "REVIEW",
            }],
        }
        markdown = check_providers.render_status_markdown(report)
        self.assertIn("Example Domain", markdown)
        self.assertIn("OK (200)", markdown)
        self.assertIn("Review (403)", markdown)
        self.assertIn("**REVIEW**", markdown)


if __name__ == "__main__":
    unittest.main()
