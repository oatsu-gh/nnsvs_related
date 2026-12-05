#!/bin/sh
# PostToolUse hook: 編集されたファイルを自動で lint / format する。
#   *.py: ruff check --fix → ruff format。残った違反は stderr + exit 2 で Claude に通知する。
#   *.md: prettier --write
# ruff の設定はファイル位置から解決される (nnsvs は nnsvs/pyproject.toml, 他は global)。

# venv: WSL は .venv/bin、Windows は UV_PROJECT_ENVIRONMENT (.venv-win) の Scripts
venv="$CLAUDE_PROJECT_DIR/${UV_PROJECT_ENVIRONMENT:-.venv}"
bin="$venv/bin"
[ -d "$bin" ] || bin="$venv/Scripts"
export PATH="$bin:$PATH"
file=$(sed -n 's/.*"file_path" *: *"\([^"]*\)".*/\1/p')
[ -f "$file" ] || exit 0

case "$file" in
*.py)
	"$bin/ruff" check --fix --quiet "$file" >/dev/null 2>&1
	"$bin/ruff" format --quiet "$file" >/dev/null 2>&1
	if ! out=$("$bin/ruff" check --output-format=concise --quiet "$file" 2>&1); then
		printf '%s に未解決の問題があります:\n%s\n' "$file" "$out" >&2
		exit 2
	fi
	;;
*.md)
	"$bin/npx" --yes prettier@3 --write --log-level=warn "$file" >/dev/null || exit 1
	;;
esac
exit 0
