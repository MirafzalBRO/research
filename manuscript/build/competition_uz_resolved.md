---
title: "Apostrof muhimmi? Oʻzbekcha oʻ/gʻ yozilishi va katta til modelining javoblari"
author:
  - "Rustamjonov Mirafzal (jamoa sardori), 11-sinf, Angren ixtisoslashtirilgan maktabi, Oʻzbekiston"
date: "5-yoʻnalish: Informatika / Sunʼiy intellekt · 2.0-versiya, 2026-yil dekabr"
lang: uz
---

**Ilmiy rahbar:** Amanova Zulxumor.
**Aloqa va materiallar:** <https://github.com/MirafzalBRO/research>

*2.0-versiyaning inglizcha matnidan tarjima. Farq boʻlsa, inglizcha matn asosiy hisoblanadi.*

## Annotatsiya

Oʻzbek tilida oʻ va gʻ harflari apostrofga oʻxshash belgi bilan yoziladi, ammo amalda bu belgi uchun bir nechta turli
simvol ishlatiladi, 2026-yilgi qonun esa ikkala harfni Ö va Ğ bilan almashtiradi. Biz katta til modeli faqat shu belgi
oʻzgarganda bir xil savolga beradigan javobini oʻzgartiradimi, degan savolni oʻrgandik. Matnni tushunishga oid Belebele
testining barcha 900 ta oʻzbekcha savolida oʻ/gʻ harflarining 9 263 ta uchrashini beshta apostrof simvoli, ularning tasodifiy
aralashmasi va Ö/Ğ bilan qayta yozdik hamda har bir variantni rasmiy yozilish bilan solishtirdik; maʼnoni
oʻzgartirmaydigan nazorat sharti xuddi shuncha boʻsh joyni ikki baravar qildi. Qwen2.5-7B-Instruct modeli oldindan
belgilangan protokol boʻyicha javob harflari ehtimolliklari orqali deterministik baholandi. Rasmiy yozilishda
muvozanatlangan aniqlik 57,7% boʻldi (tasodifiy daraja 25%). Hech bir apostrof varianti aniqlikni pasaytirmadi
(oʻzgarishlar +0,6-dan +1,0-gacha foiz punkt, f.p.); matnlar boʻyicha guruhlanishni hisobga olgan tuzatish va Holm
tuzatishidan keyin aniqlikdagi hech bir farq ahamiyatli boʻlmadi; har bir variant oldindan belgilangan 2 f.p. chegarasi
bilan rasmiy yozilishdan yomon emasligi koʻrsatildi, ammo koʻp sonli taqqoslash tuzatishidan keyin ±2 f.p. ichida ikki
tomonlama ekvivalentlik isbotlanmadi. Apostrof variantlari javoblarning 4,7–6,6 foizini oʻzgartirdi, bu nazoratdan
(7,8%) koʻp emas, tokenizatsiya oʻzgarishining kattaligi esa qaysi javoblar oʻzgarishini bashorat qilmadi (bir SD-ga
imkoniyatlar nisbati 1,20; 95% ishonch oraligʻi (IO) 0,95–1,47). Ö/Ğ aniqlikni oʻzgartirmadi (+0,6 f.p.; 95% IO −1,5-dan +2,6-gacha),
lekin javoblarning 13,2 foizini oʻzgartirdi, bu nazoratdan 5,4 f.p. koʻp (95% IO 3,1–7,8). Xulosalar bitta model, bitta
vazifa va avtomatik belgilangan apostrof oʻrinlariga tegishli.

**Kalit soʻzlar:** oʻzbek tili; imlo variantlari; apostrof; tokenizatsiya; barqarorlik; katta til modellari; Belebele;
alifbo islohoti

## Abstract (English)

Uzbek writes the letters oʻ and gʻ with an apostrophe-like mark, but several different characters are used for it in
practice, and a 2026 law replaces both letters with Ö and Ğ. We asked whether a large language model changes its answer
to the same question when only this mark changes. In all 900 Uzbek questions of the Belebele reading-comprehension
benchmark we rewrote the 9,263 occurrences of oʻ/gʻ with five apostrophe characters, a random mixture of them, and Ö/Ğ,
and compared each version with the official spelling; a meaning-neutral control doubled the same number of spaces.
Qwen2.5-7B-Instruct was scored deterministically by answer-letter probabilities under a protocol fixed in advance.
Balanced accuracy in the official spelling was 57.7% (chance 25%). No apostrophe variant reduced accuracy (changes
+0.6 to +1.0 percentage points, pp); no accuracy difference was significant after passage-aware adjustment and Holm
correction; every variant was non-inferior with a pre-specified 2-pp margin, although two-sided equivalence within
±2 pp was not established after multiplicity correction. Apostrophe variants changed 4.7–6.6% of answers, no more than
the control (7.8%), and the size of the tokenization change did not predict which answers changed (odds ratio per SD
1.20, 95% CI 0.95–1.47). Ö/Ğ left accuracy unchanged (+0.6 pp, 95% CI −1.5 to +2.6) but changed 13.2% of answers,
5.4 pp more than the control (95% CI 3.1–7.8). The findings concern one model, one task and machine-labelled
apostrophe positions.

## 1. Kirish

