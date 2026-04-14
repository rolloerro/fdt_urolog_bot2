import os
from dotenv import load_dotenv
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# === Загружаем токен ===
load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

# === Вопросы и ответы ===
questions = [
    {"q": "1️⃣ Фотодинамическая терапия – это:", "a": ["метод локального лечения опухолей", "метод системного лечения опухолей", "метод лучевой терапии", "метод локального лечения опухолей с фототоксическим эффектом"], "correct": 3},
    {"q": "2️⃣ Сколько компонентов необходимо для реализации фототоксического эффекта:", "a": ["1", "2", "3", "4"], "correct": 2},
    {"q": "3️⃣ Какой из классов фотосенсибилизаторов используется чаще всего:", "a": ["производные гематопорфирина", "производные хлоринов", "фталоцианины", "бактериохлорины"], "correct": 1},
    {"q": "4️⃣ Глубина проникновения лазерного излучения на длине волны 662 нм:", "a": ["0,5", "1,0", "3,0", "4,0"], "correct": 2},
    {"q": "5️⃣ Зависит ли накопление ФС в опухоли от морфологического типа:", "a": ["да", "нет", "зависит от степени злокачественности", "не зависит от степени злокачественности"], "correct": 1},
    {"q": "6️⃣ Максимальная терапевтическая широта ФС из группы хлоринов:", "a": ["превышение в 2 раза", "превышение в 3 раза", "превышение в 4 раза", "превышение в 6 раз"], "correct": 3},
    {"q": "7️⃣ Синглетный кислород и место его образования:", "a": ["в межклеточной жидкости", "в органеллах клеток", "в месте накопления ФС", "в строме опухоли"], "correct": 2},
    {"q": "8️⃣ Длительность существования синглетного кислорода в тканях:", "a": ["сек", "мин", "часы", "нс"], "correct": 3},
    {"q": "9️⃣ Способ увеличения образования синглетного кислорода при ФДТ:", "a": ["увеличить дозу ФС", "увеличить световой поток", "увеличить насыщение тканей кислородом", "сдавить опухоль"], "correct": 2},
    {"q": "🔟 Особенность воздействия синглетного кислорода на опухолевую ткань:", "a": ["запускает реакции перекисного окисления липидов", "оказывает цитотоксическое действие на ядро клеток", "повреждает мембраны опухолевых клеток и эндотелий сосудов опухоли", "ингибирует тирозинкиназные рецепторы"], "correct": 2},
    {"q": "11️⃣ Особенность воздействия на сосуды опухоли:", "a": ["вызывает спазм и сосудистый стаз", "увеличивает проницаемость сосудов", "повреждает тромбоциты крови", "не влияет на состояние эндотелия"], "correct": 0},
    {"q": "12️⃣ Особенность индукции апоптоза при ФДТ:", "a": ["апоптоз - форма реакции клеток на фотоповреждение", "апоптоз не развивается в ответ на фотоповреждение", "апоптоз не зависит от ФС и света", "апоптоз не имеет характера прямого цитотоксического действия ФДТ"], "correct": 0},
    {"q": "13️⃣ Воздействие ФДТ на иммунитет:", "a": ["ФДТ не влияет на иммунитет", "ФДТ влияет только на клеточный иммунитет", "ФДТ стимулирует только выработку иммуноглобулинов", "ФДТ стимулирует и клеточный, и гуморальный иммунитет"], "correct": 3},
    {"q": "14️⃣ Механизмы снижения активности опухоли под ФДТ:", "a": ["прямое фотоповреждение", "индукция апоптоза и некроза", "стимуляция иммунной реакции", "все перечисленные"], "correct": 3},
    {"q": "15️⃣ Воздействие ФДТ на циркулирующие опухолевые клетки:", "a": ["ФС не накапливается", "ФС накапливается, но не повреждает", "ФС накапливается и проявляет цитотоксическое действие", "ФС повреждает без света"], "correct": 2},
    {"q": "16️⃣ Механизм резорбции опухоли после ФДТ:", "a": ["за счет макрофагов", "за счет нейтрофилов", "за счет дендритных клеток", "за счет нейтрофилов и макрофагов"], "correct": 3},
    {"q": "17️⃣ Возможные осложнения при ФДТ полых органов:", "a": ["аллергические реакции", "кардиотоксичность", "рубцовый стеноз", "перфорация"], "correct": 3},
    {"q": "18️⃣ Осложнения при превышении дозы света:", "a": ["не зависят от дозы", "глубокий некроз тканей", "присоединение вторичной инфекции", "выраженный болевой синдром"], "correct": 1},
    {"q": "19️⃣ Оптимальный расчет дозы света:", "a": ["исходя из литературы", "по формуле", "исходя из мощности лазера", "исходя из мощности и плотности"], "correct": 1},
    {"q": "20️⃣ Оптимальный режим лазера для ФДТ:", "a": ["непрерывный", "импульсно-периодический", "не имеет значения", "оба варианта"], "correct": 1}
]

# === Данные пользователей ===
user_data = {}

# === Команды ===
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Привет! Добро пожаловать в ФДТ тренинг бот!\nИспользуй /quiz чтобы начать тренировку.")

async def quiz(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    user_data[chat_id] = {"score": 0, "index": 0}
    await send_question(update, context)

async def send_question(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id if update.message else update.callback_query.message.chat_id
    index = user_data[chat_id]["index"]
    question = questions[index]
    keyboard = [[InlineKeyboardButton(a, callback_data=str(i))] for i, a in enumerate(question["a"])]
    reply_markup = InlineKeyboardMarkup(keyboard)
    if update.message:
        await update.message.reply_text(question["q"], reply_markup=reply_markup)
    else:
        await update.callback_query.message.reply_text(question["q"], reply_markup=reply_markup)

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    chat_id = query.message.chat_id
    index = user_data[chat_id]["index"]
    selected = int(query.data)
    if selected == questions[index]["correct"]:
        user_data[chat_id]["score"] += 1
        await query.answer("✅ Верно!")
    else:
        await query.answer("❌ Неверно!")

    user_data[chat_id]["index"] += 1
    if user_data[chat_id]["index"] < len(questions):
        await send_question(update, context)
    else:
        score = user_data[chat_id]["score"]
        if score == 20:
            level = "💎 Эксперт"
        elif score >= 15:
            level = "🔥 Продвинутый"
        elif score >= 10:
            level = "⭐ Средний"
        else:
            level = "🍼 Новичок — обратитесь за обучением к @MSL72Rph"
        await query.edit_message_text(f"Тест завершён! Ваш результат: {score}/{len(questions)}\n{level}")

# === Запуск ===
app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler('start', start))
app.add_handler(CommandHandler('quiz', quiz))
app.add_handler(CallbackQueryHandler(button))

print("🚀 FDT тренер бот запущен")
app.run_polling()
