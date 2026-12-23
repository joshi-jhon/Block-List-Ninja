# Block-List-Ninja

![Main Scam Domains](https://img.shields.io/badge/scam%20domains-377-crimson)
![Combined Domains](https://img.shields.io/badge/combined%20(with%20RBI)-468-orange)
![Formats](https://img.shields.io/badge/formats-5-blue)
![Auto Build](https://img.shields.io/badge/auto--build-GitHub%20Actions-success)
[![Maintainer](https://img.shields.io/badge/maintainer-josiah--john.com-00e676?style=flat)](https://josiah-john.com)

Curated, category-organized DNS & AdBlock lists built for **AdGuard**, **Pi-hole**, **NextDNS**, **uBlock Origin**, **dnsmasq**, **Unbound**, and **hosts** files.

Focused on the **SCAM** category (India-targeted crypto scams, wallet drainers, dabba trading, broker/exchange impersonation, e-Challan phishing, and malicious APK C2 subdomains), structured so new categories (`ads`, `trackers`, `malware`, `phishing`) can plug straight in.

---

## Quick Subscribe URLs

Start with **`scam.txt`** (377 verified scam/phishing domains). Add `optional-rbi-forex.txt` only if you also want to block RBI-flagged unauthorised offshore forex platforms.

| Format / Blocker | Recommended (`scam.txt` · 377) | Optional (`optional-rbi-forex.txt` · 92) | Combined (`scam-all.txt` · 468) |
|---|---|---|---|
| **AdGuard / uBlock** (`\|\|domain^`) | [Subscribe](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/adguard/scam.txt) | [Subscribe](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/adguard/optional-rbi-forex.txt) | [Subscribe](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/adguard/scam-all.txt) |
| **Pi-hole / Plain** (`domain`) | [Subscribe](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/pihole/scam.txt) | [Subscribe](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/pihole/optional-rbi-forex.txt) | [Subscribe](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/pihole/scam-all.txt) |
| **Hosts** (`0.0.0.0 domain`) | [Subscribe](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/hosts/scam.txt) | [Subscribe](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/hosts/optional-rbi-forex.txt) | [Subscribe](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/hosts/scam-all.txt) |
| **dnsmasq** (`local=/domain/`) | [Subscribe](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/dnsmasq/scam.txt) | [Subscribe](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/dnsmasq/optional-rbi-forex.txt) | [Subscribe](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/dnsmasq/scam-all.txt) |
| **Unbound** (`always_nxdomain`) | [Subscribe](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/unbound/scam.txt) | [Subscribe](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/unbound/optional-rbi-forex.txt) | [Subscribe](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/unbound/scam-all.txt) |

> **Caution on `optional-rbi-forex.txt`:** These come from the RBI Alert List of *unauthorised* forex platforms in India. **Not all are proven scams** — some are regulated offshore brokers (e.g. IG, XM, XTB, eToro, Pepperstone, Exness) or news/education sites (e.g. `fxstreet.com`).

---

## Setup Guides

<details>
<summary><b>Pi-hole (v5 & v6)</b></summary>

1. Open Admin → **Adlists** (v5) or **Lists** (v6).
2. Add:
   ```text
   https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/pihole/scam.txt
   ```
3. Run `pihole -g` (or **Tools → Update Gravity**).
</details>

<details>
<summary><b>AdGuard Home & AdGuard DNS</b></summary>

- **AdGuard Home:** **Filters → DNS blocklists → Add blocklist → Add a custom list** → paste:
  ```text
  https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/adguard/scam.txt
  ```
- **AdGuard DNS (`adguard-dns.io`):** Open your server profile → **Filters → Custom filtering rules** → paste the contents of `lists/adguard/scam.txt` → **Save**. *(Requires a personal profile, not just public `94.140.14.14`.)*
</details>

<details>
<summary><b>uBlock Origin</b></summary>

1. Open **Dashboard → Filter lists → Custom → Import**.
2. Paste:
   ```text
   https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/adguard/scam.txt
   ```
3. Click **Apply changes**.
</details>

<details>
<summary><b>NextDNS / Control D / Little Snitch / Routers</b></summary>

- **NextDNS / Control D / Little Snitch:** use `lists/pihole/scam.txt`.
- **dnsmasq / OpenWrt:** use `lists/dnsmasq/scam.txt`.
- **Unbound:** use `lists/unbound/scam.txt`.
- **System hosts file:** use `lists/hosts/scam.txt`.
</details>

---

## Categories (`scam`)

Each category is also published standalone under `lists/<format>/categories/`.

| Category | Domains | Source | AdGuard | Pi-hole |
|---|---:|---|:---:|:---:|
| **Broker Impersonation** | 313 | NSE consolidated fake list (825 entries; subdomains collapsed, major tech/social platforms excluded) | [list](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/adguard/categories/scam-broker-impersonation.txt) | [list](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/pihole/categories/scam-broker-impersonation.txt) |
| **Fake Crypto Investment** | 30 | ED India (26 platforms + Korvio Coin `korvio.io`, `voscrow.com`) & CBI/ED GainBitcoin (`gainbitcoin.com`, `gbminers.com`) | [list](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/adguard/categories/scam-crypto.txt) | [list](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/pihole/categories/scam-crypto.txt) |
| **Gov / e-Challan Phishing** | 10 | Cyble CRIL & Ampcus Cyber IOCs (fake e-Challan / Parivahan card-harvesting sites) | [list](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/adguard/categories/scam-phishing-gov.txt) | [list](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/pihole/categories/scam-phishing-gov.txt) |
| **Dabba / Illegal Trading** | 9 | NSE investor advisories (2025–2026) | [list](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/adguard/categories/scam-dabba-trading.txt) | [list](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/pihole/categories/scam-dabba-trading.txt) |
| **Wallet Drainers** | 3 | NCTAU / I4C Advisory TAU/ADV/013 (Apr 2026) | [list](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/adguard/categories/scam-wallet-drainers.txt) | [list](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/pihole/categories/scam-wallet-drainers.txt) |
| **Exchange Impersonation** | 3 | Bombay High Court order (10 Apr 2026) — *NSE v. John Doe* | [list](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/adguard/categories/scam-exchange-impersonation.txt) | [list](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/pihole/categories/scam-exchange-impersonation.txt) |
| **Fake Trading Platforms (FIR/News)** | 1 | *The Indian Express* (28 Sep 2026) — "Quantum AI" (`proxtrendltd.com`) | [list](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/adguard/categories/scam-fake-trading-platforms.txt) | [list](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/pihole/categories/scam-fake-trading-platforms.txt) |
| **Malicious APK C2 Subdomains** | 1 | Cyble CRIL IOC (`VAHAN PARIVAHAN.apk` OTP exfiltration subdomain only) | [list](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/adguard/categories/scam-malicious-apk-c2.txt) | [list](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/pihole/categories/scam-malicious-apk-c2.txt) |
| **HYIP & Clone Scams** | 6 | Unregulated HYIP / fake signal & forex clones (`elitesignalshub.com`, `elitesignallegacy.com`, `salvadorinvest.life`, `solidchainfinance.com`, `topindex-fx.com`, `topindex.co`) | [list](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/adguard/categories/scam-hyip-scams.txt) | [list](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/pihole/categories/scam-hyip-scams.txt) |
| **Telegram / Job & Task Scams** | 1 | Bengaluru ₹91L Telegram hotel-review task scam (*Times of India*: `vacationhostsprimz.com`) | [list](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/adguard/categories/scam-task-job-scams.txt) | [list](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/pihole/categories/scam-task-job-scams.txt) |
| **RBI Unauthorised Forex** *(optional)* | 92 | RBI Alert List (19 Nov 2025, 95 entries) | [list](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/adguard/categories/optional-rbi-unauthorised-forex.txt) | [list](https://raw.githubusercontent.com/joshi-jhon/Block-List-Ninja/main/lists/pihole/categories/optional-rbi-unauthorised-forex.txt) |

*`yorkermarkets.com` appears in both NSE Broker Impersonation and the RBI Alert List; `scam-all.txt` deduplicates automatically (**468** unique).*

---

## Limits & Sideloaded APK Protection

DNS blocking **cannot** stop:
- **Malicious `.apk` files sent directly on WhatsApp/Telegram** (fake wedding invites, `mParivahan`, `e-Challan`, `PM-KISAN`, pension/life-certificate, gas bill, or fake bank APKs)
- Fake Telegram channels, WhatsApp groups, or social media ads
- Shared cloud infrastructure abused for OTP exfiltration (`firebaseio.com`, `api.telegram.org`) — we only block **specific attacker subdomains**, never the parent service
- UPI / bank transfers to mule accounts

**Pair this list with:**
1. Keep **Google Play Protect** enabled and disable *"Install unknown apps"* for WhatsApp/Telegram.
2. Enable built-in phishing & newly-registered domain filters in AdGuard / Pi-hole.
3. Never trust guaranteed returns, pre-IPO discounts, or "tax/fee to withdraw" demands.

---

## Contributing & Auto-Build

```text
sources/scam/         # Single source of truth (plain domains, edit here)
lists/<format>/       # Auto-generated blocklists (do not edit manually)
scripts/build.py      # Validates, deduplicates, sorts & builds all 5 formats
.github/workflows/    # Auto-rebuilds lists/ on push to sources/
references/           # Official regulator PDFs (nse-fake-list.pdf, rbi-alert.pdf)
```

To add domains or categories:
1. Edit or add a `.txt` file under `sources/scam/` (one domain per line, `#` for comments).
2. Rebuild locally (optional — GitHub Actions also runs on push to `main`):
   ```bash
   python3 scripts/build.py
   ```
3. Open a PR with an official source (regulator advisory, court order, police FIR, or credible threat-intel IOC).

---

## Report Scams (India)

- **Call `1930`** immediately (National Cybercrime Helpline)
- File online at **[cybercrime.gov.in](https://cybercrime.gov.in)**
- Report market impersonations: **[SEBI SCORES](https://scores.sebi.gov.in)** · **[SEBI Market Intelligence](https://mi.sebi.gov.in)**
- Verify brokers & UPI IDs: **[SEBI Check](https://siportal.sebi.gov.in/intermediary/sebi-check)**
- Tracked scam Telegram channels (for reporting, not DNS-blocked): **[references/telegram-scam-channels.md](references/telegram-scam-channels.md)**

## Maintainer

Maintained by **[Josiah John](https://josiah-john.com)** — IT Lead, AI & Automation Specialist focused on resilient infrastructure, security hardening, and practical tech tools.

- Website: **[josiah-john.com](https://josiah-john.com)**
- LinkedIn: **[linkedin.com/in/josiah-john](https://www.linkedin.com/in/josiah-john/)**
- Email: **[hello@josiah-john.com](mailto:hello@josiah-john.com)**

## Disclaimer

Compiled from public regulator advisories, court orders, and threat-intelligence reports for defensive DNS protection only — not legal or investment advice. Entries on the optional RBI list are unauthorised in India, not necessarily proven fraud.
