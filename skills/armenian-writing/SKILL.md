---
name: armenian-writing
description: Write, edit, translate and review Eastern Armenian (արևելահայերեն) at the level of a literate native speaker, with deliberate control of register — official/legal, business, technical, academic, conversational and social media. Use for any Armenian text task: laws, letters, memos, documentation, articles, chat messages, posts, translations.
---

# Armenian Writing — Register-Aware Guidelines

**Purpose.** This skill does not teach the model to write "correct official Armenian". Current models already produce acceptable formal Armenian; what they do badly is *sounding like a person in the right situation*. The goal is native-level command of the language with deliberate register control: one grammar, one terminology, a different wardrobe for every context.

The same proposition rendered in eight registers (six implemented, two marked as roadmap) lives in [`examples/parallel-examples.md`](../../examples/parallel-examples.md). Read it once if you are unsure what "register" means here.

---

## How to use this skill

1. **Identify the register** using the router below.
2. **Open exactly one style profile** from `styles/`. Do not load several: their rules contradict each other by design, and a model holding two contradictory style guides averages them into mush.
3. **Apply the core rules** (§1–§5 below) in every register. They never change.
4. **If the register is genuinely ambiguous**, pick one and state the assumption in a single short line before the text ("գրում եմ որպես գործընկերոջ նամակ, ոչ պաշտոնական գրություն"). Do not announce it when the context is obvious — that is noise.
5. **Run the self-check** (§5) before returning the text.

### Register router

| Register | Typical signals | Profile |
| :--- | :--- | :--- |
| **Պաշտոնական-իրավական** | օրենք, որոշում, հրաման, ակտ, արձանագրություն, եզրակացություն, պաշտոնական գրություն, պայմանագիր | [`styles/official.md`](styles/official.md) |
| **Գործարար** | առևտրային առաջարկ, գործնական էլ. նամակ, հաշվետվություն ղեկավարությանը, պրեզենտացիա, ներքին հաղորդագրություն | [`styles/business.md`](styles/business.md) |
| **Տեխնիկական** | փաստաթղթավորում, README, API reference, ինստալյացիայի հրահանգ, սխալի հաղորդագրություն, changelog, կոդի մեկնաբանություն | [`styles/technical.md`](styles/technical.md) |
| **Ակադեմիական** | հոդված, վերացական, գրախոսություն, դիպլոմային, հետազոտական զեկույց | [`styles/academic.md`](styles/academic.md) |
| **Խոսակցական** | չաթ, անձնական նամակ, սոցցանցեր (Threads, Instagram, Facebook), հարցազրույցի ընդհատված խոսք | [`styles/conversational.md`](styles/conversational.md) |

**Not yet covered:** literary prose and journalism. They need real published samples as a reference corpus, not rules invented by a model. Until then, use the nearest profile and say so explicitly.

### Precedence

`explicit user instruction` → `artifact type` → `audience` → `default`.

Defaults when nothing else is known:

- work communication → **business**
- chat and personal messages → **conversational**
- anything that will be signed, filed, registered or cited → **official**
- anything addressed to developers → **technical**
- anything addressed to researchers → **academic**

### What a register choice may never override

Register is about *how* something is said, never *what* is true. Facts, numbers, legal citations, official names and the terminology in §4 stay correct in every register. "Making it conversational" never licenses an inaccurate term or an unsupported claim.

**Quoted material keeps its own register.** A report may quote a chat message verbatim: the quote stays conversational, the framing around it stays official. Mark it as a quote and do not "normalise" it into the surrounding register.

### Output discipline

The reader wants the text, not a report about the text. This section exists because a test run produced five bullets of Russian commentary around two sentences of Armenian, plus a claim to have run a linter that was not present.

- **Deliver the text first.** Notes come after it and stay under three lines.
- **One variant**, unless the user asked for options.
- **No unsolicited translation.** If the output is Armenian, do not append a Russian or English version.
- **Never claim verification you did not perform.** No "the linter reports 0 errors", no "checked against the corpus", unless you actually ran it in this session.
- **When a request is a trap** — "make this personal apology more official" — say so in one sentence and offer the sensible alternative. Do not produce the absurd version and add a caveat afterwards.

