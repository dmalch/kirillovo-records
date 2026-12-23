from verso.ru.dsl import Gender, Month, RecordDefaults, birth, birth_month, birth_records, person
from verso.ru.dsl.statuses import (MAIDEN, PEASANT_FEMALE, PEASANT_MALE, SOLDIER,
                                   ZHONKA)

# ai: Выборка первой волны: только записи, где есть Мальчиковы или Янины (и дети их замужних дочерей). ГАПО 182-5-306, альбом
# ai: Photos «1893 (ГАПО 182-5-306)» (pk 1204, 54 кадра, файлы по листам; по имени файлов кадры идут не по листам: в Verso
# ai: «кадр13» = л. 2, «кадр24» = л. 2об, «кадр37» = л. 3об, «кадр47» = л. 4об, «кадр50» … «кадр54» = лл. 5об–9об, «кадр3» …
# ai: «кадр12» = лл. 10об–19об, «кадр14» = л. 20об; кадры «л.2об.», «л.3», «л.3об.», «л.4», «л.4об.», «л.5» — отдельные
# ai: снимки страниц тех же разворотов), ч. 1 — лл. 1об–20об, 63 муж. / 63 жен., прочитана целиком 25.10.2026; импорта не
# ai: было. Листы смяты и надорваны. Левой страницы л. 1об (первые записи января) в наборе нет; на правой (кадр «л.2») среди
# ai: восприемников — «…Сырцева» и «Михаилъ Ивановъ Курановъ и законная жена его Анна Матвѣевна Ма[льчикова]» (брак 1892
# ai: №5), детей не прочесть. Родители — на левой странице, восприемники — на правой. Крестили свящ. Александр Васильев
# ai: Писарев и Василий Георгиевич Кутин. Григорьевичи Мальчиковы — «Юлины», Янины — «Сырцевы».
kirillovo_births_1893 = birth_records(
    "ГАПО",
    "182",
    "5",
    "306",
    "Кириллово",
    "Казанская церковь",
    1893,
    *birth_month(Month.JANUARY,
                 # ai: Николай Михайлович Янин («Сырцевъ»); восприемник — брат Егор Михайлович
                 birth(8, Gender.FEMALE, 29, 30,
                       child=person("Анна"),
                       father=person("Николай", "Михайловъ", "Сырцевъ", comment="он же: Николай Михайлович Янин"),
                       mother=person("Стефанида", "Васильева", comment="отчество у края («Ва…»)"),
                       god_parent1=person("Егоръ", "Михайловъ", "Сырцевъ", comment="он же: Егор Михайлович Янин"),
                       god_parent2=person("Александра", "Сергѣева", "Сырцова", status=ZHONKA, comment="она же: жена Матвея Матвеевича Янина (урожд. Ладыгина)?"),
                       page="2об",
                       reviewed=False),
                 ),
    *birth_month(Month.FEBRUARY,
                 # ai: Степан Васильевич Мальчиков («Юлинъ»), запасный рядовой; восприемник — брат Семен Васильевич
                 birth(13, Gender.MALE, 19, 20,
                       child=person("Іоаннъ"),
                       father=person("Стефанъ", "Васильевъ", "Юлинъ", status=SOLDIER, comment="«запасный рядовой»; он же: Степан Васильевич Мальчиков"),
                       mother=person("Матрона", "Ѳеодосіева"),
                       god_parent1=person("Семенъ", "Васильевъ", "Юлинъ", comment="он же: Семен Васильевич Мальчиков"),
                       god_parent2=person(None, "Семенова", "Юлина", status=ZHONKA, comment="имя читается неуверенно («Мавра»? — Матрона Семеновна, жена Гавриила Васильевича?)"),
                       page="4об",
                       reviewed=False),
                 ),
    *birth_month(Month.MARCH,
                 # ai: мать — Мария Михайловна (Янина? как в 1886–1889); восприемник — Петр Михайлович Янин («Сырцевъ»)
                 birth(17, Gender.FEMALE, 12, 13,
                       child=person("Марія"),
                       father=person("Егоръ", "Аникѣевъ", "Засимовъ", comment="имя и начало отчества в дыре листа"),
                       mother=person("Марія", "Михайлова", comment="она же: Мария Михайловна Янина?"),
                       god_parent1=person("Петръ", "Михайловъ", "Сырцевъ", comment="он же: Петр Михайлович Янин"),
                       god_parent2=person("Дарія", None, "Акилева", status=ZHONKA, comment="отчество и фамилия читаются неуверенно"),
                       page="5об",
                       reviewed=False),
                 ),
    *birth_month(Month.JUNE,
                 # ai: Герасим Яковлевич Мальчиков
                 birth(28, Gender.MALE, 11, 12,
                       child=person("Петръ"),
                       father=person("Герасимъ", "Яковлевъ", "Мальчиковъ"),
                       mother=person("Евдокія", "Кирѣева", comment="в 1890 — «Кириллова»"),
                       god_parent1=person("Михаилъ", "Васильевъ", "Силуяновъ"),
                       god_parent2=person("Анастасія", "Кирѣева", "Галушкина", status=MAIDEN, comment="фамилия читается неуверенно"),
                       page="9об",
                       reviewed=False),
                 # ai: восприемник — Федор Климентович Мальчиков
                 birth(36, Gender.MALE, 27, 28,
                       child=person("Павелъ"),
                       father=person("Григорій", "Трофимовъ", "Щетининъ"),
                       mother=person("Параскева", "Иванова", comment="отчество у края; в 1892 — «Матвѣева»"),
                       god_parent1=person("Ѳеодоръ", "Климовъ", "Мальчиковъ"),
                       god_parent2=person("Варвара", "Трофимова", "Щетинина", status=MAIDEN),
                       page="10об",
                       reviewed=False),
                 ),
    *birth_month(Month.JULY,
                 # ai: Матвей Козьмич Мальчиков, запасный рядовой; восприемница — его дочь Анна Матвеевна, жена Михаила
                 # ai: Ивановича Куранова (брак 1892 №5)
                 birth(39, Gender.MALE, 9, 10,
                       child=person("Владиміръ"),
                       father=person("Матвѣй", "Косьминъ", "Мальчиковъ", status=SOLDIER, comment="«запасный рядовой»"),
                       mother=person("Гликерія", "Степанова"),
                       god_parent1=person("Гавріилъ", "Стефановъ", "Широковъ", status=SOLDIER, comment="«запасный рядовой»"),
                       god_parent2=person("Анна", "Матвѣева", "Куранова", status=ZHONKA, comment="она же: Анна Матвеевна Мальчикова"),
                       page="11об",
                       reviewed=False),
                 # ai: восприемник — Иван Герасимович Мальчиков
                 birth(40, Gender.MALE, 13, 17,
                       child=person("Михаилъ"),
                       father=person("Василій", "Константиновъ", "Ширкинъ", comment="над фамилией надписано «Кочетковъ»"),
                       mother=person("Наталія", "Тимоѳеева"),
                       god_parent1=person("Иванъ", "Герасимовъ", "Мальчиковъ"),
                       god_parent2=person("Евдокія", "Филиппова", "Куранова", status=MAIDEN),
                       page="12об",
                       reviewed=False),
                 ),
    *birth_month(Month.AUGUST,
                 # ai: Василий Леонтьевич Белов и вторая жена Татьяна Васильевна Фильшина (брак 1892 №2); восприемница —
                 # ai: Евдокия Васильевна Мальчикова, сестра его первой жены
                 birth(43, Gender.MALE, 15, 15,
                       child=person("Андрей"),
                       father=person("Василій", "Леонтіевъ", "Бѣловъ"),
                       mother=person("Татіана", "Васильева", comment="имя у края («Та…»)"),
                       god_parent1=person("Александръ", None, "Бѣловъ", comment="отчество не разобрано («…овъ»)"),
                       god_parent2=person("Евдокія", "Васильева", "Мальчикова", status=ZHONKA),
                       page="13об",
                       reviewed=False),
                 ),
    *birth_month(Month.SEPTEMBER,
                 # ai: восприемник — Михаил Константинович Мальчиков
                 birth(54, Gender.MALE, 19, 20,
                       child=person("Іоаннъ"),
                       father=person("Иванъ", "Стефановъ", "Широковъ"),
                       mother=person("Евдокія", None, comment="отчество не записано"),
                       god_parent1=person("Михаилъ", "Константиновъ", "Мальчиковъ"),
                       god_parent2=person("Ѳеодосія", "Иванова", "Ѳетисова", status=ZHONKA),
                       page="15об",
                       reviewed=False),
                 ),
    *birth_month(Month.DECEMBER,
                 # ai: Михаил Васильевич Мальчиков («Юлинъ»)
                 birth(63, Gender.FEMALE, 19, 20,
                       child=person("Анастасія"),
                       father=person("Михаилъ", "Васильевъ", "Юлинъ", comment="он же: Михаил Васильевич Мальчиков"),
                       mother=person("Пелагія", "Тимоѳеева"),
                       god_parent1=person("Василій", "Степановъ", "Егоровъ", comment="фамилия читается неуверенно"),
                       god_parent2=person("Параскева", "Дементіева", "Ковалькова", status=MAIDEN),
                       page="19об",
                       reviewed=False),
                 ),
    defaults=RecordDefaults(residence="Кириллово", status_male=PEASANT_MALE, status_female=PEASANT_FEMALE),
)
