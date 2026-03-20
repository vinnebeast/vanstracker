import os
import sys
import json
import urllib.request
import urllib.error

# ── GitHub config (automatically available in Actions — no setup needed) ───────
GITHUB_TOKEN = os.environ["GITHUB_TOKEN"]
GITHUB_REPO  = os.environ["GITHUB_REPOSITORY"]  # e.g. "yourname/vans-tracker"

# ── Products to monitor ───────────────────────────────────────────────────────
TARGETS = [
    {
        "label": "EU 42 (US 9)",
        "url": "https://www.vans.com/en-se/p/premium-old-skool-shoes-VN000E8VYA6?size=090",
        "sold_out_phrase": "sold out",
    },
    {
        "label": "EU 42.5 (US 9.5)",
        "url": "https://www.vans.com/en-se/p/premium-old-skool-shoes-VN000E8VYA6?size=095",
        "sold_out_phrase": "sold out",
    },
]

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/123.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "sv-SE,sv;q=0.9,en;q=0.8",
}

# ── Helpers ───────────────────────────────────────────────────────────────────

def fetch_page(url: str) -> str:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8", errors="ignore")


def is_in_stock(html: str, sold_out_phrase: str) -> bool:
    """Vans shows 'Sold Out' on the button when OOS. If it's absent → in stock."""
    return sold_out_phrase.lower() not in html.lower()


def open_github_issue(size_label: str, product_url: str):
    """Opens a GitHub Issue — GitHub emails you automatically when this happens."""
    title = f"🔥 RESTOCK: Vans Pearlized Navy {size_label} is BACK IN STOCK!"
    body  = (
        f"Your size is available on Vans SE right now!\n\n"
        f"**Product:** Vans Premium Old Skool Shoes – Pearlized Navy\n"
        f"**SKU:** VN000E8VYA6\n"
        f"**Size:** {size_label}\n\n"
        f"## 👉 [Buy now — click here]({product_url})\n\n"
        f"---\n"
        f"*Act fast, these sell out quickly!*\n"
        f"*— Vans Restock Tracker*"
    )

    payload = json.dumps({"title": title, "body": body}).encode()
    api_url = f"https://api.github.com/repos/{GITHUB_REPO}/issues"

    req = urllib.request.Request(
        api_url,
        data=payload,
        headers={
            "Authorization": f"Bearer {GITHUB_TOKEN}",
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json",
            "X-GitHub-Api-Version": "2022-11-28",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        result = json.loads(resp.read())
    print(f"  ✅ GitHub Issue created: {result['html_url']}")
    print(f"  📧 GitHub will email you automatically!")


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    found_any = False

    for target in TARGETS:
        print(f"\n🔍 Checking {target['label']} …")
        print(f"   {target['url']}")
        try:
            html = fetch_page(target["url"])
            if is_in_stock(html, target["sold_out_phrase"]):
                print(f"  🟢 IN STOCK — opening GitHub Issue!")
                open_github_issue(target["label"], target["url"])
                found_any = True
            else:
                print(f"  🔴 Out of stock.")
        except Exception as e:
            print(f"  ⚠️  Error: {e}", file=sys.stderr)

    if not found_any:
        print("\nNo sizes in stock this run.")


if __name__ == "__main__":
    main()
