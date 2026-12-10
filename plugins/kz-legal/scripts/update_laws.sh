#!/usr/bin/env bash
# Показывает, обновилась ли редакция актов на зеркале zakon.uchet.kz по сравнению с локальной копией.
# Сам файлы не перезаписывает: новую редакцию нужно скачать, очистить и прочитать глазами.
set -euo pipefail
LAWS_DIRECTORY="$(cd "$(dirname "$0")/../laws" && pwd)"
for law_file in "$LAWS_DIRECTORY"/*.md; do
  mirror_url=$(sed -n 's/^mirror: //p' "$law_file")
  local_redaction=$(sed -n 's/^redaction: //p' "$law_file")
  case "$mirror_url" in https://zakon.uchet.kz/*) ;; *) echo "$(basename "$law_file"): проверить вручную ($mirror_url)"; continue ;; esac
  remote_redaction=$(curl -sL -A "Mozilla/5.0" "$mirror_url" | grep -o 'с изменениями на: [0-9.]*' | head -1 | sed "s/.*: //" || true)
  if [ "$remote_redaction" = "$local_redaction" ]; then
    echo "$(basename "$law_file"): актуально ($local_redaction)"
  else
    echo "$(basename "$law_file"): ЕСТЬ НОВАЯ РЕДАКЦИЯ — локально $local_redaction, на зеркале ${remote_redaction:-не удалось прочитать}"
  fi
done
