from verso.ru.dsl import (Gender, Month, RecordDefaults, death, death_month, death_records, page,
                          person)
from verso.ru.dsl.causes_of_death import ALCOHOL
from verso.ru.dsl.statuses import PEASANT_FEMALE, PEASANT_MALE

# ai: ГАРО ф. 627 оп. 279 д. 56 — МК Сергиевской церкви с. Эммануиловка 1913, ч. 3, последняя запись части (кадр 34
# ai: альбома «Эммануиловка 1913»; номер листа на кадре не виден). Сверено владельцем по кропу 01.12.2026.
emmanuilovka_deaths_1913 = death_records(
    "ГАРО",
    "627",
    "279",
    "56",
    "Эммануиловка",
    "Сергиевская",
    1913,
    *page(
        "?",
        *death_month(
            Month.DECEMBER,
            death(
                11,
                Gender.MALE,
                8,
                10, reviewed=False,
                deceased=person("Степан", "Михайлов", "Мальчиков"),
                age=35,
                cause_of_death=ALCOHOL,
                comment=" дата под вопросом по источнику; МК Эммануиловка 1913 (ГАРО)",
            ),
        ),
    ),
    defaults=RecordDefaults(residence="Эммануиловка", status_male=PEASANT_MALE, status_female=PEASANT_FEMALE),
)

kirillovo_deaths_1913 = emmanuilovka_deaths_1913
