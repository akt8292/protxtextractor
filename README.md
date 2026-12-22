# protxtextractor

Telegram bot built with Pyrogram for extracting videos and PDFs from `.txt` link lists.

## Required Environment Variables

Copy `.env.example` to `.env` (or configure these in your host's dashboard):

| Variable | Required | Description |
| :--- | :---: | :--- |
| `API_ID` | Yes | Telegram API ID from https://my.telegram.org/apps |
| `API_HASH` | Yes | Telegram API Hash from https://my.telegram.org/apps |
| `BOT_TOKEN` | Yes | Bot token from `@BotFather` |
| `OWNER` | Yes | Your numeric Telegram user ID (automatically added to admin list) |
| `ADMINS` | No | Comma-separated numeric Telegram user IDs allowed to use `/luci` and `/admin` |
| `LOG` | No | Log channel ID |
| `PASS_DB` | No | Database password/ID if used |
| `PORT` | No | Port (default `8080`) |
| `PW_TOKEN` | No | Bearer token for Penpencil MPD key requests |
| `CLASSPLUS_TOKEN` | No | Access token for Classplus signed URL requests |

## Commands

- `/start` — Check if the bot is online
- `/luci` — Download videos/PDFs from a `.txt` file (`Name://URL` per line)
- `/admin` — Convert an HTML table file to `.txt`
- `/myplan` — Check admin authorization status
- `/logs` — Fetch `Assist.txt` logs
- `/stop` / `/restart` — Stop or restart the bot

## Run with Docker

```bash
docker build -t protxtextractor .
docker run --env-file .env protxtextractor
```

## Notes

- Never commit `.env` or hardcode tokens in `config.py`.
- `N_m3u8DL-RE.exe` is a Windows binary and will not run natively inside Linux/Docker containers without a Linux binary replacement.
