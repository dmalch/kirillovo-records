# ai: Кириллово: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("evdokija_platonovna_kuranova",
       mention("r1:Кириллово/57-6-200/1840/marriage/35/bride", "evdokija_platonovna_kuranova"),
       mention("r1:Кириллово/57-1-427/1851/birth/f81/mother", "evdokija_platonovna_malchikova"))

person("konon_mihajlovich_kuranov",
       mention("r1:Кириллово/57-6-261/1844/birth/m25/godfather", "konon_mihajlovich_kuranov"),
       mention("r1:Кириллово/57-1-425а/1850/birth/m86/godfather", "konon_mihajlovich_kuranov"),
       mention("r1:Кириллово/57-6-430/1853/birth/m12/godfather", "konon_mihajlovich_kuranov"))
