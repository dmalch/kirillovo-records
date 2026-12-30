from verso.ru.dsl import (Gender, Month, RecordDefaults, Relationship, death, death_month,
                          death_records, page, person, relative)
from verso.ru.dsl.causes_of_death import COLIC, CONSUMPTION, NATURAL
from verso.ru.dsl.statuses import ECON_PEASANT_FEMALE, ECON_PEASANT_MALE, HIEREUS, PEASANT_SON

# ai: SELECTIVE EXTRACT: Only Мальчиков-family related entries from 1865 metric book.
# ai: Шифр — ЦГАРМ 57-6-488, по названию альбома и Яндекс.Архиву (обложки среди кадров нет); записи выборочно сверены
# ai: с кадрами альбома 29.12.2026. До того стоял временный шифр, ГАПО 182-5-710.
# ai: No page numbers available in source extract.
# ai: No clergy names recorded in source extract.
# ai: Death #68 (female, Праскева): relative is «вдова солдатка Анисия Петрова Мальчикова» — no relationship type stated.
# ai: Since Анисия is the one reporting and she is a widow, she could be mother; relationship inferred as MOTHER.
# ai: Death #82 (male, Иона): no relative listed. Номер по скану (л. 508об); в импорте стоял № 89.

kirillovo_deaths_1865 = death_records(
    "ЦГАРМ",
    "57",
    "6",
    "488",
    "Кириллово",
    "Казанская церковь",
    1865,
    *death_month(
        Month.NOVEMBER,
        death(
            68,
            Gender.FEMALE,
            30,
            None,
            deceased=person("Праскева"),
            age=15,
            relatives=[relative(person("Анисия", "Петрова", last_name_orig="Мальчикова"), Relationship.MOTHER)],
            cause_of_death=CONSUMPTION,
            comment="Родственница — вдова солдатка; дата погребения не указана в источнике; отношение восстановлено как мать", reviewed=False,
        ),
    ),
    *death_month(
        Month.DECEMBER,
        death(
            82,
            Gender.MALE,
            1,
            None,
            deceased=person("Іона", "Герасимовъ", "Мальчиковъ"),
            age=45,
            cause_of_death=CONSUMPTION,
            comment="Родственник не указан в источнике; дата погребения не указана в источнике",
        ),
    ),
    # ai: Дописано при сплошном проходе (03.10.2026) по оригиналу Яндекс.Архива (сводное дело cffbc917-…)
    *page("?",
          *death_month(Month.MARCH,
                       # ai: Андрей — сын Семена Емельяновича Мальчикова, род. 28.11.1864 (рожд. 1864 м. №121)
                       death(23, Gender.MALE, 18, None,
                             deceased=person("Андрей", status=PEASANT_SON), age="2 мес",
                             relatives=[relative(person("Семенъ", "Емельяновъ", "Мальчиковъ"), Relationship.FATHER)],
                             cause_of_death=COLIC,
                             priest=person("Іоаннъ", "Васильевъ", "Ремезовъ", status=HIEREUS),
                             comment="скан 481; в графе дат одно число",
                             reviewed=False),
                       ),
          ),
    # ai: Вторая волна (07.11.2026): дети дочерей Мальчиковых и Яниных, найдены поиском фамилий мужей по OCR Яндекс.Архива и
    # ai: прочитаны по оригиналам
    *page("?",
          *death_month(Month.DECEMBER,
                       # ai: Ѳедора Емельяновна Мальчикова, жена Ефима Алексеевича Киселева (брак 1839 №17)
                       death(71, Gender.FEMALE, 8, None,
                             deceased=person("Ѳедора", "Емельянова"), age=48,
                             relatives=[relative(person("Еѳимъ", "Алексѣевъ", "Киселевъ"), Relationship.HUSBAND)],
                             cause_of_death=NATURAL,
                             priest=person("Андрей", last_name_orig="Тихонравовъ", status=HIEREUS),
                             comment="скан 497 (ЦГАРМ 57-6-488, Яндекс.Архив cffbc917-…); в графе дат одно число",
                             reviewed=False),
                       ),
          ),
    defaults=RecordDefaults(residence="Кириллово", status_male=ECON_PEASANT_MALE, status_female=ECON_PEASANT_FEMALE),
)
