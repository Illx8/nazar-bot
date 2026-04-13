import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes


TOKEN = '8759967877:AAH5ttoAAeQtEG5zWgXHD1lMDbL392QwfUo'


MAPS = {
    "Quakers Cove": "https://i.ibb.co/L6M0Lz0/image.png",
    "Cumberland Forest": "https://i.ibb.co/vYm6zWz/image.png",
    "Cholla Springs": "https://i.ibb.co/fN8PZfS/image.png",
    "Manteca Falls": "https://i.ibb.co/mS0PzXz/image.png",
    "Roanoke Ridge": "https://i.ibb.co/rff51Dbk/image.png",
    "Heartlands Overflow": "https://i.ibb.co/zT8zswbd/image.png",
    "Plainview": "https://i.ibb.co/F4Ts6YMT/image.png",
    "Bluewater Marsh": "https://i.ibb.co/XrJyr7Gq/image.png",
    "Dakota River": "https://i.ibb.co/NgK6DbVL/image.png",
    "Bolger Glade": "https://i.ibb.co/qLn6jkwP/image.png",
    "Little Creek River": "https://i.ibb.co/m5cT9fv0/image.png",
    "O'Creagh's Run": "https://i.ibb.co/39h74Sy/image.png",
    "default": "https://i.ibb.co/m5cT9fv0/image.png"
}

async def get_nazar_location():
    try:
        r = requests.get("https://madamnazar.io/api/v1/location")
        data = r.json()
        return data['data']['description']
    except:
        return None

async def nazar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    location = await get_nazar_location()
    if location:
        img = MAPS.get(location, MAPS["default"])
        await update.message.reply_photo(photo=img, caption=f"🤠 موقع مدام نزار اليوم في: {location}")
    else:
        await update.message.reply_text("الموقع غير متوفر حالياً في الـ API.")

if __name__ == '__main__':
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler('nazar', nazar))
    print("البوت بدأ العمل...")
    app.run_polling()
