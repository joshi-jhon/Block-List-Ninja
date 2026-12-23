# India Trading / Crypto Scam Blocklist for AdGuard DNS

Created: **24 Dec 2026** (Asia/Calcutta)

This folder gives you ready-to-paste rules for [AdGuard DNS](https://adguard-dns.io/)
to block known fake trading, crypto, forex and impersonation websites
targeting people in India.

## Files in this folder

| File | What to do with it |
|---|---|
| **`india-trading-crypto-scam-adguard.txt`** | **Main list — use this.** 351 rules. Paste into AdGuard Custom filtering rules. |
| `optional-rbi-unauthorised-forex-adguard.txt` | **Optional, separate.** 92 RBI-listed unauthorised forex platforms. Read the warning in the file before using. |
| `india-scam-domains-plain-list.txt` | Same domains as plain text (one per line), if you want to use them in Pi-hole, NextDNS, hosts file, etc. |

Rule format is AdGuard DNS syntax:

```
||goldbooker.com^
```

`||domain^` blocks that domain **and all its subdomains** at DNS level.

---

## How to add to AdGuard DNS (adguard-dns.io)

> Note: The public AdGuard DNS IPs alone (e.g. for your phone/router) cannot
> take custom rules. You need a personal AdGuard DNS profile/account, or
> AdGuard Home running on your own server/router.

1. Go to https://adguard-dns.io/ and sign in / create a free account.
2. Open your DNS server / profile → **Filters** tab.
3. Open **Custom filtering rules**.
4. Open `india-trading-crypto-scam-adguard.txt`, copy everything, paste it in.
5. Click **Save**.
6. Make sure your phone / router actually uses **your** AdGuard DNS profile
   (private DNS / DoH / dedicated IP given in your dashboard), not just
   `94.140.14.14`.
7. Test: try opening `https://goldbooker.com` or `https://octafx.com`
   (optional list) — it should fail to load / be blocked in the Query Log.

### AdGuard Home (self-hosted, same screens)
Filters → Custom filtering rules → paste → Save.

### Also turn ON these built-in AdGuard filters
Scammers change domains every few days, so a static list is never enough.
In your AdGuard profile, enable (in addition to this list):

- Security / Phishing protection filters
- DNS filter / AdGuard DNS filter
- Suspicious domains / newly-registered domains protection, if offered

---

## What is in the main list (351 domains)

### A) ED — 26 fake crypto platforms (26 domains)
Enforcement Directorate press release, 22 Dec 2025: a pan-India syndicate
(4th Bloc Consultants case) running fake crypto investment websites since
2015, promising “astronomical returns”, using photos of crypto experts/
celebrities without permission, paying small returns first (MLM-style),
promoting on WhatsApp/Telegram/Instagram.

Examples: `goldbooker.com`, `cryptobrite.com`, `cryptexify.com`,
`hawkchain.com`, `paymara.com`, `bitminerclub.com`, `hydrominers.com`,
`metaaibox.com` … (full 26 in the file, Section A)

### B) I4C / NCTAU Trust Wallet drainers (3 domains)
Advisory TAU/ADV/013, 20 Apr 2026: fake “BNB Chain verification” sites that
trick Trust Wallet / MetaMask users into signing a wallet-drainer permission.

`testwallet.site`, `beptest.org`, `bep20test.com`

### C) NSE dabba / illegal trading platforms (9 domains)
Flagged in NSE investor advisories 2025–2026 for dabba trading, guaranteed
returns and account-handling:

`trademaster.life`, `gargtraders.life`, `protrader.cloud`, `gemtrader.live`,
`trade-titan.com`, `fina-traders.com`, `tradefuturefx.com`,
`apexcapitaltrading.in`, `check.taplink.site`

### D) NSE consolidated fake impersonation websites (313 domains)
From NSE’s official *Consolidated list of fake link/app/website based on
impersonations received by the members* (825 entries). These are fake sites
impersonating Zerodha, Upstox, Groww, Angel One, HDFC Securities, ICICI,
Kotak, IIFL, Fyers, 5paisa, Geojit, SBI Securities, BobCaps, Anand Rathi,
Dhan and others, plus fake IPO / institutional trading sites.

I extracted only the **website domains**, collapsed subdomains to the root
domain (`||root^` blocks all subdomains), and **excluded**
WhatsApp / Telegram / Facebook / Instagram / X / YouTube / Google / Apple /
Microsoft domains — blocking those wholesale would break legitimate apps
and is not useful at DNS level.

---

## Optional list: RBI unauthorised forex platforms (92 domains) — caution

`optional-rbi-unauthorised-forex-adguard.txt` comes from RBI’s Alert List
(updated 19 Nov 2025). **These are not all proven scams.** Many are large
brokers regulated in other countries (IG, XM, XTB, eToro, Pepperstone,
Exness, IC Markets…) but **not authorised by RBI to offer forex/CFD trading
to Indian residents**, and sending money abroad as margin for forex trading
is not permitted under FEMA/LRS.

Use this optional file only if you want to block *all* unauthorised offshore
forex trading in India. It will also block some news/education sites
(e.g. `fxstreet.com`). OctaFX is in this list — ED alleges OctaFX collected
₹800+ crore in India without RBI authorisation; OctaFX disputes the
allegations and says it is licensed offshore.

I did **not** put Binance / KuCoin in the blocklist: FIU-India blocked 9
offshore crypto exchanges in Dec 2023 for non-registration, but Binance and
KuCoin later registered with FIU-India (2024, after penalties) and resumed.
Always check the current FIU/SEBI status before blocking a major exchange.

---

## Limits — what DNS blocking cannot do

- ❌ Cannot block Telegram channels, WhatsApp groups, Instagram/YouTube pages
- ❌ Cannot block a fake trading **APK app** already installed on a phone
- ❌ Cannot stop UPI / bank transfers to mule accounts
- ❌ Scammers rotate domains (`.top`, `.xyz`, `.vip`, `.cc`…) quickly —
  new fake domains will appear that are not yet on any list

So also follow SEBI/NSE advice:

1. Never download trading apps from WhatsApp/Telegram links — only from
   Play Store, and only the “Verified” apps of SEBI-registered brokers.
2. Verify any broker/adviser at sebi.gov.in → Intermediaries, and verify
   bank account / UPI ID (`@valid`) at SEBI Check:
   https://siportal.sebi.gov.in/intermediary/sebi-check
3. Treat “guaranteed returns”, “institutional account”, “discounted IPO”,
   “FPI account for Indians”, and “pay tax/fee to withdraw your profit”
   as scam signs.
4. Never share demat/trading login ID, password, OTP, seed phrase, or
   private keys with anyone.

## If you or someone you know already lost money

1. **Call 1930 immediately** (National Cybercrime Helpline) — fast reporting
   helps freeze funds in mule accounts.
2. File at https://cybercrime.gov.in — preserve screenshots, app name,
   website, phone numbers, UPI/bank details, wallet addresses.
3. SEBI-regulated entity involved? Also file on SEBI SCORES:
   https://scores.sebi.gov.in — and report a fake app/group to SEBI
   Market Intelligence: https://mi.sebi.gov.in
4. Contact your bank to freeze/alert on further transfers.

## Sources (official / regulator first)

- ED 26 fake crypto websites — ED press release 22 Dec 2025, reported by
  ANI / Free Press Journal / Tribune (same 26-domain list)
- NCTAU/I4C Advisory TAU/ADV/013 (20 Apr 2026) — Trust Wallet drainer domains
  `testwallet.site`, `beptest.org`, `bep20test.com`
- NSE Consolidated list of fake links/apps/websites (official NSE PDF, 825 entries)
- NSE dabba-trading advisories 17 Sep 2025 – 12 Oct 2026 (trademaster.life,
  gargtraders.life, protrader.cloud, trade-titan.com, fina-traders.com…)
- SEBI advisories: impersonation on WhatsApp/Telegram, fake “institutional/
  FPI” trading accounts, fake trading apps (2025–2026)
- RBI Alert List of unauthorised forex platforms/ETPs (19 Nov 2025, 95 entries)
- FIU-India action on 9 offshore VDA exchanges (28 Dec 2023); Binance/KuCoin
  registered later in 2024

## Disclaimer

Domains were taken from the regulator/exchange sources above as of
24 Dec 2026. A domain being on an RBI/SEBI list means unauthorised in India,
which is not always the same as “proven fraud” — hence the separate optional
RBI file. Check before sharing this list publicly, and update it regularly
from NSE’s advisory page: https://www.nseindia.com/invest/advisory-for-investors

This is a defensive blocklist for personal/family DNS protection, not
legal or investment advice.
