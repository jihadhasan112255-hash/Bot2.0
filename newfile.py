
import logging
import os
from html import escape

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup
)
from telegram.constants import ParseMode
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

# ==========================================
# ZIHAD - BOT CONFIGURATION
# ==========================================

BOT_TOKEN = "9163656390:AAGt32pYyj1pneWJK_Y5gN_LgAGmF-Muo9Y"

BOT_NAME = "ZIHAD"
ADMIN_NAME = "ZIHAD"

ADMIN_USERNAME = "Zihad_On_Fire69"
ADMIN_LINK = "https://t.me/Zihad_On_Fire69"

# Replace with your actual Proof Group link
PROOFS_LINK = "https://t.me/buy_sell_proof_Bd"

# Keep logo in the same folder as bot.py
LOGO_PATH = "zihad_logo.png"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

# ==========================================
# PROFESSIONAL MAIN MENU
# ==========================================

def main_menu():

    keyboard = [
        [
            InlineKeyboardButton(
                "🎮  FF ID BUY",
                callback_data="idbuy"
            )
        ],
        [
            InlineKeyboardButton(
                "🏆  FF GUILD BOT",
                callback_data="guild"
            )
        ],
        [
            InlineKeyboardButton(
                "🔥  FF PANEL",
                callback_data="panel"
            )
        ],
        [
            InlineKeyboardButton(
                "🆘  CUSTOMER SUPPORT",
                callback_data="support"
            )
        ],
        [
            InlineKeyboardButton(
                "🧾  ALL PROOFS",
                callback_data="proofs"
            )
        ]
    ]

    return InlineKeyboardMarkup(keyboard)


# ==========================================
# WELCOME SCREEN
# ==========================================

def welcome_text(first_name):

    name = escape(first_name or "User")

    return f"""
<b>━━━━━━━━━━━━━━━━━━━━</b>
          <b>⚡ Z I H A D ⚡</b>
<b>━━━━━━━━━━━━━━━━━━━━</b>

<b>WELCOME TO OFFICIAL SERVICE CENTER</b>

Assalamu Alaikum, {name}! 👋

Welcome to <b>ZIHAD</b>.

Your destination for Free Fire services.

<b>WHAT WE OFFER</b>

◆ FF ID Buy & Sell
◆ FF Guild Bot
◆ FF Panel
◆ Customer Support
◆ Previous Selling Proofs

━━━━━━━━━━━━━━━━━━━━

<b>👑 ADMIN : ZIHAD</b>

Select your desired service below.
"""


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user = update.effective_user

    text = welcome_text(user.first_name)

    if os.path.exists(LOGO_PATH):

        with open(LOGO_PATH, "rb") as photo:
            await update.message.reply_photo(
                photo=photo,
                caption=text,
                parse_mode=ParseMode.HTML,
                reply_markup=main_menu()
            )

    else:

        await update.message.reply_text(
            text,
            parse_mode=ParseMode.HTML,
            reply_markup=main_menu()
        )


# ==========================================
# SERVICE INFORMATION
# ==========================================

SERVICES = {

    "idbuy": {
        "title": "🎮 FF ID BUY",
        "description": (
            "আপনি কি Free Fire ID কিনতে চান?\n\n"
            "আমাদের Available ID, Price এবং Details "
            "জানতে Admin-এর সাথে যোগাযোগ করুন।\n\n"
            "আপনার পছন্দের ID সম্পর্কে বিস্তারিত "
            "তথ্য পেতে নিচের Button-এ Click করুন।"
        )
    },

    "guild": {
        "title": "🏆 FF GUILD BOT",
        "description": (
            "আপনি কি FF Guild Bot Service নিতে চান?\n\n"
            "Guild Bot সম্পর্কিত বিস্তারিত তথ্য ও "
            "Service জানতে Admin-এর সাথে যোগাযোগ করুন।"
        )
    },

    "panel": {
        "title": "🔥 FF PANEL",
        "description": (
            "FF Panel সম্পর্কে বিস্তারিত জানতে চান?\n\n"
            "Price এবং Service Information জানতে "
            "আমাদের Admin-এর সাথে যোগাযোগ করুন।"
        )
    },

    "support": {
        "title": "🆘 CUSTOMER SUPPORT",
        "description": (
            "আপনার কোনো সমস্যা বা প্রশ্ন আছে?\n\n"
            "আমাদের Customer Support-এর সাথে "
            "সরাসরি যোগাযোগ করুন।\n\n"
            "আমরা আপনাকে সাহায্য করার চেষ্টা করব।"
        )
    }
}


