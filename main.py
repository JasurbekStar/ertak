import asyncio
import logging
import sys
import random
from aiogram import Bot, Dispatcher, F, html
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command
from aiogram.types import (
    Message,
    ReplyKeyboardMarkup,
    KeyboardButton,
    BotCommand,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)

# Bot tokenini bu yerga kiriting
API = "7988860564:AAHhWGXP7MHiZsffeRyOJjPLprFKGzPuucI"

dp = Dispatcher()

# Ertaklar to'plami
ERTAKLAR = {
    "tilsiz_toshbaqa": {
        "nomi": "🐢 Tilsiz toshbaqa",
        "matn": """Bir paytlar bir toshbaqa yashagan ekan. U juda ko'p gapirardi va hech qachon tinmay gapirar, atrofidagilarni charchatib yuborardi.

Bir kuni ikki o'rdak toshbaqaning yoniga kelib, unga dedilar:
— Ey toshbaqa, biz janubga uchib ketyapmiz. U yerda issiq va go'zal joy bor. Sen ham bormoqchimisan?

Toshbaqa xursand bo'lib:
— Albatta! Lekin men qanday uchaman? Menda qanot yo'q-ku!

O'rdaklar o'ylab ko'rishdi va dedilar:
— Biz bir tayoqcha olamiz. Sen uni tishingga mahkam ushlab tur, biz esa ikki tomonidan ushlab uchamiz. Lekin bir sharti bor: yo'lda hech gapirma! Agar og'zingni ochsang, tushib ketasan!

Toshbaqa rozi bo'ldi. O'rdaklar tayoqchani olib kelishdi, toshbaqa uni tishiga mahkam ushlab oldi va ular osmonga ko'tarilishdi.

Ular bir qishloq ustidan uchib ketayotganlarida, odamlar osmonga qarab hayron bo'lishdi:
— Qarang-a! O'rdaklar toshbaqani ko'tarib ketyapti! Bu qanday aqlli fikr!

Toshbaqa bu so'zlarni eshitib, mag'rur bo'lib ketdi va qichqirmoqchi bo'ldi:
— Bu mening fikrim edi!

Lekin og'zini ochishi bilanoq tayoqchani qo'yib yubordi va pastga qulab tushdi...

🎓 Xulosa: Ko'p gapirish va maqtanish har doim yaxshi natija bermaydi. Ba'zan jimlik oltin!"""
    },
    "ayiqcha_va_asal": {
        "nomi": "🐻 Ayiqcha va asal",
        "matn": """Bir kuni kichkina ayiqcha o'rmonda sayr qilar, birdan daraxt shoxida katta asalari uyasini ko'rdi. Ichida ko'p asal bor edi.

"Voy, qanday shirinlik! Men bularni yesam naqadar mazali bo'lardi!" deb o'yladi ayiqcha.

U daraxtga chiqib, asalari uyasiga qo'l cho'zdi. Lekin asalarilar darhol hujumga o'tishdi va uni sanchadilar. Ayiqcha og'rib, daraxtdan pastga tushdi.

Keksa bo'ri otasi buni ko'rib, dedi:
— O'g'lim, asal olmoqchi bo'lsang, avval asalarilar bilan do'stlashishni o'rganishing kerak. Har narsani zo'rlik bilan olish mumkin emas.

Ayiqcha o'z xatosini tushundi. U keyingi safar sabr-toqat bilan kutdi. Kuz kelganda asalarilar uyni tark etgach, u asal oldi va hamma bilan bo'lishdi.

🎓 Xulosa: Sabr va do'stlik zo'rlikdan afzal. Har narsaga o'z vaqtida erishish mumkin."""
    },
    "qush_va_tulki": {
        "nomi": "🦊 Tulki va qarg'a",
        "matn": """Qarg'a bir katta pishloq bo'lagini tumshug'ida ushlab daraxt shoxiga qo'ndi. 

Tulki o'tib ketayotib, pishloqni ko'rdi va o'ylab qoldi: "Bu pishloqni qanday qilib olsam ekan?"

U qarg'aga yaqinlashib, shirinlab dedi:
— Ey go'zal qush! Sizning qanotlaringiz qanday chiroyli, ko'zlaringiz qanday yorqin! Ovozingiz ham shunday go'zal bo'lsa kerak. Agar bir qo'shiq aytib bersangiz, siz butun o'rmonning eng chiroyli qushi bo'lardingiz!

Qarg'a maqtovdan xursand bo'lib, qo'shiq aytmoqchi bo'ldi. Og'zini ochishi bilanoq pishloq pastga tushib ketdi.

Tulki uni chapib oldi va kuldi:
— Rahmat, do'stim! Sen qo'shiq aytishni bilmaysan, lekin maqtovga ishonishni juda yaxshi bilasan!

🎓 Xulosa: Haddan tashqari maqtovga ishonma. Har kim o'z maqsadi uchun yoqimli so'zlar aytishi mumkin."""
    },
    "bolalar_va_qurbaqalar": {
        "nomi": "🐸 Bolalar va qurbaqalar",
        "matn": """Bir necha bola ko'l yonida o'ynab, suvdagi qurbaqalarga tosh otishardi. Ular buni o'yin deb bilishardi va quvonib kulishardi.

Qurbaqalar har bir tosh tushganda qo'rqib, suv ostiga yashirinishardi. Ulardan biri jur'at qilib, suvdan boshini chiqardi va bolalarga dedi:

— Ey bolalar! Sizlar uchun bu shunchaki o'yin bo'lishi mumkin, lekin biz uchun bu hayot-mamot masalasi! Har bir tosh bizning uyimizni buzadi va oilamizni xavf ostiga qo'yadi. Iltimos, bizga shafqat qiling!

Bolalar qurbaqaning so'zlarini eshitib, o'ylab qolishdi. Ular toshlarni tashlab, kechirim so'rashdi va suvda xavfsiz o'ynashni o'rganishdi.

🎓 Xulosa: Birovlar uchun o'yin bo'lgan narsa, boshqalar uchun og'ir azob bo'lishi mumkin. Har doim boshqalarning his-tuyg'ularini hisobga olish kerak."""
    },
    "chumchuq_va_beda": {
        "nomi": "🐦 Chumchuq va beda",
        "matn": """Chumchuq yozda uya qurmasdan, shunchaki sayr qilib, qo'shiq aytib yurardi. U ertalab uyg'onib, non terar, keyin esa kun bo'yi o'ynab yurardi.

Beda esa har kuni ertalabdan kechgacha mehnat qilar, qishga oziq-ovqat yig'ardi.

Chumchuq bedani ko'rib, kulardi:
— Nega shunchalik mehnat qilyapsan? Tashqi havoda qancha shirinlik bor! Kel, men bilan o'yna!

Beda javob berdi:
— Yo'q, do'stim. Men qish uchun tayyorlanayapman. Senga ham tavsiya beraman.

Lekin chumchuq eshitmadi va o'ynashda davom etdi.

Qish kelganda, beda issiq uyasida, to'la omborida o'tirar, chumchuq esa sovuqda och qolib, bedaning eshigiga keldi:

— Iltimos, menga yordam ber! Men ochman va sovuqdan muzlayapman!

Beda shafqat qilib, chumchuqni ichkariga oldi va ovqat berdi, lekin dedi:
— Bugundan boshlab, sen ham mehnat qilishni o'rganishing kerak. Yozda o'ynagan kishi, qishda azob chekadi.

🎓 Xulosa: Bugungi mehnat - ertangi farovonlik. Ishqibozlik faqat muammolarga olib keladi."""
    },
    "sher_va_sichqon": {
        "nomi": "🦁 Sher va sichqon",
        "matn": """Qudratli sher o'rmonda uxlab yotgan edi. Bir mayda sichqon o'ynab yurib, sherning ustiga chiqib ketdi va uni uyg'otdi.

Sher g'azablanib, sichqonni panjasi bilan ushladi:
— Sen meni uyg'otganingdan so'ng, seni yeb yuboraman!

Sichqon qaltirab yolvordi:
— Iltimos, meni qo'yib yuboring! Men kichik va zaif jonzotman. Lekin bir kun kelib, sizga yordam beraman!

Sher kulib yubordi:
— Sen menga qanday yordam bera olasan? — lekin sichqonni qo'yib yubordi.

Bir necha kundan keyin sher ovchilarning tuzoqiga tushib qoldi va qattiq arqonlar bilan bog'landi. U qattiq bo'kirar, lekin ozod bo'la olmasdi.

Sichqon sherning baqirishini eshitib, yugurib keldi va arqonlarni tishlab kesib, sherni ozod qildi.

— Ko'rdingizmi, janob sher? — dedi sichqon. — Men kichik bo'lsam ham, sizga yordam bera oldim!

Sher minnatdorchilik bildirdi:
— Sen menga katta dars berding, do'stim! Hech kim juda kichik yoki ahamiyatsiz emas. Har bir jonzot qimmatli!

🎓 Xulosa: Hech kimni kichik ko'rma. Eng kichik yordam ham eng muhim paytda kerak bo'lishi mumkin."""
    }
}

