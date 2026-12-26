import unittest
from unittest.mock import AsyncMock, patch

import httpx

from github_activity.main import fetchGh, main


def event(repo, kind="PushEvent", action=""):
    return {
        "type": kind,
        "actor": {"login": "alex"},
        "repo": {"name": repo},
        "payload": {"action": action},
    }


class ActivityTests(unittest.IsolatedAsyncioTestCase):
    async def events(self, data, status=200):
        response = httpx.Response(status, json=data)
        with patch("github_activity.main.AsyncClient") as client:
            client.return_value.__aenter__.return_value.get = AsyncMock(return_value=response)
            return await fetchGh("alex")

    async def test_count_consecutive_pushes_not_commits(self):
        lines = await self.events([event("a"), event("a"), event("b"), event("a")])
        self.assertEqual(len(lines), 3)
        self.assertIn("pushed 2 times", lines[0])
        self.assertNotIn("commits", lines[0])
        self.assertIn("pushed to", lines[-1])

    async def test_distinct_actions(self):
        lines = await self.events([event("a", "IssuesEvent", action) for action in ("opened", "closed")])
        self.assertEqual(len(lines), 2)

    async def test_empty_feed_and_missing_account(self):
        self.assertIn("No recent public events", (await self.events([]))[0])
        self.assertIn("not found", (await self.events({}, 404))[0])

    async def test_timeout(self):
        with patch("github_activity.main.fetchGh", side_effect=httpx.ReadTimeout("slow")):
            with patch("github_activity.main.print") as output:
                await main("alex")
                self.assertIn("Could not reach GitHub", output.call_args.args[0])