Rasmiy oʻzbek lotin alifbosida ikki harf, oʻ va gʻ, ʻ (U+02BB, «teskari vergul» modifikator harfi) belgisi bilan
yoziladi. Kundalik matnlarda shu oʻringa chap yakka qoʻshtirnoq ‘ (U+2018), ASCII apostrofi ' (U+0027), urgʻu belgisi
` (U+0060), modifikator apostrof ʼ (U+02BC) yoki oʻng yakka qoʻshtirnoq ’ (U+2019) qoʻyiladi. Ochiq testlarda ham shu
holat kuzatiladi: TUMLU-mini toʻplamining oʻzbekcha test toʻplamida 2 361 ta oʻ/gʻ belgisidan 2 310 tasi ‘ (U+2018) bilan
yozilgan [1, 22], Belebelening oʻzbekcha qismida [2] esa o yoki g harfidan keyingi 9 271 ta apostrofga oʻxshash belgidan
9 243 tasi ASCII apostrofi bilan yozilgan. 2026-yil oktyabrida Oʻzbekistonda oʻ va gʻ harflarini Ö va Ğ bilan, sh va ch harflarini Ş va
Ç bilan almashtiradigan qonun qabul qilindi [14].

Inson oʻquvchi uchun bu simvollar oʻzaro almashinuvchan. Til modeli uchun esa unday emas: ularning har biri alohida
Unicode kod nuqtasi boʻlib, tokenizator ularni turli token identifikatorlariga, turli token chegaralariga va turli
sondagi tokenlarga ajratishi mumkin. Avvalgi ishlarda oʻzbekcha matnni tokenizatsiya qilish nisbatan qimmat ekani va
bir xil apostroflar tokenlar sonini bir necha foizga kamaytirishi aniqlangan [6, 20], ammo bu variantlarda modellar
javoblarining sifati yaqindagina oʻrganildi [5]. Ushbu tadqiqot quyidagi savolni qoʻyadi:

**Tadqiqot savoli.** Agar faqat oʻ va gʻ uchun ishlatiladigan simvol oʻzgarsa, katta til modeli bir xil test savolida
tanlaydigan javobini oʻzgartiradimi? Bunday oʻzgarishning kattaligi yozilish modelning tokenizatsiyasini qanchalik
oʻzgartirishiga bogʻliqmi? Qoʻshimcha savol: bu harflarni Ö va Ğ shaklida yozish javoblarni oʻzgartiradimi?

Uchta gipoteza maʼlumotlar yigʻilishidan oldin belgilangan (3-boʻlim). Tadqiqot bitta ochiq model va matnni tushunishga
oid bitta testda oʻtkazildi; 13-boʻlimda bu qanday xulosalar chiqarishga imkon berishi va bermasligi muhokama qilinadi.
Maqolaning ushbu versiyasi (2.0) aposterior qayta tahlilni qoʻshadi: u tokenizatsiya haqidagi bir fikrni tuzatadi,
savollarni mustaqil deb faraz qilgan testlarni almashtiradi hamda ekvivalentlik va yomon emaslik tahlillarini qoʻshadi.
Barcha dastlabki natijalar saqlangan va qayta koʻrib chiqilgan natijalar bilan solishtirilgan (15.1-boʻlim, S6-ilova).

## 2. Bogʻliq ishlar

**Eng yaqin oldingi ish.** Yoʻldoshxoʻjayev [5] mustaqil ravishda oltita ochiq modelni xuddi shu Belebele savollarida
rasmiy yozilishda, uchta apostrof variantida, tasodifiy aralashmada, toʻliq 2026-yilgi alifboda, islohotning har bir
yarmida va kirill yozuvida baholagan; bunda harflarning logarifmik ehtimolligi boʻyicha baholash, McNemar testlari va
matnlar boʻyicha klaster butstrepidan foydalanilgan. Bu ish — taqrizdan oʻtmagan maqola qoralamasi bilan ochiq
repozitoriy — apostrofning ahamiyatli taʼsiri yoʻqligini va toʻliq yangi alifbo uchun aniqlik 3,1–9,6 foiz punktga
kamayganini maʼlum qiladi. Qwen2.5-7B uchun faqat Ö/Ğ aniqlikni −1,2 foiz punktga oʻzgartirgan (ahamiyatsiz). Biz [5] haqida
faqat tajribamiz tugaganidan keyin bildik (qarorlar jurnali, 2026-yil 15-dekabr). Shu sababli tadqiqotimiz apostrof
variantlarining birinchi sinovi ekanini daʼvo qilmaydi; bu xuddi shu modellardan birida boshqa soʻrov formati va boshqa
dasturiy amalga oshirish bilan oʻtkazilgan mustaqil takroriy tadqiqot boʻlib, u (i) xuddi shuncha tahrirli, maʼnoni
oʻzgartirmaydigan nazorat shartini, (ii) aniqlikdan tashqari javob almashishi va ishonch siljishi koʻrsatkichlarini,
(iii) tokenizatsiya oʻzgarishining kattaligi qaysi javoblar oʻzgarishini bashorat qilishini tekshirishni va (iv)
matnlarni hisobga olgan juft xulosa chiqarishni ekvivalentlik va yomon emaslik tahlillari bilan birga qoʻshadi.

**Oʻzbek tilining token narxi.** Gorgona AI sohaviy hisoboti 15 ta tokenizator uchun tokenlar sonini, jumladan apostrof
variantlari va yangi alifbo uchun oʻlchagan va bir xil apostroflar tokenlarning taxminan 5 foizigacha tejashini maʼlum
qiladi; biz bu hisobotning faqat matbuotdagi sharhlarini oʻqiy oldik, ularda javoblar sifati baholanmagani aytilgan [6].
Zenododa joylashtirilgan tadqiqot [20] va ochiq repozitoriy [21] ham amaldagi va isloh qilingan alifbolarning
tokenizatsiya narxini javoblarni baholamasdan oʻlchaydi.

**Tillar boʻyicha tokenizatsiya va aniqlik.** Galyukshev va Alimova [7] tokenizator va entropiya xususiyatlarini sakkizta
turkiy tilda, 12 ta yozuv variantida, jumladan oʻzbek lotin va kirill yozuvlarida aniqlik bilan bogʻlaydi; TokLens [11]
va Token Tax tadqiqoti [12] ham shunga oʻxshash tillararo taqqoslashlar qiladi. Bu tahlillar bitta til ichida bitta
imlo belgisini oʻzgartirish oʻrniga tillar va yozuvlarni solishtiradi; bu yerda esa aynan shunday dizayn ishlatilgan.

**Oʻzbek testlari va alifbolari.** TUMLU [1] turkiy tillarni milliy imtihon savollari bilan baholaydi va oʻzbek lotin
hamda kirill yozuvlari orasida kichik va izchil boʻlmagan farqlarni maʼlum qiladi. UzBLiMP [8] uchta oʻzbek alifbosida
grammatik minimal juftliklarni taqdim etadi va gap ehtimolligi boʻyicha baholangan yirikroq ochiq modellar isloh
qilingan alifboda aniqlikni yoʻqotishini, soʻrov bilan ishlaydigan chat modellari esa yoʻqotmasligini koʻrsatadi.

**Simvollar darajasidagi shovqin va yozuvlar.** Inglizcha matnda harflarni tashqi koʻrinishi oʻxshash belgilar
(gomogliflar) bilan almashtirish model aniqligini keskin pasaytirishi mumkin [9]; apostrofni normallashtirish ladin
tili variantlarini aniqlashga taʼsir qilmagan [10]; butun yozuvni oʻzgartirish esa boshqa beshta tilda javoblar sifatini
ancha barqaror qoldiradi [13]. Katta til modellarini test savollari bilan baholashning oʻzi ham variantlar belgilari
kabi sirtqi xususiyatlarga sezgir [19]; shu sababli bu yerda maʼnoni oʻzgartirmaydigan nazorat sharti ishlatildi.

## 3. Tadqiqot savollari va gipotezalar

Quyidagi gipotezalar Belebeleda model ishga tushirilishidan oldin belgilangan (2.0-protokol, `docs/proposal.md` §2,
§8, §12).

- **H1 (bogʻliqlik).** C2–C6 apostrof variantlari uchun «savol–shart» yozuvlarida C1-ga nisbatan tokenizatsiyaning
  kattaroq oʻzgarishi (chegaralar oʻzgarishi *b* va tokenlar soni oʻzgarishining mutlaq qiymati |Δn|) javob oʻzgarishi
  ehtimolining yuqoriligi va ishonchning kattaroq siljishi bilan bogʻliq. Bu sabab emas, bogʻliqlik sinovidir.
- **H2 (normallashtirish).** Aralash yozilishni (C6) bitta shaklga (N) normallashtirish aralash yozilish tufayli
  yoʻqotilgan aniqlikning kamida yarmini tiklaydi (tiklanish *R* ≥ 0,5 va N-ga qarshi C6 testi ahamiyatli).
- **H3 (qoʻshimcha).** Ö/Ğ (C7) aniqlikni har qanday apostrof variantidan koʻproq pasaytiradi.
- **Nol natija rejasi.** Agar har bir apostrof varianti aniqlikni ±2 foiz punktdan kamroq oʻzgartirsa va nazoratdan koʻp
  javobni oʻzgartirmasa, biz apostrof variantlari bu modelning javoblarini sezilarli oʻzgartirmaydi, deb xabar qilamiz.

Nol natija rejasidagi ±2 f.p. chegara 10-boʻlimda ishlatiladigan ekvivalentlik chegarasidir. U oldindan belgilangan;
u 900 ta savoldan taxminan 18 tasiga mos keladi va taqqoslanadigan modellar uchun yozuvlar orasida maʼlum qilingan
farqlar kattaligiga yaqin [1, 5].

## 4. Metodologiya

Tadqiqot savol ichidagi tajribadir: har bir savol barcha shartlarda beriladi, shartlar esa faqat oʻ/gʻ oʻrinlaridagi
simvollar bilan (nazorat uchun esa qoʻshilgan boʻsh joylar bilan) farq qiladi. Model deterministik baholangani uchun bir
savolda ikki shart orasidagi har qanday farq tasodifiy tanlov shovqini emas, balki matn oʻzgarishi tufayli yuzaga
keladi. 1-rasm bitta iboraning har bir shartda qanday tokenizatsiya qilinishini koʻrsatadi.

![**1-rasm.** Qwen2.5 tokenizatorining har bir yozilish shartida uchta oʻzbekcha soʻzni ajratishi (har bir toʻrtburchak — bitta token). C2–C5 apostrof variantlari bu soʻzlarda C1-ning tokenlar soni va chegaralarini saqlaydi, lekin belgini boshqa identifikatorli token bilan almashtiradi; C7 belgini olib tashlaydi va soʻzni qaytadan boʻladi. `analysis/figures.py` orqali yaratilgan; rasmdagi yozuvlar ingliz tilida.](figures/fig1_tokenization_examples.png){width=100%}

**Shartlar.** 1-jadvalda shartlar keltirilgan. C1 — rasmiy yozilish va asosiy daraja. C2–C5 har bir oʻ/gʻ belgisini
bitta muqobil simvol bilan almashtiradi; C6 har bir uchrash uchun C1–C5-dan birini mustaqil tanlaydi (har bir savol
uchun belgilangan urugʻ bilan); C7 Ö/Ğ harflarini yozadi (tayyor kod nuqtalari). NF — C1-ga tasodifiy tanlangan soʻz
chegaralarida *k* ta ikki baravar boʻsh joy qoʻshilgani, bunda *k* savoldagi oʻ/gʻ uchrashlari soni; bu shart C7 olib tashlagan miqdorda token qoʻshadi, lekin birorta harfni oʻzgartirmaydi. N H2 uchun tanlangan yagona shaklning
matnidan qayta foydalanadi (7-boʻlim), shuning uchun qoʻshimcha model ishga tushirilishi kerak boʻlmadi. Faqat o/g +
belgi oʻrinlari oʻzgaradi; tutuq belgisi va boshqa barcha apostroflar manbadagidek aynan qoldirilgan.

**1-jadval.** Tajriba shartlari.

| Kod | oʻ/gʻ qanday yoziladi | Kod nuqtasi | Vazifasi |
| --- | --- | --- | --- |
| C1 | oʻ gʻ | U+02BB | Asosiy daraja (rasmiy shakl) |
| C2 | o‘ g‘ | U+2018 | Apostrof varianti |
| C3 | o' g' | U+0027 | Apostrof varianti (Belebelening oʻz shakli) |
| C4 | o\` g\` | U+0060 | Apostrof varianti |
| C5 | oʼ gʼ | U+02BC | Apostrof varianti (tutuq belgisi bilan bir xil simvol) |
| C6 | har bir uchrashda C1–C5-dan biri | urugʻ bilan | Aralash yozilish |
| C7 | Ö ö Ğ ğ | U+00D6/F6, U+011E/1F | Qoʻshimcha: 2026-yilgi alifbo harflari |
| NF | C1 + *k* ta ikki baravar boʻsh joy | U+0020 | Maʼnoni oʻzgartirmaydigan nazorat |
| N | bitta shaklga normallashtirilgan C6 | shakl alohida toʻplamda tanlangan | Faqat H2 |

## 5. Maʼlumotlar va belgilash

**Maʼlumotlar.** Biz Belebeledan [2] foydalandik (`facebook/belebele`, `uzn_Latn` konfiguratsiyasi, Hugging Face
reviziyasi `c8e56b6f`, fayl SHA-256 `4dfc231d…19202`, litsenziya CC BY-SA 4.0): FLORES-200 toʻplamidan olingan 488 ta matnga
oid toʻrt variantli 900 ta savol; 412 ta matnga ikkitadan, 76 ta matnga bittadan savol berilgan. Toʻgʻri javoblar
quyidagicha taqsimlangan: A 206, B 251, C 246, D 197, shuning uchun doim eng koʻp uchraydigan harfni tanlash 27,9%
natija beradi.

**Oʻ/gʻ harflarini topish.** Belebele ASCII apostrofini ham oʻ/gʻ uchun, ham (boshqa harflardan keyin) tutuq belgisi uchun
ishlatadi, shuning uchun har bir o/g + apostrof juftligiga belgi qoʻyish kerak. Faylda 898 ta savolda o, O, g yoki G harfidan keyin apostrofga oʻxshash belgi keladigan 9 271 ta uchrash bor (9 243 ta U+0027 va 28 ta U+02BB). Ular 1 695 ta
*oʻrin turi*ga tegishli (kichik harflarga oʻtkazilgan soʻz shakli va belgining oʻrni; 1 632 ta turli soʻz shakli).
Yana 982 ta apostrofga oʻxshash belgi boshqa harflardan keyin keladi (978 ta U+0027, 4 ta U+02BC); ular hech qachon
oʻzgartirilmaydi.

**Belgilash (protokoldan chetlanish).** Protokol ona tili oʻzbek tili boʻlgan ikki nafar belgilovchini talab qilgan;
bu amalga oshmadi. Buning oʻrniga har bir oʻrin turi avtomatik belgilandi (`experiments/annotation/machine_labels.py`):

1. *Korpus boʻyicha ovoz berish.* Asosan ʻ/‘ (oʻ/gʻ)ni ʼ/’ (tutuq)dan farqlaydigan oʻzbekcha Vikipediya nusxasida
   [15], agar soʻz shu oʻrinda ʻ/‘ bilan kamida ʼ/’ bilan yozilgandek tez-tez yozilgan boʻlsa, oʻrin turi oʻ/gʻ deb
   belgilandi. Shu yoʻl bilan 1 609 ta oʻrin turi hal qilindi (772 tasida tutuq uslubidagi birorta yozilish yoʻq, 818
   tasida oʻ/gʻ yozilishlari ≥ 95%, 19 tasida ustunlik kamroq, lekin ularning hammasi baribir oʻ/gʻ deb hal qilindi).
2. *Standart qoida va SI tekshiruvi.* Vikipediyada uchramagan 86 ta oʻrin turini ona tilida soʻzlashuvchi emas, balki SI
   modeli (Claude) koʻrib chiqdi. Ulardan toʻrttasi oʻ/gʻ emas deb topildi va oʻzgarishsiz qoldirildi: ikkita chet el
   familiyasi (O'Shannessi, O'Flinning) va chet el nomlaridan keyingi ikkita qoʻshimcha ajratuvchisi (Buffalo'dan,
   Radio'da); jami 8 ta savolda 8 ta uchrash. Qolgan 82 tasi (145 ta uchrash) standart qoida boʻyicha oʻ/gʻ deb
   belgilandi; ularning har biri uchun asoslash yozib qoʻyilmagan.

Shunday qilib, har bir shartda 9 271 − 8 = **9 263 ta uchrash oʻzgartirildi**. Belgilash skriptini belgilangan
Vikipediya faylida qayta ishga tushirish barcha 1 695 ta belgini aynan takrorlaydi. Belgilarni ona tilida
soʻzlashuvchilarning hech biri tekshirmagan. 379 ta oʻrin turidan iborat qatlamlangan tekshiruv toʻplami (eng zaif
asosli 279 tasining hammasi va tasodifiy tanlangan yana 100 tasi, 1 064 ta uchrash) va ikki belgilovchi uchun yopiq
varaqlar tayyorlangan (S4-ilova); bu tekshiruv hali oʻtkazilmagan.

## 6. Tajriba sharoiti

**Model.** Qwen2.5-7B-Instruct [3] (Hugging Face reviziyasi `a09a3545`, Apache-2.0), 4 bitli NF4 vazn kvantlash [4] va
float16 hisoblash bilan yuklangan (bitsandbytes 0.51.0, transformers 5.27.1, torch 2.14.1, CUDA 13.0), bitta NVIDIA T4
GPU-da (Google Colab). Model ochiq, keng qoʻllaniladigan va bepul uskunada ishlaydigan boʻlgani uchun tanlangan.

**Soʻrov.** Har bir savol modelning oʻz chat shablonida (standart tizim xabari bilan birga) foydalanuvchining bitta
xabari sifatida berildi: "The following is a passage in Uzbek, followed by a multiple-choice question about it. Answer
with the letter of the correct option only." («Quyida oʻzbek tilidagi matn va unga oid variantli savol berilgan. Faqat
toʻgʻri variantning harfi bilan javob bering.»), soʻngra `Passage:`, `Question:`, `A.`–`D.` variantlari va `Answer:`.
Koʻrsatma barcha shartlarda bir xil.

**Baholash.** Har bir savol va shart uchun bitta toʻgʻri hisoblash, paket hajmi 1, toʻldirishsiz va tanlovsiz (sampling
ishlatilmagan). Bashorat — yordamchining birinchi pozitsiyasida A, B, C va D yakka tokenlari orasida eng katta logitga
ega harf; keltirilgan ehtimolliklar shu toʻrt logit boʻyicha softmax. Toʻliq softmax toʻrt harfga beradigan umumiy
ehtimollik C1-da oʻrtacha 1,00-ga teng boʻldi, yaʼni model deyarli har doim harf bilan javob berishni maqsad qilgan.
Jami 7 300 ta toʻgʻri hisoblash bajarildi: 8 ta baholanadigan shart × 900 ta savol hamda tanlov toʻplamidagi 100 ta
savolda C1-ning takrori (determinizm tekshiruvi).

**Sifat nazorati (oldindan roʻyxatga olingan).** T1: har bir oʻzgartirilgan matn bayt-bayt C1-ga qaytariladi va C1-dan
faqat oʻ/gʻ oʻrinlarida farq qiladi; T2: C1-ning takroriy ishga tushirilishi bir xil ehtimolliklarni beradi (ruxsat
etilgan farq 10⁻³); T3: har bir savolda toʻrtta variant va bitta toʻgʻri harf; V1: C1-da muvozanatlangan aniqlik
≥ 40%, aks holda natijalar faqat tavsifiy boʻlar edi.

## 7. Koʻrsatkichlar va statistik usullar

**Natija koʻrsatkichlari (har bir *c* sharti uchun, C1-ga nisbatan).** Aniqlik oʻzgarishi; *javob almashish ulushi* —
bashorat qilingan harfi C1-dan farq qiladigan savollar ulushi; *zararli* (toʻgʻri → notoʻgʻri) va *foydali*
(notoʻgʻri → toʻgʻri) almashishlar; hamda *MACS* — toʻgʻri harf ehtimolligining oʻrtacha mutlaq oʻzgarishi, nazoratning
MACS-iga nisbat sifatida keltiriladi.

**Tokenizatsiya koʻrsatkichlari.** Har bir savol va shart uchun biz *modelning toʻliq kirishini* (chat shabloni, tizim
xabari, koʻrsatma, matn, savol va variantlar) tokenizatsiya qildik va quyidagilarni hisobladik: Δn — tokenlar soni
oʻzgarishi; *b* — shart simvollari oʻrinlari C1-ga moslashtirilgandan keyin bitta tokenizatsiyada bor, boshqasida esa
yoʻq boʻlgan token oxiri pozitsiyalari soni; va *d* — ikki token identifikatorlari ketma-ketligi orasidagi Levenshteyn
masofasi, u shu oʻrindagi boshqa tokenni hisobga oladi. Bu uch kattalik turli narsani oʻlchaydi: ikki matnda tokenlar
soni va chegaralari bir xil, lekin token identifikatorlari har xil boʻlishi mumkin (C5 har bir savolda shunday).

**Oldindan roʻyxatga olingan xulosa chiqarish.** Protokolda matnlar boʻyicha klaster butstrepidan olingan 95% IO (10 000
ta qayta tanlov) va har bir shartning C1-ga hamda NF-ga qarshi aniq McNemar testlari [16] 12 ta testdan iborat bitta oila
ichida Holm tuzatishi [18] bilan belgilangan edi (C2–C7, C1-ga va NF-ga qarshi, F1 oilasi). H1 javob almashishini *b*,
|Δn| va oʻ/gʻ uchrashlari soniga (barchasi standartlashtirilgan) nisbatan 4 500 ta C2–C6 yozuvlari boʻyicha logistik
regressiya bilan, klaster butstrepi IO-lari bilan va Spirmen korrelyatsiyalari bilan tekshirildi.

**Qayta koʻrib chiqilgan xulosa chiqarish (aposterior, ushbu versiyada).** Aniq McNemar testi juftliklar mustaqil deb
faraz qiladi, ammo 900 ta savoldan 824 tasi oʻz matnini boshqa savol bilan boʻlishadi. Shuning uchun biz uni oila va
tuzatishni oʻzgartirmasdan Durkalski va hammualliflarining [17] klasterga moslashtirilgan McNemar testi bilan
almashtirdik; bu test matnlar boʻyicha matn ichidagi mos kelmaydigan juftliklar farqi yigʻindisini uning empirik
dispersiyasi bilan solishtiradi; har bir natijani matnlar darajasidagi ishora almashtirish randomizatsiya testi (100 000
ta takror) bilan tasdiqladik. Butstrep matnlar boʻyicha yigʻindilar asosida qayta amalga oshirildi; uning IO-lari
dastlabkilaridan taxminan 0,1 foiz punktgacha farq qiladi. Dastlab toʻgʻri harf boʻyicha qatlamlangan butstrep IO-si
berilgan muvozanatlangan aniqlik uchun endi matnlar boʻyicha klaster IO-si ham keltiriladi.

Ahamiyatsiz farq farqning yoʻqligini isbotlamagani uchun biz oldindan roʻyxatga olingan ±2 f.p. chegarasidan
foydalanadigan ikki tahlilni qoʻshdik: (i) ikki bir tomonlama test (TOST) [23] boʻyicha ikki tomonlama *ekvivalentlik*;
agar aniqlik farqining 90% klaster butstrep IO-si (−2; +2) f.p. ichida yotsa va klasterga chidamli TOST p-qiymati
0,05-dan kichik boʻlsa, ekvivalentlik qabul qilinadi; va (ii) zarar boʻyicha bir tomonlama *yomon emaslik*, yaʼni
aniqlik farqi −2 foiz punktdan katta. Ikkalasi ham har bir variant uchun beshta apostrof varianti boʻyicha Holm tuzatishi
bilan keltiriladi (F2 oilasi); beshala variant ekvivalent degan umumiy daʼvo kesishma–birlashma testi boʻlib, beshalasining
har biri α = 0,05-da ekvivalent boʻlishini talab qiladi.

Protokol javob almashish ulushlarini nazorat bilan tavsifiy solishtirgan; biz har bir shartning NF-ga qarshi juft
almashish indikatorlari uchun matnlarga moslashtirilgan McNemar testini C2–C7 boʻyicha Holm tuzatishi bilan qoʻshamiz
(F4 oilasi, izlanish xarakterida). H1 uchun oldindan roʻyxatga olingan regressiyani toʻliq kirishda qayta hisoblangan
tokenizatsiya koʻrsatkichlari bilan takrorlaymiz, model asosidagi tekshiruv sifatida matn ichida almashinuvchan
korrelyatsiyali umumlashgan baholash tenglamalari (GEE) modelini [24] quramiz, multikollinearlikni keltiramiz va oltita
Spirmen korrelyatsiyasini bitta Holm oilasi sifatida koʻramiz (F3, izlanish xarakterida). Agar boshqacha aytilmagan
boʻlsa, barcha p-qiymatlar ikki tomonlama. Barcha qayta koʻrib chiqilgan tahlillar shunday deb belgilangan va dastlabki
natijalar maʼlum boʻlgandan keyin belgilangan (S1-ilova).

**H2 va H3 uchun oldindan belgilangan tartiblar.** H2 uchun matnlar belgilangan urugʻ bilan aralashtirildi va kamida 100
ta savol qamrab olinguncha olindi (tanlov toʻplami, 100 ta savol); N-ning shakli — tanlov toʻplamida toʻgʻri harfning
oʻrtacha ehtimolligi eng yuqori boʻlgan C1–C5 shakli, H2 esa qolgan 800 ta savolda baholanadi. *R* faqat
acc(C1) − acc(C6)-ning IO-si nolni oʻz ichiga olmasa keltiriladi. H3 faqat C7-ning aniqlik pasayishi Holm tuzatishidan
keyin ahamiyatli boʻlsa va uning IO-si apostrofning eng katta pasayishidan ajralgan boʻlsa tasdiqlanadi.

## 8. Sinov tadqiqoti

Dastlabki dizayn TUMLU-mini [1, 22] (matnsiz imtihon savollari), Qwen2.5-7B-Instruct va oʻzbek tiliga moslashtirilgan
Llama-3.1-8B-Instruct-Uz modellaridan hamda 100 ta qatlamlangan savolda oldindan roʻyxatga olingan «davom etish/toʻxtash»
qoidasidan foydalangan. Texnik tekshiruvlar oʻtdi, ammo validlik tekshiruvi ikkala model uchun ham oʻtmadi: C1-da
muvozanatlangan aniqlik Qwen uchun 39,2% [28,7; 49,5], Llama-Uz uchun 27,2% [18,6; 36,7] boʻldi, bu 40% chegarasidan
past. Oldindan belgilanganidek, TUMLUdagi toʻliq tajriba oʻtkazilmadi va tadqiqot faqat Qwen bilan Belebelega oʻtdi
(protokol §10, §12). Sinov tadqiqoti toʻliqlik uchun keltiriladi va asosiy tadqiqot bilan birlashtirilmaydi. Tavsifiy
jihatdan u xuddi shu manzarani koʻrsatdi: nazorat barcha boʻsh joylarni joylashtira olgan 98 ta savolda apostrof
variantlari javoblarning 2–6 foizini, ikki baravar boʻsh joy nazorati 11 foizini, Ö/Ğ esa 14 foizini (Qwen) va 19
foizini (Llama-Uz) oʻzgartirdi. Sinov tadqiqotining ikkita avvalgi urinishi texnik sabab bilan muvaffaqiyatsiz boʻldi
(oʻzbekcha model repozitoriyasida qolib ketgan adapter fayli); uchala ishga tushirish ham repozitoriyda saqlangan.

## 9. Natijalar

### 9.1 Sifat nazorati

Barcha tekshiruvlar oʻtdi. Har bir shart faqat oʻ/gʻ oʻrinlarini oʻzgartirdi va C1-ga qaytarildi (T1, 900 ta savol × 7
ta oʻzgartirilgan shart); C1-ning takroriy ishga tushirilishi har bir ehtimollikni aynan takrorladi (T2, eng katta farq
0,0); har bir savolda toʻrtta variant va bitta toʻgʻri harf bor edi (T3). C1-da muvozanatlangan aniqlik 57,7% boʻldi
(matnlar boʻyicha 95% klaster IO 54,4–61,0; dastlabki qatlamlangan butstrep 54,4–60,9 bergan), oddiy aniqlik 58,1%
[54,8; 61,4]; savolni eʼtiborsiz qoldiradigan har qanday strategiya uchun bu 25%, eng koʻp uchraydigan harf uchun 27,9%;
V1 oʻtdi. Oʻ/gʻ boʻlmagan ikki savol talab qilinganidek C1–C7-da bir xil natija berdi.

### 9.2 Tokenizatsiya

2-jadval har bir shart modelning toʻliq kirishini qanday oʻzgartirishini koʻrsatadi. C5 (ʼ) hech qachon tokenlar soni
yoki token chegaralarini oʻzgartirmaydi, ammo oʻ/gʻ bor har bir savolda har bir belgi tokenining identifikatorini
oʻzgartiradi (oʻrtacha *d* = 10,29, uchrashlarning oʻrtacha soniga teng). C2 deyarli xuddi shunday harakat qiladi.
C3 (') savollarning 85 foizida chegaralarni oʻzgartiradi va oʻrtacha 2,3 ta tokenni olib tashlaydi, chunki ASCII
apostrofi baʼzi soʻzlarda qoʻshni simvollar bilan birlashadi. C7 har bir savolda 10,6 ta tokenni olib tashlaydi va
14,9 ta chegarani oʻzgartiradi; NF 10,3 ta token qoʻshadi.

**2-jadval.** Modelning toʻliq kirishida C1-ga nisbatan tokenizatsiya oʻzgarishi (900 ta savol; savol boʻyicha
oʻrtachalar). *d*: token identifikatorlari boʻyicha tahrir masofasi.

| Shart | Oʻrtacha Δn | Oʻrtacha \|Δn\| | Oʻrtacha b | Oʻrtacha d | Son bir xil (%) | Chegaralar bir xil (%) | Id lar bir xil (%) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C2 ‘ | −0,03 | 0,03 | 0,03 | 10,33 | 97,7 | 97,7 | 0,2 |
| C3 ' | −2,28 | 2,28 | 4,03 | 13,45 | 20,8 | 14,9 | 0,2 |
| C4 ` | −0,24 | 0,25 | 0,25 | 10,54 | 81,9 | 81,9 | 0,2 |
| C5 ʼ | +0,00 | 0,00 | 0,00 | 10,29 | 100,0 | 100,0 | 0,2 |
| C6 aralash | −0,52 | 0,52 | 0,86 | 8,92 | 62,7 | 57,1 | 0,9 |
| C7 Ö/Ğ | −10,62 | 10,62 | 14,88 | 23,03 | 0,4 | 0,2 | 0,2 |
| NF ikki baravar boʻsh joy | +10,29 | 10,29 | 5,30 | 10,29 | 0,2 | 0,6 | 0,2 |


