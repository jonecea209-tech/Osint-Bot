import telebot
import phonenumbers
from phonenumbers import carrier
import ignorant

BOT_TOKEN = "9283399471:AAF09bqc3AR1JwDpD-CK84k6RpbQ0LCgVsA"
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "أهلاً بك في بوت كشف الأرقام. 🕵️‍♂️\nابعتلي رقم مصري وأنا هحلله.")

@bot.message_handler(func=lambda message: True)
def analyze_phone(message):
    text = message.text.strip()
    try:
        if text.startswith('01') and len(text) == 11:
            parsed_number = phonenumbers.parse(text, "EG")
        else:
            parsed_number = phonenumbers.parse(text, None)

        region = phonenumbers.region_code_for_number(parsed_number)
        if region != "EG":
            bot.reply_to(message, "❌ البوت ده للأرقام المصرية بس.")
            return

        operator = carrier.name_for_number(parsed_number, "ar")
        report = f"📡 الشركة: {operator if operator else 'غير معروف'}\n"
        
        ig = ignorant.get_instagram(text)
        snap = ignorant.get_snapchat(text)

        if ig['exists']: report += f"📸 انستجرام: {ig['full_name']} (https://instagram.com/{ig['username']})\n"
        if snap['exists']: report += f"👻 سناب شات: متاح\n"
            
        report += f"\n🔗 جوجل: https://www.google.com/search?q={text}"
        bot.reply_to(message, report, disable_web_page_preview=True)

    except Exception as e:
        bot.reply_to(message, f"❌ حدث خطأ: {str(e)}")

bot.infinity_polling(timeout=60)
