"""
ভিডিও ডাউনলোড Telegram Bot (শুধু ভিডিও ডাউনলোড)
====================================================
YouTube, TikTok, Facebook বা Instagram ভিডিওর লিংক পাঠালে
বট ভিডিওটা ডাউনলোড করে তোমাকে পাঠিয়ে দেবে।

এই বটে আর কোনো অপশন নেই — শুধু ভিডিও ডাউনলোড।

নিয়ম:
  * একবারে ১টা ভিডিও ডাউনলোড হয়।
  * ১০০ MB পর্যন্ত ভিডিও ডাউনলোড করা যায়।
  * Telegram বট সরাসরি ৫০ MB-এর বেশি পাঠাতে পারে না — তাই
    ৫০ MB পর্যন্ত ভিডিও সরাসরি পাঠিয়ে দেওয়া হয়, আর
    ৫০–১০০ MB ভিডিও হলে ডাউনলোড লিংক দেওয়া হয়
    (tmpfiles.org — লিংকটা ১ ঘণ্টা থাকে)।
  * একটাই ফাইলে MP4 নামে — ffmpeg লাগে না (Render free-তে চলে)।
  * YouTube সার্ভার-IP থেকে ডাউনলোড আটকে দেয় বলে Android
    player client ব্যবহার করা হয় (পরীক্ষা করে দেখা)।
  * Instagram-এর কিছু ভিডিও লগইন ছাড়া ডাউনলোড হয় না।
  * ডাউনলোড না হলে অ্যাডমিনকে আসল এররটা দেখানো হয়,
    যাতে কারণটা বোঝা যায়।

Render FREE Web Service-এ চলে: $PORT-এ Flask health server।

================ SETUP গাইড (এই ফাইলের ভেতরেই সব আছে) ================
শুধু এই bot.py আর requirements.txt, এই দুইটাই GitHub-এ
আপলোড দিলেই হবে।

১. বট তৈরি — @BotFather:
   - Telegram-এ @BotFather খুলে /newbot লিখুন।
   - বটের নাম: যা খুশি, যেমন: Video Download Bot
   - Username: যা খালি আছে, সেটাই নিন।
   - BotFather যে token দেবে, সেটা কপি করে রাখুন (কাউকে দেখাবেন না)।
   - নিজের Telegram numeric ID নিন: @userinfobot-কে /start লিখলে ID দেখাবে।

২. GitHub-এ আপলোড:
   - নতুন repository বানান।
   - শুধু ২টা ফাইল আপলোড করুন: bot.py আর requirements.txt।
   - requirements.txt-এ yt-dlp থাকতেই হবে — না থাকলে
     বট "ভিডিও ডাউনলোড এখনো চালু হয়নি" লিখবে।

৩. Render-এ Deploy (Free):
   - render.com → New + → Web Service → GitHub repo সিলেক্ট করুন।
   - Runtime: Python 3
   - Build Command: pip install -r requirements.txt
   - Start Command: python bot.py
   - Plan: Free
   - Environment Variables-এ এগুলো বসান (token কখনো ফাইলে লিখবেন না):
       BOT_TOKEN = BotFather-এর token
       ADMIN_ID  = আপনার Telegram numeric ID
   - Deploy চাপুন। লগে "Video Download Bot cholche..." দেখা গেলে বট চালু।

৪. টেস্ট:
   - Telegram-এ বট খুলে /start লিখুন।
   - একটা YouTube ভিডিওর লিংক পাঠান।
   - ভিডিওটা ডাউনলোড হয়ে আসার কথা।

লোকালে চালাতে চাইলে:
  pip install -r requirements.txt
  BOT_TOKEN=... ADMIN_ID=... python bot.py
"""

import asyncio
import html
import http.client
import json
import logging
import os
import re
import shutil
import tempfile
import threading
import uuid

try:
    import yt_dlp
except ImportError:  # requirements.txt-এ yt-dlp না থাকলে বট তবুও চলবে
    yt_dlp = None