Dastlabki tahlil xuddi shu koʻrsatkichlarni alohida tokenizatsiya qilingan har bir matn maydoni uchun hisoblagan.
Modelning barcha 7 200 ta turli kirishini (900 ta savol × 8 ta shart) qayta tokenizatsiya qilish yozib olingan kirish
uzunliklarini aynan takrorladi; maydonlar darajasidagi va toʻliq kirishdagi koʻrsatkichlar C2, C5 va C6 uchun mos
keladi, C3 va C4 uchun koʻpi bilan 2 ta savolda farq qiladi; ular C7 va NF uchun koʻproq farq qiladi (bunda shablondagi
boshlangʻich boʻsh joylar va ikki baravar boʻsh joylar segmentatsiyaga taʼsir qiladi), lekin bu shartlar H1 tahliliga
kirmaydi (S2-ilova). Shuning uchun oʻlchash usulini tanlash H1 tahliliga taʼsir qilmaydi (9.5-boʻlim).

### 9.3 Aniqlik, javob almashishlari va ishonch

**3-jadval.** C1-ga nisbatan taʼsirlar (900 ta savol). Qavslarda: matnlar boʻyicha klaster butstrepining 95% IO-lari;
f.p. = foiz punktlari. MACS: toʻgʻri harf ehtimolligining oʻrtacha mutlaq oʻzgarishi.