# Kategoriyalar
KATEGORIYALAR = {
    "hayvonlar": {
        "nomi": "🦁 Hayvonlar haqida",
        "ertaklar": ["tilsiz_toshbaqa", "ayiqcha_va_asal", "qush_va_tulki", "sher_va_sichqon"]
    },
    "ibratli": {
        "nomi": "📚 Ibratli ertaklar",
        "ertaklar": ["bolalar_va_qurbaqalar", "chumchuq_va_beda", "qush_va_tulki"]
    },
    "qiziqarli": {
        "nomi": "😄 Qiziqarli ertaklar",
        "ertaklar": ["tilsiz_toshbaqa", "ayiqcha_va_asal"]
    }
}


# Asosiy menyu
def get_main_menu():
    keyboard = [
        [KeyboardButton(text="📖 Ertak o'qish")],
        [KeyboardButton(text="🎲 Tasodifiy ertak"), KeyboardButton(text="📚 Kategoriyalar")],
        [KeyboardButton(text="ℹ️ Bot haqida"), KeyboardButton(text="❓ Yordam")]
    ]
    return ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True)


# Kategoriyalar menyusi
def get_category_menu():
    keyboard = [
        [KeyboardButton(text="🦁 Hayvonlar haqida")],
        [KeyboardButton(text="📚 Ibratli ertaklar")],
        [KeyboardButton(text="😄 Qiziqarli ertaklar")],
        [KeyboardButton(text="🔙 Orqaga")]
    ]
    return ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True)


