from verso.ru.dsl import Gender, Month, RecordDefaults, birth, birth_month, birth_records, person

# ai: Выборка первой волны: только записи, где есть Мальчиковы или Янины. ГАПО Р-2854-17-41, альбом Photos «1921 (ГАПО
# ai: Р-2854-17-41)» (pk 3701, 5 кадров) — выборка исполнителя: он просмотрел всю книгу рождений 1921 г. (лл. 167–662) и снял
# ai: только записи Мальчиковых и Яниных (и титул, л. 167); прочитана 27.10.2026; импорта не было. Книга — печатные бланки
# ai: «Книга записей рождения за 19__ год» отдела ЗАГС Спасского уездного исполкома (акт на листе: № и день рождения, место
# ai: рождения, пол, имя и фамилия ребёнка, имена родителей, место жительства, возраст родителей, «который ребёнок … из
# ai: имеющихся в живых», подписи); к сентябрю — разграфлённая от руки тетрадь с двойной нумерацией (14/504 …), три акта на
# ai: странице. За вторую половину ноября и декабрь записей в книге нет (исполнитель). «Юлины», «Кистеневы» и иные
# ai: прозвания исполнитель не искал: в этой книге они могли остаться.
# ai: Возраст родителей — в father_age=/mother_age= (Ф50): 25.11.2026 перенесён из comment= кодмодом
# ai: verso fix-parent-ages, цифры как прочитаны; сомнение («27 (?)», второе прочтение) осталось в comment=.
kirillovo_births_1921 = birth_records(
    "ГАПО",
    "2854",
    "17",
    "41",
    "Кириллово",
    "",
    1921,
    *birth_month(Month.APRIL,
                 birth(126, Gender.MALE, 16, None,
                       child=person("Алексей"),
                       father=person("Владимир", "Матвеев", "Мальчиков"),
                       mother=person("Елена", "Маркова", "Мальчикова"),
                       father_age=30, mother_age=28, comment="Гражданская регистрация (ЗАГС); месяц у корешка — «Апр.», читается неуверенно; четвёртый ребёнок",
                       page="410",
                       reviewed=False),
                 ),
    *birth_month(Month.MAY,
                 birth(150, Gender.MALE, 4, None,
                       child=person("Иван"),
                       father=person("Михаил", "Матвеев", "Мальчиков"),
                       mother=person("Мавра", "Петрова", "Мальчикова"),
                       father_age=32, mother_age=32, comment="Гражданская регистрация (ЗАГС); пятый ребёнок (5 живых?)",
                       page="447",
                       reviewed=False),
                 ),
    *birth_month(Month.JUNE,
                 birth(None, Gender.FEMALE, 6, None,
                       child=person("Елена"),
                       father=person("Константин", None, "Янин", comment="он же: Константин Алексеевич Янин (рожд. 1919 №347, Гоголев Бор)?"),
                       mother=person("Анисья", None, "Янина"),
                       father_age=33, mother_age=33, comment="Гражданская регистрация (ЗАГС); № у корешка не читается; девятый? ребёнок; место жительства — с. Кириллово (в 1919 г. эта чета — Гоголев Бор)",
                       page="494",
                       reviewed=False),
                 ),
    *birth_month(Month.SEPTEMBER,
                 # ai: Василий Маркович Мальчиков и Марфа Игнатьевна (их Иван — 1920 №91, запись перечёркнута)
                 birth(506, Gender.MALE, 19, None,
                       child=person("Михаил"),
                       father=person("Василий", "Марков", "Мальчиков"),
                       mother=person("Марфа", "Игнатьева", "Мальчикова"),
                       father_age=22, mother_age=25, comment="Гражданская регистрация (ЗАГС); № 16/506; второй ребёнок; за неграмотных родителей расписался свидетель",
                       page="646об",
                       reviewed=False),
                 ),
    defaults=RecordDefaults(residence="Кириллово"),
    civil=True,
    # ai: --- Автоматически распознано (Batch OCR ЗАГС, reviewed=False) ---
    # ai: kirillovo-records PR #5 (prelestinka), перенесено 03.12.2026: имена из comment= разнесены по полям person(),
    # ai: фамилия, стоявшая в поле имени, — на своё место; без сверки со сканом (порядок слов и лексикон имён).
    *birth_month(Month.JANUARY,
                 birth(None, Gender.FEMALE, 1, 1,
                       child=person("Александра"),
                       father=person("Тихон", "Семенов", "Зенов"),
                       mother=person(None, comment="не разобрано"),
                       case="д.40", page="л.2", reviewed=False),
                 ),
    *birth_month(Month.AUGUST,
                 birth(None, Gender.MALE, 24, 24,
                       child=person("Николай"),
                       father=person("Николай", None, "Исааков"),
                       mother=person("Пелагея", None, "Исаакова"),
                       case="д.10", page="л.368", reviewed=False),
                 ),
    *birth_month(Month.DECEMBER,
                 birth(None, Gender.MALE, 9, 9,
                       child=person("Алексей"),
                       father=person("Егор", None, "Плешаков"),
                       mother=person("Степанида", None, "Плешакова"),
                       case="д.10", page="л.284", tag="дек", reviewed=False),
                 ),
)
