"""
TikTok BMW Bot - Konfigürasyon Dosyası
"""
import os
from dotenv import load_dotenv

load_dotenv()

# =====================
# TikTok API Ayarları
# =====================
TIKTOK_API_KEY = os.getenv("TIKTOK_API_KEY", "your_tiktok_api_key")
TIKTOK_API_SECRET = os.getenv("TIKTOK_API_SECRET", "your_tiktok_api_secret")
TIKTOK_ACCESS_TOKEN = os.getenv("TIKTOK_ACCESS_TOKEN", "your_access_token")
TIKTOK_REFRESH_TOKEN = os.getenv("TIKTOK_REFRESH_TOKEN", "your_refresh_token")
TIKTOK_USER_ID = os.getenv("TIKTOK_USER_ID", "your_user_id")

# =====================
# OpenAI/LLM Ayarları
# =====================
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "your_openai_api_key")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "your_gemini_api_key")

# =====================
# Bot Ayarları
# =====================
BOT_NAME = "TikTok BMW Bot"
NICHE = "BMW - Araba Teknolojisi"
POSTING_FREQUENCY = 3  # Haftada 3 video
TIMEZONE = "Europe/Istanbul"

# =====================
# İçerik Ayarları
# =====================
BMW_TOPICS = [
    "BMW Modification",
    "BMW Tips & Tricks",
    "BMW Maintenance",
    "BMW Performance",
    "BMW Review",
    "BMW Problem Solving",
    "BMW vs Competition",
    "Hidden BMW Features",
    "BMW Driving Tips",
    "BMW Customization"
]

VIDEO_LENGTH = {
    "SHORT": 15,      # 15 saniye
    "MEDIUM": 30,     # 30 saniye
    "LONG": 60        # 60 saniye
}

# =====================
# Posting Saatleri (Haftada 3)
# =====================
OPTIMAL_POSTING_TIMES = [
    "18:00",  # Pazartesi
    "20:00",  # Çarşamba
    "19:30"   # Cuma
]

# =====================
# Hashtag Stratejisi
# =====================
HASHTAGS = {
    "BRAND": ["#BMW", "#BMWLife", "#BMWCommunity"],
    "TRENDING": ["#FYP", "#ForYou", "#Viral", "#Trending"],
    "ENGAGEMENT": ["#CarTips", "#AutoTips", "#CarLover", "#Mechanic"],
    "NICHE": ["#BMWModified", "#BMWPerformance", "#CarEnthusiast"]
}

# =====================
# Analytics Ayarları
# =====================
TRACKING_ENABLED = True
ANALYTICS_UPDATE_FREQUENCY = 6  # Her 6 saatte bir
PERFORMANCE_THRESHOLD = 10000   # Engagement hedefi

# =====================
# Veritabanı
# =====================
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///tiktok_bmw_bot.db")

# =====================
# Logging
# =====================
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE = "logs/tiktok_bmw_bot.log"

# =====================
# Geliştirme Modu
# =====================
DEBUG_MODE = os.getenv("DEBUG_MODE", "False") == "True"
DRY_RUN = os.getenv("DRY_RUN", "False") == "True"  # Test mode - asıl post yapılmaz
