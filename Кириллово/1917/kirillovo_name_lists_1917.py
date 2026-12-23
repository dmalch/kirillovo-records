from verso.ru.dsl import listed_person, name_list_records, person

# ai: «Списки избирателей на выборах в Учредительное собрание», с. Кириллово, 1917 г.
# ai: Источник: ГАТО ф.1068 оп.1 д.1195, 1196 (см. Кириллово/ARCHIVES.md; д.1197 —
# ai: Гоголев Бор). Извлечены только Мальчиковы.
# ai:
# ai: Возраст дан по столбцу «Возраст» источника; год рождения = 1917 − возраст (age
# ai: опущен ⇒ событие рождения не генерируется). Активное избирательное право во
# ai: Всероссийское учредительное собрание имели лица не моложе 20 лет (для
# ai: военнослужащих действующей армии и флота — не моложе 18 лет).
# ai:
# ai: В извлечении две серии нумерации: основной участок (№ 1126–1284) и отдельный
# ai: список с собственной нумерацией (№ 23–33) — вероятно, второе дело (1196).
kirillovo_name_lists_1917 = name_list_records(
    "ГАТО", "1068", "1", "1195", "Кириллово", 1917,
    # ai: --- Основной участок (№ 1126–1284) ---
    listed_person(1126, person("Василий", "Максимов", "Мальчиков"), reviewed=False, age=36),
    listed_person(1127, person("Ксения", "Дмитриева", "Мальчикова"), reviewed=False, age=35),
    listed_person(1138, person("Матвей", "Кузьмин", "Мальчиков"), age=64, reviewed=False),
    listed_person(1139, person("Лукерья", "Степанова", "Мальчикова"), age=65, reviewed=False),
    listed_person(1140, person("Прасковья", "Матвеева", "Мальчикова"), reviewed=False, age=24),
    listed_person(1141, person("Марья", "Петрова", "Мальчикова"), reviewed=False, age=25),
    listed_person(1142, person("Елена", "Маркеева", "Мальчикова"), age=26, reviewed=False),
    listed_person(1143, person("Михаил", "Матвеев", "Мальчиков"), age=27, reviewed=False),
    listed_person(1144, person("Владимир", "Матвеев", "Мальчиков"), age=25,
                  comment="возраст в источнике «2?» (вторая цифра неразборчива); "
                          "год рождения [1892] ⇒ ~25 лет.", reviewed=False),
    listed_person(1145, person("Игнат", "Петров", "Мальчиков"), reviewed=False, age=30,
                  comment="отчество в источнике «Петров», возможно «Михайлович»."),
    listed_person(1146, person("Евдокия", "Иванова", "Мальчикова"), reviewed=False, age=23),
    listed_person(1147, person("Петр", "Кузьмин", "Мальчиков"), reviewed=False,
                  comment="возраст в источнике «89 или 39» (1828 или 1878) — "
                          "неоднозначно, возраст опущен."),
    listed_person(1148, person("Прасковья", "Васильева", "Мальчикова"), reviewed=False, age=33),
    listed_person(1149, person("Петр", "Никитин", "Мальчиков"), age=32, reviewed=False),
    listed_person(1150, person("Василий", "Степанов", "Мальчиков"), age=44, reviewed=False),
    listed_person(1151, person("Прасковья", "Иванова", "Мальчикова"), reviewed=False, age=64),
    listed_person(1152, person("Анна", "Никитова", "Мальчикова"), age=43, reviewed=False),
    listed_person(1153, person("Степан", "Степанов", "Мальчиков"), age=41, reviewed=False),
    listed_person(1154, person("Александра", "Кузьмина", "Мальчикова"), reviewed=False, age=43),
    listed_person(1155, person("Яков", "Васильев", "Мальчиков"), age=24, reviewed=False),
    listed_person(1156, person("Прасковья", "Иванова", "Мальчикова"), age=24, reviewed=False),
    listed_person(1160, person("Павел", "Степанов", "Мальчиков"), age=29, reviewed=False),
    listed_person(1161, person("Надежда", "Андреева", "Мальчикова"), reviewed=False, age=30),
    listed_person(1162, person("Мария", "Леонтьева", "Мальчикова"), reviewed=False, age=36),
    listed_person(1163, person("Григорий", "Степанов", "Мальчиков"), age=37, reviewed=False),
    listed_person(1175, person("Мария", "Ермолаева", "Мальчикова"), age=60, reviewed=False),
    listed_person(1176, person("Наталья", "Васильева", "Мальчикова"), age=24, reviewed=False),
    listed_person(1223, person("Иван", "Михайлов", "Мальчиков"), reviewed=False, age=35),
    listed_person(1224, person("Наталья", "Иванова", "Мальчикова"), reviewed=False, age=32),
    listed_person(1230, person("Иван", "Герасимов", "Мальчиков"), age=44, reviewed=False),
    listed_person(1231, person("Настасья", "Иванова", "Мальчикова"), age=38, reviewed=False),
    listed_person(1232, person("Андрей", "Иванов", "Мальчиков"), reviewed=False, age=20),
    listed_person(1233, person("Евдокия", "Петрова", "Мальчикова"), reviewed=False, age=20),
    listed_person(1238, person("Николай", "Васильев", "Мальчиков"), age=26, reviewed=False),
    listed_person(1239, person("Ольга", "Федорова", "Мальчикова"), age=26, reviewed=False),
    listed_person(1240, person("Василий", "Семенов", "Мальчиков"), age=55, reviewed=False),
    listed_person(1267, person("Герасим", "Яковлев", "Мальчиков"), reviewed=False, age=66),
    listed_person(1268, person("Евдокия", "Карнеева", "Мальчикова"), reviewed=False, age=65),
    listed_person(1269, person("Федор", "Герасимов", "Мальчиков"), reviewed=False, age=31),
    listed_person(1270, person("Мавра", "Иванова", "Мальчикова"), reviewed=False, age=31),
    listed_person(1271, person("Петр", "Герасимов", "Мальчиков"), age=23, reviewed=False),
    listed_person(1272, person("Марфа", "Михайлова", "Мальчикова"), age=23, reviewed=False),
    listed_person(1273, person("Михаил", "Константинов", "Мальчиков"), reviewed=False, age=47),
    listed_person(1274, person("Мария", "Федорова", "Мальчикова"), reviewed=False, age=47),
    listed_person(1279, person("Федосья", "Трафимова", "Мальчикова"), reviewed=False, age=58),
    listed_person(1280, person("Иван", "Семенов", "Мальчиков"), reviewed=False, age=59),
    listed_person(1281, person("Мария", "Иванова", "Мальчикова"), reviewed=False, age=21),
    listed_person(1282, person("Пелагея", "Константинова", "Мальчикова"), reviewed=False, age=32),
    listed_person(1283, person("Иван", "Иванов", "Мальчиков"), reviewed=False, age=27),
    listed_person(1284, person("Александра", "Семенова", "Мальчикова"), reviewed=False, age=26),
    # ai: --- Отдельный список, собственная нумерация (№ 23–33; вероятно д.1196) ---
    listed_person(23, person("Николай", "Петров", "Мальчиков"), reviewed=False, age=55),
    listed_person(24, person("Параскева", "Николаева", "Мальчикова"), reviewed=False, age=23),
    listed_person(30, person("Андрей", "Матвеев", "Мальчиков"), reviewed=False),
    listed_person(31, person("Татьяна", "Иванова", "Мальчикова"), reviewed=False),
    listed_person(32, person("Андрей", "Николаев", "Мальчиков"), reviewed=False),
    listed_person(33, person("Варвара", "Андреева", "Мальчикова"), reviewed=False),
    document_type="Список избирателей на выборах в Учредительное собрание",
    document_type_genitive="Списка избирателей",
    district="Кирилловский участок",
    # ai: Обе серии идут по дворам: муж, жена, дети и снохи подряд (№ 1138–1144 —
    # ai: Матвей Кузьмин, Лукерья Степанова, их дети и снохи; № 30–33 — две пары).
    # ai: На этом `make reconcile` читает соседа по списку как улику родства.
    household_order=True,
)