| Shart | Aniqlik (%) | C1 ga nisbatan Δ aniqlik (f.p.) [95% IO] | Javob almashish ulushi (%) [95% IO] | Almashish ulushi − NF (f.p.) [95% IO] | Zararli / foydali | MACS / MACS(NF) |
| --- | --- | --- | --- | --- | --- | --- |
| C1 ʻ (asosiy daraja) | 58,1 | – | – | – | – | – |
| C2 ‘ | 59,1 | +1,0 [−0,1; +2,1] | 4,9 [3,5; 6,3] | −2,9 [−4,9; −0,9] | 9 / 18 | 0,64 |
| C3 ' | 59,1 | +1,0 [−0,4; +2,5] | 6,6 [5,0; 8,3] | −1,2 [−3,1; +0,7] | 18 / 27 | 0,95 |
| C4 ` | 59,1 | +1,0 [−0,3; +2,3] | 6,4 [4,9; 8,1] | −1,3 [−3,4; +0,7] | 14 / 23 | 0,77 |
| C5 ʼ | 58,7 | +0,6 [−0,7; +1,8] | 5,3 [3,9; 6,9] | −2,4 [−4,5; −0,6] | 13 / 18 | 0,73 |
| C6 aralash | 59,1 | +1,0 [−0,2; +2,2] | 4,7 [3,3; 6,1] | −3,1 [−5,1; −1,1] | 11 / 20 | 0,78 |
| C7 Ö/Ğ | 58,7 | +0,6 [−1,5; +2,6] | 13,2 [11,0; 15,4] | +5,4 [+3,1; +7,8] | 41 / 46 | 2,13 |
| NF ikki baravar boʻsh joy | 59,1 | +1,0 [−0,4; +2,5] | 7,8 [6,0; 9,6] | – | 17 / 26 | 1,00 |


![**2-rasm.** C1-ga nisbatan aniqlik oʻzgarishi, matnlar boʻyicha klaster butstrepining 95% (ingichka chiziq) va 90% (qalin chiziq) IO-lari bilan. Kulrang tasma — oldindan roʻyxatga olingan ±2 f.p. chegara. Agar shartning qalin chizigʻi tasma ichida boʻlsa, u C1-ga ekvivalent, agar chiziqning chap uchi −2-dan oʻngda boʻlsa, C1-dan yomon emas.](figures/fig2_accuracy_change.png){width=78%}

Hech bir shart aniqlikni pasaytirmadi. Beshala apostrof varianti, aralashma, Ö/Ğ va nazorat aniqlikni C1-ga nisbatan
0,6–1,0 foiz punktga *oshirdi* (3-jadval, 2-rasm), har bir 95% IO esa nolni oʻz ichiga oladi. Bu yoʻnalishning izchilligi
C1 boshqa barcha shakllarga nisbatan biroz noqulay holatda boʻlishi mumkinligini koʻrsatadi, ammo C2–C6-ning oʻrtachasi
minus C1 (+0,9 f.p.; 95% IO −0,1-dan +1,9-gacha) noldan farqlanmaydi (izlanish xarakteridagi tahlil).

![**3-rasm.** (a) C1-dan farq qiladigan javoblar ulushi, matnlar boʻyicha 95% klaster IO-lari bilan; uzuq chiziq va kulrang tasma ikki baravar boʻsh joy nazoratini koʻrsatadi. (b) Zararli (toʻgʻri → notoʻgʻri) va foydali (notoʻgʻri → toʻgʻri) almashishlar; ikki notoʻgʻri harf orasidagi almashishlar koʻrsatilmagan.](figures/fig3_flip_rates.png){width=100%}

Apostrof variantlari javoblarning 4,7–6,6 foizini oʻzgartirdi, bu har bir holatda ikki baravar boʻsh joy nazoratidan
(7,8%) kam (3a-rasm). Ö/Ğ javoblarning 13,2 foizini oʻzgartirdi, bu nazoratdan 5,4 f.p. koʻp, va toʻgʻri harf
ehtimolligini nazoratdan 2,1 marta koʻproq siljitdi. Uning aniqlikka taʼsir qiladigan 87 ta almashishi deyarli
muvozanatda edi (41 ta zararli, 46 ta foydali), shuning uchun aniqlik oʻzgarmadi (3b-rasm). 4-rasm Ö/Ğ butun taqsimot
boʻylab har qanday boshqa shartdan koʻproq katta ishonch siljishlarini berishini koʻrsatadi.

![**4-rasm.** Har bir shart uchun C1-ga nisbatan toʻgʻri harf ehtimolligi mutlaq oʻzgarishining yashovchanlik funksiyasi (logarifmik shkala). Yuqoriroq egri chiziqlar koʻproq va kattaroq ishonch siljishlarini bildiradi.](figures/fig4_confidence_shift.png){width=70%}

### 9.4 Juft testlar

**4-jadval.** Juft testlar (900 ta savol). Klasterga moslashtirilgan p: Durkalski va hammualliflari [17]; ishora
almashtirish p-si: matnlar darajasidagi randomizatsiya testi. F1 — 12 ta testdan iborat oldindan roʻyxatga olingan oila
(klasterga moslashtirilgan p-ga Holm tuzatishi); F4 (izlanish xarakterida) javob almashish ulushlarini nazorat bilan
solishtiradi.

| Shart | Aniq McNemar p (dastlabki) | Klasterga moslashtirilgan p | Ishora almashtirish p | Holm p, aniqlik C1 ga qarshi (F1) | Holm p, aniqlik NF ga qarshi (F1) | Faqat c da / faqat NF da almashishlar | Holm p, almashish ulushi NF ga qarshi (F4) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C2 ‘ | 0,122 | 0,072 | 0,107 | 0,862 | 1,000 | 26 / 52 | 0,020 |
| C3 ' | 0,233 | 0,180 | 0,230 | 1,000 | 1,000 | 31 / 42 | 0,391 |
| C4 ` | 0,188 | 0,128 | 0,174 | 1,000 | 1,000 | 33 / 45 | 0,391 |
| C5 ʼ | 0,473 | 0,384 | 0,490 | 1,000 | 1,000 | 29 / 51 | 0,049 |
| C6 aralash | 0,150 | 0,106 | 0,150 | 1,000 | 1,000 | 25 / 53 | 0,013 |
| C7 Ö/Ğ | 0,668 | 0,592 | 0,668 | 1,000 | 1,000 | 89 / 40 | < 0,001 |
| NF ikki baravar boʻsh joy | 0,222 | 0,180 | 0,232 | – | – | – | – |


