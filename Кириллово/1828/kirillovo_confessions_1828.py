from verso.ru.dsl import (CONFESSION_LIST, CensusRole, Month, RecordDefaults, census_records,
                          household, member, page, person)
from verso.ru.dsl.marital_status import WIDOWER
from verso.ru.dsl.statuses import ECON_PEASANT_FEMALE, ECON_PEASANT_MALE, SOLDIER_WIFE

# ai: Исповедная роспись 1828 года, с. Кириллово (Успенское), Казанская церковь.
# ai: Архив: ГАРО, ф. 627 оп. 298 д. 61.
# ai:
# ai: МАЛЬЧИКОВЫ. Дело содержит росписи ТРЁХ священников (ведомости № 20, 22, 23 по
# ai: описи): нумерация дворов у каждой начинается заново, нумерация страниц —
# ai: сквозная через всё дело. Дворы 94, 95 и 96 ЭТОЙ ведомости — на страницах
# ai: 80–81; двор 94 начинается внизу страницы 80 и переходит на 81. Одноимённые
# ai: дворы 94–96 другой ведомости (страницы 34–35) лежат в
# ai: `kirillovo_confessions_1828_ll34_35.py` — это другие люди.
# ai:
# ai: Все три двора — прямое продолжение РС 1811 (ГАТО 12-1-439), где Мальчиковы
# ai: занимают дворы 439, 440 и 468:
# ai:
# ai:   двор 94 = линия Дмитрея Давыдова (двор 439 РС 1811). Сам он в 1811 записан
# ai:     39 лет — ровно 56 в 1828; сыновья Нестеръ 13 и Василей 10 дают 30 и 27
# ai:     против 32 и 26 в росписи.
# ai:   двор 96 = линия Павла Давыдова, брата Дмитрея (тот же двор 439). Его сын
# ai:     Архипъ, 4 года в 1811 (крещён 19.02.1807, МК рожд. № 14), здесь ровно 21;
# ai:     Михаила 12 → 28.
# ai:   двор 95 = двор 440, Иванъ Ѳедосѣевъ с сыновьями. Проверочные точки: Дмитрій
# ai:     Андреевъ 2 года в 1811 → 19 здесь; Емельянъ Григорьевъ 16 → 31; Петръ
# ai:     Григорьевъ «по году» → 16. Максима Иванова (26 лет в 1811) в росписи нет
# ai:     — см. солдатку ниже.
# ai:
# ai: СОСТОЯНИЕ ЧТЕНИЯ. Текст взят из транскрипции владельца дела и сверен мной по
# ai: скану страниц 80–81 (эта часть дела снята нормальными плоскими сканами, а не
# ai: фотографиями экрана, как страницы 34–35 — читается несравнимо лучше).
# ai: Три места правлены против транскрипции, каждое отмечено в comment=.
# ai: Орфография — как в транскрипции, современная: пословно по подлиннику имена не
# ai: выписывались, а подлинник дореформенный («Дмитрій Давыдовъ вдовецъ»).
# ai: Поэтому reviewed=False.
# ai:
# ai: Графа «Показаніе дѣйства» на этих страницах заполнена скобками «Вси» по
# ai: группам строк, но построчно не разбиралась. DSL её не хранит: см. ll34-35,
# ai: где та же графа стоит «Вси» сплошь — для генеалогии это ничего не добавляет.
census = census_records(
    "ГАРО", "627", "298", "61", "Кириллово", 1828,
    # ai: --- стр. 80–81 --------------------------------------------------------
    # ai: Двор 94 — Дмитрей Давыдовъ, вдовец. Начинается внизу стр. 80 (номер «94»
    # ai: проставлен против его строки) и продолжается на стр. 81.
    *page("80",
    household("94",
              # ai: В РС 1811 (двор 439) — 39 лет, что даёт ровно 56
              member(1, person("Дмитрей", "Давыдовъ"), CensusRole.HEAD, age=56,
                     marital_status=WIDOWER),
              # ai: в РС 1811 — 13 лет (30 в пересчёте). Его дочь Елена, 14 лет ниже, в 1843 выходит за Александра Трофимова Калягина (МК брак № 28)
              member(2, person("Нестеръ"), CensusRole.SON, age=32),
              # ai: в РС 1811 — 10 лет (27 в пересчёте)
              member(3, person("Василей"), CensusRole.SON, age=26),
              member(4, person("Евдокимъ"), CensusRole.SON, age=21),
              member(5, person("Васса", "Савельева"), CensusRole.WIFE, ref_member=2, age=31,
                     comment="«Нестерова жена»"),
              # ai: род. ок. 1814. В 1843 (МК брак № 28) — невеста «Елена Нестерова Мальчикова», вторым браком, за Александром Трофимовым Калягиным
              member(6, person("Елена"), CensusRole.DAUGHTER, ref_member=2, age=14),
              member(7, person("Варвара"), CensusRole.DAUGHTER, ref_member=2, age=7),
              member(8, person("Татьяна"), CensusRole.DAUGHTER, ref_member=2, age=4),
              member(9, person("Марья", "Алексеева"), CensusRole.WIFE, ref_member=3, age=28,
                     comment="«Васильева жена»"),
              member(10, person("Анна"), CensusRole.DAUGHTER, ref_member=3, age=5),
              member(11, person("Григорій"), CensusRole.SON, ref_member=3, age=4),
              ),
    # ai: Двор 95 — Иванъ Ѳедосѣевъ, родной брат покойного Давыда (двор 440 РС 1811).
    # ai: Три женатых сына с семьями и сноха-солдатка.
    household("95",
              # ai: в РС 1811 (двор 440) — 55 лет, то есть 72 в пересчёте; роспись прибавляет четыре года
              member(1, person("Иван", "Федосѣевъ"), CensusRole.HEAD, age=76),
              member(2, person("Параскева", "Андреева"), CensusRole.WIFE, age=77),
              # ai: в РС 1811 — 33 года (50 в пересчёте)
              member(3, person("Григорій"), CensusRole.SON, age=56),
              # ai: в РС 1811 — 30 лет (47 в пересчёте)
              member(4, person("Андрей"), CensusRole.SON, age=51),
              # ai: в РС 1811 — 16 лет (33 в пересчёте)
              member(5, person("Иванъ"), CensusRole.SON, age=36),
              member(6, person("Анисья", "Яковлева"), CensusRole.WIFE, ref_member=3, age=55,
                     comment="«Григорьева жена»"),
              # ai: в РС 1811 — 16 лет (33 в пересчёте).
              member(7, person("Емеліян"), CensusRole.SON, ref_member=3, age=31),
              # ai: в РС 1811 записан «Андреянъ», 10 лет (27 в пересчёте)
              member(8, person("Андрей"), CensusRole.SON, ref_member=3, age=26),
              # ai: в РС 1811 — 5 лет, что дало бы 22; расхождение в пять лет не разрешено
              member(9, person("Аким"), CensusRole.SON, ref_member=3, age=17),
              # ai: в РС 1811 — «по году», то есть род. ок. 1810–1811
              member(10, person("Петр"), CensusRole.SON, ref_member=3, age=16),
              member(11, person("Ирина"), CensusRole.DAUGHTER, ref_member=3, age=24),
              member(12, person("Агрипина", "Семенова"), CensusRole.WIFE, ref_member=7, age=34,
                     comment="«Емельянова жена»"),
              member(13, person("Емельян"), CensusRole.SON, ref_member=7, age=8),
              member(14, person("Феодора"), CensusRole.DAUGHTER, ref_member=7, age=3),
              member(15, person("Димитрій"), CensusRole.SON, ref_member=7, age=2),
              member(16, person("Симеонъ"), CensusRole.SON, ref_member=7, age="году"),
              # ai: «Андреева жена» здесь — жена Андрея ИВАНОВА (№ 4), а не Андрея
              # ai: Григорьева: её старшей дочери 21 год, а Андрею Григорьеву самому
              # ai: 26. Решает РС 1811: Дмитрей, сын Андрея Иванова, записан там
              # ai: двухлетним — здесь ему 19.
              member(17, person("Екатерина", "Акимова"), CensusRole.WIFE, ref_member=4, age=43,
                     comment="«Андреева жена»"),
              member(18, person("Федосья"), CensusRole.DAUGHTER, ref_member=4, age=21),
              # ai: в РС 1811 (двор 440) — «Дмитрей», 2 года, сын Андрея: точное совпадение
              member(19, person("Димитрій"), CensusRole.SON, ref_member=4, age=19),
              member(20, person("Настасья"), CensusRole.DAUGHTER, ref_member=4, age=17),
              member(21, person("Александръ"), CensusRole.SON, ref_member=4, age=13),
              member(22, person("Ирина", "Яковлева"), CensusRole.WIFE, ref_member=5, age=33,
                     comment="«Иванова жена»"),
              member(23, person("Григорій"), CensusRole.SON, ref_member=5, age=17),
              member(24, person("Ирина"), CensusRole.DAUGHTER, ref_member=5, age=8),
              member(25, person("Григорій"), CensusRole.SON, ref_member=5, age=4,
                     comment="в подлиннике «Григорій меншій» — второй сын того же имени в семье"),
              # ai: В подлиннике эта строка читается «Андрея Андреева жена» —
              # ai: проверено по скану. Отчество, судя по всему, описка: жена Андрея
              # ai: Иванова уже названа выше (№ 17), а никакого «Андрея Андреева»
              # ai: в росписи нет. По возрастам это жена Андрея ГРИГОРЬЕВА (№ 8):
              # ai: ему 26, ей 22, сыновьям 5 и 3.
              member(26, person("Варвара", "Яковлева"), CensusRole.WIFE, ref_member=8, age=22,
                     comment="роль в оригинале: «Андрея Андреева жена»; отчество мужа, вероятно, описка писца — по возрастам это жена Андрея Григорьева"),
              member(27, person("Козма"), CensusRole.SON, ref_member=8, age=5),
              member(28, person("Косма"), CensusRole.SON, ref_member=8, age=3,
                     comment="в подлиннике «Косма меншей» — второй сын того же имени"),
              # ai: Сноха главы двора: её муж — Максимъ Ивановъ, четвёртый сын Ивана
              # ai: Ѳедосѣева. В РС 1811 он записан 26 лет, к РС 1834 его уже нет, а
              # ai: здесь его жена названа солдаткой — то есть он взят в рекруты.
              # ai: Сам он в росписи не значится и восстановлен скрытым членом (№ 32),
              # ai: иначе её брак и отцовство над № 30-31 не выражены вовсе.
              # ai: ref_member=1: сноха она СВЁКРУ, а не мужу — роль всегда читается
              # ai: относительно ref_member. На мужа указывает он сам (№ 32).
              member(29, person("Марфа", "Васильева", status=SOLDIER_WIFE), CensusRole.DAUGHTER_IN_LAW, ref_member=1, age=36,
                     comment="«Иванова сноха солдатка Марфа Васильева»"),
              # ai: «дѣти ея» — роспись привязывает их к матери, так и записано,
              # ai: и ref_member указывает на неё (CPL006: ref_member называет
              # ai: только того, кого назвал источник). Отец — реконструкция,
              # ai: поэтому он идёт по другой оси, parent_member=32; без неё дети
              # ai: оказались бы в союзе одной матери, отдельно от брака.
              # ai: Отчество «Максимовъ» роспись пишет прямо; здесь оно нужно
              # ai: явно, потому что от матери отчество не выводится.
              member(30, person("Яков", "Максимов"), CensusRole.SON, ref_member=29,
                     parent_member=32, age=17),
              member(31, person("Тихон"), CensusRole.SON, ref_member=29,
                     parent_member=32, age="году"),
              # ai: Отсутствует в росписи; четвёртый сын Ивана Ѳедосѣева, взят в
              # ai: рекруты. Восстановлен по отчеству сына — «Яковъ МАКСИМОВЪ»
              # ai: (№ 30) названо самой росписью — и по солдатке Марфе Васильевой
              # ai: (№ 29, его жена). В РС 1811 (двор 440) ему 26 лет, в РС 1834 его
              # ai: уже нет. Возраст не проставлен: роспись его не считает.
              member(32, person("Максимъ", "Ивановъ"), CensusRole.SON, ref_member=1,
                     secondary_role=CensusRole.HUSBAND, secondary_ref_member=29,
                     hidden=True),
              ),
            ),
    # ai: Двор 96 — Павелъ Давыдовъ, брат Дмитрея из двора 94. В РС 1811 они сидят
    # ai: в одном дворе 439; к 1828 разделились.
    *page("81",
    household("96",
              # ai: в РС 1811 (двор 439, брат главы) — 37 лет, то есть 54 в пересчёте; роспись даёт на шесть лет меньше
              member(1, person("Павелъ", "Давыдовъ"), CensusRole.HEAD, age=48),
              member(2, person("Параскева", "Елисеева"), CensusRole.WIFE, age=39),
              # ai: в РС 1811 — 12 лет (29 в пересчёте)
              member(3, person("Михаилъ"), CensusRole.SON, age=28),
              # ai: род. 19.02.1807 (МК Кириллово, рожд. № 14); в РС 1811 — 4 года. Возраст сходится точно
              member(4, person("Архипъ"), CensusRole.SON, age=21),
              member(5, person("Феодоръ"), CensusRole.SON, age=17),
              member(6, person("Акилина"), CensusRole.DAUGHTER, age=10),
              member(7, person("Илья"), CensusRole.SON, age=6),
              member(8, person("Николай"), CensusRole.SON, age=4),
              member(9, person("Устина", "Антипова"), CensusRole.WIFE, ref_member=3, age=26,
                     comment="«Михайлова жена»"),
              member(10, person("Егоръ"), CensusRole.SON, ref_member=3, age=5),
              member(11, person("Стефанида", "Яковлева"), CensusRole.WIFE, ref_member=4, age=20,
                     comment="«Архипова жена»"),
              ),
            ),
    record_month=Month.MARCH,
    defaults=RecordDefaults(
        status_male=ECON_PEASANT_MALE,
        status_female=ECON_PEASANT_FEMALE,
    ),
    **CONFESSION_LIST,
)
