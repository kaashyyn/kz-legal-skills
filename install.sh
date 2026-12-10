#!/usr/bin/env bash
# Устанавливает скиллы kz-legal для AI-агента, который читает папки со SKILL.md.
#
#   bash install.sh codex     — для Codex (кладёт в ~/.agents/skills и ~/.codex/skills)
#   bash install.sh claude    — для Claude Code без системы плагинов (~/.claude/skills)
#   bash install.sh <папка>   — для любого другого агента: в указанную папку скиллов
#
# Тексты законов и скрипт копируются один раз в ~/.kz-legal, а в SKILL.md
# относительные пути ../../ заменяются на этот адрес, поэтому скиллы работают
# из любой папки.
set -euo pipefail

REPOSITORY_DIRECTORY="$(cd "$(dirname "$0")" && pwd)"
PACKAGE_SOURCE="$REPOSITORY_DIRECTORY/plugins/kz-legal"
PACKAGE_TARGET="$HOME/.kz-legal"

case "${1:-}" in
  codex)  SKILL_DIRECTORIES=("$HOME/.agents/skills" "$HOME/.codex/skills") ;;
  claude) SKILL_DIRECTORIES=("$HOME/.claude/skills") ;;
  "")     echo "Укажите, для кого ставить: codex, claude или путь к папке скиллов." >&2; exit 1 ;;
  *)      SKILL_DIRECTORIES=("$1") ;;
esac

rm -rf "$PACKAGE_TARGET"
mkdir -p "$PACKAGE_TARGET"
cp -R "$PACKAGE_SOURCE/laws" "$PACKAGE_SOURCE/scripts" "$PACKAGE_TARGET/"
echo "Законы и скрипт: $PACKAGE_TARGET"

for skills_directory in "${SKILL_DIRECTORIES[@]}"; do
  mkdir -p "$skills_directory"
  for skill_source in "$PACKAGE_SOURCE"/skills/*/; do
    skill_name="$(basename "$skill_source")"
    skill_target="$skills_directory/$skill_name"
    rm -rf "$skill_target"
    mkdir -p "$skill_target"
    # ../../laws и ../../scripts → ~/.kz-legal/...; ../<скилл>/ → соседняя папка в той же директории скиллов.
    sed -e "s#\.\./\.\./#$PACKAGE_TARGET/#g" -e "s#\`\.\./\([a-z-]*\)/SKILL\.md\`#\`$skills_directory/\1/SKILL.md\`#g" \
      "$skill_source/SKILL.md" > "$skill_target/SKILL.md"
  done
  echo "Скиллы: $skills_directory"
done

echo "Готово. Перезапустите агента, чтобы он увидел новые скиллы."
