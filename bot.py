"""
AI ছবি বানানোর Telegram Bot
============================
তুমি লেখা দিলে বট AI দিয়ে ছবি বানিয়ে দেবে।
ছবি পাঠালে, তার ক্যাপশনে কী বানাতে চাও লিখে দিলে,
বট ওই লেখা দিয়ে নতুন AI ছবি বানাবে।

গুরুত্বপূর্ণ সত্য (আগেই জেনে রাখো):
  * আসল ছবি লাগবে না — সব ছবি AI দিয়ে নতুন করে বানানো হয়।
  * পাঠানো ছবিটা সরাসরি এডিট হয় না — Pollinations-এর ফ্রি
    সার্ভিসে লেখা (prompt) দিয়েই ছবি বানানো হয়, ছবি দিয়ে নয়।
    তাই ছবির সাথে ক্যাপশনে লিখে দিতে হবে কী বানাতে চাও।
  * কারো আসল চেহারা কপি করে ছবি বানানো যাবে না।
  * ছবি বানায় Pollinations (ফ্রি, কোনো চাবি/API key লাগে না):
    https://image.pollinations.ai/prompt/{লেখা}
  * ফ্রি নিয়ম: একবারে ১টা ছবি, ২টা ছবির মাঝে কমপক্ষে ৪৫ সেকেন্ড
    গ্যাপ লাগে। তাই বট নিজেই ৪৫ সেকেন্ডের কমে আবার বানাবে না —
    কম সময়ে চাইলে "একটু অপেক্ষা করো" বলবে।
  * ফ্রি ছবিতে কোণায় ছোট Pollinations লোগো থাকতে পারে,
    আর ছবির সাইজ সর্বোচ্চ ৭৬৮x৭৬৮।

মেনু:
  🎨 ছবি বানাও, 📥 ভিডিও ডাউনলোড, ℹ️ কীভাবে কাজ করে, 🛟 সাপোর্ট

ব্যবহার:
  * লেখা পাঠাও, যেমন: "সূর্যাস্তের উপর মসজিদ"
  * সাইজ বেছে নাও: বর্গা / চওড়া / লম্বা
  * ছবি এলে "🔁 নতুন করে বানাও" চাপলে একই লেখায় নতুন ছবি আসবে।
  * ভিডিও লিংক পাঠাও (YouTube / TikTok / Facebook / Instagram) — বট ভিডিওটা
    ডাউনলোড করে পাঠিয়ে দেবে। ৫০ MB-এর বড় ভিডিও Telegram দিয়ে
    পাঠানো যায় না; একবারে ১টা ভিডিও ডাউনলোড হয়।

Render FREE Web Service-এ চলে: $PORT-এ Flask health server।
কোনো ডাটাবেস লাগে না — শুধু ছবির সংখ্যা গোনা হয়।

================ SETUP গাইড (এই ফাইলের ভেতরেই সব আছে) ================
আর আলাদা কোনো ফাইল লাগবে না — শুধু এই bot.py আর requirements.txt,
এই দুইটাই GitHub-এ আপলোড দিলেই হবে।

১. বট তৈরি — @BotFather:
   - Telegram-এ @BotFather খুলে /newbot লিখুন।
   - বটের নাম: যা খুশি, যেমন: AI Image Bot
   - Username: যা খালি আছে, সেটাই নিন।
   - BotFather যে token দেবে, সেটা কপি করে রাখুন (কাউকে দেখাবেন না)।
   - নিজের Telegram numeric ID নিন: @userinfobot-কে /start লিখলে ID দেখাবে।

২. GitHub-এ আপলোড:
   - নতুন repository বানান।
   - শুধু ২টা ফাইল আপলোড করুন: bot.py আর requirements.txt।
   - requirements.txt-এ python-telegram-bot==22.6 আছে — এটাই রাখবেন।

৩. Render-এ Deploy (Free):
   - render.com → New + → Web Service → GitHub repo সিলেক্ট করুন।
   - Runtime: Python 3
   - Build Command: pip install -r requirements.txt
   - Start Command: python bot.py
   - Plan: Free
   - Environment Variables-এ এগুলো বসান (token কখনো ফাইলে লিখবেন না):
       BOT_TOKEN = BotFather-এর token
       ADMIN_ID  = আপনার Telegram numeric ID
   - Deploy চাপুন। লগে "AI Image Bot cholche..." দেখা গেলে বট চালু।

৪. টেস্ট:
   - Telegram-এ বট খুলে /start লিখুন।
   - "সূর্যাস্তের উপর মসজিদ" লিখে পাঠান, সাইজ বেছে নিন।
   - ১ মিনিটের মধ্যে ছবি আসার কথা। না এলে /start দিয়ে আবার চেষ্টা করুন।

লোকালে চালাতে চাইলে:
  pip install -r requirements.txt
  BOT_TOKEN=... ADMIN_ID=... python bot.py
"""