# Ertaklar ro'yxati
def get_stories_keyboard():
    keyboard = []
    for key, value in ERTAKLAR.items():
        keyboard.append([KeyboardButton(text=value["nomi"])])
    keyboard.append([KeyboardButton(text="🔙 Orqaga")])
    return ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True)


# Bot buyruqlarini o'rnatish
async def set_commands(bot: Bot):
    commands = [
        BotCommand(command="start", description="Botni ishga tushirish"),
        BotCommand(command="help", description="Yordam"),
        BotCommand(command="random", description="Tasodifiy ertak"),
        BotCommand(command="stories", description="Barcha ertaklar")
    ]
    await bot.set_my_commands(commands=commands)


@dp.message(Command(commands=["start"]))
async def start_handler(message: Message):
    await message.answer(
        f"Assalomu alaykum, {html.bold(message.from_user.full_name)}! 🌟\n\n"
        "📚 Men <b>UzbekStoryBot</b> - o'zbekcha ertaklar botiman!\n\n"
        "Men sizga:\n"
        "🎭 Qiziqarli ertaklar\n"
        "🦁 Hayvonlar haqida hikoyalar\n"
        "📖 Ibratli ertaklar\n"
        "🎲 Tasodifiy hikoyalar taqdim eta olaman!\n\n"
        "Quyidagi tugmalardan birini tanlang:",
        reply_markup=get_main_menu()
    )


@dp.message(Command(commands=["help"]))
async def help_handler(message: Message):
    await message.answer(
        "❓ <b>Yordam bo'limi</b>\n\n"
        "Bot quyidagi buyruqlarni qo'llab-quvvatlaydi:\n\n"
        "/start - Botni qayta ishga tushirish\n"
        "/help - Yordam olish\n"
        "/random - Tasodifiy ertak olish\n"
        "/stories - Barcha ertaklar ro'yxati\n\n"
        "Yoki quyidagi tugmalardan foydalaning:",
        reply_markup=get_main_menu()
    )


@dp.message(Command(commands=["random"]))
async def random_story(message: Message):
    story_key = random.choice(list(ERTAKLAR.keys()))
    story = ERTAKLAR[story_key]

    await message.answer(
        f"🎲 <b>Tasodifiy ertak:</b>\n\n"
        f"<b>{story['nomi']}</b>\n\n"
        f"{story['matn']}",
        reply_markup=get_main_menu()
    )


