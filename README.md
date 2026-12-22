# مربع الشمس: كام صحرا محتاجة كهربا مصر؟

> **سؤال الصفحة:** لو مصر ولّدت كل كهربتها من الشمس، مساحة الألواح المكافئة لكهربا سنة كاملة قد إيه — والمربع ده قد إيه مقارنة بدول تانية؟

**اللايف:** https://shenoudaemad.github.io/sun-square/

الصفحة بتفتح على رقم واحد: **٦٣٠ كيلومتر مربع** — يعني مربع **٢٥ كم × ٢٥ كم**. ده **سطح الألواح** المكافئ لكهربا **٢٤٤ تيرا وات ساعة** (كهربا مصر كلها في ٢٠٢٥)، مش أرض مشروع: الألواح متلاصقة من غير مسافات صفوف ولا طرق ولا تخطيط موقع، فالأرض الفعلية لأي محطة أكبر بكتير. ونسبته من مساحة مصر: **٠.٠٦٣٪**.

وتحته المقارنة اللي بتوضّح المقاس: على نفس الافتراضات، كهربا ألمانيا كلها = سطح ألواح بضلع ٣٧ كم، اليابان ٥٢، أمريكا ١٠٨، الصين ١٦٥. الرسم بيرص المربعات على نفس المقياس جنب بعض.

الصفحة فيها كمان جدول بـ١٦ دولة (الطلب، مساحة الألواح، ضلع المربع)، عربي وإنجليزي بزرار واحد. مفيش API ولا مفتاح ولا شبكة.

## الصور

![sun-square live page, Arabic](assets/sun-square-live-ar.png)
*الصفحة الحية: الرقم الأساسي ومربع مصر وسط مقارنة الدول.*

![sun-square countries table, English](assets/sun-square-table-en.png)
*الأداة شغالة بالإنجليزي: جدول ١٦ دولة — الطلب، مساحة الألواح، ضلع المربع.*

![sun-square chart](assets/sun-square-chart.png)
*رسم بياني من نفس أرقام `data.js`: ضلع المربع المكافئ لكل دولة بالكيلومتر (مصر ٢٥.١).*

*Screenshots of the live page and the countries table, plus a chart drawn from the same `data.js` numbers.*

## من فين الأرقام

| مدخل | القيمة | المصدر |
| --- | --- | --- |
| إشعاع شمسي | ٦.٣٢٥ ك.و.س/م²/يوم (٢٣٠٩ في السنة) | NASA POWER، متوسط ٢٠٠١–٢٠٢٠، عند ٢٧°ش ٢٧°ق |
| كفاءة الألواح | ٢١٪ | افتراض |
| معامل الأداء | ٠.٨٠ | افتراض (حرارة، أتربة، أسلاك، إنفرتر) |
| الطلب | ٢٤٤.٣١ ت.و.س لمصر (٢٠٢٥) | Ember عبر Our World in Data |

```
الإنتاج لكل متر مربع في السنة = 6.325 × 365 × 0.21 × 0.80 = 387.8 ك.و.س/م²
المساحة = الطلب ÷ الإنتاج لكل متر مربع
```

`model.py` بيحسب كل ده ويكتب `data.js`؛ الصفحة بتعرض بس.

## حدود لازم تتعرف

- **ده طاقة سنوية مش قدرة.** الشمس بتشتغل بالنهار بس؛ تغطية الليل محتاجة تخزين أو مصادر تانية. المساحة بتغطي كمية الطاقة، مش توقيتها.
- **دي مساحة ألواح مش أرض.** مفيش تباعد صفوف ولا طرق ولا تخطيط موقع ولا محطات ولا خطوط؛ الأرض الفعلية لمحطة حقيقية أكبر من الرقم ده بكتير.
- **الافتراضات بتغيّر الرقم:** لوحة بكفاءة أقل أو أعلى، أو تتبع للشمس، بتحرك الناتج بنسبة كبيرة.
- **الإشعاع من نقطة واحدة** في الصحرا الغربية؛ الجنوب أسطع والمناطق الساحلية أقل.
- **مش محسوب:** خطوط النقل من الصحرا للساحل، الأتربة، الأرض غير المستوية، وأي استخدام تاني للأرض.
- **الطلب تقدير** من Ember عبر Our World in Data، مش رقم حكومي رسمي.

## تشغيل محلي

```bash
git clone https://github.com/shenoudaemad/sun-square.git
cd sun-square
python3 -m http.server 8000   # افتح http://localhost:8000
```

أو افتح `index.html` على طول — مفيش build ولا تبعيات.

## التحقق

```bash
python3 verify.py
```

---

# The sun square: how much desert does Egypt's electricity need? (English)

> **The question:** if Egypt generated all its electricity from the sun, how big is the equivalent panel area for a year — and how does that square compare with other countries?

**Live:** https://shenoudaemad.github.io/sun-square/

The page opens on one number: **630 square kilometres** — a square **25 km by 25 km**. That is the **panel surface** equivalent to **244 TWh**, Egypt's whole electricity demand in 2025 — not a project footprint: panels packed edge to edge, with no row spacing, roads or site layout, so a real plant's land is far larger. As a share of Egypt's area: **0.063%**.

Under it, the comparison that gives the scale: on the same assumptions, Germany's whole electricity is a 37 km panel square, Japan 52 km, the United States 108 km, China 165 km — drawn side by side at the same scale.

There is also a table of 16 countries (demand, panel area, square side), Arabic and English with one button. No API, no key, no network.

## Where the numbers come from

| Input | Value | Source |
| --- | --- | --- |
| Solar resource | 6.325 kWh/m²/day (2,309 a year) | NASA POWER, 2001–2020 average, at 27°N 27°E |
| Module efficiency | 21% | assumption |
| Performance ratio | 0.80 | assumption (heat, dust, wiring, inverter) |
| Demand | 244.31 TWh for Egypt (2025) | Ember via Our World in Data |

```
yield per m² per year = 6.325 × 365 × 0.21 × 0.80 = 387.8 kWh/m²
area = demand ÷ yield per m²
```

`model.py` does the arithmetic and writes `data.js`; the page only renders.

## Limits

- **Annual energy, not power.** The sun shines by day; covering the night needs storage or other sources. The area covers the energy, not its timing.
- **Panel surface, not land.** No row spacing, roads, site layout, substations or lines; a real plant needs far more ground than this number.
- **The assumptions move the number** a lot: a different panel efficiency or tracking changes the result.
- **One point of solar resource** in the Western Desert; the south is brighter, the coast less.
- **Not counted:** transmission from the desert to the coast, dust, uneven ground, other uses of the land.
- **Demand is an estimate** from Ember via Our World in Data, not an official figure.

## Run it locally

```bash
git clone https://github.com/shenoudaemad/sun-square.git
cd sun-square
python3 -m http.server 8000
```

Or just open `index.html` — no build, no dependencies.

## License

MIT — see `LICENSE`.
