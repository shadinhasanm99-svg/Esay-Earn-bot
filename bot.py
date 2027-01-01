"""
ভিডিও ডাউনলোড Telegram Bot (শুধু ভিডিও ডাউনলোড)
====================================================
YouTube, TikTok, Facebook বা Instagram ভিডিওর লিংক পাঠালে
বট ভিডিওটা ডাউনলোড করে তোমাকে পাঠিয়ে দেবে।

এর সাথে "🎬 ভিডিও দেখুন" অপশনও আছে (২০২৬-১২-১১ যোগ করা):
অ্যাডমিন বটে ভিডিও আপলোড দিলে সবাই ভিডিও দেখতে পারে।
অনেক ভিডিও (যেমন ২০০টা) একসাথে এলে ফোনে সমস্যা হয় বলে
ভিডিও আসে ২০টা করে (২০২৬-১২-১২): "🎬 ভিডিও দেখুন" চাপলে
দুইটা বাটন আসে — "🆕 New Video" চাপলে সবচেয়ে নতুন
আপলোড করা প্রথম ২০টা, আর "🕰️ Old Video" চাপলে তার
আগের ২০টা; Old আবার চাপলে তারও আগের ২০টা — এভাবে
২০টা করে শেষ পর্যন্ত। প্রতিটা বাটন চাপলেই নতুন করে
"▶️ প্লে করুন" বাটন আসে — ওটা WebApp বাটন, চাপলেই
Telegram-এর "Open Link" বক্স/কাঁচা লিংক না দেখিয়ে সরাসরি
অ্যাড খোলে (জোর করে ক্লিক করানো হয় না)। ভিডিও আসে
অ্যাড খোলার পরেই — প্লে না চাপলে ভিডিও আসে না; অ্যাড
খুললে তার ৫ সেকেন্ড পর ওই ২০টা ভিডিও অ্যালবাম আকারে
(১০টা করে) এসে পড়ে, ব্যাক দিয়ে বটে এসে দেখা যায়। ব্যাচের পর
New/Old বাটন দুটো আবার দেখা যায়, যাতে ব্যাক দিয়ে বটে
এসে পরের ব্যাচ নেওয়া যায়; ৫ মিনিট পর ভিডিওর কপির
সাথে বাটন দুটোও মুছে যায় আর হোম মেনু ফিরে আসে।
একবারে কয়টা ভিডিও আসবে সেটা অ্যাডমিন প্যানেল থেকে
বদলানো যায় (১০–১০০, ডিফল্ট ২০)।
"অ্যাড দেখুন" নামে কোনো বাটন থাকে না। ৫ মিনিট পর
চ্যাটে পাঠানো কপিগুলো অটোমেটিক মুছে যায় (ডিলিটের হিসাব
ডেটাবেসে থাকে বলে বট restart/redeploy হলেও মুছবে), আবার দেখতে
আবার প্লে করুন চাপতে হয়। গুরুত্বপূর্ণ: অটো-রিমুভ
শুধু চ্যাটের কপি মোছে — অ্যাডমিনের আপলোড করা আসল
ভিডিওগুলো ডেটাবেস/লিস্ট থেকে কখনো মোছে না। অ্যাড লিংক
সেট করা না থাকলে ভিডিও সরাসরি আসে।
সবকিছু বটের ভেতর থেকেই বদলানো যায় — ⚙️ অ্যাডমিন প্যানেল
থেকে অ্যাড লিংক সেট/বদল, ভিডিওর নাম বদল, ডিলিট, ভিউ দেখা,
ব্যাকআপ — কোড আবার আপলোড করতে হয় না।
নতুন ভিডিও আপলোড হলেই সব ইউজারকে নোটিফিকেশন যায়
(একসাথে অনেক দিলে ৬০ সেকেন্ড অপেক্ষা করে একটাই
নোটিফিকেশন যায় — কয়টা নতুন ভিডিও, সেটা লিখে)।
⚙️ অ্যাডমিন প্যানেল থেকে এই নোটিফিকেশন চালু/বন্ধ করা যায়।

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

অ্যাডমিন কমান্ড (শুধু অ্যাডমিনের জন্য, সাধারণ ইউজার দেখবে না):
  * /broadcast <লেখা> — সব ইউজারকে মেসেজ পাঠাও
  * /users — মোট ইউজার কত, তালিকা দেখো
  * /exportusers — ইউজার ID-এর লিস্ট ফাইল আকারে নাও
  * /importusers — ইউজার লিস্ট ফাইল থেকে ফিরিয়ে আনো
    (ফাইলটায় রিপ্লাই দিয়ে /importusers লিখো, অথবা ফাইল
    পাঠানোর সময় ক্যাপশনে /importusers লিখো)
  * /stats — মোট ডাউনলোড + মোট ইউজার দেখো
  ইউজারের তালিকা এখন Turso (অনলাইন ডেটাবেস)-এ থাকে — Render
  restart/redeploy হলেও আর মুছে যাবে না। Turso সেট না করা
  থাকলে আগের মতো bot_data.db ফাইলে থাকে (সেটা restart-এ
  মুছে যেতে পারে), তাই /exportusers দিয়ে ব্যাকআপ রাখো,
  /importusers দিয়ে ফিরিয়ে আনো।

৫. Turso সেটআপ (একবারই করতে হবে — তারপর ইউজার লিস্ট আর
   কখনো মুছবে না):
   - turso.tech খুলে GitHub দিয়ে লগইন করো।
   - Dashboard → Create Database → নাম দাও video-bot-users → Create।
   - Database খুলে URL আর Token কপি করো (Connect → Python)।
   - Render-এ Service খুলে Environment-এ ২টা যোগ করো:
       TURSO_DATABASE_URL = ডেটাবেসের URL (libsql://... দিয়ে শুরু)
       TURSO_AUTH_TOKEN   = টোকেন
   - Deploy চাপো। তারপর বটে /stats লিখলে দেখাবে
     "সংরক্ষণ: Turso (স্থায়ী)" — মানে ঠিক হয়েছে।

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
import gc
import html
import http.client
import json
import logging
import logging.handlers
import os
import queue as _queue
import sys
import re
import secrets
import shutil
import socket
import urllib.request
import sqlite3
import tempfile
import threading
import time
import uuid
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor

try:
    import yt_dlp
except ImportError:  # requirements.txt-এ yt-dlp না থাকলে বট তবুও চলবে
    yt_dlp = None

try:
    import libsql
except ImportError:  # Turso না থাকলে আগের মতো SQLite ফাইলে চলবে
    libsql = None

from flask import Flask, Response, jsonify, request
from telegram import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    InputMediaVideo,
    KeyboardButton,
    ReplyKeyboardMarkup,
    Update,
    WebAppInfo,
)
try:
    import httpx
    from telegram.request import HTTPXRequest
except ImportError:  # httpx PTB-র সাথেই আসে; না থাকলে builder-এর default চলবে
    httpx = None
    HTTPXRequest = None
from telegram.ext import (
    ApplicationBuilder,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

# Non-blocking logging (2026-12-27 freeze fix): stdout pipe
# (Render log সংগ্রহ) ধীর/ভরা থাকলে সাধারণ StreamHandler-এর
# write() যে থ্রেড লগ লিখছে তাকেই আটকে দিত — event loop থেকে
# লগ হলে পুরো বট+health ৩০-৫০ সেকেন্ড চুপ, তারপর burst।
# এখন লগ queue-তে যায়, আলাদা থ্রেড লেখে; queue ভরলে লগ
# ফেলে দেয়, বট কখনো লগের জন্য থামে না।
_log_queue = _queue.Queue(maxsize=2000)
_log_handler = logging.handlers.QueueHandler(_log_queue)
_log_handler.setFormatter(logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"))
logging.basicConfig(level=logging.INFO, handlers=[_log_handler])
_log_listener = logging.handlers.QueueListener(
    _log_queue, logging.StreamHandler(sys.stdout),
    respect_handler_level=True)
_log_listener.start()
# 0.15 CPU: থ্রেডগুলোকে ঘন ঘন GIL ছাড়তে বলো, যাতে একটা
# CPU-ভারী থ্রেড (Turso/yt-dlp) health+loop-কে অনাহারে না রাখে।
sys.setswitchinterval(0.001)
# GC pause কমাও: threshold বাড়িয়ে gen0 সংগ্রহ কম ঘন ঘন।
gc.set_threshold(5000, 20, 20)
logger = logging.getLogger(__name__)
# httpx-এর INFO লগে বট টোকেনসহ পুরো URL ছাপা হয় — বন্ধ রাখো।
logging.getLogger("httpx").setLevel(logging.WARNING)
# Werkzeug প্রতি /play হিট + health ping INFO লগ লিখত — peak-এ
# হাজার হাজার লাইন stdout-এ, 0.15 CPU-তে সেটাই বড় খরচ।
logging.getLogger("werkzeug").setLevel(logging.WARNING)
logging.getLogger("telegram").setLevel(logging.WARNING)
logging.getLogger("telegram.ext").setLevel(logging.WARNING)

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

PAGE_SIZE = 10  # অ্যাডমিনের ভিডিও ম্যানেজ লিস্টে এক পেজে কয়টা দেখাবে

# ভিডিও দেখার নতুন নিয়ম (শাদিনের কথা অনুযায়ী, ২০২৬-১২-১১):
# ▶️ প্লে করুন চাপলে আরেকটা প্লে করুন বাটন আসবে — ওটা
# অ্যাড খুলবে, আর ৫ সেকেন্ড পর সব ভিডিও একসাথে এসে পড়বে।
# তারপর ৫ মিনিট পর চ্যাটে পাঠানো
# কপিগুলো অটোমেটিক মুছে যাবে। আপলোড করা আসল ভিডিও
# ডেটাবেস থেকে মোছা হয় না — শুধু চ্যাটের কপি মোছে।
VIDEO_AD_DELAY_SECONDS = 5  # প্লে করুন চাপার কত সেকেন্ড পর ভিডিও আসবে
VIDEO_AUTO_REMOVE_SECONDS = 300  # ৫ মিনিট
VIDEO_BATCH_SIZE = 20  # একবারে কয়টা ভিডিও আসবে (New/Old ব্যাচ)
# chat_id -> {"task": asyncio.Task, "token": str}
_watch_sessions = {}
_last_home_at = {}  # chat_id -> শেষ হোম মেসেজের সময় (coalesce)
# chat_id -> New/Old বাটনের মেসেজের id (একটাই থাকবে, পুরনোটা মুছে যায়)
_watch_buttons_messages = {}
_buttons_with_expiry = set()  # ব্যাচের মেয়াদে মোছা বাটন মেসেজ
_watch_start_lock = asyncio.Lock()
# ---- স্কেল রাউন্ড-২ (২০২৬-১২-২৬): ইন্টার‌্যাক্টিভ কাজ আগে ----
# Callback handler gate পাঠানো পর্যন্ত আটকে থাকত, আর ব্যাচ
# মেয়াদ শেষের ডিলিট/ব্রডকাস্ট একই Telegram লাইনে gate/album-এর
# সাথে প্রতিযোগিতা করত। এখন gate পেছনে যায়, ডিলিট/ব্রডকাস্ট
# ইন্টার‌্যাক্টিভ কাজ থাকলে একটু সরে দাঁড়ায় (সর্বোচ্চ ২ সেকেন্ড,
# তারপর নিজেই এগোয় — অনাহার নয়)।
_gate_inflight = set()          # (chat_id, batch_index) gate পাঠানো চলছে
_page_edit_inflight = set()     # (chat_id, page)
_interactive_active = 0         # gate/album পাঠানো চলছে এমন সংখ্যা
_interactive_pending = 0        # বাটন/কমান্ডের জবাব পাঠানো বাকি (সবার আগে যাবে)
_delete_semaphore = None        # সব ডিলিট মিলিয়ে একটাই সীমা
_broadcast_semaphore = None     # broadcast+নোটিফিকেশন মিলিয়ে একটাই
_user_send_semaphores = {}      # chat_id -> একবারে এক ব্যাচ পাঠানো
_watch_send_semaphore = None    # round8: একসাথে সর্বোচ্চ ৮ ব্যাচ
_keyboard_cache = {}
_views_flush_lock = threading.Lock()
_views_flushing = False


def _get_delete_semaphore():
    global _delete_semaphore
    if _delete_semaphore is None:
        _delete_semaphore = asyncio.Semaphore(10)  # bulk call; rate limiter-এ গতি বাঁধা
    return _delete_semaphore


def _get_broadcast_semaphore():
    global _broadcast_semaphore
    if _broadcast_semaphore is None:
        # আগে ৩ ছিল — ৪৫০০ ইউজারে broadcast/নোটিফিকেশন
        # দশের পর দশ মিনিট লেগে যেত, অ্যাডমিন নিজেই খবর
        # পেত না। এখন ১৫টা সমান্তরাল, কিন্তু নিচের rate
        # limiter মোট গতি ~২৪/সেকেন্ডে বেঁধে রাখে (Telegram
        # সীমা ~৩০/সেকেন্ড) — বাটনের জবাবের জন্য জায়গা থাকে।
        _broadcast_semaphore = asyncio.Semaphore(10)  # round5: 7742 ইউজারে খবর দ্রুত শেষ, জমা কম
    return _broadcast_semaphore


class _RateLimiter:
    """সেকেন্ডে নির্দিষ্ট সংখ্যার বেশি পাঠাতে দেবে না।

    প্রতিটা পাঠানোর জন্য একটা করে slot বুক হয়; slot-এর
    সময় না এলে অপেক্ষা। Lock শুধু slot হিসাবের মুহূর্তে,
    ঘুম lock-এর বাইরে — তাই অন্য কাজ আটকায় না।
    """

    def __init__(self, per_second, pause_threshold=20):
        self._interval = 1.0 / per_second
        self._next_slot = 0.0
        self._lock = None
        self._pause_threshold = pause_threshold

    async def acquire(self):
        # পেছনের কাজ (broadcast/delete): বাটনের জবাব বাকি থাকলে
        # slot বুক করার আগেই সরে দাঁড়াও (সর্বোচ্চ ২ সেকেন্ড)।
        # Round8: জবাবের লাইন বড় হলে পেছনের কাজ পুরো থামে
        # (আগে সর্বোচ্চ ২s সরে তারপর ঢুকে পড়ত — 300 জবাব
        # জমে 41s লাগত)। 60s escape: pending আটকে থাকলে
        # broadcast/delete চিরদিন থামবে না।
        waited = 0.0
        while (_interactive_pending > self._pause_threshold
               and waited < 60.0):
            await asyncio.sleep(0.2)
            waited += 0.2
        if _interactive_pending > 0:
            await asyncio.sleep(0.05)
        if self._lock is None:
            self._lock = asyncio.Lock()
        loop = asyncio.get_running_loop()
        async with self._lock:
            now = loop.time()
            slot = max(now, self._next_slot)
            self._next_slot = slot + self._interval
            wait = slot - now
        if wait > 0:
            await asyncio.sleep(wait)


# ---- Bulk share/upload freeze fix (2026-12-27) ----
# 94টা forwarded video একসাথে handle হলে প্রতিটা DB thread +
# confirm send + chat delete Telegram pool/event loop ভরে
# FREEZE 159s হয়েছিল। এখন upload queue-তে থাকে: একবারে
# মাত্র ২টা save, confirm+cleanup একবারে ৩টা; বাকিগুলো
# অপেক্ষা করে — একটাও বাদ যায় না, সব শেষে save হয়।
# Broadcast অনেক upload pending থাকলে সরে দাঁড়ায়।
# Round3 (2026-12-28): semaphore-এ শত শত handler task
# অপেক্ষা করে event loop ডুবিয়ে দিত, আবার save=2 cap-এ
# bulk upload ধীরও ছিল (20-30/মিনিট)। এখন একটাই upload
# worker + হালকা job queue: handler শুধু job রেখে ফেরে,
# worker একবারে সর্বোচ্চ ১০০টা video এক batch insert-এ
# (এক commit) save করে — দ্রুত, আবার task সংখ্যাও বাঁধা।
_upload_queue = None            # asyncio.Queue[dict]
_upload_worker_task = None
_upload_jobs_by_unique = {}     # file_unique_id -> queue-তে থাকা job
_upload_pending = 0             # queue + চলমান batch মিলিয়ে
_upload_active = 0
# Upload hang fix (2027-01-01): একটাই Turso স্লটের লক বা
# libsql call অনির্দিষ্টকাল ঝুললে (07:37 batch start-এর পর
# আর কোনো save/confirm log আসেনি, পেছনে queue জমেছিল)
# একটা batch পুরো upload queue আটকে রাখত। এখন save-এর
# সময় বাঁধা: timeout হলে লোকাল queue-তে save করে confirm
# যায়, worker পরের batch-এ এগোয়। ঝুলে থাকা থ্রেড পরে
# শেষ হলেও file_unique_id dedupe-এ duplicate/count বাড়ে না।
UPLOAD_SAVE_TIMEOUT = 45        # Turso batch save-এর সর্বোচ্চ অপেক্ষা
UPLOAD_LOCAL_SAVE_TIMEOUT = 30  # লোকাল fallback save-এর সর্বোচ্চ অপেক্ষা
UPLOAD_CONFIRM_TIMEOUT = 60     # confirm+cleanup-এর সর্বোচ্চ অপেক্ষা


class _UploadSaveTimeout(Exception):
    """Save + লোকাল fallback দুটোই timeout — retry নয়,
    ব্যর্থ জানিয়ে worker পরের batch-এ যাবে।"""


def _get_upload_queue():
    global _upload_queue
    if _upload_queue is None:
        _upload_queue = asyncio.Queue()
    return _upload_queue


# Round2: জবাব পাঠানো সীমিত — আগে 341টা reply একসাথে
# Telegram pool (40) দখল করে pool timeout+retry ঝড় তুলত।
# এখন একবারে ১৬টা send, বাকি queue-তে (pool-এর বাইরে)।
_reply_send_semaphore = None


def _get_reply_send_semaphore():
    global _reply_send_semaphore
    if _reply_send_semaphore is None:
        _reply_send_semaphore = asyncio.Semaphore(24)  # round8: worker 24, pool 64-এর ভেতরে
    return _reply_send_semaphore


async def _wait_for_uploads_to_drain():
    # Round2: upload pending থাকলে broadcast পুরোপুরি থামে।
    # আগের 60s cap-এ broadcast মাঝপথে ঢুকে 92 upload-এর
    # সাথে pool নিয়ে লড়ে FREEZE 35s করেছিল। Upload শেষ
    # হলেই broadcast নিজে resume হয় — খবর হারায় না।
    while _upload_pending > 0:
        await asyncio.sleep(0.5)


_broadcast_rate_limiter = _RateLimiter(20)  # album+জবাব+delete মিলিয়ে Telegram ~30/s সীমার ভেতরে
_delete_rate_limiter = _RateLimiter(18, pause_threshold=60)  # delete API call/সেকেন্ড; জবাবের জায়গা থাকে
_panel_inflight = set()  # একই চ্যাটে প্যানেল পাঠানো চললে duplicate চাপ বাদ


async def _yield_to_interactive(max_wait=0.3):
    # ডিলিট/broadcast-এর মতো পেছনের কাজ: বাটনের জবাব বাকি
    # থাকলে সরে দাঁড়াও, যাতে panel/range/play চাপ ~১ সেকেন্ডে
    # জবাব পায়। সর্বোচ্চ max_wait পর নিজেই এগোয় (অনাহার নয়),
    # আর semaphore ছোট বলে তখনও জবাবের লাইন আটকায় না।
    # লাইন বড় হলে বেশি অপেক্ষা — জবাব আগে শেষ হোক।
    if _interactive_pending > 50:
        max_wait = max(max_wait, 10.0)
    waited = 0.0
    while _interactive_pending > 0 and waited < max_wait:
        await asyncio.sleep(0.2)
        waited += 0.2


async def _yield_before_album(max_wait=1.5):
    # অ্যালবাম পাঠানোর ঠিক আগে: কারো বাটনের জবাব বাকি থাকলে
    # অল্পক্ষণ সরে দাঁড়াও — জবাবটা আগে যাক, তারপর অ্যালবাম।
    if _interactive_pending > 30:
        max_wait = max(max_wait, 5.0)
    waited = 0.0
    while _interactive_pending > 0 and waited < max_wait:
        await asyncio.sleep(0.2)
        waited += 0.2

# ▶️ প্লে করুন এখন WebApp বাটন (২০২৬-১২-১২): সাধারণ URL
# বাটনে চাপ দিলে Telegram "Open Link" বক্সে কাঁচা অ্যাড লিংক
# দেখিয়ে দেয় — শাদিন সেটা চায় না। WebApp বাটনে সেই বক্স
# আসে না, সরাসরি বটের নিজের Render সার্ভারের /play/<token>
# পেজ খোলে, সেখান থেকে অ্যাডে redirect হয়। ওই পেজ খুললেই
# (মানে প্লে চাপা হলেই) ভিডিও সেশন শুরু হয় — গেট দেখালেই
# ভিডিও আসে না, অ্যাডে যাওয়ার পরেই আসে।
PLAY_TOKEN_TTL_SECONDS = 600  # প্লে টোকেন ১০ মিনিট থাকে
_play_tokens = {}  # token -> {chat_id, batch_index, ad_link, gate_message_id, expires, used}
_play_tokens_lock = threading.Lock()
_bot_loop = None  # Flask থ্রেড থেকে সেশন চালাতে বটের asyncio loop
_bot_instance = None  # Flask থ্রেড থেকে সেশন চালাতে বট নিজে

# নতুন ভিডিও নোটিফিকেশন: অ্যাডমিন ভিডিও দিলে সব ইউজারকে
# জানানো হয়। একসাথে অনেক ভিডিও ফরোয়ার্ড দিলে প্রতিটার জন্য
# আলাদা নোটিফিকেশন যাবে না — শেষ ভিডিওর ৬০ সেকেন্ড পর
# একটাই নোটিফিকেশন যাবে, কয়টা নতুন ভিডিও সেটা লিখে।
NEW_VIDEO_NOTIFY_DELAY_SECONDS = 60
_pending_new_video_titles = []  # নোটিফিকেশনের অপেক্ষায় থাকা নাম
_pending_new_video_since = 0.0  # প্রথম অপেক্ষমাণ ভিডিওর সময় (loop time)
_new_video_notify_deadline = 0.0  # কখন পাঠাবে (loop time)
_new_video_notify_task = None  # পেছনে চলা asyncio task
_manual_notify_sending = False  # বাটন থেকে খবর পাঠানো চলছে কি না

# শাদিনের অ্যাড ডাইরেক্ট লিংক — deploy-এর পর যাতে অ্যাড
# সাথে সাথে চলে, প্রথমবার চালু হলে একবারই তালিকায় যোগ হয়।
# প্যানেল থেকে মুছে ফেললে আর ফিরে আসবে না (settings-এ পতাকা থাকে)।
SEED_AD_LINKS = [
    "https://auctionr.org/4/3d96a43dc60e1e7155b24ee4940e6415",
    "https://auctionr.org/4/5e3540d66d2fb1c78af97899906f0e6d",
]


OFFICIAL_CHANNEL_DEFAULT = "https://t.me/monikavaiilar"
WEBSITE_URL = os.environ.get(
    "WEBSITE_URL",
    "https://esay-earn-bot-production.up.railway.app/hub")

def official_channel_link():
    try:
        link = (get_setting_cached_only("official_channel_link", "") or "").strip()
    except Exception:
        link = ""
    return link or OFFICIAL_CHANNEL_DEFAULT


_menu_cache = {}

def main_menu(user_id):
    # মেনু প্রতিবার নতুন করে বানানো নয় — দুটো তৈরি মেনুই
    # (সাধারণ/অ্যাডমিন) বারবার ব্যবহার হয়, প্রথম কমান্ড দ্রুত।
    admin = is_admin(user_id)
    markup = _menu_cache.get(admin)
    if markup is None:
        rows = [
            [KeyboardButton("🎬 ভিডিও দেখুন"),
             KeyboardButton("🌐 Website")],
            [KeyboardButton("📥 ভিডিও ডাউনলোড")],
        ]
        if admin:
            rows.append([KeyboardButton("⚙️ অ্যাডমিন প্যানেল")])
        markup = ReplyKeyboardMarkup(rows, resize_keyboard=True)
        _menu_cache[admin] = markup
    return markup


# ---------------- ইউজার তালিকা (অ্যাডমিন কমান্ডের জন্য) ----------------
# বট যারা ব্যবহার করে, তাদের ID Turso (অনলাইন ডেটাবেস)-এ থাকে —
# Render restart/redeploy হলেও আর মুছে যাবে না। Turso সেট না করা
# থাকলে আগের মতো bot_data.db ফাইলে থাকে (restart-এ মুছে যেতে
# পারে), তাই /exportusers দিয়ে ব্যাকআপ রাখো, /importusers দিয়ে
# ফিরিয়ে আনো।
DB_PATH = os.environ.get("DB_PATH", "bot_data.db")
TURSO_DATABASE_URL = os.environ.get("TURSO_DATABASE_URL", "")
TURSO_AUTH_TOKEN = os.environ.get("TURSO_AUTH_TOKEN", "")
# Turso-তে একবার যাওয়া না গেলে (ভুল URL/token বা নেট সমস্যা)
# বাকি সময়টায় ফাইলে চলবে — বট বন্ধ হবে না।
_turso_unreachable = False
_turso_unreachable_at = 0.0  # কখন Turso হারিয়েছে — ৬০ সেকেন্ড পর আবার চেষ্টা হবে
TURSO_RETRY_SECONDS = 60
# Turso write-block fallback (2026-12-29): quota শেষে Turso পড়া যায়,
# লেখা যায় না। তখন লেখা লোকাল SQLite queue-তে জমে, cache থেকে বট
# চলে, লেখা ফিরলে (৩০ মিনিটে একবার probe) queue Turso-তে sync হয়।
_turso_write_blocked = False
_turso_write_blocked_at = 0.0
TURSO_WRITE_PROBE_SECONDS = 1800
_syncing_to_turso = False
_local_lock = threading.RLock()
_local_conn = None
_sync_thread_started = False
_last_view_sync_at = 0.0

# ---- স্পিড (২০২৬-১২-১১): একটাই স্থায়ী কানেকশন + মেমরি ক্যাশ ----
# আগে প্রতিটা ডেটাবেস কাজে নতুন করে Turso কানেকশন খুলে
# "SELECT 1" দিয়ে যাচাই করা হতো — প্রতিবার নেটওয়ার্ক ঘুরে
# আসতে সময় লাগত, আর সেটা বটের মূল থ্রেড আটকে রাখত বলে
# মেনু/কমান্ডের জবাব ধীরে আসত। এখন কানেকশন একবার খুলে
# সারাক্ষণ ধরে রাখা হয়, ভিডিও/অ্যাড লিংকের তালিকা মেমরিতে
# ক্যাশ থাকে (বদল হলেই ক্যাশ মুছে যায়), আর একই ইউজারকে
# বারবার ডেটাবেসে লেখা হয় না। ফিচার সব আগের মতোই।
_db_lock = threading.RLock()
_shared_conn = None
_shared_is_turso = False
# ---- স্পিড রাউন্ড-২ (২০২৬-১২-২৫): কানেকশন পুল ----
# আগে একটাই কানেকশন + একটাই লক ছিল — ২৫০০ ইউজারের সব
# ডেটাবেস কাজ (ভিডিও রেকর্ড, অটো-ডিলিট, ইউজার লেখা) এক
# লাইনে দাঁড়িয়ে থাকত, প্রতিটা Turso round-trip-এ সবাই
# আটকে যেত, কমান্ডে ১৫-২০ সেকেন্ড লাগত। এখন Turso-তে
# ৪টা কানেকশন পাশাপাশি চলে; প্রতিটা কাজ একটা কানেকশন
# ধরে (execute+commit একই কানেকশনে) শেষ হলে ছেড়ে দেয়।
DB_POOL_SIZE = 1  # round-3: 4টা Turso কানেকশন একসাথে লিখতে গিয়ে SQLITE_BUSY-তে সব আটকে যাচ্ছিল; একটাই কানেকশন নিরাপদ
_db_pool = []          # [{"conn":..., "is_turso":bool, "lock":Lock}]
_db_pool_lock = threading.Lock()
_db_pool_rr = 0
_videos_cache = None      # get_all_videos()-এর সারি, None = ক্যাশ খালি
_ad_links_cache = None    # get_ad_links()-এর সারি, None = ক্যাশ খালি
_seen_users = {}          # user_id -> (username, first_name) লেখা হয়ে গেছে
_turso_user_ids = set()   # Turso user list-এ আছে বলে জানা id (আবার লেখা নয়)
_turso_user_ids_loaded = False
_blocked_users = set()    # বট ব্লক করেছে — broadcast/notify এদের কাছে আর যাবে না


def _is_blocked_error(exc):
    """ইউজার বট ব্লক করেছে / অ্যাকাউন্ট মুছে গেছে / চ্যাট আর নেই।"""
    if type(exc).__name__ == "Forbidden":
        return True
    text = str(exc).lower()
    return any(hint in text for hint in (
        "bot was blocked", "user is deactivated", "chat not found",
        "bot can't initiate conversation",
    ))


def _is_network_error(exc):
    """সাময়িক নেট সমস্যা (httpx.ReadError ইত্যাদি) — আবার চেষ্টা করা যায়।"""
    if type(exc).__name__ in ("NetworkError", "TimedOut", "ReadError",
                              "ConnectError", "RemoteProtocolError"):
        return True
    text = str(exc).lower()
    return any(hint in text for hint in (
        "httpx", "readerror", "connection reset", "network error",
    ))


def mark_users_blocked(user_ids):
    """ব্লক চিহ্ন শুধু মেমরি + লোকাল ফাইলে (2027-01-01 write
    reduction): Turso-তে শুধু user list, video list আর ad
    link থাকবে; blocked হিসাব restart-এ হারালেও সমস্যা নেই।
    থ্রেড থেকে ডাকো।"""
    ids = [int(u) for u in dict.fromkeys(user_ids) if u and int(u) > 0]
    if not ids:
        return 0
    _blocked_users.update(ids)
    try:
        with _local_lock:
            lc = _local_conn_get()
            lc.executemany(
                "INSERT OR IGNORE INTO local_blocked_users "
                "(user_id) VALUES (?)", [(i,) for i in ids])
            lc.commit()
    except Exception as exc:
        logger.warning("mark blocked local failed: %s", exc)
    return len(ids)


def _forget_blocked_local(user_id):
    _blocked_users.discard(user_id)
    try:
        _local_execute(
            "DELETE FROM local_blocked_users WHERE user_id = ?",
            (int(user_id),))
    except Exception:
        pass


_blocked_mark_queue = set()
_blocked_mark_lock = threading.Lock()
_blocked_mark_worker_started = False


def queue_mark_blocked(user_ids):
    """ব্লক চিহ্ন পেছনে জমিয়ে একবারে লেখো — প্রতি blocked
    জবাবে আলাদা thread/DB লেখা নয়। মেমরির set সাথে সাথে
    আপডেট হয়, তাই broadcast তখনই বাদ দেবে।"""
    global _blocked_mark_worker_started
    ids = [int(u) for u in user_ids if u and int(u) > 0]
    if not ids:
        return
    _blocked_users.update(ids)
    with _blocked_mark_lock:
        _blocked_mark_queue.update(ids)
        if _blocked_mark_worker_started:
            return
        _blocked_mark_worker_started = True

    def _worker():
        while True:
            time.sleep(15)
            with _blocked_mark_lock:
                batch = list(_blocked_mark_queue)
                _blocked_mark_queue.clear()
            if batch:
                try:
                    mark_users_blocked(batch)
                except Exception:
                    pass

    threading.Thread(target=_worker, daemon=True).start()


_ad_rotation_counter = None  # মেমরিতে ঘূর্ণন গণনা, প্রথমবার ডেটাবেস থেকে
_settings_cache = None  # সব settings মেমরিতে (2026-12-25 speed fix)
_settings_load_lock = threading.Lock()
_settings_loading = False
# অ্যাডমিন প্যানেল instant cache (2026-12-26): প্যানেলের লেখা+বাটন
# আগেই বানিয়ে রাখা হয়, চাপ দিলে DB/thread কোনোটার জন্যই
# অপেক্ষা নেই — শুধু Telegram-এ পাঠানোটাই বাকি থাকে।
_panel_cache = None  # (text, markup)
_panel_cache_lock = threading.Lock()
_panel_refreshing = False
_admin_screen_cache = {}  # key -> (text, markup): videos:0/adlinks/admins
_cached_user_count = None  # stats refresh থেকে, notify confirm-এর জন্য
_pending_view_ids = []  # ভিউ মেমরিতে জমে, ৫ মিনিটে local-এ flush
_views_pending_since = 0.0
VIEW_FLUSH_SECONDS = 300
_video_pos = {}       # video_id -> _videos_cache-এ অবস্থান (O(1) খোঁজা)
_video_unique = {}    # file_unique_id -> (id, title)
_total_views_cache = None  # মোট ভিউ, প্রতি চাপে ৪০০০ সারি যোগ নয়
# Stats-zero fix (2026-12-27): cache ঠান্ডা (None) মানেই 0 নয়।
# শেষ জানা আসল হিসাব আলাদা রাখো — ঠান্ডা অবস্থায় সেটাই দেখাবে,
# জানা না থাকলে loading; ভুল 0 কখনো cache-এ বসবে না।
_last_known_video_total = None
_last_known_total_views = None
_last_known_ad_link_total = None
_last_known_pending_count = None
_last_known_pending_at = 0.0
_user_ids_cache = None       # broadcast/export-এর জন্য, preload থেকে
_user_ids_cache_at = 0.0
_recent_users_cache = None   # (total, [(id, username, first_name), ...])
_recent_users_cache_at = 0.0
_preload_done = threading.Event()
_next_pending_due = None     # পরের pending-delete কখন due (DB query বাঁচাতে)
_next_pending_due_known = False


class _CacheNotReady(Exception):
    """Cache/DB এখনো তৈরি নয় — 0 না দেখিয়ে loading/আগের মান দাও।"""


def _db_authoritative():
    """Turso সেট করা থাকলে ফলব্যাক ফাইলের (খালি) হিসাব আসল নয়।
    Write-blocked (quota) হলে পড়া Turso থেকেই আসে (HTTP read
    পথে), তাই তখনও Turso-ই আসল — লোকাল খালি ফাইল নয়।"""
    if _turso_write_blocked:
        return True
    return not (TURSO_DATABASE_URL and libsql is not None
                and _turso_unreachable)


def _fetch_all_chunked(cur, chunk=500):
    """বড় fetchall একটানা GIL ধরে রাখে না — টুকরো টুকরো নাও।"""
    rows = []
    while True:
        part = cur.fetchmany(chunk)
        if not part:
            break
        rows.extend(tuple(row) for row in part)
        if len(part) < chunk:
            break
        time.sleep(0)  # event loop/health-কে GIL ছাড়ো
    return rows


def _rebuild_video_index():
    global _total_views_cache
    global _last_known_video_total, _last_known_total_views
    _video_pos.clear()
    _video_unique.clear()
    if _videos_cache is None:
        # ঠান্ডা cache: হিসাব অজানা — শেষ জানা মান মুছো না, 0 বসিও না।
        _total_views_cache = None
        return
    total_views = 0
    for i, row in enumerate(_videos_cache):
        _video_pos[row[0]] = i
        if len(row) > 5 and row[5]:
            _video_unique[row[5]] = (row[0], row[2])
        total_views += row[3] or 0
        if i and i % 1000 == 0:
            time.sleep(0)
    _total_views_cache = total_views
    _last_known_video_total = len(_videos_cache)
    _last_known_total_views = total_views


def video_display_no(video_id):
    """ইউজারকে দেখানো নম্বর: মোট ভিডিওর মধ্যে অবস্থান (১..মোট)।

    DB id-তে ফাঁক থাকতে পারে (মোছা/ফলব্যাক), তাই কাঁচা id
    দেখালে নম্বর ৬৭৭ থেকে ৩৭৩৪-এ লাফ দেয় (2026-12-28)।
    Cache-এ অবস্থান জানা থাকলে সেটাই দেখাও — নতুন batch-এর
    নম্বর সবসময় মোট হিসাবের শেষে টানা থাকবে।"""
    if _videos_cache is not None:
        pos = _video_pos.get(video_id)
        if pos is not None and pos < len(_videos_cache):
            return len(_videos_cache) - pos
    return video_id

# এই এররগুলো SQL-এর নিজের ভুল (যেমন কলাম আগেই আছে) —
# কানেকশন ভাঙেনি, তাই আবার কানেক্ট/ফলব্যাক করা যাবে না।
_SQL_ERROR_HINTS = (
    "already exists", "duplicate column", "no such table",
    "no such column", "constraint", "syntax error", "readonly",
)


_cache_refreshing = set()
_cache_refresh_lock = threading.Lock()


def _refresh_cache_bg(name, loader):
    """ক্যাশ পেছনের থ্রেডে নতুন করে ভরো; ততক্ষণ পুরনোটাই চলবে।
    Event loop-এ কখনো ডেটাবেসের জন্য অপেক্ষা হবে না।"""
    with _cache_refresh_lock:
        if name in _cache_refreshing:
            return
        _cache_refreshing.add(name)

    def _run():
        try:
            loader()
        except Exception as exc:
            logger.warning("cache refresh %s failed: %s", name, exc)
        finally:
            with _cache_refresh_lock:
                _cache_refreshing.discard(name)

    threading.Thread(target=_run, daemon=True).start()


_videos_load_lock = threading.Lock()
_ad_links_load_lock = threading.Lock()


def _http_fetch_retry(sql, params, label):
    """HTTP read এক page, ৩ বার চেষ্টা (users pagination-এর মতোই)।"""
    last_exc = None
    for attempt in range(3):
        try:
            return _turso_http_read(sql, params).fetchall()
        except Exception as exc:
            last_exc = exc
            if attempt < 2:
                time.sleep(0.5 * (attempt + 1))
    raise RuntimeError(
        f"{label} http page failed params={params}: {last_exc}")


def _load_paginated_rows(label, page_sql, chunk=1000):
    """Keyset pagination-এ সব সারি আনো (id > শেষটা, ASC)।

    Videos (৪৩০৮) একটানা বড় query-তে মাঝে মাঝে
    'turso unreachable' খাচ্ছিল — একবার উঠে আবার ব্যর্থ।
    Users-এর মতোই ছোট page: Turso থাকলে সরাসরি HTTP read
    (write-blocked/unreachable হলেও পড়া চলে), প্রতি page
    ৩ বার চেষ্টা; HTTP না হলে DB কানেকশনে একই pagination।
    কোনো page ব্যর্থ হলে এরর ওঠে — আংশিক তালিকা cache-এ
    বসে না, পুরনো cache-ও খালি হয় না।"""
    chunk = max(100, min(int(chunk or 1000), 2000))

    def _pages(fetch):
        rows, last_id, page = [], 0, 0
        while True:
            page += 1
            part = [tuple(r) for r in fetch(page_sql, (last_id, chunk))]
            if not part:
                break
            if int(part[-1][0]) <= last_id:
                raise RuntimeError(
                    f"{label} pagination: id egocche na "
                    f"(page={page} last_id={last_id})")
            rows.extend(part)
            last_id = int(part[-1][0])
            if len(part) < chunk:
                break
            time.sleep(0)
        return rows, page

    if TURSO_DATABASE_URL and TURSO_AUTH_TOKEN:
        try:
            rows, pages = _pages(
                lambda sql, params: _http_fetch_retry(sql, params, label))
            logger.info(
                "%s paginated load: rows=%s pages=%s source=http",
                label, len(rows), pages)
            return rows
        except Exception as exc:
            logger.warning(
                "%s http paginated load failed (%s) — "
                "db connection-e chesta", label, exc)
    conn = db_connect()
    try:
        rows, pages = _pages(
            lambda sql, params: conn.execute(sql, params).fetchall())
    finally:
        conn.close()
    if (TURSO_DATABASE_URL and _turso_unreachable
            and not _turso_write_blocked and not rows):
        # লোকাল খালি ফাইলের হিসাব আসল নয় — 0 বসিও না।
        raise _CacheNotReady("turso unreachable")
    logger.info(
        "%s paginated load: rows=%s pages=%s source=db",
        label, len(rows), pages)
    return rows


def _load_videos_paginated(chunk=1000):
    rows = _load_paginated_rows(
        "videos",
        "SELECT id, file_id, title, views, added_at, "
        "COALESCE(file_unique_id, '') FROM videos "
        "WHERE id > ? ORDER BY id ASC LIMIT ?",
        chunk=chunk)
    rows.reverse()  # cache নতুন→পুরনো (DESC) ক্রমে থাকে
    return rows


def _load_ad_links_paginated(chunk=1000):
    return _load_paginated_rows(
        "ad_links",
        "SELECT id, url FROM ad_links "
        "WHERE id > ? ORDER BY id ASC LIMIT ?",
        chunk=chunk)


def _apply_local_view_deltas():
    """Cache-এর view = Turso ভিত্তি + লোকাল delta + মেমরির
    জমা ভিউ। ভিউ Turso-তে লেখা হয় না, তাই refresh-এ
    delta আবার যোগ না করলে stats-এর ভিউ কমে যেত।"""
    global _videos_cache
    if _videos_cache is None:
        return
    deltas = {}
    try:
        for vid, delta in _local_rows(
                "SELECT video_id, delta FROM local_view_deltas"):
            deltas[int(vid)] = deltas.get(int(vid), 0) + int(delta or 0)
    except Exception:
        pass
    for vid in list(_pending_view_ids):
        deltas[int(vid)] = deltas.get(int(vid), 0) + 1
    if not deltas:
        return
    _videos_cache = [
        (r[0], r[1], r[2], (r[3] or 0) + deltas.get(int(r[0]), 0),
         r[4], r[5]) if int(r[0]) in deltas else r
        for r in _videos_cache]


def _load_videos_cache_sync(force=False):
    """ভিডিও cache থ্রেডে সরাসরি ভরো (preload/stats/backup)।
    HTTP paginated read; ব্যর্থ হলে পুরনো cache অক্ষত থাকে,
    খালি ফলব্যাককে আসল ধরে 0 বসে না।"""
    global _videos_cache
    if _videos_cache is not None and not force:
        return _videos_cache
    with _videos_load_lock:
        if _videos_cache is not None and not force:
            return _videos_cache
        try:
            rows = _load_videos_paginated()
        except Exception as exc:
            if _videos_cache:
                logger.warning(
                    "videos refresh failed (%s) — purono cache-i "
                    "cholche (%s videos)", exc, len(_videos_cache))
                return _videos_cache
            local = _local_video_rows()
            if local:
                _videos_cache = local
                _rebuild_video_index()
                return _videos_cache
            raise
        if not rows and _last_known_video_total:
            # জানা হিসাব থাকতে খালি ফল আসল নয় — পুরনোটা রাখো।
            if _videos_cache:
                logger.warning(
                    "videos load khali elo (last_known=%s) — "
                    "purono cache-i cholche", _last_known_video_total)
                return _videos_cache
            local = _local_video_rows()
            if local:
                _videos_cache = local
                _rebuild_video_index()
                return _videos_cache
            raise _CacheNotReady("turso unreachable")
        if not _db_authoritative() and not rows:
            local = _local_video_rows()
            if local:
                _videos_cache = local
                _rebuild_video_index()
                return _videos_cache
            raise _CacheNotReady("turso unreachable")
        _videos_cache = rows
        _merge_local_videos()
        _apply_local_view_deltas()
        _rebuild_video_index()
        return _videos_cache


def _load_ad_links_cache_sync(force=False):
    """অ্যাড লিংক cache থ্রেডে সরাসরি ভরো (HTTP paginated;
    ব্যর্থ হলে পুরনো cache অক্ষত, খালি/0 বসে না)।"""
    global _ad_links_cache, _last_known_ad_link_total
    if _ad_links_cache is not None and not force:
        return _ad_links_cache
    with _ad_links_load_lock:
        if _ad_links_cache is not None and not force:
            return _ad_links_cache
        try:
            rows = _load_ad_links_paginated()
        except Exception as exc:
            if _ad_links_cache:
                logger.warning(
                    "ad_links refresh failed (%s) — purono cache-i "
                    "cholche (%s links)", exc, len(_ad_links_cache))
                return _ad_links_cache
            local = _local_rows(
                "SELECT id, url FROM ad_links ORDER BY id")
            if local:
                _ad_links_cache = local
                _last_known_ad_link_total = len(local)
                return _ad_links_cache
            raise
        if not rows and _last_known_ad_link_total:
            if _ad_links_cache:
                logger.warning(
                    "ad_links load khali elo (last_known=%s) — "
                    "purono cache-i cholche",
                    _last_known_ad_link_total)
                return _ad_links_cache
            local = _local_rows(
                "SELECT id, url FROM ad_links ORDER BY id")
            if local:
                _ad_links_cache = local
                _last_known_ad_link_total = len(local)
                return _ad_links_cache
            raise _CacheNotReady("turso unreachable")
        if not _db_authoritative() and not rows:
            local = _local_rows(
                "SELECT id, url FROM ad_links ORDER BY id")
            if local:
                _ad_links_cache = local
                _last_known_ad_link_total = len(local)
                return _ad_links_cache
            raise _CacheNotReady("turso unreachable")
        have = {r[1] for r in rows}
        rows = rows + [r for r in _local_rows(
            "SELECT id, url FROM ad_links ORDER BY id")
            if r[1] not in have]
        _ad_links_cache = rows
        _last_known_ad_link_total = len(rows)
        return _ad_links_cache


def _invalidate_videos_cache():
    # পুরনো cache রেখে পেছনে নতুনটা ভরো; ঠান্ডা থাকলেও ভরো,
    # যাতে stats/watch ভুল 0/খালি না দেখায়।
    _refresh_cache_bg(
        "videos", lambda: _load_videos_cache_sync(force=True))


def _invalidate_ad_links_cache():
    _refresh_cache_bg(
        "ad_links", lambda: _load_ad_links_cache_sync(force=True))


def _open_connection():
    """নতুন আসল কানেকশন খোলো। Returns (conn, is_turso)।

    Turso সেট করা থাকলে অনলাইন ডেটাবেসে যায় — Render restart
    হলেও ডেটা থাকে। যাওয়া না গেলে বট বন্ধ না হয়ে আপাতত
    SQLite ফাইলে চলে, আর /stats-এ সেটা দেখিয়ে দেয়।
    "SELECT 1" যাচাইটা এখন শুধু কানেকশন খোলার সময় একবারই হয়,
    প্রতিটা কাজে নয়।
    """
    global _turso_unreachable, _turso_unreachable_at
    if TURSO_DATABASE_URL and libsql is not None and not _turso_unreachable:
        try:
            conn = libsql.connect(
                TURSO_DATABASE_URL, auth_token=TURSO_AUTH_TOKEN or ""
            )
            conn.execute("SELECT 1").fetchone()
            return conn, True
        except Exception as exc:
            if _is_write_blocked_error(exc):
                # লেখা বন্ধ, কিন্তু Turso আছে — unreachable ধরে
                # খালি লোকাল ফাইলে নামা যাবে না; পড়া HTTP পথে।
                _note_write_blocked(exc)
                return conn, True
            _turso_unreachable = True
            _turso_unreachable_at = time.time()
            logger.warning("Turso-te jawa jayni (%s) — apatoto file-e cholche", exc)
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    try:
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA busy_timeout=5000")
    except Exception:
        pass
    _ensure_tables(conn)  # ফলব্যাক ফাইলে টেবিল না থাকলে বট ভেঙে পড়বে
    return conn, False


def _ensure_tables(conn):
    """ফলব্যাক ফাইলে টেবিল না থাকলে বানিয়ে নাও (বট যাতে না ভাঙে)।"""
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users ("
        "user_id INTEGER PRIMARY KEY, "
        "username TEXT, first_name TEXT, joined_at TEXT, "
        "blocked INTEGER NOT NULL DEFAULT 0)"
    )
    conn.execute(
        "CREATE TABLE IF NOT EXISTS videos ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "file_id TEXT NOT NULL, title TEXT, "
        "views INTEGER NOT NULL DEFAULT 0, added_at TEXT, "
        "file_unique_id TEXT)"
    )
    conn.execute(
        "CREATE TABLE IF NOT EXISTS settings ("
        "key TEXT PRIMARY KEY, value TEXT)"
    )
    conn.execute(
        "CREATE TABLE IF NOT EXISTS ad_links ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "url TEXT NOT NULL, added_at TEXT)"
    )
    conn.execute(
        "CREATE TABLE IF NOT EXISTS pending_deletes ("
        "chat_id INTEGER NOT NULL, message_id INTEGER NOT NULL, "
        "delete_at REAL NOT NULL, "
        "PRIMARY KEY (chat_id, message_id))"
    )
    conn.execute(
        "CREATE TABLE IF NOT EXISTS broadcast_messages ("
        " batch_id INTEGER, chat_id INTEGER, message_id INTEGER)"
    )
    conn.commit()
    _create_indexes(conn)


def _create_indexes(conn):
    # বড় টেবিলে খোঁজা/মোছা দ্রুত করতে (2026-12-25)।
    for sql in (
        "CREATE INDEX IF NOT EXISTS idx_pending_deletes_due "
        "ON pending_deletes(delete_at)",
        "CREATE INDEX IF NOT EXISTS idx_videos_unique "
        "ON videos(file_unique_id)",
        "CREATE INDEX IF NOT EXISTS idx_users_joined "
        "ON users(joined_at DESC, user_id DESC)",
        "CREATE INDEX IF NOT EXISTS idx_broadcast_batch "
        "ON broadcast_messages(batch_id)",
        # Covering index: due/broadcast query টেবিলে না গিয়েই জবাব।
        "CREATE INDEX IF NOT EXISTS idx_pending_due_cover "
        "ON pending_deletes(delete_at, chat_id, message_id)",
        "CREATE INDEX IF NOT EXISTS idx_broadcast_cover "
        "ON broadcast_messages(batch_id, chat_id, message_id)",
        "CREATE INDEX IF NOT EXISTS idx_users_blocked "
        "ON users(blocked, user_id)",
        "CREATE INDEX IF NOT EXISTS idx_ad_links_url "
        "ON ad_links(url)",
    ):
        try:
            conn.execute(sql)
        except Exception:
            pass
    try:
        conn.commit()
    except Exception:
        pass


def _pool_size():
    return DB_POOL_SIZE if (TURSO_DATABASE_URL and libsql is not None) else 1


def _ensure_pool():
    with _db_pool_lock:
        while len(_db_pool) < _pool_size():
            _db_pool.append(
                {"conn": None, "is_turso": False, "lock": threading.Lock(),
                 "last_used": 0.0}
            )
        return list(_db_pool)


def _acquire_slot():
    """খালি কানেকশন স্লট নাও (লক ধরে); সব ব্যস্ত থাকলে অপেক্ষা।"""
    global _db_pool_rr
    slots = _ensure_pool()
    with _db_pool_lock:
        start = _db_pool_rr
        _db_pool_rr += 1
    for i in range(len(slots)):
        slot = slots[(start + i) % len(slots)]
        if slot["lock"].acquire(blocking=False):
            return slot
    slot = slots[start % len(slots)]
    slot["lock"].acquire()
    return slot


def _slot_conn(slot):
    """স্লটের কানেকশন দাও; না থাকলে খোলো, Turso ফিরলে আবার যুক্ত হও।"""
    global _turso_unreachable, _turso_unreachable_at
    if slot["conn"] is None:
        slot["conn"], slot["is_turso"] = _open_connection()
    elif (
        not slot["is_turso"]
        and _turso_unreachable
        and TURSO_DATABASE_URL
        and libsql is not None
        and time.time() - _turso_unreachable_at >= TURSO_RETRY_SECONDS
    ):
        _turso_unreachable = False
        try:
            conn = libsql.connect(
                TURSO_DATABASE_URL, auth_token=TURSO_AUTH_TOKEN
            )
            conn.execute("SELECT 1").fetchone()
        except Exception as exc:
            if _is_write_blocked_error(exc):
                _note_write_blocked(exc)
                _turso_unreachable = False
                _drop_slot_conn(slot)
                slot["conn"], slot["is_turso"] = conn, True
                return slot["conn"]
            _turso_unreachable = True
            _turso_unreachable_at = time.time()
            logger.warning("Turso ekhono asheni (%s) — file-ei cholche", exc)
        else:
            _drop_slot_conn(slot)
            slot["conn"], slot["is_turso"] = conn, True
            _invalidate_videos_cache()
            _invalidate_ad_links_cache()
            # DB বদলেছে: settings/user cache আবার ভরতে হবে,
            # stats-এর আগের মান থাকবে (loading/zero নয়)।
            globals()["_settings_cache"] = None
            globals()["_user_ids_cache"] = None
            globals()["_recent_users_cache"] = None
            _drop = globals().get("_drop_admin_text_cache")
            if _drop:
                _drop()
            logger.info("Turso abar jukto hoyeche — sthayi database-e fire gelam")
    return slot["conn"]


def _drop_slot_conn(slot):
    if slot["conn"] is not None:
        try:
            slot["conn"].close()
        except Exception:
            pass
    slot["conn"] = None
    slot["is_turso"] = False


def _is_sql_error(exc):
    text = str(exc).lower()
    return any(hint in text for hint in _SQL_ERROR_HINTS)


def _run_db_on_slot(slot, method, sql, params):
    """স্লটের কানেকশনে SQL চালাও; কানেকশন ভাঙলে একবার আবার
    কানেক্ট করে চেষ্টা করো, তাও না হলে ফাইলে ফলব্যাক করো।
    স্লটের লক ডাকার আগেই ধরা থাকে।"""
    global _turso_unreachable, _turso_unreachable_at
    if _is_local_routed_sql(sql):
        return _local_execute(sql, params)
    # পড়া আর লেখা আলাদা পথ: write-blocked/unreachable অবস্থায়
    # SELECT libsql-এ না পাঠিয়ে HTTP read দিয়ে আনো — preload
    # যেন খালি লোকাল ফাইলে নেমে 0 না দেখায়।
    if (_is_read_sql(sql) and TURSO_DATABASE_URL
            and (_turso_write_blocked or _turso_unreachable)):
        try:
            return _turso_http_read(sql, params)
        except Exception as exc:
            logger.warning("turso http read failed: %s", exc)
    conn = _slot_conn(slot)
    # অনেকক্ষণ idle থাকলে Turso কানেকশন মরে থাকতে পারে —
    # প্রথম আসল query-তেই ঝুলে না থেকে আগে ছোট্ট SELECT 1
    # দিয়ে যাচাই করো; মরা হলে ফেলে নতুন কানেকশন খোলো।
    # (self-warm প্রতি ৪ মিনিটে এটা আগেই করে রাখে, তাই
    # সাধারণত এই probe লাগেই না।)
    _idle = time.time() - float(slot.get("last_used") or 0)
    if (slot["is_turso"] and slot.get("last_used") and _idle > 180
            and not str(sql).strip().upper().startswith("SELECT 1")):
        try:
            conn.execute("SELECT 1").fetchone()
        except Exception as exc:
            logger.warning(
                "Turso idle connection stale (%s) — reconnect korchi", exc)
            _drop_slot_conn(slot)
            conn, is_turso = _open_connection()
            slot["conn"], slot["is_turso"] = conn, is_turso
    slot["last_used"] = time.time()
    try:
        if params is None:
            return getattr(conn, method)(sql)
        return getattr(conn, method)(sql, params)
    except Exception as exc:
        if "no such table" in str(exc).lower():
            try:
                _ensure_tables(conn)
                if params is None:
                    return getattr(conn, method)(sql)
                return getattr(conn, method)(sql, params)
            except Exception:
                raise exc
        if _is_write_blocked_error(exc) and not _syncing_to_turso:
            _note_write_blocked(exc)
            try:
                slot["conn"].rollback()
            except Exception:
                pass
            if str(sql).lstrip().upper().startswith(
                    ("INSERT", "UPDATE", "DELETE", "REPLACE",
                     "CREATE", "ALTER", "DROP")):
                return _local_execute(sql, params)
            if _is_read_sql(sql):
                # libsql SELECT write-blocked খেলেও পড়া HTTP দিয়ে।
                return _turso_http_read(sql, params)
            raise
        if not slot["is_turso"] or _is_sql_error(exc):
            raise
        if _is_read_sql(sql) and TURSO_DATABASE_URL:
            try:
                return _turso_http_read(sql, params)
            except Exception as exc_http:
                logger.warning(
                    "turso http read failed: %s", exc_http)
        logger.warning("Turso connection hariye geche (%s) — abar connect korchi", exc)
        _drop_slot_conn(slot)
        try:
            conn, is_turso = _open_connection()
            slot["conn"], slot["is_turso"] = conn, is_turso
            if params is None:
                return getattr(conn, method)(sql)
            return getattr(conn, method)(sql, params)
        except Exception as exc2:
            if _is_sql_error(exc2):
                raise
            logger.warning("Turso-te abar jawa jayni (%s) — file-e cholche", exc2)
            _turso_unreachable = True
            _turso_unreachable_at = time.time()
            _drop_slot_conn(slot)
            conn = sqlite3.connect(DB_PATH, check_same_thread=False)
            slot["conn"], slot["is_turso"] = conn, False
            _ensure_tables(conn)
            _invalidate_videos_cache()
            _invalidate_ad_links_cache()
            # DB বদলেছে: settings/user cache আবার ভরতে হবে,
            # stats-এর আগের মান থাকবে (loading/zero নয়)।
            globals()["_settings_cache"] = None
            globals()["_user_ids_cache"] = None
            globals()["_recent_users_cache"] = None
            _drop = globals().get("_drop_admin_text_cache")
            if _drop:
                _drop()
            if params is None:
                return getattr(conn, method)(sql)
            return getattr(conn, method)(sql, params)


class _SharedConnection:
    """db_connect()-এর ফেরত দেওয়া মোড়ক।

    প্রথম কাজে পুল থেকে একটা কানেকশন স্লট ধরে রাখে, যাতে
    execute+commit একই কানেকশনে হয়; close() করলে স্লট
    ছেড়ে দেয়। close() না করলেও পরের কাজে আটকাবে না —
    সব জায়গায় try/finally-তে close() আছেই।
    """

    def __init__(self):
        self._slot = None
        self._ops = 0
        self._dirty = False

    def _get_slot(self):
        if self._slot is None:
            self._slot = _acquire_slot()
        return self._slot

    def _run(self, method, sql, params):
        # SQLITE_BUSY এলে (অন্য লেখা চলছে) একটু অপেক্ষা করে আবার
        # চেষ্টা — শুধু প্রথম কাজে, যাতে আগের অসমাপ্ত লেখা
        # rollback-এ হারিয়ে না যায়।
        for attempt in range(6):
            try:
                result = _run_db_on_slot(
                    self._get_slot(), method, sql, params
                )
                self._ops += 1
                if not str(sql).lstrip().upper().startswith(
                        ("SELECT", "PRAGMA")):
                    self._dirty = True
                return result
            except Exception as exc:
                if (
                    self._ops == 0
                    and "busy" in str(exc).lower()
                    and attempt < 5
                ):
                    try:
                        self._slot["conn"].rollback()
                    except Exception:
                        pass
                    time.sleep(0.2 * (attempt + 1))
                    continue
                raise

    def execute(self, sql, params=None):
        return self._run("execute", sql, params)

    def executemany(self, sql, params):
        return self._run("executemany", sql, params)

    def commit(self):
        slot = self._get_slot()
        conn = _slot_conn(slot)
        for attempt in range(6):
            try:
                conn.commit()
                self._ops = 0
                self._dirty = False
                return
            except Exception as exc:
                if "busy" in str(exc).lower() and attempt < 5:
                    time.sleep(0.2 * (attempt + 1))
                    continue
                if _is_write_blocked_error(exc):
                    _note_write_blocked(exc)
                    try:
                        conn.rollback()
                    except Exception:
                        pass
                    self._ops = 0
                    self._dirty = False
                    if _syncing_to_turso:
                        # Probe/sync-এ commit ব্যর্থতা চাপা দিলে
                        # লেখা ফিরেছে ভেবে local queue মুছে
                        # যেত (211 ভিডিও backup-এ না আসার
                        # সম্ভাব্য কারণ)। এখানে এরর ওঠবেই।
                        raise
                    return
                if slot["is_turso"] and not _is_sql_error(exc):
                    logger.warning("Turso commit failed (%s) — reconnect hobe", exc)
                    _drop_slot_conn(slot)
                    return
                raise

    def close(self):
        if self._slot is not None:
            slot, self._slot = self._slot, None
            # খোলা interactive transaction থাকলে বন্ধ করো — না হলে
            # Turso-তে lock/idle stream আটকে থেকে পরের লেখায়
            # SQLITE_BUSY আর "stream idle" rollback আসে।
            # শুধু অসমাপ্ত লেখা থাকলেই rollback — আগে প্রতি
            # close-এই Turso round-trip হতো (SELECT-এর পরেও),
            # একমাত্র DB স্লট অকারণে আটকে থাকত।
            if slot["conn"] is not None and self._dirty:
                try:
                    slot["conn"].rollback()
                except Exception:
                    pass
            slot["last_used"] = time.time()
            slot["lock"].release()


def db_connect():
    """ডেটাবেসের স্থায়ী কানেকশনের মোড়ক দাও (প্রতিবার নতুন নয়)।"""
    return _SharedConnection()


def db_storage_label():
    """ইউজার তালিকা কোথায় থাকছে, /stats-এ দেখানোর জন্য।"""
    if TURSO_DATABASE_URL and libsql is not None:
        if _turso_write_blocked:
            return "⚠️ Turso লেখা বন্ধ, আপাতত লোকাল ফাইলে চলছে"
        if _turso_unreachable:
            return "⚠️ Turso-তে যাওয়া যায়নি, আপাতত ফাইলে চলছে"
        return "Turso (স্থায়ী ✅)"
    if TURSO_DATABASE_URL and libsql is None:
        return "⚠️ Turso সেট করা, কিন্তু libsql ইনস্টল হয়নি"
    return "অস্থায়ী ফাইল ⚠️ (restart-এ মুছে যেতে পারে)"


# ---------------- লোকাল fallback queue ----------------
def _is_write_blocked_error(exc):
    text = str(exc).lower()
    return any(h in text for h in (
        "write operations are forbidden", "writes are blocked",
        "temporarily blocked", "exceeded your usage quota",
        "upgrade your plan", "quota critical"))


def _note_write_blocked(exc):
    global _turso_write_blocked, _turso_write_blocked_at
    if not _turso_write_blocked:
        logger.warning(
            "Turso write blocked (%s) — local queue-te cholche", exc)
    _turso_write_blocked = True
    _turso_write_blocked_at = time.time()


class _HttpCursor:
    """Turso HTTP read-এর ফল — sqlite cursor-এর মতোই ব্যবহার।"""

    def __init__(self, rows):
        self._rows = [tuple(r) for r in rows]
        self._pos = 0
        self.lastrowid = None
        self.rowcount = len(self._rows)

    def fetchone(self):
        if self._pos >= len(self._rows):
            return None
        row = self._rows[self._pos]
        self._pos += 1
        return row

    def fetchmany(self, n=1):
        part = self._rows[self._pos:self._pos + n]
        self._pos += len(part)
        return part

    def fetchall(self):
        part = self._rows[self._pos:]
        self._pos = len(self._rows)
        return part


def _turso_http_read(sql, params=None):
    """Turso থেকে শুধু পড়ো HTTP pipeline দিয়ে।

    Quota write-block-এ libsql কানেকশনের SELECT-ও write-blocked
    এরর দেয় (transaction খুলতে গিয়ে), অথচ dashboard-এ পড়া
    যায়। HTTP execute আলাদা পথ — লেখা বন্ধ থাকলেও preload/
    cache-এর পড়া (users/videos/ad_links/settings) এখান দিয়ে
    আসবে। লেখা কখনো এই পথে যাবে না।"""
    url = (TURSO_DATABASE_URL or "").strip()
    if not url or not TURSO_AUTH_TOKEN:
        raise RuntimeError("turso http read: url/token nei")
    if url.startswith("libsql://"):
        url = "https://" + url[len("libsql://"):]
    elif url.startswith("wss://"):
        url = "https://" + url[len("wss://"):]
    elif url.startswith("ws://"):
        url = "http://" + url[len("ws://"):]
    url = url.rstrip("/") + "/v2/pipeline"
    args = []
    for v in (params or ()):
        if v is None:
            args.append({"type": "null"})
        elif isinstance(v, bool):
            args.append({"type": "integer", "value": str(int(v))})
        elif isinstance(v, int):
            args.append({"type": "integer", "value": str(v)})
        elif isinstance(v, float):
            args.append({"type": "float", "value": v})
        else:
            args.append({"type": "text", "value": str(v)})
    body = json.dumps({"requests": [
        {"type": "execute",
         "stmt": {"sql": str(sql), "args": args}},
        {"type": "close"}]}).encode()
    req = urllib.request.Request(
        url, data=body, method="POST",
        headers={"Authorization": "Bearer " + TURSO_AUTH_TOKEN,
                 "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read().decode())
    result = (data.get("results") or [{}])[0]
    if result.get("type") == "error":
        raise RuntimeError(
            "turso http read: %s" % (result.get("error") or result))
    rows = []
    for row in ((result.get("response") or {}).get("result") or {}
                ).get("rows") or []:
        vals = []
        for cell in row:
            t = cell.get("type")
            v = cell.get("value")
            if t == "null":
                vals.append(None)
            elif t == "integer":
                vals.append(int(v))
            elif t == "float":
                vals.append(float(v))
            else:
                vals.append(v)
        rows.append(tuple(vals))
    return _HttpCursor(rows)


def _is_read_sql(sql):
    return str(sql).lstrip().upper().startswith(
        ("SELECT", "PRAGMA", "WITH"))


def _local_conn_get():
    global _local_conn
    if _local_conn is None:
        conn = sqlite3.connect(DB_PATH, check_same_thread=False)
        try:
            conn.execute("PRAGMA journal_mode=WAL")
            conn.execute("PRAGMA busy_timeout=5000")
        except Exception:
            pass
        _ensure_tables(conn)
        conn.execute(
            "CREATE TABLE IF NOT EXISTS local_view_deltas ("
            "video_id INTEGER PRIMARY KEY, delta INTEGER NOT NULL)")
        conn.execute(
            "CREATE TABLE IF NOT EXISTS local_ops ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, sql TEXT, params TEXT)")
        conn.execute(
            "CREATE TABLE IF NOT EXISTS local_meta ("
            "key TEXT PRIMARY KEY, value TEXT)")
        conn.execute(
            "CREATE TABLE IF NOT EXISTS local_blocked_users ("
            "user_id INTEGER PRIMARY KEY)")
        conn.commit()
        _local_conn = conn
    return _local_conn


def _local_execute(sql, params=None):
    with _local_lock:
        conn = _local_conn_get()
        cur = conn.execute(sql, params or ())
        if not str(sql).lstrip().upper().startswith(("SELECT", "PRAGMA")):
            conn.commit()
        return cur


def _local_rows(sql, params=None):
    with _local_lock:
        return [tuple(r) for r in
                _local_conn_get().execute(sql, params or ()).fetchall()]


def _local_meta_get(key):
    rows = _local_rows("SELECT value FROM local_meta WHERE key=?", (key,))
    return rows[0][0] if rows else None


def _local_meta_set(key, value):
    _local_execute(
        "INSERT INTO local_meta (key, value) VALUES (?, ?) "
        "ON CONFLICT(key) DO UPDATE SET value=excluded.value",
        (key, str(value)))


def _is_local_routed_sql(sql):
    """Turso-তে শুধু user list, video list, ad links
    (2027-01-01): pending_deletes/broadcast_messages সবসময়
    লোকাল (sync চললেও), settings-এর লেখা লোকাল (পড়া
    Turso থেকে আসে, লোকাল মান তার ওপরে বসে — পুরনো
    settings/extra admin প্রথম চালুতে হারায় না)।
    Write-blocked থাকলে user/video/ad লেখাও লোকাল queue-তে;
    sync চলাকালে সেই queue-র লেখা Turso-তে যায়।"""
    text = str(sql).upper()
    if "PENDING_DELETES" in text or "BROADCAST_MESSAGES" in text:
        return True
    stripped = text.lstrip()
    is_write = stripped.startswith(
        ("INSERT", "UPDATE", "DELETE", "REPLACE",
         "CREATE", "ALTER", "DROP"))
    if is_write and "SETTINGS" in text and not _syncing_to_turso:
        return True
    if _syncing_to_turso:
        return False
    if _turso_write_blocked and is_write:
        return True
    return False


def _queue_local_op(sql, params):
    _local_execute(
        "INSERT INTO local_ops (sql, params) VALUES (?, ?)",
        (sql, json.dumps(list(params or ()))))


def _local_video_rows():
    return _local_rows(
        "SELECT id, file_id, title, views, added_at, "
        "COALESCE(file_unique_id, '') FROM videos WHERE id < 0 "
        "ORDER BY id ASC")


def _merge_local_videos():
    global _videos_cache
    if _videos_cache is None:
        return
    have_ids = {r[0] for r in _videos_cache}
    have_unique = {r[5] for r in _videos_cache if len(r) > 5 and r[5]}
    extra = [r for r in _local_video_rows()
             if r[0] not in have_ids
             and not (r[5] and r[5] in have_unique)]
    if extra:
        _videos_cache[:0] = extra
        _rebuild_video_index()


def _local_user_rows():
    return _local_rows(
        "SELECT user_id, username, first_name, "
        "COALESCE(blocked, 0) FROM users")


def _pending_track_user_ids():
    """track queue-তে জমা (এখনো লেখা হয়নি) user id-গুলো।"""
    queue = globals().get("_track_queue")
    if not queue:
        return []
    lock = globals().get("_track_queue_lock")
    try:
        if lock is not None:
            with lock:
                return [item[0] for item in list(queue)]
        return [item[0] for item in list(queue)]
    except Exception:
        return []


_seed_user_ids_cache = None


def _seed_user_ids():
    global _seed_user_ids_cache
    if _seed_user_ids_cache is not None:
        return _seed_user_ids_cache
    ids = []
    try:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "seed_users.txt")
        with open(path, encoding="utf-8", errors="ignore") as f:
            ids = [int(ln) for ln in (x.strip() for x in f)
                   if ln.isdigit() and int(ln) > 0]
    except Exception:
        ids = []
    _seed_user_ids_cache = ids
    return ids


def _union_user_ids(base_ids):
    """সব জানা উৎসের user id এক তালিকায়, duplicate বাদে।

    Turso তালিকা + আগের cache + লোকাল queue + মেমরিতে দেখা
    (_seen_users) + track queue-তে জমা নতুন user — কোনোটাই
    বাদ যাবে না। আগে export শুধু Turso/cache ধরে চলত, তাই
    Stats-এ ৯১৮০ দেখালেও /exportusers-এ মেমরি/লোকালের নতুন
    user বাদ পড়ে ৯১৭৪ আসত।"""
    out, known = [], set()
    sources = [base_ids or [], _user_ids_cache or []]
    try:
        sources.append([r[0] for r in _local_user_rows()])
    except Exception:
        pass
    sources.append(list(_seen_users.keys()))
    sources.append(_pending_track_user_ids())
    sources.append(_seed_user_ids())
    for source in sources:
        for uid in source:
            try:
                uid = int(uid)
            except (TypeError, ValueError):
                continue
            if uid > 0 and uid not in known:
                known.add(uid)
                out.append(uid)
    return out


def _merge_local_users():
    """লোকাল queue + মেমরির নতুন ইউজার cache-এ মেশাও
    (export/stats/broadcast — সব জায়গায় একই হিসাব)।"""
    global _cached_user_count, _user_ids_cache
    try:
        rows = _local_user_rows()
    except Exception:
        rows = []
    for uid, username, first_name, blocked in rows:
        _seen_users.setdefault(uid, (username or "", first_name or ""))
        if blocked:
            _blocked_users.add(uid)
    try:
        for (uid,) in _local_rows(
                "SELECT user_id FROM local_blocked_users"):
            _blocked_users.add(int(uid))
    except Exception:
        pass
    if _user_ids_cache is not None:
        _user_ids_cache = _union_user_ids(_user_ids_cache)
        _cached_user_count = len(_user_ids_cache)


def _seed_import():
    """bot.py-র পাশে seed_users.txt / seed_videos.txt থাকলে
    startup-এ (preload cache ভরার পরে) সেগুলো local queue-তে
    যোগ করো — Telegram-এ /importusers /importvideos না দিয়েই,
    GitHub/Railway deploy-এর সাথেই ফাইল দুটো গেলে বট নিজেই
    তুলে নেবে। Cache/local-এ আগে থেকেই থাকা user/video/ad
    link আবার ঢোকে না (file_unique_id/file_id/url দিয়ে
    dedupe), তাই প্রতি restart-এ চালালেও duplicate হয় না;
    Turso লেখা ফিরলে local queue sync-এ এগুলো Turso-তে
    উঠবে, তার পরের restart-এ cache-এই থাকায় নতুন করে
    কিছু ঢুকবে না। Cache লোড ব্যর্থ হলে (Turso unreachable)
    পুরো seed-ই local থেকে চলবে। সাবধান: seed ফাইল
    bundled থাকা অবস্থায় admin কোনো seed video/user/ad
    link মুছলে পরের restart-এ সেটা ফিরে আসবে — sync হয়ে
    গেলে seed ফাইল দুটো repo থেকে সরিয়ে দিলেই বন্ধ।"""
    global _videos_cache, _ad_links_cache
    global _user_ids_cache, _cached_user_count, _user_ids_cache_at
    global _last_known_ad_link_total
    seed_dir = os.path.dirname(os.path.abspath(__file__))
    result = {"users_new": 0, "videos_new": 0, "ad_links_new": 0,
              "users_seed": 0, "videos_seed": 0}
    # ---- ইউজার ----
    users_path = os.path.join(seed_dir, "seed_users.txt")
    if os.path.exists(users_path):
        try:
            with open(users_path, "r", encoding="utf-8",
                      errors="ignore") as f:
                seed_ids = list(dict.fromkeys(
                    int(line) for line in
                    (ln.strip() for ln in f) if line.isdigit()
                    and int(line) > 0))
            result["users_seed"] = len(seed_ids)
            known = set(_user_ids_cache or [])
            known.update(r[0] for r in _local_user_rows())
            known.update(_seen_users.keys())
            new_ids = [uid for uid in seed_ids if uid not in known]
            if new_ids:
                with _local_lock:
                    lc = _local_conn_get()
                    lc.executemany(
                        "INSERT OR IGNORE INTO users (user_id) "
                        "VALUES (?)", [(uid,) for uid in new_ids])
                    lc.commit()
            for uid in seed_ids:
                _seen_users.setdefault(uid, ("", ""))
            if _user_ids_cache is None:
                _user_ids_cache = _union_user_ids(seed_ids)
                _cached_user_count = len(_user_ids_cache)
                _user_ids_cache_at = time.time()
            _merge_local_users()
            result["users_new"] = len(new_ids)
        except Exception as exc:
            logger.warning("seed users import failed: %s", exc)
    # ---- ভিডিও + অ্যাড লিংক ----
    videos_path = os.path.join(seed_dir, "seed_videos.txt")
    if os.path.exists(videos_path):
        try:
            with open(videos_path, "r", encoding="utf-8",
                      errors="ignore") as f:
                content = f.read()
            json_text = "\n".join(
                line for line in content.splitlines()
                if not line.lstrip().startswith("#")).strip()
            data = json.loads(json_text)
            items = data.get("videos") or []
            result["videos_seed"] = len(items)
            have_unique, have_file = set(), set()
            for row in list(_videos_cache or []):
                have_file.add(row[1])
                if len(row) > 5 and row[5]:
                    have_unique.add(row[5])
            for row in _local_video_rows():
                have_file.add(row[1])
                if row[5]:
                    have_unique.add(row[5])
            missing = []
            for item in items:
                _store_video_meta(
                    (item.get("file_unique_id") or "").strip(),
                    (item.get("file_id") or "").strip(),
                    item.get("duration"), item.get("file_size"),
                    item.get("thumb_file_id") or "")
                file_id = (item.get("file_id") or "").strip()
                unique = (item.get("file_unique_id") or "").strip()
                if (not file_id or file_id in have_file
                        or (unique and unique in have_unique)):
                    continue
                have_file.add(file_id)
                if unique:
                    have_unique.add(unique)
                try:
                    views = int(item.get("views") or 0)
                except (TypeError, ValueError):
                    views = 0
                missing.append((
                    file_id, (item.get("title") or "")[:200], views,
                    item.get("added_at") or "", unique))
            if missing:
                # ফাইলে নতুন আগে; local ঋণাত্মক id এমনভাবে দাও
                # যাতে merge-এ (id ASC) নতুন আগে আসে আর sync-এ
                # (id DESC) পুরনো আগে Turso-তে ওঠে।
                with _local_lock:
                    lc = _local_conn_get()
                    row = lc.execute(
                        "SELECT MIN(id) FROM videos "
                        "WHERE id < 0").fetchone()
                    next_id = min(
                        int(row[0]) if row and row[0] else 0, 0)
                    rows = []
                    for file_id, title, views, added_at, unique \
                            in reversed(missing):
                        next_id -= 1
                        rows.append((next_id, file_id, title, views,
                                     added_at, unique))
                    lc.executemany(
                        "INSERT INTO videos (id, file_id, title, "
                        "views, added_at, file_unique_id) "
                        "VALUES (?, ?, ?, ?, ?, ?)", rows)
                    lc.commit()
            if _videos_cache is None:
                _videos_cache = _local_video_rows()
                _rebuild_video_index()
            else:
                _merge_local_videos()
            result["videos_new"] = len(missing)
            # অ্যাড লিংক
            urls = list(data.get("ad_links") or [])
            old_link = ((data.get("settings") or {})
                        .get("ad_link") or "").strip()
            if old_link:
                urls.append(old_link)
            have_urls = {r[1] for r in (_ad_links_cache or [])}
            have_urls.update(r[1] for r in _local_rows(
                "SELECT id, url FROM ad_links"))
            new_urls = []
            for url in urls:
                url = (url or "").strip()
                if url and url not in have_urls:
                    have_urls.add(url)
                    new_urls.append(url)
            if new_urls:
                now = datetime.now().isoformat(timespec="seconds")
                with _local_lock:
                    lc = _local_conn_get()
                    row = lc.execute(
                        "SELECT MIN(id) FROM ad_links "
                        "WHERE id < 0").fetchone()
                    next_id = min(
                        int(row[0]) if row and row[0] else 0, 0)
                    rows = []
                    for url in reversed(new_urls):
                        next_id -= 1
                        rows.append((next_id, url, now))
                    lc.executemany(
                        "INSERT INTO ad_links (id, url, added_at) "
                        "VALUES (?, ?, ?)", rows)
                    lc.commit()
            if _ad_links_cache is None:
                # Cache লোড ব্যর্থ হলেও local/seed লিংকেই চলবে।
                _ad_links_cache = _local_rows(
                    "SELECT id, url FROM ad_links ORDER BY id")
                _last_known_ad_link_total = len(_ad_links_cache)
            elif new_urls:
                have_cache = {r[1] for r in _ad_links_cache}
                _ad_links_cache.extend(
                    r for r in _local_rows(
                        "SELECT id, url FROM ad_links ORDER BY id")
                    if r[1] not in have_cache)
                _last_known_ad_link_total = len(_ad_links_cache)
            result["ad_links_new"] = len(new_urls)
        except Exception as exc:
            logger.warning("seed videos import failed: %s", exc)
    if result["users_seed"] or result["videos_seed"]:
        logger.info(
            "seed import: users_new=%s users_total=%s "
            "videos_new=%s videos_total=%s ad_links_new=%s "
            "ad_links_total=%s (seed file: users=%s videos=%s)",
            result["users_new"],
            len(_user_ids_cache) if _user_ids_cache is not None
            else "?",
            result["videos_new"],
            len(_videos_cache) if _videos_cache is not None
            else "?",
            result["ad_links_new"],
            len(_ad_links_cache) if _ad_links_cache is not None
            else "?",
            result["users_seed"], result["videos_seed"])
    return result


def _users_page_sql(with_blocked, ids_only=False):
    cols = "user_id" if ids_only else (
        "user_id, username, first_name, "
        + ("COALESCE(blocked, 0)" if with_blocked else "0"))
    return (f"SELECT {cols} FROM users "
            "WHERE user_id > ? ORDER BY user_id ASC LIMIT ?")


def _load_users_paginated(ids_only=False, chunk=1000):
    """সব user keyset-pagination-এ আনো (user_id > শেষটা)।

    একটানা ৯,১৭৩ সারির এক query HTTP read-এ ব্যর্থ হচ্ছিল
    (preload users failed, অথচ videos/ad_links উঠেছিল), আর
    ব্যর্থতা লোকাল খালি ফাইলে নেমে 'turso unreachable' বলে
    আসল কারণ ঢেকে দিচ্ছিল। এখন ছোট ছোট page: Turso থাকলে
    সরাসরি HTTP read (write-blocked/unreachable হলেও পড়া
    চলে), প্রতি page ৩ বার চেষ্টা; HTTP না হলে DB কানেকশনে
    একই pagination। কোনো page ব্যর্থ হলে কোন page-এ থামল
    সেটাসহ এরর ওঠে — আংশিক তালিকা cache-এ বসে না।"""
    chunk = max(100, min(int(chunk or 1000), 2000))
    use_http = bool(TURSO_DATABASE_URL and TURSO_AUTH_TOKEN)

    def _pages(fetch):
        rows, last_id, with_blocked, page = [], -1, True, 0
        while True:
            page += 1
            try:
                part = fetch(_users_page_sql(with_blocked, ids_only),
                             (last_id, chunk))
            except Exception:
                if with_blocked and not ids_only and page == 1:
                    with_blocked = False
                    part = fetch(
                        _users_page_sql(False, ids_only),
                        (last_id, chunk))
                else:
                    raise
            part = [tuple(r) for r in part]
            if not part:
                break
            if int(part[-1][0]) <= last_id:
                raise RuntimeError(
                    "users pagination: id egocche na "
                    f"(page={page} last_id={last_id})")
            rows.extend(part)
            last_id = int(part[-1][0])
            if len(part) < chunk:
                break
            time.sleep(0)
        return rows, page

    if use_http:
        def _http_fetch(sql, params):
            last_exc = None
            for attempt in range(3):
                try:
                    return _turso_http_read(sql, params).fetchall()
                except Exception as exc:
                    last_exc = exc
                    if attempt < 2:
                        time.sleep(0.5 * (attempt + 1))
            raise RuntimeError(
                f"users http page failed params={params}: {last_exc}")
        try:
            rows, pages = _pages(_http_fetch)
            logger.info(
                "users paginated load: rows=%s pages=%s source=http",
                len(rows), pages)
            return rows
        except Exception as exc:
            logger.warning(
                "users http paginated load failed (%s) — "
                "db connection-e chesta", exc)
    conn = db_connect()
    try:
        rows, pages = _pages(
            lambda sql, params: conn.execute(sql, params).fetchall())
    finally:
        conn.close()
    if (TURSO_DATABASE_URL and _turso_unreachable
            and not _turso_write_blocked and not rows):
        # লোকাল খালি ফাইলের হিসাব আসল নয় — 0 বসিও না।
        raise _CacheNotReady("turso unreachable")
    logger.info(
        "users paginated load: rows=%s pages=%s source=db",
        len(rows), pages)
    return rows


def _load_recent_users(limit=20):
    """সাম্প্রতিক user ছোট query-তে; না হলে None (caller
    paginated তালিকার শেষ থেকে নেবে)।"""
    sql = ("SELECT user_id, username, first_name FROM users "
           "ORDER BY joined_at DESC, user_id DESC LIMIT ?")
    try:
        if TURSO_DATABASE_URL and TURSO_AUTH_TOKEN:
            return [tuple(r) for r in
                    _turso_http_read(sql, (limit,)).fetchall()]
        conn = db_connect()
        try:
            return [tuple(r) for r in
                    conn.execute(sql, (limit,)).fetchall()]
        finally:
            conn.close()
    except Exception as exc:
        logger.warning("recent users load failed: %s", exc)
        return None


def _populate_user_caches(rows, recent=None):
    """Paginated user rows cache-এ বসাও + লোকাল queue মেশাও।
    rows: (user_id, username, first_name, blocked) ASC।"""
    global _cached_user_count, _user_ids_cache, _user_ids_cache_at
    global _recent_users_cache, _recent_users_cache_at
    global _turso_user_ids_loaded
    for uid, username, first_name, blocked in rows:
        _seen_users.setdefault(uid, (username or "", first_name or ""))
        if blocked:
            _blocked_users.add(uid)
    if rows:
        _turso_user_ids.update(int(r[0]) for r in rows)
        _turso_user_ids_loaded = True
    # Refresh-এ আগের cache/মেমরির নতুন user ফেলে দিও না —
    # Turso তালিকায় না থাকলেও লোকাল/মেমরিতে থাকা user
    # export/stats থেকে বাদ পড়বে না।
    _user_ids_cache = _union_user_ids([row[0] for row in rows])
    _merge_local_users()
    _cached_user_count = len(_user_ids_cache)
    _user_ids_cache_at = time.time()
    if not recent:
        recent = [(r[0], r[1], r[2]) for r in rows[-20:]][::-1]
    _recent_users_cache = (_cached_user_count, list(recent[:20]))
    _recent_users_cache_at = time.time()
    return _cached_user_count


def _migrate_local_tables():
    """Turso-র পুরনো pending_deletes + শেষ broadcast refs
    একবার লোকালে আনো (HTTP read-এ; pending হিসাব এখন
    সবসময় লোকাল, Turso-তে আর লেখা হয় না)।"""
    try:
        if _local_meta_get("turso_pending_migrated"):
            return
    except Exception:
        return
    if not (TURSO_DATABASE_URL and TURSO_AUTH_TOKEN):
        # Turso নেই: লোকাল ফাইলই আসল, আনার কিছু নেই।
        try:
            _local_meta_set("turso_pending_migrated", "1")
        except Exception:
            pass
        return
    try:
        rows = []
        last = None
        while True:
            if last is None:
                part = _turso_http_read(
                    "SELECT chat_id, message_id, delete_at "
                    "FROM pending_deletes "
                    "ORDER BY chat_id, message_id LIMIT 1000"
                ).fetchall()
            else:
                part = _turso_http_read(
                    "SELECT chat_id, message_id, delete_at "
                    "FROM pending_deletes WHERE "
                    "(chat_id, message_id) > (?, ?) "
                    "ORDER BY chat_id, message_id LIMIT 1000",
                    last).fetchall()
            if not part:
                break
            rows.extend(tuple(r) for r in part)
            last = (part[-1][0], part[-1][1])
            if len(part) < 1000:
                break
        brow = _turso_http_read(
            "SELECT MAX(batch_id) FROM broadcast_messages"
        ).fetchall()
        refs = []
        if brow and brow[0][0] is not None:
            refs = _turso_http_read(
                "SELECT batch_id, chat_id, message_id "
                "FROM broadcast_messages WHERE batch_id = ?",
                (brow[0][0],)).fetchall()
        with _local_lock:
            lc = _local_conn_get()
            lc.executemany(
                "INSERT OR IGNORE INTO pending_deletes "
                "(chat_id, message_id, delete_at) VALUES (?, ?, ?)",
                rows)
            lc.executemany(
                "INSERT INTO broadcast_messages VALUES (?, ?, ?)",
                [tuple(r) for r in refs])
            lc.commit()
        _local_meta_set("turso_pending_migrated", "1")
        logger.info(
            "local migrate: pending=%s broadcast_refs=%s",
            len(rows), len(refs))
    except Exception as exc:
        logger.warning("local migrate failed: %s", exc)


def _probe_turso_write():
    """লেখা ফিরেছে কি না একটা ছোট্ট লেখায় যাচাই (৩০ মিনিটে একবার)।"""
    global _syncing_to_turso, _turso_write_blocked
    if not (TURSO_DATABASE_URL and libsql is not None):
        return True
    _syncing_to_turso = True
    stamp = str(int(time.time() * 1000))
    try:
        conn = db_connect()
        try:
            conn.execute(
                "INSERT INTO settings (key, value) VALUES "
                "('__write_probe', ?) ON CONFLICT(key) DO UPDATE "
                "SET value = excluded.value",
                (stamp,))
            conn.commit()
        finally:
            conn.close()
        # Commit সফল বললেই বিশ্বাস নয় — HTTP read-এ stamp
        # ফিরে এলেই লেখা সত্যিই ফিরেছে। না এলে blocked-ই
        # থাকবে, local queue sync/মোছা হবে না।
        rows = _turso_http_read(
            "SELECT value FROM settings WHERE key = ?",
            ("__write_probe",)).fetchall()
        if not rows or str(rows[0][0]) != stamp:
            _note_write_blocked(RuntimeError(
                "writes are blocked: probe readback mismatch"))
            return False
    except Exception as exc:
        if _is_write_blocked_error(exc):
            _note_write_blocked(exc)
        else:
            logger.warning("turso write probe failed: %s", exc)
        return False
    finally:
        _syncing_to_turso = False
    if _turso_write_blocked:
        logger.info("Turso lekha fireche — local queue sync hobe")
    _turso_write_blocked = False
    return True


def _sync_local_to_turso():
    """লোকাল queue Turso-তে তোলো (একটাই কানেকশন, ব্যাচে)।"""
    global _syncing_to_turso, _last_view_sync_at
    if _turso_write_blocked or _syncing_to_turso:
        return
    if not (TURSO_DATABASE_URL and libsql is not None):
        return
    try:
        flush_pending_views()
    except Exception:
        pass
    _syncing_to_turso = True
    synced = {"videos": 0, "users": 0,
              "ad_links": 0, "ops": 0}
    try:
        conn = db_connect()
        try:
            # ভিডিও: পুরনো আগে (-1, -2, ...) যাতে ক্রম ঠিক থাকে
            for vid, file_id, title, views, added_at, unique in \
                    _local_rows(
                        "SELECT id, file_id, title, views, added_at, "
                        "COALESCE(file_unique_id, '') FROM videos "
                        "WHERE id < 0 ORDER BY id DESC"):
                delta_rows = _local_rows(
                    "SELECT delta FROM local_view_deltas "
                    "WHERE video_id = ?", (vid,))
                total_views = int(views or 0) + (
                    int(delta_rows[0][0]) if delta_rows else 0)
                real_id = None
                if unique:
                    chk = conn.execute(
                        "SELECT id FROM videos "
                        "WHERE file_unique_id = ?", (unique,)).fetchone()
                    if chk:
                        real_id = chk[0]
                if real_id is None:
                    cur = conn.execute(
                        "INSERT INTO videos (file_id, title, views, "
                        "added_at, file_unique_id) "
                        "VALUES (?, ?, ?, ?, ?) RETURNING id",
                        (file_id, title or "", total_views,
                         added_at, unique or ""))
                    real_id = cur.fetchone()[0]
                conn.commit()
                # যাচাই ছাড়া local সারি মোছা নয়: Turso-তে
                # সত্যিই আছে দেখলেই local queue থেকে সরবে।
                chk = conn.execute(
                    "SELECT id FROM videos WHERE id = ?",
                    (real_id,)).fetchone()
                if not chk:
                    raise RuntimeError(
                        "writes are blocked: synced video "
                        "verify failed, local queue kept")
                if _videos_cache is not None:
                    pos = _video_pos.get(vid)
                    if pos is not None and pos < len(_videos_cache):
                        r = _videos_cache[pos]
                        _videos_cache[pos] = (
                            real_id, r[1], r[2], r[3], r[4], r[5])
                        _rebuild_video_index()
                _local_execute(
                    "DELETE FROM videos WHERE id = ?", (vid,))
                _local_execute(
                    "DELETE FROM local_view_deltas "
                    "WHERE video_id = ?", (vid,))
                synced["videos"] += 1
            # ইউজার — batch-এ (import করা ১০ হাজার user
            # একটা একটা করে তুললে ঘণ্টা লাগত), যাচাইয়ের
            # পরেই local মোছা।
            urows = _local_rows(
                "SELECT user_id, username, first_name, joined_at, "
                "COALESCE(blocked, 0) FROM users")
            plain = [r for r in urows if not r[3] and not r[4]]
            named = [r for r in urows if r[3]]
            blocked_only = [r for r in urows if not r[3] and r[4]]
            # Blocked চিহ্ন Turso-তে যাবে না: লোকাল blocked
            # তালিকায় সরিয়ে রাখো, তারপর local user queue
            # থেকে সারি মুছতে পারবে।
            if blocked_only:
                with _local_lock:
                    lc = _local_conn_get()
                    lc.executemany(
                        "INSERT OR IGNORE INTO "
                        "local_blocked_users (user_id) VALUES (?)",
                        [(int(r[0]),) for r in blocked_only])
                    lc.commit()
                _blocked_users.update(
                    int(r[0]) for r in blocked_only)
            if _turso_user_ids_loaded:
                plain = [r for r in plain
                         if int(r[0]) not in _turso_user_ids]
                named = [r for r in named
                         if int(r[0]) not in _turso_user_ids]
            for k in range(0, len(plain), 100):
                chunk = plain[k:k + 100]
                marks = ",".join("( ? )" for _ in chunk)
                conn.execute(
                    f"INSERT OR IGNORE INTO users (user_id) "
                    f"VALUES {marks}",
                    tuple(r[0] for r in chunk))
            for k in range(0, len(named), 100):
                chunk = named[k:k + 100]
                marks = ",".join("(?, ?, ?, ?)" for _ in chunk)
                flat = [v for uid, un, fn, ja, _b in chunk
                        for v in (uid, un or "", fn or "", ja)]
                conn.execute(
                    "INSERT OR IGNORE INTO users (user_id, "
                    "username, first_name, joined_at) VALUES "
                    + marks, flat)
            synced["users"] += len(plain) + len(named)
            if urows:
                conn.commit()
                want = {int(r[0]) for r in plain + named}
                if _turso_user_ids_loaded:
                    want |= {int(r[0]) for r in urows
                             if int(r[0]) in _turso_user_ids
                             and (r[3] or not r[4])}
                found = set()
                want_list = sorted(want)
                for k in range(0, len(want_list), 100):
                    chunk = want_list[k:k + 100]
                    marks = ",".join("?" for _ in chunk)
                    found.update(
                        int(r[0]) for r in conn.execute(
                            "SELECT user_id FROM users WHERE "
                            f"user_id IN ({marks})", chunk).fetchall())
                if found != want:
                    raise RuntimeError(
                        "writes are blocked: synced users "
                        "verify failed, local queue kept")
                _turso_user_ids.update(want)
                _local_execute("DELETE FROM users")
            # ad links
            arows = _local_rows("SELECT id, url, added_at FROM ad_links")
            for lid, url, added_at in arows:
                chk = conn.execute(
                    "SELECT id FROM ad_links WHERE url = ?",
                    (url,)).fetchone()
                if chk:
                    real_id = chk[0]
                else:
                    cur = conn.execute(
                        "INSERT INTO ad_links (url, added_at) "
                        "VALUES (?, ?) RETURNING id", (url, added_at))
                    real_id = cur.fetchone()[0]
                if _ad_links_cache is not None and lid < 0:
                    _ad_links_cache[:] = [
                        (real_id, u) if i == lid else (i, u)
                        for i, u in _ad_links_cache]
                synced["ad_links"] += 1
            if arows:
                conn.commit()
                for _lid, url, _at in arows:
                    chk = conn.execute(
                        "SELECT id FROM ad_links WHERE url = ?",
                        (url,)).fetchone()
                    if not chk:
                        raise RuntimeError(
                            "writes are blocked: synced ad_links "
                            "verify failed, local queue kept")
                _local_execute("DELETE FROM ad_links")
            # জমা রাখা অন্য লেখা (rename/delete ইত্যাদি)
            for oid, sql, params in _local_rows(
                    "SELECT id, sql, params FROM local_ops ORDER BY id"):
                _op = str(sql).upper()
                if not any(t in _op for t in
                           ("VIDEOS", "AD_LINKS", "USERS")) or any(
                        t in _op for t in
                        ("SETTINGS", "PENDING_DELETES",
                         "BROADCAST_MESSAGES")):
                    _local_execute(
                        "DELETE FROM local_ops WHERE id = ?", (oid,))
                    continue
                conn.execute(sql, tuple(json.loads(params or "[]")))
                conn.commit()
                _local_execute(
                    "DELETE FROM local_ops WHERE id = ?", (oid,))
                synced["ops"] += 1
            # ভিউ delta লোকালেই থাকে (৫ মিনিটে মেমরি থেকে
            # local flush) — Turso-তে view write আর নয়।
            _last_view_sync_at = time.time()
        finally:
            conn.close()
        if any(synced.values()):
            logger.info("local queue sync done: %s", synced)
            drop = globals().get("_drop_admin_text_cache")
            if drop:
                drop()
    except Exception as exc:
        if _is_write_blocked_error(exc):
            _note_write_blocked(exc)
        else:
            logger.warning("local queue sync failed: %s", exc)
    finally:
        _syncing_to_turso = False


def _local_queue_nonempty():
    try:
        row = _local_rows(
            "SELECT (SELECT COUNT(*) FROM videos WHERE id < 0) + "
            "(SELECT COUNT(*) FROM users) + "
            "(SELECT COUNT(*) FROM ad_links) + "
            "(SELECT COUNT(*) FROM local_ops)")
        return bool(row and row[0][0])
    except Exception:
        return False


def _sync_loop():
    time.sleep(5)
    try:
        _migrate_local_tables()
        if _local_queue_nonempty() and _probe_turso_write():
            _sync_local_to_turso()
    except Exception as exc:
        logger.warning("sync loop start failed: %s", exc)
    while True:
        time.sleep(60)
        try:
            # ভিউ মেমরি -> লোকাল, ৫ মিনিটে একবার batched।
            if (_pending_view_ids and _views_pending_since
                    and time.time() - _views_pending_since
                    >= VIEW_FLUSH_SECONDS):
                flush_pending_views()
            if _turso_write_blocked:
                if (time.time() - _turso_write_blocked_at
                        >= TURSO_WRITE_PROBE_SECONDS):
                    if _probe_turso_write():
                        _sync_local_to_turso()
            elif _local_queue_nonempty():
                _sync_local_to_turso()
        except Exception as exc:
            logger.warning("sync loop failed: %s", exc)


def _start_sync_loop():
    global _sync_thread_started
    if _sync_thread_started:
        return
    _sync_thread_started = True
    threading.Thread(target=_sync_loop, daemon=True).start()



def _schema_ready(conn):
    """সব টেবিল/index/কলাম আছে কি না একটাই query-তে দেখো।
    আগে প্রতি startup-এ ~২০টা DDL/commit Turso round-trip হতো,
    একমাত্র DB স্লট আটকে প্রথম কমান্ড/stats দেরি করত।"""
    try:
        rows = conn.execute(
            "SELECT type, name, COALESCE(sql, '') FROM sqlite_master "
            "WHERE name IN ('users','videos','settings','ad_links',"
            "'pending_deletes','broadcast_messages',"
            "'idx_pending_deletes_due','idx_videos_unique',"
            "'idx_users_joined','idx_broadcast_batch',"
            "'idx_pending_due_cover','idx_broadcast_cover',"
            "'idx_users_blocked','idx_ad_links_url')"
        ).fetchall()
    except Exception:
        return False
    names = {row[1] for row in rows}
    need = {
        'users', 'videos', 'settings', 'ad_links', 'pending_deletes',
        'broadcast_messages', 'idx_pending_deletes_due',
        'idx_videos_unique', 'idx_users_joined', 'idx_broadcast_batch',
        'idx_pending_due_cover', 'idx_broadcast_cover',
        'idx_users_blocked', 'idx_ad_links_url',
    }
    if not need.issubset(names):
        return False
    sql_by_name = {row[1]: (row[2] or '') for row in rows}
    return ('file_unique_id' in sql_by_name.get('videos', '')
            and 'blocked' in sql_by_name.get('users', ''))


def init_db():
    conn = db_connect()
    try:
        if not _turso_write_blocked and not _schema_ready(conn):
            conn.execute(
                "CREATE TABLE IF NOT EXISTS users ("
                "user_id INTEGER PRIMARY KEY, "
                "username TEXT, first_name TEXT, joined_at TEXT, "
                "blocked INTEGER NOT NULL DEFAULT 0)")
            conn.execute(
                "CREATE TABLE IF NOT EXISTS videos ("
                "id INTEGER PRIMARY KEY AUTOINCREMENT, "
                "file_id TEXT NOT NULL, title TEXT, "
                "views INTEGER NOT NULL DEFAULT 0, added_at TEXT, "
                "file_unique_id TEXT)")
            for alter in (
                    "ALTER TABLE videos ADD COLUMN file_unique_id TEXT",
                    "ALTER TABLE users ADD COLUMN "
                    "blocked INTEGER NOT NULL DEFAULT 0"):
                try:
                    conn.execute(alter)
                except Exception:
                    pass
            conn.execute(
                "CREATE TABLE IF NOT EXISTS settings ("
                "key TEXT PRIMARY KEY, value TEXT)")
            conn.execute(
                "CREATE TABLE IF NOT EXISTS ad_links ("
                "id INTEGER PRIMARY KEY AUTOINCREMENT, "
                "url TEXT NOT NULL, added_at TEXT)")
            conn.execute(
                "CREATE TABLE IF NOT EXISTS broadcast_messages ("
                " batch_id INTEGER, chat_id INTEGER, message_id INTEGER)")
            conn.execute(
                "CREATE TABLE IF NOT EXISTS pending_deletes ("
                "chat_id INTEGER NOT NULL, message_id INTEGER NOT NULL, "
                "delete_at REAL NOT NULL, "
                "PRIMARY KEY (chat_id, message_id))")
            conn.commit()
            _create_indexes(conn)
        # Migration/seed অবস্থা একটাই query-তে; হয়ে থাকলে আর query নয়।
        try:
            found = {
                row[0]: (row[1] or '')
                for row in conn.execute(
                    "SELECT key, value FROM settings "
                    "WHERE key IN ('ad_link', 'ad_seeded')").fetchall()
            }
            old_link = (found.get('ad_link') or '').strip()
            if old_link:
                count = conn.execute(
                    "SELECT COUNT(*) FROM ad_links").fetchone()[0]
                if count == 0:
                    conn.execute(
                        "INSERT INTO ad_links (url, added_at) VALUES (?, ?)",
                        (old_link,
                         datetime.now().isoformat(timespec="seconds")))
                conn.execute(
                    "DELETE FROM settings WHERE key = 'ad_link'")
                conn.commit()
            if 'ad_seeded' not in found and not _turso_write_blocked:
                now = datetime.now().isoformat(timespec="seconds")
                marks = ",".join("(?, ?)" for _ in SEED_AD_LINKS)
                flat = [v for url in SEED_AD_LINKS for v in (url, now)]
                # url index দিয়ে duplicate বাদ: একটাই INSERT...SELECT
                conn.execute(
                    "INSERT INTO ad_links (url, added_at) "
                    f"SELECT * FROM (VALUES {marks}) "
                    "WHERE column1 NOT IN (SELECT url FROM ad_links)",
                    flat)
                conn.execute(
                    "INSERT INTO settings (key, value) "
                    "VALUES ('ad_seeded', '1') "
                    "ON CONFLICT(key) DO UPDATE SET value = '1'")
                conn.commit()
        except Exception as exc:
            logger.warning("ad link migration/seed failed: %s", exc)
    finally:
        conn.close()
    _start_sync_loop()
    # Cache এখানে invalidate নয় — preload সরাসরি ভরবে, অকারণ
    # duplicate DB load হবে না।


_track_queue = []
_track_queue_lock = threading.Lock()
_track_worker_started = False


def _track_worker():
    """পেছনের থ্রেডে ইউজার লেখো — কমান্ডের জবাব আটকায় না।
    executemany Turso-তে সারি প্রতি round-trip করে, তাই
    multi-values INSERT: ১০০ জন = একটাই query, একটাই commit।"""
    while True:
        time.sleep(10.0)
        with _track_queue_lock:
            batch = _track_queue[:]
            del _track_queue[:]
        if not batch:
            continue
        latest = {}
        for uid, username, first_name in batch:
            latest[uid] = (username, first_name)
        # Turso-তে শুধু নতুন user list সারি: জানা user-এর
        # নাম বদল/blocked তোলা Turso-তে লেখা হবে না
        # (মেমরি cache-এই থাকবে)।
        if _turso_user_ids_loaded:
            latest = {uid: v for uid, v in latest.items()
                      if int(uid) not in _turso_user_ids}
        if not latest:
            continue
        conn = db_connect()
        try:
            now = datetime.now().isoformat(timespec="seconds")
            items = list(latest.items())
            for k in range(0, len(items), 100):
                chunk = items[k:k + 100]
                marks = ",".join("(?, ?, ?, ?)" for _ in chunk)
                flat = [v for uid, (un, fn) in chunk
                        for v in (uid, un, fn, now)]
                conn.execute(
                    "INSERT OR IGNORE INTO users "
                    "(user_id, username, first_name, joined_at) "
                    f"VALUES {marks}", flat)
            conn.commit()
            if not _turso_write_blocked:
                _turso_user_ids.update(int(u) for u in latest)
            # মেমরি cache হালনাগাদ — broadcast-এ আবার DB query নয়।
            global _cached_user_count, _user_ids_cache
            if _user_ids_cache is not None:
                known = set(_user_ids_cache)
                _user_ids_cache.extend(
                    uid for uid in latest if uid not in known)
                _cached_user_count = len(_user_ids_cache)
            elif _cached_user_count is not None:
                _cached_user_count = max(
                    _cached_user_count, len(_seen_users))
        except Exception as exc:
            logger.warning("track_user batch failed: %s", exc)
            for uid in latest:
                _seen_users.pop(uid, None)
        finally:
            conn.close()


_last_active = {}

def track_user(user):
    if user is None:
        return
    _last_active[user.id] = time.time()
    if len(_last_active) > 20000:
        cutoff = time.time() - 86400
        for _uid in [u for u, t in _last_active.items() if t < cutoff]:
            _last_active.pop(_uid, None)
    # একই ইউজারকে প্রতিটা মেসেজে আবার ডেটাবেসে লেখার দরকার
    # নেই — এই রানে একবার লেখা হলেই যথেষ্ট (নাম বদলালে আবার
    # লিখবে)। লেখাটা পেছনের থ্রেডে হয়, তাই নতুন ইউজার এলেও
    # কমান্ডের জবাব ডেটাবেসের জন্য অপেক্ষা করে না।
    seen_key = (user.username or "", user.first_name or "")
    if user.id in _blocked_users:
        # ব্লক তুলে আবার এসেছে — লোকাল চিহ্ন তোলো (Turso নয়)।
        _forget_blocked_local(user.id)
        _seen_users.pop(user.id, None)
    if _seen_users.get(user.id) == seen_key:
        return
    _seen_users[user.id] = seen_key
    global _cached_user_count
    if _user_ids_cache is not None and user.id not in _user_ids_cache:
        _user_ids_cache.append(user.id)
        _cached_user_count = len(_user_ids_cache)
        if _recent_users_cache is not None:
            _recent = [(user.id, seen_key[0], seen_key[1])]
            _recent += [r for r in _recent_users_cache[1]
                        if r[0] != user.id]
            globals()["_recent_users_cache"] = (
                _cached_user_count, _recent[:20])
    global _track_worker_started
    with _track_queue_lock:
        _track_queue.append((user.id, seen_key[0], seen_key[1]))
        if not _track_worker_started:
            _track_worker_started = True
            threading.Thread(target=_track_worker, daemon=True).start()


def preload_caches():
    """Startup-এই সব cache সরাসরি ভরো (পেছনের থ্রেডে, পরপর —
    একটাই Turso কানেকশন)। আগে get_all_videos() ঠান্ডা cache-এ
    খালি তালিকা ফিরিয়ে পেছনে load শুরু করত, preload 'warm' বলে
    শেষ হয়ে যেত, আর stats সেই খালি তালিকাকেই 0 ধরে ৫ মিনিট
    আটকে রাখত। এখন load শেষ না হলে warm বলা হয় না, stats-ও
    startup-এই আসল হিসাব দিয়ে ভরে।"""
    global _cached_user_count, _user_ids_cache, _user_ids_cache_at
    global _recent_users_cache, _recent_users_cache_at
    global _last_known_pending_count, _last_known_pending_at
    global _next_pending_due, _next_pending_due_known
    users_loaded = None
    try:
        _migrate_local_tables()
    except Exception:
        pass
    try:
        try:
            _load_settings_cache()
            fn = globals().get("_load_total_downloads")
            if fn is not None:
                fn()
        except Exception as exc:
            logger.warning("preload settings failed: %s", exc)
        for name, loader in (
                ("videos", _load_videos_cache_sync),
                ("ad_links", _load_ad_links_cache_sync)):
            try:
                loader()
            except Exception as exc:
                logger.warning("preload %s failed: %s", name, exc)
        try:
            extra_admin_ids(force=True)
        except Exception:
            pass
        try:
            # একটানা বড় query নয় — keyset page ধরে ধরে আনো,
            # write-blocked থাকলেও HTTP read-এ পড়া আসে।
            rows = _load_users_paginated()
            if (not rows and TURSO_DATABASE_URL
                    and not _db_authoritative()):
                local = _local_user_rows()
                if not local:
                    raise _CacheNotReady("turso unreachable")
                rows = [tuple(r) for r in local]
            users_loaded = _populate_user_caches(
                rows, recent=_load_recent_users())
            _prow = _local_rows(
                "SELECT COUNT(*), MIN(delete_at) FROM pending_deletes")
            if _prow:
                _last_known_pending_count = int(_prow[0][0] or 0)
                _last_known_pending_at = time.time()
                _next_pending_due = _prow[0][1]
                _next_pending_due_known = True
        except Exception as exc:
            logger.warning("preload users failed: %s", exc)
        # Seed ফাইল bundled থাকলে cache-এর সাথে মিলিয়ে
        # local queue-তে তোলো (duplicate নয়) — stats prime-এর
        # আগেই, যাতে প্রথম হিসাবেই seed ধরা থাকে।
        try:
            _seed_import()
            if _user_ids_cache is not None:
                users_loaded = len(_user_ids_cache)
        except Exception as exc:
            logger.warning("seed import failed: %s", exc)
        # Stats/Users startup-এই ভরো — প্রথম চাপেই আসল হিসাব।
        fn = globals().get("_prime_admin_text_cache")
        if fn is not None:
            try:
                fn()
            except Exception as exc:
                logger.warning("preload stats prime failed: %s", exc)
        for fn_name in ("_rebuild_panel_cache",
                        "_rebuild_admin_screens"):
            fn = globals().get(fn_name)
            if fn is not None:
                try:
                    fn()
                except Exception:
                    pass
        logger.info(
            "preload: users=%s videos=%s ad_links=%s caches warm",
            users_loaded if users_loaded is not None else "?",
            _last_known_video_total
            if _last_known_video_total is not None else "?",
            _last_known_ad_link_total
            if _last_known_ad_link_total is not None else "?")
    finally:
        _preload_done.set()


def get_all_user_ids(include_blocked=False):
    """Broadcast/notify/export তালিকা — preload cache থেকে,
    ৫ মিনিটের মধ্যে আবার Turso query নয়।"""
    global _user_ids_cache, _user_ids_cache_at, _cached_user_count
    if (_user_ids_cache is not None
            and time.time() - _user_ids_cache_at < 300):
        ids = list(_user_ids_cache)
    else:
        try:
            rows = _load_users_paginated(ids_only=True, chunk=2000)
        except Exception as exc:
            if _user_ids_cache is None:
                raise
            # Refresh ব্যর্থ হলেও আগের cache + লোকাল দিয়েই
            # export/broadcast চলবে, খালি/এরর নয়।
            logger.warning(
                "user ids refresh failed (%s) — cache thekei dicchi",
                exc)
            ids = list(_user_ids_cache)
        else:
            ids = [row[0] for row in rows]
            if ids:
                globals()["_turso_user_ids"].update(
                    int(i) for i in ids)
                globals()["_turso_user_ids_loaded"] = True
            _user_ids_cache_at = time.time()
    # Export/broadcast তালিকা সবসময় union: Turso + cache +
    # লোকাল queue + মেমরি/track queue-র নতুন user, duplicate
    # বাদে। Cache-ও এই তালিকাই হবে, তাই Stats-এর হিসাব আর
    # /exportusers-এর হিসাব সবসময় মিলবে।
    ids = _union_user_ids(ids)
    _user_ids_cache = list(ids)
    _cached_user_count = len(ids)
    _merge_local_users()
    ids = list(_user_ids_cache)
    # সব জায়গায় একই হিসাব: Stats/broadcast/export/notify —
    # blocked বাদ দিলে broadcast-এ Stats-এর চেয়ে কম দেখাত
    # (10096 বনাম 9173)। পুরো union তালিকাই ফেরত দাও;
    # blocked-দের পাঠানো ব্যর্থ হিসেবে গোনা হবে।
    return ids


def get_user_count():
    """মোট ইউজার; অজানা হলে None (ভুল 0 নয়)।"""
    global _cached_user_count
    live = _live_user_count() if "_live_user_count" in globals() else None
    if live is not None:
        return live
    if _cached_user_count is not None:
        _merge_local_users()
        return _cached_user_count
    # Count একা নিলে লোকাল queue-র নতুন user বাদ পড়তে পারে
    # (overlap জানা নেই) — paginated তালিকাই cache ভরে দাও।
    rows = _load_users_paginated()
    return _populate_user_caches(rows, recent=_load_recent_users())


def get_recent_users(limit=20):
    if (_recent_users_cache is not None
            and time.time() - _recent_users_cache_at < 20):
        return list(_recent_users_cache[1][:limit])
    rows = _load_recent_users(limit)
    if rows is not None:
        return rows
    if _recent_users_cache is not None:
        return list(_recent_users_cache[1][:limit])
    if _user_ids_cache is not None:
        return [
            (uid, _seen_users.get(uid, ("", ""))[0],
             _seen_users.get(uid, ("", ""))[1])
            for uid in _user_ids_cache[-limit:]][::-1]
    return []


# ---------------- ভিডিও ও সেটিংস (ভিডিও দেখার ফিচার) ----------------

_hub_meta_table_ready = False


def _ensure_hub_meta_table():
    global _hub_meta_table_ready
    if not _hub_meta_table_ready:
        _local_execute(
            "CREATE TABLE IF NOT EXISTS hub_video_meta ("
            "vkey TEXT PRIMARY KEY, duration INTEGER, "
            "file_size INTEGER, thumb_file_id TEXT)")
        _hub_meta_table_ready = True


def _video_meta_key(unique, file_id):
    return unique or (("file:" + file_id) if file_id else "")


def _store_video_meta(unique, file_id, duration=None, file_size=None,
                      thumb_file_id=""):
    """Website cover/duration তথ্য local meta table-এ রাখো।

    Turso schema বদলানো হয় না (write-blocked থাকলে ALTER চলবে
    না, SELECT ভাঙতে পারে); backup-এ additive field হিসেবে
    যায়, পুরনো backup আগের মতোই import হয়। ব্যর্থ হলে
    upload আটকায় না।"""
    key = _video_meta_key(unique, file_id)
    if not key or not (duration or file_size or thumb_file_id):
        return
    try:
        _ensure_hub_meta_table()
        _local_execute(
            "INSERT INTO hub_video_meta "
            "(vkey, duration, file_size, thumb_file_id) "
            "VALUES (?, ?, ?, ?) ON CONFLICT(vkey) DO UPDATE SET "
            "duration=COALESCE(excluded.duration, hub_video_meta.duration), "
            "file_size=COALESCE(excluded.file_size, hub_video_meta.file_size), "
            "thumb_file_id=CASE WHEN excluded.thumb_file_id <> '' "
            "THEN excluded.thumb_file_id "
            "ELSE hub_video_meta.thumb_file_id END",
            (key,
             int(duration) if duration else None,
             int(file_size) if file_size else None,
             thumb_file_id or ""))
    except Exception as exc:
        logger.warning("video meta store failed: %s", exc)


def _video_meta_map():
    try:
        _ensure_hub_meta_table()
        return {r[0]: {"duration": r[1], "file_size": r[2],
                       "thumb_file_id": r[3] or ""}
                for r in _local_rows(
                    "SELECT vkey, duration, file_size, thumb_file_id "
                    "FROM hub_video_meta")}
    except Exception:
        return {}


def _norm_video_item(item):
    file_id, title, unique = item[0], item[1], item[2]
    meta = item[3] if len(item) > 3 and isinstance(item[3], dict) else {}
    return file_id, title, unique, meta


def _add_videos_local(items):
    """Write-blocked/unreachable: লোকাল queue-তে ভিডিও রাখো
    (ঋণাত্মক id), cache-এ তোলো — সাথে সাথে দেখা/চলবে।
    লেখা ফিরলে sync-এ আসল id হবে।"""
    global _videos_cache
    try:
        _load_videos_cache_sync()
    except Exception:
        pass
    results = [None] * len(items)
    new_rows = []
    now = datetime.now().isoformat(timespec="seconds")
    seen = {}
    for i, _item in enumerate(items):
        file_id, title, unique, _meta = _norm_video_item(_item)
        _store_video_meta(unique, file_id, _meta.get("duration"),
                          _meta.get("file_size"),
                          _meta.get("thumb_file_id") or "")
        if unique and unique in _video_unique:
            vid, vtitle = _video_unique[unique]
            results[i] = (vid, vtitle, False)
            continue
        if unique and unique in seen:
            vid, vtitle, _n = results[seen[unique]]
            results[i] = (vid, vtitle, False)
            continue
        with _local_lock:
            lc = _local_conn_get()
            # ঋণাত্মক id সরাসরি বসাও: আগে positive autoincrement
            # নিয়ে UPDATE করে ঋণাত্মক করা হতো — কয়েকটা পরেই
            # id মিলে (UNIQUE conflict) upload আটকে যেত।
            row = lc.execute(
                "SELECT MIN(id) FROM videos WHERE id < 0").fetchone()
            local_id = min(int(row[0]) if row and row[0] else 0, 0) - 1
            if not title:
                title = f"ভিডিও #{abs(local_id)}"
            lc.execute(
                "INSERT INTO videos (id, file_id, title, views, "
                "added_at, file_unique_id) VALUES (?, ?, ?, 0, ?, ?)",
                (local_id, file_id, title, now, unique or ""))
            lc.commit()
        if unique:
            seen[unique] = i
        results[i] = (local_id, title, True)
        new_rows.append(
            (local_id, file_id, title, 0, now, unique or ""))
    if new_rows:
        if _videos_cache is None:
            _videos_cache = []
        new_rows.reverse()
        _videos_cache[:0] = new_rows
        _rebuild_video_index()
        _drop = globals().get("_drop_admin_screen")
        if _drop:
            _drop("videos:")
        drop = globals().get("_drop_admin_text_cache")
        if drop:
            drop()
        logger.info(
            "local queue: %s video saved (turso write blocked)",
            len(new_rows))
    return results


def add_video(file_id, title, file_unique_id="", duration=None,
              file_size=None, thumb_file_id=""):
    """ভিডিও জমা রাখো। টাইটেল না থাকলে "ভিডিও #নম্বর" হবে।

    Returns (video_id, title)।
    """
    global _last_known_video_total
    _store_video_meta(file_unique_id, file_id, duration, file_size,
                      thumb_file_id)
    if _turso_write_blocked or not _db_authoritative():
        vid, vtitle, _new = _add_videos_local(
            [(file_id, title, file_unique_id)])[0]
        return vid, vtitle
    # Round2 idempotent save: commit fail হলে (Turso Hrana
    # হারালে) আগের code চুপচাপ সফল ভাবত — ভিডিও হারাতে
    # পারত। এখন file_unique_id দিয়ে যাচাই করে একবার
    # আবার চেষ্টা; WHERE NOT EXISTS থাকায় duplicate হয় না।
    video_id = None
    for _attempt in range(2):
        conn = db_connect()
        try:
            cur = conn.execute(
                "INSERT INTO videos "
                "(file_id, title, views, added_at, file_unique_id) "
                "SELECT ?, ?, 0, ?, ? WHERE NOT EXISTS ("
                "SELECT 1 FROM videos WHERE file_unique_id = ? "
                "AND ? <> '') RETURNING id",
                (
                    file_id,
                    title or "",
                    datetime.now().isoformat(timespec="seconds"),
                    file_unique_id or "",
                    file_unique_id or "",
                    file_unique_id or "",
                ),
            )
            row = cur.fetchone()
            if row:
                video_id = row[0]
                if not title:
                    title = f"ভিডিও #{video_id}"
                    conn.execute(
                        "UPDATE videos SET title = ? WHERE id = ?",
                        (title, video_id),
                    )
            conn.commit()
            if file_unique_id:
                # commit চুপচাপ fail হলেও RETURNING id থাকে —
                # DB-তে সত্যিই আছে কিনা যাচাই করো।
                # আগেই ছিল (duplicate) অথবা commit হারিয়েছে —
                # DB থেকে আসল অবস্থা দেখো।
                chk = conn.execute(
                    "SELECT id, title FROM videos "
                    "WHERE file_unique_id = ?",
                    (file_unique_id,),
                ).fetchone()
                if chk:
                    video_id, title = chk[0], chk[1] or title
                else:
                    video_id = None  # commit হারিয়েছে — retry
            if video_id is not None:
                break
            logger.warning(
                "add_video commit verify failed, retrying once")
        finally:
            conn.close()
    conn = db_connect()
    try:
        _drop = globals().get("_drop_admin_screen")
        if _drop:
            _drop("videos:")
        result = (video_id, title)
    finally:
        conn.close()
    # Cache/index হালনাগাদ DB স্লট ছাড়ার পরে — index rebuild
    # O(ভিডিও সংখ্যা), স্লট ধরে রাখলে অন্য DB কাজ আটকায়।
    if _videos_cache is not None and not (
            file_unique_id and file_unique_id in _video_unique):
        _videos_cache.insert(0, (
            result[0], file_id, result[1], 0,
            datetime.now().isoformat(timespec="seconds"),
            file_unique_id or "",
        ))
        _rebuild_video_index()
    elif _last_known_video_total is not None:
        _last_known_video_total += 1
    drop = globals().get("_drop_admin_text_cache")
    if drop:
        drop()
    return result


def add_videos_batch(items):
    """অনেক ভিডিও একবারে save করো — এক insert, এক commit।

    items: [(file_id, title, file_unique_id), ...]
    Returns [(video_id, title, is_new), ...] একই ক্রমে।
    আগে প্রতি ভিডিওতে insert+commit+verify = ৩টা Turso
    round-trip লাগত, save cap ২ থাকায় bulk share মিনিটে
    ২০-৩০টার বেশি হতো না। এখন পুরো batch-এ ~৪টা
    round-trip: ১০০ ভিডিওও সেকেন্ডে save হয়। একটাই
    Turso কানেকশন, duplicate হয় না (WHERE NOT EXISTS +
    cache যাচাই), commit হারালে missing গুলো একবার retry।
    থ্রেড থেকে ডাকো।"""
    global _last_known_video_total
    if _turso_write_blocked or not _db_authoritative():
        return _add_videos_local(items)
    results = [None] * len(items)
    todo = []
    intra_dup = {}  # একই batch-এ একই unique আবার এলে (i -> প্রথম i)
    seen_todo = {}
    try:
        _load_videos_cache_sync()
    except Exception:
        pass
    for i, _item in enumerate(items):
        file_id, title, unique, _meta = _norm_video_item(_item)
        _store_video_meta(unique, file_id, _meta.get("duration"),
                          _meta.get("file_size"),
                          _meta.get("thumb_file_id") or "")
        if unique and unique in _video_unique:
            vid, vtitle = _video_unique[unique]
            results[i] = (vid, vtitle, False)
        elif not unique:
            vid, vtitle = add_video(
                file_id, title, unique, _meta.get("duration"),
                _meta.get("file_size"),
                _meta.get("thumb_file_id") or "")
            results[i] = (vid, vtitle, True)
        elif unique in seen_todo:
            # UNION ALL-এর WHERE NOT EXISTS একই insert-এর
            # আগের সারি দেখে না — একই unique দুইবার ঢুকত।
            intra_dup[i] = seen_todo[unique]
        else:
            seen_todo[unique] = i
            todo.append(i)
    if not todo:
        for i, first in intra_dup.items():
            vid, vtitle, _n = results[first]
            results[i] = (vid, vtitle, False)
        return results
    now = datetime.now().isoformat(timespec="seconds")
    # Round8: Turso compound SELECT term limit — 100 UNION ALL
    # একসাথে দিলে "too many terms" হয়ে fallback-এ যেত।
    # এখন 20 করে chunk, প্রতি chunk আলাদা insert+commit।
    for _chunk_start in range(0, len(todo), 20):
        _chunk_todo = todo[_chunk_start:_chunk_start + 20]
        try:
            _chunk_missing = _insert_videos_chunk(
                items, _chunk_todo, now, results)
        except Exception as exc:
            # Turso-তে লেখা যেকোনো কারণে ব্যর্থ হলে upload
            # আটকাবে না — বাকিগুলো লোকাল queue-তে যাবে,
            # লেখা ফিরলে sync হবে। Confirm-ও আসবে।
            if _is_write_blocked_error(exc):
                _note_write_blocked(exc)
            else:
                logger.warning(
                    "add_videos_batch turso failed (%s) — "
                    "local queue-te dicchi", exc)
            rest = [i for i in todo[_chunk_start:]
                    if results[i] is None]
            local = _add_videos_local([items[i] for i in rest])
            for i, res in zip(rest, local):
                results[i] = res
            break
        if _chunk_missing:
            raise RuntimeError(
                f"add_videos_batch: {len(_chunk_missing)} video "
                "save verify failed")
    for i, first in intra_dup.items():
        vid, vtitle, _n = results[first]
        results[i] = (vid, vtitle, False)
    _drop = globals().get("_drop_admin_screen")
    if _drop:
        _drop("videos:")
    drop = globals().get("_drop_admin_text_cache")
    if drop:
        drop()
    return results


def _insert_videos_chunk(items, todo, now, results):
    global _last_known_video_total
    for _attempt in range(2):
        if not todo:
            break
        selects = []
        params = []
        for i in todo:
            file_id, title, unique, _meta = _norm_video_item(items[i])
            selects.append(
                "SELECT ?, ?, 0, ?, ? WHERE NOT EXISTS ("
                "SELECT 1 FROM videos WHERE file_unique_id = ?)")
            params += [file_id, title or "", now, unique, unique]
        conn = db_connect()
        try:
            cur = conn.execute(
                "INSERT INTO videos "
                "(file_id, title, views, added_at, file_unique_id) "
                + " UNION ALL ".join(selects)
                + " RETURNING id, file_unique_id",
                tuple(params),
            )
            inserted = {}
            for row in cur.fetchall():
                inserted[row[1]] = row[0]
            empty_title_ids = [
                inserted[items[i][2]] for i in todo
                if items[i][2] in inserted and not items[i][1]]
            if empty_title_ids:
                marks = ",".join("?" for _ in empty_title_ids)
                conn.execute(
                    "UPDATE videos SET title = 'ভিডিও #' || id "
                    f"WHERE id IN ({marks}) AND title = ''",
                    tuple(empty_title_ids))
            conn.commit()
            uniques = [items[i][2] for i in todo]
            marks = ",".join("?" for _ in uniques)
            found = {}
            for row in conn.execute(
                    "SELECT id, title, file_unique_id FROM videos "
                    f"WHERE file_unique_id IN ({marks})",
                    tuple(uniques)).fetchall():
                found[row[2]] = (row[0], row[1])
        finally:
            conn.close()
        missing = []
        new_rows = []
        for i in todo:
            file_id, title, unique, _meta = _norm_video_item(items[i])
            if unique in found:
                vid, vtitle = found[unique]
                is_new = unique in inserted
                results[i] = (vid, vtitle or title, is_new)
                if is_new:
                    new_rows.append((
                        vid, file_id, vtitle or title, 0, now, unique))
            else:
                missing.append(i)
        if new_rows and not _db_authoritative():
            raise RuntimeError("turso lost mid-save: cache not updated")
        if new_rows:
            if _videos_cache is not None:
                # একই unique আগেই cache-এ থাকলে (যেমন save
                # timeout-এর পর লোকাল fallback আগে শেষ হয়েছে,
                # ঝুলে থাকা Turso থ্রেড পরে এলো) আবার ঢোকালে
                # একই ভিডিও দুইবার গণনা হতো।
                new_rows = [r for r in new_rows
                            if not r[5] or r[5] not in _video_unique]
                new_rows.sort(key=lambda r: r[0], reverse=True)
                _videos_cache[:0] = new_rows
                _rebuild_video_index()
            elif _last_known_video_total is not None:
                _last_known_video_total += len(new_rows)
        todo = missing
        if todo:
            logger.warning(
                "add_videos_batch: %s commit verify missing, retry",
                len(todo))
    return todo


def find_video_by_unique_id(file_unique_id):
    """একই ভিডিও আগেই জমা আছে কি না দেখো। থাকলে (id, title)।"""
    if not file_unique_id:
        return None
    _load_videos_cache_sync()
    return _video_unique.get(file_unique_id)


_CAPTION_JUNK_RE = re.compile(
    r"https?://\S+"          # যেকোনো লিংক
    r"|www\.\S+"
    r"|t\.me/\S+"            # Telegram লিংক
    r"|@[\w_]{3,}",          # @channel / @username মেনশন
    re.IGNORECASE,
)
_FORWARDED_LINE_RE = re.compile(
    r"forwarded\s+from|ফরওয়ার্ড|শেয়ার\s*কর|source\s*:|সোর্স\s*:|"
    r"join\s+(us|now|our)|subscribe|follow\s+(us|me)|"
    r"আমাদের\s+(গ্রুপ|চ্যানেল)|গ্রুপে\s+জয়েন|চ্যানেলে\s+জয়েন",
    re.IGNORECASE,
)


def caption_title(caption):
    """শেয়ার করা ভিডিওর ক্যাপশন থেকে পরিষ্কার নাম বানাও।

    অন্য গ্রুপ/চ্যানেলের কোনো ইনফো ইউজারদের দেখানো যাবে না —
    তাই লিংক, @মেনশন, t.me লিংক আর "forwarded from" ধরনের
    লাইন বাদ দিয়ে প্রথম পরিষ্কার লাইনটাই নাম হয়। পরিষ্কার
    করার পর কিছু না থাকলে খালি ফেরত যায় ("ভিডিও #নম্বর" হবে)।
    """
    text = (caption or "").strip()
    if not text or text.startswith("/"):
        return ""
    for line in text.splitlines():
        if _FORWARDED_LINE_RE.search(line):
            continue
        cleaned = _CAPTION_JUNK_RE.sub(" ", line)
        cleaned = re.sub(r"\s+", " ", cleaned).strip(" -|•·:–—")
        if cleaned:
            return cleaned[:200]
    return ""


def get_video(video_id):
    rows = _load_videos_cache_sync()
    pos = _video_pos.get(video_id)
    if pos is None or pos >= len(rows):
        return None
    row = rows[pos]
    return (row[0], row[1], row[2], row[3])


def get_videos_page(page):
    """এক পেজের ভিডিও (নতুনগুলো আগে)। Returns (rows, total)।"""
    all_rows = _load_videos_cache_sync()  # থ্রেড থেকে আসে
    start = page * PAGE_SIZE
    rows = [
        (row[0], row[2], row[3])
        for row in all_rows[start:start + PAGE_SIZE]
    ]
    return rows, len(all_rows)


def _videos_rows_cached():
    """Cache-এর তালিকা (কপি ছাড়া)। ঠান্ডা হলে event loop DB-র
    জন্য থামে না — পেছনে ভরে, খালি তালিকা ফেরে; কিন্তু মোট
    হিসাবের জন্য এই খালি তালিকা ব্যবহার করা যাবে না (সেটা
    get_video_stats-এর শেষ-জানা/None হিসাব)।"""
    if _videos_cache is None:
        _refresh_cache_bg("videos-cold", _load_videos_cache_sync)
        return []
    return _videos_cache


def get_all_videos():
    """থ্রেড থেকে ডাকো: ঠান্ডা cache সরাসরি ভরে আসল তালিকা দাও
    (খালি backup/duplicate ভুল আটকাতে)। Warm cache ফেরত
    গেলেও local queue-র নতুন ভিডিও প্রতিবার মেশাও — আগে
    শুধু force-refresh-এ মিশত, তাই backup-এ নতুন ভিডিও
    বাদ পড়তে পারত।"""
    rows = _load_videos_cache_sync()
    try:
        _merge_local_videos()
    except Exception as exc:
        logger.warning("merge local videos failed: %s", exc)
    return list(_videos_cache if _videos_cache is not None else rows)


def update_video_title(video_id, title):
    if video_id < 0:
        _local_execute(
            "UPDATE videos SET title = ? WHERE id = ?",
            (title, video_id))
    elif _turso_write_blocked:
        _queue_local_op(
            "UPDATE videos SET title = ? WHERE id = ?",
            (title, video_id))
        conn = None
        _drop = globals().get("_drop_admin_screen")
        if _drop:
            _drop("videos:")
        if _videos_cache is not None:
            pos = _video_pos.get(video_id)
            if pos is not None and pos < len(_videos_cache):
                row = _videos_cache[pos]
                _videos_cache[pos] = (
                    row[0], row[1], title, row[3], row[4], row[5])
                if row[5]:
                    _video_unique[row[5]] = (video_id, title)
        return
    conn = db_connect()
    try:
        conn.execute(
            "UPDATE videos SET title = ? WHERE id = ?", (title, video_id)
        )
        conn.commit()
        _drop = globals().get("_drop_admin_screen")
        if _drop:
            _drop("videos:")
        if _videos_cache is not None:
            pos = _video_pos.get(video_id)
            if pos is not None and pos < len(_videos_cache):
                row = _videos_cache[pos]
                _videos_cache[pos] = (row[0], row[1], title, row[3], row[4], row[5])
                if row[5]:
                    _video_unique[row[5]] = (video_id, title)
    finally:
        conn.close()


def delete_video(video_id):
    global _last_known_video_total
    if video_id < 0:
        _local_execute("DELETE FROM videos WHERE id = ?", (video_id,))
        _local_execute(
            "DELETE FROM local_view_deltas WHERE video_id = ?",
            (video_id,))
    elif _turso_write_blocked:
        _queue_local_op(
            "DELETE FROM videos WHERE id = ?", (video_id,))
    else:
        conn = db_connect()
        try:
            conn.execute(
                "DELETE FROM videos WHERE id = ?", (video_id,))
            conn.commit()
        finally:
            conn.close()
    _drop = globals().get("_drop_admin_screen")
    if _drop:
        _drop("videos:")
    if _videos_cache is not None:
        _videos_cache[:] = [r for r in _videos_cache if r[0] != video_id]
        _rebuild_video_index()
    elif _last_known_video_total:
        _last_known_video_total -= 1
    drop = globals().get("_drop_admin_text_cache")
    if drop:
        drop()
    return
    conn = db_connect()
    try:
        conn.execute("DELETE FROM videos WHERE id = ?", (video_id,))
        conn.commit()
        _drop = globals().get("_drop_admin_screen")
        if _drop:
            _drop("videos:")
    finally:
        conn.close()
    if _videos_cache is not None:
        _videos_cache[:] = [r for r in _videos_cache if r[0] != video_id]
        _rebuild_video_index()
    elif _last_known_video_total:
        _last_known_video_total -= 1
    drop = globals().get("_drop_admin_text_cache")
    if drop:
        drop()


def _bump_cached_views(video_ids):
    global _total_views_cache, _last_known_total_views
    if _last_known_total_views is not None:
        _last_known_total_views += len(video_ids)
    if _videos_cache is None:
        return
    if _total_views_cache is not None:
        _total_views_cache += len(video_ids)
    counts = {}
    for v in video_ids:
        counts[v] = counts.get(v, 0) + 1
    for vid, n in counts.items():
        pos = _video_pos.get(vid)
        if pos is None or pos >= len(_videos_cache):
            continue
        row = _videos_cache[pos]
        _videos_cache[pos] = (
            row[0], row[1], row[2], (row[3] or 0) + n, row[4], row[5]
        )


def increment_views(video_id):
    increment_views_many([video_id])


def increment_views_many(video_ids):
    """অনেকগুলো ভিডিওর ভিউ একবারে বাড়াও — আগে প্রতিটার জন্য
    আলাদা করে ডেটাবেসে লিখতে হতো, অ্যালবাম পাঠানো ধীর হতো।"""
    ids = [int(v) for v in video_ids]
    if not ids:
        return
    global _views_pending_since
    _bump_cached_views(ids)
    if not _pending_view_ids:
        _views_pending_since = time.time()
    _pending_view_ids.extend(ids)
    if len(_pending_view_ids) >= 500:
        # একটাই flush থ্রেড — জমা বাড়লেই নতুন থ্রেড নয়।
        global _views_flushing
        with _views_flush_lock:
            if _views_flushing:
                return
            _views_flushing = True
        threading.Thread(target=flush_pending_views, daemon=True).start()


_views_last_flush = 0.0


def flush_pending_views():
    # ভিউ শুধু মেমরি -> লোকাল delta (৫ মিনিটে batched,
    # ৫০০ জমলেই আগেভাগে); Turso-তে view write নয়।
    global _views_flushing, _views_last_flush, _views_pending_since
    if not _pending_view_ids:
        with _views_flush_lock:
            _views_flushing = False
        return
    _views_last_flush = time.time()
    _views_pending_since = 0.0
    ids = list(_pending_view_ids)
    del _pending_view_ids[:len(ids)]
    counts = {}
    for v in ids:
        counts[v] = counts.get(v, 0) + 1
    try:
        with _local_lock:
            lc = _local_conn_get()
            lc.executemany(
                "INSERT INTO local_view_deltas (video_id, delta) "
                "VALUES (?, ?) ON CONFLICT(video_id) DO UPDATE "
                "SET delta = delta + excluded.delta",
                list(counts.items()))
            lc.commit()
    except Exception as exc:
        logger.warning("flush_pending_views local failed: %s", exc)
        _pending_view_ids[:0] = ids
        _views_pending_since = time.time()
    finally:
        with _views_flush_lock:
            _views_flushing = False

def get_video_stats():
    """(মোট ভিডিও, মোট ভিউ)। Cache ঠান্ডা হলে শেষ জানা মান,
    জানা না থাকলে (None, None) — ভুল 0 কখনো নয়।"""
    if _videos_cache is None:
        _refresh_cache_bg("videos-cold", _load_videos_cache_sync)
        return _last_known_video_total, _last_known_total_views
    if _total_views_cache is None:
        _rebuild_video_index()
    return len(_videos_cache), _total_views_cache or 0


def get_video_stats_sync():
    """থ্রেড থেকে: ঠান্ডা cache ভরে আসল হিসাব দাও।"""
    _load_videos_cache_sync()
    return get_video_stats()


def _load_settings_cache():
    global _settings_cache
    if _settings_cache is not None:
        return _settings_cache
    with _settings_load_lock:
        if _settings_cache is not None:
            return _settings_cache
        conn = db_connect()
        try:
            loaded = {
                row[0]: row[1]
                for row in conn.execute(
                    "SELECT key, value FROM settings"
                ).fetchall()
            }
        except Exception as exc:
            # ব্যর্থ load-কে খালি settings ধরে cache করো না —
            # তাহলে default/0 চিরদিন আটকে থাকত। পরেরবার আবার হবে।
            logger.warning("settings load failed: %s", exc)
            return {}
        finally:
            conn.close()
        for key, value in _local_rows(
                "SELECT key, value FROM settings"):
            if key != "__write_probe":
                loaded[key] = value
        _settings_cache = loaded
    return _settings_cache


def get_setting(key, default=""):
    value = _load_settings_cache().get(key)
    return value if value else default


def _ensure_settings_bg():
    """Settings ক্যাশ ঠান্ডা থাকলে পেছনের থ্রেডে ভরো — event
    loop কখনো DB-র (একমাত্র Turso স্লটের লাইনের) জন্য থামবে না।"""
    global _settings_loading
    if _settings_cache is not None or _settings_loading:
        return
    _settings_loading = True
    def _run():
        global _settings_loading
        try:
            _load_settings_cache()
            fn = globals().get("_refresh_panel_cache_bg")
            if fn:
                fn()
        finally:
            _settings_loading = False
    threading.Thread(target=_run, daemon=True).start()


def get_setting_cached_only(key, default=""):
    """শুধু মেমরি থেকে settings — DB query কখনো নয়।
    ক্যাশ ঠান্ডা থাকলে default ফেরে আর পেছনে লোড শুরু হয়।"""
    if _settings_cache is None:
        _ensure_settings_bg()
        return default
    value = _settings_cache.get(key)
    return value if value else default


def set_setting(key, value):
    """Settings শুধু মেমরি + লোকাল ফাইলে (Turso নয়)।
    পড়ার সময় Turso-র পুরনো মানের ওপরে লোকাল মান বসে।"""
    try:
        _local_execute(
            "INSERT INTO settings (key, value) VALUES (?, ?) "
            "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
            (key, value))
    except Exception as exc:
        logger.warning("set_setting local failed: %s", exc)
    if _settings_cache is not None:
        _settings_cache[key] = value
    fn = globals().get("_invalidate_panel_cache")
    if fn:
        fn()


_total_downloads_loaded = False


def _load_total_downloads():
    """ডাউনলোড হিসাব settings থেকে তোলো — restart-এ 0 হবে না।"""
    global _total_downloads, _total_downloads_loaded
    if _total_downloads_loaded:
        return _total_downloads
    try:
        stored = int(get_setting("total_downloads", "0") or 0)
    except (TypeError, ValueError):
        stored = 0
    _total_downloads = max(_total_downloads, stored)
    if _settings_cache is not None:
        _total_downloads_loaded = True
    return _total_downloads


_downloads_saved_at = 0.0
_downloads_saved_value = -100


def _save_total_downloads_bg():
    global _downloads_saved_at, _downloads_saved_value
    if (_total_downloads - _downloads_saved_value < 50
            and time.time() - _downloads_saved_at < 3600):
        return
    _downloads_saved_at = time.time()
    _downloads_saved_value = _total_downloads
    value = str(_total_downloads)
    threading.Thread(
        target=set_setting, args=("total_downloads", value),
        daemon=True).start()


# ---------------- নতুন ভিডিও নোটিফিকেশন ----------------

def new_video_notify_enabled():
    """নতুন ভিডিওর নোটিফিকেশন চালু আছে কি না (ডিফল্ট: চালু)।"""
    return get_setting_cached_only("new_video_notify", "1") != "0"


def set_new_video_notify(enabled):
    set_setting("new_video_notify", "1" if enabled else "0")


# সময়ের সেটিংস অ্যাডমিন প্যানেল থেকে বদলানো যায় — কোড/ফাইল
# আবার আপলোড করতে হয় না। ডিফল্ট: অটো-ডিলিট ৫ মিনিট,
# অ্যাডের পর ভিডিও আসতে ৫ সেকেন্ড।
def get_auto_remove_seconds():
    try:
        return max(30, min(3600, int(get_setting_cached_only(
            "auto_remove_seconds", str(VIDEO_AUTO_REMOVE_SECONDS)))))
    except (TypeError, ValueError):
        return VIDEO_AUTO_REMOVE_SECONDS


def get_ad_delay_seconds():
    try:
        return max(0, min(60, int(get_setting_cached_only(
            "ad_delay_seconds", str(VIDEO_AD_DELAY_SECONDS)))))
    except (TypeError, ValueError):
        return VIDEO_AD_DELAY_SECONDS


def get_video_batch_size():
    """একবারে (New/Old এক চাপে) কয়টা ভিডিও আসবে — প্যানেল থেকে
    বদলানো যায় (১০–১০০), ডিফল্ট ২০।"""
    try:
        return max(10, min(100, int(get_setting_cached_only(
            "video_batch_size", str(VIDEO_BATCH_SIZE)))))
    except (TypeError, ValueError):
        return VIDEO_BATCH_SIZE


def bn_num(number):
    """সংখ্যা বাংলায়: 5 -> ৫।"""
    return str(number).translate(str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯"))


def new_video_notification_text(titles):
    """সব ইউজারকে পাঠানোর নোটিফিকেশনের লেখা বানাও।

    নাম থাকলে পরিষ্কার করে (লিংক/@মেনশন/সোর্সের ইনফো বাদ)
    দেখানো হয়; "ভিডিও #নম্বর" ধরনের নাম দেখানো হয় না।
    """
    count = len(titles)
    if count <= 1:
        lines = ["🎬 নতুন ভিডিও আপলোড হয়েছে!"]
    else:
        lines = [f"🎬 {bn_num(count)}টা নতুন ভিডিও আপলোড হয়েছে!"]
    clean = []
    for title in titles:
        name = caption_title(title)
        if name and not name.startswith("ভিডিও #"):
            clean.append(short_title(name, 80))
    if clean:
        lines.append("")
        for name in clean[:5]:
            lines.append(f"🎬 {name}")
        if len(clean) > 5:
            lines.append(f"আরো {bn_num(len(clean) - 5)}টা...")
    lines.append("")
    lines.append(
        "বটে 🎬 ভিডিও দেখুন বাটনে চাপ দিয়ে ▶️ প্লে করুন "
        "চাপলেই দেখতে পারবে।"
    )
    return "\n".join(lines)


async def _new_video_notify_worker(bot):
    """অপেক্ষা শেষ হলে একটাই নোটিফিকেশন সবাইকে পাঠাও।

    নতুন ভিডিও এলে deadline পিছিয়ে যায়, তাই একসাথে অনেক
    ভিডিও দিলেও একটাই নোটিফিকেশন যায়। পাঠানোর সময় নতুন
    ভিডিও এলে সেটা পরের রাউন্ডে যাবে — পাঠানো আটকায় না,
    অন্য কমান্ডও আটকায় না (background task)।
    """
    global _new_video_notify_task, _pending_new_video_since
    global _new_video_notify_deadline
    attempts = 0
    try:
        while _pending_new_video_titles:
            wait = _new_video_notify_deadline - asyncio.get_running_loop().time()
            if wait > 0:
                await asyncio.sleep(wait)
                continue
            titles = list(_pending_new_video_titles[:100])
            del _pending_new_video_titles[:100]
            if not _pending_new_video_titles:
                _pending_new_video_since = 0.0
            if not new_video_notify_enabled():
                continue  # এর মধ্যে বন্ধ করে দিলে পাঠাবে না
            text = new_video_notification_text(titles)
            try:
                sent, failed = await do_broadcast(bot, text)
            except Exception as exc:
                attempts += 1
                logger.warning(
                    "new video notification failed (attempt %s): %s",
                    attempts, exc)
                if attempts < 3:
                    # খবর হারাবে না — আবার লাইনে রেখে ৬০ সেকেন্ড
                    # পর আবার চেষ্টা (সর্বোচ্চ ৩ বার)।
                    _pending_new_video_titles[:0] = titles
                    _pending_new_video_since = (
                        asyncio.get_running_loop().time())
                    _new_video_notify_deadline = (
                        asyncio.get_running_loop().time() + 60)
                    continue
                break
            attempts = 0
            logger.info(
                "New video notification: %s video(s), sent %s, failed %s",
                len(titles), sent, failed,
            )
    except asyncio.CancelledError:
        raise
    except Exception as exc:
        logger.warning("new video notification failed: %s", exc)
    finally:
        _new_video_notify_task = None


def schedule_new_video_notification(bot, title):
    """নতুন ভিডিওর নোটিফিকেশন সাজিয়ে রাখো (debounce)।

    প্রতিটা নতুন ভিডিওতে ৬০ সেকেন্ডের অপেক্ষা আবার শুরু হয়,
    তাই পরপর অনেক ভিডিও দিলে শেষটার ৬০ সেকেন্ড পর একটাই
    নোটিফিকেশন যাবে। বন্ধ থাকলে কিছুই হবে না।
    Returns True যদি সাজানো হয়।
    """
    global _new_video_notify_deadline, _new_video_notify_task
    global _pending_new_video_since
    if not new_video_notify_enabled():
        return False
    _pending_new_video_titles.append(title or "")
    loop = asyncio.get_running_loop()
    if len(_pending_new_video_titles) >= 100:
        # জমতে জমতে ৫৯৩-এর মতো বিশাল সংখ্যা নয়: ১০০ হলেই
        # এই রাউন্ডের খবর পাঠাও, বাকি পরের রাউন্ডে।
        _new_video_notify_deadline = loop.time()
        if _new_video_notify_task is None or _new_video_notify_task.done():
            _new_video_notify_task = loop.create_task(
                _new_video_notify_worker(bot))
        return True
    if not _pending_new_video_since:
        _pending_new_video_since = loop.time()
    # শেষ আপলোডের ৬০ সেকেন্ড পর, কিন্তু টানা আপলোড চললেও
    # প্রথমটার ৩ মিনিটের বেশি দেরি নয় — খবর যাবেই, কয়টা
    # ভিডিও সেটা লিখে। বাকিগুলো পরের রাউন্ডে যাবে।
    _new_video_notify_deadline = min(
        loop.time() + NEW_VIDEO_NOTIFY_DELAY_SECONDS,
        _pending_new_video_since + 180,
    )
    if _new_video_notify_task is None or _new_video_notify_task.done():
        _new_video_notify_task = loop.create_task(
            _new_video_notify_worker(bot)
        )
    return True


def add_ad_link(url):
    """নতুন অ্যাড লিংক যোগ করো। Returns (id, মোট লিংক)।
    RETURNING + cache হিসাব — আলাদা id/count query নয়।"""
    global _last_known_ad_link_total
    try:
        _load_ad_links_cache_sync()
    except Exception:
        pass
    if _turso_write_blocked or not _db_authoritative():
        with _local_lock:
            lc = _local_conn_get()
            cur = lc.execute(
                "INSERT INTO ad_links (url, added_at) VALUES (?, ?)",
                (url, datetime.now().isoformat(timespec="seconds")))
            link_id = -int(cur.lastrowid)
            lc.execute(
                "UPDATE ad_links SET id = ? WHERE id = ?",
                (link_id, -link_id))
            lc.commit()
    else:
        conn = db_connect()
        try:
            cur = conn.execute(
                "INSERT INTO ad_links (url, added_at) VALUES (?, ?) "
                "RETURNING id",
                (url, datetime.now().isoformat(timespec="seconds")))
            row = cur.fetchone()
            link_id = row[0] if row else getattr(cur, "lastrowid", 0)
            conn.commit()
        finally:
            conn.close()
    _drop = globals().get("_drop_admin_screen")
    if _drop:
        _drop("adlinks")
    if _ad_links_cache is not None:
        _ad_links_cache.append((link_id, url))
        _last_known_ad_link_total = len(_ad_links_cache)
    elif _last_known_ad_link_total is not None:
        _last_known_ad_link_total += 1
    return link_id, _last_known_ad_link_total


def get_ad_links():
    """সব অ্যাড লিংক — থ্রেড থেকে ডাকো, ঠান্ডা cache সরাসরি ভরো
    (খালি তালিকাকে আসল ধরে backup/import ভুল হবে না)।
    Warm cache হলেও local queue-র লিংক মেশাও।"""
    rows = list(_load_ad_links_cache_sync())
    try:
        have = {r[1] for r in rows}
        rows += [tuple(r) for r in _local_rows(
            "SELECT id, url FROM ad_links ORDER BY id")
            if r[1] not in have]
    except Exception as exc:
        logger.warning("merge local ad_links failed: %s", exc)
    return rows


def delete_ad_link(link_id):
    global _last_known_ad_link_total
    if link_id < 0:
        _local_execute(
            "DELETE FROM ad_links WHERE id = ?", (link_id,))
        conn = None
    elif _turso_write_blocked:
        _queue_local_op(
            "DELETE FROM ad_links WHERE id = ?", (link_id,))
        conn = None
    else:
        conn = db_connect()
    if conn is not None:
        try:
            conn.execute(
                "DELETE FROM ad_links WHERE id = ?", (link_id,))
            conn.commit()
        finally:
            conn.close()
    _drop = globals().get("_drop_admin_screen")
    if _drop:
        _drop("adlinks")
    if _ad_links_cache is not None:
        _ad_links_cache[:] = [
            r for r in _ad_links_cache if r[0] != link_id]
        _last_known_ad_link_total = len(_ad_links_cache)
    elif _last_known_ad_link_total:
        _last_known_ad_link_total -= 1


def clear_ad_links():
    global _last_known_ad_link_total
    _local_execute("DELETE FROM ad_links")
    if _turso_write_blocked:
        _queue_local_op("DELETE FROM ad_links", ())
    else:
        conn = db_connect()
        try:
            conn.execute("DELETE FROM ad_links")
            conn.commit()
        finally:
            conn.close()
    _drop = globals().get("_drop_admin_screen")
    if _drop:
        _drop("adlinks")
    if _ad_links_cache is not None:
        _ad_links_cache[:] = []
    _last_known_ad_link_total = 0


def next_ad_link():
    """ঘুরিয়ে ঘুরিয়ে (rotation) পরের অ্যাড লিংকটা দাও।

    প্রতিবার অ্যাড গেট দেখানোর সময় তালিকার পরের লিংকটা আসে,
    যাতে সব লিংক সমানভাবে দেখানো হয়। তালিকা খালি থাকলে ""।
    """
    global _ad_rotation_counter
    links = _ad_links_cache
    if links is None:
        # Event loop-এ DB নয় — পেছনে ভরো, ততক্ষণ seed link।
        _refresh_cache_bg("ad_links-cold", _load_ad_links_cache_sync)
        links = []
    if not links:
        # তালিকা খালি/ক্যাশ সমস্যা হলেও প্রতিবার অ্যাড আসতেই হবে —
        # শাদিনের বীজ লিংকগুলোই ঘুরিয়ে দেখাও।
        pass  # seed link cholbe; proti gate-e log noy (CPU banchano)
        links = [(0, url) for url in SEED_AD_LINKS]
    # গণনাটা মেমরিতে থাকে — আগে প্রতিবার প্লে চাপলে ডেটাবেসে
    # পড়া+লেখা দুটোই করতে হতো। সংরক্ষণটা পেছনে থ্রেডে হয়,
    # জবাব আটকায় না।
    if _ad_rotation_counter is None:
        try:
            _ad_rotation_counter = int(get_setting_cached_only("ad_rotation", "0") or 0)
        except ValueError:
            _ad_rotation_counter = 0
    counter = _ad_rotation_counter
    _ad_rotation_counter = counter + 1
    url = links[counter % len(links)][1]
    if (counter + 1) % 200 == 0:
        threading.Thread(
            target=set_setting,
            args=("ad_rotation", str(counter + 1)),
            daemon=True,
        ).start()
    return url


def short_title(title, limit=60):
    title = (title or "ভিডিও").strip() or "ভিডিও"
    if len(title) > limit:
        title = title[: limit - 1].rstrip() + "…"
    return title


# ---------------- একাধিক অ্যাডমিন (২০২৬-১২-১১) ----------------
# সেফটির জন্য শাদিনের দ্বিতীয় আইডিও অ্যাডমিন থাকবে, যাতে একটা
# আইডিতে সমস্যা হলেও আরেকটা দিয়ে বট চালানো যায়।
# - Render env ADMIN_ID-তে কমা দিয়ে একাধিক ID দেওয়া যায়:
#   যেমন "111111,222222" — পুরনো একটা ID-ও আগের মতো চলবে।
#   এরাই "মূল অ্যাডমিন" — শুধু এরাই অ্যাডমিন যোগ/বাদ করতে পারবে,
#   এদের প্যানেল থেকে বাদ দেওয়া যাবে না।
# - অতিরিক্ত অ্যাডমিন অ্যাডমিন প্যানেলের "👥 অ্যাডমিন ম্যানেজ" থেকে
#   numeric ID লিখে যোগ করা যায়; তালিকা ডেটাবেসের settings-এ
#   থাকে, তাই আর ফাইল আপলোড লাগবে না। অতিরিক্ত অ্যাডমিন বাকি
#   সব প্যানেল কাজ পারবে, শুধু অ্যাডমিন তালিকা বদলাতে পারবে না।
# - DB পড়তে সমস্যা হলে env-এর মূল অ্যাডমিন সবসময় কাজ করবে।
_extra_admins_cache = None
_extra_admins_cache_at = 0.0
_extra_admins_refreshing = False


def _parse_admin_ids(raw):
    ids = []
    for part in re.split(r"[,\s]+", str(raw or "")):
        part = part.strip()
        if not part:
            continue
        try:
            value = int(part)
        except ValueError:
            continue
        if value > 0 and value not in ids:
            ids.append(value)
    return ids


_env_admin_ids_cache = None


def env_admin_ids():
    """Render env ADMIN_ID-র মূল অ্যাডমিনদের তালিকা (cache)।"""
    global _env_admin_ids_cache
    if _env_admin_ids_cache is None:
        _env_admin_ids_cache = _parse_admin_ids(ADMIN_ID)
    return _env_admin_ids_cache


def admin_id_int():
    ids = env_admin_ids()
    return ids[0] if ids else None


def is_main_admin(user_id):
    try:
        return int(user_id) in env_admin_ids()
    except (TypeError, ValueError):
        return False


def extra_admin_ids(force=False):
    """প্যানেল থেকে যোগ করা অতিরিক্ত অ্যাডমিন (DB settings-এ থাকে)।"""
    global _extra_admins_cache, _extra_admins_cache_at
    global _extra_admins_refreshing
    now = time.time()
    if not force and _extra_admins_cache is not None:
        # ক্যাশ থাকলে handler কখনো ডেটাবেসের জন্য থামে না —
        # পুরনো তালিকাই সাথে সাথে ফেরে, নতুনটা পেছনে ভরে।
        if now - _extra_admins_cache_at >= 30 and not _extra_admins_refreshing:
            _extra_admins_refreshing = True
            def _refresh():
                global _extra_admins_refreshing
                try:
                    extra_admin_ids(force=True)
                finally:
                    _extra_admins_refreshing = False
            threading.Thread(target=_refresh, daemon=True).start()
        return list(_extra_admins_cache)
    if _settings_cache is None and not force:
        # ঠান্ডা ক্যাশে event loop DB-র জন্য থামবে না; মূল
        # অ্যাডমিন env থেকেই চেনা যায়, অতিরিক্ত তালিকা পেছনে ভরে।
        _ensure_settings_bg()
        return list(_extra_admins_cache or [])
    try:
        ids = _parse_admin_ids(get_setting("extra_admin_ids", ""))
    except Exception as exc:
        logger.warning("extra_admin_ids porte parini: %s", exc)
        return list(_extra_admins_cache or [])
    _extra_admins_cache = ids
    _extra_admins_cache_at = now
    return list(ids)


def all_admin_ids():
    ids = env_admin_ids()
    for value in extra_admin_ids():
        if value not in ids:
            ids.append(value)
    return ids


def is_admin(user_id):
    try:
        uid = int(user_id)
    except (TypeError, ValueError):
        return False
    if uid in env_admin_ids():
        return True
    return uid in extra_admin_ids()  # ছোট তালিকা, cache থেকে


def add_extra_admin(new_id):
    """অতিরিক্ত অ্যাডমিন যোগ করো। Returns (ok, message)।"""
    global _extra_admins_cache, _extra_admins_cache_at
    try:
        uid = int(new_id)
    except (TypeError, ValueError):
        return False, "❌ এটা ঠিক numeric ID মনে হচ্ছে না। শুধু সংখ্যার ID লিখুন।"
    if uid <= 0:
        return False, "❌ এটা ঠিক numeric ID মনে হচ্ছে না। শুধু সংখ্যার ID লিখুন।"
    if uid in env_admin_ids():
        return False, "ℹ️ এই ID আগেই মূল অ্যাডমিন (Render env-এ আছে)।"
    extras = extra_admin_ids(force=True)
    if uid in extras:
        return False, "ℹ️ এই ID আগেই অতিরিক্ত অ্যাডমিন তালিকায় আছে।"
    extras.append(uid)
    set_setting("extra_admin_ids", ",".join(str(x) for x in extras))
    _drop = globals().get("_drop_admin_screen")
    if _drop:
        _drop("admins")
    _extra_admins_cache = extras
    _extra_admins_cache_at = time.time()
    return True, f"✅ নতুন অ্যাডমিন যোগ হয়েছে: {uid}"


def remove_extra_admin(remove_id):
    """অতিরিক্ত অ্যাডমিন বাদ দাও। মূল অ্যাডমিন বাদ দেওয়া যায় না।"""
    global _extra_admins_cache, _extra_admins_cache_at
    try:
        uid = int(remove_id)
    except (TypeError, ValueError):
        return False, "❌ এটা ঠিক numeric ID মনে হচ্ছে না।"
    if uid in env_admin_ids():
        return False, "❌ মূল অ্যাডমিনকে প্যানেল থেকে বাদ দেওয়া যাবে না।"
    extras = extra_admin_ids(force=True)
    if uid not in extras:
        return False, "ℹ️ এই ID অতিরিক্ত অ্যাডমিন তালিকায় নেই।"
    extras = [x for x in extras if x != uid]
    set_setting("extra_admin_ids", ",".join(str(x) for x in extras))
    _drop = globals().get("_drop_admin_screen")
    if _drop:
        _drop("admins")
    _extra_admins_cache = extras
    _extra_admins_cache_at = time.time()
    return True, f"✅ অ্যাডমিন বাদ দেওয়া হয়েছে: {uid}"


def admins_list_text():
    lines = ["👥 অ্যাডমিন ম্যানেজ\n", "মূল অ্যাডমিন (Render env — বাদ দেওয়া যাবে না):"]
    mains = env_admin_ids()
    if mains:
        lines += [f"• {x}" for x in mains]
    else:
        lines.append("• (env-এ ADMIN_ID বসানো নেই)")
    lines.append("\nঅতিরিক্ত অ্যাডমিন (প্যানেল থেকে যোগ করা):")
    extras = extra_admin_ids()
    if extras:
        lines += [f"• {x}" for x in extras]
    else:
        lines.append("• এখনো কেউ নেই")
    lines.append(
        "\nদ্বিতীয় আইডি যোগ করতে ওই আইডি থেকে @userinfobot-এ "
        "/start দিয়ে numeric ID নিন, তারপর নিচের বাটনে চাপ দিয়ে ID লিখুন।"
    )
    return "\n".join(lines)


def esc(value):
    return html.escape(str(value), quote=False)


_welcome_cache = None

def welcome_text():
    global _welcome_cache
    if _welcome_cache is not None:
        return _welcome_cache
    _welcome_cache = (
        f"👋 স্বাগতম! {BOT_NAME}-এ।\n\n"
        "🎬 ভিডিও দেখতে নিচের \"🎬 ভিডিও দেখুন\" বাটনে চাপ দিয়ে "
        "▶️ প্লে করুন চাপো।\n"
        "📢 পাশের channel বাটনে join করে রাখো — বটে সমস্যা হলে "
        "নতুন লিংক ওখানেই পাবা।\n"
        "📥 ভিডিও ডাউনলোড করতে YouTube/TikTok/Facebook/Instagram-এর "
        "লিংক পাঠাও।"
    )
    return _welcome_cache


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
    # আগে সাথে সাথে জানাও — আগের ডাউনলোড চললেও এই ইউজার
    # লাইনে আটকে নীরব থাকবে না।
    queued = _download_lock.locked()
    status_msg = await context.bot.send_message(
        chat_id=chat_id,
        text=("⏳ আগের ভিডিওটা নামছে, তোমারটা লাইনে আছে — "
              "শেষ হলেই শুরু হবে..." if queued else
              "⬇️ ভিডিও ডাউনলোড করছি, একটু অপেক্ষা করো..."),
    )
    async with _download_lock:
        if queued:
            try:
                await status_msg.edit_text(
                    "⬇️ ভিডিও ডাউনলোড করছি, একটু অপেক্ষা করো...")
            except Exception:
                pass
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
            _load_total_downloads()
            _total_downloads += 1
            _save_total_downloads_bg()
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


# ---------------- BD Viral Hub website (2026-12-31) ----------------
# Same Flask server, same video union/cache as the bot: a video
# saved in the bot appears here automatically, no second upload.
# Website-only edits live in the local DB (temp filesystem), so
# they can be lost on restart/redeploy; bot videos/users are
# never deleted or changed by website actions.

import hashlib as _hashlib
import hmac as _hmac
import urllib.parse as _urlparse

_hub_file_path_cache = {}
_hub_file_path_lock = threading.Lock()
# Telegram Bot API cannot download files over 20 MB, so the
# website only ever shows videos at or under this size.
_HUB_MAX_BYTES = 20 * 1024 * 1024
# file_id -> (file_path, file_size, timestamp); a path of ""
# is a cached getFile refusal (too big / unavailable).
_hub_file_info_cache = {}
_hub_file_locks = {}
# Keys/file_ids proven >20MB this run: hidden immediately,
# even before the learned size lands in the meta table.
_hub_oversize_keys = set()
_hub_oversize_file_ids = set()
# Short-lived hub list cache: every cover/stream request used
# to rebuild the whole 5k+ list (DB reads + scan), which made
# thumbnails crawl. 15s keeps new uploads appearing promptly.
_hub_items_cache = {}
_hub_items_lock = threading.Lock()


def _hub_items_invalidate():
    with _hub_items_lock:
        _hub_items_cache.clear()


def _hub_mark_oversize(item, size=None):
    if item:
        _hub_oversize_keys.add(item.get("key") or "")
        if item.get("file_id"):
            _hub_oversize_file_ids.add(item["file_id"])
        key = item.get("key") or ""
        unique = "" if key.startswith(("id:", "hub:")) else key
        _store_video_meta(unique, item.get("file_id") or "",
                          file_size=size or (_HUB_MAX_BYTES + 1))
    _hub_items_invalidate()


def _hub_tables():
    _local_execute(
        "CREATE TABLE IF NOT EXISTS hub_overrides ("
        "vkey TEXT PRIMARY KEY, title TEXT, hidden INTEGER NOT NULL DEFAULT 0)")
    _local_execute(
        "CREATE TABLE IF NOT EXISTS hub_videos ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, url TEXT, "
        "file_id TEXT, hidden INTEGER NOT NULL DEFAULT 0, added_at TEXT)")
    _local_execute(
        "CREATE TABLE IF NOT EXISTS hub_settings ("
        "skey TEXT PRIMARY KEY, svalue TEXT)")


def _hub_setting_get(skey):
    try:
        _hub_tables()
        rows = _local_rows(
            "SELECT svalue FROM hub_settings WHERE skey=?", (skey,))
        return (rows[0][0] or "") if rows else ""
    except Exception:
        return ""


def _hub_setting_set(skey, value):
    _hub_tables()
    if value:
        _local_execute(
            "INSERT INTO hub_settings (skey, svalue) VALUES (?, ?) "
            "ON CONFLICT(skey) DO UPDATE SET svalue=excluded.svalue",
            (skey, value))
    else:
        _local_execute(
            "DELETE FROM hub_settings WHERE skey=?", (skey,))


def _hub_community_link():
    link = (_hub_setting_get("community_link") or "").strip()
    if link.startswith(("https://", "http://", "tg://")) \
            and " " not in link:
        return link
    return ""


def _hub_footer():
    link = _hub_community_link()
    if not link:
        return ""
    return ('<footer class="hubfoot">'
            '<a class="community" href="%s" target="_blank" '
            'rel="noopener">👥 Community</a></footer>'
            % html.escape(link, quote=True))


def _hub_key(row):
    unique = row[5] if len(row) > 5 else ""
    return unique or ("id:%s" % row[0])


def _hub_items_uncached(include_hidden=False, include_short=False):
    """Website video list, oldest first, from the bot union.

    Order: #1/oldest videos on top, latest/highest at the
    bottom; future uploads enter at the end. Known videos
    under 60s are hidden from website lists (bot untouched);
    unknown-duration old videos stay until client metadata
    proves them short."""
    try:
        rows = get_all_videos()
    except Exception as exc:
        logger.warning("hub videos load failed: %s", exc)
        rows = list(_videos_cache or [])
    try:
        _hub_tables()
        overrides = {r[0]: r for r in _local_rows(
            "SELECT vkey, title, hidden FROM hub_overrides")}
        extra = _local_rows(
            "SELECT id, title, url, file_id, hidden, added_at "
            "FROM hub_videos ORDER BY id DESC")
    except Exception as exc:
        logger.warning("hub local tables failed: %s", exc)
        overrides, extra = {}, []
    meta_map = _video_meta_map()
    items = []
    for hid, title, url, file_id, hidden, added_at in extra:
        if hidden and not include_hidden:
            continue
        m = meta_map.get(_video_meta_key("", file_id)) or {}
        if (not include_short and m.get("duration")
                and m["duration"] < 60):
            continue
        if ((m.get("file_size") or 0) > _HUB_MAX_BYTES
                or ("hub:%s" % hid) in _hub_oversize_keys
                or (file_id and file_id in _hub_oversize_file_ids)):
            continue
        items.append({
            "key": "hub:%s" % hid, "title": title or "ভিডিও",
            "views": 0, "added_at": added_at or "",
            "url": url or "", "file_id": file_id or "",
            "hidden": bool(hidden), "hub_id": hid,
            "duration": m.get("duration"),
            "file_size": m.get("file_size"),
            "thumb_file_id": m.get("thumb_file_id") or "",
            "_seq": 1000000000 + hid,
        })
    for idx, row in enumerate(rows):
        key = _hub_key(row)
        ov = overrides.get(key)
        hidden = bool(ov and ov[2])
        if hidden and not include_hidden:
            continue
        unique = row[5] if len(row) > 5 else ""
        m = meta_map.get(_video_meta_key(unique, row[1])) or {}
        if (not include_short and m.get("duration")
                and m["duration"] < 60):
            continue
        if ((m.get("file_size") or 0) > _HUB_MAX_BYTES
                or key in _hub_oversize_keys
                or (row[1] and row[1] in _hub_oversize_file_ids)):
            continue
        items.append({
            "key": key,
            "title": (ov[1] if ov and ov[1] else row[2]) or "ভিডিও",
            "views": row[3] or 0, "added_at": row[4] or "",
            "url": "", "file_id": row[1] or "",
            "hidden": hidden, "hub_id": None,
            "duration": m.get("duration"),
            "file_size": m.get("file_size"),
            "thumb_file_id": m.get("thumb_file_id") or "",
            "_seq": -idx,
        })
    # Oldest first: added_at ascending, #1/oldest on top,
    # newest at the bottom; future uploads enter at the end.
    items.sort(key=lambda i: (i["added_at"] or "", i["_seq"]))
    # Never show the same video twice: dedupe by key
    # (file_unique_id, or hub/id fallback), keeping the
    # first/oldest occurrence.
    seen = set()
    unique_items = []
    for item in items:
        if item["key"] in seen:
            continue
        seen.add(item["key"])
        unique_items.append(item)
    return unique_items


def _hub_items(include_hidden=False, include_short=False):
    cache_key = (bool(include_hidden), bool(include_short))
    now = time.time()
    with _hub_items_lock:
        cached = _hub_items_cache.get(cache_key)
        if cached and now - cached[0] < 15:
            return list(cached[1])
    with _hub_items_lock:
        cached = _hub_items_cache.get(cache_key)
        if cached and time.time() - cached[0] < 15:
            return list(cached[1])
        items = _hub_items_uncached(include_hidden, include_short)
        _hub_items_cache[cache_key] = (time.time(), items)
    return list(items)


def _hub_ads():
    try:
        links = [url for _id, url in get_ad_links() if url]
    except Exception:
        links = []
    if not links:
        links = list(SEED_AD_LINKS)
    # Dedupe, keep order.
    return list(dict.fromkeys(links))


_HUB_BANNER_HTML = (
    '<script>atOptions={'
    "'key':'162944f28130d10df0ee2552c063f255',"
    "'format':'iframe','height':250,'width':300,'params':{}};"
    '</script>'
    '<script data-cfasync="false" '
    'src="https://brijmohan.org/22/'
    '162944f28130d10df0ee2552c063f255"></script>')


def _hub_ad_html(links, index):
    if index == 0:
        return ('<div class="ad"><span>বিজ্ঞাপন</span>'
                + _HUB_BANNER_HTML + '</div>')
    if not links:
        return ""
    url = links[index % len(links)]
    return (
        '<div class="ad"><span>বিজ্ঞাপন</span>'
        '<a href="%s" target="_blank" rel="noopener sponsored">'
        'এখানে ক্লিক করে দেখুন</a></div>' % html.escape(url, quote=True))


_HUB_CSS = """
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;
background:#0b0b12;color:#f2f2f7}a{color:inherit;text-decoration:none}
header{position:sticky;top:0;background:linear-gradient(90deg,#1a0533,#3b0764);
padding:14px 16px;display:flex;gap:12px;align-items:center;flex-wrap:wrap;z-index:5}
.logo{font-size:24px;font-weight:800}.logo b{color:#facc15}
.search{flex:1;min-width:180px;display:flex;gap:8px}
input,button{font:inherit;border-radius:10px;border:1px solid #444;background:#171722;
color:#fff;padding:10px 12px}button{background:#7c3aed;border:0;cursor:pointer}
main{max-width:1200px;margin:auto;padding:16px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:14px}
.card{background:#171722;border:1px solid #2a2a3a;border-radius:14px;overflow:hidden}
.thumb{height:150px;display:flex;align-items:center;justify-content:center;
font-size:44px;background:linear-gradient(135deg,#312e81,#831843);
position:relative;overflow:hidden}
.thumb img,.thumb video{position:absolute;inset:0;width:100%;height:100%;
object-fit:cover}
.sm{display:inline-flex;align-items:center;justify-content:center;
background:#facc15;color:#1a0533;font-weight:900;border-radius:10px;
padding:4px 10px;margin-right:8px;letter-spacing:1px}
.gate{margin:16px 0;padding:18px;border:1px dashed #a16207;border-radius:14px;
background:#000;text-align:center;aspect-ratio:16/9;max-height:72vh;
display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px}
.gate .adlabel{color:#facc15;font-size:13px;letter-spacing:1px}
.gate .adstage{display:flex;align-items:center;justify-content:center;
width:100%;max-width:340px;min-height:250px}
.gate button[disabled]{opacity:.45;cursor:wait}
.thumb .ph{display:flex;flex-direction:column;align-items:center;gap:4px;
color:#fff;text-shadow:0 2px 8px #000;z-index:0}
.thumb .ph small{font-size:15px;font-weight:800;background:rgba(0,0,0,.35);
border-radius:8px;padding:2px 10px;max-width:90%;overflow:hidden;
text-overflow:ellipsis;white-space:nowrap}
.thumb video.cover{opacity:0;transition:opacity .3s;background:transparent}
.thumb video.cover.ready{opacity:1}
.playfail{margin:16px 0;padding:22px;border:1px solid #991b1b;border-radius:14px;
background:#450a0a;text-align:center}
.playfail a{font-weight:800;color:#facc15;text-decoration:underline}
.card .t{padding:10px;font-weight:600;line-height:1.35;min-height:58px}
.meta{padding:0 10px 12px;color:#a1a1aa;font-size:13px}
.ad{margin:16px 0;padding:14px;border:1px dashed #a16207;border-radius:12px;
background:#1c1917;text-align:center}.ad span{display:block;color:#facc15;
font-size:12px;margin-bottom:6px}.ad a{font-weight:700}
video{width:100%;max-height:72vh;background:#000;border-radius:14px}
.more{display:block;margin:22px auto;padding:12px 28px}
.age{background:#450a0a;border:1px solid #991b1b;padding:10px 14px;
border-radius:12px;margin-bottom:14px}
form.box{background:#171722;padding:16px;border-radius:14px;margin:14px 0;
display:grid;gap:10px}.row{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
small{color:#a1a1aa}
.hubfoot{margin:28px 0 8px;text-align:center}
.community{display:inline-block;background:#7c3aed;color:#fff;font-weight:800;padding:13px 34px;border-radius:999px}
"""


_HUB_COVER_JS = """<script>
// Fast covers: up to 8 loads at once, on/near-screen cards
// first (1000px lookahead), a card shows its frame as soon as
// first data lands (seek refines it after), and a cover that
// fails (>20MB / unavailable) hides its whole card instead of
// leaving a black box. Stored thumbnails that fail fall back
// to the stream cover. Placeholder shows instantly meanwhile.
(function(){var q=[],active=0;
function pump(){while(active<8&&q.length){var v=q.shift();active++;
var done=false;function fin(ok){if(done)return;done=true;
if(ok){v.classList.add('ready');}
else{var c=v.closest('.card');if(c)c.style.display='none';v.remove();}
active--;pump();}
v.addEventListener('loadedmetadata',function(){
if(v.duration&&isFinite(v.duration)&&v.duration<60){
var c=v.closest('.card');if(c)c.style.display='none';fin(false);}});
v.addEventListener('loadeddata',function(){fin(true);
var t=1;if(v.duration&&isFinite(v.duration))
t=Math.min(1,Math.max(0.1,v.duration/2));
try{if(Math.abs(v.currentTime-t)>0.05)v.currentTime=t;}catch(e){}
try{v.pause();}catch(e){}});
v.addEventListener('error',function(){fin(false);},true);
setTimeout(function(){fin(v.readyState>=2);},8000);
v.preload='metadata';v.muted=true;v.playsInline=true;
try{v.fetchPriority='high';}catch(e){}
v.src=v.dataset.src;try{v.load();}catch(e){}}}
var io=('IntersectionObserver' in window)?new IntersectionObserver(
function(es){es.forEach(function(e){if(e.isIntersecting){
io.unobserve(e.target);q.push(e.target);pump();}});},
{rootMargin:'1000px'}):null;
function thumbFallback(im){if(im.dataset.hubFb)return;
im.dataset.hubFb='1';var src=im.dataset.fallback;
var th=im.closest('.thumb');im.remove();
if(!src||!th)return;var vd=document.createElement('video');
vd.className='cover';vd.muted=true;vd.playsInline=true;
vd.preload='metadata';vd.dataset.src=src;
th.appendChild(vd);
window.hubInitCovers(th);}
window.hubInitCovers=function(root){
root=root||document;
root.querySelectorAll('img.thumbimg[data-fallback]').forEach(
function(im){if(im.dataset.hubBound)return;im.dataset.hubBound='1';
im.addEventListener('error',function(){thumbFallback(im);});
if(im.complete&&im.naturalWidth===0)thumbFallback(im);});
var vids=[];
root.querySelectorAll('video.cover[data-src]').forEach(
function(v){if(v.dataset.hubQueued)return;v.dataset.hubQueued='1';
vids.push(v);});
vids.sort(function(a,b){
return a.getBoundingClientRect().top-b.getBoundingClientRect().top;});
vids.forEach(function(v){
var r=v.getBoundingClientRect();
if(!io||r.top<window.innerHeight*1.5){q.push(v);}
else io.observe(v);});
pump();};
document.addEventListener('DOMContentLoaded',function(){
window.hubInitCovers(document);});})();
</script>"""


def _hub_page(title, body, footer=False):
    return (
        "<!doctype html><html lang=\"bn\"><head><meta charset=\"utf-8\">"
        "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
        "<title>%s — BD Viral Hub</title>"
        "<link rel=\"icon\" href=\"data:image/svg+xml,"
        "%%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%%3E"
        "%%3Crect width='64' height='64' rx='14' fill='%%23facc15'/%%3E"
        "%%3Ctext x='32' y='42' font-size='28' font-weight='900' "
        "text-anchor='middle' fill='%%231a0533'%%3ESM%%3C/text%%3E%%3C/svg%%3E\">"
        "<style>%s</style></head><body>"
        "<header><a class=\"logo\" href=\"/hub\">"
        "<span class=\"sm\">SM</span>BD <b>Viral Hub</b></a>"
        "<form class=\"search\" action=\"/hub\" method=\"get\">"
        "<input name=\"q\" placeholder=\"ভিডিও খুঁজুন...\" style=\"flex:1\">"
        "<button>খুঁজুন</button></form>"
        "</header><main>%s%s</main>"
        % (html.escape(title), _HUB_CSS, body,
           _hub_footer() if footer else "")
        + _HUB_COVER_JS + "</body></html>")


def _hub_card(item, eager=False):
    key = _urlparse.quote(item["key"], safe="")
    if item.get("thumb_file_id"):
        fallback = ""
        if item.get("url"):
            fallback = ' data-fallback="%s"' % html.escape(
                item["url"], quote=True)
        elif item.get("file_id"):
            fallback = ' data-fallback="/hub/stream/%s"' % key
        cover = ('<img class="thumbimg" loading="%s" '
                 'fetchpriority="%s" decoding="async" alt="" '
                 'src="/hub/thumb/%s"%s>'
                 % ("eager" if eager else "lazy",
                    "high" if eager else "auto", key, fallback))
    elif item.get("url"):
        cover = ('<video class="cover" muted playsinline '
                 'preload="metadata" data-src="%s"></video>'
                 % html.escape(item["url"], quote=True))
    elif item.get("file_id"):
        cover = ('<video class="cover" muted playsinline '
                 'preload="metadata" '
                 'data-src="/hub/stream/%s"></video>' % key)
    else:
        cover = ""
    dur = ""
    if item.get("duration"):
        dur = " · %d:%02d" % (item["duration"] // 60,
                              item["duration"] % 60)
    initial = ""
    for ch in (item["title"] or ""):
        if ch.isalnum():
            initial = ch.upper()
            break
    placeholder = ('<span class="ph">▶<small>%s</small></span>'
                   % html.escape(initial or "SM"))
    return (
        ('<a class="card" href="/hub/watch/%s">'
         '<div class="thumb">' + placeholder + '%s</div>'
         '<div class="t">%s</div><div class="meta">👁 %s%s</div></a>')
        % (key, cover, html.escape(item["title"]), item["views"],
           dur))


def _hub_load_more_script(grid_id, q="", exclude=""):
    """Load-more button script shared by home and watch pages.

    Appends the next 24 oldest-first videos from
    /hub/api/videos (page 1, 2, ...) into the grid, building
    cards exactly like the home page (stored thumbnail, else
    lazy stream cover over the gradient placeholder), and
    removes the button when the API reports no more videos.
    `exclude` drops one key (the video being watched) from
    every page so it never reappears in related videos."""
    return """<script>
let page=1;const q=%s;const exclude=%s;
const btn=document.getElementById('more');
const shown=new Set();
if(exclude)shown.add(exclude);
document.querySelectorAll('#'+%s+' a.card').forEach(function(a){
try{shown.add(decodeURIComponent(
a.getAttribute('href').split('/hub/watch/')[1]||''));}
catch(e){}});
if(btn)btn.onclick=async()=>{btn.disabled=true;
try{
const r=await fetch('/hub/api/videos?page='+page
+'&q='+encodeURIComponent(q)
+(exclude?'&exclude='+encodeURIComponent(exclude):''));
const d=await r.json();const g=document.getElementById(%s);
for(const v of d.videos){if(shown.has(v.key))continue;
shown.add(v.key);const a=document.createElement('a');
a.className='card';a.href='/hub/watch/'+encodeURIComponent(v.key);
a.innerHTML='<div class="thumb"><span class="ph">▶<small></small></span></div><div class="t"></div><div class="meta">👁 '+v.views+'</div>';
var ini=(v.title||'').match(/[A-Za-z0-9]/);
a.querySelector('.ph small').textContent=ini?ini[0].toUpperCase():'SM';
a.querySelector('.t').textContent=v.title;
var th=a.querySelector('.thumb');
if(v.has_thumb){var im=document.createElement('img');
im.className='thumbimg';im.loading='eager';im.decoding='async';
try{im.fetchPriority='high';}catch(e){}
im.src='/hub/thumb/'+encodeURIComponent(v.key);
if(v.has_stream)im.dataset.fallback=
'/hub/stream/'+encodeURIComponent(v.key);
th.appendChild(im);}
else if(v.has_stream){var vd=document.createElement('video');
vd.className='cover';vd.muted=true;vd.playsInline=true;
vd.preload='metadata';
vd.dataset.src='/hub/stream/'+encodeURIComponent(v.key);
th.appendChild(vd);}
g.appendChild(a);if(window.hubInitCovers)window.hubInitCovers(a);}
page++;btn.disabled=false;if(!d.has_more)btn.remove();
}catch(e){btn.disabled=false;}};
</script>""" % (json.dumps(q), json.dumps(exclude),
                 json.dumps(grid_id), json.dumps(grid_id))


def _hub_home():
    q = (request.args.get("q") or "").strip().lower()
    items = _hub_items()
    if q:
        items = [i for i in items if q in i["title"].lower()]
    total = len(items)
    first = items[:24]
    ads = _hub_ads()
    body = (
        '<div class="age">🔞 এই ওয়েবসাইট শুধু ১৮+ বয়সীদের জন্য।</div>'
        + _hub_ad_html(ads, 0)
        + "<p>মোট <b>%s</b>টা ভিডিও — আগেরগুলো আগে</p>" % total
        + '<div class="grid" id="grid">'
        + "".join(_hub_card(i, eager=(n < 8))
             for n, i in enumerate(first)) + "</div>"
        + _hub_ad_html(ads, 1)
        + ('<button class="more" id="more">আরো ভিডিও দেখুন</button>'
           if total > 24 else "")
        + _hub_load_more_script("grid", q=q))
    return _hub_page("ভিডিও", body, footer=True), 200


def _hub_api_videos():
    try:
        page = max(0, int(request.args.get("page") or 0))
    except ValueError:
        page = 0
    q = (request.args.get("q") or "").strip().lower()
    exclude = (request.args.get("exclude") or "").strip()
    items = _hub_items()
    if exclude:
        items = [i for i in items if i["key"] != exclude]
    if q:
        items = [i for i in items if q in i["title"].lower()]
    start = page * 24
    chunk = items[start:start + 24]
    return jsonify({
        "total": len(items),
        "has_more": start + 24 < len(items),
        "videos": [{"key": i["key"], "title": i["title"],
                    "views": i["views"],
                    "duration": i.get("duration"),
                    "has_thumb": bool(i.get("thumb_file_id")),
                    "has_stream": bool(i.get("file_id") or i.get("url"))}
                   for i in chunk],
    })


def _hub_find(key):
    for item in _hub_items(include_hidden=True, include_short=True):
        if item["key"] == key:
            return item
    return None


def _hub_watch(key):
    item = _hub_find(_urlparse.unquote(key))
    if (not item or item["hidden"]
            or (item.get("file_size") or 0) > _HUB_MAX_BYTES
            or item["key"] in _hub_oversize_keys):
        return _hub_page("পাওয়া যায়নি", "<p>ভিডিওটা পাওয়া যায়নি।</p>"), 404
    ads = _hub_ads()
    if item["url"]:
        src = html.escape(item["url"], quote=True)
    else:
        src = "/hub/stream/" + _urlparse.quote(item["key"], safe="")
    related_all = [i for i in _hub_items()
                   if i["key"] != item["key"]]
    related = related_all[:24]
    poster = ""
    if item.get("thumb_file_id"):
        poster = ' poster="/hub/thumb/%s"' % _urlparse.quote(
            item["key"], safe="")
    # 5-second labelled ad gate, sized like the player; clicking
    # the ad is optional, never required. The banner script is
    # emitted once on this page (below-the-title slot is a link).
    player = (
        '<div class="gate" id="adgate">'
        '<div class="adlabel">বিজ্ঞাপন</div>'
        '<div class="adstage">' + _HUB_BANNER_HTML + '</div>'
        '<p><span id="adcount">5</span> সেকেন্ড পর '
          'Skip করা যাবে</p>'
        '<button id="adskip" disabled>Skip ▶</button></div>'
        '<video id="player" controls playsinline '
          'preload="metadata" src="%s"%s '
          'style="display:none"></video>' % (src, poster)
        + '<div class="playfail" id="playfail" style="display:none">'
          '<p>ভিডিওটা পাওয়া যায়নি।</p>'
          '<p><a href="/hub">ওয়েবসাইটে ফিরুন ▶</a></p></div>'
        + """<script>(function(){var n=5;
var c=document.getElementById('adcount');
var b=document.getElementById('adskip');
var v=document.getElementById('player');
var fail=document.getElementById('playfail');
var failed=false;
function showFail(){if(failed)return;failed=true;
var g=document.getElementById('adgate');if(g)g.remove();
v.style.display='none';fail.style.display='';}
v.addEventListener('error',showFail,true);
var t=setInterval(function(){n--;if(c)c.textContent=Math.max(n,0);
if(n<=0){clearInterval(t);b.disabled=false;
b.textContent='Skip \u25b6 \u09ad\u09bf\u09a1\u09bf\u0993 \u09a6\u09c7\u0996\u09c1\u09a8';}},1000);
b.onclick=function(){document.getElementById('adgate').remove();
if(failed||v.error){showFail();return;}
v.style.display='';if(v.readyState===0){try{v.load();}catch(e){}}
var pr=v.play();if(pr&&pr.catch)pr.catch(function(){});
setTimeout(function(){if(v.readyState<2&&v.networkState===3)
showFail();},12000);};})();</script>""")
    body = (
        player
        + "<h2>%s</h2><p class=\"meta\">👁 %s</p>"
        % (html.escape(item["title"]), item["views"])
        + _hub_ad_html(ads, 1)
        + "<h3>আরো ভিডিও</h3><div class=\"grid\" id=\"related-grid\">"
        + "".join(_hub_card(i, eager=(n < 4))
             for n, i in enumerate(related)) + "</div>"
        + ('<button class="more" id="more">আরো ভিডিও দেখুন</button>'
           if len(related_all) > 24 else "")
        + _hub_load_more_script("related-grid",
                                exclude=item["key"]))
    return _hub_page(item["title"], body, footer=True), 200


def _hub_telegram_file_info(file_id):
    """(file_path, file_size) via getFile, cached 1 hour.

    Concurrent cover requests for one file share a single
    getFile call (per-file lock). A getFile refusal (file too
    big for the Bot API / unavailable) is cached as ("", size)
    so oversize videos are not re-checked on every view;
    transient network errors are not cached."""
    now = time.time()
    with _hub_file_path_lock:
        cached = _hub_file_info_cache.get(file_id)
        if cached and now - cached[2] < 3600:
            return cached[0], cached[1]
        lock = _hub_file_locks.setdefault(file_id, threading.Lock())
    with lock:
        now = time.time()
        with _hub_file_path_lock:
            cached = _hub_file_info_cache.get(file_id)
            if cached and now - cached[2] < 3600:
                return cached[0], cached[1]
        url = ("https://api.telegram.org/bot" + BOT_TOKEN
               + "/getFile?file_id="
               + _urlparse.quote(file_id, safe=""))
        with urllib.request.urlopen(url, timeout=15) as resp:
            data = json.loads(resp.read().decode())
        result = data.get("result") or {}
        path = result.get("file_path") or ""
        size = result.get("file_size")
        if not data.get("ok") or not path:
            size = size or (_HUB_MAX_BYTES + 1)
            with _hub_file_path_lock:
                _hub_file_info_cache[file_id] = ("", size, now)
                _hub_oversize_file_ids.add(file_id)
            return "", size
        with _hub_file_path_lock:
            _hub_file_info_cache[file_id] = (path, size, now)
        return path, size


def _hub_telegram_file_path(file_id):
    path, _size = _hub_telegram_file_info(file_id)
    if not path:
        raise RuntimeError("getFile failed")
    return path


def _hub_thumb(key):
    item = _hub_find(_urlparse.unquote(key))
    if (not item or item["hidden"]
            or (item.get("file_size") or 0) > _HUB_MAX_BYTES
            or item["key"] in _hub_oversize_keys
            or not item.get("thumb_file_id") or not BOT_TOKEN):
        return "not found", 404
    return _hub_proxy_file(item["thumb_file_id"], "image/jpeg",
                           cache_control="public, max-age=86400",
                           timeout=20)


def _hub_proxy_file(file_id, default_type, force_type=False,
                    error_status=404, error_text="not found",
                    max_bytes=None, on_oversize=None,
                    cache_control="private, max-age=3600",
                    timeout=60):
    etag = '"%s"' % _hashlib.sha256(
        file_id.encode()).hexdigest()[:24]
    if (not request.headers.get("Range")
            and request.headers.get("If-None-Match") == etag):
        resp = Response(b"", status=304)
        resp.headers["ETag"] = etag
        resp.headers["Cache-Control"] = cache_control
        return resp
    try:
        path, size = _hub_telegram_file_info(file_id)
    except Exception as exc:
        logger.warning("hub proxy getFile failed: %s", exc)
        return error_text, error_status
    if max_bytes and (not path or (size or 0) > max_bytes):
        if on_oversize:
            try:
                on_oversize(size)
            except Exception:
                pass
        return "", 410
    if not path:
        return error_text, error_status
    upstream_url = ("https://api.telegram.org/file/bot" + BOT_TOKEN
                    + "/" + path)
    headers = {}
    range_header = request.headers.get("Range")
    if range_header:
        headers["Range"] = range_header
    method = "HEAD" if request.method == "HEAD" else "GET"
    req = urllib.request.Request(upstream_url, headers=headers,
                                 method=method)
    try:
        upstream = urllib.request.urlopen(req, timeout=timeout)
    except Exception as exc:
        logger.warning("hub proxy upstream failed: %s", exc)
        return error_text, 502
    status = getattr(upstream, "status", 200) or 200

    def generate():
        try:
            while True:
                chunk = upstream.read(262144)
                if not chunk:
                    break
                yield chunk
        finally:
            try:
                upstream.close()
            except Exception:
                pass

    body = b"" if method == "HEAD" else generate()
    resp = Response(body, status=status)
    for name in ("Content-Length", "Content-Range"):
        value = upstream.headers.get(name)
        if value:
            resp.headers[name] = value
    ctype = upstream.headers.get("Content-Type") or ""
    if force_type or not ctype or ctype == "application/octet-stream":
        ctype = default_type
    resp.headers["Content-Type"] = ctype
    resp.headers["Accept-Ranges"] = "bytes"
    resp.headers["Cache-Control"] = cache_control
    resp.headers["ETag"] = etag
    if method == "HEAD":
        try:
            upstream.close()
        except Exception:
            pass
    return resp


def _hub_stream(key):
    item = _hub_find(_urlparse.unquote(key))
    if not item or item["hidden"] or not item["file_id"] or not BOT_TOKEN:
        return "not found", 404
    if (item.get("file_size") or 0) > _HUB_MAX_BYTES:
        _hub_mark_oversize(item, item.get("file_size"))
        return "", 410
    return _hub_proxy_file(
        item["file_id"], "video/mp4", force_type=True,
        error_status=410, error_text="",
        max_bytes=_HUB_MAX_BYTES,
        on_oversize=lambda size: _hub_mark_oversize(item, size))


def _hub_admin_cookie_value():
    key = os.environ.get("WEBSITE_ADMIN_KEY", "")
    if not key:
        return ""
    return _hmac.new(key.encode(), b"bd-viral-hub-admin",
                     _hashlib.sha256).hexdigest()


def _hub_is_admin():
    expected = _hub_admin_cookie_value()
    if not expected:
        return False
    return _hmac.compare_digest(
        request.cookies.get("hub_admin", ""), expected)


def _hub_admin():
    if not os.environ.get("WEBSITE_ADMIN_KEY"):
        body = ("<h2>Admin Panel</h2><p>Admin এখনো চালু হয়নি। "
                "Railway-তে <b>WEBSITE_ADMIN_KEY</b> নামে নিজের গোপন "
                "চাবি বসালে admin panel চালু হবে। চাবিটা কারো সাথে "
                "শেয়ার কোরো না।</p>")
        return _hub_page("Admin", body), 200
    if request.method == "POST" and request.form.get("action") == "login":
        key = os.environ.get("WEBSITE_ADMIN_KEY", "")
        if _hmac.compare_digest(request.form.get("key", ""), key):
            resp = Response("", status=302)
            resp.headers["Location"] = "/hub/admin"
            resp.set_cookie("hub_admin", _hub_admin_cookie_value(),
                            httponly=True, samesite="Lax",
                            max_age=7 * 24 * 3600)
            return resp
        return _hub_page("Admin", "<p>ভুল চাবি।</p>"), 403
    if not _hub_is_admin():
        body = ('<form class="box" method="post">'
                '<input type="hidden" name="action" value="login">'
                '<label>Admin গোপন চাবি</label>'
                '<input type="password" name="key" required>'
                '<button>ঢুকুন</button></form>')
        return _hub_page("Admin", body), 200
    if request.method == "POST":
        action = request.form.get("action", "")
        try:
            _hub_tables()
            if action == "community":
                link = (request.form.get("community_link")
                        or "").strip()[:500]
                if link and not (
                        link.startswith(
                            ("https://", "http://", "tg://"))
                        and " " not in link):
                    link = ""
                _hub_setting_set("community_link", link)
            elif action == "add":
                _local_execute(
                    "INSERT INTO hub_videos (title, url, file_id, added_at) "
                    "VALUES (?, ?, ?, ?)",
                    ((request.form.get("title") or "ভিডিও")[:200],
                     (request.form.get("url") or "").strip(),
                     (request.form.get("file_id") or "").strip(),
                     datetime.now().isoformat(timespec="seconds")))
            elif action in ("edit", "hide", "show", "delete"):
                key = request.form.get("key", "")
                item = _hub_find(key)
                if item and item["hub_id"] is not None:
                    if action == "delete":
                        _local_execute(
                            "DELETE FROM hub_videos WHERE id=?",
                            (item["hub_id"],))
                    elif action == "edit":
                        _local_execute(
                            "UPDATE hub_videos SET title=? WHERE id=?",
                            ((request.form.get("title") or "")[:200],
                             item["hub_id"]))
                    else:
                        _local_execute(
                            "UPDATE hub_videos SET hidden=? WHERE id=?",
                            (1 if action == "hide" else 0, item["hub_id"]))
                elif item:
                    # Bot video: website-only override, bot data untouched.
                    title = ((request.form.get("title") or "")[:200]
                             if action == "edit" else None)
                    hidden = 1 if action in ("hide", "delete") else 0
                    _local_execute(
                        "INSERT INTO hub_overrides (vkey, title, hidden) "
                        "VALUES (?, ?, ?) ON CONFLICT(vkey) DO UPDATE SET "
                        "title=COALESCE(excluded.title, hub_overrides.title), "
                        "hidden=excluded.hidden",
                        (key, title, hidden))
        except Exception as exc:
            logger.warning("hub admin action failed: %s", exc)
        _hub_items_invalidate()
        resp = Response("", status=302)
        resp.headers["Location"] = "/hub/admin"
        return resp
    items = _hub_items(include_hidden=True, include_short=True)[:100]
    rows = []
    for item in items:
        key = html.escape(item["key"], quote=True)
        rows.append(
            '<form class="box" method="post">'
            '<input type="hidden" name="key" value="%s">'
            '<div class="row"><input name="title" value="%s" style="flex:1">'
            '<button name="action" value="edit">নাম বদলান</button>'
            '<button name="action" value="%s">%s</button>'
            '<button name="action" value="delete">ওয়েবসাইট থেকে সরান</button>'
            '</div><small>%s</small></form>'
            % (key, html.escape(item["title"], quote=True),
               "show" if item["hidden"] else "hide",
               "দেখান" if item["hidden"] else "লুকান",
               "লুকানো আছে" if item["hidden"] else "দেখা যাচ্ছে"))
    body = (
        "<h2>Admin Panel</h2>"
        "<p><small>ওয়েবসাইটের নিজের এডিট/লুকানো restart হলে হারাতে "
        "পারে। বটের ভিডিও/user এখান থেকে মুছবে না।</small></p>"
        '<form class="box" method="post">'
        '<input type="hidden" name="action" value="add">'
        '<input name="title" placeholder="ভিডিওর নাম" required>'
        '<input name="url" placeholder="সরাসরি ভিডিও লিংক (থাকলে)">'
        '<input name="file_id" placeholder="Telegram file_id (থাকলে)">'
        '<button>ওয়েবসাইটে ভিডিও যোগ করুন</button></form>'
        '<form class="box" method="post">'
        '<input type="hidden" name="action" value="community">'
        '<label>Community বাটনের লিংক</label>'
        '<input name="community_link" '
        'placeholder="https://t.me/..." value="%s">'
        '<button>Community লিংক সেভ করুন</button>'
        '<small>লিংক বসালে ওয়েবসাইটের নিচে Community বাটন '
        'দেখাবে; খালি রেখে সেভ করলে বাটন লুকিয়ে যাবে। '
        'এই সেটিং ওয়েবসাইটের লোকাল জায়গায় থাকে, restart/'
        'redeploy হলে হারাতে পারে — তখন আবার বসাতে হবে।</small>'
        '</form>'
        % html.escape(_hub_community_link(), quote=True)
        + "<h3>সবশেষ ১০০টা ভিডিও</h3>" + "".join(rows))
    return _hub_page("Admin", body), 200



# ---------------- Health server (Render free) ----------------

def start_health_server():
    port = int(os.environ.get("PORT", "10000"))
    app = Flask(__name__)

    @app.route("/", methods=["GET"])
    def health():
        return f"{BOT_NAME} is running", 200

    @app.route("/hub", methods=["GET"])
    def hub_home():
        return _hub_home()

    @app.route("/hub/api/videos", methods=["GET"])
    def hub_api_videos():
        return _hub_api_videos()

    @app.route("/hub/watch/<path:key>", methods=["GET"])
    def hub_watch(key):
        return _hub_watch(key)

    @app.route("/hub/thumb/<path:key>", methods=["GET", "HEAD"])
    def hub_thumb(key):
        return _hub_thumb(key)

    @app.route("/hub/stream/<path:key>", methods=["GET", "HEAD"])
    def hub_stream(key):
        return _hub_stream(key)

    @app.route("/hub/admin", methods=["GET", "POST"])
    def hub_admin():
        return _hub_admin()

    @app.route("/play/<token>", methods=["GET"])
    def play(token):
        # ▶️ প্লে করুন (WebApp) চাপলে এই পেজ খোলে: প্রথমবার
        # ভিডিও সেশন শুরু হয়, তারপর অ্যাডে redirect। ভুল/
        # মেয়াদ-শেষ টোকেনে 404, কোনো সেশন শুরু হয় না।
        return handle_play_token(token)

    thread = threading.Thread(
        target=lambda: app.run(host="0.0.0.0", port=port, use_reloader=False, threaded=True),
        daemon=True,
    )
    thread.start()
    logger.info("Health server cholche, port: %s", port)


# ---------------- Handlers ----------------

_bg_reply_tasks = set()
_recent_starts = {}

def _spawn(coro):
    """জবাব পেছনে পাঠাও — handler সাথে সাথে ফেরে, পরের
    কমান্ড লাইনে আটকায় না। Task-এর exception এখানেই ধরা হয়,
    না হলে "Task exception was never retrieved" লগে আসে।"""
    task = asyncio.ensure_future(coro)
    _bg_reply_tasks.add(task)

    def _done(done_task):
        _bg_reply_tasks.discard(done_task)
        if done_task.cancelled():
            return
        exc = done_task.exception()
        if exc is not None and not _is_blocked_error(exc):
            logger.warning("background task failed: %s", exc)

    task.add_done_callback(_done)
    return task

# Round3: download-এর জন্যও একটাই worker queue — আগে
# প্রতি লিংকে task হয়ে _download_lock-এ অপেক্ষা করত।
_download_queue = None
_download_worker_started = False


def _enqueue_download(update, context, url):
    global _download_queue, _download_worker_started
    if _download_queue is None:
        _download_queue = asyncio.Queue()
    _download_queue.put_nowait((update, context, url))
    if not _download_worker_started:
        _download_worker_started = True
        _spawn(_download_worker())


async def _download_worker():
    while True:
        update, context, url = await _download_queue.get()
        try:
            await download_and_send_video(update, context, url)
        except Exception as exc:
            logger.warning("download failed: %s", exc)
        finally:
            _download_queue.task_done()


async def _reply_quiet(message, text, reply_markup=None, parse_mode=None, _attempt=0):
    for attempt in range(_attempt, 3):
        try:
            async with _get_reply_send_semaphore():
                await message.reply_text(
                    text, reply_markup=reply_markup, parse_mode=parse_mode)
            return
        except Exception as exc:
            if _is_blocked_error(exc):
                chat_id = getattr(message, "chat_id", 0) or 0
                if chat_id > 0:
                    queue_mark_blocked([chat_id])
                return
            wait = getattr(exc, "retry_after", None)
            if wait is not None and attempt < 2:
                # Round8: flood-wait-এ worker আটকে রাখলে পেছনের
                # 300 জবাব জমে যায়। Worker ছেড়ে দাও, সময় হলে
                # আবার queue-তে ঢুকবে।
                async def _later(_a=attempt + 1, _w=float(wait)):
                    await asyncio.sleep(min(_w + 0.5, 30))
                    _spawn_interactive(_reply_quiet(
                        message, text, reply_markup, parse_mode,
                        _attempt=_a))
                _spawn(_later())
                return
            if (_is_network_error(exc)
                    or "pool" in type(exc).__name__.lower()
                    or "pool" in str(exc).lower()) and attempt < 2:
                await asyncio.sleep(0.5 * (attempt + 1))
                continue
            logger.warning("reply failed: %s", exc)
            return

# Round3: interactive জবাবের জন্য বাঁধা worker queue।
# আগে প্রতি tap-এ আলাদা task হতো — ১৮৬টা pending reply
# task event loop-এ জমে যেত। এখন ১২টা worker queue থেকে
# কাজ নেয়; task সংখ্যা সবসময় বাঁধা, জবাবের ক্রমও থাকে।
_interactive_queue = None
_interactive_workers_started = False
INTERACTIVE_WORKERS = 24  # round8: 12-তে 300 জবাব জমত
_interactive_seq = 0
_HIGH_PRIORITY = ("panel", "admin", "gate", "range", "page-edit")


def _ensure_interactive_workers():
    global _interactive_queue, _interactive_workers_started
    if _interactive_queue is None:
        _interactive_queue = asyncio.PriorityQueue()
    if _interactive_workers_started:
        return
    _interactive_workers_started = True
    for _ in range(INTERACTIVE_WORKERS):
        _spawn(_interactive_worker())


async def _interactive_worker():
    global _interactive_pending
    while True:
        _prio, _seq, coro, name = await _interactive_queue.get()
        _t0 = time.time()
        try:
            await coro
        except Exception as exc:
            if not _is_blocked_error(exc):
                logger.warning("interactive %s failed: %s", name, exc)
        finally:
            _interactive_pending -= 1
            _dt = time.time() - _t0
            if _dt > 2:
                logger.warning(
                    "slow reply %s: %.1fs pending=%s active=%s",
                    name, _dt, _interactive_pending,
                    _interactive_active)
            _interactive_queue.task_done()


def _spawn_interactive(coro, name="interactive"):
    """বাটন/কমান্ডের জবাব queue-তে রাখো: pending হিসেবে
    গণনা হয়, তাই ডিলিট/broadcast/অ্যালবাম সরে দাঁড়িয়ে
    এটাকে আগে যেতে দেয়।"""
    global _interactive_pending, _interactive_seq
    _ensure_interactive_workers()
    _interactive_pending += 1
    _interactive_seq += 1
    # panel/admin/gate/range আগে, সাধারণ জবাব পরে।
    prio = 0 if name.startswith(_HIGH_PRIORITY) else 1
    _interactive_queue.put_nowait((prio, _interactive_seq, coro, name))


def _reply_bg(message, text, reply_markup=None, parse_mode=None):
    """জবাব পেছনে পাঠাও — handler সাথে সাথে ফেরে, priority সহ।"""
    _spawn_interactive(_reply_quiet(message, text, reply_markup, parse_mode))

async def _confirm_and_delete_upload(bot, chat_id, message_ids, text,
                                     reply_markup=None):
    """Upload confirmation পাঠিয়ে অ্যাডমিনের পাঠানো ভিডিও
    মেসেজগুলো চ্যাট history থেকে মুছে দাও। Round3: প্রতি
    ভিডিওতে আলাদা confirm+delete নয় — পুরো batch-এ একটা
    summary message + একটা bulk delete, তাই save আটকায় না।
    ভিডিওগুলো বটের লিস্টে জমা থাকবেই।"""
    if text:
        sent = False
        for attempt in range(3):
            try:
                await bot.send_message(
                    chat_id=chat_id, text=text, reply_markup=reply_markup)
                sent = True
                break
            except Exception as exc:
                logger.warning(
                    "upload confirm send failed attempt=%s chat=%s: %s",
                    attempt + 1, chat_id, exc)
                await asyncio.sleep(1 + attempt)
        logger.info(
            "upload confirm %s: chat=%s messages=%s",
            "sent" if sent else "FAILED", chat_id, len(message_ids))
    ids = [int(m) for m in dict.fromkeys(message_ids) if m]
    if not ids:
        return []
    failed = await _delete_upload_originals(bot, chat_id, ids)
    # সফলগুলোর safety-net হিসাব সরাও; ব্যর্থগুলো pending_deletes-এ
    # থেকে যাবে, sweeper পরে আবার মুছবে (restart হলেও)।
    done = [m for m in ids if m not in set(failed)]
    if done:
        queue_forget_pending_deletes(chat_id, done)
    if failed:
        queue_pending_deletes(chat_id, failed, time.time() + 60)
    logger.info(
        "upload cleanup: chat=%s deleted=%s failed=%s",
        chat_id, len(done), len(failed))
    return failed


async def _delete_upload_originals(bot, chat_id, ids):
    """Original মেসেজ মুছো: ≤100 chunk, retry_after মানা, bulk
    ব্যর্থ হলে অর্ধেক করে ভাগ (একটা খারাপ id পুরো chunk আটকাবে
    না), শেষে একটা একটা। ব্যর্থ id ফেরত দাও — চুপচাপ বাদ নয়।"""
    failed = []

    async def _one(mid):
        for attempt in range(3):
            try:
                await bot.delete_message(chat_id=chat_id, message_id=mid)
                return True
            except Exception as exc:
                if "not found" in str(exc).lower() or \
                        "message to delete not found" in str(exc).lower():
                    return True  # আগেই মোছা — কাজ শেষ
                wait = getattr(exc, "retry_after", None)
                if attempt < 2:
                    await asyncio.sleep(
                        min(float(wait) + 0.5, 30) if wait else 1 + attempt)
                else:
                    logger.warning(
                        "upload delete failed chat=%s msg=%s: %s",
                        chat_id, mid, exc)
        return False

    async def _chunk(chunk):
        if len(chunk) == 1:
            if not await _one(chunk[0]):
                failed.append(chunk[0])
            return
        delete_many = getattr(bot, "delete_messages", None)
        if delete_many is None:
            for mid in chunk:
                await _chunk([mid])
            return
        for attempt in range(3):
            try:
                await delete_many(chat_id=chat_id, message_ids=chunk)
                return
            except Exception as exc:
                wait = getattr(exc, "retry_after", None)
                if wait is not None and attempt < 2:
                    await asyncio.sleep(min(float(wait) + 0.5, 30))
                    continue
                logger.warning(
                    "upload bulk delete failed chat=%s count=%s: %s",
                    chat_id, len(chunk), exc)
                break
        # Bulk হলো না — অর্ধেক করে, শেষে একটা একটা।
        mid = len(chunk) // 2
        await _chunk(chunk[:mid])
        await _chunk(chunk[mid:])

    for i in range(0, len(ids), 100):
        await _chunk(ids[i:i + 100])
    return failed


async def _send_quiet(bot, chat_id, text, reply_markup=None):
    for attempt in range(3):
        try:
            await bot.send_message(
                chat_id=chat_id, text=text, reply_markup=reply_markup)
            return
        except Exception as exc:
            if _is_blocked_error(exc):
                if chat_id and int(chat_id) > 0:
                    queue_mark_blocked([int(chat_id)])
                return
            wait = getattr(exc, "retry_after", None)
            if wait is not None and attempt < 2:
                await asyncio.sleep(min(float(wait) + 0.5, 30))
                continue
            if _is_network_error(exc) and attempt == 0:
                await asyncio.sleep(1)
                continue
            logger.warning("send failed: %s", exc)
            return

def _background_handler(func):
    """Handler সরাসরি চালাও। Round3: আগে _spawn করে প্রতি
    update-এ আলাদা task হতো (শত শত জমে যেত); এখন
    concurrent_updates(32)-ই সমান্তরাল সীমা — একটা ধীর
    কমান্ড ৩২টার একটা slot নেয়, বাকিরা চলতে থাকে, আর
    upload handler তো শুধু queue-তে job রেখেই ফেরে।"""
    async def _wrap(update, context):
        await func(update, context)
    return _wrap

# Admin stats/users লেখা cache: পেছনের থ্রেড প্রতি ১০ সেকেন্ডে
# নিজে থেকেই হিসাব নতুন করে ভরে রাখে (2026-12-26), তাই
# অ্যাডমিন চাপ দিলেই সরাসরি আপডেট হিসাব আসে, দেরি হয় না,
# আগের হিসাবও দেখায় না। থ্রেড কোনো কারণে থামলে ২০ সেকেন্ড
# পর পুরনোটা দেখিয়ে পেছনে নতুনটা ভরে (stale-while-revalidate)।
_admin_text_cache = {}
_admin_text_refreshing = set()
_admin_text_lock = threading.Lock()
_admin_refresh_started = False
ADMIN_TEXT_REFRESH_SECONDS = 25  # পেছনে ঘন ঘন refresh: প্রথম চাপেই আসল হিসাব
ADMIN_TEXT_FRESH_SECONDS = 30  # এর বেশি পুরনো হলে চাপের সময়ই fresh বানাও

STATS_LOADING_TEXT = (
    "⏳ Stats লোড হচ্ছে — হিসাব তৈরি হলেই আসল সংখ্যা দেখাবে।\n"
    "একটু পরে আবার Stats চাপ দাও।")
USERS_LOADING_TEXT = (
    "⏳ ইউজার তালিকা লোড হচ্ছে — একটু পরে আবার চাপ দাও।")
_ADMIN_BUILDERS = {}
_admin_prime_lock = threading.Lock()


def _admin_builder(key):
    if not _ADMIN_BUILDERS:
        _ADMIN_BUILDERS.update({
            "stats": globals().get("_build_stats_text"),
            "users": globals().get("_build_users_text"),
        })
    return _ADMIN_BUILDERS.get(key)


_admin_build_locks = {k: threading.Lock() for k in ("stats", "users")}


def _build_admin_text_fresh(key, builder):
    """একই key-র build একটাই চলবে; পেছনের refresh এইমাত্র শেষ
    হলে তার ফলই নাও, নাহলে এখনই fresh বানাও (stale নয়)।"""
    with _admin_build_locks[key]:
        with _admin_text_lock:
            hit = _admin_text_cache.get(key)
        if hit and time.time() - hit[0] < 10:
            return hit[1]
        value = builder()
        with _admin_text_lock:
            _admin_text_cache[key] = (time.time(), value)
        return value


def _refresh_admin_text_bg(key):
    """একটা admin text পেছনে নতুন করো; ব্যর্থ হলে আগেরটাই থাকে।"""
    with _admin_text_lock:
        if key in _admin_text_refreshing:
            return
        _admin_text_refreshing.add(key)
    def _run():
        try:
            builder = _admin_builder(key)
            if builder is None:
                return
            _build_admin_text_fresh(key, builder)
        except Exception as exc:
            logger.warning("admin cache %s failed: %s", key, exc)
        finally:
            with _admin_text_lock:
                _admin_text_refreshing.discard(key)
    threading.Thread(target=_run, daemon=True).start()


def _prime_admin_text_cache():
    """Startup-এ stats/users আসল হিসাব দিয়ে ভরো (preload থ্রেডে)।
    ব্যর্থ হলে cache খালি থাকে — loading দেখাবে, ভুল 0 নয়।"""
    with _admin_prime_lock:
        for key in ("stats", "users"):
            builder = _admin_builder(key)
            if builder is None:
                continue
            try:
                value = builder()
            except Exception as exc:
                logger.warning("admin prime %s failed: %s", key, exc)
                continue
            with _admin_text_lock:
                _admin_text_cache[key] = (time.time(), value)


def _admin_text_refresh_loop():
    """Stats/Users পেছনে আপডেট রাখো। Preload prime শেষ হওয়ার
    আগে duplicate query নয়; cache না থাকলে ৩০০ সেকেন্ড বসে না
    থেকে ১০ সেকেন্ড পর আবার চেষ্টা — zero/loading আটকে থাকে না।"""
    _preload_done.wait(timeout=180)
    while True:
        missing = False
        for key in ("stats", "users"):
            with _admin_text_lock:
                hit = _admin_text_cache.get(key)
            if hit and time.time() - hit[0] < ADMIN_TEXT_REFRESH_SECONDS:
                continue
            builder = _admin_builder(key)
            if builder is None:
                continue
            _t0 = time.time()
            try:
                _build_admin_text_fresh(key, builder)
            except Exception as exc:
                missing = True
                logger.warning(
                    "admin auto-refresh %s failed: %s", key, exc)
            if time.time() - _t0 > 2:
                logger.warning(
                    "periodic slow: admin-refresh %s %.1fs",
                    key, time.time() - _t0)
            time.sleep(2)
        for fn_name in ("_rebuild_panel_cache",
                        "_rebuild_admin_screens"):
            fn = globals().get(fn_name)
            if fn is not None:
                try:
                    fn()
                except Exception as exc:
                    logger.warning("admin auto-refresh %s failed: %s",
                                   fn_name, exc)
        with _admin_text_lock:
            stamps = [_admin_text_cache[k][0]
                      for k in ("stats", "users")
                      if k in _admin_text_cache]
        if missing or len(stamps) < 2:
            time.sleep(10)
        else:
            wait = ADMIN_TEXT_REFRESH_SECONDS - (time.time() - min(stamps))
            time.sleep(max(5, min(ADMIN_TEXT_REFRESH_SECONDS, wait)))


def _start_admin_text_refresh():
    global _admin_refresh_started
    with _admin_text_lock:
        if _admin_refresh_started:
            return
        _admin_refresh_started = True
    threading.Thread(
        target=_admin_text_refresh_loop, daemon=True,
        name="admin-text-refresh",
    ).start()
    logger.info("admin stats/users auto-refresh cholche (proti %ss)",
                ADMIN_TEXT_REFRESH_SECONDS)


def _cached_admin_text(key, builder, ttl=ADMIN_TEXT_FRESH_SECONDS):
    """তাজা (<=30s) হলে cache, পুরনো হলে এখনই fresh বানিয়ে দাও।
    আগের হিসাব দেখিয়ে পেছনে refresh (stale) আর নয়। থ্রেডে চলে,
    হিসাব memory cache + একটাই হালকা query বলে ১ সেকেন্ডের মধ্যে।"""
    with _admin_text_lock:
        hit = _admin_text_cache.get(key)
    if hit and time.time() - hit[0] <= ttl:
        return hit[1]
    try:
        return _build_admin_text_fresh(key, builder)
    except Exception as exc:
        logger.warning("admin cache %s not ready: %s", key, exc)
        if hit:
            return hit[1]  # DB ব্যর্থ হলে শেষ জানা হিসাবই
        return (STATS_LOADING_TEXT if key == "stats"
                else USERS_LOADING_TEXT)


_admin_drop_last = 0.0


def _drop_admin_text_cache():
    """আগের হিসাব ফেলো না — stale চিহ্ন দিয়ে পেছনে নতুনটা ভরো।
    টানা আপলোডে প্রতি বার DB query নয়: ৩০ সেকেন্ডে একবার refresh।"""
    global _admin_drop_last
    with _admin_text_lock:
        for key, (_ts, value) in list(_admin_text_cache.items()):
            _admin_text_cache[key] = (0.0, value)
    now = time.time()
    if now - _admin_drop_last < 5:
        return
    _admin_drop_last = now
    for key in ("stats", "users"):
        _refresh_admin_text_bg(key)


def _admin_text_cached_only(key):
    """Stats সবসময় fresh (সব হিসাব live) — cache-এর লেখা
    নয়, None ফিরিয়ে thread-এ নতুন বানাও। Users-ও মোট
    হিসাব বদলালে fresh। বাকি শুধু তাজা cache-ই সাথে সাথে।"""
    if key == "stats":
        return None
    with _admin_text_lock:
        hit = _admin_text_cache.get(key)
    if hit and time.time() - hit[0] <= ADMIN_TEXT_FRESH_SECONDS:
        if key == "users":
            live = _live_user_count() if "_live_user_count" in globals() else None
            m = re.search(r"মোট ইউজার: (\d+)", hit[1])
            if live is not None and m and int(m.group(1)) != live:
                return None
        return hit[1]
    return None


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    track_user(update.effective_user)
    context.user_data.clear()
    uid = update.effective_user.id
    now = time.time()
    # একই ইউজার পরপর /start চাপলে একটাই জবাব যাবে।
    if now - _recent_starts.get(uid, 0) < 2:
        return
    _recent_starts[uid] = now
    if len(_recent_starts) > 5000:
        _recent_starts.clear()
        _recent_starts[uid] = now
    _spawn_interactive(_reply_quiet(update.message, welcome_text(), main_menu(uid)))


async def menu_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    _spawn_interactive(_reply_quiet(
        update.message, welcome_text(),
        main_menu(update.effective_user.id)))


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # গ্রুপে বট শুধু অ্যাডমিনের ভিডিও অটো-আপলোড করে — গ্রুপের
    # লেখা মেসেজে কোনো জবাব দেয় না (প্রাইভেট চ্যাট আগের মতোই)।
    if update.message is None or (
        update.message.chat and update.message.chat.type != "private"
    ):
        return
    track_user(update.effective_user)
    text = (update.message.text or "").strip()
    user_id = update.effective_user.id

    # অ্যাডমিন প্যানেল থেকে কিছু লিখতে বলা হয়ে থাকলে (অ্যাড লিংক /
    # ভিডিওর নতুন নাম / broadcast লেখা) সেটা আগে নাও। মেনু বাটন
    # চাপলে বা "বাতিল" লিখলে অপেক্ষা বাতিল হয়ে যায়।
    awaiting = context.user_data.get("awaiting")
    menu_buttons = (
        "📥 ভিডিও ডাউনলোড",
        "🎬 ভিডিও দেখুন",
        "🎬 ভিডিও",  # পুরনো কিবোর্ডের জন্য
        "📢 অফিসিয়াল Channel",
        "🌐 Website",
        "⚙️ অ্যাডমিন প্যানেল",
    )
    if awaiting and is_admin(user_id) and text not in menu_buttons:
        context.user_data.pop("awaiting", None)
        if text == "বাতিল":
            _reply_bg(update.message,
                "↩️ বাতিল করা হয়েছে।", reply_markup=main_menu(user_id)
            )
            return
        if awaiting == "ad_link":
            if text.startswith("http://") or text.startswith("https://"):
                _link_id, total = await asyncio.to_thread(add_ad_link, text)
                _reply_bg(update.message,
                    "✅ অ্যাড লিংক যোগ হয়েছে!\n\n"
                    f"🔗 {text}\n\n"
                    f"এখন মোট {total}টা অ্যাড লিংক আছে — ভিডিও চালু করার "
                    "আগে ঘুরিয়ে ঘুরিয়ে একটা করে দেখাবে।\n"
                    "আরো লিংক যোগ করতে ⚙️ অ্যাডমিন প্যানেল → "
                    "🔗 অ্যাড লিংক ম্যানেজ → ➕ নতুন লিংক যোগ করুন।",
                    reply_markup=main_menu(user_id),
                )
            else:
                context.user_data["awaiting"] = "ad_link"
                _reply_bg(update.message,
                    "❌ এটা ঠিক লিংক মনে হচ্ছে না — লিংকটা https:// দিয়ে "
                    "শুরু হতে হবে। আবার পাঠাও, অথবা বাতিল লিখো।"
                )
            return
        if awaiting == "channel_link":
            link = text.strip()
            if link.startswith("https://t.me/") or link.startswith("http://t.me/"):
                await asyncio.to_thread(set_setting, "official_channel_link", link)
                _reply_bg(update.message,
                    f"✅ অফিসিয়াল Channel বদল হয়েছে!\n\n📢 {link}",
                    reply_markup=main_menu(user_id),
                )
            else:
                context.user_data["awaiting"] = "channel_link"
                _reply_bg(update.message,
                    "❌ এটা ঠিক channel লিংক মনে হচ্ছে না — https://t.me/ "
                    "দিয়ে শুরু হতে হবে। আবার পাঠাও, অথবা বাতিল লিখো।"
                )
            return
        if awaiting.startswith("edit_title:"):
            try:
                video_id = int(awaiting.split(":", 1)[1])
            except ValueError:
                video_id = 0
            if await asyncio.to_thread(get_video, video_id) is None:
                _reply_bg(update.message,
                    "❌ এই ভিডিওটা আর নেই।", reply_markup=main_menu(user_id)
                )
                return
            new_title = text[:200]
            await asyncio.to_thread(update_video_title, video_id, new_title)
            _reply_bg(update.message,
                f"✅ নাম বদল হয়েছে!\n\n🎬 #{video_id} — {new_title}",
                reply_markup=main_menu(user_id),
            )
            return
        if awaiting in (
            "auto_remove_minutes", "ad_delay_seconds", "video_batch_size"
        ):
            digits = "".join(ch for ch in text if ch.isdigit())
            if not digits:
                context.user_data["awaiting"] = awaiting
                _reply_bg(update.message,
                    "❌ শুধু সংখ্যা লিখে পাঠাও (যেমন: 5), অথবা বাতিল লিখো।"
                )
                return
            value = int(digits)
            if awaiting == "auto_remove_minutes":
                value = max(1, min(60, value))
                await asyncio.to_thread(set_setting, "auto_remove_seconds", str(value * 60))
                _reply_bg(update.message,
                    f"✅ অটো-ডিলিট সময় এখন {value} মিনিট।",
                    reply_markup=main_menu(user_id),
                )
            elif awaiting == "video_batch_size":
                value = max(10, min(100, value))
                await asyncio.to_thread(set_setting, "video_batch_size", str(value))
                _reply_bg(update.message,
                    f"✅ এখন New/Old এক চাপে {value}টা করে ভিডিও আসবে।",
                    reply_markup=main_menu(user_id),
                )
            else:
                value = max(0, min(60, value))
                await asyncio.to_thread(set_setting, "ad_delay_seconds", str(value))
                _reply_bg(update.message,
                    f"✅ অ্যাডের পর ভিডিও এখন {value} সেকেন্ডে আসবে।",
                    reply_markup=main_menu(user_id),
                )
            return
        if awaiting == "add_admin_id":
            if not is_main_admin(user_id):
                _reply_bg(update.message,
                    "❌ শুধু মূল অ্যাডমিন নতুন অ্যাডমিন যোগ করতে পারবে।",
                    reply_markup=main_menu(user_id),
                )
                return
            digits = text.strip().replace(" ", "")
            ok, msg = await asyncio.to_thread(add_extra_admin, digits)
            if not ok and "numeric" in msg:
                context.user_data["awaiting"] = "add_admin_id"
                _reply_bg(update.message,
                    msg + "\nআবার ID লিখে পাঠাও, অথবা বাতিল লিখো।"
                )
                return
            text2, markup = await asyncio.to_thread(admins_text_markup)
            _reply_bg(update.message,
                msg + "\n\n" + text2, reply_markup=markup
            )
            return
        if awaiting == "broadcast":
            _uc = (_cached_user_count if _cached_user_count is not None
                   else await asyncio.to_thread(get_user_count))
            if _uc == 0:
                _reply_bg(update.message,
                    "❌ এখনো কোনো ইউজার নেই — কেউ বট ব্যবহার করেনি।",
                    reply_markup=main_menu(user_id),
                )
                return
            _reply_bg(update.message,
                "📣 Broadcast শুরু হয়েছে, পেছনে পাঠানো হচ্ছে। "
                "শেষ হলে জানিয়ে দেব, বট ব্যবহার করতে পারো।",
                reply_markup=main_menu(user_id),
            )

            async def _bg_broadcast():
                sent, failed = await do_broadcast(context.bot, text)
                try:
                    await context.bot.send_message(
                        chat_id=user_id,
                        text=f"📣 Broadcast শেষ।\n\n✅ পাঠানো হয়েছে: {sent} জনকে\n❌ যায়নি: {failed} জনকে",
                    )
                except Exception:
                    pass

            asyncio.create_task(_bg_broadcast())
            return

    if text in menu_buttons:
        context.user_data.pop("awaiting", None)
    if text == "📥 ভিডিও ডাউনলোড":
        await menu_video(update, context)
        return
    if text in ("🎬 ভিডিও দেখুন", "🎬 ভিডিও"):
        _spawn_interactive(show_video_play_prompt(update.message.reply_text), "range-prompt")
        return
    if text == "📢 অফিসিয়াল Channel":
        _reply_bg(update.message,
            "📢 আমাদের অফিসিয়াল channel-এ join করে রাখো — বটে কোনো "
            "সমস্যা হলে নতুন লিংক সবার আগে এখানেই দেওয়া হবে।",
            reply_markup=InlineKeyboardMarkup([[
                InlineKeyboardButton(
                    "📢 Channel-এ Join করো",
                    url=official_channel_link())]]),
        )
        return
    if text == "🌐 Website":
        _reply_bg(update.message,
            "🌐 BD Viral Hub ওয়েবসাইটে সব ভিডিও দেখতে পারো। "
            "নিচের বাটনে চাপ দাও।",
            reply_markup=InlineKeyboardMarkup([[
                InlineKeyboardButton(
                    "🌐 Website-এ ভিডিও দেখুন", url=WEBSITE_URL)]]),
        )
        return
    if text == "⚙️ অ্যাডমিন প্যানেল":
        if is_admin(user_id):
            _spawn_interactive(show_admin_panel(update.message.reply_text, update.message.chat_id), "panel")
        else:
            _reply_bg(update.message,
                "❌ শুধু অ্যাডমিন এই অপশন ব্যবহার করতে পারবে।",
                reply_markup=main_menu(user_id),
            )
        return
    url_match = VIDEO_URL_RE.search(text)
    if url_match:
        # ডাউনলোড পেছনে — ack সাথে সাথে যাবে, handler ফিরবে।
        _enqueue_download(update, context, url_match.group(0))
        return
    _spawn_interactive(_reply_quiet(update.message,
        "📥 ভিডিও ডাউনলোড করতে লিংক পাঠাও — YouTube, TikTok, Facebook "
        "বা Instagram।\n"
        "🎬 আর বটের ভিডিও দেখতে নিচের \"🎬 ভিডিও দেখুন\" বাটনে চাপ দাও।\n\n"
        "যেমন: https://www.youtube.com/watch?v=...",
        main_menu(user_id),
    ))


async def handle_unknown(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Auto reply: oporichito command / sticker / voice / file ele
    chup na theke menu-r dike nirdesh dao. Shudhu private chat-e —
    group-e ager motoi chup (admin video upload chara)."""
    if update.message is None or (
        update.message.chat and update.message.chat.type != "private"
    ):
        return
    track_user(update.effective_user)
    _spawn_interactive(_reply_quiet(
        update.message,
        "👋 আমি এই মেসেজটা বুঝতে পারিনি।\n"
        "📥 ভিডিও ডাউনলোড করতে ভিডিওর লিংক পাঠাও, আর 🎬 ভিডিও "
        "দেখতে নিচের বাটনে চাপ দাও।\n"
        "মেনু আবার পেতে /start লিখো।",
        main_menu(update.effective_user.id),
    ))


_admin_photo_cleanup = {}  # chat_id -> [bot, [message_id, ...], task]


async def _flush_admin_photo_cleanup(chat_id):
    """শেয়ারের সাথে আসা অ্যাডমিনের পিকগুলো একসাথে মুছো —
    ভিডিওর মতোই reliable delete/retry + safety-net।"""
    await asyncio.sleep(0.5)
    entry = _admin_photo_cleanup.pop(chat_id, None)
    if not entry:
        return
    bot, ids = entry[0], entry[1]
    failed = await _confirm_and_delete_upload(bot, chat_id, ids, None)
    logger.info(
        "admin photo cleanup: chat=%s deleted=%s failed=%s",
        chat_id, len(ids) - len(failed), len(failed))


async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message is None or (
        update.message.chat and update.message.chat.type != "private"
    ):
        return
    track_user(update.effective_user)
    if is_admin(update.effective_user.id):
        # অ্যাডমিন শেয়ারের সাথে পিক পাঠালে সেভ হবে না, কিন্তু
        # চ্যাট থেকে মুছে যাবে (ডুপ্লিকেট ভিডিওর মতোই সব মুছবে)।
        message = update.message
        queue_pending_deletes(
            message.chat_id, [message.message_id], time.time() + 600)
        entry = _admin_photo_cleanup.get(message.chat_id)
        if entry is None:
            entry = [context.bot, [], None]
            _admin_photo_cleanup[message.chat_id] = entry
            entry[2] = asyncio.ensure_future(
                _flush_admin_photo_cleanup(message.chat_id))
        entry[1].append(message.message_id)
        return
    _reply_bg(
        update.message,
        "📥 ভিডিও ডাউনলোড করতে লিংক পাঠাও, আর 🎬 ভিডিও দেখতে "
        "\"🎬 ভিডিও দেখুন\" বাটনে চাপ দাও।",
        main_menu(update.effective_user.id),
    )


# ---------------- ভিডিও: প্লে করুন, অ্যাড, সব ভিডিও, অটো-রিমুভ ----------------
# নিয়ম: 🎬 ভিডিও দেখুন → ▶️ প্লে করুন → আরেকটা প্লে করুন বাটন
# (ওটা অ্যাড খোলে, ৫ সেকেন্ড পর ভিডিও এসে পড়ে)
# সব ভিডিও একসাথে অ্যালবাম আকারে → ৫ মিনিট পর চ্যাটের
# কপিগুলো অটোমেটিক মুছে যায়। আপলোড করা আসল ভিডিওগুলো
# ডেটাবেস/লিস্টে থেকেই যায়, কখনো মোছা হয় না।

EMPTY_VIDEOS_TEXT = (
    "😔 এখনো কোনো ভিডিও দেওয়া হয়নি।\n"
    "নতুন ভিডিও এলে এখানেই দেখতে পাবে, একটু পরে আবার এসো।"
)
LOADING_VIDEOS_TEXT = (
    "⏳ ভিডিওর হিসাব লোড হচ্ছে — একটু পরে আবার "
    "🎬 ভিডিও দেখুন চাপ দাও।"
)


async def _ensure_videos_loaded():
    """ঠান্ডা cache থ্রেডে ভরো (event loop আটকায় না)।
    Returns True হলে আসল তালিকা তৈরি।"""
    if _videos_cache is not None:
        return True
    try:
        await asyncio.to_thread(_load_videos_cache_sync)
    except Exception as exc:
        logger.warning("videos load failed: %s", exc)
        return False
    return _videos_cache is not None


def video_auto_remove_text():
    seconds = int(get_auto_remove_seconds())
    bn = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")
    if seconds % 60 == 0:
        return f"{str(seconds // 60).translate(bn)} মিনিট"
    return f"{str(seconds).translate(bn)} সেকেন্ড"


def video_batch_slice(batch_index):
    """একটা ব্যাচের ভিডিও (নতুন→পুরনো)। batch 0 = সবচেয়ে নতুন
    প্রথম ব্যাচ (New), batch 1, 2, ... = তার আগের ব্যাচগুলো (Old)।
    Returns (rows, total, batch_size)।"""
    rows = _videos_rows_cached()
    size = get_video_batch_size()
    batch_index = max(0, int(batch_index))
    start = batch_index * size
    total = (len(rows) if _videos_cache is not None
             else _last_known_video_total)
    return rows[start:start + size], total, size


RANGES_PER_PAGE = 24  # এক পেজে ২৪টা range বাটন (৪টা করে ৬ সারি)
RANGES_PER_ROW = 4


def video_range_count(total):
    """মোট ভিডিও থেকে কয়টা range বাটন হবে — নতুন ভিডিও
    উঠলেই হিসাব নিজে নিজে বেড়ে যায়, ডিলিট হলে কমে।"""
    size = get_video_batch_size()
    if not total or total <= 0:
        return 0
    return (int(total) + size - 1) // size


def range_label(batch_index, count=None):
    """batch 0 -> ১–২০ (সবচেয়ে নতুন), batch 1 -> ২১–৪০ ..."""
    size = get_video_batch_size()
    start = max(0, int(batch_index)) * size + 1
    end = start + (int(count) if count else size) - 1
    return f"{bn_num(start)}–{bn_num(end)}"


def watch_buttons_markup(total=None, page=0):
    """সব ভিডিওর range বাটন: ১–২০, ২১–৪০, ৪১–৬০ ...
    ১–২০ = সবচেয়ে নতুন ২০টা। বাটন বেশি হলে পেজে ভাগ
    (আগের/পরের), যাতে মেসেজ বিশাল না হয় — ৮৮১–৯০০-এর
    মতো দূরের range-ও দুই-তিন চাপেই পাওয়া যায়।"""
    if total is None:
        total, _views = get_video_stats()
    if total is None:
        return InlineKeyboardMarkup([[
            InlineKeyboardButton(
                "🔄 আবার দেখো", callback_data="videos:page:0")]])
    total = int(total)
    size = get_video_batch_size()
    cache_key = ("markup", total, int(page), size)
    cached = _keyboard_cache.get(cache_key)
    if cached is not None:
        return cached
    ranges = video_range_count(total)
    pages = max(1, (ranges + RANGES_PER_PAGE - 1) // RANGES_PER_PAGE)
    page = min(max(0, int(page)), pages - 1)
    first = page * RANGES_PER_PAGE
    last = min(ranges, first + RANGES_PER_PAGE)
    rows = []
    row = []
    for batch_index in range(first, last):
        start = batch_index * size + 1
        end = min(total, start + size - 1)
        row.append(InlineKeyboardButton(
            f"{bn_num(start)}–{bn_num(end)}",
            callback_data=f"videos:range:{batch_index}",
        ))
        if len(row) == RANGES_PER_ROW:
            rows.append(row)
            row = []
    if row:
        rows.append(row)
    if pages > 1:
        nav = []
        if page > 0:
            nav.append(InlineKeyboardButton(
                "⬅️ আগের", callback_data=f"videos:page:{page - 1}"))
        nav.append(InlineKeyboardButton(
            f"পেজ {bn_num(page + 1)}/{bn_num(pages)}",
            callback_data="videos:page:current"))
        if page < pages - 1:
            nav.append(InlineKeyboardButton(
                "পরের ➡️", callback_data=f"videos:page:{page + 1}"))
        rows.append(nav)
    markup = InlineKeyboardMarkup(rows)
    if len(_keyboard_cache) > 64:
        _keyboard_cache.clear()
    _keyboard_cache[cache_key] = markup
    return markup


def watch_buttons_text(total, page=0):
    if total is None:
        return LOADING_VIDEOS_TEXT
    size_bn = bn_num(get_video_batch_size())
    ranges = video_range_count(total)
    pages = max(1, (ranges + RANGES_PER_PAGE - 1) // RANGES_PER_PAGE)
    page = min(max(0, int(page)), pages - 1)
    text = (
        f"🎬 মোট {bn_num(total)}টা ভিডিও আছে।\n\n"
        f"নিচের বাটনগুলো {size_bn}টা করে ভাগ করা — "
        f"১–{size_bn} মানে সবচেয়ে নতুন {size_bn}টা, "
        "তারপরের বাটনে তার আগেরগুলো, এভাবে সব ভিডিও।\n"
        "যেই নম্বরের ভিডিও দেখতে চাও, সেই বাটনে চাপ দাও।"
    )
    if pages > 1:
        text += (
            f"\nবাটন অনেক বলে পেজে ভাগ করা আছে "
            f"(পেজ {bn_num(page + 1)}/{bn_num(pages)}) — "
            "দূরের নম্বরে যেতে পরের ➡️ চাপ দাও।"
        )
    text += (
        "\n\nবাটনে চাপ দিলে ▶️ প্লে করুন বাটন আসবে, ওটা চাপলে "
        f"অ্যাড খুলবে আর {bn_num(get_ad_delay_seconds())} সেকেন্ড পর "
        "ভিডিও এসে পড়বে।\n"
        f"⏳ ভিডিওগুলো {video_auto_remove_text()} পর চ্যাট থেকে "
        "অটোমেটিক মুছে যাবে, তখন বাটনগুলোও মুছে গিয়ে "
        "হোম মেনু ফিরে আসবে।"
    )
    return text


def video_play_prompt_text(total):
    return watch_buttons_text(total)


def video_play_prompt_markup(total=None):
    return watch_buttons_markup(total, page=0)


async def send_watch_buttons(bot, chat_id, total=None, note=None,
                             delete_at=None, page=0):
    """Range বাটনের মেসেজ পাঠাও — আগের বাটন মেসেজটা মুছে
    একটাই রাখো। ব্যাচের পরের বাটনে delete_at দিলে ভিডিওর
    কপির সাথেই (৫ মিনিট পর) বাটন দুটোও মুছে যায়, তারপর
    সেশন হোম মেনু পাঠায়। delete_at না দিলে (শুরুর প্রম্পট /
    শেষ হওয়ার নোট) বাটন থেকে যায়।"""
    if total is None:
        await _ensure_videos_loaded()
        total, _views = get_video_stats()
    text = watch_buttons_text(total, page=page)
    if note:
        text = note + "\n\n" + text
    old_id = _watch_buttons_messages.pop(chat_id, None)
    if old_id and (chat_id, old_id) not in _buttons_with_expiry:
        # মেয়াদওয়ালা (আগের ব্যাচের) বাটন এখন মোছা হবে না —
        # ওটা ওই ব্যাচের ৫ মিনিট শেষেই মুছবে, ভিডিওগুলোর সাথে।
        queue_forget_pending_deletes( chat_id, [old_id])
        try:
            await bot.delete_message(chat_id=chat_id, message_id=old_id)
        except Exception:
            pass
    message = await bot.send_message(
        chat_id=chat_id, text=text,
        reply_markup=watch_buttons_markup(total, page=page),
    )
    _watch_buttons_messages[chat_id] = message.message_id
    if delete_at is not None:
        _buttons_with_expiry.add((chat_id, message.message_id))
        queue_pending_deletes( chat_id, [message.message_id], delete_at)
        _schedule_delayed_delete(
            bot, chat_id, [message.message_id], delete_at
        )
    return message


async def show_video_play_prompt(send_func):
    if not await _ensure_videos_loaded():
        await send_func(LOADING_VIDEOS_TEXT)
        return
    total, _views = get_video_stats()
    if not total:
        message = await send_func(EMPTY_VIDEOS_TEXT)
    else:
        message = await send_func(
            video_play_prompt_text(total),
            reply_markup=video_play_prompt_markup(total),
        )
    chat_id = getattr(message, "chat_id", None)
    message_id = getattr(message, "message_id", None)
    if chat_id and message_id and total:
        _watch_buttons_messages[chat_id] = message_id


# ---- চ্যাটের কপি অটো-ডিলিট: হিসাব ডেটাবেসে (pending_deletes) ----
# আগে ডিলিটের টাইমার শুধু মেমরিতে (asyncio.sleep) ছিল — বট
# restart/redeploy হলেই টাইমার আর message_id হারিয়ে যেত, কপি
# চ্যাটে রয়ে যেত। এখন কোন মেসেজ কখন মুছতে হবে সেটা
# pending_deletes টেবিলে লেখা থাকে: বট চালু হলেই মেয়াদ পেরোনো
# কপি মুছে যায়, আর পেছনে একটা sweeper প্রতি ৩০ সেকেন্ডে
# মেয়াদ হওয়া কপি মুছে দেয়। শুধু চ্যাটের মেসেজ মোছে —
# ডেটাবেসের আপলোড করা ভিডিও কখনো মোছা হয় না।
PENDING_DELETE_SWEEP_SECONDS = 15
_album_send_semaphore = None  # একসাথে বেশি অ্যালবাম পাঠালে flood হয়
_delete_claimed = set()  # একই কপি দুইবার মোছার চেষ্টা বন্ধ


def record_pending_deletes(chat_id, message_ids, delete_at):
    """Pending-delete হিসাব শুধু লোকাল ফাইলে (Turso নয়)."""
    rows = [(chat_id, int(m), float(delete_at))
            for m in dict.fromkeys(message_ids) if m]
    if not rows:
        return
    try:
        with _local_lock:
            lc = _local_conn_get()
            lc.executemany(
                "INSERT INTO pending_deletes "
                "(chat_id, message_id, delete_at) VALUES (?, ?, ?) "
                "ON CONFLICT(chat_id, message_id) "
                "DO UPDATE SET delete_at = excluded.delete_at", rows)
            lc.commit()
    except Exception as exc:
        logger.warning("record_pending_deletes failed: %s", exc)


def forget_pending_deletes(chat_id, message_ids):
    ids = [int(m) for m in dict.fromkeys(message_ids) if m]
    if not ids:
        return
    try:
        with _local_lock:
            lc = _local_conn_get()
            for k in range(0, len(ids), 100):
                chunk = ids[k:k + 100]
                marks = ",".join("?" for _ in chunk)
                lc.execute(
                    "DELETE FROM pending_deletes WHERE chat_id = ? "
                    f"AND message_id IN ({marks})", [chat_id] + chunk)
            lc.commit()
    except Exception as exc:
        logger.warning("forget_pending_deletes failed: %s", exc)


# ---- pending_deletes হিসাব পেছনে জমিয়ে একবারে লেখা ----
# আগে প্রতিটা অ্যালবাম/হেডার/বাটন পাঠানোর পর সেশনটা ডেটাবেসে
# লেখা শেষ হওয়ার অপেক্ষা করত। একটাই Turso কানেকশন বলে অনেক
# ইউজার একসাথে ভিডিও চাইলে ওই লেখার লাইনেই সবাই আটকে যেত।
# এখন হিসাব মেমরির লাইনে জমা হয়, পেছনের থ্রেড ০.২৫ সেকেন্ড
# পরপর জমাগুলো একটাই লেখায় (এক commit) সেরে ফেলে — ভিডিও
# পাঠানো আর ডেটাবেসের জন্য থামে না। ক্রম ঠিক থাকে: পরপর
# একই ধরনের কাজই শুধু একসাথে মেশে।
_pending_ops = []
_pending_ops_lock = threading.Lock()
_pending_ops_worker_started = False


def _flush_pending_ops_once(limit=10000):
    # জমা pending হিসাব একবারে local ফাইলে লেখো। Sweeper
    # due পড়ার আগে এটা ডাকে, যাতে মেমরির লাইনে আটকে থাকা
    # হিসাবের জন্য auto-delete বাদ না পড়ে।
    with _pending_ops_lock:
        ops = _pending_ops[:limit]
        del _pending_ops[:limit]
    if ops:
        _flush_pending_ops_batch(ops)
    return len(ops)


def _flush_pending_ops_batch(ops):
    _t0 = time.time(); final = {}
    for op in ops:
        if op[0] == "record":
            for chat_id, message_id, delete_at in op[1]:
                final[(chat_id, message_id)] = delete_at
        else:
            _k, chat_id, ids = op
            for message_id in ids:
                final[(chat_id, message_id)] = None
    records = [(c, m, d) for (c, m), d in final.items() if d is not None]
    forgets = [(c, m) for (c, m), d in final.items() if d is None]
    try:
        with _local_lock:
            lc = _local_conn_get()
            lc.executemany(
                "INSERT INTO pending_deletes "
                "(chat_id, message_id, delete_at) VALUES (?, ?, ?) "
                "ON CONFLICT(chat_id, message_id) "
                "DO UPDATE SET delete_at = excluded.delete_at", records)
            lc.executemany(
                "DELETE FROM pending_deletes "
                "WHERE chat_id = ? AND message_id = ?", forgets)
            lc.commit()
    except Exception as exc:
        logger.warning("pending ops flush failed, will retry: %s", exc)
        with _pending_ops_lock:
            _pending_ops[:0] = ops
        time.sleep(2.0)
    if time.time() - _t0 > 2:
        logger.warning("periodic slow: pending-ops flush %s ops %.1fs",
                       len(ops), time.time() - _t0)


def _pending_ops_worker():
    while True:
        time.sleep(0.5)
        try:
            _flush_pending_ops_once(limit=1000)
        except Exception as exc:
            logger.warning("pending ops worker failed: %s", exc)


def _queue_pending_op(op):
    global _pending_ops_worker_started
    with _pending_ops_lock:
        _pending_ops.append(op)
        if not _pending_ops_worker_started:
            _pending_ops_worker_started = True
            threading.Thread(
                target=_pending_ops_worker, daemon=True
            ).start()


def queue_pending_deletes(chat_id, message_ids, delete_at):
    """হিসাবটা লাইনে জমা দাও — ডেটাবেসের অপেক্ষা না করেই ফেরত।"""
    rows = [
        (chat_id, int(message_id), float(delete_at))
        for message_id in dict.fromkeys(message_ids)
        if message_id
    ]
    if rows:
        global _next_pending_due, _next_pending_due_known
        global _last_known_pending_at
        _last_known_pending_at = 0.0
        # নতুন record দিয়ে due-cache 'জানা' বানিও না — DB-তে
        # আগের overdue হিসাব থাকলে সেটা আড়ালে পড়ে যেত।
        if _next_pending_due_known and (
                _next_pending_due is None
                or delete_at < _next_pending_due):
            _next_pending_due = float(delete_at)
        _queue_pending_op(("record", rows))


def queue_forget_pending_deletes(chat_id, message_ids):
    ids = [
        int(message_id)
        for message_id in dict.fromkeys(message_ids)
        if message_id
    ]
    if ids:
        global _last_known_pending_at
        _last_known_pending_at = 0.0
        _queue_pending_op(("forget", chat_id, ids))


def get_due_pending_deletes(now=None):
    """মেয়াদ পেরোনো pending delete — সরাসরি local ফাইল থেকে।
    Due-cache বিশ্বাস নয়: প্রতি sweep-এ index query (সস্তা),
    তাই হিসাব থাকলে drain হবেই। আগে মেমরির লাইনে জমা
    হিসাব flush করে নাও।"""
    global _next_pending_due, _next_pending_due_known
    if now is None:
        now = time.time()
    try:
        _flush_pending_ops_once()
    except Exception as exc:
        logger.warning("pending ops flush before sweep failed: %s", exc)
    try:
        rows = [tuple(r) for r in _local_rows(
            "SELECT chat_id, message_id, delete_at "
            "FROM pending_deletes WHERE delete_at <= ? "
            "ORDER BY delete_at LIMIT 20000", (float(now),))]
        nxt = _local_rows(
            "SELECT MIN(delete_at) FROM pending_deletes")
        _next_pending_due = nxt[0][0] if nxt else None
        _next_pending_due_known = True
        return rows
    except Exception as exc:
        logger.warning("get_due_pending_deletes failed: %s", exc)
        _next_pending_due_known = False
        return []


def get_pending_delete_count():
    global _last_known_pending_count, _last_known_pending_at
    try:
        _flush_pending_ops_once()
        row = _local_rows("SELECT COUNT(*) FROM pending_deletes")
        _last_known_pending_count = int(row[0][0]) if row else 0
        _last_known_pending_at = time.time()
        return _last_known_pending_count
    except Exception:
        return (_last_known_pending_count
                if _last_known_pending_count is not None else -1)


def _delete_is_permanent_failure(exc):
    """মেসেজ আগেই মোছা/বেশি পুরনো হলে আর চেষ্টা করে লাভ নেই।"""
    text = str(exc).lower()
    return any(
        hint in text
        for hint in (
            "message to delete not found",
            "message can't be deleted",
            "message cannot be deleted",
            "chat not found",
            "bot was blocked",
            "user is deactivated",
        )
    )


async def _delete_one_chat_message(bot, chat_id, message_id):
    """একটা চ্যাট কপি মোছো। হিসাব (pending row) মোছা হয় শুধু
    delete নিশ্চিত হলে বা আর সম্ভব না হলে — আগে হিসাব সরিয়ে
    delete করা হতো, মাঝপথে fail/crash হলে কপি রয়ে যেত।
    সাময়িক সমস্যায় হিসাব থেকে যায়, sweeper আবার চেষ্টা করে।"""
    claim = (chat_id, message_id)
    if claim in _delete_claimed:
        return True
    _delete_claimed.add(claim)
    try:
        await bot.delete_message(chat_id=chat_id, message_id=message_id)
    except Exception as exc:
        if _delete_is_permanent_failure(exc):
            queue_forget_pending_deletes(chat_id, [message_id])
            return True
        if not _is_network_error(exc):
            logger.warning("Watch message delete failed chat=%s msg=%s: %s", chat_id, message_id, exc)
        queue_pending_deletes(chat_id, [message_id], time.time() + 60)
        return False
    finally:
        _delete_claimed.discard(claim)
    queue_forget_pending_deletes(chat_id, [message_id])
    return True


def _delete_is_chat_gone_failure(exc):
    """চ্যাটটাই নেই/ব্লক — ওই চ্যাটের সব হিসাব শেষ বলে ধরা যায়।"""
    text = str(exc).lower()
    return any(hint in text for hint in (
        "chat not found", "bot was blocked", "user is deactivated",
        "bot can't initiate conversation",
    ))


async def _bulk_delete(bot, chat_id, message_ids):
    """এক চ্যাটের অনেক মেসেজ bulk deleteMessages-এ মোছো (সর্বোচ্চ ১০০)।
    Returns ব্যর্থ id-র list (খালি = সব শেষ/স্থায়ীভাবে অসম্ভব)।

    আগে bulk একটা খারাপ id-তে আটকালে একটা একটা করে ১০০টা পর্যন্ত
    sequential call হতো — delete semaphore-এর slot মিনিট ধরে আটকে
    থেকে হাজার হাজার pending delete জমে যেত। এখন:
    - চ্যাট gone/blocked হলে পুরো চ্যাট শেষ (আর চেষ্টা নয়),
    - খারাপ id থাকলে bisect: অর্ধেক অর্ধেক করে ভাগ — খারাপটা
      আলাদা হয় O(log n) call-এ, ভালোগুলো bulk-এই মুছে যায়,
    - প্রতিটা API call rate limiter (১৫/সেকেন্ড) দিয়ে যায়,
      তাই বাটনের জবাবের লাইন আটকায় না।
    হিসাব (pending row) সরানো হয় শুধু এখানে সফল/স্থায়ী ধরা
    id-গুলোর জন্য, ডাকার জায়গায়।"""
    ids = [int(m) for m in message_ids if m]
    failed = []
    if not ids:
        return failed
    delete_many = getattr(bot, "delete_messages", None)

    async def _call(chunk):
        """একটা call; Returns None=সফল, 'gone', 'bad', 'retry'।"""
        await _delete_rate_limiter.acquire()
        try:
            if delete_many is not None and len(chunk) > 1:
                await delete_many(chat_id=chat_id, message_ids=chunk)
            else:
                await bot.delete_message(
                    chat_id=chat_id, message_id=chunk[0])
            return None
        except Exception as exc:
            if _delete_is_chat_gone_failure(exc):
                return "gone"
            wait = getattr(exc, "retry_after", None)
            if wait is not None:
                await asyncio.sleep(min(float(wait) + 0.5, 30))
                return await _call(chunk)
            if _is_network_error(exc):
                return "retry"
            if _delete_is_permanent_failure(exc):
                return "bad"
            return "retry"

    async def _solve(chunk):
        result = await _call(chunk)
        if result is None or result == "gone":
            return
        if result == "retry":
            failed.extend(chunk)
            return
        # "bad": এই chunk-এ খারাপ id আছে।
        if len(chunk) == 1:
            return  # স্থায়ী ব্যর্থ — হিসাব সরবে
        mid = len(chunk) // 2
        await asyncio.gather(_solve(chunk[:mid]), _solve(chunk[mid:]))

    for k in range(0, len(ids), 100):
        await _solve(ids[k:k + 100])
    return failed


async def _delete_chat_messages(bot, chat_id, message_ids):
    """চ্যাটে পাঠানো কপিগুলো মোছো (bulk)। হিসাব সরানো হয় শুধু
    delete নিশ্চিত হওয়ার পর; ব্যর্থগুলোর হিসাব ১ মিনিট পরের
    জন্য ফিরিয়ে রাখা হয় যাতে sweeper আবার চেষ্টা করে।
    মাঝপথে crash হলেও হিসাব থেকে যায় — পরের sweeper মুছবে।"""
    ids = [m for m in dict.fromkeys(message_ids) if m]
    fresh = []
    for message_id in ids:
        claim = (chat_id, message_id)
        if claim in _delete_claimed:
            continue
        _delete_claimed.add(claim)
        fresh.append(message_id)
    if not fresh:
        return
    try:
        await _yield_to_interactive()
        async with _get_delete_semaphore():
            failed = await _bulk_delete(bot, chat_id, fresh)
    except Exception as exc:
        logger.warning("delete chat messages failed: %s", exc)
        failed = fresh
    finally:
        for message_id in fresh:
            _delete_claimed.discard((chat_id, message_id))
    done = [m for m in fresh if m not in set(failed)]
    if done:
        queue_forget_pending_deletes(chat_id, done)
        for message_id in done:
            _buttons_with_expiry.discard((chat_id, message_id))
    if failed:
        queue_pending_deletes(chat_id, failed, time.time() + 60)


_sweep_running = False


async def sweep_pending_deletes(bot, now=None):
    """মেয়াদ পেরোনো চ্যাট কপি মোছো — চ্যাট অনুযায়ী bulk।
    হিসাব আগে মোছা হয় না: delete নিশ্চিত হলেই row সরবে,
    ব্যর্থ হলে ১ মিনিট পিছিয়ে আবার চেষ্টা। ৪৮ ঘণ্টার বেশি
    পুরনো হিসাব Telegram আর মুছতে দেয় না — সেগুলো ফেলে দাও।"""
    # Round3: একবারে একটাই sweep — আগে ৭৭টা sweep task
    # একসাথে জমেছিল। চলমান থাকলে পরের ডাক ফিরে যায়,
    # sweeper loop নিজেই আবার ডাকবে, কিছু হারায় না।
    global _sweep_running, _next_pending_due_known
    if _sweep_running:
        logger.warning("pending_deletes sweep skipped: already running")
        return 0
    _sweep_running = True
    try:
        return await asyncio.wait_for(
            _sweep_pending_deletes_inner(bot, now), timeout=180)
    except asyncio.TimeoutError:
        # একটা sweep ঝুলে থাকলে sweeper চিরদিন থামবে না:
        # claim ছেড়ে দাও, পরের চক্র আবার চেষ্টা করবে।
        logger.warning("pending_deletes sweep TIMEOUT 180s, claims reset")
        _delete_claimed.clear()
        return 0
    finally:
        _sweep_running = False
        # Due-cache বিশ্বাস করে বসে থাকা যাবে না (round4 stall):
        # প্রতি sweep-এর পর পরেরটা DB থেকে তাজা due পড়বে।
        _next_pending_due_known = False


async def _sweep_pending_deletes_inner(bot, now=None):
    if now is None:
        now = time.time()
    due = await asyncio.to_thread(get_due_pending_deletes, now)
    if not due:
        return 0
    logger.debug("pending_deletes sweep: %s due", len(due))
    by_chat = {}
    too_old = {}
    for row in due:
        chat_id, message_id = row[0], row[1]
        delete_at = row[2] if len(row) > 2 else now
        if delete_at < now - 48 * 3600:
            too_old.setdefault(chat_id, []).append(message_id)
            continue
        if (chat_id, message_id) in _delete_claimed:
            continue  # timer/session মোছার চেষ্টা করছে; row থাকল
        _delete_claimed.add((chat_id, message_id))
        by_chat.setdefault(chat_id, []).append(message_id)
    for chat_id, ids in too_old.items():
        queue_forget_pending_deletes(chat_id, ids)
    sem = _get_delete_semaphore()
    done = 0
    failed_total = 0

    async def _one_chat(chat_id, ids):
        nonlocal done, failed_total
        try:
            await _yield_to_interactive()
            async with sem:
                failed = await _bulk_delete(bot, chat_id, ids)
        except Exception as exc:
            logger.warning("sweep delete failed chat=%s: %s", chat_id, exc)
            failed = ids
        finally:
            for mid in ids:
                _delete_claimed.discard((chat_id, mid))
        ok_ids = [m for m in ids if m not in set(failed)]
        if ok_ids:
            done += len(ok_ids)
            queue_forget_pending_deletes(chat_id, ok_ids)
            for mid in ok_ids:
                _buttons_with_expiry.discard((chat_id, mid))
        if failed:
            failed_total += len(failed)
            queue_pending_deletes(chat_id, failed, time.time() + 60)

    # সব চ্যাট একসাথে লাইনে — semaphore (৮) + rate limiter
    # (১৫ call/সেকেন্ড) গতি বাঁধে। আগে ৫০ চ্যাটের chunk
    # barrier ছিল: একটা ধীর চ্যাট পরের ৫০টাকে আটকে রাখত,
    # আর প্রতি চ্যাটে interactive-এর জন্য ৮ সেকেন্ড পর্যন্ত
    # অপেক্ষা — peak-এ হাজার চ্যাট মানেই মিনিটের পর মিনিট।
    _t0 = time.time()
    # Round3: সব চ্যাটের জন্য আলাদা task নয় — ৩টা worker
    # লাইন ধরে চ্যাট শেষ করে (bulk delete + rate limiter
    # আগের মতোই), task সংখ্যা বাঁধা থাকে।
    _chats = list(by_chat.items())
    _idx = 0

    async def _sweep_worker():
        nonlocal _idx
        while _idx < len(_chats):
            chat_id, ids = _chats[_idx]
            _idx += 1
            await _one_chat(chat_id, ids)

    await asyncio.gather(
        *(_sweep_worker() for _ in range(min(8, len(_chats)))),
        return_exceptions=True,
    )
    logger.info(
        "pending_deletes drain: due=%s done=%s failed=%s "
        "too_old=%s chats=%s %.1fs",
        len(due), done, failed_total,
        sum(len(v) for v in too_old.values()),
        len(by_chat), time.time() - _t0,
    )
    return done


async def _pending_delete_sweeper(bot):
    """পেছনে চলা sweeper: চালু হওয়ার সাথে সাথে একবার (restart-এর
    আগে রয়ে যাওয়া কপি মুছতে), তারপর প্রতি ১৫ সেকেন্ডে।
    প্রতি ~৫ মিনিটে heartbeat log — sweeper বেঁচে আছে আর
    কত pending/next due, লগ দেখেই বোঝা যাবে।"""
    _last_heartbeat = 0.0
    while True:
        done = 0
        try:
            _ensure_upload_worker()
            done = await sweep_pending_deletes(bot)
        except asyncio.CancelledError:
            raise
        except Exception as exc:
            logger.warning("pending delete sweep failed: %s", exc)
        if time.time() - _last_heartbeat >= 300:
            _last_heartbeat = time.time()
            try:
                _cnt = await asyncio.to_thread(
                    lambda: _local_rows(
                        "SELECT COUNT(*), MIN(delete_at) "
                        "FROM pending_deletes"))
                logger.info(
                    "pending_deletes sweeper alive: "
                    "pending=%s next_due=%s",
                    _cnt[0][0] if _cnt else "?",
                    int(_cnt[0][1]) if _cnt and _cnt[0][1] else None)
            except Exception:
                pass
        # বড় backlog শেষ হলে সাথে সাথে আবার — ১৫ সেকেন্ড
        # বসে থাকলে জমা কপি শেষ হতে দেরি হয়।
        if done > 0:
            await asyncio.sleep(1)
        elif _next_pending_due_known and _next_pending_due:
            wait = _next_pending_due - time.time()
            await asyncio.sleep(
                max(1, min(60, wait)) if wait > 0
                else PENDING_DELETE_SWEEP_SECONDS)
        elif _next_pending_due_known:
            await asyncio.sleep(60)
        else:
            await asyncio.sleep(PENDING_DELETE_SWEEP_SECONDS)


_delayed_delete_buckets = {}  # key -> [chat_id, ids, delete_at, callback]
_delayed_delete_task = None
_delayed_delete_wake = None


async def _delayed_delete_scheduler(bot):
    """একটাই scheduler task সব delayed delete চালায় (round4)।
    আগে প্রতি bucket/session-এ আলাদা sleep task জমত
    (270-344টা), event loop ভারী হতো। হিসাব DB-তেও থাকে,
    restart হলে sweeper মুছবে — scheduler শুধু সময়মতো চালায়।"""
    global _delayed_delete_task
    while True:
        if not _delayed_delete_buckets:
            _delayed_delete_wake.clear()
            await _delayed_delete_wake.wait()
            continue
        now = time.time()
        due_keys = [k for k, v in _delayed_delete_buckets.items()
                    if v[2] <= now]
        if not due_keys:
            wait = min(v[2] for v in _delayed_delete_buckets.values()) - now
            _delayed_delete_wake.clear()
            try:
                await asyncio.wait_for(
                    _delayed_delete_wake.wait(), timeout=max(0.1, wait))
            except asyncio.TimeoutError:
                pass
            continue
        due_buckets = [
            _delayed_delete_buckets.pop(key)
            for key in due_keys if key in _delayed_delete_buckets]
        _idx = 0

        async def _sched_worker():
            nonlocal _idx
            while _idx < len(due_buckets):
                chat_id, ids, _at, callback = due_buckets[_idx]
                _idx += 1
                try:
                    if callback is not None:
                        await callback()
                    elif ids:
                        await _delete_chat_messages(bot, chat_id, ids)
                except Exception as exc:
                    logger.warning("delayed delete failed: %s", exc)

        await asyncio.gather(
            *(_sched_worker()
              for _ in range(min(8, len(due_buckets)))),
            return_exceptions=True)


def _ensure_delayed_delete_scheduler(bot):
    global _delayed_delete_task, _delayed_delete_wake
    if _delayed_delete_wake is None:
        _delayed_delete_wake = asyncio.Event()
    if _delayed_delete_task is None or _delayed_delete_task.done():
        _delayed_delete_task = asyncio.create_task(
            _delayed_delete_scheduler(bot))
    _delayed_delete_wake.set()


def _schedule_delayed_delete(bot, chat_id, message_ids, delete_at,
                             callback=None, key=None):
    """Delayed delete scheduler-এ রাখো; একই key-তে ids মেশে।"""
    ids = [int(m) for m in dict.fromkeys(message_ids) if m]
    if not ids and callback is None:
        return
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return
    if key is None:
        key = (chat_id, int(delete_at))
    bucket = _delayed_delete_buckets.get(key)
    if bucket is not None:
        for mid in ids:
            if mid not in bucket[1]:
                bucket[1].append(mid)
        if callback is not None:
            bucket[3] = callback
        bucket[2] = min(bucket[2], float(delete_at))
    else:
        _delayed_delete_buckets[key] = [
            chat_id, list(ids), float(delete_at), callback]
    _ensure_delayed_delete_scheduler(bot)


async def _post_init(application):
    """বট চালু হলেই অটো-ডিলিট sweeper শুরু করো, আর Flask
    থ্রেডের /play পেজ থেকে সেশন চালাতে loop+বট ধরে রাখো।"""
    global _bot_loop, _bot_instance
    _bot_loop = asyncio.get_running_loop()
    _bot_instance = application.bot
    # to_thread-এর default executor CPU সংখ্যা অনুযায়ী বড় হয়;
    # 0.15 CPU-তে অনেক থ্রেড GIL-এ মারামারি করে। ৪টাই যথেষ্ট
    # (DB স্লট একটাই, বাকি কাজ cache/download)।
    asyncio.get_running_loop().set_default_executor(
        ThreadPoolExecutor(max_workers=4, thread_name_prefix="bot-db"))
    _ensure_upload_worker()
    _ensure_interactive_workers()
    application.bot_data["pending_delete_sweeper"] = asyncio.create_task(
        _pending_delete_sweeper(application.bot)
    )
    application.bot_data["load_log"] = asyncio.create_task(
        _load_log_loop())
    application.bot_data["freeze_watchdog"] = asyncio.create_task(
        _freeze_watchdog_loop())
    application.bot_data["self_warm"] = asyncio.create_task(
        _self_warm_loop(application))
    threading.Thread(target=preload_caches, daemon=True).start()
    _start_admin_text_refresh()


async def _freeze_watchdog_loop():
    """Event-loop lag পাহারা (2026-12-27): প্রতি ৫ সেকেন্ডে
    ঘুম থেকে উঠতে কত দেরি হলো মাপো। lag >২ সেকেন্ড মানেই
    কিছু event loop/GIL আটকে রেখেছিল — তখন pending task-এর
    নামসহ লগ, যাতে পরের freeze-এ অনুমান নয় প্রমাণ থাকে।"""
    loop = asyncio.get_running_loop()
    while True:
        t0 = loop.time()
        await asyncio.sleep(5)
        lag = loop.time() - t0 - 5
        if lag > 2:
            names = []
            for task in asyncio.all_tasks():
                coro = task.get_coro()
                names.append(getattr(coro, "__qualname__", "?"))
            from collections import Counter
            top = Counter(names).most_common(8)
            logger.warning(
                "FREEZE watchdog: event-loop lag %.1fs tasks=%s "
                "pending_replies=%s pending_ops=%s track_queue=%s",
                lag, top, _interactive_pending,
                len(_pending_ops), len(_track_queue))


async def _load_log_loop():
    """প্রতি ৬০ সেকেন্ডে এক লাইন load হিসাব — পরের slow
    অভিযোগে অনুমান নয়, লগ দেখেই কারণ বোঝা যাবে।"""
    while True:
        await asyncio.sleep(60)
        try:
            logger.info(
                "load: pending_replies=%s active_sends=%s "
                "bg_tasks=%s sessions=%s play_tokens=%s "
                "pending_ops=%s track_queue=%s upload_pending=%s "
                "upload_queue=%s interactive_queue=%s",
                _interactive_pending, _interactive_active,
                len(_bg_reply_tasks),
                sum(len(v) for v in _watch_sessions.values()),
                len(_play_tokens), len(_pending_ops),
                len(_track_queue), _upload_pending,
                _upload_queue.qsize() if _upload_queue else 0,
                _interactive_queue.qsize()
                if _interactive_queue else 0)
        except Exception:
            pass


# ---------------- Self-warm (2026-12-27) ----------------
# অভিযোগ: পরপর কমান্ড ঠিক চলে, কিন্তু কিছুক্ষণ বের হয়ে ফিরে
# এলে প্রথম কমান্ড আটকে অনেক পরে জবাব আসে। কারণ তিনটা:
# (১) Render free ~১৫ মিনিট inbound HTTP না পেলে ঘুমিয়ে যায়,
# জাগতে ৩০-৫০ সেকেন্ড; (২) idle httpx/Turso কানেকশন মরে
# থাকে, প্রথম ব্যবহারে timeout পর্যন্ত ঝুলে; (৩) ক্যাশ ঠান্ডা।
# প্রতি ৪ মিনিটে হালকা warm: নিজের public URL-এ ping (ঘুম
# আটকায়), bot.get_me() (Telegram কানেকশন গরম), থ্রেডে
# SELECT 1 (Turso গরম/মরা হলে আগেই reconnect), ঠান্ডা ক্যাশ
# ভরা। Event loop কখনো আটকায় না, সফল হলে লগও হয় না।
SELF_WARM_SECONDS = 240
_warm_last_warn = {}


def _warm_warn(key, msg, *args):
    """একই warm ব্যর্থতা বারবার লগে নয় — ৩০ মিনিটে একবার।"""
    now = time.time()
    if now - _warm_last_warn.get(key, 0) >= 1800:
        _warm_last_warn[key] = now
        logger.warning(msg, *args)


def _warm_ping_own_url():
    base = (os.environ.get("RENDER_EXTERNAL_URL") or "").strip()
    if not base:
        base = "https://esay-earn-bot-1.onrender.com"
    req = urllib.request.Request(
        base.rstrip("/") + "/",
        headers={"User-Agent": "video-bot-self-warm"},
    )
    with urllib.request.urlopen(req, timeout=10) as resp:
        resp.read(64)


def _warm_db():
    """একমাত্র Turso স্লট idle থাকলে SELECT 1 দিয়ে গরম রাখো।
    স্লট ব্যস্ত থাকলে ছেড়ে দাও — কানেকশন তখন এমনিতেই সচল।
    মরা কানেকশন পেলে ফেলে নতুন খোলো, যাতে ইউজারের প্রথম
    কমান্ডকে reconnect-এর অপেক্ষা করতে না হয়।"""
    slots = _ensure_pool()
    if not slots:
        return
    slot = slots[0]
    if not slot["lock"].acquire(blocking=False):
        return
    try:
        if (slot["conn"] is not None
                and time.time() - float(slot.get("last_used") or 0) < 120):
            return  # সম্প্রতি ব্যবহার হয়েছে, গরমই আছে
        try:
            conn = _slot_conn(slot)
            conn.execute("SELECT 1").fetchone()
        except Exception as exc:
            _warm_warn("db", "self-warm DB stale (%s) — reconnect", exc)
            _drop_slot_conn(slot)
            conn, is_turso = _open_connection()
            slot["conn"], slot["is_turso"] = conn, is_turso
            conn.execute("SELECT 1").fetchone()
        slot["last_used"] = time.time()
    finally:
        slot["lock"].release()


def _warm_caches():
    """শুধু ঠান্ডা cache থ্রেডে সরাসরি ভরো; stats cache খালি
    থাকলে prime করো — loading/zero আটকে থাকবে না।"""
    if _settings_cache is None:
        _load_settings_cache()
        _load_total_downloads()
    if _videos_cache is None:
        _load_videos_cache_sync()
    if _ad_links_cache is None:
        _load_ad_links_cache_sync()
    with _admin_text_lock:
        missing = [k for k in ("stats", "users")
                   if k not in _admin_text_cache]
    if missing:
        _prime_admin_text_cache()
    if _panel_cache is None:
        fn = globals().get("_rebuild_panel_cache")
        if fn is not None:
            fn()


def _warm_once():
    """থ্রেডে চলে: ping + DB + ক্যাশ। কোনোটা ব্যর্থ হলেও
    বাকিগুলো চলবে, লগ ৩০ মিনিটে সর্বোচ্চ একবার।"""
    for key, fn in (("ping", _warm_ping_own_url),
                    ("db", _warm_db),
                    ("cache", _warm_caches)):
        try:
            fn()
        except Exception as exc:
            _warm_warn(key, "self-warm %s failed: %s", key, exc)


async def _self_warm_loop(application):
    while True:
        await asyncio.sleep(SELF_WARM_SECONDS)
        try:
            # Telegram API কানেকশন গরম রাখো — idle-এ মরে থাকলে
            # প্রথম জবাবটাই timeout পর্যন্ত ঝুলত। ৪ মিনিটে একটা
            # get_me API সীমার কাছে কিছুই না।
            await asyncio.wait_for(application.bot.get_me(), timeout=15)
        except Exception as exc:
            _warm_warn("telegram", "self-warm get_me failed: %s", exc)
        threading.Thread(
            target=_warm_once, daemon=True, name="self-warm").start()


async def _send_all_watch_videos_inner(bot, chat_id, message_ids=None,
                                 delete_at=None, batch_index=0):
    """এক ব্যাচের ভিডিও পাঠাও (ডিফল্ট ২০টা)।

    batch 0 = সবচেয়ে নতুন ২০টা (New Video), batch 1, 2, ... =
    তার আগের ২০টা করে (Old Video)। সব ভিডিও একসাথে পাঠালে
    (যেমন ২০০টা) ফোনে সমস্যা হয়, তাই একবারে এক ব্যাচই যায়।
    Telegram অ্যালবামে একবারে সর্বোচ্চ ১০টা ভিডিও যায়, তাই
    ২০টা যায় পরপর ২টা অ্যালবামে।
    পাঠানো প্রতিটা মেসেজ সাথে সাথেই pending_deletes-এ লেখা
    হয় (delete_at সময়ে মুছবে) — মাঝপথে বট restart হলেও
    কপিগুলো আটকে থাকবে না। message_ids তালিকাটা বাইরে থেকে
    দিলে তাতেই যোগ হয়, যাতে সেশন বাতিল হলেও পাঠানো কপি
    সাথে সাথে মোছা যায়।
    Returns (message_ids, sent_count, failed_count)।
    """
    rows, total, _size = video_batch_slice(batch_index)
    if message_ids is None:
        message_ids = []
    if not rows:
        return message_ids, 0, 0
    if delete_at is None:
        delete_at = time.time() + get_auto_remove_seconds()

    batch_label = f"🎬 {range_label(batch_index, len(rows))} নম্বর ভিডিও"
    if batch_index <= 0:
        batch_label += " (সবচেয়ে নতুন)"
    sent = 0
    failed = 0
    await _yield_before_album()
    try:
        header = await bot.send_message(
            chat_id=chat_id,
            text=(
                f"{batch_label} (মোট {bn_num(total)}টা ভিডিও)\n"
                f"⏳ {video_auto_remove_text()} পর এগুলো "
                "চ্যাট থেকে অটোমেটিক মুছে যাবে। আরো দেখতে নিচের "
                "নম্বরের বাটনগুলো থেকে পছন্দের range চাপ দাও।"
            ),
        )
    except Exception as exc:
        if _is_blocked_error(exc):
            if chat_id > 0:
                queue_mark_blocked([chat_id])
            return message_ids, 0, len(rows)
        if _is_network_error(exc):
            logger.warning("watch header network error: %s", exc)
            return message_ids, 0, len(rows)
        raise
    message_ids.append(header.message_id)
    queue_pending_deletes( chat_id, [header.message_id], delete_at)
    _schedule_delayed_delete(bot, chat_id, [header.message_id], delete_at)

    for start in range(0, len(rows), 10):
        chunk = rows[start:start + 10]
        if len(chunk) > 1:
            try:
                media = [
                    InputMediaVideo(
                        media=file_id,
                        caption=f"🎬 {str(title)[:900]}",
                        supports_streaming=True,
                    )
                    for _id, file_id, title, *_rest in chunk
                ]
                global _album_send_semaphore
                if _album_send_semaphore is None:
                    _album_send_semaphore = asyncio.Semaphore(6)  # round8
                messages = None
                await _yield_before_album()
                for _attempt in range(3):
                    try:
                        async with _album_send_semaphore:
                            messages = await bot.send_media_group(
                                chat_id=chat_id, media=media,
                                read_timeout=60, write_timeout=60,
                                connect_timeout=15, pool_timeout=15,
                            )
                        break
                    except Exception as _exc:
                        _wait = getattr(_exc, "retry_after", None)
                        if _wait is not None and _attempt < 2:
                            logger.warning(
                                "album flood, retry after %ss", _wait
                            )
                            await asyncio.sleep(float(_wait) + 1)
                            continue
                        raise
                album_ids = [m.message_id for m in messages]
                message_ids.extend(album_ids)
                queue_pending_deletes( chat_id, album_ids, delete_at)
                _schedule_delayed_delete(bot, chat_id, album_ids, delete_at)
                increment_views_many([row[0] for row in chunk])
                sent += len(chunk)
                continue
            except Exception as exc:
                if _is_blocked_error(exc):
                    if chat_id > 0:
                        queue_mark_blocked([chat_id])
                    return message_ids, sent, failed + len(chunk)
                if "timed out" in str(exc).lower() or "timeout" in type(exc).__name__.lower():
                    # Timeout হলেও অ্যালবামটা Telegram-এ পৌঁছে যেতে
                    # পারে — আবার পাঠালে ডুপ্লিকেট কপি আসবে যার
                    # message_id জানা নেই, তাই অটো-ডিলিটও হবে না।
                    # তাই এই অংশটা আবার পাঠানো হয় না।
                    logger.warning(
                        "Watch album timed out, not resending chunk: %s", exc
                    )
                    sent += len(chunk)
                    continue
                logger.warning(
                    "Watch album send failed, sending one by one: %s", exc
                )
        # একটা মাত্র ভিডিও থাকলে, অথবা অ্যালবাম না গেলে,
        # আলাদা করে পাঠাও যাতে বাকিগুলো অন্তত যায়।
        for video_id, file_id, title, *_rest in chunk:
            try:
                try:
                    message = await bot.send_video(
                        chat_id=chat_id,
                        video=file_id,
                        caption=f"🎬 {str(title)[:900]}",
                        supports_streaming=True,
                    )
                except Exception as _exc:
                    _wait = getattr(_exc, "retry_after", None)
                    if _wait is None and not _is_network_error(_exc):
                        raise
                    await asyncio.sleep(
                        float(_wait) + 1 if _wait else 1)
                    message = await bot.send_video(
                        chat_id=chat_id,
                        video=file_id,
                        caption=f"🎬 {str(title)[:900]}",
                        supports_streaming=True,
                    )
                message_ids.append(message.message_id)
                queue_pending_deletes( 
                    chat_id, [message.message_id], delete_at
                )
                _schedule_delayed_delete(
                    bot, chat_id, [message.message_id], delete_at
                )
                increment_views(video_id)
                sent += 1
            except Exception as exc:
                if _is_blocked_error(exc):
                    if chat_id > 0:
                        queue_mark_blocked([chat_id])
                    return message_ids, sent, failed + 1
                if not _is_network_error(exc):
                    logger.warning("Watch video send failed: %s", exc)
                failed += 1
    return message_ids, sent, failed


async def _send_all_watch_videos(bot, chat_id, message_ids=None,
                                 delete_at=None, batch_index=0):
    """এক ইউজারের একবারে এক ব্যাচই পাঠানো হয় (fairness) —
    একজন অনেক range চাপলেও অন্যরা লাইনে আটকায় না; তার
    পরের ব্যাচ পেছনে অপেক্ষা করে। ইন্টার‌্যাক্টিভ হিসেবে
    গণনা হয় বলে ডিলিট/ব্রডকাস্ট তখন সরে দাঁড়ায়।"""
    global _interactive_active
    sem = _user_send_semaphores.get(chat_id)
    if sem is None:
        sem = asyncio.Semaphore(1)
        _user_send_semaphores[chat_id] = sem
    async with sem:
        # Round8: 547 session একসাথে header/album পাঠিয়ে
        # Telegram flood তুলত। একবারে 8টা ব্যাচ পাঠানো,
        # বাকিরা অপেক্ষা — জবাবের লাইন তখন এগোতে পারে।
        global _watch_send_semaphore
        if _watch_send_semaphore is None:
            _watch_send_semaphore = asyncio.Semaphore(8)
        async with _watch_send_semaphore:
            _interactive_active += 1
            try:
                return await _send_all_watch_videos_inner(
                    bot, chat_id, message_ids=message_ids,
                    delete_at=delete_at, batch_index=batch_index,
                )
            finally:
                _interactive_active -= 1


async def _run_video_watch_session(
    bot, chat_id, prompt_message_id, token, delay_seconds=0,
    batch_index=0
):
    message_ids = []
    completed_normally = False
    deferred_expiry = False
    # কপিগুলো কখন মুছবে — হিসাবটা ডেটাবেসে লেখা থাকে বলে এই
    # সেশন/বট restart হয়ে গেলেও sweeper ঠিক সময়ে মুছে দেবে।
    delete_at = (
        time.time() + delay_seconds + get_auto_remove_seconds()
    )
    if prompt_message_id:
        message_ids.append(prompt_message_id)
        queue_pending_deletes( chat_id, [prompt_message_id], delete_at)
    try:
        loaded = await _ensure_videos_loaded()
        total, _views = get_video_stats()
        if not loaded or not total:
            message = await bot.send_message(
                chat_id=chat_id,
                text=EMPTY_VIDEOS_TEXT if loaded else LOADING_VIDEOS_TEXT
            )
            message_ids.append(message.message_id)
            queue_pending_deletes( 
                chat_id, [message.message_id],
                time.time() + get_auto_remove_seconds(),
            )
            await asyncio.sleep(get_auto_remove_seconds())
            return

        if delay_seconds > 0:
            await asyncio.sleep(delay_seconds)
        _ids, sent, failed = await _send_all_watch_videos(
            bot, chat_id, message_ids=message_ids, delete_at=delete_at,
            batch_index=batch_index,
        )
        # ব্যাচের পর New/Old বাটন দুটো আবার দেখাও — ভিডিও
        # দেখে ব্যাক দিয়ে এলে সামনেই থাকবে। Old-এ পরের
        # ব্যাচের নম্বর থাকে, তাই আবার Old চাপলেই তার আগের
        # ২০টা আসবে। বাটন মেসেজটা ভিডিওর কপির সাথেই
        # (একই delete_at) মুছে যাবে, তারপর হোম মেনু আসবে।
        try:
            buttons_message = await send_watch_buttons(
                bot, chat_id, total=total, delete_at=delete_at,
                page=max(0, int(batch_index)) // RANGES_PER_PAGE,
            )
            message_ids.append(buttons_message.message_id)
        except Exception as exc:
            logger.warning("watch buttons send failed: %s", exc)
        if sent == 0:
            message = await bot.send_message(
                chat_id=chat_id,
                text="❌ ভিডিওগুলো পাঠানো যায়নি — একটু পরে আবার চেষ্টা করো।",
            )
            message_ids.append(message.message_id)
            queue_pending_deletes( 
                chat_id, [message.message_id], delete_at
            )
        elif failed:
            message = await bot.send_message(
                chat_id=chat_id,
                text=f"⚠️ {failed}টা ভিডিও পাঠানো যায়নি, বাকিগুলো এসেছে।",
            )
            message_ids.append(message.message_id)
            queue_pending_deletes( 
                chat_id, [message.message_id], delete_at
            )

        # নির্দিষ্ট সময় পর শুধু চ্যাটের কপিগুলো মুছে যাবে।
        # ডেটাবেসে থাকা আপলোড করা ভিডিও একটাও মোছা হবে না।
        # এই ঘুমটা ভেঙে গেলেও (restart) pending_deletes-এর
        # হিসাব থেকে sweeper মুছে দেবে।
        # Round4: session task ৫ মিনিট ঘুমিয়ে থাকে না (140-173টা
        # session task জমত)। মেয়াদ শেষের delete+home একটাই
        # scheduler চালাবে; হিসাব DB-তেও আছে, restart হলেও
        # sweeper মুছবে।
        async def _expire_session():
            sessions = _watch_sessions.get(chat_id) or {}
            sessions.pop(token, None)
            if not sessions:
                _watch_sessions.pop(chat_id, None)
            await _delete_chat_messages(bot, chat_id, list(message_ids))
            if chat_id > 0 and not _watch_sessions.get(chat_id) \
                    and time.time() - _last_home_at.get(chat_id, 0) > 120:
                _last_home_at[chat_id] = time.time()
                if _watch_buttons_messages.get(chat_id) in message_ids:
                    _watch_buttons_messages.pop(chat_id, None)
                try:
                    await bot.send_message(
                        chat_id=chat_id,
                        text=(
                            "🏠 হোমে ফিরে এসেছো — আবার ভিডিও "
                            "দেখতে 🎬 ভিডিও দেখুন চাপ দাও।"
                        ),
                        reply_markup=main_menu(chat_id),
                    )
                except Exception as exc:
                    logger.warning("home message send failed: %s", exc)

        _schedule_delayed_delete(
            bot, chat_id, [], delete_at,
            callback=_expire_session, key=("watch", chat_id, token))
        deferred_expiry = True
        completed_normally = True
    except asyncio.CancelledError:
        # বাতিল হলেও কপি এখনই মোছা হবে না — প্রতিটা ব্যাচ
        # নিজের ৫ মিনিট শেষেই মুছবে (pending_deletes-এর
        # হিসাব + delayed timer দুটোই আছে)। New/Old চাপলে
        # আগের ব্যাচের ভিডিও সাথে সাথে মুছে যাবে না।
        raise
    except Exception as exc:
        if _is_blocked_error(exc):
            if chat_id > 0:
                queue_mark_blocked([chat_id])
            return
        if not _is_network_error(exc):
            logger.warning("Video watch session failed: %s", exc)
        try:
            message = await bot.send_message(
                chat_id=chat_id,
                text="❌ কিছু একটা সমস্যা হয়েছে — আবার ▶️ প্লে করুন চাপ দাও।",
            )
            message_ids.append(message.message_id)
            queue_pending_deletes( 
                chat_id, [message.message_id],
                time.time() + min(10, get_auto_remove_seconds()),
            )
        except Exception:
            pass
        await asyncio.sleep(min(10, get_auto_remove_seconds()))
    finally:
        if deferred_expiry:
            # মেয়াদ scheduler চালাবে; session তালিকায় থাকল।
            pass
        elif True:
            sessions = _watch_sessions.get(chat_id) or {}
            sessions.pop(token, None)
            if not sessions:
                _watch_sessions.pop(chat_id, None)
        if completed_normally and not deferred_expiry:
            # শুধু এই ব্যাচের কপিই মোছো, নিজের মেয়াদ শেষে।
            await _delete_chat_messages(bot, chat_id, message_ids)
            # হোম মেসেজ শুধু তখনই, যখন আর কোনো ব্যাচ চলছে না —
            # অন্য ব্যাচের ভিডিও থাকা অবস্থায় হোম পাঠানো হবে না।
            if chat_id > 0 and not _watch_sessions.get(chat_id) \
                    and time.time() - _last_home_at.get(chat_id, 0) > 120:
                _last_home_at[chat_id] = time.time()
                if _watch_buttons_messages.get(chat_id) in message_ids:
                    _watch_buttons_messages.pop(chat_id, None)
                try:
                    await bot.send_message(
                        chat_id=chat_id,
                        text=(
                            "🏠 হোমে ফিরে এসেছো — আবার ভিডিও "
                            "দেখতে 🎬 ভিডিও দেখুন চাপ দাও।"
                        ),
                        reply_markup=main_menu(chat_id),
                    )
                except Exception as exc:
                    logger.warning("home message send failed: %s", exc)


async def start_video_watch_session(
    bot, chat_id, prompt_message_id=None, delay_seconds=0,
    batch_index=0
):
    """এক ব্যাচ ভিডিও পাঠানোর সেশন শুরু করো।

    আগের ব্যাচ থাকলেও সেটা বাতিল/মোছা হয় না — প্রতিটা
    ব্যাচ নিজের ৫ মিনিট শেষে নিজেই মুছবে। New/Old চাপলে
    আগের ২০টা ভিডিও থেকে যাবে, নতুন ২০টা তার নিচে আসবে।
    """
    token = uuid.uuid4().hex
    task = asyncio.create_task(
        _run_video_watch_session(
            bot, chat_id, prompt_message_id, token, delay_seconds,
            batch_index,
        )
    )
    _watch_sessions.setdefault(chat_id, {})[token] = task
    return task


# ---- ▶️ প্লে করুন WebApp টোকেন (Open Link বক্স ছাড়া অ্যাড) ----

def play_base_url():
    """বটের নিজের সার্ভারের ঠিকানা — Render নিজে
    RENDER_EXTERNAL_URL দিয়ে দেয়; না থাকলে জানা ঠিকানা।"""
    base = (os.environ.get("RENDER_EXTERNAL_URL") or "").strip()
    if not base:
        base = "https://esay-earn-bot-1.onrender.com"
    return base.rstrip("/")


def _cleanup_play_tokens(now=None):
    now = time.time() if now is None else now
    with _play_tokens_lock:
        expired = [
            token for token, entry in _play_tokens.items()
            if entry.get("expires", 0) <= now
        ]
        for token in expired:
            _play_tokens.pop(token, None)


_play_tokens_last_cleanup = 0.0


def create_play_token(chat_id, batch_index, ad_link):
    """একবারের প্লে টোকেন বানাও — গেট বাটনের WebApp URL-এ
    থাকে। অ্যাড লিংকটা গেট বানানোর সময়েই ঘুরিয়ে বাছা হয়।"""
    global _play_tokens_last_cleanup
    if time.time() - _play_tokens_last_cleanup > 60:
        _play_tokens_last_cleanup = time.time()
        _cleanup_play_tokens()
    token = secrets.token_urlsafe(24)
    with _play_tokens_lock:
        _play_tokens[token] = {
            "chat_id": chat_id,
            "batch_index": int(batch_index),
            "ad_link": ad_link,
            "gate_message_id": None,
            "expires": time.time() + PLAY_TOKEN_TTL_SECONDS,
            "used": False,
        }
    return token


def set_play_token_gate(token, gate_message_id):
    with _play_tokens_lock:
        entry = _play_tokens.get(token)
        if entry is not None:
            entry["gate_message_id"] = gate_message_id


def play_redirect_html(ad_link):
    """অ্যাডে সাথে সাথে redirect করার ছোট্ট পেজ।"""
    url = html.escape(ad_link or "", quote=True)
    return (
        "<!DOCTYPE html><html><head><meta charset=\"utf-8\">"
        f"<meta http-equiv=\"refresh\" content=\"0;url={url}\">"
        "<title>▶️</title></head><body>"
        f"<script>window.location.replace({json.dumps(ad_link or '')});</script>"
        "</body></html>"
    )


def handle_play_token(token):
    """GET /play/<token>: প্রথমবার বৈধ হিটে ভিডিও সেশন শুরু
    করে অ্যাডে redirect; আবার হিট/reload হলে নতুন সেশন
    শুরু হয় না। ভুল/মেয়াদ-শেষ টোকেনে 404। Flask থ্রেড
    থেকে চলে বলে সেশনটা বটের loop-এ পাঠানো হয়।"""
    now = time.time()
    with _play_tokens_lock:
        entry = _play_tokens.get(token)
        if entry is None or entry.get("expires", 0) <= now:
            _play_tokens.pop(token, None)
            return "Link expired", 404
        first_hit = not entry.get("used")
        if first_hit:
            entry["used"] = True
        snapshot = dict(entry)
    if first_hit:
        loop = _bot_loop
        bot = _bot_instance
        if loop is not None and bot is not None and loop.is_running():
            try:
                asyncio.run_coroutine_threadsafe(
                    start_video_watch_session(
                        bot,
                        snapshot["chat_id"],
                        snapshot.get("gate_message_id"),
                        delay_seconds=get_ad_delay_seconds(),
                        batch_index=snapshot["batch_index"],
                    ),
                    loop,
                )
                logger.debug(
                    "play token used chat=%s batch=%s",
                    snapshot["chat_id"], snapshot["batch_index"],
                )
            except Exception as exc:
                logger.warning("play session schedule failed: %s", exc)
                with _play_tokens_lock:
                    current = _play_tokens.get(token)
                    if current is not None:
                        current["used"] = False
        else:
            logger.warning("play token hit but bot loop not ready")
            with _play_tokens_lock:
                current = _play_tokens.get(token)
                if current is not None:
                    current["used"] = False
    return play_redirect_html(snapshot["ad_link"]), 200


async def _show_video_ad_gate_inner(bot, chat_id, prompt_message_id=None,
                             batch_index=0):
    """একটা "▶️ প্লে করুন" বাটন দেখাও — "অ্যাড দেখুন" বাটন নেই।

    New/Old যেটাই চাপা হোক, প্রতিবার নতুন মেসেজে অ্যাড গেট
    আসে। প্লে করুন WebApp বাটন — চাপলেই "Open Link" বক্স/
    কাঁচা লিংক না দেখিয়ে সরাসরি অ্যাড খোলে। গেট দেখালেই
    ভিডিও আসে না: অ্যাড খুললেই (/play/<token> পেজ হিট
    হলেই) সেশন শুরু হয়, তার ৫ সেকেন্ড পর ওই ব্যাচের
    ভিডিও (ডিফল্ট ২০টা) এসে পড়ে — ব্যাক দিয়ে বটে এলেই
    দেখা যাবে। প্লে না চাপলে ভিডিও আসবে না। ব্যাচে ভিডিও
    না থাকলে অ্যাড না দেখিয়ে শেষ হওয়ার কথা জানিয়ে বাটন
    দুটো আবার দেখানো হয়।
    """
    loaded = await _ensure_videos_loaded()
    total, _views = get_video_stats()
    if not loaded or not total:
        empty_text = EMPTY_VIDEOS_TEXT if loaded else LOADING_VIDEOS_TEXT
        empty_message_id = prompt_message_id
        try:
            if prompt_message_id:
                await bot.edit_message_text(
                    chat_id=chat_id,
                    message_id=prompt_message_id,
                    text=empty_text,
                )
            else:
                message = await bot.send_message(
                    chat_id=chat_id, text=empty_text
                )
                empty_message_id = message.message_id
        except Exception:
            try:
                message = await bot.send_message(
                    chat_id=chat_id, text=empty_text
                )
                empty_message_id = message.message_id
            except Exception as exc:
                if _is_blocked_error(exc) and chat_id > 0:
                    queue_mark_blocked([chat_id])
                elif not _is_network_error(exc):
                    logger.warning("ad gate empty send failed: %s", exc)
                return
        if empty_message_id:
            queue_pending_deletes( 
                chat_id, [empty_message_id],
                time.time() + get_auto_remove_seconds(),
            )
        return
    batch_rows, _total, batch_size = video_batch_slice(batch_index)
    if not batch_rows:
        note = (
            "😔 ওই নম্বরে আর ভিডিও নেই — ভিডিও কমে গেছে "
            f"(মোট {bn_num(_total)}টা)। নিচের বাটন থেকে "
            "আবার পছন্দ করো।"
        )
        await send_watch_buttons(bot, chat_id, total=_total, note=note)
        return
    ad_link = next_ad_link()
    if not ad_link:
        await start_video_watch_session(
            bot, chat_id, prompt_message_id, batch_index=batch_index
        )
        return
    batch_label = (
        f"🎬 {range_label(batch_index, len(batch_rows))} নম্বর ভিডিও"
        + (" (সবচেয়ে নতুন)" if batch_index <= 0 else "")
    )
    # গেটের লেখায় কখনো কাঁচা অ্যাড লিংক থাকবে না। বাটনটা
    # WebApp — সাধারণ URL বাটনে Telegram "Open Link" বক্সে
    # লিংক দেখিয়ে দেয়, WebApp বাটনে সেটা আসে না, সরাসরি
    # অ্যাড খোলে। টোকেনে অ্যাড লিংকটা বাঁধা থাকে; /play
    # পেজ খুললেই সেশন শুরু হয়ে অ্যাডে redirect হয়।
    global _bot_loop, _bot_instance
    try:
        _bot_loop = asyncio.get_running_loop()
        _bot_instance = bot
    except RuntimeError:
        pass
    play_token = create_play_token(chat_id, batch_index, ad_link)
    text = (
        "▶️ প্লে করুন\n\n"
        f"{batch_label}\n"
        "নিচের ▶️ প্লে করুন বাটনে চাপ দিলেই সরাসরি অ্যাড "
        "খুলবে — আলাদা লিংকে চাপ দিতে হবে না।\n"
        f"অ্যাড খোলার {bn_num(get_ad_delay_seconds())} সেকেন্ড পর "
        "ভিডিওগুলো এসে পড়বে, ব্যাক দিয়ে বটে এসে দেখবে।"
    )
    markup = InlineKeyboardMarkup(
        [[InlineKeyboardButton(
            "▶️ প্লে করুন",
            web_app=WebAppInfo(
                url=f"{play_base_url()}/play/{play_token}"
            ),
        )]]
    )
    # গেটটা সবসময় নতুন মেসেজ হিসেবে পাঠাও — পুরনো প্রম্পট
    # edit করলে দ্বিতীয়বার অ্যাড বাটন চোখে পড়ে না / edit
    # fail হলে অ্যাডই আসে না। নতুন মেসেজে প্রতিবার আসবে।
    message = None
    for attempt in range(2):
        try:
            message = await bot.send_message(
                chat_id=chat_id, text=text, reply_markup=markup
            )
            break
        except Exception as exc:
            if _is_blocked_error(exc):
                # ইউজার বট ব্লক করেছে — চুপচাপ বাদ, চিহ্ন দিয়ে রাখো।
                if chat_id > 0:
                    queue_mark_blocked([chat_id])
                return
            if _is_network_error(exc) and attempt == 0:
                await asyncio.sleep(1)
                continue
            logger.warning("ad gate send failed: %s", exc)
            return
    gate_message_id = message.message_id
    set_play_token_gate(play_token, gate_message_id)
    logger.debug(
        "ad gate shown chat=%s msg=%s batch=%s",
        chat_id, gate_message_id, batch_index,
    )
    # গেট মেসেজটা অটো-রিমুভ সময় পর মুছে যাবে — প্লে না
    # চাপলেও আটকে থাকবে না। সেশন শুরু হলে একই id আবার
    # লেখা হয় (upsert), হিসাব একটাই থাকে।
    gate_delete_at = time.time() + get_auto_remove_seconds()
    queue_pending_deletes( chat_id, [gate_message_id], gate_delete_at)
    _schedule_delayed_delete(
        bot, chat_id, [gate_message_id], gate_delete_at
    )
    if prompt_message_id and prompt_message_id != gate_message_id:
        # New/Old বাটনের মেসেজটা মুছো না — ওটা থাকবে, ব্যাচের
        # পর নতুন বাটন মেসেজ এলে পুরনোটা তখন মুছে যাবে।
        # আগের কোনো অটো-ডিলিট হিসাব থাকলে শুধু সেটা বাদ দাও।
        queue_forget_pending_deletes( chat_id, [prompt_message_id]
        )
    # এখানে সেশন শুরু হয় না — ভিডিও আসবে অ্যাড খোলার
    # পরেই। প্লে চাপলে /play/<token> পেজ হিট হবে, সেখান
    # থেকে handle_play_token সেশন শুরু করবে।


async def show_video_ad_gate(bot, chat_id, prompt_message_id=None,
                             batch_index=0):
    global _interactive_active
    _interactive_active += 1
    try:
        return await _show_video_ad_gate_inner(
            bot, chat_id, prompt_message_id, batch_index=batch_index
        )
    finally:
        _interactive_active -= 1


async def handle_video_upload(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """অ্যাডমিন ভিডিও পাঠালে/শেয়ার (forward) দিলে অটো জমা রাখো।

    - প্রাইভেট চ্যাটে অ্যাডমিন সরাসরি ভিডিও পাঠালে আগের মতোই জমা হয়।
    - অন্য গ্রুপ/চ্যানেল থেকে অ্যাডমিন ভিডিও ফরওয়ার্ড করে বটে
      পাঠালেও অটোমেটিক আপলোড হয়ে যায়।
    - বট কোনো গ্রুপে থাকলে, ওই গ্রুপে অ্যাডমিন ভিডিও দিলে/
      ফরওয়ার্ড করলেও অটো জমা হয় (BotFather-এ privacy mode
      বন্ধ থাকতে হবে, না হলে বট গ্রুপের মেসেজ দেখতে পায় না)।
    - একই ভিডিও আবার দিলে ডুপ্লিকেট হয় না — আগের নম্বর জানিয়ে দেয়।
    - অন্য কেউ প্রাইভেটে ভিডিও পাঠালে জানিয়ে দেওয়া হয়,
      গ্রুপে পাঠালে চুপচাপ উপেক্ষা করা হয়।
    """
    message = update.message
    if message is None or update.effective_user is None:
        return
    chat_type = message.chat.type if message.chat else "private"
    in_group = chat_type in ("group", "supergroup")
    user_id = update.effective_user.id
    if not in_group:
        track_user(update.effective_user)
    if not is_admin(user_id):
        if in_group:
            return  # গ্রুপে অন্যের ভিডিও — চুপ থাকো, জমাও কোরো না
        _reply_bg(message,
            "🙏 দুঃখিত, শুধু অ্যাডমিনই এই বটে ভিডিও আপলোড করতে পারে।\n"
            "তুমি \"🎬 ভিডিও দেখুন\" → ▶️ প্লে করুন চাপ দিয়ে ভিডিও দেখতে পারো, আর ভিডিওর "
            "লিংক পাঠালে ডাউনলোড করে দেব।",
            reply_markup=main_menu(user_id),
        )
        return
    duration = file_size = None
    thumb_file_id = ""
    if message.video is not None:
        file_id = message.video.file_id
        file_unique_id = message.video.file_unique_id
        duration = getattr(message.video, "duration", None)
        file_size = getattr(message.video, "file_size", None)
        _thumb = getattr(message.video, "thumbnail", None)
        thumb_file_id = getattr(_thumb, "file_id", "") or ""
    elif message.document is not None:
        file_id = message.document.file_id
        file_unique_id = message.document.file_unique_id
        file_size = getattr(message.document, "file_size", None)
        _thumb = getattr(message.document, "thumbnail", None)
        thumb_file_id = getattr(_thumb, "file_id", "") or ""
    else:
        return
    forwarded = (
        getattr(message, "forward_origin", None) is not None
        or getattr(message, "forward_date", None) is not None
    )
    if forwarded or in_group:
        # শেয়ার করা ভিডিও: সোর্স গ্রুপের ইনফো বাদ দিয়ে পরিষ্কার নাম।
        title = caption_title(message.caption)
    else:
        title = (message.caption or "").strip()
        if title.startswith("/"):
            title = ""
        title = title[:200]
    # Round3: handler শুধু হালকা job queue-তে রেখে ফেরে —
    # update/context ধরে শত শত task অপেক্ষা করে না। একটাই
    # worker batch করে save করে, তাই bulk share-ও দ্রুত হয়
    # আবার bot-ও freeze করে না। একটাও বাদ যায় না।
    _enqueue_upload({
        "bot": context.bot,
        "chat_id": message.chat_id,
        "message_id": message.message_id,
        "user_id": user_id,
        "in_group": in_group,
        "forwarded": forwarded,
        "file_id": file_id,
        "file_unique_id": file_unique_id,
        "title": title,
        "duration": duration,
        "file_size": file_size,
        "thumb_file_id": thumb_file_id,
        "extras": [],
    })


def _enqueue_upload(job):
    """Upload job queue-তে রাখো; একই ভিডিও queue-তে থাকলে
    duplicate job নয় — cleanup-এর জন্য extra হিসেবে যোগ হয়।"""
    global _upload_pending
    # Safety-net: save+cleanup-এর আগেই restart/crash হলে original
    # যেন চ্যাটে পড়ে না থাকে — ১০ মিনিট পর sweeper মুছবে। Save
    # ব্যর্থ হলে worker এই হিসাব সরিয়ে দেবে (আবার share করা যাবে)।
    if not job["in_group"]:
        queue_pending_deletes(
            job["chat_id"], [job["message_id"]], time.time() + 600)
    unique = job["file_unique_id"]
    if unique and unique in _upload_jobs_by_unique:
        _upload_jobs_by_unique[unique]["extras"].append(job)
        _upload_pending += 1
        logger.info(
            "upload enqueue duplicate-in-queue: chat=%s pending=%s",
            job["chat_id"], _upload_pending)
        return
    if unique:
        _upload_jobs_by_unique[unique] = job
    _upload_pending += 1
    _get_upload_queue().put_nowait(job)
    if _upload_pending == 1 or _upload_pending % 20 == 0:
        logger.info(
            "upload enqueue: chat=%s queue=%s pending=%s",
            job["chat_id"], _get_upload_queue().qsize(),
            _upload_pending)
    _ensure_upload_worker()


def _ensure_upload_worker():
    global _upload_worker_task
    if _upload_worker_task is None or _upload_worker_task.done():
        if _upload_worker_task is not None:
            exc = None
            if not _upload_worker_task.cancelled():
                exc = _upload_worker_task.exception()
            logger.warning(
                "upload worker restarted (previous done, exc=%s)", exc)
        _upload_worker_task = asyncio.ensure_future(_upload_worker())


async def _upload_worker():
    """একটাই upload worker: queue থেকে batch তুলে একবারে
    save + এক summary confirm + bulk cleanup।"""
    global _upload_pending, _upload_active
    queue = _get_upload_queue()
    while True:
        first = await queue.get()
        batch = [first]
        # Bulk share একসাথে আসে — ছোট্ট grace দিয়ে batch ভরো,
        # একটা মাত্র upload হলে দেরি মাত্র ০.২ সেকেন্ড।
        await asyncio.sleep(0.2)
        while len(batch) < 100:
            try:
                batch.append(queue.get_nowait())
            except asyncio.QueueEmpty:
                break
        # Batch নেওয়ার সাথে সাথে unique ছাড়ো: এরপর একই ভিডিও
        # আবার এলে সেটা নতুন job হবে (duplicate হিসেবে গণনা +
        # original cleanup হবে) — আগের মতো extras-এ আটকে থেকে
        # confirm/delete ছাড়া হারাবে না।
        for _job in batch:
            if _upload_jobs_by_unique.get(
                    _job["file_unique_id"]) is _job:
                del _upload_jobs_by_unique[_job["file_unique_id"]]
        _upload_active += len(batch)
        logger.info(
            "upload batch start: %s job(s) queue=%s pending=%s",
            len(batch), queue.qsize(), _upload_pending)
        try:
            for _attempt in range(6):
                try:
                    await _save_upload_batch(batch)
                    break
                except _UploadSaveTimeout:
                    # Save+fallback দুটোই ঝুলেছে — আবার চেষ্টা
                    # মানে আরো ঝুলে থাকা থ্রেড + queue আটকানো।
                    raise
                except Exception:
                    if _attempt == 5:
                        raise
                    logger.warning(
                        "upload batch retry %s/5 in 10s", _attempt + 1)
                    await asyncio.sleep(10)
        except Exception as exc:
            logger.warning("upload batch failed: %s", exc)
            # Save ব্যর্থ হলে original মুছো না — অ্যাডমিন আবার
            # share দিতে পারবে; জানিয়ে দাও।
            # Save ব্যর্থ: safety-net সরাও, original থাকুক যাতে
            # অ্যাডমিন আবার share দিতে পারে।
            for job in batch:
                if not job["in_group"]:
                    queue_forget_pending_deletes(
                        job["chat_id"],
                        [job["message_id"]] + [
                            e["message_id"] for e in job["extras"]
                            if not e["in_group"]])
            by_chat = {}
            for job in batch:
                by_chat.setdefault(job["chat_id"], job)
            for job in by_chat.values():
                try:
                    await asyncio.wait_for(
                        job["bot"].send_message(
                            chat_id=job["chat_id"],
                            text=(
                                f"📥 পেয়েছি {len(batch)}টা · ✅ নতুন সেভ "
                                f"0টা · ❌ ব্যর্থ {len(batch)}টা\n"
                                "❌ ভিডিও আপলোড হয়নি — আবার share দাও।")),
                        timeout=UPLOAD_CONFIRM_TIMEOUT)
                except Exception:
                    pass
        finally:
            done = 0
            for job in batch:
                done += 1 + len(job["extras"])
                unique = job["file_unique_id"]
                if _upload_jobs_by_unique.get(unique) is job:
                    del _upload_jobs_by_unique[unique]
                queue.task_done()
            _upload_active -= len(batch)
            _upload_pending -= done
            logger.info(
                "upload batch done: %s job(s), queue=%s pending=%s",
                len(batch), queue.qsize(), _upload_pending)


async def _save_upload_batch(batch):
    items = [(j["file_id"], j["title"], j["file_unique_id"],
              {"duration": j.get("duration"),
               "file_size": j.get("file_size"),
               "thumb_file_id": j.get("thumb_file_id") or ""})
             for j in batch]
    try:
        results = await asyncio.wait_for(
            asyncio.to_thread(add_videos_batch, items),
            timeout=UPLOAD_SAVE_TIMEOUT)
    except asyncio.TimeoutError:
        # Turso save ঝুলে আছে (স্লট লক/libsql call-এ timeout
        # নেই)। থ্রেডটা মারা যায় না, কিন্তু worker আটকে থাকবে
        # না: লোকাল queue-তে save করে confirm পাঠাও — লেখা/
        # কানেকশন ফিরলে sync হবে। ঝুলে থাকা থ্রেড পরে শেষ
        # হলে unique dedupe-এ একই ভিডিও দুইবার গণনা হবে না।
        logger.warning(
            "upload batch save timeout %ss — local queue fallback "
            "(jobs=%s)", UPLOAD_SAVE_TIMEOUT, len(batch))
        try:
            results = await asyncio.wait_for(
                asyncio.to_thread(_add_videos_local, items),
                timeout=UPLOAD_LOCAL_SAVE_TIMEOUT)
        except asyncio.TimeoutError:
            logger.warning(
                "upload batch local save timeout %ss — batch "
                "failed, worker next batch-e jabe (jobs=%s)",
                UPLOAD_LOCAL_SAVE_TIMEOUT, len(batch))
            raise _UploadSaveTimeout(
                "upload save + local fallback timeout")
    saved_new = sum(1 for _vid, _t, is_new in results if is_new)
    received = len(batch) + sum(len(j["extras"]) for j in batch)
    logger.info(
        "upload batch saved: received=%s jobs=%s new=%s duplicate=%s",
        received, len(batch), saved_new, received - saved_new)
    # নতুন ভিডিওর notification সাজাও (debounce — একটাই যাবে)।
    # Count শুধু সত্যি নতুন save হওয়া ভিডিওর — duplicate নয়।
    notify_scheduled = False
    for job, (video_id, title, is_new) in zip(batch, results):
        if is_new and schedule_new_video_notification(
                job["bot"], title):
            notify_scheduled = True
    if saved_new:
        logger.info(
            "upload notification scheduled: new=%s pending_titles=%s",
            saved_new, len(_pending_new_video_titles))
    notify_note = (
        "\n🔔 ১ মিনিট পর সব ইউজারকে নতুন ভিডিওর নোটিফিকেশন যাবে"
        " (একসাথে অনেক দিলে একটাই যাবে)।"
        if notify_scheduled else ""
    )
    # Chat অনুযায়ী এক summary + bulk cleanup।
    by_chat = {}
    for job, result in zip(batch, results):
        by_chat.setdefault(job["chat_id"], []).append((job, result))
        for extra in job["extras"]:
            by_chat.setdefault(extra["chat_id"], []).append(
                (extra, (result[0], result[1], False)))
    for chat_id, entries in by_chat.items():
        bot = entries[0][0]["bot"]
        message_ids = [job["message_id"] for job, _r in entries]
        new_entries = [(j, r) for j, r in entries if r[2]]
        dup_entries = [(j, r) for j, r in entries if not r[2]]
        in_group = entries[0][0]["in_group"]
        if len(entries) == 1 and not in_group:
            job, (video_id, title, is_new) = entries[0]
            if not is_new:
                text = (
                    "ℹ️ এই ভিডিওটা আগেই লিস্টে আছে, আবার যোগ করা হয়নি।\n\n"
                    f"🔢 নম্বর: #{video_display_no(video_id)}\n🎬 নাম: {title}")
            elif job["forwarded"]:
                text = (
                    f"✅ অটো আপলোড হয়ে গেছে!\n\n"
                    f"🔢 নম্বর: #{video_display_no(video_id)}\n🎬 নাম: {title}\n\n"
                    "এখন সবাই \"🎬 ভিডিও দেখুন\" → ▶️ প্লে করুন চাপ দিয়ে "
                    "এটা দেখতে পারবে।\n"
                    "নাম বদলাতে বা ডিলিট করতে ⚙️ অ্যাডমিন প্যানেল → "
                    "🎬 ভিডিও ম্যানেজ।" + notify_note)
            else:
                text = (
                    f"✅ ভিডিও জমা হয়েছে!\n\n"
                    f"🔢 নম্বর: #{video_display_no(video_id)}\n🎬 নাম: {title}\n\n"
                    "এখন সবাই \"🎬 ভিডিও দেখুন\" → ▶️ প্লে করুন চাপ দিয়ে "
                    "এটা দেখতে পারবে।\n"
                    "নাম বদলাতে বা ডিলিট করতে ⚙️ অ্যাডমিন প্যানেল → "
                    "🎬 ভিডিও ম্যানেজ।" + notify_note)
            try:
                await asyncio.wait_for(
                    _confirm_and_delete_upload(
                        bot, chat_id, message_ids, text,
                        reply_markup=main_menu(job["user_id"])),
                    timeout=UPLOAD_CONFIRM_TIMEOUT)
            except asyncio.TimeoutError:
                # Save হয়ে গেছে; confirm/cleanup ঝুললে worker
                # আটকাবে না। Original-এর safety-net pending
                # delete রয়ে গেছে — sweeper পরে মুছবে।
                logger.warning(
                    "upload confirm timeout %ss chat=%s — worker "
                    "next batch-e jabe", UPLOAD_CONFIRM_TIMEOUT,
                    chat_id)
            continue
        lines = [
            f"📥 পেয়েছি {len(entries)}টা · ✅ নতুন সেভ "
            f"{len(new_entries)}টা · ℹ️ ডুপ্লিকেট বাদ "
            f"{len(dup_entries)}টা · ❌ ব্যর্থ 0টা"]
        if new_entries:
            ids = [video_display_no(r[0]) for _j, r in new_entries]
            if len(ids) == 1:
                lines.append(
                    f"✅ ভিডিও অটো আপলোড হয়ে গেছে: "
                    f"#{ids[0]} — {new_entries[0][1][1]}")
            else:
                lines.append(
                    f"✅ {len(ids)}টা ভিডিও অটো আপলোড হয়ে গেছে "
                    f"(#{min(ids)}–#{max(ids)})")
        # ডুপ্লিকেট সংখ্যা উপরের হিসাবের লাইনেই আছে।
        text = "\n".join(lines) + (notify_note if new_entries else "")
        if in_group:
            sent = False
            for attempt in range(3):
                try:
                    await asyncio.wait_for(
                        bot.send_message(chat_id=chat_id, text=text),
                        timeout=UPLOAD_CONFIRM_TIMEOUT)
                    sent = True
                    break
                except Exception as exc:
                    logger.warning(
                        "upload group confirm failed attempt=%s: %s",
                        attempt + 1, exc)
                    await asyncio.sleep(1 + attempt)
            logger.info(
                "upload confirm %s: chat=%s group messages=%s",
                "sent" if sent else "FAILED", chat_id, len(message_ids))
        else:
            try:
                await asyncio.wait_for(
                    _confirm_and_delete_upload(
                        bot, chat_id, message_ids, text,
                        reply_markup=main_menu(
                            entries[0][0]["user_id"])),
                    timeout=UPLOAD_CONFIRM_TIMEOUT)
            except asyncio.TimeoutError:
                logger.warning(
                    "upload confirm timeout %ss chat=%s — worker "
                    "next batch-e jabe", UPLOAD_CONFIRM_TIMEOUT,
                    chat_id)

# ---------------- অ্যাডমিন প্যানেল ----------------

def _live_user_count():
    """মোট user এখনই: export-এর union-ই (Turso cache + লোকাল
    queue + মেমরি seen + track queue), duplicate বাদে।
    Cache না থাকলে None — ভুল/আটকে থাকা হিসাব নয়।"""
    global _cached_user_count, _user_ids_cache
    if _user_ids_cache is None and not _seen_users:
        try:
            if not _local_user_rows():
                return None
        except Exception:
            return None
    _user_ids_cache = _union_user_ids(_user_ids_cache or [])
    _merge_local_users()
    _cached_user_count = len(_user_ids_cache)
    return _cached_user_count


def _stats_counts():
    """ইউজার + pending সংখ্যা প্রতিবার live: user union থেকে,
    pending লোকাল ফাইল থেকে সরাসরি। পুরনো cache-এর হিসাব
    (যেমন ৯১৭৮-এ আটকে থাকা) আর ফেরত যাবে না।
    অজানা হলে _CacheNotReady।"""
    global _cached_user_count
    global _last_known_pending_count, _last_known_pending_at
    try:
        _flush_pending_ops_once()
    except Exception:
        pass
    prow = _local_rows("SELECT COUNT(*) FROM pending_deletes")
    pending_local = int(prow[0][0]) if prow else 0
    live = _live_user_count()
    if live is not None:
        _last_known_pending_count = pending_local
        _last_known_pending_at = time.time()
        return live, pending_local
    conn = db_connect()
    try:
        row = conn.execute(
            "SELECT COUNT(*) FROM users").fetchone()
    except Exception:
        if _last_known_pending_count is not None:
            raise _CacheNotReady("users not loaded")
        raise
    finally:
        conn.close()
    if not _db_authoritative():
        raise _CacheNotReady("turso unreachable")
    _cached_user_count = int(row[0]) if row else 0
    _merge_local_users()
    result = (_cached_user_count, pending_local)
    _cached_user_count = result[0]
    _last_known_pending_count = result[1]
    _last_known_pending_at = time.time()
    return result


def _build_stats_text():
    # থ্রেডে চলে: সব হিসাব live। Video load ব্যর্থ হলেও শেষ
    # জানা ভিডিও/ভিউ দিয়ে বাকি সব (user/active/download/
    # pending) নতুন হিসাবেই দেখাও — পুরনো লেখা আটকে নয়।
    try:
        total_videos, total_views = get_video_stats_sync()
    except Exception as exc:
        logger.warning("stats video load failed (%s) — "
                       "last known diye cholche", exc)
        total_videos, total_views = get_video_stats()
    if total_videos is None:
        total_videos = _last_known_video_total
    if total_views is None:
        total_views = _last_known_total_views
    if total_videos is None or total_views is None:
        raise _CacheNotReady("videos not loaded")
    total_users, pending_count = _stats_counts()
    _load_total_downloads()
    now = time.time()
    active_5m = active_1h = 0
    for t in list(_last_active.values()):
        age = now - t
        if age <= 300:
            active_5m += 1
        if age <= 3600:
            active_1h += 1
    return (
        f"📊 {BOT_NAME} — Stats\n\n"
        f"👥 মোট ইউজার: {total_users}\n"
        f"🟢 এখন Use করছে (শেষ ৫ মিনিটে): {active_5m} জন\n"
        f"🕐 শেষ ১ ঘণ্টায় Use করেছে: {active_1h} জন\n"
        f"🎬 মোট ভিডিও: {total_videos}\n"
        f"👁 মোট ভিউ: {total_views}\n"
        f"📥 মোট ভিডিও ডাউনলোড হয়েছে: {_total_downloads}\n"
        f"💾 সংরক্ষণ: {db_storage_label()}\n"
        f"🗑 অটো-ডিলিটের অপেক্ষায়: {pending_count}টা মেসেজ"
    )


def live_users_text():
    now = time.time()
    counts = [0, 0, 0, 0]
    for t in list(_last_active.values()):
        age = now - t
        for i, seconds in enumerate((300, 1800, 3600, 86400)):
            if age <= seconds:
                counts[i] += 1
    def count(seconds):
        return counts[(300, 1800, 3600, 86400).index(seconds)]
    return (
        "🟢 এখন কতজন বট Use করছে\n\n"
        f"⚡ শেষ ৫ মিনিটে: {count(300)} জন\n"
        f"🕐 শেষ ৩০ মিনিটে: {count(1800)} জন\n"
        f"🕑 শেষ ১ ঘণ্টায়: {count(3600)} জন\n"
        f"📅 শেষ ২৪ ঘণ্টায়: {count(86400)} জন\n\n"
        "ℹ️ বটে মেসেজ/বাটন চাপ দিলেই এখানে ধরা পড়ে।"
    )


def stats_text():
    # প্রতিবার fresh বানাও: user/active/ভিডিও/ভিউ/download/
    # pending — সব হিসাব চাপের মুহূর্তের। Cache-এর পুরনো লেখা
    # (৯১৭৮-এ আটকে থাকা) আর নয়। বানাতে ব্যর্থ হলে শেষ
    # লেখাটাই, তবে user হিসাব live দিয়ে বদলে।
    try:
        value = _build_stats_text()
    except Exception as exc:
        logger.warning("stats fresh build failed: %s", exc)
        with _admin_text_lock:
            hit = _admin_text_cache.get("stats")
        if not hit:
            return STATS_LOADING_TEXT
        value = hit[1]
        live = _live_user_count()
        if live is not None:
            value = re.sub(r"(👥 মোট ইউজার: )\d+",
                           rf"\g<1>{live}", value, count=1)
        return value
    with _admin_text_lock:
        _admin_text_cache["stats"] = (time.time(), value)
    return value


def _build_users_text():
    global _cached_user_count
    global _recent_users_cache, _recent_users_cache_at
    if (_recent_users_cache is not None
            and time.time() - _recent_users_cache_at < 20):
        total, rows = _recent_users_cache
        live = _live_user_count()
        if live is not None:
            total = live
    elif _user_ids_cache is not None:
        # Preload cache থাকলে আবার বড়/ঝুঁকির query নয় —
        # লোকাল মিশিয়ে cache থেকেই মোট + সাম্প্রতিক দাও।
        _merge_local_users()
        total = len(_user_ids_cache)
        _cached_user_count = total
        if _recent_users_cache is not None:
            rows = list(_recent_users_cache[1][:20])
        else:
            rows = [
                (uid, _seen_users.get(uid, ("", ""))[0],
                 _seen_users.get(uid, ("", ""))[1])
                for uid in _user_ids_cache[-20:]][::-1]
        _recent_users_cache = (total, rows)
        _recent_users_cache_at = time.time()
    else:
        conn = db_connect()
        try:
            raw = conn.execute(
                "SELECT user_id, username, first_name, "
                "(SELECT COUNT(*) FROM users) FROM users "
                "ORDER BY joined_at DESC, user_id DESC LIMIT 20"
            ).fetchall()
        finally:
            conn.close()
        if not _db_authoritative():
            if _recent_users_cache is not None:
                total, rows = _recent_users_cache
                _merge_local_users()
                total = _cached_user_count or total
            else:
                local = _local_user_rows()
                if not local:
                    raise _CacheNotReady("turso unreachable")
                total = len(local)
                rows = [(r[0], r[1], r[2]) for r in local[-20:]][::-1]
            if total == 0:
                return "❌ এখনো কোনো ইউজার নেই — কেউ বট ব্যবহার করেনি।"
            lines = [f"👥 মোট ইউজার: {total}\n", "সাম্প্রতিক ইউজার:"]
            for user_id, username, first_name in rows:
                name = f"@{username}" if username else (first_name or "")
                lines.append(f"<code>{user_id}</code> {esc(name)}")
            return "\n".join(lines)
        total = int(raw[0][3]) if raw else 0
        rows = [(r[0], r[1], r[2]) for r in raw]
        _recent_users_cache = (total, rows)
        _recent_users_cache_at = time.time()
        _cached_user_count = total
    if total == 0:
        return "❌ এখনো কোনো ইউজার নেই — কেউ বট ব্যবহার করেনি।"
    lines = [f"👥 মোট ইউজার: {total}\n", "সাম্প্রতিক ইউজার:"]
    for user_id, username, first_name in rows:
        name = f"@{username}" if username else (first_name or "")
        lines.append(f"<code>{user_id}</code> {esc(name)}")
    return "\n".join(lines)


def users_text():
    return _cached_admin_text("users", _build_users_text)


def admin_videos_text_markup(page=0):
    rows, total = get_videos_page(page)
    if total == 0 and _last_known_video_total:
        # জানা হিসাব থাকতে 0 দেখিও না — loading/পুরনো screen।
        raise _CacheNotReady("videos load hoyni")
    if total == 0:
        return (
            "🎬 এখনো কোনো ভিডিও আপলোড করা হয়নি।\n"
            "বটে ভিডিও পাঠালেই জমা হয়ে যাবে (ক্যাপশনে নাম লিখো)।",
            None,
        )
    total_pages = (total + PAGE_SIZE - 1) // PAGE_SIZE
    lines = [f"🎬 ভিডিও ম্যানেজ (মোট {total}টা, পেজ {page + 1}/{total_pages}):\n"]
    buttons = []
    for video_id, title, views in rows:
        lines.append(f"#{video_id} — {short_title(title, 80)} (👁 {views} ভিউ)")
        buttons.append(
            [
                InlineKeyboardButton(
                    f"✏️ নাম বদল #{video_id}",
                    callback_data=f"edittitle:{video_id}",
                ),
                InlineKeyboardButton(
                    f"🗑 ডিলিট #{video_id}",
                    callback_data=f"del:{video_id}",
                ),
            ]
        )
    nav = []
    if page > 0:
        nav.append(
            InlineKeyboardButton("⬅️ আগের", callback_data=f"admin:videos:{page - 1}")
        )
    if page < total_pages - 1:
        nav.append(
            InlineKeyboardButton("পরের ➡️", callback_data=f"admin:videos:{page + 1}")
        )
    if nav:
        buttons.append(nav)
    return "\n".join(lines), InlineKeyboardMarkup(buttons)


def ad_links_text_markup():
    links = get_ad_links()
    buttons = [
        [
            InlineKeyboardButton(
                "➕ নতুন লিংক যোগ করুন", callback_data="admin:addad"
            )
        ]
    ]
    if not links and _last_known_ad_link_total:
        raise _CacheNotReady("ad_links load hoyni")
    if not links:
        return (
            "🔗 অ্যাড লিংক ম্যানেজ\n\n"
            "এখনো কোনো অ্যাড লিংক যোগ করা হয়নি।\n"
            "লিংক না থাকলে ভিডিও সরাসরি খুলে যায়, অ্যাড দেখায় না।\n\n"
            "যত খুশি লিংক যোগ করা যাবে — ভিডিও চালু করার আগে "
            "ঘুরিয়ে ঘুরিয়ে একটা করে দেখাবে।",
            InlineKeyboardMarkup(buttons),
        )
    lines = [
        f"🔗 অ্যাড লিংক ম্যানেজ (মোট {len(links)}টা)\n",
        "ভিডিও চালু করার আগে ঘুরিয়ে ঘুরিয়ে একটা করে দেখায়:\n",
    ]
    for number, (link_id, url) in enumerate(links, start=1):
        lines.append(f"{number}. {url}")
        buttons.append(
            [
                InlineKeyboardButton(
                    f"🗑 ডিলিট {number} নম্বর লিংক",
                    callback_data=f"delad:{link_id}",
                )
            ]
        )
    return "\n".join(lines), InlineKeyboardMarkup(buttons)



def admins_text_markup():
    buttons = [
        [InlineKeyboardButton("➕ নতুন অ্যাডমিন যোগ করুন", callback_data="admin:addadmin")],
    ]
    for uid in extra_admin_ids():
        buttons.append([InlineKeyboardButton(
            f"🗑 বাদ দিন: {uid}", callback_data=f"admin:deladmin:{uid}"
        )])
    buttons.append([InlineKeyboardButton("⬅️ অ্যাডমিন প্যানেল", callback_data="admin:panel")])
    return admins_list_text(), InlineKeyboardMarkup(buttons)


ADMIN_PANEL_TEXT = (
    "⚙️ অ্যাডমিন প্যানেল\n\n"
    "🎬 ভিডিও দিতে বটে ভিডিও পাঠাও, ক্যাপশনে নাম লিখো।\n"
    "সবকিছু এখান থেকেই বদলানো যাবে — কোড আবার আপলোড লাগবে না।\n"
    "🔔 নতুন ভিডিও দিলে সব ইউজারকে নোটিফিকেশন যায় — "
    "নিচের বাটনে চাপ দিয়ে চালু/বন্ধ করা যাবে।"
)


def _panel_setting_int(key, default, low, high):
    try:
        return max(low, min(high, int(get_setting_cached_only(
            key, str(default)))))
    except (TypeError, ValueError):
        return default


def _build_admin_panel_markup():
    # শুধু মেমরির settings থেকে — DB query কখনো নয়, তাই
    # event loop-এ বানালেও একমাত্র Turso স্লটের লাইনে আটকায় না।
    notify_state = (
        "চালু ✅"
        if get_setting_cached_only("new_video_notify", "1") != "0"
        else "বন্ধ ❌"
    )
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("🔗 অ্যাড লিংক ম্যানেজ", callback_data="admin:adlinks")],
            [InlineKeyboardButton("📢 অফিসিয়াল Channel বদলাও", callback_data="admin:channellink")],
            [InlineKeyboardButton(
                f"🔔 নতুন ভিডিও নোটিফিকেশন: {notify_state}",
                callback_data="admin:notifytoggle",
            )],
            [InlineKeyboardButton("🎬 ভিডিও ম্যানেজ", callback_data="admin:videos:0")],
            [InlineKeyboardButton(
                f"🗑 অটো-ডিলিট সময়: {_panel_setting_int('auto_remove_seconds', VIDEO_AUTO_REMOVE_SECONDS, 30, 3600) // 60} মিনিট",
                callback_data="admin:autodelete",
            )],
            [InlineKeyboardButton(
                f"⏳ অ্যাডের পর ভিডিও: {_panel_setting_int('ad_delay_seconds', VIDEO_AD_DELAY_SECONDS, 0, 60)} সেকেন্ড",
                callback_data="admin:addelay",
            )],
            [InlineKeyboardButton(
                f"🎬 একবারে ভিডিও: {_panel_setting_int('video_batch_size', VIDEO_BATCH_SIZE, 10, 100)}টা (New/Old)",
                callback_data="admin:batchsize",
            )],
            [InlineKeyboardButton("📊 Stats", callback_data="admin:stats")],
            [InlineKeyboardButton("🟢 এখন কতজন Use করছে", callback_data="admin:liveusers")],
            [InlineKeyboardButton("👥 Users", callback_data="admin:users")],
            [InlineKeyboardButton("📢 Broadcast", callback_data="admin:broadcast")],
            [InlineKeyboardButton(
                "📢 সবাইকে নতুন ভিডিওর খবর দাও",
                callback_data="admin:newvideonotify",
            )],
            [InlineKeyboardButton("🗑 শেষ Broadcast ডিলিট", callback_data="admin:delbroadcast")],
            [InlineKeyboardButton("💾 Backup (ভিডিও + অ্যাড লিংক)", callback_data="admin:backup")],
            [InlineKeyboardButton("👥 অ্যাডমিন ম্যানেজ", callback_data="admin:admins")],
            [InlineKeyboardButton("❓ কমান্ডের তালিকা", callback_data="admin:help")],
        ]
    )


def _rebuild_panel_cache():
    global _panel_cache
    markup = _build_admin_panel_markup()
    with _panel_cache_lock:
        _panel_cache = (ADMIN_PANEL_TEXT, markup)
    return _panel_cache


def _refresh_panel_cache_bg():
    global _panel_refreshing
    with _panel_cache_lock:
        if _panel_refreshing:
            return
        _panel_refreshing = True
    def _run():
        global _panel_refreshing
        try:
            _load_settings_cache()
            _rebuild_panel_cache()
        except Exception as exc:
            logger.warning("panel cache refresh failed: %s", exc)
        finally:
            with _panel_cache_lock:
                _panel_refreshing = False
    threading.Thread(target=_run, daemon=True).start()


def _invalidate_panel_cache():
    global _panel_cache
    with _panel_cache_lock:
        _panel_cache = None
    _refresh_panel_cache_bg()


def admin_panel_cached():
    """(text, markup) সাথে সাথে — cache থাকলে সেটাই, না থাকলে
    মেমরির settings দিয়ে এখনই বানানো (DB ছাড়া), আর পেছনে
    আসল settings লোড হয়ে cache নতুন হয়।"""
    with _panel_cache_lock:
        hit = _panel_cache
    if hit is not None:
        return hit
    _refresh_panel_cache_bg()
    return _rebuild_panel_cache()


def admin_panel_markup():
    return admin_panel_cached()[1]


def _drop_admin_screen(prefix):
    for key in [k for k in list(_admin_screen_cache)
                if k.startswith(prefix)]:
        _admin_screen_cache.pop(key, None)


def _rebuild_admin_screens():
    """Videos/adlinks/admins screen আগেই বানিয়ে রাখো (সবই
    মেমরি cache থেকে, একটাই থ্রেডে পরপর — parallel DB নয়)।"""
    builders = (
        ("videos:0", lambda: admin_videos_text_markup(0)),
        ("adlinks", ad_links_text_markup),
        ("admins", admins_text_markup),
    )
    for key, builder in builders:
        try:
            _admin_screen_cache[key] = builder()
        except Exception as exc:
            logger.warning("admin screen %s failed: %s", key, exc)


async def _admin_screen(key, builder, *args):
    """Cache থাকলে সাথে সাথে, না থাকলে thread-এ বানিয়ে cache-এ রাখো।"""
    hit = _admin_screen_cache.get(key)
    if hit is not None:
        return hit
    try:
        result = await asyncio.to_thread(builder, *args)
    except Exception as exc:
        logger.warning("admin screen %s not ready: %s", key, exc)
        return ("⏳ হিসাব লোড হচ্ছে — একটু পরে আবার চাপ দাও।",
                InlineKeyboardMarkup([[
                    InlineKeyboardButton(
                        "⬅️ অ্যাডমিন প্যানেল",
                        callback_data="admin:panel")]]))
    _admin_screen_cache[key] = result
    return result


async def show_admin_panel(send_func, chat_id=None):
    """প্যানেল পাঠাও — কখনো চুপচাপ হারাবে না।

    আগে pool ভরা থাকলে (album/broadcast/delete-এ ৩২টা
    connection শেষ) pool_timeout-এ panel মরে যেত, retry
    ছিল শুধু flood-এর জন্য — অ্যাডমিন ২০ বার চাপলেও জবাব
    আসত না। এখন network/pool সমস্যায় কয়েকবার আবার চেষ্টা,
    আর একই চ্যাটে পাঠানো চললে duplicate চাপ বাদ (২০টা
    প্যানেল একসাথে আসবে না)।"""
    if chat_id is not None:
        if chat_id in _panel_inflight:
            return
        _panel_inflight.add(chat_id)
    try:
        text, markup = admin_panel_cached()
        for attempt in range(6):
            try:
                await send_func(text, reply_markup=markup)
                return
            except Exception as exc:
                if _is_blocked_error(exc):
                    return
                wait = getattr(exc, "retry_after", None)
                if wait is not None and attempt < 5:
                    await asyncio.sleep(min(float(wait) + 0.5, 30))
                    continue
                if (_is_network_error(exc)
                        or "pool" in type(exc).__name__.lower()
                        or "pool" in str(exc).lower()
                        or "timed out" in str(exc).lower()) and attempt < 5:
                    await asyncio.sleep(0.5 * (attempt + 1))
                    continue
                logger.warning("admin panel send failed: %s", exc)
                return
    finally:
        if chat_id is not None:
            _panel_inflight.discard(chat_id)


def admin_help_text():
    return (
        "⚙️ অ্যাডমিন কমান্ড:\n\n"
        "🎬 ভিডিও আপলোড: বটে ভিডিও পাঠাও, ক্যাপশনে নাম লিখো।\n"
        "↪️ অন্য গ্রুপ/চ্যানেল থেকে ভিডিও ফরওয়ার্ড করে বটে পাঠালেও "
        "অটো আপলোড হয়ে যাবে। বট কোনো গ্রুপে থাকলে সেখানে তুমি "
        "ভিডিও দিলেও অটো জমা হবে। একই ভিডিও আবার দিলে "
        "ডুপ্লিকেট হবে না।\n"
        "⚙️ /admin — অ্যাডমিন প্যানেল\n"
        "🔗 /setad <লিংক> — নতুন অ্যাড লিংক তালিকায় যোগ করো\n"
        "🔗 /setad off — সব অ্যাড লিংক মুছে অ্যাড বন্ধ করো\n"
        "🎬 /videos — ভিডিও ম্যানেজ (ভিউ, নাম বদল, ডিলিট)\n"
        "📊 /stats — মোট ইউজার, ভিডিও, ভিউ, ডাউনলোড\n"
        "👥 /users — ইউজার তালিকা\n"
        "📣 /broadcast <লেখা> — সব ইউজারকে মেসেজ\n"
        "🔔 নতুন ভিডিও আপলোড হলেই সব ইউজারকে অটোমেটিক "
        "নোটিফিকেশন যায় (একসাথে অনেক দিলে ১ মিনিট পর একটাই, "
        "কয়টা ভিডিও লিখে)। চালু/বন্ধ: ⚙️ অ্যাডমিন প্যানেল → "
        "🔔 নতুন ভিডিও নোটিফিকেশন বাটন।\n"
        "💾 /backup বা /exportvideos — ভিডিও + অ্যাড লিংকের ব্যাকআপ ফাইল\n"
        "💾 /importvideos — ব্যাকআপ ফাইল থেকে ভিডিও ফিরিয়ে আনো\n"
        "💾 /exportusers — ইউজার লিস্ট ফাইল নাও\n"
        "💾 /importusers — ইউজার লিস্ট ফিরিয়ে আনো"
    )


async def do_broadcast(bot, text):
    """সব ইউজারকে মেসেজ পাঠাও — দ্রুত, কিন্তু বাটনের জবাব আগে।

    ১৫টা সমান্তরাল পাঠানো + ~২৪/সেকেন্ড rate limit: ৪৫০০
    ইউজারে ~৩-৪ মিনিটে শেষ (আগে semaphore ৩ আর প্রতি
    ইউজারে interactive-অপেক্ষায় দশের পর দশ মিনিট লাগত)।
    Telegram সীমা ~৩০/সেকেন্ড, তাই ২৪-এ বেঁধে বাটনের
    জবাবের জন্য জায়গা রাখা হয়। অ্যাডমিনরা তালিকার আগে —
    খবরটা অ্যাডমিন নিজে সবার আগে দেখতে পায়। Flood limit
    এলে retry_after মেনে আবার চেষ্টা। Returns (sent, failed)।
    """
    user_ids = await asyncio.to_thread(get_all_user_ids)
    # অ্যাডমিন আগে, বাকিরা আগের ক্রমেই।
    try:
        user_set = set(user_ids)
        admins = [a for a in all_admin_ids() if a in user_set]
    except Exception:
        admins = []
    if admins:
        admin_set = set(admins)
        user_ids = admins + [u for u in user_ids if u not in admin_set]
    sent = 0
    failed = 0
    blocked_ids = []
    other_failed = 0
    sem = _get_broadcast_semaphore()
    batch_id = int(time.time() * 1000)
    sent_refs = []
    started = time.time()
    logger.info("broadcast start: %s user(s)", len(user_ids))

    async def _send(uid):
        nonlocal sent, failed, other_failed
        for attempt in range(3):
            # মাঝপথে bulk share এলে broadcast থামে, upload আগে।
            await _wait_for_uploads_to_drain()
            await _broadcast_rate_limiter.acquire()
            try:
                async with sem:
                    msg = await bot.send_message(chat_id=uid, text=text)
            except Exception as exc:
                if _is_blocked_error(exc):
                    # ব্লক করা ইউজার: চিহ্ন দিয়ে রাখো, পরের
                    # broadcast-এ আর চেষ্টাই হবে না। প্রতি
                    # ইউজারের লগ নয় — শেষে এক লাইনে হিসাব।
                    blocked_ids.append(uid)
                    failed += 1
                    return
                wait = getattr(exc, "retry_after", None)
                if wait and attempt < 2:
                    # ঘুম semaphore-এর বাইরে — অন্য পাঠানো চলুক।
                    await asyncio.sleep(float(wait) + 1)
                    continue
                if _is_network_error(exc) and attempt < 2:
                    await asyncio.sleep(1 + attempt)
                    continue
                failed += 1
                other_failed += 1
                return
            sent_refs.append((batch_id, uid, msg.message_id))
            sent += 1
            if sent % 500 == 0:
                logger.info(
                    "broadcast progress: %s/%s sent (%.0fs)",
                    sent, len(user_ids), time.time() - started,
                )
            return

    for i in range(0, len(user_ids), 20):  # round8: 50 task একসাথে নয়
        # প্রতি ইউজারে নয়, chunk-এ একবার ছোট্ট বিরতি:
        # বাটনের জবাব বাকি থাকলে সেটা আগে যাক।
        # অনেক bulk upload pending থাকলে broadcast সরে
        # দাঁড়ায় — upload save আগে, তারপর broadcast।
        await _wait_for_uploads_to_drain()
        await _yield_to_interactive(max_wait=0.5)
        await asyncio.gather(
            *(_send(uid) for uid in user_ids[i:i + 20]))
    logger.info(
        "broadcast done: sent %s, failed %s, %.0fs",
        sent, failed, time.time() - started,
    )
    if blocked_ids:
        pruned = await asyncio.to_thread(mark_users_blocked, blocked_ids)
        logger.info(
            "broadcast: %s blocked user(s) pruned, %s other failure(s)",
            pruned, other_failed,
        )
    elif other_failed:
        logger.warning("broadcast: %s send failure(s)", other_failed)
    if sent_refs:
        def _save_refs():
            with _local_lock:
                lc = _local_conn_get()
                lc.executemany(
                    "INSERT INTO broadcast_messages VALUES (?, ?, ?)",
                    sent_refs)
                lc.commit()
        try:
            await asyncio.to_thread(_save_refs)
        except Exception as exc:
            logger.warning("broadcast refs save failed: %s", exc)
    return sent, failed


async def delete_last_broadcast(bot):
    """শেষ broadcast-এর সব মেসেজ সবার চ্যাট থেকে ডিলিট করো।"""
    def _load():
        row = _local_rows(
            "SELECT MAX(batch_id) FROM broadcast_messages")
        if not row or row[0][0] is None:
            return None, []
        refs = _local_rows(
            "SELECT chat_id, message_id FROM broadcast_messages "
            "WHERE batch_id = ?", (row[0][0],))
        return row[0][0], refs

    batch_id, refs = await asyncio.to_thread(_load)
    if not refs:
        return 0, 0
    deleted = 0
    failed = 0
    by_chat = {}
    for chat_id, message_id in refs:
        by_chat.setdefault(chat_id, []).append(message_id)
    sem = _get_delete_semaphore()

    failed_refs = []

    async def _del_chat(chat_id, ids):
        nonlocal deleted, failed
        await _yield_to_interactive()
        async with sem:
            bad = await _bulk_delete(bot, chat_id, ids)
        deleted += len(ids) - len(bad)
        failed += len(bad)
        failed_refs.extend((chat_id, mid) for mid in bad)

    chats = list(by_chat.items())
    _idx = 0

    async def _del_worker():
        nonlocal _idx
        while _idx < len(chats):
            chat_id, ids = chats[_idx]
            _idx += 1
            await _del_chat(chat_id, ids)

    await asyncio.gather(
        *(_del_worker() for _ in range(min(3, len(chats)))),
        return_exceptions=True,
    )

    def _clear():
        with _local_lock:
            lc = _local_conn_get()
            if not failed_refs:
                lc.execute(
                    "DELETE FROM broadcast_messages WHERE batch_id = ?",
                    (batch_id,))
            else:
                keep = set(failed_refs)
                gone = [r for r in refs if (r[0], r[1]) not in keep]
                lc.executemany(
                    "DELETE FROM broadcast_messages WHERE "
                    "batch_id = ? AND chat_id = ? AND message_id = ?",
                    [(batch_id, c, m) for c, m in gone])
            lc.commit()

    try:
        await asyncio.to_thread(_clear)
    except Exception:
        pass
    return deleted, failed


_last_backup_video_count = None


def _union_video_rows():
    """Backup-এর ভিডিও: Turso/cache + local queue, duplicate
    বাদে (file_unique_id, না থাকলে file_id)। নতুন আপলোড
    local queue-তে থাকলেও backup-এ আসবেই।"""
    out, seen_unique, seen_file = [], set(), set()
    sources = []
    try:
        sources.append(get_all_videos())
    except Exception as exc:
        logger.warning("backup videos load failed: %s", exc)
        sources.append(list(_videos_cache or []))
    try:
        sources.append([tuple(r) for r in _local_video_rows()])
    except Exception as exc:
        logger.warning("backup local videos load failed: %s", exc)
    for rows in sources:
        for row in rows:
            video_id, file_id = row[0], row[1]
            title = row[2] if len(row) > 2 else ""
            views = row[3] if len(row) > 3 else 0
            added_at = row[4] if len(row) > 4 else ""
            unique = row[5] if len(row) > 5 else ""
            if unique and unique in seen_unique:
                continue
            if file_id and file_id in seen_file:
                continue
            if unique:
                seen_unique.add(unique)
            if file_id:
                seen_file.add(file_id)
            out.append((video_id, file_id, title, views,
                        added_at, unique or ""))
    return out


def build_backup_text():
    global _last_backup_video_count
    rows = _union_video_rows()
    _meta_map = _video_meta_map()
    videos = []
    for video_id, file_id, title, views, added_at, file_unique_id in rows:
        _m = _meta_map.get(
            _video_meta_key(file_unique_id, file_id)) or {}
        videos.append({
            "id": video_id,
            "file_id": file_id,
            "file_unique_id": file_unique_id,
            "title": title,
            "views": views,
            "added_at": added_at,
            "duration": _m.get("duration"),
            "file_size": _m.get("file_size"),
            "thumb_file_id": _m.get("thumb_file_id") or "",
        })
    ad_urls = []
    for _id, url in get_ad_links():
        if url and url not in ad_urls:
            ad_urls.append(url)
    try:
        for _id, url in _local_rows(
                "SELECT id, url FROM ad_links ORDER BY id"):
            if url and url not in ad_urls:
                ad_urls.append(url)
    except Exception:
        pass
    _last_backup_video_count = len(videos)
    logger.info(
        "backup build: videos=%s local_videos=%s ad_links=%s",
        len(videos),
        sum(1 for r in rows if r[0] is not None and r[0] < 0),
        len(ad_urls))
    data = {
        "videos": videos,
        "ad_links": ad_urls,
    }
    return (
        "# SM Video Bot Backup — ভিডিও + সব অ্যাড লিংক\n"
        "# ফিরিয়ে আনতে: এই ফাইলটায় রিপ্লাই দিয়ে /importvideos লিখো,\n"
        "# অথবা ফাইল পাঠানোর সময় ক্যাপশনে /importvideos লিখো।\n"
        + json.dumps(data, ensure_ascii=False, indent=1)
    )


async def send_backup(bot, chat_id):
    # JSON থ্রেডে; cache ঠান্ডা হলে সরাসরি ভরে — খালি backup নয়।
    try:
        backup_text = await asyncio.to_thread(build_backup_text)
    except Exception as exc:
        logger.warning("backup build failed: %s", exc)
        await bot.send_message(
            chat_id=chat_id,
            text="⏳ ভিডিওর হিসাব লোড হচ্ছে — একটু পরে আবার Backup চাপ দাও।")
        return
    total_videos = _last_backup_video_count
    if total_videos is None:
        total_videos, _views = get_video_stats()
    fd, tmp_path = tempfile.mkstemp(
        prefix="video_watch_backup_", suffix=".txt")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(backup_text)
    try:
        last_exc = None
        for _attempt in range(3):
            try:
                with open(tmp_path, "rb") as doc:
                    await bot.send_document(
                        chat_id=chat_id,
                        document=doc,
                        filename="video_watch_backup.txt",
                        caption=(
                            f"💾 ব্যাকআপ: {total_videos}টা ভিডিও + অ্যাড লিংক।\n"
                            "ফিরিয়ে আনতে ফাইলটায় রিপ্লাই দিয়ে /importvideos লিখো।"
                        ),
                    )
                last_exc = None
                break
            except Exception as exc:
                last_exc = exc
                logger.warning("backup send failed: %s", exc)
                await asyncio.sleep(2)
        if last_exc is not None:
            await bot.send_message(
                chat_id=chat_id,
                text="❌ ব্যাকআপ ফাইল পাঠানো যায়নি — আবার /exportvideos দাও।")
    finally:
        try:
            os.remove(tmp_path)
        except OSError:
            pass


def import_backup_data(data):
    """ব্যাকআপ ফিরিয়ে আনো — multi-values batch INSERT,
    সারি প্রতি Turso round-trip নয় (৪০০০ ভিডিও = ~৮০ query)।"""
    added = 0
    skipped = 0
    all_rows = get_all_videos()
    existing = {row[1] for row in all_rows}
    existing_unique = {row[5] for row in all_rows if row[5]}
    to_insert = []
    for item in data.get("videos", []):
        _store_video_meta(
            (item.get("file_unique_id") or "").strip(),
            (item.get("file_id") or "").strip(),
            item.get("duration"), item.get("file_size"),
            item.get("thumb_file_id") or "")
        file_id = (item.get("file_id") or "").strip()
        unique_id = (item.get("file_unique_id") or "").strip()
        if (not file_id or file_id in existing
                or (unique_id and unique_id in existing_unique)):
            skipped += 1
            continue
        to_insert.append((
            file_id, (item.get("title") or "")[:200],
            int(item.get("views") or 0), item.get("added_at") or "",
            unique_id))
        existing.add(file_id)
        if unique_id:
            existing_unique.add(unique_id)
        added += 1
    conn = db_connect()
    try:
        for k in range(0, len(to_insert), 50):
            chunk = to_insert[k:k + 50]
            marks = ",".join("(?, ?, ?, ?, ?)" for _ in chunk)
            flat = [v for row in chunk for v in row]
            conn.execute(
                "INSERT INTO videos "
                "(file_id, title, views, added_at, file_unique_id) "
                f"VALUES {marks}", flat)
        conn.commit()
    finally:
        conn.close()
    if added:
        _invalidate_videos_cache()
        _drop_admin_text_cache()
    urls = list(data.get("ad_links") or [])
    old_link = ((data.get("settings") or {}).get("ad_link") or "").strip()
    if old_link:
        urls.append(old_link)
    existing_urls = {url for _id, url in get_ad_links()}
    new_urls = []
    for url in urls:
        url = (url or "").strip()
        if url and url not in existing_urls:
            new_urls.append(url)
            existing_urls.add(url)
    if new_urls:
        now = datetime.now().isoformat(timespec="seconds")
        conn = db_connect()
        try:
            for k in range(0, len(new_urls), 100):
                chunk = new_urls[k:k + 100]
                marks = ",".join("(?, ?)" for _ in chunk)
                flat = [v for url in chunk for v in (url, now)]
                conn.execute(
                    f"INSERT INTO ad_links (url, added_at) VALUES {marks}",
                    flat)
            conn.commit()
        finally:
            conn.close()
        _invalidate_ad_links_cache()
        _drop_admin_screen("adlinks")
    return added, skipped


async def _answer_query_quiet(query, text=None):
    try:
        if text:
            await query.answer(text)
        else:
            await query.answer()
    except Exception:
        pass


async def _gate_in_background(bot, chat_id, prompt_message_id, batch_index):
    key = (chat_id, int(batch_index))
    if key in _gate_inflight:
        return
    _gate_inflight.add(key)
    try:
        await show_video_ad_gate(
            bot, chat_id, prompt_message_id, batch_index=batch_index
        )
    except Exception as exc:
        if _is_blocked_error(exc):
            if chat_id > 0:
                queue_mark_blocked([chat_id])
        elif not _is_network_error(exc):
            logger.warning("ad gate background failed: %s", exc)
    finally:
        _gate_inflight.discard(key)


async def _page_edit_in_background(query, total, page):
    if total is None:
        await _ensure_videos_loaded()
        total, _views = get_video_stats()
    key = (query.message.chat_id if query.message else 0, int(page))
    if key in _page_edit_inflight:
        return
    _page_edit_inflight.add(key)
    try:
        await query.edit_message_text(
            watch_buttons_text(total, page=page),
            reply_markup=watch_buttons_markup(total, page=page),
        )
    except Exception:
        pass
    finally:
        _page_edit_inflight.discard(key)


async def handle_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    track_user(query.from_user)
    data = query.data or ""
    chat_id = query.message.chat_id if query.message else query.from_user.id

    if data == "videos:unlock":
        # পুরনো আনলক বাটন: সব ভিডিও একসাথে, ৫ মিনিট পর
        # চ্যাটের কপি অটো-রিমুভ। আসল ভিডিও মোছে না।
        _spawn_interactive(_answer_query_quiet(query, "▶️ প্লে করুন হচ্ছে..."))
        prompt_message_id = (
            query.message.message_id if query.message else None
        )
        _spawn(start_video_watch_session(
            context.bot, chat_id, prompt_message_id
        ))
        return

    if data.startswith("videos:page:"):
        # Range বাটনের পেজ বদল — অ্যাড গেট নয়, শুধু একই
        # মেসেজে বাটনের পেজটা বদলে যায়।
        suffix = data.rsplit(":", 1)[1]
        if suffix == "current":
            _spawn_interactive(_answer_query_quiet(query))
            return
        try:
            page = max(0, int(suffix))
        except ValueError:
            page = 0
        _spawn_interactive(_answer_query_quiet(query))
        _spawn_interactive(_page_edit_in_background(query, None, page), "page-edit")
        return

    if (
        data in ("videos:new", "videos:play")
        or data.startswith(
            ("videos:old:", "videos:range:", "list:", "watch:", "play:"))
    ):
        # Range বাটন: videos:range:<n> — n=0 মানে ১–২০
        # (সবচেয়ে নতুন), n=1 মানে ২১–৪০, এভাবে সব ভিডিও।
        # পুরনো New/Old বাটনও আগের মতোই চলবে। প্রতিবারই
        # নতুন অ্যাড গেট আসবে, প্লে চেপে অ্যাড খুললেই
        # ৫ সেকেন্ড পর ওই range-এর ভিডিও এসে পড়বে।
        batch_index = 0
        if data.startswith(("videos:old:", "videos:range:")):
            try:
                batch_index = max(0, int(data.rsplit(":", 1)[1]))
            except ValueError:
                batch_index = 0
        # Handler সাথে সাথে ফেরে — answer আর gate পেছনে যায়,
        # তাই বাটনের ঘূর্ণি/পরের কমান্ড gate পাঠানোর লাইনে
        # আটকায় না। একই range বারবার চাপলে একটাই gate যায়।
        _spawn_interactive(_answer_query_quiet(query, "▶️ প্লে করুন হচ্ছে..."))
        prompt_message_id = (
            query.message.message_id if query.message else None
        )
        _spawn_interactive(_gate_in_background(
            context.bot, chat_id, prompt_message_id, batch_index
        ), "gate")
        return

    # এরপরের সবকিছু শুধু অ্যাডমিনের জন্য।
    if not is_admin(query.from_user.id):
        _spawn_interactive(_answer_query_quiet(
            query, "❌ শুধু অ্যাডমিনের জন্য।"))
        return

    # Admin panel-এর সব বাটন: answer সাথে সাথে, আসল কাজ
    # (DB পড়া/লেখা, Telegram edit/send, backup) পেছনে —
    # handler কোনো tab-এই আটকায় না। Awaiting অবস্থা আগেই
    # বসানো হয় যাতে পরের লেখা ঠিক জায়গায় যায়।
    _awaiting_by_action = {
        "admin:addadmin": "add_admin_id",
        "admin:autodelete": "auto_remove_minutes",
        "admin:addelay": "ad_delay_seconds",
        "admin:batchsize": "video_batch_size",
        "admin:addad": "ad_link",
        "admin:channellink": "channel_link",
        "admin:broadcast": "broadcast",
    }
    if data in _awaiting_by_action:
        context.user_data["awaiting"] = _awaiting_by_action[data]
    elif data.startswith("edittitle:"):
        try:
            context.user_data["awaiting"] = (
                f"edit_title:{int(data.split(':', 1)[1])}")
        except ValueError:
            pass
    _spawn_interactive(_answer_query_quiet(query))
    _spawn_interactive(_admin_callback_bg(update, context, data, chat_id), "admin-callback")
    return


async def _edit_quiet(query, text, reply_markup=None, parse_mode=None):
    """Admin edit; লেখা একই থাকলে Telegram error দেয় — সেটা
    চুপচাপ বাদ দাও, বাকি error লগে রাখো।"""
    try:
        await query.edit_message_text(
            text, reply_markup=reply_markup, parse_mode=parse_mode)
    except Exception as exc:
        if "not modified" not in str(exc).lower():
            logger.warning("admin edit failed: %s", exc)


async def _admin_callback_bg(update, context, data, chat_id):
    """Admin callback-এর আসল কাজ পেছনে — DB কাজ থ্রেডে,
    Telegram edit/send এখানে await হলেও handler আটকায় না।"""
    query = update.callback_query
    try:
        await _admin_callback_work(update, context, data, chat_id)
    except Exception as exc:
        logger.warning("admin callback %s failed: %s", data, exc)


async def _admin_callback_work(update, context, data, chat_id):
    query = update.callback_query
    if data.startswith("edittitle:"):
        try:
            video_id = int(data.split(":", 1)[1])
        except ValueError:
            await _send_quiet(context.bot, chat_id, "❌ ভিডিওটা পাওয়া যায়নি।")
            return
        row = await asyncio.to_thread(get_video, video_id)
        if row is None:
            context.user_data.pop("awaiting", None)
            await _send_quiet(context.bot, chat_id, "❌ এই ভিডিওটা আর নেই।")
            return
        context.user_data["awaiting"] = f"edit_title:{video_id}"
        await context.bot.send_message(
            chat_id=chat_id,
            text=(
                f"✏️ #{video_id} — এখনকার নাম: {row[2]}\n\n"
                "নতুন নামটা লিখে পাঠাও। বাতিল করতে লিখো: বাতিল"
            ),
        )
        return

    if data.startswith("del:") or data.startswith("delok:"):
        try:
            video_id = int(data.split(":", 1)[1])
        except ValueError:
            await _send_quiet(context.bot, chat_id, "❌ ভিডিওটা পাওয়া যায়নি।")
            return
        row = await asyncio.to_thread(get_video, video_id)
        if row is None:
            await _send_quiet(context.bot, chat_id, "❌ এই ভিডিওটা আগেই ডিলিট করা হয়েছে।")
            return
        title = row[2]
        if data.startswith("del:"):
            markup = InlineKeyboardMarkup(
                [
                    [
                        InlineKeyboardButton(
                            "🗑 হ্যাঁ, ডিলিট করো", callback_data=f"delok:{video_id}"
                        ),
                        InlineKeyboardButton(
                            "↩️ না, থাক", callback_data="admin:videos:0"
                        ),
                    ]
                ]
            )
            await _edit_quiet(query, 
                f"⚠️ সত্যিই ডিলিট করবে?\n\n🎬 #{video_id} — {title}",
                reply_markup=markup,
            )
            return
        await asyncio.to_thread(delete_video, video_id)
        _drop_admin_text_cache()
        _drop_admin_screen("videos:")
        pass  # answer আগেই গেছে, edit-এই খবর থাকে
        text, markup = await asyncio.to_thread(admin_videos_text_markup, 0)
        await _edit_quiet(query, 
            f"🗑 ডিলিট হয়েছে: #{video_id} — {title}\n\n{text}",
            reply_markup=markup,
        )
        return

    if data.startswith("delad:") or data.startswith("deladok:"):
        try:
            link_id = int(data.split(":", 1)[1])
        except ValueError:
            await _send_quiet(context.bot, chat_id, "❌ লিংকটা পাওয়া যায়নি।")
            return
        url = ""
        for existing_id, existing_url in await asyncio.to_thread(get_ad_links):
            if existing_id == link_id:
                url = existing_url
                break
        if not url:
            await _send_quiet(context.bot, chat_id, "❌ এই লিংকটা আগেই ডিলিট করা হয়েছে।")
            return
        if data.startswith("delad:"):
            markup = InlineKeyboardMarkup(
                [
                    [
                        InlineKeyboardButton(
                            "🗑 হ্যাঁ, ডিলিট করো",
                            callback_data=f"deladok:{link_id}",
                        ),
                        InlineKeyboardButton(
                            "↩️ না, থাক", callback_data="admin:adlinks"
                        ),
                    ]
                ]
            )
            await _edit_quiet(query, 
                f"⚠️ সত্যিই এই অ্যাড লিংকটা ডিলিট করবে?\n\n🔗 {url}",
                reply_markup=markup,
            )
            return
        await asyncio.to_thread(delete_ad_link, link_id)
        _drop_admin_screen("adlinks")
        pass  # answer আগেই গেছে
        text, markup = await asyncio.to_thread(ad_links_text_markup)
        await _edit_quiet(query, 
            f"🗑 ডিলিট হয়েছে: {url}\n\n{text}", reply_markup=markup
        )
        return

    if data.startswith("admin:"):
        action = data.split(":", 1)[1]
        if action == "panel":
            await _edit_quiet(query, 
                "⚙️ অ্যাডমিন প্যানেল", reply_markup=admin_panel_markup()
            )
        elif action == "admins":
            if not is_main_admin(query.from_user.id):
                await _edit_quiet(query, 
                    "👥 অ্যাডমিন ম্যানেজ শুধু মূল অ্যাডমিন করতে পারবে।\n"
                    "তুমি অতিরিক্ত অ্যাডমিন — বাকি সব প্যানেল কাজ করতে পারবে।",
                    reply_markup=admin_panel_markup(),
                )
            else:
                text, markup = await _admin_screen(
                    "admins", admins_text_markup)
                await _edit_quiet(query, text, reply_markup=markup)
        elif action == "addadmin":
            if not is_main_admin(query.from_user.id):
                await context.bot.send_message(
                    chat_id=chat_id,
                    text="❌ শুধু মূল অ্যাডমিন নতুন অ্যাডমিন যোগ করতে পারবে।",
                )
            else:
                context.user_data["awaiting"] = "add_admin_id"
                await context.bot.send_message(
                    chat_id=chat_id,
                    text=(
                        "➕ নতুন অ্যাডমিনের numeric Telegram ID লিখে পাঠাও।\n"
                        "দ্বিতীয় আইডি থেকে @userinfobot-এ /start দিলেই ID পাবে।\n"
                        "বাতিল করতে লিখো: বাতিল"
                    ),
                )
        elif action.startswith("deladmin:"):
            if not is_main_admin(query.from_user.id):
                await _edit_quiet(query, 
                    "❌ শুধু মূল অ্যাডমিন অ্যাডমিন বাদ দিতে পারবে।",
                    reply_markup=admin_panel_markup(),
                )
            else:
                _ok, msg = await asyncio.to_thread(remove_extra_admin, action.split(":", 1)[1])
                _drop_admin_screen("admins")
                text, markup = await _admin_screen(
                    "admins", admins_text_markup)
                await _edit_quiet(query, 
                    msg + "\n\n" + text, reply_markup=markup
                )
        elif action == "notifytoggle":
            enabled = get_setting_cached_only(
                "new_video_notify", "1") == "0"
            await asyncio.to_thread(set_new_video_notify, enabled)
            state = "চালু ✅" if enabled else "বন্ধ ❌"
            await _edit_quiet(query, 
                "⚙️ অ্যাডমিন প্যানেল\n\n"
                f"🔔 নতুন ভিডিও নোটিফিকেশন এখন: {state}\n"
                + (
                    "নতুন ভিডিও দিলে সব ইউজারকে নোটিফিকেশন যাবে।"
                    if enabled
                    else "নতুন ভিডিও দিলে আর নোটিফিকেশন যাবে না।"
                ),
                reply_markup=admin_panel_markup(),
            )
        elif action == "autodelete":
            context.user_data["awaiting"] = "auto_remove_minutes"
            await context.bot.send_message(
                chat_id=chat_id,
                text=(
                    f"🗑 এখন অটো-ডিলিট সময়: {_panel_setting_int('auto_remove_seconds', VIDEO_AUTO_REMOVE_SECONDS, 30, 3600) // 60} মিনিট\n\n"
                    "কত মিনিট পর চ্যাটের ভিডিও কপি মুছবে, শুধু সংখ্যাটা লিখে পাঠাও (যেমন: 5)।\n"
                    "বাতিল করতে লিখো: বাতিল"
                ),
            )
        elif action == "addelay":
            context.user_data["awaiting"] = "ad_delay_seconds"
            await context.bot.send_message(
                chat_id=chat_id,
                text=(
                    f"⏳ এখন অ্যাডের পর ভিডিও আসে: {_panel_setting_int('ad_delay_seconds', VIDEO_AD_DELAY_SECONDS, 0, 60)} সেকেন্ডে\n\n"
                    "কত সেকেন্ড পর ভিডিও আসবে, শুধু সংখ্যাটা লিখে পাঠাও (যেমন: 5)।\n"
                    "বাতিল করতে লিখো: বাতিল"
                ),
            )
        elif action == "batchsize":
            context.user_data["awaiting"] = "video_batch_size"
            await context.bot.send_message(
                chat_id=chat_id,
                text=(
                    f"🎬 এখন একবারে আসে: {_panel_setting_int('video_batch_size', VIDEO_BATCH_SIZE, 10, 100)}টা ভিডিও\n\n"
                    "New/Old এক চাপে কয়টা ভিডিও আসবে, শুধু সংখ্যাটা "
                    "লিখে পাঠাও (১০ থেকে ১০০, যেমন: 20)।\n"
                    "বাতিল করতে লিখো: বাতিল"
                ),
            )
        elif action == "liveusers":
            await _edit_quiet(query, 
                live_users_text(),
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("🔄 আবার দেখো", callback_data="admin:liveusers")],
                    [InlineKeyboardButton("⬅️ অ্যাডমিন প্যানেল", callback_data="admin:panel")],
                ]),
            )
        elif action == "stats":
            text = _admin_text_cached_only("stats")
            if text is None:
                text = await asyncio.to_thread(stats_text)
            await _edit_quiet(query, text)
        elif action.startswith("videos"):
            page = 0
            parts = action.split(":")
            if len(parts) > 1:
                try:
                    page = max(0, int(parts[1]))
                except ValueError:
                    page = 0
            text, markup = await _admin_screen(
                f"videos:{page}", admin_videos_text_markup, page)
            await _edit_quiet(query, text, reply_markup=markup)
        elif action == "users":
            text = _admin_text_cached_only("users")
            if text is None:
                text = await asyncio.to_thread(users_text)
            await _edit_quiet(query, text, parse_mode="HTML")
        elif action == "adlinks":
            text, markup = await _admin_screen(
                "adlinks", ad_links_text_markup)
            await _edit_quiet(query, text, reply_markup=markup)
        elif action == "addad":
            context.user_data["awaiting"] = "ad_link"
            try:
                total = len(_ad_links_cache) if _ad_links_cache is not None \
                    else len(await asyncio.to_thread(get_ad_links))
            except Exception:
                total = _last_known_ad_link_total
            total = total if total is not None else "লোড হচ্ছে"
            await context.bot.send_message(
                chat_id=chat_id,
                text=(
                    f"➕ নতুন অ্যাড লিংক যোগ করো (এখন মোট {total}টা আছে)\n\n"
                    "অ্যাডের ডাইরেক্ট লিংকটা পাঠাও (https:// দিয়ে শুরু)।\n"
                    "যত খুশি লিংক একে একে যোগ করা যাবে।\n"
                    "বাতিল করতে লিখো: বাতিল"
                ),
            )
        elif action == "channellink":
            context.user_data["awaiting"] = "channel_link"
            await context.bot.send_message(
                chat_id=chat_id,
                text=(
                    f"📢 এখনকার অফিসিয়াল Channel:\n{official_channel_link()}\n\n"
                    "নতুন channel-এর লিংকটা পাঠাও (https://t.me/... দিয়ে শুরু)।\n"
                    "বাতিল করতে লিখো: বাতিল"
                ),
            )
        elif action == "newvideonotify":
            try:
                total = len(await asyncio.to_thread(get_all_user_ids))
            except Exception:
                total = "লোড হচ্ছে"
            await _edit_quiet(
                query,
                "📢 সবাইকে নতুন ভিডিওর খবর পাঠাবে?\n\n"
                f"👥 মোট {total} জন ইউজার এই মেসেজটা পাবে।\n"
                "ভুল করে চাপ পড়লে বাতিল করো।",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton(
                        "✅ হ্যাঁ, পাঠাও",
                        callback_data="admin:newvideonotifyok")],
                    [InlineKeyboardButton(
                        "↩️ বাতিল", callback_data="admin:panel")],
                ]),
            )
        elif action == "newvideonotifyok":
            global _manual_notify_sending
            if _manual_notify_sending:
                await _send_quiet(
                    context.bot, chat_id,
                    "⏳ আগের খবরটা এখনো পাঠানো হচ্ছে — শেষ হলে জানাব।")
                return
            _manual_notify_sending = True
            await _send_quiet(
                context.bot, chat_id,
                "📢 নতুন ভিডিওর খবর সবাইকে পাঠানো হচ্ছে, পেছনে চলছে। "
                "শেষ হলে জানাব।")

            async def _bg_manual_notify():
                global _manual_notify_sending, _pending_new_video_since
                try:
                    pending_titles = list(_pending_new_video_titles)
                    _pending_new_video_titles.clear()
                    _pending_new_video_since = 0.0
                    if pending_titles:
                        notify_text = new_video_notification_text(
                            pending_titles)
                    else:
                        await _ensure_videos_loaded()
                        total_videos, _v = get_video_stats()
                        total_txt = (bn_num(total_videos)
                                     if total_videos is not None
                                     else "অনেক")
                        notify_text = (
                            "🎬 নতুন ভিডিও আপলোড হয়েছে!\n"
                            f"🎬 মোট {total_txt}টা ভিডিও আছে।\n\n"
                            "বটে ঢুকে 🎬 ভিডিও দেখুন চাপ দিলেই দেখতে পারবা।"
                        )
                    sent, failed = await do_broadcast(
                        context.bot, notify_text,
                    )
                    await context.bot.send_message(
                        chat_id=chat_id,
                        text=(
                            "📢 নতুন ভিডিওর খবর পাঠানো শেষ।\n\n"
                            f"✅ পাঠানো হয়েছে: {sent} জনকে\n"
                            f"❌ যায়নি: {failed} জনকে"
                        ),
                    )
                except Exception as exc:
                    logger.warning("manual new video notify failed: %s", exc)
                finally:
                    _manual_notify_sending = False

            asyncio.create_task(_bg_manual_notify())
        elif action == "delbroadcast":
            await context.bot.send_message(
                chat_id=chat_id,
                text="🗑 শেষ Broadcast ডিলিট হচ্ছে, পেছনে চলছে। শেষ হলে জানাব।",
            )

            async def _bg_del():
                deleted, failed = await delete_last_broadcast(context.bot)
                try:
                    if deleted == 0 and failed == 0:
                        txt = "ℹ️ ডিলিট করার মতো কোনো Broadcast পাওয়া যায়নি।"
                    else:
                        txt = (
                            f"🗑 Broadcast ডিলিট শেষ।\n\n"
                            f"✅ ডিলিট হয়েছে: {deleted} জনের চ্যাট থেকে\n"
                            f"❌ হয়নি: {failed} জনের"
                        )
                    await context.bot.send_message(chat_id=chat_id, text=txt)
                except Exception:
                    pass

            asyncio.create_task(_bg_del())
        elif action == "broadcast":
            context.user_data["awaiting"] = "broadcast"
            await context.bot.send_message(
                chat_id=chat_id,
                text=(
                    "📢 সব ইউজারকে যে মেসেজটা পাঠাতে চাও, সেটা লিখে পাঠাও।\n"
                    "বাতিল করতে লিখো: বাতিল"
                ),
            )
        elif action == "backup":
            await send_backup(context.bot, chat_id)
        elif action == "help":
            await _edit_quiet(query, admin_help_text())
        return



# ---------------- Admin commands ----------------

async def cmd_stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update.message.from_user.id):
        _reply_bg(update.message,"❌ শুধু অ্যাডমিন এই কমান্ড ব্যবহার করতে পারবে।")
        return
    text = _admin_text_cached_only("stats")
    if text is None:
        text = await asyncio.to_thread(stats_text)
    _reply_bg(update.message, text)


async def cmd_broadcast(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update.message.from_user.id):
        _reply_bg(update.message,"❌ শুধু অ্যাডমিন এই কমান্ড ব্যবহার করতে পারবে।")
        return
    text = " ".join(context.args).strip()
    if not text:
        _reply_bg(update.message,
            "ব্যবহার: /broadcast <মেসেজ>\nযেমন: /broadcast সবাইকে জানানো যাচ্ছে, বটে নতুন আপডেট এসেছে!"
        )
        return
    user_ids = await asyncio.to_thread(get_all_user_ids)
    if not user_ids:
        _reply_bg(update.message,"❌ এখনো কোনো ইউজার নেই — কেউ বট ব্যবহার করেনি।")
        return
    _reply_bg(update.message,
        f"📣 Broadcast শুরু হয়েছে ({len(user_ids)} জন), পেছনে পাঠানো হচ্ছে। শেষ হলে জানাব।"
    )
    admin_chat = update.message.chat_id

    async def _bg():
        sent, failed = await do_broadcast(context.bot, text)
        try:
            await context.bot.send_message(
                chat_id=admin_chat,
                text=f"📣 Broadcast শেষ।\n\n✅ পাঠানো হয়েছে: {sent} জনকে\n❌ যায়নি: {failed} জনকে",
            )
        except Exception:
            pass

    asyncio.create_task(_bg())


async def cmd_users(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update.message.from_user.id):
        _reply_bg(update.message,"❌ শুধু অ্যাডমিন এই কমান্ড ব্যবহার করতে পারবে।")
        return
    # ক্যাশ করা লেখাই — event loop-এ ডেটাবেস query নয়।
    text = _admin_text_cached_only("users")
    if text is None:
        text = await asyncio.to_thread(users_text)
    _reply_bg(update.message, text, parse_mode="HTML")


async def cmd_exportusers(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update.message.from_user.id):
        _reply_bg(update.message,"❌ শুধু অ্যাডমিন এই কমান্ড ব্যবহার করতে পারবে।")
        return
    user_ids = await asyncio.to_thread(get_all_user_ids, True)
    logger.info("exportusers: total=%s", len(user_ids))
    if not user_ids:
        _reply_bg(update.message,"❌ এখনো কোনো ইউজার নেই — এক্সপোর্ট করার মতো কিছু নেই।")
        return
    fd, tmp_path = tempfile.mkstemp(
        prefix="video_bot_users_", suffix=".txt")
    export_text = await asyncio.to_thread(
        lambda: "\n".join(str(uid) for uid in user_ids))
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(export_text)
    try:
        with open(tmp_path, "rb") as doc:
            await update.message.reply_document(
                document=doc,
                filename="video_bot_users.txt",
                caption=f"👥 মোট ইউজার: {len(user_ids)}",
            )
    finally:
        try:
            os.remove(tmp_path)
        except OSError:
            pass


async def cmd_importusers(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update.message.from_user.id):
        _reply_bg(update.message,"❌ শুধু অ্যাডমিন এই কমান্ড ব্যবহার করতে পারবে।")
        return
    doc = None
    reply = update.message.reply_to_message
    if reply is not None and reply.document is not None:
        doc = reply.document
    elif update.message.document is not None:
        doc = update.message.document
    if doc is None:
        _reply_bg(update.message,
            "ব্যবহার: ইউজার লিস্টের .txt ফাইলটায় রিপ্লাই দিয়ে /importusers লিখো, "
            "অথবা ফাইলটা পাঠানোর সময় ক্যাপশনে /importusers লিখো।"
        )
        return
    tmp_path = os.path.join(
        tempfile.gettempdir(), f"import_users_{doc.file_unique_id}.txt"
    )
    try:
        tg_file = await doc.get_file()
        await tg_file.download_to_drive(tmp_path)
        def _read_ids():
            found = []
            with open(tmp_path, "r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    line = line.strip()
                    if line.isdigit():
                        found.append(int(line))
            return found
        ids = await asyncio.to_thread(_read_ids)
        def _do_import():
            global _cached_user_count, _user_ids_cache
            global _user_ids_cache_at, _recent_users_cache
            unique_ids = list(dict.fromkeys(
                int(i) for i in ids if int(i) > 0))
            known_before = set(_union_user_ids(_user_ids_cache or []))
            to_write = [i for i in unique_ids if not (
                _turso_user_ids_loaded and i in _turso_user_ids)]
            conn = db_connect()
            try:
                # ১০০ জন করে batch; write-blocked থাকলে
                # local queue-তে যাবে, লেখা ফিরলে sync হবে।
                for i in range(0, len(to_write), 100):
                    chunk = to_write[i:i + 100]
                    marks = ",".join("( ? )" for _ in chunk)
                    conn.execute(
                        f"INSERT OR IGNORE INTO users (user_id) VALUES {marks}",
                        tuple(chunk),
                    )
                conn.commit()
            finally:
                conn.close()
            # Cache/export/stats একই union: import করা সবাই
            # থাকবে, কেউ বাদ যাবে না।
            _user_ids_cache = _union_user_ids(
                list(known_before) + unique_ids)
            _merge_local_users()
            _cached_user_count = len(_user_ids_cache)
            _user_ids_cache_at = time.time()
            _recent_users_cache = None
            logger.info(
                "importusers: file=%s new=%s total=%s blocked=%s",
                len(unique_ids),
                len(set(unique_ids) - known_before),
                _cached_user_count, _turso_write_blocked)
            return len(set(unique_ids) - known_before)

        _reply_bg(update.message,
            f"⏳ {len(ids)} জন ইউজার ইম্পোর্ট হচ্ছে, একটু অপেক্ষা করো..."
        )
        imported = await asyncio.to_thread(_do_import)
        _reply_bg(update.message,
            f"✅ {imported} জন নতুন ইউজার যোগ হয়েছে।\n"
            f"👥 মোট ইউজার এখন: {await asyncio.to_thread(get_user_count)}"
        )
    except Exception as exc:
        logger.warning("importusers failed: %s", exc)
        _reply_bg(update.message,
            "❌ ফাইলটা পড়া যায়নি — .txt ফাইল ঠিক আছে কি না দেখো।"
        )
    finally:
        try:
            os.remove(tmp_path)
        except OSError:
            pass


async def _admin_only(update):
    if is_admin(update.message.from_user.id):
        return True
    _reply_bg(update.message,"❌ শুধু অ্যাডমিন এই কমান্ড ব্যবহার করতে পারবে।")
    return False


async def cmd_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await _admin_only(update):
        return
    await show_admin_panel(update.message.reply_text, update.message.chat_id)


async def cmd_setad(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await _admin_only(update):
        return
    arg = " ".join(context.args).strip()
    if not arg:
        text, markup = await asyncio.to_thread(ad_links_text_markup)
        _reply_bg(update.message,
            text
            + "\n\nশর্টকাট: /setad <লিংক> লিখলেও নতুন লিংক যোগ হয়ে যাবে।",
            reply_markup=markup,
        )
        return
    if arg.lower() in ("off", "বন্ধ", "none", "remove"):
        await asyncio.to_thread(clear_ad_links)
        _reply_bg(update.message,
            "✅ সব অ্যাড লিংক মুছে ফেলা হয়েছে। এখন ভিডিও সরাসরি খুলে যাবে।"
        )
        return
    if not (arg.startswith("http://") or arg.startswith("https://")):
        _reply_bg(update.message,
            "❌ এটা ঠিক লিংক মনে হচ্ছে না।\n"
            "লিংকটা https:// দিয়ে শুরু হতে হবে।\n"
            "যেমন: /setad https://example.com/..."
        )
        return
    _link_id, total = await asyncio.to_thread(add_ad_link, arg)
    _reply_bg(update.message,
        "✅ অ্যাড লিংক যোগ হয়েছে!\n\n"
        f"🔗 {arg}\n\n"
        f"এখন মোট {total}টা অ্যাড লিংক আছে — ঘুরিয়ে ঘুরিয়ে দেখাবে।"
    )


async def cmd_videos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await _admin_only(update):
        return
    text, markup = await _admin_screen(
        "videos:0", admin_videos_text_markup, 0)
    _reply_bg(update.message,text, reply_markup=markup)


async def cmd_backup(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await _admin_only(update):
        return
    await send_backup(context.bot, update.effective_chat.id)


async def cmd_importvideos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await _admin_only(update):
        return
    doc = None
    reply = update.message.reply_to_message
    if reply is not None and reply.document is not None:
        doc = reply.document
    elif update.message.document is not None:
        doc = update.message.document
    if doc is None:
        _reply_bg(update.message,
            "ব্যবহার: ব্যাকআপ .txt ফাইলটায় রিপ্লাই দিয়ে /importvideos লিখো, "
            "অথবা ফাইলটা পাঠানোর সময় ক্যাপশনে /importvideos লিখো।"
        )
        return
    tmp_path = os.path.join(
        tempfile.gettempdir(), f"import_videos_{doc.file_unique_id}.txt"
    )
    try:
        tg_file = await doc.get_file()
        await tg_file.download_to_drive(tmp_path)
        def _read_file():
            with open(tmp_path, "r", encoding="utf-8", errors="ignore") as f:
                return f.read()
        content = await asyncio.to_thread(_read_file)
        # ব্যাকআপ ফাইলের উপরের # লাইনগুলো বাদ দিয়ে JSON অংশটা নাও।
        json_text = "\n".join(
            line for line in content.splitlines()
            if not line.lstrip().startswith("#")
        ).strip()
        data = json.loads(json_text)
        added, skipped = await asyncio.to_thread(import_backup_data, data)
        _drop_admin_text_cache()
        await _ensure_videos_loaded()
        total_videos, _views = get_video_stats()
        if total_videos is None:
            total_videos = "লোড হচ্ছে"
        _reply_bg(update.message,
            f"✅ ব্যাকআপ ফিরিয়ে আনা হয়েছে।\n"
            f"🎬 নতুন যোগ হয়েছে: {added}টা ভিডিও "
            f"(আগে থেকেই ছিল বলে বাদ: {skipped}টা)\n"
            f"🎬 মোট ভিডিও এখন: {total_videos}\n"
            f"🔗 মোট অ্যাড লিংক এখন: {len(await asyncio.to_thread(get_ad_links))}টা"
        )
    except Exception as exc:
        logger.warning("importvideos failed: %s", exc)
        _reply_bg(update.message,
            "❌ ফাইলটা পড়া যায়নি — এটা কি 💾 Backup থেকে নেওয়া "
            "video_watch_backup.txt ফাইলটাই তো?"
        )
    finally:
        try:
            os.remove(tmp_path)
        except OSError:
            pass


async def handle_import_document(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ক্যাপশনে /importvideos বা /importusers লিখে ফাইল পাঠালে।"""
    caption = (update.message.caption or "").strip()
    if caption.startswith("/importvideos"):
        await cmd_importvideos(update, context)
    elif caption.startswith("/importusers"):
        await cmd_importusers(update, context)


# ---------------- Main ----------------

def main():
    if not BOT_TOKEN:
        logger.error("BOT_TOKEN সেট করা নেই! Render env-এ BOT_TOKEN দিন।")
        raise SystemExit(1)
    start_health_server()
    init_db()
    # concurrent_updates: একটা ডাউনলোড/ব্রডকাস্ট চলার সময় অন্য
    # কমান্ড (যেমন /exportusers) লাইনে আটকে থাকবে না। ডাউনলোড
    # আগের মতোই একবারে একটা হয় (_download_lock), ডেটাবেসের
    # কাজ লক দিয়ে সুরক্ষিত।
    builder = (
        ApplicationBuilder()
        .token(BOT_TOKEN)
        .concurrent_updates(32)  # 128টা handler 0.15 CPU-তে সবাইকে ধীর করে; handler এমনিতেই জবাব পেছনে পাঠায়
        # চালু হলেই pending_deletes sweeper: restart-এর আগে রয়ে
        # যাওয়া মেয়াদ-পেরোনো চ্যাট কপি সাথে সাথে মুছে যায়।
        .post_init(_post_init)
    )
    if httpx is not None and HTTPXRequest is not None:
        # Idle-এর পর প্রথম কমান্ড আটকানোর এক কারণ মরা httpx
        # কানেকশন: keepalive_expiry=30s মানে ৩০ সেকেন্ডের বেশি
        # idle কানেকশন pool নিজেই ফেলে দেয়, মরা কানেকশনে
        # ঝুলে থাকতে হয় না। connect/pool timeout ছোট, যাতে
        # সমস্যা হলে দ্রুত ব্যর্থ হয়ে retry-তে নতুন কানেকশনে
        # জবাব যায়। TCP keepalive-ও চালু।
        _sock_opts = [(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)]
        for _opt, _val in (("TCP_KEEPIDLE", 60), ("TCP_KEEPINTVL", 20),
                           ("TCP_KEEPCNT", 3)):
            if hasattr(socket, _opt):
                _sock_opts.append(
                    (socket.IPPROTO_TCP, getattr(socket, _opt), _val))
        builder = builder.request(HTTPXRequest(
            connection_pool_size=64,  # round2: bounded send (reply16+broadcast5+confirm2+delete6+album3) এর উপরে জায়গা; album/broadcast/delete মিলিয়ে 32 ভরে গেলে panel-এর জবাব pool_timeout-এ মরে যেত
            read_timeout=20,
            write_timeout=40,
            media_write_timeout=40,
            connect_timeout=5,
            pool_timeout=10,
            socket_options=_sock_opts,
            httpx_kwargs={"limits": httpx.Limits(
                max_connections=64,
                max_keepalive_connections=32,
                keepalive_expiry=30.0,
            )},
        )).get_updates_request(HTTPXRequest(
            # Long-poll-এর আলাদা ছোট pool: জবাব পাঠানোর pool
            # ভরে গেলেও update আসা আটকাবে না, আর উল্টোটাও না।
            connection_pool_size=2,
            read_timeout=30,
            write_timeout=10,
            connect_timeout=5,
            pool_timeout=10,
            socket_options=_sock_opts,
            httpx_kwargs={"limits": httpx.Limits(
                max_connections=2,
                max_keepalive_connections=2,
                keepalive_expiry=60.0,
            )},
        ))
    else:
        builder = (
            builder
            .connection_pool_size(64)
            .read_timeout(20)
            .write_timeout(40)
            .connect_timeout(5)
            .pool_timeout(5)
        )
    application = builder.build()
    def _timed(name, func):
        async def _wrap(update, context):
            _t0 = time.time()
            try:
                return await func(update, context)
            finally:
                _dt = time.time() - _t0
                if _dt > 2:
                    logger.warning(
                        "slow handler %s: %.1fs", name, _dt
                    )
        return _wrap

    application.add_handler(CommandHandler("start", _timed("start", start)))
    application.add_handler(CommandHandler("stats", _background_handler(cmd_stats)))
    application.add_handler(CommandHandler("broadcast", _background_handler(cmd_broadcast)))
    application.add_handler(CommandHandler("users", _background_handler(cmd_users)))
    application.add_handler(CommandHandler("exportusers", _background_handler(cmd_exportusers)))
    application.add_handler(CommandHandler("importusers", _background_handler(cmd_importusers)))
    # ভিডিও দেখার ফিচার + অ্যাডমিন প্যানেল
    application.add_handler(CommandHandler("admin", _background_handler(cmd_admin)))
    application.add_handler(CommandHandler("setad", _background_handler(cmd_setad)))
    application.add_handler(CommandHandler("videos", _background_handler(cmd_videos)))
    application.add_handler(CommandHandler("backup", _background_handler(cmd_backup)))
    application.add_handler(CommandHandler("exportvideos", _background_handler(cmd_backup)))
    application.add_handler(CommandHandler("importvideos", _background_handler(cmd_importvideos)))
    application.add_handler(CallbackQueryHandler(_timed("callback", handle_callback)))
    # অ্যাডমিনের ভিডিও আপলোড (সরাসরি ভিডিও বা ফাইল হিসেবে পাঠানো ভিডিও)।
    application.add_handler(
        MessageHandler(
            (filters.VIDEO | filters.Document.VIDEO) & ~filters.COMMAND,
            _background_handler(handle_video_upload),
        )
    )
    # ক্যাপশনে /importvideos বা /importusers লিখে পাঠানো ব্যাকআপ ফাইল।
    application.add_handler(
        MessageHandler(
            filters.Document.ALL
            & filters.CaptionRegex(r"^/import(videos|users)"),
            _background_handler(handle_import_document),
        )
    )
    # পিক (সরাসরি photo বা image ফাইল): অ্যাডমিনেরটা শেয়ারের
    # সাথে এলে চ্যাট থেকে মুছে যাবে, অন্যেরটা আগের জবাব পাবে।
    application.add_handler(MessageHandler(
        filters.PHOTO | filters.Document.IMAGE, handle_photo))
    async def _on_error(update, context):
        logger.warning("handler error: %s", context.error)
    application.add_error_handler(_on_error)
    application.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND, _timed("text", handle_text)
        )
    )
    # Auto reply catch-all: uporer kono handler-e na porle (oporichito
    # command, sticker, voice, audio, file ityadi) shesh-e eta cholbe.
    application.add_handler(
        MessageHandler(filters.ALL & ~filters.StatusUpdate.ALL, _timed("unknown", handle_unknown))
    )
    logger.info("%s cholche...", BOT_NAME)
    # timeout=10 long-poll: update এলেই সাথে সাথে ফেরে, idle-এ
    # ১০ সেকেন্ড পরপর নতুন poll — প্রথম কমান্ড poll-এর জন্য
    # অপেক্ষা করে না। bootstrap_retries: চালুর মুহূর্তে নেট
    # ঝামেলা হলে crash না করে আবার চেষ্টা।
    application.run_polling(
        poll_interval=0.0, timeout=10, bootstrap_retries=3)


if __name__ == "__main__":
    main()