F1 oilasidagi hech bir aniqlik taqqoslashi ahamiyatli emas, p-qiymatlar dastlabki aniq McNemar testi, klasterga
moslashtirilgan test yoki randomizatsiya testi bilan hisoblanishidan qatʼi nazar (Holm tuzatishidan keyingi eng kichik
p = 0,86). Matnlar boʻyicha guruhlanishni hisobga olish bu yerda tuzatilmagan p-qiymatlarni biroz *kichikroq* qildi;
bu bitta matnga oid mos kelmaydigan savollar qarama-qarshi yoʻnalishlarda oʻzgarishga moyil ekaniga mos keladi;
xulosalar oʻzgarmadi. F4 oilasida Ö/Ğ nazoratdan ahamiyatli darajada koʻproq javobni oʻzgartirdi (ikki shartdan faqat
birida oʻzgargan 89 va 40 ta savol; Holm p < 0,001), C2, C5 va C6 esa ahamiyatli darajada kamroq oʻzgartirdi (Holm
p = 0,020; 0,049; 0,013), C3 va C4 nazoratdan farq qilmadi (Holm p = 0,39).

### 9.5 Tokenizatsiya oʻzgarishi va javob oʻzgarishi (H1)

**5-jadval.** Javob almashishining standartlashtirilgan tokenizatsiya koʻrsatkichlariga logistik regressiyasi (4 500 ta
yozuv, C2–C6). Bir SD-ga logarifmik imkoniyatlar, 95% IO-lari bilan (matnlar boʻyicha klaster butstrep, 2 000 ta qayta
tanlov; GEE: chidamli IO-lar).

| Prediktor | Dastlabki (maydonlar boʻyicha, Python TSG) | Qayta tahlil (toʻliq kirish) | GEE, almashinuvchan (toʻliq kirish) |
| --- | --- | --- | --- |
| Chegaralar oʻzgarishi b (bir SD ga) | +0,18 [−0,06; +0,38] | +0,18 [−0,05; +0,38] | +0,08 [−0,10; +0,26] |
| \|Δn\| (bir SD ga) | −0,07 [−0,32; +0,18] | −0,07 [−0,33; +0,16] | +0,05 [−0,14; +0,24] |
| Oʻ/gʻ soni (bir SD ga) | +0,13 [−0,17; +0,41] | +0,13 [−0,17; +0,39] | +0,13 [−0,17; +0,43] |


**6-jadval.** Tokenizatsiya koʻrsatkichlarining javob almashishlari va ishonchning mutlaq siljishi bilan Spirmen
korrelyatsiyalari (4 500 ta yozuv, C2–C6; matnlar boʻyicha klaster butstrep IO-lari; oltita korrelyatsiya boʻyicha Holm,
F3 oilasi, izlanish xarakterida).

| Tokenizatsiya koʻrsatkichi | Javob almashishi bilan ρ [95% IO] | Holm p (F3) | Ishonchning mutlaq siljishi bilan ρ [95% IO] | Holm p (F3) |
| --- | --- | --- | --- | --- |
| Chegaralar oʻzgarishi b | 0,022 [−0,010; 0,054] | 0,520 | 0,057 [0,030; 0,082] | < 0,001 |
| \|Δn\| | 0,020 [−0,014; 0,055] | 0,520 | 0,058 [0,029; 0,085] | < 0,001 |
| Token id tahrir masofasi d | 0,034 [−0,020; 0,089] | 0,520 | 0,143 [0,079; 0,203] | < 0,001 |


![**5-rasm.** (a) Har bir shart uchun javob almashish ulushi va savol boʻyicha oʻrtacha chegara oʻzgarishi. (b) Alohida «savol–shart» yozuvlari (C2–C6 birgalikda) uchun javob almashish ulushi chegara oʻzgarishi boʻyicha, Wilson 95% IO-lari bilan; tavsifiy, savol uzunligi va guruhlanishga tuzatish kiritilmagan.](figures/fig5_tokenization_vs_flips.png){width=100%}

