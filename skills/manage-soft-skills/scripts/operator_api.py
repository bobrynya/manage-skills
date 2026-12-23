# /// script
# requires-python = ">=3.11"
# dependencies = ["httpx==0.29.0", "keyring==25.7.0"]
# ///
"""Use one short-lived Soft Skills operator session."""

import argparse
import getpass
import json
import re
import sys
import warnings
from html.parser import HTMLParser

import httpx
from keyring.errors import KeyringError

ORIGINS = {
    "stage": "https://stg.unicheck.ai",
    "unicheck-prod": "https://app.unicheck.ai",
    "skillscreen-prod": "https://app.skillscreen.ru",
}
API = "/api/soft-skills/v1"
LOGIN = "/auth/providers/login/"
ACCOUNT = "operator"
REVISION = r"items/(?:skill|skeleton|scenario|prompt)/[a-z0-9_-]+(?:/[a-z0-9_-]+)*/revisions"
READ = rf"state|(?:items|skills)(?:\?expectedSeq=[0-9]+)?|revisions/[0-9a-f-]+|{REVISION}"
PREVIEWS = ("drafts/review", "drafts/preview", "agent-tests/preview")


def vault():
    if sys.platform == "darwin":
        from keyring.backends.macOS import Keyring
    elif sys.platform == "win32":
        from keyring.backends.Windows import WinVaultKeyring as Keyring
    else:
        from keyring.backends.SecretService import Keyring
    return Keyring()


def setup(origin):
    if not sys.stdin.isatty():
        sys.exit("Run setup in your own interactive terminal.")
    with warnings.catch_warnings():
        warnings.simplefilter("error", getpass.GetPassWarning)
        login = getpass.getpass(f"{origin} login (hidden): ").strip()
        password = getpass.getpass("Password (hidden): ")
    if not login or not password:
        sys.exit("Both fields are required.")
    vault().set_password(origin + API, ACCOUNT, json.dumps([login, password]))
    print(f"Credentials saved for {origin}.")


class LoginFields(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.fields = {}
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        item = dict(attrs)
        if tag == "input" and item.get("type") == "hidden" and item.get("name"):
            self.fields[item["name"]] = item.get("value", "")


def follow(client, response):
    # Only follow same-origin GETs. Never replay a credential POST on a 307/308.
    for _ in range(8):
        if not response.is_redirect or response.url.path == API + "/auth/callback":
            return response
        target = response.next_request
        if (
            target is None
            or target.method != "GET"
            or target.url.scheme != "https"
            or target.url.netloc != client.base_url.netloc
            or target.url.userinfo
        ):
            sys.exit("Unexpected sign-in redirect. Use the browser.")
        response = client.get(target.url)
    sys.exit("Too many redirects. Use the browser.")


def sign_in(client, origin, login, password):
    page = follow(client, client.get(API + "/auth/login"))
    if page.status_code != 200 or page.url.raw_path.split(b"?")[0] != LOGIN.encode():
        sys.exit("Unexpected login page. Use the browser.")
    fields = LoginFields(page.text).fields
    if not fields.get("csrfmiddlewaretoken") or not fields.get("next"):
        sys.exit("Unexpected login form. Use the browser.")
    response = client.post(
        page.url,
        headers={"Origin": origin, "Referer": str(page.url)},
        data={
            "login": login,
            "password": password,
            "csrfmiddlewaretoken": fields["csrfmiddlewaretoken"],
            "next": fields["next"],
        },
    )
    follow(client, response)
    session = client.get(API + "/auth/session")
    csrf = session.headers.get("X-CSRFToken")
    if session.status_code != 200 or not csrf:
        sys.exit("Sign-in failed. Check account access or use the browser for interactive sign-in.")
    client.headers.update({"Origin": origin, "X-CSRFToken": csrf})


def request(client, method, route, body=None):
    if method == "get":
        allowed = re.fullmatch(READ, route)
    else:
        allowed = (method == "preview" and route in PREVIEWS) or (
            method == "save" and re.fullmatch(REVISION, route)
        )
        if not isinstance(body, dict):
            sys.exit("Expected a JSON object on stdin.")
    if not allowed:
        sys.exit("Unsupported operator route.")
    origin = str(client.base_url).rstrip("/")
    if origin not in ORIGINS.values():
        sys.exit("Unknown cabinet.")
    saved = vault().get_password(origin + API, ACCOUNT)
    if not saved:
        sys.exit(f"No saved account for {origin}. Run setup in your terminal or use the browser.")
    sign_in(client, origin, *json.loads(saved))
    try:
        path = API + "/operator/" + route
        result = client.get(path) if method == "get" else client.post(path, json=body)
        if not result.is_success:
            sys.exit(f"Operator request failed (HTTP {result.status_code}). Check state before retrying.")
        return result.json()
    finally:
        try:
            client.post(API + "/auth/logout").raise_for_status()
        except httpx.HTTPError:
            print("Logout not confirmed.", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=ORIGINS)
    parser.add_argument("command", choices=["setup", "forget", "get", "preview", "save"])
    parser.add_argument("route", nargs="?")
    args = parser.parse_args()
    origin = ORIGINS[args.target]
    if args.command in ("setup", "forget"):
        if args.route:
            parser.error("No arguments allowed for setup or forget.")
        if args.command == "setup":
            setup(origin)
        else:
            vault().delete_password(origin + API, ACCOUNT)
            print(f"Credentials removed for {origin}.")
        return
    if not args.route:
        parser.error("Provide a relative operator route.")
    body = None if args.command == "get" else json.load(sys.stdin)
    with httpx.Client(base_url=origin, timeout=30, trust_env=False) as client:
        print(json.dumps(request(client, args.command, args.route, body), ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (ImportError, KeyringError, getpass.GetPassWarning):
        sys.exit("System credential store or hidden input unavailable. Use the browser.")
    except (httpx.HTTPError, ValueError, OSError, EOFError):
        sys.exit("Could not complete the request. Check the target and saved versions before retrying.")
