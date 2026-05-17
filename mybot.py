

import os
import http.server
import socketserver
import threading
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

# التوكن الخاص بك المأخوذ من BotFather
TOKEN = "8962173343:AAHcXbCKpDgI5Umiw73fvXKoclFOyp5xLhM"

# دالة تشغيل خادم ويب وهمي لتجاوز فحص الصحة (Health Check) في منصة Render
# حيث تتطلب الخطة المجانية في Render وجود منفذ (Port) مفتوح ومستجيب
def run_dummy_server():
    # قراءة المنفذ الذي تحدده منصة Render تلقائياً، وإذا لم يوجد نستخدم 8080 كافتراضي
    port = int(os.environ.get("PORT", 8080))
    handler = http.server.SimpleHTTPRequestHandler
    
    # السماح بإعادة استخدام العنوان لتجنب أخطاء المنفذ مشغول
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", port), handler) as httpd:
        print(f"خادم الويب الوهمي يعمل بنجاح على المنفذ: {port}")
        httpd.serve_forever()

# دالة الرد التلقائي بالسلام أولاً كما هو الهدي الشرعي
async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    reply_text = """السلام عليكم ورحمة الله وبركاته.
حياك الله وبياك. أنا غير متواجد حالياً، وسأرد على رسالتك في أقرب وقت إن شاء الله."""
    
    await update.message.reply_text(reply_text)

def main():
    # تشغيل الخادم الوهمي في خيط منفصل (Thread) قبل بدء تشغيل البوت
    threading.Thread(target=run_dummy_server, daemon=True).start()

    print("جاري تشغيل البوت السحابي... (لا تغلق هذه الشاشة إذا كنت تجرّب محلياً)")
    
    # بناء وتجهيز تطبيق البوت
    app = Application.builder().token(TOKEN).build()
    
    # جعل البوت يستجيب لأي رسالة نصية واردة باستثناء الأوامر
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, auto_reply))
    
    # بدء استماع البوت للرسائل
    app.run_polling()

if __name__ == '__main__':
    main()