Na chegaralar oʻzgarishi, na tokenlar soni oʻzgarishi qaysi javoblar oʻzgarishini bashorat qilmadi (5-jadval): *b*
uchun oldindan roʻyxatga olingan koeffitsiyent bir SD-ga +0,18 logarifmik imkoniyat (imkoniyatlar nisbati 1,20; 95% IO
0,95–1,47), |Δn| uchun esa −0,07 [−0,33; +0,16] boʻldi. Koʻrsatkichlarni toʻliq kirishda qayta hisoblash baholarni
ikkinchi oʻnli xonagacha oʻzgartirmadi, GEE modeli esa IO-lari ham nolni oʻz ichiga oladigan kichikroq koeffitsiyentlar
berdi. *b* va |Δn| kuchli korrelyatsiyalangan (r = 0,87, dispersiya inflyatsiyasi koeffitsiyenti 4,1), shuning uchun
model ularni ajrata olmaydi; u faqat ular birgalikda javob almashishlari haqida kam axborot berishini koʻrsata oladi.
Tokenizatsiyaning uchala koʻrsatkichi ham ishonch siljishining *kattaligi* bilan kuchsiz, lekin ishonchli bogʻliq edi
(ρ = 0,06–0,14, barcha Holm p < 0,001). Oddiy tokenizatsiya tushuntirishiga qarshi eng aniq dalil — C5: u hech bir
savolda tokenlar soni va chegaralarini oʻzgartirmaydi, ammo baribir javoblarning 5,3 foizini oʻzgartirdi. Barcha C2–C6
yozuvlari orasida faqat identifikator oʻzgargan yozuvlar (*b* = 0 va Δn = 0; n = 3 154) 5,4% hollarda, son yoki
chegara oʻzgargan yozuvlar (n = 1 336) esa 6,1% hollarda javobini oʻzgartirdi. 5b-rasm chegaralari katta oʻzgargan (≥ 6)
kam sonli yozuvlarda javob almashish ulushi yuqoriroq ekanini koʻrsatadi, ammo bular uzun matnli va oʻ/gʻ koʻp
uchraydigan savollar hamdir; uchrashlar sonini hisobga oladigan regressiya buni mustaqil taʼsir sifatida
tasdiqlamaydi. **H1 javob oʻzgarishlari uchun tasdiqlanmadi.**

### 9.6 Aralash yozilishni normallashtirish (H2)

H2 aralash yozilish aniqlikni pasaytiradi, deb faraz qilgan. Bunday boʻlmadi: 800 ta baholash savolida
acc(C1) − acc(C6) −1,1 f.p. [−2,4; +0,1] boʻldi. 100 ta tanlov savolida N uchun tanlangan shakl C3 boʻldi (toʻgʻri
harfning oʻrtacha ehtimolligi 0,566, boshqa shakllarda 0,533–0,550). N minus C6 −0,25 f.p. [−1,8; +1,2] boʻldi (aniq
McNemar p = 0,87; klasterga moslashtirilgan p = 0,74). Oldindan belgilangan qoidaga koʻra *R* keltirilmaydi. **H2-ni
moʻljallanganidek tekshirib boʻlmadi: tiklanadigan yoʻqotish yoʻq edi.**

### 9.7 Ö/Ğ (H3)

C7 aniqlikni pasaytirmadi (+0,6 f.p. [−1,5; +2,6], Holm p = 1,0), shuning uchun **H3 tasdiqlanmadi**. Yuqorida
koʻrsatilganidek, Ö/Ğ shunga qaramay modelning javoblarini apostrof variantlari yoki nazoratdan sezilarli darajada
kamroq barqaror qildi.

### 9.8 Nol natija rejasi

Apostrof boʻyicha barcha aniqlik oʻzgarishlari ±2 f.p. ichida va hech bir apostrof varianti nazoratdan koʻp javobni
oʻzgartirmadi, shuning uchun oldindan roʻyxatga olingan nol natija mezoni bajarildi. 10-boʻlim bu mezon nimani
isbotlashi va nimani isbotlamasligini aniqlashtiradi.

## 10. Gipotezalarni baholash

**7-jadval.** Oldindan roʻyxatga olingan ±2 f.p. chegara bilan ekvivalentlik (TOST) va yomon emaslik. Yomon emaslik p-si bir tomonlama, beshta variant boʻyicha Holm tuzatishi bilan (F2).