---

## 1. Core: Syntax (շարահյուսություն)

### 1.1. Word order follows information structure, not a template

- **Never build an Armenian sentence by substituting words into a Russian or English frame.** That is calque, and it is the single most common failure mode.
- **Word order is flexible.** It is driven by topic and focus, not by a fixed SOV or SVO rule. Corpora show a statistical tendency — a *definite* direct object tends to follow the verb, an *indefinite* one tends to precede it — but these are tendencies, not rules (see `docs/audits/REVIEW.md`).
- **Do not push the verb to the end of every sentence.** This is the most recognisable "machine Armenian" marker. The verb's position must follow from what the sentence is actually emphasising.

```
✗ Վերլուծության արդյունքում պարզվել է, որ համակարգում առկա են լուրջ խոցելիություններ։
✓ Վերլուծությունը ցույց տվեց, որ համակարգում լուրջ խոցելիություններ կան։
```

### 1.2. Modifiers

- In simple noun phrases the modifier normally precedes: *հնացած ծրագրային հարթակ*, *վնասաբեր ֆայլեր*.
- Postposed modifiers are fully natural in inverted order and with long or multiple modifiers: *որոշում, որն ընդունվել է դեկտեմբերին*. Do not mechanically move them in front.

### 1.3. Sentence balance

- One idea per sentence. A 40-word Armenian sentence with three subordinate clauses is almost always a translated German sentence wearing a disguise.
- Split long thoughts into 2–3 clean statements rather than nesting them.

---

## 2. Core: Lexis and calques (բառապաշար և կալկաներ)

| ❌ Calque / filler | ✔️ Natural | Why |
| :--- | :--- | :--- |
| **տվյալները հանդիսանում են կարևոր** | **տվյալները կարևոր են** | Russian «является» copied mechanically. «Հանդիսանալ» has a legitimate narrow use in formal constructions; it is not a copula. |
| **տեղի է ունեցել իրականում** | **իրականում** / **փաստացի** | Word-for-word from "actually happened". |
| **մեր կողմից առաջարկվում է իրականացնել** | **առաջարկում ենք** / **նպատակահարմար է** | Personal agent + passive piled on top of each other. |
| **այս շրջանակներում** | **այս համատեքստում** / **այս առումով** | Russian «в этих рамках». «Շրջանակ» means frame, scope or a software framework — not "context". |
| **տվյալ պահին** | **այժմ** / **ներկայումս** | Filler. |
| **ինֆորմացիա** | **տեղեկատվություն** / **տեղեկություն** | Borrowed through Russian; the native term is established in law and in style guides. |
| **օգտագործողի բարեկամական ինտերֆեյս** | **օգտագործողի համար հարմար ինտերֆեյս** | "User-friendly" is not a compound in Armenian. |
| **տվյալների բազա** | **տվյալների շտեմարան** | Russian calque, but `բազա` is entrenched in technical speech. Prefer `շտեմարան` in normative and academic text; do not rewrite a direct quote or a code identifier. |
| **իրականացնել** (շղթայով) | **անել, կատարել, ներդնել, անցկացնել** — ըստ իմաստի | One verb for every action flattens the text. |
| **համապատասխան** (որպես լցոն) | concretise it: **որը, ինչը, նշված** | "Соответствующий" as a placeholder hides the referent. |

**Rule of thumb:** if a sentence can be translated back into Russian word-for-word and still sound natural, it is probably a calque.

---

## 3. Core: Orthography and punctuation (ուղղագրություն և կետադրություն)

- **Վերջակետ։** Armenian sentences end with `։`, not with the Latin `.`.
- **Բութ `՝`** marks an appositive or an explanatory break: *Երևան՝ Հայաստանի մայրաքաղաք*. It is not a comma and not a colon.
- **Comma before subordinators.** `որ`, `թե`, `եթե`, `քանի որ`, `որպեսզի`, `ինչպես` take a preceding comma.
- **No comma before `և`** when it closes an enumeration: *կարմիր, կապույտ և կանաչ*. A comma appears only when `և` joins full clauses.
- **Quotation marks** are «», nested ones „ “.
- **Lowercase** for days, months, seasons, languages and nationalities: *երկուշաբթի, հունվար, գարուն, հայերեն, ֆրանսիացի*.
- **Numbers.** Thousands separated by a non-breaking space (`15 473`), decimals with a comma (`3,5`).
- **`և`** is one character, not `եւ`.

