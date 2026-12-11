# Multilingual Humanizer: humanize AI text in 13 languages

**[Oʻzbekcha](README.uz.md) · [Русский](README.ru.md) · English**

![languages](https://img.shields.io/badge/languages-13-blue) ![license](https://img.shields.io/badge/license-MIT-green) ![Claude skill](https://img.shields.io/badge/Claude-skill-orange)

**Uzbek · Russian · Turkish · Arabic · Kazakh · German · Polish · Italian · French · Spanish · Icelandic · Bulgarian · Romanian** — and one file per new language.

A free, open-source **AI text humanizer** for Claude. It rewrites ChatGPT-, Claude- or machine-translated text in **any language** so it reads like a person wrote it, and it keeps every fact, name, number and link unchanged.

Created by **Mumin Kuziev** · [Telegram](https://t.me/founder_mk) · MIT License

## Why

Most "humanizer" tools only know English tells. In other languages AI text gives itself away differently: English calques ("plays a key role", "don't hesitate to contact us"), bureaucratic style, wrong quotation marks, a dash in every sentence, the wrong level of politeness. Multilingual Humanizer keeps one set of structural rules for every language and adds a small pack per language.

## Languages (13)

| Code | Language | Status |
|---|---|---|
| `uz` | Oʻzbek | v1.0 |
| `ru` | Русский | v1.0 |
| `tr` | Türkçe | v1.0 |
| `ar` | العربية | v1.0 |
| `kk` | Қазақ | v1.0 |
| `de` | Deutsch | v1.0 |
| `pl` | Polski | v1.0 |
| `it` | Italiano | v1.0 |
| `fr` | Français | v1.0 |
| `es` | Español | v1.0 |
| `is` | Íslenska | v0.9 |
| `bg` | Български | v1.0 |
| `ro` | Română | v1.0 |

Packs marked "native review recommended" in their header were written carefully but still need a native editor's pass. Pull requests from native speakers are welcome.

## How it works

```
SKILL.md              universal process + 18 universal patterns (U1–U18)
languages/<code>.md   language pack: typography, calques, local tells, before/after
languages/_TEMPLATE.md
scripts/check_packs.py
```

The skill detects the language, loads its pack, rewrites, then checks that no name, number, date, price or link changed.

## Install (1 minute)

**Claude Code (all projects):**
```bash
git clone https://github.com/muminkuziev/multilingual-humanizer ~/.claude/skills/multilingual-humanizer
```

**Claude Code (one project):** copy the folder to `.claude/skills/multilingual-humanizer/` in the repository.

**Claude.ai / Claude desktop:** download the repository as ZIP, then Settings → Capabilities → Skills → Upload skill.

## Use

```
/multilingual-humanizer
<paste your text>
```
or just: "Humanize this letter", "Сделай текст более живым", "Bu matnni odamga oʻxshatib yoz".

## Add a language

1. Copy `languages/_TEMPLATE.md` to `languages/<iso-code>.md`.
2. Fill every section with real examples a native speaker would write.
3. Run `python3 scripts/check_packs.py`.
4. Open a pull request.

## One tell per language

| Lang | AI writes | A person writes |
|---|---|---|
| uz | Shuni taʼkidlash joizki, toʻlovni amalga oshirish mumkin | Toʻlash mumkin |
| ru | Данная платформа является не просто калькулятором, а… | Калькулятор сразу считает цену и срок |
| tr | Sipariş müşteri tarafından gerçekleştirilmektedir | Müşteri sipariş verir |
| ar | تم إرسال الطلب من قبل العميل | أرسل العميل الطلب |
| kk | Бұл сізге … мүмкіндік береді | … жасай аласыз |
| de | Das macht Sinn und spielt eine entscheidende Rolle | Das ist sinnvoll, weil … |
| pl | Nie wahaj się z nami skontaktować! | W razie pytań proszę pisać. |
| it | Non esiti a contattarci! | Per domande mi scriva pure. |
| fr | Cela fait du sens et vous permet de… | Cela a du sens : vous pouvez… |
| es | Hace sentido. No dude en contactarnos | Tiene sentido. Si tiene dudas, escríbame |
| is | Ekki hika við að hafa samband! | Sendu mér línu ef eitthvað er óljóst. |
| bg | Не се колебайте да се свържете с нас! | Пишете ми, ако имате въпроси. |
| ro | Face sens și vă permite să… | Are sens: puteți… |

Every pack has a full before/after sales letter in [`languages/`](languages/).

## Full example (Russian)

Before:
> Уважаемый партнёр! Важно отметить, что данная платформа является не просто калькулятором, а комплексным инструментом, который позволяет вам вывести бизнес на новый уровень. Кроме того, это быстро, удобно и надёжно. Не стесняйтесь обращаться!

After:
> Добрый день, Андрей Сергеевич! ALU ONE — программа для цехов окон и дверей: клиент вводит размеры на вашем сайте, сразу видит цену и срок, а заявка приходит вам в Telegram. Могу показать на примере вашего цеха за 15 минут. Удобно в четверг или пятницу?

What changed: officialese (RU1), "not just X but Y" (U1/RU3), English calques (RU2), connector opener (RU5), forced triad (U5), chatbot closer (RU8); a concrete benefit and a question replace the slogan.

## Contributing

Native speakers are the most valuable contributors: review a pack, add real examples, or add a new language. See [CONTRIBUTING.md](CONTRIBUTING.md).


## Search phrases in each language

| Language | What people search for |
|---|---|
| English | AI humanizer, humanize AI text, make ChatGPT text sound human, remove AI writing patterns |
| Oʻzbek | AI matnni insoniylashtirish, sunʼiy intellekt matnini tabiiy qilish, ChatGPT matnini odamdek yozish |
| Русский | очеловечить текст ИИ, хьюманайзер текста, убрать признаки нейросети из текста, сделать текст ChatGPT живым |
| Türkçe | yapay zekâ metnini insanlaştırma, AI metni doğal hale getirme, ChatGPT metnini insan gibi yazma |
| العربية | أنسنة نصوص الذكاء الاصطناعي، جعل نص ChatGPT طبيعياً |
| Қазақ | ЖИ мәтінін адамға ұқсату, ChatGPT мәтінін табиғи ету |
| Deutsch | KI-Text menschlich klingen lassen, KI-Humanizer, ChatGPT-Text natürlicher machen |
| Polski | humanizacja tekstu AI, tekst z ChatGPT brzmiący naturalnie |
| Italiano | umanizzare testo IA, rendere naturale un testo di ChatGPT |
| Français | humaniser un texte IA, rendre un texte ChatGPT naturel |
| Español | humanizar texto de IA, hacer que un texto de ChatGPT suene humano |
| Íslenska | gera texta frá gervigreind mannlegri |
| Български | очовечаване на текст от ИИ, текст от ChatGPT да звучи естествено |
| Română | umanizare text AI, text ChatGPT care sună natural |

Website: https://muminkuziev.github.io/multilingual-humanizer/

## Credits

Created by Mumin Kuziev ([Telegram](https://t.me/founder_mk)), first used for [ALU ONE](https://aluone.pl) sales letters. The idea of grouping tells into staging, rhythm and inflation was inspired by [blader/humanizer](https://github.com/blader/humanizer) (MIT, © 2025 Siqi Chen). Text and language packs in this repository are original.
