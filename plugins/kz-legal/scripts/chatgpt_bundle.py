#!/usr/bin/env python3
"""Собирает тексты актов в 13 тематических файлов для ChatGPT (Custom GPT, Projects) и Claude.ai Projects.

У Custom GPT лимит 20 файлов знаний, поэтому акты объединены по темам. Внутри файла
каждый акт начинается со строки «===== АКТ: <id> — <название> (редакция …) =====».

  python3 chatgpt_bundle.py [папка]   — по умолчанию ./kz-legal-chatgpt
"""
import pathlib
import re
import sys

LAWS_DIRECTORY = pathlib.Path(__file__).resolve().parent.parent / "laws"
BUNDLES = {
    "01-civil-code": ["gk-general", "gk-special"],
    "02-business": ["entrepreneur", "llp", "jsc", "registration", "venture"],
    "03-tax-code": ["tax"],
    "04-labor-social": ["labor", "social"],
    "05-koap-fines": ["koap"],
    "06-digital-ip-consumers": ["digital", "pd", "ai", "platforms", "ads", "ad-marking-rules", "consumer",
                                "copyright", "patent", "trademarks", "payments", "currency", "languages"],
    "07-civil-admin-procedure": ["gpk", "appk"],
    "08-criminal": ["uk", "upk", "uik"],
    "09-family-health": ["family", "health"],
    "10-customs": ["customs"],
    "11-budget-construction": ["budget", "construction"],
    "12-land-water-forest": ["land", "water", "forest"],
    "13-ecology-subsoil": ["eco", "subsoil"],
}


def header_field(text: str, name: str) -> str:
    match = re.search(rf"(?m)^{name}: (.*)$", text.split("---")[1])
    return match.group(1).strip() if match else ""


def main() -> None:
    target = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "kz-legal-chatgpt")
    target.mkdir(parents=True, exist_ok=True)
    bundled = set()
    for bundle_name, law_ids in BUNDLES.items():
        parts = []
        for law_id in law_ids:
            text = (LAWS_DIRECTORY / f"{law_id}.md").read_text(encoding="utf-8")
            body = text.split("---", 2)[2].strip()
            title = header_field(text, "title")
            redaction = header_field(text, "redaction") or "см. текст"
            parts.append(f"===== АКТ: {law_id} — {title} (редакция {redaction}; "
                         f"источник {header_field(text, 'official')}) =====\n\n{body}\n")
            bundled.add(law_id)
        (target / f"{bundle_name}.md").write_text("\n\n".join(parts), encoding="utf-8")
        print(f"{bundle_name}.md: {', '.join(law_ids)}")
    missing = sorted({p.stem for p in LAWS_DIRECTORY.glob("*.md")} - bundled)
    if missing:
        sys.exit(f"Акты не попали в сборку: {', '.join(missing)}")


if __name__ == "__main__":
    main()
