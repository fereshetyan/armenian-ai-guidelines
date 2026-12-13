# Armenian Writing Guidelines for AI Agents (Հայերեն Գրագրության Ուղեցույցներ AI Համակարգերի Համար)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Status: Experimental](https://img.shields.io/badge/Status-Experimental%20%2F%20Community%20Review-orange.svg)]()
[![Compatible with: Claude Code | Codex | Cursor | OpenCode](https://img.shields.io/badge/Compatible%20with-Claude%20Code%20%7C%20Codex%20%7C%20Cursor%20%7C%20OpenCode-blueviolet.svg)]()

> **Նախագծի նպատակը։** Բաց համայնքային նախաձեռնություն՝ ուղղված ժամանակակից AI գործակալների և LLM-ների (**Claude Code, OpenAI / Codex, Cursor, OpenCode**) կողմից արևելահայերենի գեներացման որակին։ Նպատակը «միշտ պաշտոնական հայերեն» գրելը չէ, այլ **մայրենի լեզվի կրողի մակարդակը և ռեգիստրների միջև գիտակցված անցումը**՝ պաշտոնական-իրավական, գործարար, տեխնիկական, ակադեմիական և խոսակցական։

---

## ⚠️ Կարգավիճակը և Լեզվաբանական Փորձաքննությունը (Project Status & Disclaimer)

**Հայերեն**  
Սույն նախագիծը փորձարարական համայնքային նախաձեռնություն է (AI-assisted research)։ Ստեղծողը (maintainer) չի հանդիսանում մասնագետ-լեզվաբան կամ հայոց լեզվի ակադեմիական ուսուցիչ։ Ուղեցույցները մշակվել են AI գործիքների և գոյություն ունեցող հետազոտությունների համադրմամբ և չեն հավակնում լինել պաշտոնական ակադեմիական կանոններ։

Նախաձեռնությունը **բաց է համագործակցության համար**․ ողջունվում են հայերենի մասնագետների, ուսուցիչների, խմբագիրների, թարգմանիչների և լեզվաբանների (ներառյալ ՀՀ ԳԱԱ Հ։ Աճառյանի անվան լեզվի ինստիտուտի և Լեզվի կոմիտեի ներկայացուցիչների) դիտարկումները, ուղղումները և առաջարկությունները (Pull Requests & Issues)։

**English**  
This project is an **experimental, AI-assisted community initiative** aimed at improving the quality of Eastern Armenian language generation across modern AI coding assistants and LLMs (**Claude Code, OpenAI/Codex, Cursor, OpenCode**).

The maintainer is not a professional linguist, and the guidelines have not yet undergone exhaustive academic review by institutional Armenian language authorities. Contributions, corrections, and reviews from Armenian linguists, teachers, editors, and native speakers are warmly welcome.

---

## 📌 Ինչ խնդիր է լուծում նախագիծը

Շատ AI մոդելներ (Claude, GPT-4o / Codex, Gemini) հայերեն գեներացնելիս հաճախ ստեղծում են անբնական տեքստեր՝
1. **Կաղապարային մեխանիկական թարգմանություն** ռուսերենից կամ անգլերենից։
2. **Արհեստական շարադասություն** (բայի/ստորոգյալի մեխանիկական տեղադրում նախադասության վերջում)։
3. **Կանցելյարային ավելորդ կլիշեներ** («տեղի է ունեցել իրականում», ռուսերեն «является»-ի կույր պատճենում)։
4. **Ոչ հարմար տերմինաբանություն** տեխնիկական և կիբեռանվտանգության ոլորտներում։
5. **Ռեգիստրի կորուստ**։ Մոդելը գրում է քերականորեն ճիշտ, բայց անտեղի՝ ակտի տոնով պատասխանում է ընկերոջը կամ չաթի լեզվով գրում աուդիտորական եզրակացություն։

Հայերենը մեկ լեզու է մի քանի հաղորդակցական ռեգիստրով։ Դրանց միջև անցումը պետք է լինի գիտակցված, ոչ պատահական։

| Ռեգիստր | Օրինակ | Պրոֆիլ |
| :--- | :--- | :--- |
| Պաշտոնական-իրավական | «Սահմանվում է, որ ...» | [`styles/official.md`](skills/armenian-writing/styles/official.md) |
| Գործարար | «Առաջարկում ենք ...» | [`styles/business.md`](skills/armenian-writing/styles/business.md) |
| Տեխնիկական | «Բացեք `config.yml` ֆայլը ...» | [`styles/technical.md`](skills/armenian-writing/styles/technical.md) |
| Ակադեմիական | «Տվյալները վկայում են ...» | [`styles/academic.md`](skills/armenian-writing/styles/academic.md) |
| Խոսակցական | «Հիմա տվյալները երկու սերվերի վրա ենք պահում ...» | [`styles/conversational.md`](skills/armenian-writing/styles/conversational.md) |

Նույն պնդումը ութ ռեգիստրով՝ [`examples/parallel-examples.md`](examples/parallel-examples.md)։

---

## 🧭 Ինչպես է կառուցված

**Մակարդակ 1 — Միջուկ (Core).** Քերականություն, շարահյուսություն, կետադրություն, տերմինաբանություն, բնականություն։ Գործում է բոլոր ռեգիստրներում և չի փոխվում։ Ապրում է `SKILL.md`-ում՝ որպես միշտ բեռնվող մաս։

**Մակարդակ 2 — Ռեգիստրի պրոֆիլ (Style Profiles).** Հինգ պրոֆիլ։ Բեռնվում է **մեկը**՝ ըստ խնդրի։

**Մակարդակ 3 — Համատեքստ (Context).** Ում, որտեղ և ինչու։ Իրականացված է որպես երթուղիչ և գերակայության կանոններ, ոչ առանձին փաստաթղթերի պանակ։ Համատեքստը որոշում է պրոֆիլը, ոչ հակառակը։

**Ինչու ոչ միանգամից բոլորը։** Երկու պրոֆիլ միաժամանակ բեռնելը վնասում է։ Դրանք միտումնավոր հակասում են միմյանց (պաշտոնականն արգելում է առաջին դեմքը, խոսակցականը՝ պահանջում), և մոդելը, տեսնելով երկուսը, միջինացնում է դրանք՝ ստանալով անորոշ տեքստ։

---

## 🚀 Ինտեգրումը տարբեր AI գործիքներում (Integration Guide)

Ուղեցույցները համատեղելի են բոլոր հիմնական AI գործակալների և զարգացման միջավայրերի հետ․

### 1. Claude Code / Anthropic
Ավելացրեք հղումը կամ տեքստը ձեր նախագծի `CLAUDE.md` ֆայլում կամ տեղադրեք Agent Skill ֆորմատով․
```sh
# Տեղադրում որպես Claude Code Skill
mkdir -p .claude/skills/
cp -r skills/armenian-writing .claude/skills/
```
Կամ պարզապես ձեր `CLAUDE.md` ֆայլում ներառեք հետևյալ տողը․
```markdown
## Armenian Writing Guidelines
Always follow the register-aware syntax, terminology, and tone rules defined in:
https://github.com/fereshetyan/armenian-ai-guidelines/blob/main/skills/armenian-writing/SKILL.md
```

### 2. OpenAI / Codex / ChatGPT (Custom Instructions & System Prompt)
Եթե աշխատում եք ChatGPT-ի, OpenAI API-ի կամ Codex-ի հետ, պատճենեք [`skills/armenian-writing/SKILL.md`](skills/armenian-writing/SKILL.md) ֆայլի հիմնական բովանդակությունը ձեր **Custom Instructions**-ում կամ System Prompt-ում՝ գումարած այն մեկ պրոֆիլը, որը համապատասխանում է ձեր խնդրին ([`styles/`](skills/armenian-writing/styles/))։

### 3. Cursor
Ավելացրեք կանոնները ձեր նախագծի `.cursor/rules/armenian-writing.mdc` ֆայլում կամ `.cursorrules`․
```sh
mkdir -p .cursor/rules/
cp skills/armenian-writing/SKILL.md .cursor/rules/armenian-writing.mdc
cp -r skills/armenian-writing/styles .cursor/rules/armenian-writing/
```

### 4. OpenCode / Agentic Harnesses
```sh
# Գլոբալ կարգավորումներում
mkdir -p ~/.config/opencode/skills/
cp -r skills/armenian-writing ~/.config/opencode/skills/

# Կամ տեղային նախագծում
mkdir -p .opencode/skills/
cp -r skills/armenian-writing .opencode/skills/
```

---

## 📂 Պահոցի կառուցվածքը

```
skills/armenian-writing/
├── SKILL.md              ← երթուղիչ + միջուկ (միշտ բեռնվող)
└── styles/
    ├── official.md       ← պաշտոնական-իրավական
    ├── business.md       ← գործարար
    ├── technical.md      ← տեխնիկական
    ├── academic.md       ← ակադեմիական
    └── conversational.md ← խոսակցական (ներառյալ սոցցանցեր)

examples/
├── README.md             ← կաղապարային vs բնական հայերեն
└── parallel-examples.md  ← մեկ իմաստ, ութ ռեգիստր

evaluation/
├── README.md             ← փորձի արձանագրություն
├── rubric.md             ← վեց չափանիշ, գնահատման սանդղակ
├── test-cases.jsonl      ← 15 փորձարկման դեպք
└── lint/                 ← ավտոմատ ստուգումներ

docs/
└── audits/REVIEW.md      ← կանոնների ապացուցողական մատրիցա
fonts/                    ← N 1259-Ն տառատեսակներ
```

- [`skills/armenian-writing/SKILL.md`](skills/armenian-writing/SKILL.md) — միջուկ և ռեգիստրի երթուղիչ (Canonical System Prompt / Agent Skill)։
- [`skills/armenian-writing/styles/`](skills/armenian-writing/styles/) — ռեգիստրի հինգ պրոֆիլ, բեռնվում է մեկը։
- [`docs/audits/REVIEW.md`](docs/audits/REVIEW.md) — կանոնների և առաջարկությունների ստուգման մատրիցա (`Research-supported`, `Normative-source-backed`, `Grammar-reference-backed`, `Editorial-guideline`, `AI-proposed`)։
- [`examples/`](examples/) — կաղապարային vs բնական հայերեն, և ռեգիստրների զուգահեռ օրինակներ։
- [`evaluation/`](evaluation/) — ինչպես ստուգել, որ սկիլն իրականում աշխատում է, ոչ թե պարզապես «ավելի գեղեցիկ է թվում»։
- [`fonts/`](fonts/) — ՀՀ Կառավարության N 1259-Ն որոշմամբ հաստատված պետական տառատեսակների տեղեկատվական ուղեցույց։

---

## 🧪 Ինչպես ստուգել, որ սա աշխատում է

«Մոդելը սկիլով ավելի լավ է գրում» ստուգելի պնդում չէ։ [`evaluation/`](evaluation/)-ում կա 15 դեպքից բաղկացած փորձարկում՝ նույն մոդելը, նույն պրոմպտները, երկու պայման (առանց սկիլի և սկիլով), կույր գնահատում ըստ վեց չափանիշի։

```sh
# Ավտոմատ մասը՝ առանց մարդու դատողության
python3 evaluation/lint/armenian_lint.py պատասխան.txt
```

Լինթերը բռնում է կիբեռ-ի ուղղագրությունը, հայտնի կալկաները, կետադրությունը և կրկնվող կրավորականը։ Բնականությունը և ռեգիստրը գնահատում է մարդը՝ ըստ [`rubric.md`](evaluation/rubric.md)-ի։

---

## 🤝 Ինչպե՞ս աջակցել (How to Contribute)

Եթե դուք լեզվաբան եք, ուսուցիչ, տեխնիկական խմբագիր կամ պարզապես նկատել եք սխալ կամ անբնական ձևակերպում՝
1. Բացեք **Issue**՝ նշելով խնդրահարույց արտահայտությունը և ձեր առաջարկած ճիշտ տարբերակը։
2. Ուղարկեք **Pull Request** [`skills/armenian-writing/`](skills/armenian-writing/) կամ [`examples/`](examples/) բաժիններում։
3. Օգնեք լրացնել կանոնների գիտական կամ բառարանային հիմնավորումները [`docs/audits/REVIEW.md`](docs/audits/REVIEW.md) ֆայլում։
