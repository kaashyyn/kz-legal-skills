#!/usr/bin/env python3
"""Печатает статью закона РК из локальной копии или ищет слово по закону.

Примеры:
  python3 article.py pd 8          — статья 8 закона о персональных данных
  python3 article.py pd 10-1       — статья 10-1
  python3 article.py ads --find "скрытая"   — все абзацы со словом
  python3 article.py ad-marking-rules       — акт целиком (для коротких актов без статей)
  python3 article.py ad-marking-rules 3     — пункт 3 акта, разбитого на пункты
  python3 article.py --list        — какие законы есть и их редакции
"""
import pathlib
import re
import sys

LAWS_DIRECTORY = pathlib.Path(__file__).resolve().parent.parent / "laws"
FOOTNOTE_PREFIX = "Сноска"
MAXIMUM_FIND_RESULTS = 40
MAXIMUM_WHOLE_ACT_CHARACTERS = 50_000


def read_law(law_id: str) -> str:
    path = LAWS_DIRECTORY / f"{law_id}.md"
    if not path.exists():
        sys.exit(f"Нет закона «{law_id}». Доступны: {', '.join(available_ids())}")
    return path.read_text(encoding="utf-8")


def available_ids() -> list[str]:
    return sorted(p.stem for p in LAWS_DIRECTORY.glob("*.md"))


def print_law_list() -> None:
    for law_id in available_ids():
        header = read_law(law_id).split("---")[1]
        title = re.search(r"title: (.*)", header).group(1)
        redaction = re.search(r"redaction: (.*)", header)
        print(f"{law_id:18} {title}  [редакция: {redaction.group(1) if redaction else 'см. файл'}]")


def article_text(law_text: str, number: str) -> str:
    # Берём последнее совпадение заголовка: первое — строка оглавления, последнее — полный текст.
    headers = list(re.finditer(r"(?m)^ *Статья (\d+(?:-\d+)?)\. ", law_text))
    matches = [index for index, header in enumerate(headers) if header.group(1) == number]
    if not matches:
        return ""
    index = matches[-1]
    end = headers[index + 1].start() if index + 1 < len(headers) else len(law_text)
    return law_text[headers[index].start():end].strip()


def point_text(law_text: str, number: str) -> str:
    # Подзаконные акты (правила, приказы) делятся на пункты «1.», «2.», а не на статьи.
    body = law_text.split("---", 2)[2]
    headers = list(re.finditer(r"(?m)^ *(\d+(?:-\d+)?)\. ", body))
    for index, header in enumerate(headers):
        if header.group(1) == number:
            end = headers[index + 1].start() if index + 1 < len(headers) else len(body)
            return body[header.start():end].strip()
    return ""


def has_articles(law_text: str) -> bool:
    return re.search(r"(?m)^ *Статья \d", law_text) is not None


def print_matches(law_text: str, phrase: str) -> None:
    current_article = "преамбула"
    found = 0
    for line in law_text.split("\n"):
        header = re.match(r" *Статья (\d+(?:-\d+)?)\. ", line)
        if header:
            current_article = header.group(1)
        if phrase.lower() in line.lower() and not line.strip().startswith(FOOTNOTE_PREFIX):
            print(f"[ст. {current_article}] {line.strip()}")
            found += 1
            if found >= MAXIMUM_FIND_RESULTS:
                print("… показаны первые совпадения, уточните фразу")
                return
    if not found:
        print("Совпадений нет.")


def main(arguments: list[str]) -> None:
    if not arguments or arguments[0] == "--list":
        print_law_list()
        return
    law_text = read_law(arguments[0])
    if len(arguments) >= 3 and arguments[1] == "--find":
        print_matches(law_text, " ".join(arguments[2:]))
        return
    if len(arguments) == 1:
        if len(law_text) > MAXIMUM_WHOLE_ACT_CHARACTERS:
            sys.exit(f"«{arguments[0]}» слишком большой, чтобы печатать целиком: укажите статью или --find.")
        print(law_text.split("---", 2)[2].strip())
        return
    if len(arguments) == 2:
        if has_articles(law_text):
            text = article_text(law_text, arguments[1])
            print(text or f"Статья {arguments[1]} не найдена в «{arguments[0]}».")
        else:
            text = point_text(law_text, arguments[1])
            print(text or f"Пункт {arguments[1]} не найден в «{arguments[0]}».")
        return
    sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
