# Multilingual Humanizer: AI matnni 13 tilda insoniylashtirish

**Oʻzbekcha · [Русский](README.ru.md) · [English](README.md)**

Sunʼiy intellekt yozgandek tuyuladigan matnni **istalgan tilda** odam yozgandek qilib qayta yozadigan Claude skill. Faktlar, raqamlar, nomlar oʻzgarmaydi.

Muallif: **Mumin Kuziev** · [Telegram](https://t.me/founder_mk) · MIT litsenziyasi

## Nega kerak

Koʻp "humanizer"lar faqat ingliz tilini biladi. Boshqa tillarda AI matni boshqacha fosh boʻladi: inglizcha kalkalar ("muhim rol oʻynaydi", "bemalol murojaat qiling"), idoraviy uslub, notoʻgʻri qoʻshtirnoq, har gapda tire, notoʻgʻri hurmat darajasi. Bu skillda barcha tillar uchun bitta umumiy qoidalar toʻplami va har bir til uchun alohida paket bor.

## Tillar (13)

oʻzbek, rus, turk, arab, qozoq, nemis, polyak, italyan, fransuz, ispan, island, bolgar, rumin. Roʻyxat va holati: [README.md](README.md).

## Oʻrnatish

**Claude Code (barcha loyihalar uchun):**
```bash
git clone https://github.com/muminkuziev/multilingual-humanizer ~/.claude/skills/multilingual-humanizer
```

**Bitta loyiha uchun:** papkani repodagi `.claude/skills/multilingual-humanizer/` ga nusxalang.

**Claude.ai / Claude desktop:** repozitoriyani ZIP qilib yuklab oling, Settings → Capabilities → Skills → Upload skill.

## Foydalanish

"Bu xatni odam yozgandek qilib ber" deb yozing va matnni joylang, yoki `/multilingual-humanizer` buyrugʻi.

## Misol

Oldin:
> Shuni taʼkidlash joizki, ushbu platforma nafaqat narx hisoblash vositasi, balki biznesingizni yangi bosqichga olib chiquvchi mukammal yechimdir. Savollaringiz boʻlsa, bemalol murojaat qiling!

Keyin:
> ALU ONE — eshik-deraza sexlari uchun dastur: mijoz saytingizda oʻlcham kiritadi va narx bilan muddatni darhol koʻradi. 15 daqiqada koʻrsatib bera olaman. Payshanba qulaymi?

## Yangi til qoʻshish

`languages/_TEMPLATE.md` faylini `languages/<til-kodi>.md` nomi bilan nusxalang, ona tilida soʻzlashuvchi yozgan misollar bilan toʻldiring, `python3 scripts/check_packs.py` ni ishga tushiring va pull request oching.

## Minnatdorchilik

Muallif: Mumin Kuziev, [ALU ONE](https://aluone.pl) loyihasi uchun. Belgilarni guruhlash gʻoyasi [blader/humanizer](https://github.com/blader/humanizer) (MIT, © 2025 Siqi Chen) dan ilhomlangan. Bu repodagi matn va til paketlari originaldir.
