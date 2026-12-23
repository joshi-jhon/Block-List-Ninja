#!/usr/bin/env python3
"""Build ready-to-subscribe blocklists from sources/ into lists/."""

from __future__ import annotations

import re
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SOURCES_DIR = REPO_ROOT / "sources" / "scam"
OPTIONAL_DIR = SOURCES_DIR / "optional"
ALLOWLIST_PATH = REPO_ROOT / "sources" / "allowlist.txt"
LISTS_DIR = REPO_ROOT / "lists"

DOMAIN_RE = re.compile(r"^(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,}$")

# Ordered main scam source files: (slug, filename, human title)
MAIN_CATEGORIES = [
    ("crypto", "crypto.txt", "Fake Crypto Investment Platforms (ED India)"),
    ("wallet-drainers", "wallet-drainers.txt", "Crypto Wallet Drainers (I4C / NCTAU)"),
    ("dabba-trading", "dabba-trading.txt", "Dabba / Illegal Trading Platforms (NSE)"),
    (
        "broker-impersonation",
        "broker-impersonation.txt",
        "Fake Broker Impersonation Websites (NSE)",
    ),
    (
        "exchange-impersonation",
        "exchange-impersonation.txt",
        "Fake Stock Exchange Impersonation Websites (Bombay HC / NSE)",
    ),
    (
        "phishing-gov",
        "phishing-gov.txt",
        "India Gov / e-Challan / Parivahan Phishing (Cyble CRIL)",
    ),
    (
        "fake-trading-platforms",
        "fake-trading-platforms.txt",
        "Fake Trading Platforms (Police FIR / Major News Reports)",
    ),
    (
        "malicious-apk-c2",
        "malicious-apk-c2.txt",
        "Malicious APK C2 / Exfiltration Subdomains (India)",
    ),
    (
        "hyip-scams",
        "hyip-scams.txt",
        "High-Risk HYIP & Clone-Template Scam Domains",
    ),
    (
        "task-job-scams",
        "task-job-scams.txt",
        "Telegram / WhatsApp Task & Job Scam Domains (India)",
    ),
]

OPTIONAL_CATEGORIES = [
    (
        "rbi-unauthorised-forex",
        "rbi-unauthorised-forex.txt",
        "RBI Alert List — Unauthorised Forex Platforms (Optional)",
    ),
]

FORMATS = ("adguard", "pihole", "hosts", "dnsmasq", "unbound")


def read_domains(path: Path) -> list[str]:
    """Read, normalize, validate, deduplicate, and sort domains from a source file."""
    domains: set[str] = set()
    for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw.strip().lower()
        if not line or line.startswith("#") or line.startswith("!"):
            continue
        if not DOMAIN_RE.match(line):
            raise ValueError(f"Invalid domain '{raw}' in {path}:{lineno}")
        domains.add(line)
    return sorted(domains)


def format_rule(fmt: str, domain: str) -> str:
    if fmt == "adguard":
        return f"||{domain}^"
    if fmt == "pihole":
        return domain
    if fmt == "hosts":
        return f"0.0.0.0 {domain}"
    if fmt == "dnsmasq":
        return f"local=/{domain}/"
    if fmt == "unbound":
        return f'local-zone: "{domain}." always_nxdomain'
    raise ValueError(f"Unknown format: {fmt}")


def comment_prefix(fmt: str) -> str:
    return "!" if fmt == "adguard" else "#"


def render_list(
    fmt: str,
    title: str,
    description: str,
    domains: list[str],
    updated: str,
) -> str:
    c = comment_prefix(fmt)
    lines = [
        f"{c} Title: {title}",
        f"{c} Description: {description}",
        f"{c} Homepage: https://github.com/joshi-jhon/Block-List-Ninja",
        f"{c} Maintainer: Josiah John (https://josiah-john.com)",
        f"{c} Format: {fmt}",
        f"{c} Total domains: {len(domains)}",
        f"{c} Last updated: {updated}",
        f"{c}",
    ]
    lines.extend(format_rule(fmt, d) for d in domains)
    return "\n".join(lines) + "\n"


def write_bundle(name: str, title: str, description: str, domains: list[str], updated: str) -> None:
    for fmt in FORMATS:
        out_path = LISTS_DIR / fmt / name
        out_path.parent.mkdir(parents=True, exist_ok=True)
        content = render_list(fmt, title, description, domains, updated)
        out_path.write_text(content, encoding="utf-8")


def read_allowlist() -> set[str]:
    if not ALLOWLIST_PATH.exists():
        return set()
    return set(read_domains(ALLOWLIST_PATH))


def main() -> None:
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    allowlist = read_allowlist()

    main_domains: set[str] = set()
    category_data: list[tuple[str, str, list[str]]] = []

    for slug, filename, label in MAIN_CATEGORIES:
        path = SOURCES_DIR / filename
        domains = read_domains(path)
        blocked_safe = sorted(set(domains) & allowlist)
        if blocked_safe:
            raise ValueError(f"Allowlisted domain(s) found in {path}: {blocked_safe}")
        category_data.append((slug, label, domains))
        main_domains.update(domains)

    optional_domains: set[str] = set()
    optional_data: list[tuple[str, str, list[str]]] = []

    for slug, filename, label in OPTIONAL_CATEGORIES:
        path = OPTIONAL_DIR / filename
        domains = read_domains(path)
        blocked_safe = sorted(set(domains) & allowlist)
        if blocked_safe:
            raise ValueError(f"Allowlisted domain(s) found in {path}: {blocked_safe}")
        optional_data.append((slug, label, domains))
        optional_domains.update(domains)

    sorted_main = sorted(main_domains)
    sorted_optional = sorted(optional_domains)
    sorted_all = sorted(main_domains | optional_domains)

    # Combined bundles
    write_bundle(
        "scam.txt",
        "Block-List-Ninja — Scam Blocklist (Recommended)",
        "Confirmed scam, fake crypto, wallet drainer, dabba trading, and broker impersonation domains targeting India.",
        sorted_main,
        updated,
    )
    write_bundle(
        "optional-rbi-forex.txt",
        "Block-List-Ninja — RBI Unauthorised Forex (Optional)",
        "RBI Alert List of unauthorised offshore forex platforms in India. Not all entries are proven scams; review before enabling.",
        sorted_optional,
        updated,
    )
    write_bundle(
        "scam-all.txt",
        "Block-List-Ninja — Scam + Optional RBI Forex (Aggressive)",
        "Combined main scam blocklist plus the optional RBI unauthorised forex alert list (deduplicated).",
        sorted_all,
        updated,
    )

    # Per-category bundles
    for slug, label, domains in category_data:
        write_bundle(
            f"categories/scam-{slug}.txt",
            f"Block-List-Ninja — {label}",
            f"Category list for: {label}.",
            domains,
            updated,
        )

    for slug, label, domains in optional_data:
        write_bundle(
            f"categories/optional-{slug}.txt",
            f"Block-List-Ninja — {label}",
            f"Optional category list for: {label}.",
            domains,
            updated,
        )

    print(f"Built {len(FORMATS)} formats:")
    print(f"  scam.txt               : {len(sorted_main)} domains")
    print(f"  optional-rbi-forex.txt : {len(sorted_optional)} domains")
    print(f"  scam-all.txt           : {len(sorted_all)} domains")
    for slug, _, domains in category_data:
        print(f"  categories/scam-{slug}.txt : {len(domains)} domains")
    for slug, _, domains in optional_data:
        print(f"  categories/optional-{slug}.txt : {len(domains)} domains")


if __name__ == "__main__":
    main()