# ==========================================
# SCREEN EDIT HELPER
# Supports both photo captions and text messages
# ==========================================

async def edit_screen(query, text, keyboard):

    if query.message.photo:

        await query.edit_message_caption(
            caption=text,
            parse_mode=ParseMode.HTML,
            reply_markup=keyboard
        )

    else:

        await query.edit_message_text(
            text=text,
            parse_mode=ParseMode.HTML,
            reply_markup=keyboard
        )


# ==========================================
# BUTTON HANDLER
# ==========================================

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query

    await query.answer()

    data = query.data

    # BACK TO HOME
    if data == "home":

        await edit_screen(
            query,
            welcome_text(query.from_user.first_name),
            main_menu()
        )

        return

    # ALL PROOFS
    if data == "proofs":

        text = """
<b>━━━━━━━━━━━━━━━━━━━━</b>
          <b>🧾 ALL PROOFS</b>
<b>━━━━━━━━━━━━━━━━━━━━</b>

<b>OUR PREVIOUS SELLING PROOFS</b>

এখানে আমাদের Previous ID Selling
Proofs দেখতে পারবেন।

✓ ID Selling Records
✓ Successful Transactions
✓ Customer Feedback
✓ Previous Selling Proofs

আমাদের Proof Group-এ প্রবেশ করতে
নিচের Button-এ Click করুন।

━━━━━━━━━━━━━━━━━━━━

<b>👑 ADMIN : ZIHAD</b>
"""

        keyboard = [
            [
                InlineKeyboardButton(
                    "🧾 VIEW ALL PROOFS",
                    url=PROOFS_LINK
                )
            ],
            [
                InlineKeyboardButton(
                    "📩 CONTACT ADMIN",
                    url=ADMIN_LINK
                )
            ],
            [
                InlineKeyboardButton(
                    "↩ BACK TO MENU",
                    callback_data="home"
                )
            ]
        ]

        await edit_screen(
            query,
            text,
            InlineKeyboardMarkup(keyboard)
        )

        return

    # OTHER SERVICES
    if data in SERVICES:

        service = SERVICES[data]

        text = f"""
<b>━━━━━━━━━━━━━━━━━━━━</b>
          <b>{service["title"]}</b>
<b>━━━━━━━━━━━━━━━━━━━━</b>

{service["description"]}

━━━━━━━━━━━━━━━━━━━━

<b>👑 ADMIN : ZIHAD</b>

For more information contact us.
"""

        keyboard = [
            [
                InlineKeyboardButton(
                    "📩 CONTACT ADMIN",
                    url=ADMIN_LINK
                )
            ],
            [
                InlineKeyboardButton(
                    "↩ BACK TO MENU",
                    callback_data="home"
                )
            ]
        ]

        await edit_screen(
            query,
            text,
            InlineKeyboardMarkup(keyboard)
        )


# ==========================================
# HELP COMMAND
# ==========================================

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "Welcome to ZIHAD!\n\nUse /start to open the main menu.",
        reply_markup=main_menu()
    )


# ==========================================
# RUN BOT
# ==========================================

def main():

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    app.add_handler(CommandHandler("help", help_command))

    app.add_handler(
        CallbackQueryHandler(button_handler)
    )

    print("================================")
    print("       ZIHAD IS ONLINE")
    print("================================")

    app.run_polling()


if __name__ == "__main__":
    main()