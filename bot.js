require("dotenv").config();
const { Telegraf, Markup } = require("telegraf");
const data = require("./data.json");

const bot = new Telegraf(process.env.BOT_TOKEN);

bot.start((ctx) => {
  ctx.reply(
    "👋 Добро пожаловать в бота «ФДТ УРОЛОГИЯ»!\nВыберите раздел:",
    Markup.keyboard([
      ["🧪 С67 – Рак мочевого пузыря"],
      ["🧬 С61 – Рак простаты"],
      ["📞 Контакты"]
    ]).resize()
  );
});

function sendSubmenu(ctx, key) {
  ctx.reply(
    `📂 Раздел ${key} – выберите подменю:`,
    Markup.keyboard([
      [`📖 Характеристика ${key}`, `🗂️ Классификация ${key}`],
      [`💡 Техника ФДТ ${key}`],
      [`📊 Эффективность и рецидивы ${key}`],
      [`✅ Выводы ${key}`],
      ["⬅️ Назад"]
    ]).resize()
  );
}

bot.hears("🧪 С67 – Рак мочевого пузыря", (ctx) => sendSubmenu(ctx, "С67"));
bot.hears("🧬 С61 – Рак простаты", (ctx) => sendSubmenu(ctx, "С61"));
bot.hears("📞 Контакты", (ctx) => {
  ctx.reply(`📱 Telegram: ${data.Контакты.Telegram}`);
});

bot.hears(/^(📖 Характеристика|🗂️ Классификация|💡 Техника ФДТ|📊 Эффективность и рецидивы|✅ Выводы) (С67|С61)$/, (ctx) => {
  const key = ctx.match[2];
  let text = "";
  if (ctx.match[1].includes("Характеристика")) text = data[key].Характеристика;
  if (ctx.match[1].includes("Классификация")) text = data[key].Классификация;
  if (ctx.match[1].includes("Техника")) text = data[key].Техника;
  if (ctx.match[1].includes("Эффективность")) text = data[key]["Терапия и рецидивы"];
  if (ctx.match[1].includes("Выводы")) text = data[key].Выводы;
  ctx.reply(text);
});

bot.hears("⬅️ Назад", (ctx) => {
  ctx.reply(
    "🔙 Главное меню",
    Markup.keyboard([
      ["🧪 С67 – Рак мочевого пузыря"],
      ["🧬 С61 – Рак простаты"],
      ["📞 Контакты"]
    ]).resize()
  );
});

bot.launch();
console.log("🚀 Бот локально запущен!");