@dp.message(Command(commands=["stories"]))
async def all_stories(message: Message):
    await message.answer(
        "📚 <b>Barcha ertaklar:</b>\n\n"
        "Quyidagi ertaklardan birini tanlang:",
        reply_markup=get_stories_keyboard()
    )


@dp.message(F.text == "📖 Ertak o'qish")
async def read_story(message: Message):
    await message.answer(
        "📚 Qaysi ertakni o'qimoqchisiz?\n\n"
        "Quyidagi ro'yxatdan tanlang:",
        reply_markup=get_stories_keyboard()
    )


@dp.message(F.text == "🎲 Tasodifiy ertak")
async def random_story_btn(message: Message):
    story_key = random.choice(list(ERTAKLAR.keys()))
    story = ERTAKLAR[story_key]

    await message.answer(
        f"🎲 <b>Sizning tasodifiy ertakingiz:</b>\n\n"
        f"<b>{story['nomi']}</b>\n\n"
        f"{story['matn']}",
        reply_markup=get_main_menu()
    )


@dp.message(F.text == "📚 Kategoriyalar")
async def categories(message: Message):
    await message.answer(
        "📂 <b>Kategoriyalar:</b>\n\n"
        "Qiziqtirgan kategoriyani tanlang:",
        reply_markup=get_category_menu()
    )


@dp.message(F.text.in_(["🦁 Hayvonlar haqida", "📚 Ibratli ertaklar", "😄 Qiziqarli ertaklar"]))
async def show_category(message: Message):
    category_map = {
        "🦁 Hayvonlar haqida": "hayvonlar",
        "📚 Ibratli ertaklar": "ibratli",
        "😄 Qiziqarli ertaklar": "qiziqarli"
    }

    cat_key = category_map.get(message.text)
    if cat_key:
        category = KATEGORIYALAR[cat_key]
        stories_list = "\n".join([f"• {ERTAKLAR[story_id]['nomi']}"
                                  for story_id in category['ertaklar']])

        await message.answer(
            f"<b>{category['nomi']}</b>\n\n"
            f"Bu kategoriyada {len(category['ertaklar'])} ta ertak:\n\n"
            f"{stories_list}\n\n"
            "O'qish uchun ertak nomini tanlang:",
            reply_markup=get_stories_keyboard()
        )


@dp.message(F.text == "ℹ️ Bot haqida")
async def about_bot(message: Message):
    await message.answer(
        "ℹ️ <b>Bot haqida:</b>\n\n"
        "🤖 <b>UzbekStoryBot</b> - o'zbekcha ertaklar boti\n\n"
        "📚 Botda 6+ ta turli xil ertak mavjud\n"
        "🎯 Har bir ertak ibratli xulosa bilan\n"
        "🌟 Bolalar va kattalar uchun foydali\n\n"
        "Yaratuvchi: @itlive_09\n"
        "Versiya: 1.0\n\n"
        "Fikr-mulohazalaringiz bo'lsa, @itlive_09 ga murojaat qiling!",
        reply_markup=get_main_menu()
    )


@dp.message(F.text == "❓ Yordam")
async def help_btn(message: Message):
    await help_handler(message)


@dp.message(F.text == "🔙 Orqaga")
async def back_btn(message: Message):
    await message.answer(
        "🏠 Bosh menyu:",
        reply_markup=get_main_menu()
    )


# Ertak nomlarini tekshirish
@dp.message(F.text)
async def handle_story_selection(message: Message):
    for story_id, story in ERTAKLAR.items():
        if message.text == story["nomi"]:
            await message.answer(
                f"<b>{story['nomi']}</b>\n\n"
                f"{story['matn']}",
                reply_markup=get_main_menu()
            )
            return

    await message.answer(
        "❌ Noma'lum buyruq!\n\n"
        "Iltimos, menyudan tanlang yoki /help buyrug'ini yuboring.",
        reply_markup=get_main_menu()
    )


async def main():
    logging.info("✅ UzbekStoryBot ishga tushmoqda...")
    bot = Bot(token=API, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await set_commands(bot)
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        stream=sys.stdout,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    asyncio.run(main())