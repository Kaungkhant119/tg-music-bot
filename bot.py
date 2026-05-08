from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import yt_dlp
import os

BOT_TOKEN = "8643959383:AAGvsAyzE5GHC_KuznExmwCULiLTa4-Qdpc"

async def song(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Usage: /song song_name")
        return

    query = " ".join(context.args)

    await update.message.reply_text("Downloading music...")

    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': '%(title)s.%(ext)s',
        'quiet': True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(
            f"ytsearch:{query}",
            download=True
        )['entries'][0]

        filename = ydl.prepare_filename(info)

    await update.message.reply_audio(
        audio=open(filename, 'rb')
    )

    os.remove(filename)

app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("song", song))

print("Bot running...")

app.run_polling()
