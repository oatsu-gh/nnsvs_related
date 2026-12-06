---
name: zone-identifier-clean
description: Windows からコピーしたときにできる `*:Zone.Identifier` ファイル (NTFS 代替データストリームの残骸) を探して削除する。user が Zone.Identifier の掃除を求めたときに使う。
---

# clean-zone-identifier

Windows (エクスプローラー、ブラウザのダウンロード) から WSL へファイルをコピーすると、`<name>:Zone.Identifier` という小さなファイルが一緒にできる。中身はダウンロード元の情報だけで、不要。

## 手順

1. 対象フォルダを決める。引数があればそれを使い、なければワークスペースのルート (`/home/oatsu/workspace/nnsvs_related`) にする。
2. 一覧を出す。`.git`、`.venv*`、`node_modules` は見ない。

   ```bash
   find <dir> \( -name .git -o -name '.venv*' -o -name node_modules \) -prune -o -type f -name '*:Zone.Identifier' -print
   ```

3. 0 件なら、そう報告して終わる。
4. 見つかったファイルのうち、git 管理下のもの (そのファイルの repo で `git ls-files --error-unmatch <file>` が成功するもの) は削除しない。commit 済みのファイルの扱いは user が決めるので、報告だけする。
5. 残りを削除する。user がこの skill を呼んだ時点で、削除は承認済みとする。

   ```bash
   rm -- <未追跡の Zone.Identifier ファイル...>
   ```

6. 削除した件数をフォルダごとの内訳つきで報告する。git 管理下で残したものがあれば、それも報告する。
