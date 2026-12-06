#!/bin/sh
# PostToolUse hook: 編集されたファイルを自動で lint / format する。
#   *.py: ruff check --fix → ruff format。残った違反は stderr + exit 2 で Claude に通知する。
#   *.md: prettier --write
# ruff の設定はファイル位置から解決される (nnsvs は nnsvs/pyproject.toml, 他は global)。
# venv の場所は uv が解決する (UV_PROJECT_ENVIRONMENT, OS ごとの bin/Scripts の違いを吸収)。
# --no-sync: 編集のたびに sync や C 拡張の再 build を起こさないため。

run() { uv run --no-sync --quiet --project "$CLAUDE_PROJECT_DIR" "$@"; }
file=$(sed -n 's/.*"file_path" *: *"\([^"]*\)".*/\1/p')
[ -f "$file" ] || exit 0

case "$file" in
*.py)
	run ruff check --fix --quiet "$file" >/dev/null 2>&1
	run ruff format --quiet "$file" >/dev/null 2>&1
	if ! out=$(run ruff check --output-format=concise --quiet "$file" 2>&1); then
		printf '%s に未解決の問題があります:\n%s\n' "$file" "$out" >&2
		exit 2
	fi
	;;
*.md)
	run npx --yes prettier@3 --write --log-level=warn "$file" >/dev/null || exit 1
	;;
esac
exit 0
