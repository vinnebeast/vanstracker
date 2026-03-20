# 👟 Vans Restock Tracker

Automatically checks Vans SE every 5 minutes for the **Premium Old Skool Pearlized Navy (VN000E8VYA6)** in sizes EU 42 and EU 42.5 — and emails you the moment either is back in stock. Runs 100% free on GitHub Actions, no browser needed.

---

## 🚀 Setup (one-time, ~10 minutes)

### Step 1 — Create a Gmail App Password

> You need this so the script can send emails on your behalf without using your real password.

1. Go to your Google Account → **Security**
2. Make sure **2-Step Verification** is turned ON
3. Search for **"App passwords"** in the Security page search bar
4. Click **App passwords**
5. Under "App name" type `Vans Tracker` → click **Create**
6. Google shows you a **16-character password** — copy it, you'll need it in Step 3

---

### Step 2 — Create a GitHub repo

1. Go to [github.com](https://github.com) and sign in (or create a free account)
2. Click the **+** in the top right → **New repository**
3. Name it `vans-tracker`
4. Set it to **Private** (recommended)
5. Click **Create repository**
6. Upload all three files from this folder:
   - `check_stock.py`
   - `.github/workflows/vans-tracker.yml`
   - `README.md`

   The easiest way: click **uploading an existing file** on the repo page and drag them in. Make sure `.github/workflows/vans-tracker.yml` is in that exact folder path.

---

### Step 3 — Add your secrets

GitHub Secrets keep your credentials safe — they're never visible in logs.

1. In your repo, go to **Settings** → **Secrets and variables** → **Actions**
2. Click **New repository secret** and add these three:

| Secret name | Value |
|---|---|
| `GMAIL_USER` | Your Gmail address e.g. `you@gmail.com` |
| `GMAIL_APP_PASS` | The 16-character app password from Step 1 |
| `NOTIFY_EMAIL` | Email to receive alerts (can be same as GMAIL_USER) |

---

### Step 4 — Enable Actions & trigger a test run

1. Go to the **Actions** tab in your repo
2. If prompted, click **"I understand my workflows, enable them"**
3. Click **Vans Restock Tracker** in the left sidebar
4. Click **Run workflow** → **Run workflow** to trigger a manual test
5. Watch the run — if everything is green, you're live! ✅

From now on it will run automatically every 5 minutes, 24/7, for free.

---

## 📋 What it checks

| Size | URL |
|---|---|
| EU 42 (US 9) | https://www.vans.com/en-se/p/premium-old-skool-shoes-VN000E8VYA6?size=090 |
| EU 42.5 (US 9.5) | https://www.vans.com/en-se/p/premium-old-skool-shoes-VN000E8VYA6?size=095 |

---

## ⚠️ Notes

- **GitHub Actions free tier** gives you 2,000 minutes/month on private repos (plenty for this).
- The workflow will keep running until you disable it in the Actions tab.
- Once you've copped the shoes, go to **Actions → Vans Restock Tracker → ••• → Disable workflow** to stop it.
