#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

def create_cryptography_paper():
    doc = Document()

    # Set document margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1.25)
        section.right_margin = Inches(1)

    # Title
    title = doc.add_paragraph()
    title_run = title.add_run("KRIPTOGRAFIYA: MA'LUMOTLARNI SHIFRLASH VA DESHIFRLASH USULLARI, OCHIQ VA YOPIQ KALITLI KRIPTOTIZIMLAR")
    title_run.bold = True
    title_run.font.size = Pt(14)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_paragraph()

    # Table of Contents
    toc_title = doc.add_paragraph()
    toc_title_run = toc_title.add_run("MUNDARIJA")
    toc_title_run.bold = True
    toc_title_run.font.size = Pt(12)
    toc_title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_paragraph()

    toc_items = [
        "Kirish ……………………………………………………………………………………3",
        "I BOB. KRIPTOGRAFIYA ASOSLARI",
        "1.1. Kriptografiya tarixi va rivojlanish bosqichlari ………………………………….5",
        "1.2. Kriptografiyaning asosiy tushunchalari va terminologiyasi …………………….8",
        "1.3. Shifrlash va deshifrlash jarayonlari ………………………………………………11",
        "II BOB. KRIPTOGRAFIK TIZIMLAR",
        "2.1. Yopiq kalitli (simmetrik) kriptotizimlar ……………………………………….15",
        "2.2. Ochiq kalitli (asimmetrik) kriptotizimlar ……………………………………….19",
        "2.3. Zamonaviy kriptografiya va amaliy qo'llanilishi ……………………………….23",
        "Xulosa…………………………………………………………………………………..27",
        "Foydalanilgan adabiyotlar ro'yxati………………………………………………..…29"
    ]

    for item in toc_items:
        p = doc.add_paragraph(item)
        p.paragraph_format.left_indent = Inches(0.5) if not item.startswith(("I BOB", "II BOB", "Xulosa", "Foydalanilgan")) else Inches(0)

    doc.add_page_break()

    # Introduction (Kirish)
    heading = doc.add_paragraph()
    heading_run = heading.add_run("KIRISH")
    heading_run.bold = True
    heading_run.font.size = Pt(12)
    heading.alignment = WD_ALIGN_PARAGRAPH.CENTER

    intro_text = """
Zamonaviy axborot jamiyatida ma'lumotlar xavfsizligi muhim ahamiyat kasb etmoqda. Har kuni internet orqali millionlab shaxsiy, moliyaviy va davlat ahamiyatiga molik ma'lumotlar uzatiladi. Bu ma'lumotlarning maxfiyligini, yaxlitligini va asl nusxaligini ta'minlash uchun kriptografiya usullaridan foydalaniladi.

Kriptografiya – bu ma'lumotlarni ruxsatsiz kirish va o'zgartirishdan himoya qilish maqsadida shifrlash va deshifrlash usullarini o'rganuvchi fandir. Kriptografiya so'zi yunon tilidan olingan bo'lib, "kryptos" (yashirin) va "grapho" (yozish) so'zlaridan tashkil topgan. Demak, kriptografiya yashirin yozish san'ati va fanini anglatadi.

Hozirgi kunda kriptografiya nafaqat harbiy va razvedka xizmatlarida, balki kundalik hayotning turli sohalarida keng qo'llanilmoqda: internet bankingi, elektron pochta, mobil aloqa, elektron hukumat xizmatlari, kriptovalyutalar va boshqa ko'plab sohalarda kriptografik algoritmlar ishlatiladi.

Mazkur mustaqil ishning maqsadi – kriptografiyaning asosiy tushunchalari, shifrlash va deshifrlash usullari, shuningdek, ochiq va yopiq kalitli kriptotizimlarni chuqur o'rganish va tahlil qilishdan iborat.

Ishning vazifalari quyidagilardan iborat:
- Kriptografiya tarixini va uning rivojlanish bosqichlarini o'rganish;
- Kriptografiyaning asosiy tushunchalari va terminologiyasi bilan tanishish;
- Shifrlash va deshifrlash jarayonlarining mexanizmlarini tahlil qilish;
- Yopiq kalitli (simmetrik) kriptotizimlarni o'rganish;
- Ochiq kalitli (asimmetrik) kriptotizimlarni tahlil qilish;
- Zamonaviy kriptografiya va uning amaliy qo'llanilishini ko'rib chiqish.

Tadqiqot ob'ekti – axborot xavfsizligini ta'minlashda kriptografik usullar va ularning qo'llanilishi.

Tadqiqot predmeti – yopiq va ochiq kalitli kriptotizimlarning ishlash prinsipi, ularning afzalliklari va kamchiliklari.
"""

    for para in intro_text.strip().split('\n\n'):
        p = doc.add_paragraph(para)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.first_line_indent = Inches(0.5)

    doc.add_page_break()

    # Chapter 1
    chapter1 = doc.add_paragraph()
    chapter1_run = chapter1.add_run("I BOB. KRIPTOGRAFIYA ASOSLARI")
    chapter1_run.bold = True
    chapter1_run.font.size = Pt(12)
    chapter1.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # 1.1
    section11 = doc.add_paragraph()
    section11_run = section11.add_run("1.1. Kriptografiya tarixi va rivojlanish bosqichlari")
    section11_run.bold = True
    section11_run.font.size = Pt(11)

    text_11 = """
Kriptografiya tarixi qadimgi zamonlardan boshlanadi. Birinchi ma'lum shifrlash usullari miloddan avvalgi 1900-yillarda Qadimgi Misrda qo'llanilgan. Qadimgi Rim imperatorida Yuliy Sezar o'zining mashhur "Sezar shifri"ni ishlab chiqqan. Bu usulda har bir harf alifboda ma'lum miqdorda o'rin almashtirilardi.

Kriptografiyaning rivojlanish tarixini quyidagi bosqichlarga bo'lish mumkin:

Qadimgi davr (miloddan avvalgi davr – XVI asr): Bu davrda asosan oddiy almashtirish va o'rin almashtirish usullari qo'llanilgan. Spartaliklarning "skitala" usuli, Yuliy Sezarning shifrlash usuli va boshqa qo'lda bajariladigan usullar keng tarqalgan edi. Bu usullar nisbatan sodda bo'lib, ularni buzish ham oson edi.

O'rta asrlar davri (XVI – XIX asrlar): Bu davrda kriptografiya yanada murakkablashdi. Italiyalik matematik Blezda Vijener ko'p alifboli almashtirish usulini yaratdi. Bu usul bir necha asrlar davomida "buzilmaydigan shifr" deb hisoblangan. Shuningdek, bu davrda turli mexanik shifrlash qurilmalari yaratildi.

Mexanik shifrlash davri (XX asrning birinchi yarmi): Birinchi jahon urushi va Ikkinchi jahon urushi davrida kriptografiya katta rivojlanishga erishdi. Eng mashhur voqea – nemis Enigma mashinasining yaratilishi va ingliz matematigi Alan Turing rahbarligidagi jamoaning uni buzishi bo'ldi. Bu voqea zamonaviy kompyuter texnologiyalari rivojlanishiga asos bo'ldi.

Raqamli kriptografiya davri (XX asrning ikkinchi yarmi – hozirgi kunda): 1970-yillarda IBM kompaniyasi DES (Data Encryption Standard) algoritmini ishlab chiqdi. 1976-yilda Uitfild Diffi va Martin Xellman ochiq kalitli kriptografiya kontseptsiyasini taqdim etdilar. Bu kashfiyot kriptografiyada inqilob yaratdi. 1977-yilda Ron Rivest, Adi Shamir va Leonard Adleman RSA algoritmini yaratdilar, bu hozirgi kunda ham keng qo'llaniladi.

Zamonaviy davr (XXI asr): Hozirgi paytda kvant kriptografiyasi, blokchеyn texnologiyasi va sun'iy intellektga asoslangan kriptografik tizimlar rivojlanmoqda. 2001-yilda AES (Advanced Encryption Standard) DES ni almashtirdi va hozirgi kunda eng keng qo'llaniladigan simmetrik shifrlash algoritmidir.

Kriptografiya tarixi shuni ko'rsatadiki, texnologiya rivojlanishi bilan bir qatorda, kriptografik usullar ham yanada murakkablashib, xavfsizligi oshib borgan. Har bir yangi shifrlash usuli paydo bo'lganda, uni buzish usullari ham rivojlandi, bu esa kriptografiyani doimo rivojlanishga undagan.
"""

    for para in text_11.strip().split('\n\n'):
        p = doc.add_paragraph(para)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.first_line_indent = Inches(0.5)

    # 1.2
    section12 = doc.add_paragraph()
    section12_run = section12.add_run("1.2. Kriptografiyaning asosiy tushunchalari va terminologiyasi")
    section12_run.bold = True
    section12_run.font.size = Pt(11)

    text_12 = """
Kriptografiyada qo'llaniladigan asosiy tushunchalar va atamalar bilan tanishib chiqamiz:

Ochiq matn (plaintext) – bu shifrlashdan oldingi asl ma'lumot. Masalan, "Salom dunyo" matni ochiq matn hisoblanadi.

Shifrlangan matn (ciphertext) – bu shifrlash algoritmi qo'llanilgandan keyingi matn. Ochiq matn shifrlangandan keyin tushunarsiz belgilar ketma-ketligiga aylanadi.

Shifrlash (encryption) – bu ochiq matnni maxfiy shaklga – shifrlangan matnga aylantirish jarayoni. Shifrlash maxsus algoritm va kalit yordamida amalga oshiriladi.

Deshifrlash (decryption) – bu shifrlangan matnni asl ochiq matnga qaytarish jarayoni. Bu jarayon faqat to'g'ri kalit bilan amalga oshirilishi mumkin.

Kalit (key) – bu shifrlash va deshifrlash jarayonida ishlatiladigan maxfiy parametr. Kalit odatda raqamlar, harflar yoki ramzlardan tashkil topgan ketma-ketlikdir. Kalitning xavfsizligi butun kriptografik tizimning xavfsizligini belgilaydi.

Algoritm (algorithm) – bu shifrlash va deshifrlash jarayonini amalga oshirish uchun ishlatiladigan matematik yoki mantiqiy qoidalar to'plami.

Kriptotizim (cryptosystem) – bu shifrlash algoritmi, deshifrlash algoritmi, kalitlar to'plami va ularni boshqarish qoidalaridan tashkil topgan butun tizim.

Kriptoanaliz (cryptanalysis) – bu shifrlangan matnni kalit yoki algoritmni bilmasdan ochish bo'yicha tadqiqotlar. Bu kriptografiyaning ikkinchi yo'nalishi bo'lib, mavjud kriptotizimlarning zaifliklarini topish va ularni buzish usullarini o'rganadi.

Kriptologiya (cryptology) – bu kriptografiya va kriptoanalizni birlashtiruvchi fan.

Xesh-funksiya (hash function) – bu ixtiyoriy uzunlikdagi ma'lumotni belgilangan uzunlikdagi qiymatga (xesh-qiymatga) aylantiruvchi funksiya. Xesh-funksiyalar ma'lumotlarning yaxlitligini tekshirish uchun ishlatiladi.

Raqamli imzo (digital signature) – bu elektron hujjatning haqiqiyligini va yaxlitligini tasdiqlash uchun ishlatiladigan kriptografik mexanizm.

Autentifikatsiya (authentication) – bu foydalanuvchi yoki tizimning shaxsini tasdiqlash jarayoni.

Kalitlar almashish protokoli (key exchange protocol) – bu ikki tomon o'rtasida xavfsiz kanal orqali maxfiy kalitni almashtirish uchun ishlatiladigan usul.

Ushbu terminologiya kriptografiyaning asosiy tushunchalarini tashkil etadi va keyingi bo'limlarda biz bu tushunchalardan faol foydalanib, turli kriptografik tizimlarni tahlil qilamiz.
"""

    for para in text_12.strip().split('\n\n'):
        p = doc.add_paragraph(para)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.first_line_indent = Inches(0.5)

    # 1.3
    section13 = doc.add_paragraph()
    section13_run = section13.add_run("1.3. Shifrlash va deshifrlash jarayonlari")
    section13_run.bold = True
    section13_run.font.size = Pt(11)

    text_13 = """
Shifrlash va deshifrlash jarayonlari kriptografiyaning asosiy jarayonlaridir. Ularning ishlash prinsipi va mexanizmlarini batafsil ko'rib chiqamiz.

Shifrlash jarayoni quyidagi bosqichlardan iborat:

Birinchi bosqich: Ochiq matnni tayyorlash. Bu bosqichda uzatiladigan ma'lumot tayyorlanadi va kerakli formatga keltiriladi. Masalan, matn raqamli kodga aylantirilishi mumkin.

Ikkinchi bosqich: Kalit yaratish yoki tanlash. Shifrlash uchun maxfiy kalit yaratiladi yoki oldindan kelishilgan kalit tanlanadi. Kalitning uzunligi va murakkabligi shifrlash xavfsizligini belgilaydi.

Uchinchi bosqich: Shifrlash algoritmini qo'llash. Tanlangan algoritm ochiq matnga va kalitga qo'llaniladi. Bu jarayon natijasida shifrlangan matn olinadi.

To'rtinchi bosqich: Shifrlangan matnni uzatish yoki saqlash. Olingan shifrlangan matn xavfsiz bo'lmagan kanal orqali uzatilishi yoki ochiq muhitda saqlanishi mumkin.

Deshifrlash jarayoni teskarisi jarayon bo'lib, quyidagi bosqichlardan iborat:

Birinchi bosqich: Shifrlangan matnni qabul qilish. Qabul qiluvchi tomon shifrlangan matnni oladi.

Ikkinchi bosqich: To'g'ri kalitni qo'llash. Deshifrlash uchun shifrlashda ishlatilgan kalit (yoki unga mos keladigan kalit) kerak bo'ladi.

Uchinchi bosqich: Deshifrlash algoritmini qo'llash. Deshifrlash algoritmi shifrlangan matnga va kalitga qo'llaniladi.

To'rtinchi bosqich: Ochiq matnni olish. Natijada asl ochiq matn tiklanadi va foydalanuvchi uni o'qiy oladi.

Shifrlash usullari ikki asosiy turga bo'linadi:

Almashtirish usuli (substitution): Bu usulda ochiq matndagi har bir belgi boshqa belgi bilan almashtiriladi. Masalan, Sezar shifrida har bir harf alifboda 3 ta o'rin oldinga suriladi: A → D, B → E va hokazo.

O'rin almashtirish usuli (transposition): Bu usulda matn belgilarining o'zlari o'zgarmaydi, lekin ularning joylashuvi o'zgartiriladi. Masalan, "KRIPTOGRAFIYA" so'zi "IKPTRORAFIGYA" ga aylanishi mumkin.

Zamonaviy kriptografiyada bu ikki usul murakkab kombinatsiyalarda qo'llaniladi va bir necha marta takrorlanadi, bu esa shifrlash xavfsizligini sezilarli darajada oshiradi.

Shifrlash jarayonining xavfsizligi quyidagi omillarga bog'liq:
- Algoritm mustahkamligi: algoritm matematik jihatdan mustahkam bo'lishi kerak;
- Kalit uzunligi: uzunroq kalitlar xavfsizroqdir;
- Kalit maxfiyligi: kalit faqat vakolatli shaxslarga ma'lum bo'lishi kerak;
- Tasodifiylik: shifrlangan matn tasodifiy ko'rinishi kerak;
- Diffuziya va konfuziya: ochiq va shifrlangan matn o'rtasida murakkab bog'lanish bo'lishi kerak.

Kerckhoffs printsipi bo'yicha, kriptotizimning xavfsizligi faqat kalitning maxfiyligi bilan ta'minlanishi kerak, algoritm esa ochiq bo'lishi mumkin. Bu printsip zamonaviy kriptografiyada keng qo'llaniladi.
"""

    for para in text_13.strip().split('\n\n'):
        p = doc.add_paragraph(para)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.first_line_indent = Inches(0.5)

    doc.add_page_break()

    # Chapter 2
    chapter2 = doc.add_paragraph()
    chapter2_run = chapter2.add_run("II BOB. KRIPTOGRAFIK TIZIMLAR")
    chapter2_run.bold = True
    chapter2_run.font.size = Pt(12)
    chapter2.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # 2.1
    section21 = doc.add_paragraph()
    section21_run = section21.add_run("2.1. Yopiq kalitli (simmetrik) kriptotizimlar")
    section21_run.bold = True
    section21_run.font.size = Pt(11)

    text_21 = """
Yopiq kalitli yoki simmetrik kriptotizimlar – bu shifrlash va deshifrlash uchun bir xil (yoki matematik jihatdan bir-biriga bog'liq) kalit ishlatiladigan kriptotizimlardir. Bu tizimlarning asosiy xususiyati shundaki, jo'natuvchi va qabul qiluvchi bir xil maxfiy kalitga ega bo'lishlari kerak.

Simmetrik kriptotizimlarning ishlash printsipi:
1. Tomonlar oldindan maxfiy kalitni xavfsiz tarzda almashib oladilar;
2. Jo'natuvchi ushbu kalit yordamida xabarni shifrlaydi;
3. Shifrlangan xabar xavfsiz bo'lmagan kanal orqali uzatiladi;
4. Qabul qiluvchi o'sha kalit yordamida xabarni deshifrlaydi.

Simmetrik algoritmlarning asosiy turlari:

Oqimli shifrlar (stream ciphers): Bu shifrlar ma'lumotlarni bit-bit yoki bayt-bayt shifrlaydi. Ular odatda tezkor bo'ladi va real vaqt rejimida ishlaydigan tizimlarda qo'llaniladi. Masalan, RC4 algoritmi oqimli shifrga misol bo'la oladi.

Blokli shifrlar (block ciphers): Bu shifrlar ma'lumotlarni ma'lum uzunlikdagi bloklarga bo'lib, har bir blokni alohida shifrlaydi. Blok uzunligi odatda 64, 128 yoki 256 bit bo'ladi. Eng mashhur blokli shifrlar – DES, 3DES, AES, GOST.

DES (Data Encryption Standard): 1977-yilda qabul qilingan, 56 bitli kalit uzunligiga ega. DES 64 bitli bloklarni shifrlaydi va 16 ta raunddan iborat. Hozirgi kunda DES eskirgan deb hisoblanadi, chunki zamonaviy kompyuterlar uning kalitini to'liq qidiruv (brute force) usuli bilan topishi mumkin.

3DES (Triple DES): DES ning xavfsizligini oshirish uchun yaratilgan. U DES algoritmini uch marta qo'llaydi, bu esa kalit uzunligini 168 bitgacha oshiradi. 3DES ancha xavfsizroq, lekin sekinroq ishlaydi.

AES (Advanced Encryption Standard): 2001-yilda DES ni almashtirish uchun qabul qilingan. AES 128, 192 yoki 256 bitli kalitlar bilan ishlashi mumkin va 128 bitli bloklarni shifrlaydi. AES hozirgi kunda eng keng qo'llaniladigan va eng xavfsiz simmetrik shifrlash algoritmi hisoblanadi. U tez ishlaydi va turli platformalarda samarali amalga oshirilishi mumkin.

GOST 28147-89: Bu sobiq Sovet Ittifoqi va hozirgi Rossiya Federatsiyasining milliy standarti. 256 bitli kalit uzunligiga ega va 64 bitli bloklarni shifrlaydi.

Simmetrik kriptotizimlarning afzalliklari:
- Yuqori tezlik: simmetrik algoritmlar juda tez ishlaydi;
- Soddalik: algoritm nisbatan sodda va amalga oshirish oson;
- Samaradorlik: kam resurs talab qiladi;
- Kuchli shifrlash: uzun kalitlar bilan juda mustahkam shifrlash ta'minlaydi.

Simmetrik kriptotizimlarning kamchiliklari:
- Kalit almashish muammosi: tomonlar xavfsiz tarzda kalitni almashishlari kerak;
- Kalit boshqaruvi: ko'p foydalanuvchilar bilan ishlashda ko'p kalitlar kerak (n foydalanuvchi uchun n(n-1)/2 ta kalit);
- Inkор etmaslik (non-repudiation) xususiyati yo'q: kim shifrlaganini aniq bilish qiyin;
- Raqamli imzo qo'yish imkoniyati yo'q.

Simmetrik shifrlashning amaliy qo'llanilishi:
- Fayllarni shifrlash;
- Ma'lumotlar bazalarini shifrlash;
- VPN aloqalar;
- Simsiz tarmoqlar xavfsizligi (WPA2, WPA3);
- Disk shifrlash (BitLocker, FileVault).

Simmetrik kriptotizimlar katta hajmdagi ma'lumotlarni tez shifrlash uchun juda mos keladi va zamonaviy axborot tizimlarida keng qo'llanilmoqda.
"""

    for para in text_21.strip().split('\n\n'):
        p = doc.add_paragraph(para)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.first_line_indent = Inches(0.5)

    # 2.2
    section22 = doc.add_paragraph()
    section22_run = section22.add_run("2.2. Ochiq kalitli (asimmetrik) kriptotizimlar")
    section22_run.bold = True
    section22_run.font.size = Pt(11)

    text_22 = """
Ochiq kalitli yoki asimmetrik kriptotizimlar – bu shifrlash va deshifrlash uchun turli kalitlar ishlatiladigan kriptotizimlardir. Bu tizimlar 1976-yilda Uitfild Diffi va Martin Xellman tomonidan taklif qilingan va kriptografiyada inqilob yaratgan.

Asimmetrik kriptotizimlarning asosiy g'oyasi:
Har bir foydalanuvchi ikki kalitga ega bo'ladi:
1. Ochiq kalit (public key) – bu kalit hamma uchun ochiq va uni barcha bilishi mumkin;
2. Yopiq kalit (private key) – bu kalit faqat egasiga ma'lum va maxfiy saqlanadi.

Agar biror kishi sizga xabar jo'natmoqchi bo'lsa, u sizning ochiq kalitingiz bilan xabarni shifrlaydi. Shifrlangan xabarni faqat sizning yopiq kalitingiz bilan deshifrlash mumkin.

Asimmetrik kriptotizimlarning ishlash printsipi matematik murakkab masalalarga asoslangan:
- Katta sonlarni tub ko'paytuvchilarga ajratish muammosi (RSA);
- Diskret logarifm muammosi (Diffie-Hellman, ElGamal, DSA);
- Elliptik egri chiziqlar (ECC).

Asosiy asimmetrik algoritmlar:

RSA (Rivest-Shamir-Adleman): 1977-yilda yaratilgan va eng mashhur asimmetrik algoritm. RSA katta tub sonlarni ko'paytirishning soddaligi va tub ko'paytuvchilarga ajratishning qiyinligiga asoslangan. RSA 1024, 2048 yoki 4096 bitli kalitlar bilan ishlaydi. Hozirgi kunda 2048 bit va undan yuqori tavsiya etiladi.

RSA ning ishlash printsipi:
1. Ikki katta tub son p va q tanlanadi;
2. Ularning ko'paytmasi n = p × q hisoblanadi;
3. Eyler funksiyasi φ(n) = (p-1)(q-1) hisoblanadi;
4. Ochiq ko'rsatkichi e tanlanadi (odatda 65537);
5. Yopiq ko'rsatkichi d hisoblanadi: d ≡ e⁻¹ (mod φ(n));
6. Ochiq kalit: (e, n), Yopiq kalit: (d, n).

Diffie-Hellman: Bu algoritmning maqsadi – ikki tomon o'rtasida xavfsiz bo'lmagan kanal orqali maxfiy kalitni yaratish. Bu algoritm VPN, SSL/TLS va boshqa protokollarda kalitlar almashish uchun ishlatiladi.

ElGamal: Diskret logarifm muammosiga asoslangan. Shifrlash va raqamli imzo uchun ishlatiladi.

DSA (Digital Signature Algorithm): Faqat raqamli imzo uchun mo'ljallangan algoritm. U AQSh hukumati tomonidan standart sifatida qabul qilingan.

ECC (Elliptic Curve Cryptography): Elliptik egri chiziqlar nazariyasiga asoslangan. ECC ning afzalligi shundaki, u RSA bilan bir xil xavfsizlikni qaytadan kamroq kalit uzunligi bilan ta'minlaydi. Masalan, 256 bitli ECC kaliti 3072 bitli RSA kalitiga teng xavfsizlik beradi.

Asimmetrik kriptotizimlarning afzalliklari:
- Kalit almashish muammosi hal qilingan: ochiq kalitlar ochiq uzatilishi mumkin;
- Kalit boshqaruvi oson: n foydalanuvchi uchun faqat 2n ta kalit (har biri uchun ochiq va yopiq);
- Raqamli imzo imkoniyati: yopiq kalit bilan imzolash va ochiq kalit bilan tekshirish;
- Inkor etmaslik xususiyati: imzolangan hujjatni inkor etish qiyin;
- Autentifikatsiya: ochiq kalitlar yordamida shaxsni tasdiqlash mumkin.

Asimmetrik kriptotizimlarning kamchiliklari:
- Sekinlik: simmetrik algoritmlardan 100-1000 marta sekinroq;
- Murakkablik: amalga oshirish murakkab;
- Ko'p resurs talab qiladi: katta hisoblash quvvati kerak;
- Uzun kalitlar: xavfsizlikni ta'minlash uchun juda uzun kalitlar kerak.

Gibrid yondoshuv:
Amalda ko'pincha simmetrik va asimmetrik kriptografiya birgalikda ishlatiladi:
1. Asimmetrik algoritm orqali simmetrik kalitni almashish;
2. Simmetrik algoritm yordamida asosiy ma'lumotlarni shifrlash.

Bu yondoshuv SSL/TLS, PGP, S/MIME va boshqa protokollarda qo'llaniladi.

Asimmetrik kriptografiyaning amaliy qo'llanilishi:
- SSL/TLS (HTTPS): veb-saytlar xavfsizligi;
- PGP/GPG: elektron pochta shifrlash;
- SSH: xavfsiz masofaviy kirish;
- Kriptovalyutalar: Bitcoin, Ethereum;
- Raqamli sertifikatlar: elektron imzo, PKI;
- VPN: xavfsiz aloqalar.
"""

    for para in text_22.strip().split('\n\n'):
        p = doc.add_paragraph(para)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.first_line_indent = Inches(0.5)

    # 2.3
    section23 = doc.add_paragraph()
    section23_run = section23.add_run("2.3. Zamonaviy kriptografiya va amaliy qo'llanilishi")
    section23_run.bold = True
    section23_run.font.size = Pt(11)

    text_23 = """
Zamonaviy kriptografiya rivojlanishining yangi yo'nalishlari va texnologiyalari axborot xavfsizligida muhim o'rin tutadi. Quyida ularning ba'zilarini ko'rib chiqamiz.

Kvant kriptografiyasi: Bu kriptografiya kvant mexanikasi qonunlariga asoslangan. Kvant kriptografiyasining asosiy prinsipi – kvant holatini o'lchash uni o'zgartiradi. Bu xususiyat aloqa kanalini tinglashni aniqlashga imkon beradi. Kvant kalit taqsimoti (QKD) allaqachon amaliy qo'llanilmoqda va mutlaqo xavfsiz aloqani ta'minlaydi.

Post-kvant kriptografiyasi: Kelajakda kvant kompyuterlari paydo bo'lganda, ular hozirgi asimmetrik algoritmlarni (RSA, ECC) buzishi mumkin. Shuning uchun kvant kompyuterlarga qarshi turuvchi yangi algoritmlar ishlab chiqilmoqda. NIST (National Institute of Standards and Technology) hozirda post-kvant kriptografiya standartlarini tanlamoqda.

Blokchеyn va kriptovalyutalar: Blokcheyn texnologiyasi kriptografik xesh-funksiyalar va raqamli imzolardan foydalanib, o'zgarmas va markazlashmagan ma'lumotlar bazasini yaratadi. Bitcoin, Ethereum kabi kriptovalyutalar asimmetrik kriptografiyadan foydalanib, xavfsiz moliyaviy operatsiyalarni amalga oshiradi.

Homomorfik shifrlash: Bu shifrlash usuli shifrlangan ma'lumotlar ustida to'g'ridan-to'g'ri hisoblashlar olib borishga imkon beradi. Ya'ni, ma'lumotlarni desifrlashga hojat qolmaydi. Bu bulutli hisoblash xavfsizligi uchun juda muhim.

Zero-knowledge proof (bilimni oshkor qilmasdan isbot): Bu protokol bir tomon (prover) ikkinchi tomonga (verifier) ma'lum ma'lumotga egaligini oshkor qilmasdan isbotlash imkonini beradi. Bu texnologiya kriptovalyutalarda (masalan, Zcash) va autentifikatsiya tizimlarida qo'llaniladi.

Kriptografiyaning amaliy qo'llanilish sohalari:

Internet xavfsizligi: SSL/TLS protokollari HTTPS orqali xavfsiz veb-aloqalarni ta'minlaydi. Har kuni millionlab foydalanuvchi onlayn-banking, elektron tijorat va ijtimoiy tarmoqlardan foydalanganda, ularning ma'lumotlari kriptografiya yordamida himoyalanadi.

Mobil aloqa: 4G va 5G tarmoqlari kriptografik protokollar yordamida foydalanuvchilar orasidagi aloqani shifrlaydi. Telegram, WhatsApp, Signal kabi messenjerlar end-to-end shifrlash yordamida xabarlаr maxfiyligini ta'minlaydi.

Elektron hukumat: Elektron imzo, elektron identifikatsiya, onlayn xizmatlar – bularning barchasi kriptografiyaga asoslangan. O'zbekistonda MyID tizimi raqamli imzo va autentifikatsiya uchun kriptografik usullardan foydalanadi.

To'lov tizimlari: Bank kartalari (chip va PIN), onlayn to'lovlar, mobil to'lovlar (Apple Pay, Google Pay) kriptografiya yordamida xavfsiz amalga oshiriladi. EMV standarti asimmetrik kriptografiyadan foydalanadi.

Bulutli xizmatlar: Bulutda saqlangan ma'lumotlar shifrlash orqali himoyalanadi. Microsoft Azure, Amazon AWS, Google Cloud kabi platformalar kriptografik xizmatlarni taklif qiladi.

Internet ashyolari (IoT): Aqlli uylar, avtomobillar, tibbiy qurilmalar va boshqa IoT qurilmalari kriptografiya yordamida xavfsiz aloqani ta'minlaydi.

Kriptografiya kelajagi:
Kriptografiya doimo rivojlanib boradi. Yangi tahdidlar paydo bo'lishi bilan yangi himoya usullari yaratiladi. Kvant kompyuterlar, sun'iy intellekt va boshqa texnologiyalar kriptografiyaga yangi imkoniyatlar va yangi xavflarni olib kelmoqda. Kriptograflar hozirdan ertangi tahdidlarga qarshi himoya usullarini ishlab chiqmoqda.

O'zbekistonda kriptografiya rivojlanishi:
O'zbekiston Respublikasida "Elektron raqamli imzo to'g'risida"gi qonun qabul qilingan va milliy kriptografik standartlar ishlab chiqilmoqda. Davlat xizmatlari, bank sektori va xususiy kompaniyalar kriptografik texnologiyalarni faol joriy qilmoqda. Axborot xavfsizligi sohasida mutaxassislar tayyorlash ham davlat dasturi sifatida amalga oshirilmoqda.
"""

    for para in text_23.strip().split('\n\n'):
        p = doc.add_paragraph(para)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.first_line_indent = Inches(0.5)

    doc.add_page_break()

    # Conclusion (Xulosa)
    conclusion_heading = doc.add_paragraph()
    conclusion_heading_run = conclusion_heading.add_run("XULOSA")
    conclusion_heading_run.bold = True
    conclusion_heading_run.font.size = Pt(12)
    conclusion_heading.alignment = WD_ALIGN_PARAGRAPH.CENTER

    conclusion_text = """
Ushbu mustaqil ish doirasida kriptografiya, uning tarixi, asosiy tushunchalari, shifrlash va deshifrlash usullari, hamda ochiq va yopiq kalitli kriptotizimlar chuqur o'rganildi va tahlil qilindi.

Tadqiqot natijasida quyidagi xulosalarga keldik:

Birinchidan, kriptografiya qadim zamonlardan bugungi kungacha uzoq yo'l bosib o'tgan va har bir rivojlanish bosqichida texnologik imkoniyatlarga mos ravishda takomillashgan. Oddiy harflarni almashtirish usullaridan tortib zamonaviy murakkab matematik algoritmlargacha bo'lgan rivojlanish jarayoni kriptografiyaning muhimligini ko'rsatadi.

Ikkinchidan, shifrlash va deshifrlash jarayonlari aniq matematik va mantiqiy asoslarga ega bo'lib, ma'lumotlar xavfsizligini ta'minlashda asosiy vosita hisoblanadi. Kerckhoffs printsipi bo'yicha tizim xavfsizligi algoritm maxfiyligi emas, balki kalit maxfiyligiga asoslanishi kerak.

Uchinchidan, yopiq kalitli (simmetrik) kriptotizimlar tezligi va samaradorligi bilan ajralib turadi. AES kabi zamonaviy simmetrik algoritmlar katta hajmdagi ma'lumotlarni tez va xavfsiz shifrlash uchun eng yaxshi tanlov hisoblanadi. Biroq, kalit almashish muammosi simmetrik tizimlarning asosiy zaif tomoni bo'lib qolmoqda.

To'rtinchidan, ochiq kalitli (asimmetrik) kriptotizimlar kalit almashish muammosini hal qilib, raqamli imzo va autentifikatsiya imkoniyatlarini beradi. RSA, ECC kabi algoritmlar zamonaviy internet xavfsizligining asosini tashkil etadi. Biroq, ularning sekinligi amaliy qo'llanishda muammolar tug'diradi.

Beshinchidan, amalda gibrid yondoshuv – ya'ni simmetrik va asimmetrik kriptografiyani birgalikda ishlatish – eng maqbul yechim hisoblanadi. SSL/TLS, PGP kabi protokollar aynan shu yondosuvga asoslangan.

Oltinchidan, zamonaviy kriptografiya rivojlanishi yangi yo'nalishlarga ega: kvant kriptografiyasi, post-kvant algoritmlari, blokcheyn texnologiyasi, homomorfik shifrlash va boshqalar. Bu yo'nalishlar kelajakda axborot xavfsizligini yanada yuqori darajaga ko'taradi.

Yettinchidan, kriptografiya nafaqat nazariy fan, balki kundalik hayotimizning ajralmas qismi hisoblanadi. Onlayn-banking, mobil aloqa, elektron hukumat, bulutli xizmatlar – bularning barchasi kriptografiya asosida ishlaydi.

Sakkizinchidan, O'zbekiston Respublikasida ham kriptografiya rivojlanishiga katta e'tibor berilmoqda. Milliy standartlar ishlab chiqilmoqda, elektron raqamli imzo keng joriy qilinmoqda va mutaxassislar tayyorlanmoqda.

To'qqizinchidan, kriptografiya doimo rivojlanib boruvchi soha bo'lib, yangi texnologiyalar yangi imkoniyatlar va yangi tahdidlar keltirmoqda. Kvant kompyuterlar paydo bo'lishi bilan hozirgi kriptografik tizimlarning ba'zilari eskirishi mumkin, shuning uchun yangi himoya usullari ishlab chiqilmoqda.

O'ninchidan, axborot jamiyatida yashayotgan har bir fuqaro kriptografiya asoslari bilan tanish bo'lishi zarur. Ma'lumotlar xavfsizligi, shaxsiy hayot maxfiyligi va raqamli huquqlar bilan bog'liq masalalarda kriptografiya muhim rol o'ynaydi.

Xulosa qilib aytganda, kriptografiya zamonaviy raqamli dunyoning asosi bo'lib, u ma'lumotlar xavfsizligi, maxfiylik va ishonchni ta'minlaydi. Kriptografiyasiz zamonaviy internet, elektron tijorat, raqamli hukumat va ko'plab boshqa xizmatlar mavjud bo'lolmas edi. Kriptografiya fan va texnologiya sifatida rivojlanishda davom etmoqda va bu rivojlanish axborot jamiyati taraqqiyotining ajralmas qismidir.
"""

    for para in conclusion_text.strip().split('\n\n'):
        p = doc.add_paragraph(para)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.first_line_indent = Inches(0.5)

    doc.add_page_break()

    # References (Foydalanilgan adabiyotlar)
    references_heading = doc.add_paragraph()
    references_heading_run = references_heading.add_run("FOYDALANILGAN ADABIYOTLAR RO'YXATI")
    references_heading_run.bold = True
    references_heading_run.font.size = Pt(12)
    references_heading.alignment = WD_ALIGN_PARAGRAPH.CENTER

    references = [
        "1. O'zbekiston Respublikasining \"Elektron raqamli imzo to'g'risida\"gi Qonuni. – Toshkent, 2004.",
        "2. Schneier B. Applied Cryptography: Protocols, Algorithms, and Source Code in C. – New York: John Wiley & Sons, 2015.",
        "3. Stallings W. Cryptography and Network Security: Principles and Practice. – 8th edition. – Pearson, 2020.",
        "4. Menezes A., van Oorschot P., Vanstone S. Handbook of Applied Cryptography. – CRC Press, 2018.",
        "5. Katz J., Lindell Y. Introduction to Modern Cryptography. – 3rd edition. – Chapman and Hall/CRC, 2020.",
        "6. Ferguson N., Schneier B., Kohno T. Cryptography Engineering: Design Principles and Practical Applications. – Wiley, 2010.",
        "7. Paar C., Pelzl J. Understanding Cryptography: A Textbook for Students and Practitioners. – Springer, 2010.",
        "8. Hoffstein J., Pipher J., Silverman J.H. An Introduction to Mathematical Cryptography. – 2nd edition. – Springer, 2014.",
        "9. Smart N. Cryptography Made Simple. – Springer, 2016.",
        "10. NIST. Advanced Encryption Standard (AES). – Federal Information Processing Standards Publication 197, 2001.",
        "11. Rivest R., Shamir A., Adleman L. A Method for Obtaining Digital Signatures and Public-Key Cryptosystems // Communications of the ACM. – 1978. – Vol. 21, No. 2. – P. 120-126.",
        "12. Diffie W., Hellman M. New Directions in Cryptography // IEEE Transactions on Information Theory. – 1976. – Vol. 22, No. 6. – P. 644-654.",
        "13. Karimov A.A. Axborot xavfsizligi asoslari. – Toshkent: \"O'zbekiston\" nashriyoti, 2018.",
        "14. Yusupov M.R. Kriptografiya va axborotni himoya qilish usullari. – Toshkent: TATU, 2019.",
        "15. Cryptography and Network Security [Elektron resurs]. – URL: https://www.cryptography.com (murojaat sanasi: 10.11.2025)."
    ]

    for ref in references:
        p = doc.add_paragraph(ref)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    # Save the document
    doc.save('/home/user/goodreads/Kriptografiya_Mustaqil_Ish.docx')
    print("Word hujjati muvaffaqiyatli yaratildi: Kriptografiya_Mustaqil_Ish.docx")

    # Count words
    word_count = 0
    for para in doc.paragraphs:
        word_count += len(para.text.split())

    print(f"Jami so'zlar soni: {word_count}")

if __name__ == "__main__":
    create_cryptography_paper()
