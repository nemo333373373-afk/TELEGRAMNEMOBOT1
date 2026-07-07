
from telegram import Update
from telegram.ext import Application, CommandHandler, filters, MessageHandler, ContextTypes
from telegram import ReplyKeyboardMarkup


TOKEN = "8661273719:AAHGe5tw8AJ3XoUgDAUKp6BAsHpMGv_4CEs"

async def start(update: Update, context:ContextTypes.DEFAULT_TYPE):
    keybord = [
        ["Works and Price" , "Show Me"] ,
        ["Result"]
    ]


    reply_markup = ReplyKeyboardMarkup(
        keybord,
        resize_keyboard=True
    )

    await update.message.reply_text(
        """راهنمای ربات : 
این ربات مثل یک لیست و یک ماشین حساب عمل میکنه

مثال :
            خرید کتاب : 15000
            تاکسی : 10000
            مجموع : 25000
            """,
        reply_markup = reply_markup
    )

async def buttons(update , context):
    text = update.message.text

    if text == "Works and Price":
        context.user_data["mode"] = "Works and Price"
        if "Works and Price" not in context.user_data :
            context.user_data["Works and Price"] = []
        await update.message.reply_text("Write Ur Purchase and tell me Price")

    elif text == "Show Me":
        if "Works and Price" in context.user_data and context.user_data["Works and Price"] :
            shoow = ""
            for number , i in enumerate(context.user_data["Works and Price"] , start=1):
                      shoow += f"{number}. {i}\n"
            await update.message.reply_text(shoow)
        else:
            await update.message.reply_text("jfdiduihudiuyfr")

    elif text == "Result":
        keybord = [
            ["+" , "-"] ,
            ["*" , "/"]
        ]
        reply_markup = ReplyKeyboardMarkup(
            keybord,
            resize_keyboard=True
        )
        context.user_data["mode"] = "calc"
        await update.message.reply_text(
            "Choose" ,
            reply_markup = reply_markup
                )


    else:
        mode = context.user_data.get("mode")
        if mode == "Works and Price":
            for L in text.splitlines():
                if L.strip() :
                    context.user_data["Works and Price"].append(L)
            await update.message.reply_text("Saved Price")
            context.user_data["mode"] = None

        if mode == "calc":
            await calc(update, context)
            context.user_data["mode"] = None



async def calc(update: Update, context: ContextTypes.DEFAULT_TYPE):


    try :
        numbers = []
        for i in context.user_data["Works and Price"] :
            price = int(i.split(":")[-1].strip())
            numbers.append(price)


        operator = update.message.text

        result = numbers[0]

        for i in numbers[1:] :
            if operator == "+":
                result += i
            elif operator == "-":
                result -=  i
            elif operator == "*":
                result *= i
            elif operator == "/":
                if i == 0 :
                    await update.message.reply_text("I Can't")
                    return
                result /= i
            await update.message.reply_text(f"Result: {result}")



    except Exception as e:
        await update.message.reply_text("i can't understand")
        print(e)

NotCac = Application.builder().token(TOKEN).build()
NotCac.add_handler(CommandHandler("start", start))
NotCac.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND , buttons))
print("Bot is Running...")
NotCac.run_polling()
