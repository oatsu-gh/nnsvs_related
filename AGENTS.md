# CLAUDE.md

## General Rules

- ユーザーとの会話は日本語で行うこと。ただし、英単語やカタカナの使用は許可する。
- 新規作成するフォルダやファイル名は snake_case_style とすること。
- python の実行環境は project の uv を使うこと。
- すべてのコードやドキュメントは、可能な限り簡潔かつ明瞭にすること。
- 通信切断に備えて、適宜 TODO.md を更新すること。
- Trunk Based Development 手法を採用すること。

## Coding Rules

- nnsvs や wavehax や pyllsm2 など、入手したライブラリ自体の変更は最小限にすること。
- 新たに作成したコードは ruff と ty でチェックし、エラーをすべて解消させること。
  - skill `python-check` を使用してください。

## Job Distribution

- メイン会話の Opus または Fable はマネージャーとして他モデルの指揮に専念し、並列で作業を進めさせること。
- 単独ファイルの編集や lint の修正など、機械的な作業は Haiku に任せること。
- サブエージェントの既定は Sonnet とする。調査・点検・統計・設定の移植・その他の実装も Sonnet に任せること。
- 設計判断を伴う大きな実装など、Sonnet では難しいまたは Sonnet が失敗した作業は Opus に任せること。
- エージェント間の会話はトークンを節約すること。

## Other

- 一時ファイルは `.temp/` に置いてください。
  - 頻繁に作成・削除すると vscode や windows のエクスプローラーがチカチカするため。
