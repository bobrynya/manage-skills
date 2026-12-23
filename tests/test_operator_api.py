import io
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.parse import parse_qs

import httpx

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/manage-soft-skills/scripts"))
import operator_api as api

ORIGIN = api.ORIGINS["stage"]


class OperatorTest(unittest.TestCase):
    def setUp(self):
        self.vault = self.enterContext(patch.object(api, "vault")).return_value
        self.vault.get_password.return_value = json.dumps(["manager", "secret & +"])
        self.requests = []
        self.redirect = api.LOGIN + "?next=/authorize"
        self.form_status = 302
        self.status = 200
        self.client = self.enterContext(
            httpx.Client(base_url=ORIGIN, transport=httpx.MockTransport(self.respond))
        )

    def respond(self, request):
        self.requests.append(request)
        self.assertEqual(request.url.host, "stg.unicheck.ai")
        path = request.url.path
        if path == api.API + "/auth/login":
            return httpx.Response(302, headers={"location": self.redirect})
        if path == "/unexpected":
            return httpx.Response(200)
        if path == api.LOGIN:
            if request.method == "GET":
                return httpx.Response(
                    200,
                    text=(
                        '<input type="hidden" name="next" value="/authorize">'
                        '<input type="hidden" name="csrfmiddlewaretoken" value="django">'
                    ),
                )
            self.assertEqual(
                parse_qs(request.content.decode()),
                {
                    "login": ["manager"],
                    "password": ["secret & +"],
                    "csrfmiddlewaretoken": ["django"],
                    "next": ["/authorize"],
                },
            )
            return httpx.Response(self.form_status, headers={"location": api.API + "/auth/callback"})
        if path == api.API + "/auth/callback":
            return httpx.Response(
                303, headers={"location": "/", "set-cookie": "softskills_session=abc; Path=/; Secure"}
            )
        if path == api.API + "/auth/session" and "softskills_session" not in request.headers.get(
            "cookie", ""
        ):
            return httpx.Response(401)
        self.assertIn("softskills_session=abc", request.headers["cookie"])
        if path == api.API + "/auth/session":
            return httpx.Response(200, headers={"X-CSRFToken": "session-csrf"})
        self.assertEqual(request.headers["X-CSRFToken"], "session-csrf")
        self.assertEqual(request.headers["origin"], ORIGIN)
        if path == api.API + "/auth/logout":
            return httpx.Response(204)
        return httpx.Response(self.status, json={"seq": 7} if self.status == 200 else {"detail": "private"})

    def test_scoped_login_request_and_logout(self):
        self.assertEqual(api.request(self.client, "get", "items?expectedSeq=7"), {"seq": 7})
        self.assertEqual(self.requests[-2].url.raw_path, b"/api/soft-skills/v1/operator/items?expectedSeq=7")
        self.assertEqual(self.requests[-1].url.path, api.API + "/auth/logout")

    def test_stale_save_is_not_replayed_or_echoed(self):
        self.status = 409
        body = {"expectedHeadRevisionId": None, "body": {"source": "example"}}
        with self.assertRaisesRegex(SystemExit, "409") as error:
            api.request(self.client, "save", "items/prompt/chat/npc_turn/revisions", body)
        self.assertNotIn("private", str(error.exception))
        self.assertEqual([json.loads(r.content) for r in self.requests if "/operator/" in r.url.path], [body])
        self.assertEqual(self.requests[-1].url.path, api.API + "/auth/logout")

    def test_reject_redirect_before_sending_credentials(self):
        for url in (
            "https://other.invalid" + api.LOGIN,
            "http://stg.unicheck.ai" + api.LOGIN,
            "/unexpected",
        ):
            self.redirect = url
            with self.assertRaises(SystemExit):
                api.request(self.client, "get", "state")
        self.assertFalse(any(r.method == "POST" for r in self.requests))

    def test_never_forward_login_post(self):
        self.form_status = 307
        with self.assertRaises(SystemExit):
            api.request(self.client, "get", "state")
        self.assertEqual(self.requests[-1].url.path, api.LOGIN)

    def test_unavailable_or_unsupported_does_not_sign_in(self):
        self.vault.get_password.return_value = None
        for cmd, route in [
            ("get", "//other.invalid"),
            ("get", "../auth/session"),
            ("save", "drafts/publish"),
            ("preview", "agent-tests"),
            ("save", "items/prompt/../../publish/revisions"),
        ]:
            with self.assertRaises(SystemExit):
                api.request(self.client, cmd, route, {})
        self.vault.get_password.assert_not_called()
        with self.assertRaisesRegex(SystemExit, "setup"):
            api.request(self.client, "get", "state")
        self.assertFalse(self.requests)

    def test_target_isolates_credentials_and_redirects(self):
        for name in ("unicheck-prod", "skillscreen-prod"):
            origin = api.ORIGINS[name]
            with httpx.Client(
                base_url=origin,
                transport=httpx.MockTransport(
                    lambda req: httpx.Response(302, headers={"location": ORIGIN + api.LOGIN})
                ),
            ) as client:
                with self.assertRaisesRegex(SystemExit, "redirect"):
                    api.request(client, "get", "state")
                self.vault.get_password.assert_called_with(origin + api.API, api.ACCOUNT)

    def test_review_uses_session_and_does_not_publish(self):
        api.request(self.client, "preview", "drafts/review", {"expectedSeq": 7})
        self.assertEqual(self.requests[-2].url.path, api.API + "/operator/drafts/review")
        self.assertEqual(self.requests[-2].method, "POST")
        self.assertEqual(self.requests[-1].url.path, api.API + "/auth/logout")

    def test_sign_in_failure_never_reaches_operator(self):
        self.form_status = 200
        with self.assertRaisesRegex(SystemExit, "Sign-in failed"):
            api.request(self.client, "get", "state")
        self.assertFalse(any("/operator/" in r.url.path for r in self.requests))

    def test_setup_and_forget(self):
        with (
            patch.object(sys.stdin, "isatty", return_value=True),
            patch.object(api.getpass, "getpass", side_effect=["manager", "secret & +"]),
            patch("sys.stdout", new_callable=io.StringIO) as stdout,
        ):
            api.setup(ORIGIN)
            self.vault.set_password.assert_called_once_with(
                ORIGIN + api.API, api.ACCOUNT, self.vault.get_password.return_value
            )
            with patch.object(sys, "argv", ["operator_api.py", "stage", "forget"]):
                api.main()
            self.vault.delete_password.assert_called_once_with(ORIGIN + api.API, api.ACCOUNT)
            self.assertNotIn("secret", stdout.getvalue())