from flask import Flask
from telegram import (
    KeyboardButton,
    ReplyKeyboardMarkup,
    Update,
)
from telegram.ext import (
    ApplicationBuilder,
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
BOT_NAME = os.environ.get("BOT_NAME", "Video Download Bot")

# ভিডিও ডাউনলোড: ১০০ MB পর্যন্ত নামানো যায়।
# Telegram Bot API-তে ফাইল পাঠানোর সীমা ৫০ MB — তাই ৫০ MB-এর
# বেশি হলে ভিডিও সরাসরি না পাঠিয়ে ডাউনলোড লিংক দেওয়া হয়।
MAX_VIDEO_BYTES = 99 * 1024 * 1024
DIRECT_SEND_BYTES = 49 * 1024 * 1024
VIDEO_URL_RE = re.compile(
    r"https?://(?:www\.|m\.|vm\.|vt\.)?"
    r"(?:youtube\.com|youtu\.be|tiktok\.com|facebook\.com|fb\.watch|instagram\.com)\S*",
    re.IGNORECASE,
)
# একবারে ১টা ভিডিও ডাউনলোড (Render free-তে বেশি চাপ পড়বে না)।
_download_lock = asyncio.Lock()
_total_downloads = 0

MAIN_MENU = ReplyKeyboardMarkup(
    [[KeyboardButton("📥 ভিডিও ডাউনলোড")]],
    resize_keyboard=True,
)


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


def welcome_text():
    return (
        f"👋 স্বাগতম! {BOT_NAME}-এ।\n\n"
        "📥 ভিডিও ডাউনলোড\n\n"
        "YouTube, TikTok, Facebook বা Instagram ভিডিওর লিংক এখানে পাঠাও —\n"
        "আমি ভিডিওটা ডাউনলোড করে তোমাকে পাঠিয়ে দেব।\n\n"
        "যেমন:\n"
        "• https://www.youtube.com/watch?v=...\n"
        "• https://www.tiktok.com/@.../video/...\n"
        "• https://www.facebook.com/.../videos/...\n"
        "• https://www.instagram.com/reel/...\n\n"
        "৫০ MB পর্যন্ত ভিডিও সরাসরি পাঠিয়ে দেব।\n"
        "৫০–১০০ MB হলে ডাউনলোড লিংক দেব (লিংকটা ১ ঘণ্টা থাকে)।\n"
        "একবারে ১টা ভিডিও ডাউনলোড হয়।"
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
        # filesize ফিল্টার দেওয়া যাবে না: Facebook-এর sd/hd ফরম্যাটের
        # সাইজ জানা থাকে না, ফিল্টার দিলে "format not available" হয়।
        # আর 18 নম্বর ফরম্যাট শুধু YouTube-এ থাকে। সাইজের সীমা
        # (১০০ MB) ডাউনলোডের পর ফাইলের সাইজ দেখে ধরা হয়।
        "format": "b[ext=mp4]/b",
        "outtmpl": os.path.join(tmpdir, "%(title).80s.%(ext)s"),
        "noplaylist": True,
        "quiet": True,
        "no_warnings": True,
        "socket_timeout": 60,
        "retries": 2,
        "restrictfilenames": True,
        # YouTube সার্ভার-IP থেকে ডাউনলোড আটকে দেয়; Android client
        # ব্যবহার করলে সাধারণত আটকায় না। একটা client না চললে
        # yt-dlp পরেরটা চেষ্টা করে — তাই তিনটা client দেওয়া থাকে
        # (android → ios → web)। একটাও না চললে YouTube-এর বট-চেক
        # আটকেছে বলে ধরে নিতে হবে।
        "extractor_args": {"youtube": {"player_client": ["android", "ios", "web"]}},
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
        return None, None, None, "download_error|" + str(exc)[:300]
    except Exception as exc:
        shutil.rmtree(tmpdir, ignore_errors=True)
        logger.warning("Video download failed: %s", exc)
        return None, None, None, "network|" + str(exc)[:300]


def upload_to_tmpfiles(path):
    """ফাইলটা tmpfiles.org-এ আপলোড করে ডাউনলোড লিংক নাও।

    ৫০ MB-এর বেশি ভিডিও Telegram বট সরাসরি পাঠাতে পারে না,
    তাই বড় ভিডিওর জন্য লিংক দেওয়া হয়। tmpfiles.org-এ
    ১০০ MB পর্যন্ত ফাইল আপলোড করা যায়, লিংকটা ১ ঘণ্টা থাকে।
    Returns লিংক, ব্যর্থ হলে None। (stdlib শুধু — নতুন প্যাকেজ লাগে না।)
    """
    boundary = uuid.uuid4().hex
    filename = os.path.basename(path)
    header = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="file"; filename="{filename}"\r\n'
        "Content-Type: application/octet-stream\r\n\r\n"
    ).encode()
    footer = f"\r\n--{boundary}--\r\n".encode()
    total = len(header) + os.path.getsize(path) + len(footer)
    conn = http.client.HTTPSConnection("tmpfiles.org", timeout=300)
    try:
        conn.putrequest("POST", "/api/v1/upload")
        conn.putheader("Content-Type", f"multipart/form-data; boundary={boundary}")
        conn.putheader("Content-Length", str(total))
        conn.putheader("User-Agent", "TelegramBot/1.0")
        conn.endheaders()
        conn.send(header)
        with open(path, "rb") as f:
            while True:
                chunk = f.read(1024 * 1024)
                if not chunk:
                    break
                conn.send(chunk)
        conn.send(footer)
        resp = conn.getresponse()
        body = resp.read().decode("utf-8", "replace")
        if resp.status != 200:
            logger.warning("tmpfiles upload HTTP %s", resp.status)
            return None
        data = json.loads(body)
        if data.get("status") == "success":
            return data["data"]["url"]
        return None
    except Exception as exc:
        logger.warning("tmpfiles upload failed: %s", exc)
        return None
    finally:
        conn.close()


async def download_and_send_video(update, context, url):
    """লিংক থেকে ভিডিও ডাউনলোড করে পাঠাও।"""
    global _total_downloads
    chat_id = update.effective_chat.id
    async with _download_lock:
        status_msg = await context.bot.send_message(
            chat_id=chat_id, text="⬇️ ভিডিও ডাউনলোড করছি, একটু অপেক্ষা করো..."
        )
        tmpdir, path, title, error = await asyncio.to_thread(download_video, url)
        if error:
            code, _, detail = error.partition("|")
            if code == "no_ytdlp":
                text = (
                    "❌ ভিডিও ডাউনলোড এখনো চালু হয়নি — requirements.txt-এ "
                    "yt-dlp যোগ করে আবার deploy করতে হবে।"
                )
            elif code == "too_big":
                text = (
                    "❌ ভিডিওটা ১০০ MB-এর বেশি বড় — এত বড় ভিডিও "
                    "ডাউনলোড করা যাবে না। ছোট ভিডিওর লিংক পাঠাও।"
                )
            elif code == "download_error":
                text = (
                    "❌ এই ভিডিওটা ডাউনলোড করা যায়নি — লিংকটা ঠিক আছে কি না "
                    "দেখো, অথবা সাইটটা সার্ভার থেকে ডাউনলোড আটকে দিয়েছে। "
                    "পরে আবার চেষ্টা করো।"
                )
                if detail and is_admin(update.effective_user.id):
                    text += f"\n\nএরর: {detail}"
            else:
                text = "❌ ভিডিও ডাউনলোড করা যায়নি — একটু পরে আবার চেষ্টা করো।"
                if detail and is_admin(update.effective_user.id):
                    text += f"\n\nএরর: {detail}"
            await status_msg.edit_text(text)
            return
        size = os.path.getsize(path)
        try:
            if size <= DIRECT_SEND_BYTES:
                with open(path, "rb") as video_file:
                    await context.bot.send_video(
                        chat_id=chat_id,
                        video=video_file,
                        caption=f"📥 {title}",
                        supports_streaming=True,
                    )
            else:
                # ৫০ MB-এর বেশি: Telegram বট সরাসরি পাঠাতে পারে না,
                # তাই ডাউনলোড লিংক দাও।
                link = await asyncio.to_thread(upload_to_tmpfiles, path)
                if link:
                    size_mb = size / (1024 * 1024)
                    await context.bot.send_message(
                        chat_id=chat_id,
                        text=(
                            f"📥 {title}\n\n"
                            f"ভিডিওটা {size_mb:.1f} MB — Telegram বট সরাসরি "
                            "৫০ MB-এর বেশি পাঠাতে পারে না, তাই ডাউনলোড লিংক দিলাম:\n"
                            f"{link}\n\n"
                            "⏳ লিংকটা ১ ঘণ্টা থাকবে, তাড়াতাড়ি ডাউনলোড করে নিও।"
                        ),
                    )
                else:
                    await status_msg.edit_text(
                        "❌ ভিডিওটা ৫০ MB-এর বেশি বড়, সরাসরি পাঠানো যায়নি, "
                        "আর লিংক বানাতেও পারিনি — একটু পরে আবার চেষ্টা করো।"
                    )
                    return
            _total_downloads += 1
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


async def menu_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text(welcome_text(), reply_markup=MAIN_MENU)


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (update.message.text or "").strip()
    if text == "📥 ভিডিও ডাউনলোড":
        await menu_video(update, context)
        return
    url_match = VIDEO_URL_RE.search(text)
    if url_match:
        await download_and_send_video(update, context, url_match.group(0))
        return
    await update.message.reply_text(
        "📥 শুধু ভিডিওর লিংক পাঠাও — YouTube, TikTok, Facebook বা Instagram।\n\n"
        "যেমন: https://www.youtube.com/watch?v=...",
        reply_markup=MAIN_MENU,
    )


async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📥 এই বট শুধু ভিডিও ডাউনলোড করে — ভিডিওর লিংক পাঠাও।",
        reply_markup=MAIN_MENU,
    )


# ---------------- Admin commands ----------------

async def cmd_stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update.message.from_user.id):
        await update.message.reply_text("❌ শুধু অ্যাডমিন এই কমান্ড ব্যবহার করতে পারবে।")
        return
    await update.message.reply_text(
        f"📊 {BOT_NAME} — Stats\n\n"
        f"📥 মোট ভিডিও ডাউনলোড হয়েছে: {_total_downloads}"
    )


# ---------------- Main ----------------

def main():
    if not BOT_TOKEN:
        logger.error("BOT_TOKEN সেট করা নেই! Render env-এ BOT_TOKEN দিন।")
        raise SystemExit(1)
    start_health_server()
    application = ApplicationBuilder().token(BOT_TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("stats", cmd_stats))
    application.add_handler(MessageHandler(filters.PHOTO, handle_photo))
    application.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text)
    )
    logger.info("%s cholche...", BOT_NAME)
    application.run_polling()


if __name__ == "__main__":
    main()