| Shart | Δ aniqlikning 90% IO si (f.p.) | TOST p | TOST p, Holm (F2) | ±2 f.p. ichida ekvivalentlik | Pastki 90% chegara (f.p.) | Yomon emaslik p si, Holm |
| --- | --- | --- | --- | --- | --- | --- |
| C2 ‘ | [+0,11; +1,89] | 0,036 | 0,143 | ekvivalent (tuzatishsiz) | +0,11 | < 0,001 |
| C3 ' | [−0,22; +2,23] | 0,090 | 0,158 | koʻrsatilmadi | −0,22 | < 0,001 |
| C4 ` | [−0,11; +2,08] | 0,064 | 0,158 | koʻrsatilmadi | −0,11 | < 0,001 |
| C5 ʼ | [−0,45; +1,58] | 0,012 | 0,059 | ekvivalent (tuzatishsiz) | −0,45 | < 0,001 |
| C6 aralash | [+0,00; +2,00] | 0,053 | 0,158 | koʻrsatilmadi | +0,00 | < 0,001 |
| C7 Ö/Ğ (izlanish) | [−1,12; +2,22] | 0,082 | – | koʻrsatilmadi | −1,12 | 0,007 (tuzatishsiz) |


Nol natija mezoni bajarildi, ammo ±2 f.p. ichidagi nuqtaviy baho haqiqiy taʼsir ham shunchalik kichik ekanini
koʻrsatmaydi. Ekvivalentlik tahlili ikki daʼvoni ajratadi. **Zarar yoʻq:** har bir apostrof varianti C1-dan yomon emas —
uning aniqligi yuqori ishonch bilan koʻpi bilan 2 f.p. past (eng past 90% chegara −0,45 f.p.; barcha Holm p < 0,001).
**Hech bir tomonga taʼsir yoʻq:** ±2 f.p. ichidagi ekvivalentlik C2 va C5 uchun tuzatishdan oldin koʻrsatildi (TOST
p = 0,036 va 0,012), Holm tuzatishidan keyin esa hech bir variant uchun koʻrsatilmadi; C3, C4 va C6 uchun 90% IO +2 foiz punktga yetadi yoki undan oshadi. Shuning uchun maʼlumotlar baʼzi variantlar rasmiy shaklga nisbatan aniqlikni 2 foiz punktdan
biroz koʻproq *oshirishi* mumkinligini istisno qila olmaydi, ammo 2 f.p. yoki undan koʻproq pasayishni juda kam
ehtimolli qiladi. Kuzatilgan klasterga chidamli standart xatolar (0,55–0,74 f.p.) bilan tadqiqot taxminan 1,6–2,1 f.p.
haqiqiy farqlarni aniqlash uchun taxminan 80% quvvatga ega edi (ikki tomonlama α = 0,05).

| Gipoteza | Oldindan roʻyxatga olingan mezon | Natija |
| --- | --- | --- |
| H1 | javob almashishi *b* va \|Δn\| bilan bogʻliq (C2–C6) | Tasdiqlanmadi; faqat ishonch siljishi bilan kuchsiz bogʻliqlik |
| H2 | N C6 yoʻqotishining ≥ 50 foizini tiklaydi | Moʻljallanganidek tekshirib boʻlmaydi (C6 yoʻqotishi yoʻq) |
| H3 | C7 pasayishi ahamiyatli va apostrof pasayishlaridan katta | Tasdiqlanmadi (pasayish yoʻq) |
| Nol natija rejasi | barcha \|Δacc\| < 2 f.p. va almashishlar ≤ NF | Bajarildi; yomon emaslik koʻrsatildi, tuzatishdan keyin ikki tomonlama ekvivalentlik isbotlanmadi |

## 11. Barqarorlik va sezgirlik tahlillari

**Avtomatik belgilar.** Toʻrtta istisno oʻrin turidan birini oʻz ichiga olgan 8 ta savolni chiqarib tashlash (n = 892)
har bir aniqlik farqi va javob almashish ulushini koʻpi bilan 0,12 foiz punktga oʻzgartirdi. Istisno sifatida faqat 8 ta
uchrash qaralgani uchun teskari yoʻnalishdagi xatoni (oʻzgarishsiz qolishi kerak boʻlgan oʻ/gʻ yoki oʻzgartirilgan
tutuq) shu yoʻl bilan chegaralab boʻlmaydi; buning uchun S4-ilovadagi ona tilida soʻzlashuvchilar tekshiruvi kerak.

**Xulosa chiqarish usuli.** Aniq, klasterga moslashtirilgan va randomizatsiyaga asoslangan testlar har bir oilada bir
xil qarorlarga olib keladi (4-jadval); dastlabki Python amalga oshirilishi va qayta amalga oshirilishining butstrep IO-lari koʻpi bilan taxminan 0,1 foiz punktga farq qiladi (S6-ilova).

**Tokenizatsiyani oʻlchash.** Maydonlar darajasidagi va toʻliq kirishdagi koʻrsatkichlar H1 boʻyicha bir xil xulosalarga
olib keladi (5-jadval).

**Model tanlovi.** Shartlarning qatʼiy taʼsirlari qoʻshilganda H1 boʻyicha xulosalar oʻzgarmaydi (shart ichida *b*-ning
javob almashishlari bilan bogʻliqligi: +0,19 [−0,05; +0,40]). Bir uchrashga toʻgʻri keladigan token identifikatori
oʻzgarishidan foydalangan izlanish modeli javob almashishlari bilan kichik musbat bogʻliqlik topdi (bir SD-ga +0,19
[+0,06; +0,30]); bu koʻrsatkich asosan shartlar orasida farq qilgani (C3 bir uchrashda 1,31 ta tokenni, C5 aynan 1,00-ni oʻzgartiradi) va tahlil oldindan belgilanmagani uchun biz uni H1 foydasiga dalil deb hisoblamaymiz.

## 12. Muhokama

**Apostrof variantlari.** Qwen2.5-7B-Instruct uchun oʻzbekcha matnni tushunish vazifasida oʻ/gʻ uchun yozilgan simvol
aniqlanadigan zararli taʼsir koʻrsatmadi: beshta keng tarqalgan simvoldan qaysi biri ishlatilsa ham yoki ularning
aralashmasi ishlatilsa ham, aniqlik rasmiy shakldagidan past emas, javoblar esa bir nechta boʻsh joy ikki baravar
qilingandagidan kamroq oʻzgaradi. Bu xuddi shu testdagi [5] ishining mustaqil natijalariga mos keladi va ularni
kengaytiradi: aniqlikka taʼsirning yoʻqligi shunchaki koʻp sonli almashishlarning bir-birini qoplashi emas, chunki javob
almashish ulushlari va ishonch siljishlari ham maʼnoni oʻzgartirmaydigan nazoratdan past. Foydalanuvchilar va
dasturchilar uchun amaliy xulosa shuki, bu modelga soʻrov yuborishdan oldin aniqlik uchun apostroflarni
normallashtirish shart emas, garchi bu token narxini kamaytirishi mumkin boʻlsa ham [6]. Biz variantlar rasmiy
yozilishga aynan ekvivalent deb xulosa qila olmaymiz; aksincha, veb-matnlarda shakllar orasida ehtimol eng kam
uchraydigan rasmiy U+02BB simvoli boshqa barchasidan biroz yomonroq natija koʻrsatdi.

**Nima uchun tokenizatsiya javob almashishlarini bashorat qilmadi.** Har bir apostrof varianti token
identifikatorlarini oʻzgartiradi, C3 esa segmentatsiyani ham sezilarli oʻzgartiradi, ammo C3 segmentatsiyani toʻliq
saqlaydigan C5-dan koʻp javobni oʻzgartirmadi. Bir talqin shuki, model bu shakllarning barchasini ularni oʻxshash
ifodalarga moslashtirish uchun yetarlicha koʻp koʻrgan, shuning uchun belgi tokenining identifikatori unchalik muhim
emas va uning taʼsiri maʼnoni oʻzgartirmaydigan boshqa shovqin bilan bir xil darajada. Biz ichki ifodalarni
tekshirmadik, shuning uchun bu faraz boʻlib qolmoqda.

**Ö/Ğ.** 2026-yilgi alifbo harflari oʻrtacha aniqlikni oʻzgartirmadi, ammo taxminan har sakkizinchi javobni oʻzgartirdi
— bu apostrof variantlaridan taxminan ikki baravar koʻp va nazoratdan ahamiyatli darajada koʻp. Bizning C7 shartimiz
faqat Ö/Ğ harflarini qamraydi; toʻliq islohot sh va ch harflarini ham almashtiradi, [5] esa toʻliq islohot uchun, jumladan Qwen2.5-7B
uchun ham aniqlikning ahamiyatli yoʻqotilishini maʼlum qiladi. Shuning uchun bizning natijamiz islohotning yarmida
javoblarning aniqligiga emas, barqarorligiga tegishli. 2027-yildan yangi alifbodagi matnlar paydo boʻlishi bilan
islohotdan oldin oʻqitilgan modellar ularga kamroq izchil javob berishi mumkin.

## 13. Cheklovlar

- **Bitta model, bitta kvantlash, bitta soʻrov.** Faqat Qwen2.5-7B-Instruct 4 bitli NF4 shaklida, bitta inglizcha
  koʻrsatma va oʻz chat shabloni bilan sinovdan oʻtkazildi. Boshqa modellar, tokenizatorlar, hisoblash aniqliklari
  yoki soʻrovlar boshqacha natija berishi mumkin; sinov tadqiqotidagi oʻzbek tiliga moslashtirilgan model validlik
  tekshiruvidan oʻtmagani uchun baholanmadi.
- **Bitta vazifa va baholash usuli.** Keyingi token harfi ehtimolliklari boʻyicha baholangan, variantli savollar bilan
  matnni tushunish. Erkin matn yaratish, tarjima yoki qisqacha bayon yozilishga boshqacha munosabatda boʻlishi mumkin.
- **Tarjima matn.** Belebele matnlari inglizcha FLORES-200 gaplarining tarjimasi boʻlib, oʻzbek tilining tabiiy
  qoʻllanilishini, jumladan apostrof shakllarining tabiiy aralashmasini aks ettirmasligi mumkin.
- **Avtomatik belgilar.** Apostrof oʻrinlari ona tilida soʻzlashuvchilar tomonidan emas, korpus boʻyicha ovoz berish va
  SI tekshiruvi orqali belgilangan. Tekshiruv toʻplami tayyor, lekin hali belgilanmagan.
- **Aposterior qayta tahlil.** Matnlarni hisobga olgan testlar, ekvivalentlik va yomon emaslik tahlillari, toʻliq
  kirishdagi tokenizatsiya koʻrsatkichlari va F4 oilasi natijalar maʼlum boʻlgandan keyin qoʻshilgan. Ular oldindan
  roʻyxatga olingan tahlillar yonida keltiriladi va oldindan roʻyxatga olingan birorta xulosani oʻzgartirmaydi.
- **Statistik quvvat.** 900 ta savol bilan taxminan 2 foiz punktdan kichik farqlarni ishonchli aniqlab boʻlmaydi.
- **Dizayn oʻzgarishlari.** Asosiy tadqiqot sinov tadqiqoti validlik tekshiruvidan oʻtmaganidan keyin, protokol
  belgilaganidek, oldindan roʻyxatga olingan TUMLU dizaynini almashtirdi; ona tilida soʻzlashuvchilar tomonidan
  belgilash bosqichi avtomatik belgilar bilan almashtirildi (qayd etilgan chetlanish).

## 14. Xulosa

Oʻzbekcha oʻ/gʻ uchun ishlatiladigan simvolni oʻzgartirish Qwen2.5-7B-Instruct modelining 900 ta Belebele savolidagi
aniqligini pasaytirmadi, maʼnoni oʻzgartirmaydigan nazoratdan kamroq javobni oʻzgartirdi va oldindan roʻyxatga olingan
2 f.p. chegarasi ichida rasmiy yozilishdan yomon emasligini koʻrsatdi; koʻp sonli taqqoslash tuzatishidan keyin ikki
tomonlama ekvivalentlik isbotlanmadi. Yozilish tokenizatsiyani qanchalik oʻzgartirishi qaysi javoblar oʻzgarishini
bashorat qilmadi. Oʻ/gʻ harflarini Ö/Ğ shaklida yozish aniqlikni oʻzgartirmadi, lekin javoblarni sezilarli darajada kamroq
barqaror qildi. Bu xulosalarni umumlashtirishdan oldin bir nechta model va tokenizatorda, ona tilida soʻzlashuvchilar
tekshirgan belgilar bilan, matn yaratish vazifalarida va toʻliq isloh qilingan alifboda takroriy tadqiqot kerak.

## 15. Takrorlanuvchanlik va maʼlumotlarning mavjudligi

Kod, protokol, qarorlar jurnali, modelning xom chiqishlari va barcha tahlil skriptlari
<https://github.com/MirafzalBRO/research> manzilida ochiq. Asosiy ishga tushirish `experiments/belebele/` papkasida (kod
versiyasi `d034ebb`; xom chiqishlar `outputs/run_d034ebb/`, yuklanganidan beri oʻzgartirilmagan); qayta tahlil
`analysis/` papkasida (`make reanalysis` CPU-da taxminan besh daqiqada ushbu maqolaning barcha jadval va rasmlarini xom
chiqishlar, belgilangan Belebele fayli va belgilangan Qwen tokenizatoridan qayta yaratadi); sinov tadqiqoti
`experiments/pilot/` papkasida. Modelni ishga tushirishning oʻzi GPU talab qiladi (`experiments/belebele/belebele_colab.ipynb`,
T4-da taxminan 1,5 soat); u ushbu versiya uchun takrorlanmadi, chunki yozib olingan chiqishlar har qanday tahlil uchun
yetarli, qayta tokenizatsiya esa yozib olingan kirishlar kod yaratadigan kirishlar bilan aynan bir xil ekanini
tasdiqladi. Belebele maʼlumotlari qayta tarqatilmaydi; hosila belgilash fayllari maʼlumotlar toʻplami litsenziyasi
talabiga koʻra CC BY-SA 4.0 litsenziyasi ostida tarqatiladi. Kod MIT litsenziyasi, maqola, rasmlar, hujjatlar va
chiqishlar esa CC BY 4.0 litsenziyasi ostida (`LICENSES.md`). Tadqiqotda odamlar ishtirok etmagan va shaxsiy maʼlumotlar
yigʻilmagan.

### 15.1 Oʻzgarishlar qaydi

Ushbu maqolaning 1-versiyasida (2026-yil 15-dekabr) C5 «C1 bilan aynan bir xil tokenlarni beradi» deyilgan edi; bu
notoʻgʻri: C5 tokenlar soni va chegaralarini saqlaydi, lekin token identifikatorlarini oʻzgartiradi. 1-versiyada matnlar
boʻyicha guruhlanishni hisobga olmaydigan aniq McNemar testlari keltirilgan; 2-versiya klasterga moslashtirilgan va
randomizatsiya testlarini (xulosalar bir xil), muvozanatlangan aniqlik uchun matnlar boʻyicha klaster IO larini,
toʻliq kirishdagi tokenizatsiya koʻrsatkichlarini (xulosalar bir xil), ekvivalentlik va yomon emaslik tahlillarini
hamda javob almashish ulushining nazoratga qarshi testini qoʻshadi. Bundan tashqari, 1-versiyada ASCII apostrofi (C3)
va TUMLU-mini belgisi tipografik qoʻshtirnoqlar bilan koʻrsatilgan edi; bu tuzatildi. Oldindan roʻyxatga olingan hech
bir natija oʻzgarmadi. S6-ilovada barcha dastlabki va qayta koʻrib chiqilgan qiymatlar keltirilgan.

## Adabiyotlar

[1] Isbarov, J., Akhundjanova, A., Hajili, M., Huseynova, K., Gaynullin, D., Rzayev, A., Tursun, O., Turdubaeva, A.,
Saetov, I., Kharisov, R., Belginova, S., Kenbayeva, A., Alisheva, A., Köksal, A., Rustamov, S., Ataman, D. (2025).
TUMLU: A unified and native language understanding benchmark for Turkic languages. In *Proceedings of the 63rd Annual
Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, pp. 22816–22838.
https://doi.org/10.18653/v1/2025.acl-long.1112

[2] Bandarkar, L., Liang, D., Muller, B., Artetxe, M., Shukla, S. N., Husa, D., Goyal, N., Krishnan, A., Zettlemoyer,
L., Khabsa, M. (2024). The Belebele benchmark: A parallel reading comprehension dataset in 122 language variants. In
*Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*,
pp. 749–775. https://doi.org/10.18653/v1/2024.acl-long.44

[3] Qwen Team (2024). Qwen2.5 technical report. arXiv:2412.15115. Model: Qwen/Qwen2.5-7B-Instruct, Hugging Face,
revision a09a35458c702b33eeacc393d103063234e8bc28, Apache-2.0.

[4] Dettmers, T., Pagnoni, A., Holtzman, A., Zettlemoyer, L. (2023). QLoRA: Efficient finetuning of quantized LLMs. In
*Advances in Neural Information Processing Systems 36* (NeurIPS 2023). arXiv:2305.14314.

[5] Yoldoshxojayev, B. (2026). One alphabet reform, six spellings: How Uzbekistan's 2026 Latin alphabet affects LLM
tokenization, accuracy and training. Unpublished paper draft with code, not peer reviewed.
https://github.com/BilolbekYoldoshxojayev/uzbek-alphabet-llm (accessed 15 December 2026).

[6] Gorgona AI (2026). One meaning, different prices: How much does Uzbek cost AI? Industry report, not peer reviewed;
consulted through press coverage only: https://uz.kursiv.media/2026-11-12/gorgona_ai/

[7] Galyukshev, I., Alimova, I. (2026). Processing inconsistency predicts language competence: LLM evaluation without
answer labels on Turkic languages. In *Proceedings of the 64th Annual Meeting of the Association for Computational
Linguistics (Volume 4: Student Research Workshop)*, pp. 1074–1086. https://aclanthology.org/2026.acl-srw.94/

[8] Norbaev, K., Matniyozov, J. (2026). UzBLiMP: A benchmark of linguistic minimal pairs for Uzbek in three alphabets.
arXiv:2612.01807 (preprint).

[9] deJonge, P., Chambers, N. (2026). LLMs are easily startled: Fragility testing with lookalike character noise. In
*Proceedings of the 11th Workshop on Noisy and User-generated Text (W-NUT 2026)*, pp. 167–181.
https://aclanthology.org/2026.wnut-1.12/

[10] Staffini, A. (2026). Tokenization cost, retention, and orthography robustness for Ladin and Italian varieties. In
*Proceedings of the Second Workshop on Language Models for Low-Resource Languages (LoResLM 2026)*, pp. 570–583.
https://aclanthology.org/2026.loreslm-1.49/

[11] Chiu, G.-M. (2026). TokLens: A multilingual lens on tokenizer quality for LLMs. In *Proceedings of the 64th Annual
Meeting of the Association for Computational Linguistics (Volume 4: Student Research Workshop)*, pp. 188–205.
https://aclanthology.org/2026.acl-srw.18/

[12] Lundin, J. M., Zhang, A., Karim, N., Louzan, H., Wei, G., Adelani, D. I., Carroll, C. (2026). The token tax:
Systematic bias in multilingual tokenization. In *Proceedings of the 7th Workshop on African Natural Language
Processing (AfricaNLP 2026)*, pp. 103–112. https://doi.org/10.18653/v1/2026.africanlp-main.10

[13] Kletz, D., Mitrović, S., Dolamić, L., Rinaldi, F. (2026). Are language models script-aware? arXiv:2610.08037
(accepted to AACL-IJCNLP 2026 according to the arXiv record; proceedings version not yet located).

[14] Law of the Republic of Uzbekistan No. OʻRQ-1184 of 21 October 2026 amending the Law "On the introduction of the
Uzbek alphabet based on the Latin script". https://lex.uz/acts/8548754 (enters into force six months after official
publication).

[15] Wikimedia Foundation. Wikipedia dump, Uzbek, 2023-11-01, as distributed in the Hugging Face dataset
`wikimedia/wikipedia` (configuration 20231101.uz, revision b04c8d1c), CC BY-SA 3.0 / GFDL.

[16] McNemar, Q. (1947). Note on the sampling error of the difference between correlated proportions or percentages.
*Psychometrika*, 12(2), 153–157. https://doi.org/10.1007/BF02295996

[17] Durkalski, V. L., Palesch, Y. Y., Lipsitz, S. R., Rust, P. F. (2003). Analysis of clustered matched-pair data.
*Statistics in Medicine*, 22(15), 2417–2428. https://doi.org/10.1002/sim.1438

[18] Holm, S. (1979). A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics*,
6(2), 65–70.

[19] Zheng, C., Zhou, H., Meng, F., Zhou, J., Huang, M. (2024). Large language models are not robust multiple choice
selectors. In *The Twelfth International Conference on Learning Representations (ICLR 2024)*. arXiv:2309.03882.

[20] Roʻzimatov, X. (2026). The tokenization premium: Measuring Uzbek tokenization overhead in large language models
and evaluating the 2026 alphabet reform. Zenodo. https://doi.org/10.5281/zenodo.21872526

[21] Qodiraliyev, A. (2026). Does the new Uzbek alphabet make tokenization cheaper? Public code repository, not peer
reviewed. https://github.com/Abrorjon2009/uzbek-alphabet-tokenization (accessed 15 December 2026).

[22] TUMLU-mini dataset. Hugging Face `jafarisbarov/TUMLU-mini`, configuration `uzbek`, revision 3523de73, CC BY 4.0.

[23] Schuirmann, D. J. (1987). A comparison of the two one-sided tests procedure and the power approach for assessing
the equivalence of average bioavailability. *Journal of Pharmacokinetics and Biopharmaceutics*, 15(6), 657–680.
https://doi.org/10.1007/BF01068419

[24] Liang, K.-Y., Zeger, S. L. (1986). Longitudinal data analysis using generalized linear models. *Biometrika*, 73(1),
13–22. https://doi.org/10.1093/biomet/73.1.13


## Mualliflar hissasi

Rollar CRediT taksonomiyasi boʻyicha koʻrsatilgan. Ular loyihaning qarorlar jurnali, kommitlar tarixi va ishga
tushirishlar yozuvlariga hamda muallif va ilmiy rahbarning 2026-yil 15-dekabrdagi yozma tasdiqlariga asoslanadi
(repozitoriydagi `docs/AI_USE.md` va `docs/FINAL_AUTHOR_CONFIRMATION.md`).

**Rustamjonov Mirafzal (yagona muallif):** Konseptualizatsiya (tadqiqot mavzusini va uning oʻ/gʻ variantlariga
qaratilgan asosiy yoʻnalishini tanlash, Ö/Ğ qoʻshimcha shart sifatida); Metodologiya (sinov protokolining ikki bandi
boʻyicha qarorlar: ikkita apostrof shartini qoʻshish va validlik tekshiruvi uchun muvozanatlangan aniqlikdan
foydalanish); Tadqiqot (model bilan barcha tajribalarni Google Colabda bajarish va xom chiqishlarni oʻzgarishsiz
topshirish); Loyiha boshqaruvi (protokol, unga kiritilgan oʻzgartirishlar, sinov tadqiqotidan keyingi dizayn
oʻzgarishi va har bir ishga tushirishdan oldingi kod oʻzgarishlarini tasdiqlash; yakuniy qayta tahlilni soʻrash);
Yozish — taqriz va tahrir (dizayn, natijalar, talqin, cheklovlar va qoʻlyozmani koʻrib chiqish va tuzatishlarni
soʻrash).

**Amanova Zulxumor (ilmiy rahbar):** Rahbarlik (mavzu va tadqiqot savoli boʻyicha maslahat; protokol va natijalarni
koʻrib chiqish); Yozish — taqriz va tahrir (qoʻlyozmani koʻrib chiqish).

Dasturiy taʼminot, Maʼlumotlarni tayyorlash, Formal tahlil, Vizualizatsiya yoki Yozish — dastlabki qoralama rollari
hech bir insonga berilmagan; bu ish quyida tavsiflangan SI vositasi yordamida bajarilgan.

## SI vositalaridan foydalanish haqida maʼlumot

SI vositasi (Claude, Anthropic, Claude Code orqali) keng qoʻllanildi. U mavzular roʻyxatini tayyorladi va tadqiqot
savolini taklif qildi, adabiyotlarni qidirdi va tekshirdi, protokol loyihasini tayyorladi, muallif bu qarorlarni unga
topshirganidan keyin 2.0-protokol dizayni boʻyicha qarorlar qabul qildi (har biri `docs/decisions.md` faylida qayd etilgan),
tajriba va tahlil kodini yozdi, apostrof oʻrinlarini korpus boʻyicha ovoz berish bilan birga belgiladi (5-boʻlim),
statistik tahlillarni, jumladan aposterior qayta tahlilni bajardi, rasm va jadvallarni yaratdi, maqola matnini tayyorladi
va tahrir qildi hamda ushbu tarjimani ingliz tilidan bajardi. SI vositasi muallif emas va ish uchun javobgarlikni
oʻz zimmasiga ola olmaydi. Muallif ishni koʻrib chiqdi va uning mazmuni uchun javobgarlikni oʻz zimmasiga oladi.
Barcha kod, xom chiqishlar, qarorlar va kommitlar tarixi har bir qadamni tekshirish mumkin boʻlishi uchun ochiq.
