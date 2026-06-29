import os

import bcrypt
import getenv
from dotenv import load_dotenv

load_dotenv()

class BotConfig:
    BOT_TOKEN = os.getenv('BOT_TOKEN')

class AdminConfig:
    ADMIN = os.getenv("ADMIN")
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")


class Config:
    bot = BotConfig()
    admin = AdminConfig()