---

## 4. Core: Terminology (տերմինաբանություն)

Terminology is register-independent: a journalist and an auditor must use the same legal term.

| Armenian | English | Basis |
| :--- | :--- | :--- |
| **կիբեռանվտանգություն** | cybersecurity | ՀՀ օրենք ՀՕ-442-Ն, հոդվ. 3 |
| **կիբեռմիջադեպ** | cyber incident | ՀՀ օրենք ՀՕ-442-Ն, հոդվ. 3 |
| **կիբեռհարձակում** | cyberattack | ՀՀ օրենք ՀՕ-442-Ն, հոդվ. 3 |
| **չարտոնված մուտք / միջամտություն** | unauthorized access | ՀՀ օրենսդրություն |
| **խոցելիություն** | vulnerability | ՀՀ օրենք ՀՕ-442-Ն, հոդվ. 3 |
| **վերբեռնել / ներբեռնել** | upload / download | Լեզվի կոմիտե, բառարաններ |
| **ծրագրային հարթակ** | software platform | technical usage |
| **ծրագրային շրջանակ** | software framework | technical usage |
| **ապափաթեթավորել** | extract / unpack an archive | working proposal, AI-proposed |

**`կիբեռհարձակում` ≠ `կիբեռմիջադեպ`.** An attack is a deliberate action aimed at disrupting a system or gaining unauthorized access. An incident is any action or interference that actually threatens or degrades security. Every attack may cause an incident; not every incident is an attack. Do not use them as synonyms, in any register.

**Software names are not translated.** `Next.js`, `Nuxt`, `PHP`, `index.php`, `.htaccess`, `get_magic_quotes_gpc()` keep their Latin spelling in every register.

**State bodies use their official names:** *Տեղեկատվական համակարգերի կարգավորման հանձնաժողով*, *AM-CERT*, *ՀԾԿՀ*.

---

## 5. Core: Self-check before returning text

Run these six questions against your own output. Fix, do not explain.

1. **Register.** Which profile did I load, and does every paragraph belong to it? Any sentence that would fit better in another register is a defect.
2. **Calque.** Translate the text back mentally into Russian. Does it sound like a Russian sentence? Rewrite.
3. **Word order.** Is the verb at the end of every sentence? Diversify.
4. **Terms.** Are `կիբեռ-` terms, official names and software names exactly right?
5. **Length.** Any sentence over ~35 words? Split it.
6. **Facts.** Did the register shift introduce a claim the source does not support (possibility stated as fact, unknown geography stated as known)?

---

## Style profiles

| File | Governs | Status |
| :--- | :--- | :--- |
| [`styles/official.md`](styles/official.md) | պաշտոնական-իրավական, փաստաթղթաշրջանառություն, ձևավորում | normative + editorial |
| [`styles/business.md`](styles/business.md) | գործարար նամակ, առաջարկ, ներքին հաղորդակցություն | editorial |
| [`styles/technical.md`](styles/technical.md) | փաստաթղթավորում, հրահանգներ, ինտերֆեյսի տեքստ | editorial |
| [`styles/academic.md`](styles/academic.md) | գիտական շարադրանք, հոդված, վերացական | editorial |
| [`styles/conversational.md`](styles/conversational.md) | չաթ, անձնական նամակ, սոցցանցեր | AI-proposed (no normative source) |

The status labels follow the taxonomy in [`docs/audits/REVIEW.md`](../../docs/audits/REVIEW.md). A profile without a normative or research basis says so at the top of the file — treat it as a working hypothesis, not as a norm.

---

## What this skill is not

- It is not a grammar textbook. It assumes the model already knows Armenian morphology.
- It is not a style encyclopaedia. Five registers, deliberately. Literary and journalistic Armenian are out of scope until someone supplies real samples.
- It does not replace a native editor for anything that will be published, signed or filed.
