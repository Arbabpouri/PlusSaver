🌐 **English** · [فارسی](README.fa.md)

# PlusSaver

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Telethon](https://img.shields.io/badge/Telethon-1.36.0-26A5E4?logo=telegram&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0.32-D71F00?logo=sqlalchemy&logoColor=white)

A multi-platform Telegram media downloader bot built with **Python**, **Telethon**, and **SQLAlchemy**, featuring media caching, group support, forced-join channel management, and an inline admin control panel.

![Admin Panel](admin_panel.png)

## ✨ Features

### User Features
- **Multi-Platform Media Downloads** (in private chats and Telegram groups):
  - **YouTube** (`youtube.com`, `youtu.be`): choose **Video** (`MP4`) or **Music** (`MP3`) via inline buttons.
  - **Instagram** (`instagram.com/p/...`, `/reel/...`, `/stories/...`): download posts, reels, and stories (video & photo).
  - **TikTok** (`tiktok.com`, `vm.tiktok.com`, `vt.tiktok.com`): download videos without watermark.
  - **SoundCloud** (`soundcloud.com`): download audio tracks as `MP3`.
  - **Spotify** (`open.spotify.com`, `spotify:`): download tracks as `MP3`.
  - **Pinterest** (`pinterest.com/pin/...`, `pin.it/...`): download pin images and videos.
- **Media Caching**: downloaded files are archived to a configured Telegram media channel (`MEDIAS_CHANNEL_ID`) and indexed in SQLite (`medias` table) so repeated link requests are delivered instantly without re-downloading.
- **Channel Join Verification**: checks membership in admin-configured sponsor channels before processing requests.

### Admin Panel (`/admin` or `/panel`)
- **Bot Statistics**: view total registered users and locked channels count.
- **Admin Management**: add, remove, and list administrators by numeric Telegram user ID (with protection for the creator ID).
- **User Management**: ban and unban users by numeric user ID.
- **Channel Management**: add forced-join channels (by forwarding a message from a channel where the bot is admin), view channel links, and delete channels. Automatically cleans up channels if the bot loses admin permissions and notifies the creator.
- **Messaging & Broadcast**: send a message to a specific user by numeric ID or broadcast to all registered users (with Telegram `FloodWaitError` handling).
- **Dynamic Settings**: update `/rules` text, `/help` text, and the support channel link directly from Telegram.

## 🛠️ Tech Stack

- **Language**: Python 3.10+ (uses structural pattern matching `match/case` and union type hints)
- **Telegram Client**: [Telethon](https://github.com/LonamiWebs/Telethon) `1.36.0`
- **Database / ORM**: SQLite + [SQLAlchemy](https://www.sqlalchemy.org/) `2.0.32`
- **Data Validation**: [Pydantic](https://docs.pydantic.dev/) `2.8.2`
- **HTTP & Parsing**: `aiohttp`, `requests`, `beautifulsoup4`, `soundcloud-lib`

## 📁 Project Structure

```text
PlusSaver/
├── admin_panel.png
├── requirements.txt
└── bot/
    ├── main.py                         # Entry point, event registration, DB/dir setup
    ├── config/
    │   ├── config.py                   # BotConfig credentials, IDs, and default texts
    │   └── strings.py                  # Bot messages and response templates
    └── modules/
        ├── regexs.py                   # URL pattern matchers for supported platforms
        ├── database/
        │   └── database.py             # SQLAlchemy models (User, Channel, Configs, Media)
        ├── downloaders/
        │   ├── base.py                 # BaseDownloader abstract class & download paths
        │   ├── shcemas.py              # Pydantic response schemas
        │   ├── youtube.py              # YouTube video/audio downloader
        │   ├── instagram.py            # Instagram post/reel/story downloader
        │   ├── tiktok.py               # TikTok no-watermark downloader
        │   ├── soundcloud.py           # SoundCloud MP3 downloader
        │   ├── spotify.py              # Spotify track downloader
        │   └── pinterest.py            # Pinterest image/video downloader
        └── handlers/
            ├── app.py                  # Telethon TelegramClient initialization
            ├── buttons.py              # Inline & URL keyboard definitions
            ├── handlers.py             # Message and callback query handlers
            ├── rules.py                # Access control filters (admin, ban, step state)
            └── step.py                 # Multi-step admin input state machine
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Arbabpouri/PlusSaver.git
cd PlusSaver
```

### 2. Create a virtual environment and install dependencies

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

> **Note:** `bot/modules/downloaders/instagram.py` also imports `shortuuid`. If it is not installed in your environment, install it with `pip install shortuuid`.

### 3. Configure the bot

Edit `bot/config/config.py` and set your Telegram API credentials, bot token, and IDs (see [Configuration](#-configuration)).

### 4. Run the bot

Run `main.py` from inside the `bot/` directory so relative imports, `database.db`, and `./download/` directories resolve properly:

```bash
cd bot
python main.py
```

On startup, `main.py` automatically creates `./download/{video,music,image}` and initializes `./database.db` with default admin and config rows if it does not already exist.

## ⚙️ Configuration

All settings are defined in `BotConfig` inside [bot/config/config.py](bot/config/config.py):

| Key | Description | Default / Example |
| --- | --- | --- |
| `SESSION_NAME` | Telethon session filename | `"PlusSaverSession"` |
| `API_ID` | Telegram API ID from [my.telegram.org](https://my.telegram.org) | `123` |
| `API_HASH` | Telegram API Hash from [my.telegram.org](https://my.telegram.org) | `""` |
| `BOT_TOKEN` | Bot token from [@BotFather](https://t.me/BotFather) | `""` |
| `BOT_USERNAME` | Bot username without `@` | `"PlusSaverBot"` |
| `DEFULT_ADMINS_USER_ID` | Set of initial admin numeric Telegram IDs | `{2056493966}` |
| `CREATOR_USER_ID` | Bot creator numeric Telegram ID (protected from removal) | `2056493966` |
| `SUPPORT_USERNAME` | Support Telegram username without `@` | `"Jarrare"` |
| `CREATOR_USERNAME` | Creator Telegram username without `@` | `"Jarrare"` |
| `DEFULT_SUPPORT_CHANNEL_URL` | Default support channel URL (`t.me/...`) | `"t.me/MohammadMahdiArbabpouri"` |
| `TEXT_LONG` | Maximum length for configurable help/rules texts | `3000` |
| `MEDIAS_CHANNEL_ID` | Telegram channel ID used to archive/cache downloaded media | `2232637889` |
| `DEFULT_RULES_TEXT` | Default `/rules` message text | Markdown string |
| `DEFULT_HELP_TEXT` | Default `/help` message text | Markdown string |

## 📖 Usage

### User Commands
- `/start` — Display the welcome message and "Add To Group" button (also clears active step state)
- `/help` — Show usage instructions and support channel button
- `/rules` — Show bot usage rules
- `/contacts_us` — Display a button to message support
- `/donate` — Show donation contact info
- `/creator` — Display the bot creator's Telegram link
- `/cancel` — Cancel an active multi-step input operation
- **Send any supported URL** (YouTube, Instagram, TikTok, SoundCloud, Spotify, or Pinterest) in private chat or a group where the bot is added to download the media.

### Admin Commands
- `/admin` or `/panel` — Open the inline admin panel (private chat, admin users only)
