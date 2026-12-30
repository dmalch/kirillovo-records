# ai: Кириллово: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("evdokija_denisovna_syrtsova",
       mention("r1:Кириллово/57-1-411/1843/marriage/4/bride", "evdokija_denisovna_syrtsova"),
       mention("r1:Кириллово/57-1-415а/1845/birth/m38/mother", "evdokija_denisovna_malchikova"),
       name=Name(maiden="Ларцова", aliases=["Сырцова"]))