import asyncio
import html
import io
import logging
import os
import random
import re
import shutil
import tempfile
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

try:
    import yt_dlp
except ImportError:  # requirements.txt-এ yt-dlp না থাকলে ছবির বট তবুও চলবে
    yt_dlp = None

from flask import Flask
from telegram import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
    Update,
)
from telegram.ext import (
    ApplicationBuilder,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# ---------------- Config (env থেকে, file-এ কখনো টোকেন লিখবে না) ----------------

BOT_TOKEN = os.environ.get("BOT_TOKEN", "")
ADMIN_ID = os.environ.get("ADMIN_ID", "")
BOT_NAME = os.environ.get("BOT_NAME", "AI Image Bot")

# Pollinations ফ্রি নিয়ম: ২টা ছবির মাঝে কমপক্ষে ৪৫ সেকেন্ড।
MIN_GAP_SECONDS = 45
# ছবির সাইজ (ফ্রি-তে সর্বোচ্চ ৭৬৮x৭৬৮ এলাকা)।
SIZES = {
    "square": ("বর্গা ⬜", 768, 768),
    "wide": ("চওড়া ↔️", 768, 432),
    "tall": ("লম্বা ↕️", 432, 768),
}

# ভিডিও ডাউনলোড: Telegram Bot API-তে ফাইল পাঠানোর সীমা ৫০ MB।
MAX_VIDEO_BYTES = 49 * 1024 * 1024
VIDEO_URL_RE = re.compile(
    r"https?://(?:www\.|m\.|vm\.|vt\.)?"
    r"(?:youtube\.com|youtu\.be|tiktok\.com|facebook\.com|fb\.watch|instagram\.com)\S*",
    re.IGNORECASE,
)
# একবারে ১টা ভিডিও ডাউনলোড (Render free-তে বেশি চাপ পড়বে না)।
_download_lock = asyncio.Lock()

WAITING_SUPPORT = "waiting_support"

MAIN_MENU = ReplyKeyboardMarkup(
    [
        [KeyboardButton("🎨 ছবি বানাও")],
        [KeyboardButton("📥 ভিডিও ডাউনলোড")],
        [KeyboardButton("ℹ️ কীভাবে কাজ করে"), KeyboardButton("🛟 সাপোর্ট")],
    ],
    resize_keyboard=True,
)

# একবারে ১টা ছবি বানানো হবে (Pollinations ফ্রি নিয়ম)।
_generate_lock = asyncio.Lock()
_last_generate_at = 0.0
_total_images = 0


def admin_id_int():
    try:
        return int(ADMIN_ID)
    except (TypeError, ValueError):
        return None


def is_admin(user_id):
    admin = admin_id_int()
    return admin is not None and user_id == admin


def esc(value):
    return html.escape(str(value), quote=False)


def customer_label(user):
    if user.username:
        return f"{user.full_name} (@{user.username})"
    return user.full_name


def size_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("⬜ বর্গা", callback_data="size:square")],
        [InlineKeyboardButton("↔️ চওড়া", callback_data="size:wide")],
        [InlineKeyboardButton("↕️ লম্বা", callback_data="size:tall")],
    ])


