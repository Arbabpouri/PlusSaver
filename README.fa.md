🌐 [English](README.md) · **فارسی**

# PlusSaver

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Telethon](https://img.shields.io/badge/Telethon-1.36.0-26A5E4?logo=telegram&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0.32-D71F00?logo=sqlalchemy&logoColor=white)

ربات تلگرام دانلودر چندپلتفرمی توسعه‌یافته با **پایتون**، **Telethon** و **SQLAlchemy** با قابلیت کش کردن فایل‌ها، استفاده در گروه‌ها، مدیریت عضویت اجباری در کانال‌ها و پنل مدیریت شیشه‌ای.

![پنل ادمین](admin_panel.png)

## ✨ امکانات

### بخش کاربران
- **دانلود از پلتفرم‌های مختلف** (در چت خصوصی و گروه‌های تلگرام):
  - **یوتیوب (YouTube)** (`youtube.com`، `youtu.be`): انتخاب دریافت به صورت **ویدئو** (`MP4`) یا **موزیک** (`MP3`) با دکمه شیشه‌ای.
  - **اینستاگرام (Instagram)** (`instagram.com/p/...`، `/reel/...`، `/stories/...`): دانلود پست، ریلز و استوری (ویدئو و تصویر).
  - **تیک‌تاک (TikTok)** (`tiktok.com`، `vm.tiktok.com`، `vt.tiktok.com`): دانلود ویدئو بدون واترمارک.
  - **ساوندکلاد (SoundCloud)** (`soundcloud.com`): دانلود موزیک با فرمت `MP3`.
  - **اسپاتیفای (Spotify)** (`open.spotify.com`، `spotify:`): دانلود ترک‌ها با فرمت `MP3`.
  - **پینترست (Pinterest)** (`pinterest.com/pin/...`، `pin.it/...`): دانلود تصویر و ویدئوی پین‌ها.
- **کش کردن رسانه (Media Caching)**: فایل‌های دانلودشده در کانال آرشیو (`MEDIAS_CHANNEL_ID`) ذخیره و در دیتابیس SQLite (جدول `medias`) ثبت می‌شوند تا در درخواست‌های تکراری بدون دانلود مجدد ارسال شوند.
- **بررسی عضویت اجباری**: بررسی عضویت کاربر در کانال‌های قفل‌شده پیش از پردازش درخواست‌ها.

### پنل ادمین (`/admin` یا `/panel`)
- **آمار ربات**: مشاهده تعداد کاربران ثبت‌شده و تعداد کانال‌های قفل‌شده.
- **مدیریت ادمین‌ها**: افزودن، حذف و مشاهده لیست ادمین‌ها با آیدی عددی تلگرام (با محافظت از آیدی سازنده).
- **مدیریت کاربران**: بن و آنبن کردن کاربران با آیدی عددی.
- **مدیریت کانال‌ها**: افزودن کانال عضویت اجباری (با فوروارد یک پیام از کانالی که ربات در آن ادمین است)، مشاهده لینک کانال‌ها و حذف کانال. در صورت حذف دسترسی ادمین ربات از کانال، کانال به‌صورت خودکار حذف و به سازنده اطلاع داده می‌شود.
- **بخش ارسال پیام**: ارسال پیام به یک کاربر خاص با آیدی عددی یا ارسال همگانی به تمام کاربران (با مدیریت محدودیت `FloodWaitError` تلگرام).
- **تنظیمات پویا**: ویرایش متن قوانین (`/rules`)، متن راهنما (`/help`) و لینک کانال پشتیبانی مستقیماً از داخل ربات.

## 🛠️ فناوری‌های استفاده‌شده

- **زبان**: Python 3.10+ (استفاده از `match/case` و type hints مدرن)
- **کتابخانه تلگرام**: [Telethon](https://github.com/LonamiWebs/Telethon) `1.36.0`
- **دیتابیس / ORM**: SQLite + [SQLAlchemy](https://www.sqlalchemy.org/) `2.0.32`
- **اعتبارسنجی داده**: [Pydantic](https://docs.pydantic.dev/) `2.8.2`
- **درخواست‌های وب و پردازش HTML**: `aiohttp`، `requests`، `beautifulsoup4`، `soundcloud-lib`

## 📁 ساختار پروژه

```text
PlusSaver/
├── admin_panel.png
├── requirements.txt
└── bot/
    ├── main.py                         # نقطه ورود، ثبت هندلرها، ساخت پوشه‌ها و دیتابیس
    ├── config/
    │   ├── config.py                   # تنظیمات BotConfig، توکن‌ها، آیدی‌ها و متون پیش‌فرض
    │   └── strings.py                  # پیام‌ها و قالب متون ربات
    └── modules/
        ├── regexs.py                   # الگوهای Regex برای تشخیص لینک پلتفرم‌ها
        ├── database/
        │   └── database.py             # مدل‌های SQLAlchemy (User، Channel، Configs، Media)
        ├── downloaders/
        │   ├── base.py                 # کلاس پایه BaseDownloader و مسیرهای ذخیره
        │   ├── shcemas.py              # مدل‌های خروجی Pydantic
        │   ├── youtube.py              # دانلودر ویدئو و صدای یوتیوب
        │   ├── instagram.py            # دانلودر پست، ریلز و استوری اینستاگرام
        │   ├── tiktok.py               # دانلودر ویدئوی تیک‌تاک بدون واترمارک
        │   ├── soundcloud.py           # دانلودر موزیک ساوندکلاد
        │   ├── spotify.py              # دانلودر ترک اسپاتیفای
        │   └── pinterest.py            # دانلودر تصویر و ویدئوی پینترست
        └── handlers/
            ├── app.py                  # راه‌اندازی TelegramClient در Telethon
            ├── buttons.py              # دکمه‌های شیشه‌ای و لینکی
            ├── handlers.py             # هندلرهای پیام و دکمه‌های شیشه‌ای
            ├── rules.py                # فیلترهای دسترسی (ادمین، بن، وضعیت مرحله)
            └── step.py                 # مدیریت مراحل ورودی چندمرحله‌ای ادمین
```

## 🚀 راه‌اندازی و نصب

### ۱. کلون کردن مخزن

```bash
git clone https://github.com/Arbabpouri/PlusSaver.git
cd PlusSaver
```

### ۲. ساخت محیط مجازی و نصب پیش‌نیازها

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

> **نکته:** ماژول `bot/modules/downloaders/instagram.py` از پکیج `shortuuid` نیز استفاده می‌کند. در صورت نبودن آن در محیط خود، با دستور `pip install shortuuid` نصب کنید.

### ۳. پیکربندی ربات

فایل `bot/config/config.py` را باز کرده و مقادیر API تلگرام، توکن ربات و آیدی‌ها را تنظیم کنید (بخش [تنظیمات](#%EF%B8%8F-%D8%AA%D9%86%D8%B8%DB%8C%D9%85%D8%A7%D8%AA) را ببینید).

### ۴. اجرای ربات

فایل `main.py` را از داخل پوشه `bot/` اجرا کنید تا importهای نسبی، فایل `database.db` و پوشه‌های `./download/` به‌درستی ساخته شوند:

```bash
cd bot
python main.py
```

در اولین اجرا، `main.py` به‌صورت خودکار پوشه‌های `./download/{video,music,image}` را ساخته و فایل `./database.db` را همراه با ادمین‌ها و تنظیمات پیش‌فرض مقداردهی می‌کند.

## ⚙️ تنظیمات

تمامی تنظیمات در کلاس `BotConfig` داخل فایل [bot/config/config.py](bot/config/config.py) قرار دارند:

| کلید | توضیحات | مقدار پیش‌فرض / نمونه |
| --- | --- | --- |
| `SESSION_NAME` | نام فایل سشن Telethon | `"PlusSaverSession"` |
| `API_ID` | شناسه API دریافتی از [my.telegram.org](https://my.telegram.org) | `123` |
| `API_HASH` | هش API دریافتی از [my.telegram.org](https://my.telegram.org) | `""` |
| `BOT_TOKEN` | توکن ربات دریافتی از [@BotFather](https://t.me/BotFather) | `""` |
| `BOT_USERNAME` | یوزرنیم ربات بدون `@` | `"PlusSaverBot"` |
| `DEFULT_ADMINS_USER_ID` | مجموعه آیدی‌های عددی ادمین‌های اولیه | `{2056493966}` |
| `CREATOR_USER_ID` | آیدی عددی سازنده ربات (محافظت‌شده در برابر حذف) | `2056493966` |
| `SUPPORT_USERNAME` | یوزرنیم پشتیبانی بدون `@` | `"Jarrare"` |
| `CREATOR_USERNAME` | یوزرنیم سازنده بدون `@` | `"Jarrare"` |
| `DEFULT_SUPPORT_CHANNEL_URL` | لینک پیش‌فرض کانال پشتیبانی (`t.me/...`) | `"t.me/MohammadMahdiArbabpouri"` |
| `TEXT_LONG` | حداکثر طول متن قوانین و راهنما | `3000` |
| `MEDIAS_CHANNEL_ID` | آیدی عددی کانال آرشیو برای کش کردن فایل‌های دانلودشده | `2232637889` |
| `DEFULT_RULES_TEXT` | متن پیش‌فرض دستور `/rules` | متن Markdown |
| `DEFULT_HELP_TEXT` | متن پیش‌فرض دستور `/help` | متن Markdown |

## 📖 نحوه استفاده

### دستورات کاربری
- `/start` — نمایش پیام خوش‌آمدگویی و دکمه افزودن به گروه (همچنین عملیات در حال انتظار را پاک می‌کند)
- `/help` — نمایش راهنمای استفاده و دکمه کانال پشتیبانی
- `/rules` — نمایش قوانین استفاده از ربات
- `/contacts_us` — نمایش دکمه ارتباط با ادمین
- `/donate` — نمایش اطلاعات تماس برای حمایت مالی
- `/creator` — نمایش لینک تلگرام سازنده ربات
- `/cancel` — لغو عملیات چندمرحله‌ای فعال
- **ارسال لینک معتبر** (یوتیوب، اینستاگرام، تیک‌تاک، ساوندکلاد، اسپاتیفای یا پینترست) در چت خصوصی یا گروهی که ربات در آن عضو است برای دریافت فایل.

### دستورات ادمین
- `/admin` یا `/panel` — باز کردن پنل مدیریت شیشه‌ای (فقط در چت خصوصی و برای ادمین‌ها)
