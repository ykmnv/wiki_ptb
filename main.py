import logging

from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO 
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Wiki Bot at your service! Use /wiki <search term> to get a summary from Wikipedia.')

async def wiki(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text('Please provide a search term after /wiki command.')
        return

    search_term = ' '.join(context.args)
    try:
        import wikipedia
        summary = wikipedia.summary(search_term, sentences=5)
        await update.message.reply_text(summary)
    except wikipedia.exceptions.DisambiguationError as e:
        await update.message.reply_text(f'The term "{search_term}" is ambiguous. Possible options are:\n' + '\n'.join(e.options[:5]))
    except wikipedia.exceptions.PageError:
        await update.message.reply_text(f'No page found for "{search_term}". Please try another term.')
    except Exception as e:
        logging.error(f'Error fetching Wikipedia summary: {e}')
        await update.message.reply_text('An error occurred while fetching the summary. Please try again later.')

if __name__ == '__main__':
    application = ApplicationBuilder().token('ur_bot_token').build()
    application.add_handler(CommandHandler('start', start))
    application.add_handler(CommandHandler('wiki', wiki))
    application.run_polling()