def regenerate_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🔁 নতুন করে বানাও", callback_data="regen")],
    ])


def welcome_text():
    return (
        f"👋 স্বাগতম! {BOT_NAME}-এ।\n\n"
        "লেখা দিলেই আমি AI দিয়ে ছবি বানিয়ে দেব — আসল ছবি লাগবে না।\n\n"
        "যেমন লিখে পাঠাও:\n"
        "• সূর্যাস্তের উপর মসজিদ\n"
        "• গ্রামের চায়ের দোকান, বৃষ্টির দিন\n"
        "• লাল গোলাপ ফুলের বাগান\n\n"
        "ছবি পাঠালে তার ক্যাপশনে লিখে দাও কী বানাতে চাও —\n"
        "আমি ওই লেখা দিয়ে নতুন AI ছবি বানাব। পাঠানো ছবিটা\n"
        "সরাসরি এডিট হয় না, এটা মনে রেখো।\n\n"
        "📥 ভিডিও ডাউনলোড: YouTube, TikTok, Facebook বা Instagram-এর\n"
        "ভিডিও লিংক পাঠালে আমি ভিডিওটা ডাউনলোড করে দেব।\n"
        "(৫০ MB-এর বড় ভিডিও Telegram দিয়ে পাঠানো যায় না।)\n\n"
        "⏳ ফ্রি সার্ভিসে ২টা ছবির মাঝে ৪৫ সেকেন্ড গ্যাপ লাগে।"
    )


def how_text():
    return (
        "ℹ️ কীভাবে কাজ করে\n\n"
        "১️⃣ লেখা পাঠাও — কীসের ছবি চাও, সেটা লিখে দাও।\n"
        "২️⃣ সাইজ বেছে নাও — বর্গা / চওড়া / লম্বা।\n"
        "৩️⃣ বট Pollinations (ফ্রি, চাবি লাগে না) থেকে\n"
        "    AI ছবি বানিয়ে তোমাকে পাঠিয়ে দেবে।\n\n"
        "• ছবি পাঠালে: ক্যাপশনে কী বানাতে চাও লিখতে হবে।\n"
        "  শুধু ছবি পাঠালে বট জিজ্ঞেস করবে কী বানাতে চাও।\n"
        "• একই লেখায় নতুন ছবি চাইলে \"🔁 নতুন করে বানাও\" চাপো।\n"
        "• কারো আসল চেহারা কপি করে ছবি বানানো যাবে না।\n"
        "• ফ্রি ছবিতে কোণায় ছোট লোগো থাকতে পারে।\n\n"
        "📥 ভিডিও ডাউনলোড\n\n"
        "১️⃣ YouTube / TikTok / Facebook / Instagram ভিডিওর লিংক পাঠাও।\n"
        "২️⃣ বট ভিডিওটা ডাউনলোড করে তোমাকে পাঠিয়ে দেবে।\n\n"
        "• ৫০ MB-এর বড় ভিডিও Telegram দিয়ে পাঠানো যায় না।\n"
        "• একবারে ১টা ভিডিও ডাউনলোড হয়।\n"
        "• মাঝে মাঝে YouTube সার্ভার থেকে ডাউনলোড আটকে দেয় —\n"
        "  তখন \"ডাউনলোড করা যায়নি\" লিখবে, পরে আবার চেষ্টা করো।\n"
        "• Instagram-এর কিছু ভিডিও লগইন ছাড়া ডাউনলোড হয় না।"
    )


# ---------------- Pollinations ----------------

def build_image_url(prompt, size_key, seed):
    label, width, height = SIZES[size_key]
    encoded = urllib.parse.quote(prompt, safe="")
    url = (
        f"https://image.pollinations.ai/prompt/{encoded}"
        f"?width={width}&height={height}&seed={seed}&model=flux&safe=true"
    )
    return url


