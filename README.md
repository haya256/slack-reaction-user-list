# slack-reaction-user-list

Slack の特定の投稿に付いた絵文字リアクションについて、各絵文字ごとにリアクションしたユーザーの表示名一覧を取得する CLI ツールです。

Python 標準ライブラリのみで動作し、外部パッケージのインストールは不要です。

## 必要なもの

- Python 3.10+
- Slack Bot Token（`xoxb-...`）
  - 必要なスコープ: `reactions:read`, `users:read`

## セットアップ

1. [Slack API](https://api.slack.com/apps) でアプリを作成
2. Bot Token Scopes に `reactions:read` と `users:read` を追加
3. ワークスペースにインストールし、Bot User OAuth Token を取得
4. 対象チャンネルにボットを招待（`/invite @アプリ名`）

## 使い方

```bash
export SLACK_TOKEN="xoxb-your-token-here"
python reaction_users.py "https://your-workspace.slack.com/archives/C.../p..."
```

## 出力例

```
Reactions on: https://your-workspace.slack.com/archives/C.../p...

:+1: (3)
  - Alice
  - Bob
  - Charlie

:tada: (1)
  - Dave
```

## License

MIT