def fetch_image(prompt, size_key, seed):
    """ছবি ডাউনলোড করো (blocking — thread-এ চালানো হয়)।

    Returns (bytes, None) সফল হলে, (None, কারণ) ব্যর্থ হলে।
    """
    url = build_image_url(prompt, size_key, seed)
    req = urllib.request.Request(url, headers={"User-Agent": "TelegramBot/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = resp.read()
            ctype = resp.headers.get("Content-Type", "")
            if "image" not in ctype:
                return None, "not_image"
            if len(data) < 5000:
                return None, "too_small"
            return data, None
    except urllib.error.HTTPError as exc:
        if exc.code == 402:
            retry = exc.headers.get("Retry-After", "")
            return None, f"rate_limited:{retry}"
        return None, f"http_{exc.code}"
    except Exception as exc:
        logger.warning("Pollinations fetch failed: %s", exc)
        return None, "network"


async def generate_and_send(update, context, prompt, size_key):
    """৪৫ সেকেন্ডের গ্যাপ মেনে ছবি বানিয়ে পাঠাও।"""
    global _last_generate_at, _total_images
    chat_id = update.effective_chat.id

    async with _generate_lock:
        now = time.monotonic()
        wait = MIN_GAP_SECONDS - (now - _last_generate_at)
        if wait > 0:
            await context.bot.send_message(
                chat_id=chat_id,
                text=f"⏳ ফ্রি সার্ভিসে একটু অপেক্ষা করতে হবে — {int(wait)} সেকেন্ড পর আবার চেষ্টা করো।",
                reply_markup=MAIN_MENU,
            )
            return
        _last_generate_at = time.monotonic()
        seed = random.randint(1, 999999)
        status_msg = await context.bot.send_message(
            chat_id=chat_id, text="🎨 ছবি বানাচ্ছি, একটু অপেক্ষা করো..."
        )
        data, error = await asyncio.to_thread(fetch_image, prompt, size_key, seed)

    if error:
        if error.startswith("rate_limited"):
            text = (
                "⏳ ফ্রি সার্ভিস এখন ব্যস্ত — একটু পরে আবার চেষ্টা করো "
                "(৪৫ সেকেন্ড অপেক্ষা করে আবার লিখে পাঠাও)।"
            )
        else:
            text = (
                "❌ ছবি বানানো যায়নি — সার্ভিসে সমস্যা হচ্ছে। "
                "একটু পরে আবার চেষ্টা করো।"
            )
        await status_msg.edit_text(text)
        return

    _total_images += 1
    context.user_data["last_prompt"] = prompt
    context.user_data["last_size"] = size_key
    try:
        await status_msg.delete()
    except Exception:
        pass
    await context.bot.send_photo(
        chat_id=chat_id,
        photo=io.BytesIO(data),
        caption=f"🎨 {prompt}",
        reply_markup=regenerate_keyboard(),
    )


# ---------------- ভিডিও ডাউনলোড (YouTube / TikTok / Facebook / Instagram) ----------------

def download_video(url):
    """ভিডিও ডাউনলোড করো (blocking — thread-এ চালানো হয়)।

    Returns (tmpdir, filepath, title, error):
    সফল হলে error None; ব্যর্থ হলে filepath None।
    """
    if yt_dlp is None:
        return None, None, None, "no_ytdlp"
    tmpdir = tempfile.mkdtemp(prefix="vid_")
    ydl_opts = {
        # একটাই ফাইলে MP4 — ffmpeg ছাড়াই চলে (Render free-তে ffmpeg নেই)।
        "format": "b[ext=mp4][filesize<49M]/b[filesize<49M]/18",
        "outtmpl": os.path.join(tmpdir, "%(title).80s.%(ext)s"),
        "noplaylist": True,
        "quiet": True,
        "no_warnings": True,
        "socket_timeout": 60,
        "retries": 2,
        "restrictfilenames": True,
        # YouTube সার্ভার-IP থেকে ডাউনলোড আটকে দেয়; Android client
        # ব্যবহার করলে সাধারণত আটকায় না (পরীক্ষা করে দেখা)।
        "extractor_args": {"youtube": {"player_client": ["android"]}},
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            title = (info or {}).get("title") or "video"
        files = [
            os.path.join(tmpdir, f)
            for f in os.listdir(tmpdir)
            if os.path.isfile(os.path.join(tmpdir, f))
        ]
        if not files:
            shutil.rmtree(tmpdir, ignore_errors=True)
            return None, None, None, "no_file"
        path = max(files, key=os.path.getsize)
        if os.path.getsize(path) > MAX_VIDEO_BYTES:
            shutil.rmtree(tmpdir, ignore_errors=True)
            return None, None, None, "too_big"
        return tmpdir, path, title, None
    except yt_dlp.utils.DownloadError as exc:
        shutil.rmtree(tmpdir, ignore_errors=True)
        logger.warning("Video download failed: %s", exc)
        return None, None, None, "download_error"
    except Exception as exc:
        shutil.rmtree(tmpdir, ignore_errors=True)
        logger.warning("Video download failed: %s", exc)
        return None, None, None, "network"


async def download_and_send_video(update, context, url):
    """লিংক থেকে ভিডিও ডাউনলোড করে পাঠাও।"""
    chat_id = update.effective_chat.id
    async with _download_lock:
        status_msg = await context.bot.send_message(
            chat_id=chat_id, text="⬇️ ভিডিও ডাউনলোড করছি, একটু অপেক্ষা করো..."
        )
        tmpdir, path, title, error = await asyncio.to_thread(download_video, url)
        if error:
            if error == "no_ytdlp":
                text = (
                    "❌ ভিডিও ডাউনলোড এখনো চালু হয়নি — requirements.txt-এ "
                    "yt-dlp যোগ করে আবার deploy করতে হবে।"
                )
            elif error == "too_big":
                text = (
                    "❌ ভিডিওটা ৫০ MB-এর বেশি বড় — Telegram দিয়ে এত বড় "
                    "ভিডিও পাঠানো যায় না। ছোট ভিডিওর লিংক পাঠাও।"
                )
            elif error == "download_error":
                text = (
                    "❌ এই ভিডিওটা ডাউনলোড করা যায়নি — লিংকটা ঠিক আছে কি না "
                    "দেখো, অথবা সাইটটা সার্ভার থেকে ডাউনলোড আটকে দিয়েছে। "
                    "পরে আবার চেষ্টা করো।"
                )
            else:
                text = "❌ ভিডিও ডাউনলোড করা যায়নি — একটু পরে আবার চেষ্টা করো।"
            await status_msg.edit_text(text)
            return
        try:
            with open(path, "rb") as video_file:
                await context.bot.send_video(
                    chat_id=chat_id,
                    video=video_file,
                    caption=f"📥 {title}",
                    supports_streaming=True,
                )
            try:
                await status_msg.delete()
            except Exception:
                pass
        except Exception as exc:
            logger.warning("Video send failed: %s", exc)
            await status_msg.edit_text(
                "❌ ভিডিও ডাউনলোড হয়েছে, কিন্তু পাঠাতে পারিনি — "
                "একটু পরে আবার চেষ্টা করো।"
            )
        finally:
            if tmpdir:
                shutil.rmtree(tmpdir, ignore_errors=True)


# ---------------- Health server (Render free) ----------------

def start_health_server():
    port = int(os.environ.get("PORT", "10000"))
    app = Flask(__name__)

    @app.route("/", methods=["GET"])
    def health():
        return f"{BOT_NAME} is running", 200

    thread = threading.Thread(
        target=lambda: app.run(host="0.0.0.0", port=port, use_reloader=False),
        daemon=True,
    )
    thread.start()
    logger.info("Health server cholche, port: %s", port)


# ---------------- Handlers ----------------

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text(welcome_text(), reply_markup=MAIN_MENU)


async def menu_how(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text(how_text(), reply_markup=MAIN_MENU)


async def menu_make(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text(
        "🎨 কীসের ছবি বানাতে চাও, লিখে পাঠাও।\n\n"
        "যেমন: সূর্যাস্তের উপর মসজিদ",
        reply_markup=MAIN_MENU,
    )


async def menu_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text(
        "📥 ভিডিও ডাউনলোড\n\n"
        "YouTube, TikTok, Facebook বা Instagram ভিডিওর লিংক এখানে পাঠাও —\n"
        "আমি ভিডিওটা ডাউনলোড করে তোমাকে পাঠিয়ে দেব।\n\n"
        "যেমন:\n"
        "• https://www.youtube.com/watch?v=...\n"
        "• https://www.tiktok.com/@.../video/...\n"
        "• https://www.facebook.com/.../videos/...\n"
        "• https://www.instagram.com/reel/...\n\n"
        "৫০ MB-এর বড় ভিডিও Telegram দিয়ে পাঠানো যায় না।",
        reply_markup=MAIN_MENU,
    )


async def menu_support(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["state"] = WAITING_SUPPORT
    await update.message.reply_text(
        "🛟 সাপোর্ট: তোমার সমস্যা বা প্রশ্ন এখানে লিখে পাঠাও, "
        "অ্যাডমিন উত্তর দেবে।",
        reply_markup=MAIN_MENU,
    )


async def handle_support_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    text = update.message.text or ""
    context.user_data["state"] = None
    admin = admin_id_int()
    if admin:
        try:
            await context.bot.send_message(
                chat_id=admin,
                text=(
                    "🛟 নতুন সাপোর্ট মেসেজ!\n"
                    f"👤 {esc(customer_label(user))}\n"
                    f"🆔 User ID: <code>{user.id}</code>\n\n"
                    f"{esc(text)}"
                ),
                parse_mode="HTML",
            )
        except Exception as exc:
            logger.warning("Admin-ke support janate parini: %s", exc)
    await update.message.reply_text(
        "✅ তোমার মেসেজ অ্যাডমিনের কাছে পাঠানো হয়েছে।",
        reply_markup=MAIN_MENU,
    )


async def size_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    prompt = context.user_data.get("pending_prompt")
    if not prompt:
        await query.edit_message_text(
            "❌ লেখাটা পাওয়া যায়নি। আবার লিখে পাঠাও।"
        )
        return
    size_key = query.data.split(":")[1]
    context.user_data.pop("pending_prompt", None)
    await query.edit_message_text(f"🎨 বানাচ্ছি: {prompt}")
    # generate_and_send নিজেই স্ট্যাটাস পাঠায়, তাই query message-টা রেখে দিলাম।
    await generate_and_send(update, context, prompt, size_key)


async def regen_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    prompt = context.user_data.get("last_prompt")
    size_key = context.user_data.get("last_size", "square")
    if not prompt:
        await query.answer("আগে একটা ছবি বানাও, তারপর নতুন করে বানানো যাবে।", show_alert=True)
        return
    await generate_and_send(update, context, prompt, size_key)


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (update.message.text or "").strip()
    if context.user_data.get("state") == WAITING_SUPPORT:
        await handle_support_message(update, context)
        return
    if text == "🎨 ছবি বানাও":
        await menu_make(update, context)
        return
    if text == "📥 ভিডিও ডাউনলোড":
        await menu_video(update, context)
        return
    if text == "ℹ️ কীভাবে কাজ করে":
        await menu_how(update, context)
        return
    if text == "🛟 সাপোর্ট":
        await menu_support(update, context)
        return
    url_match = VIDEO_URL_RE.search(text)
    if url_match:
        await download_and_send_video(update, context, url_match.group(0))
        return
    if len(text) < 2:
        await update.message.reply_text(
            "লেখাটা একটু বড় করে লিখে পাঠাও — কীসের ছবি চাও?",
            reply_markup=MAIN_MENU,
        )
        return
    if len(text) > 500:
        await update.message.reply_text(
            "❌ লেখাটা অনেক বড় হয়ে গেছে — ৫০০ অক্ষরের মধ্যে লিখে পাঠাও।",
            reply_markup=MAIN_MENU,
        )
        return
    context.user_data["pending_prompt"] = text
    await update.message.reply_text(
        f"🎨 বানাবো: {text}\n\nসাইজ বেছে নাও:",
        reply_markup=size_keyboard(),
    )


async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    caption = (update.message.caption or "").strip()
    if context.user_data.get("state") == WAITING_SUPPORT:
        await handle_support_message(update, context)
        return
    if not caption:
        context.user_data["photo_waiting"] = True
        await update.message.reply_text(
            "📷 ছবিটা পেলাম! এখন লিখে পাঠাও — এই ছবি দিয়ে কী বানাতে চাও?\n\n"
            "যেমন: \"এই ছবির মতো সূর্যাস্তের মসজিদ\"\n"
            "মনে রেখো: আমি পাঠানো ছবিটা সরাসরি এডিট করি না, "
            "তোমার লেখা দিয়ে নতুন AI ছবি বানাই।",
            reply_markup=MAIN_MENU,
        )
        return
    if len(caption) > 500:
        await update.message.reply_text(
            "❌ লেখাটা অনেক বড় হয়ে গেছে — ৫০০ অক্ষরের মধ্যে লিখে পাঠাও।",
            reply_markup=MAIN_MENU,
        )
        return
    context.user_data["pending_prompt"] = caption
    await update.message.reply_text(
        f"🎨 বানাবো: {caption}\n\nসাইজ বেছে নাও:",
        reply_markup=size_keyboard(),
    )


# ---------------- Admin commands ----------------

async def cmd_stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update.message.from_user.id):
        await update.message.reply_text("❌ শুধু অ্যাডমিন এই কমান্ড ব্যবহার করতে পারবে।")
        return
    await update.message.reply_text(
        f"📊 {BOT_NAME} — Stats\n\n"
        f"🎨 মোট ছবি বানানো হয়েছে: {_total_images}\n"
        f"⏳ ফ্রি গ্যাপ: {MIN_GAP_SECONDS} সেকেন্ড"
    )


async def cmd_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update.message.from_user.id):
        await update.message.reply_text("❌ শুধু অ্যাডমিন এই কমান্ড ব্যবহার করতে পারবে।")
        return
    if len(context.args) < 2:
        await update.message.reply_text("ব্যবহার: /reply <user_id> <মেসেজ>")
        return
    try:
        user_id = int(context.args[0])
    except ValueError:
        await update.message.reply_text("❌ user_id সংখ্যায় লিখুন।")
        return
    text = update.message.text.split(None, 2)[2] if len(update.message.text.split(None, 2)) > 2 else ""
    if not text:
        await update.message.reply_text("ব্যবহার: /reply <user_id> <মেসেজ>")
        return
    try:
        await context.bot.send_message(
            chat_id=user_id, text=f"🛟 সাপোর্টের উত্তর:\n\n{text}"
        )
        await update.message.reply_text(f"✅ User ID {user_id}-কে উত্তর পাঠানো হয়েছে।")
    except Exception as exc:
        await update.message.reply_text(f"❌ পাঠানো যায়নি: {exc}")


# ---------------- Main ----------------

def main():
    if not BOT_TOKEN:
        logger.error("BOT_TOKEN সেট করা নেই! Render env-এ BOT_TOKEN দিন।")
        raise SystemExit(1)
    start_health_server()
    application = ApplicationBuilder().token(BOT_TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("stats", cmd_stats))
    application.add_handler(CommandHandler("reply", cmd_reply))
    application.add_handler(CallbackQueryHandler(size_callback, pattern=r"^size:(square|wide|tall)$"))
    application.add_handler(CallbackQueryHandler(regen_callback, pattern=r"^regen$"))
    application.add_handler(MessageHandler(filters.PHOTO, handle_photo))
    application.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text)
    )
    logger.info("%s cholche...", BOT_NAME)
    application.run_polling()


if __name__ == "__main__":
    main()
