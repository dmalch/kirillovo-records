# ai: Кириллово: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Анна Никитична Егорова венчана в 1888 году (брак № 5) с Алексеем Герасимовичем; она же мать
# ai: Гавриила, р. 1890 (№ 17, л. 139об): восприемник там Па[велъ?] Никитинъ Егоровъ, вероятно, её
# ai: брат.
person("anna_nikitichna_egorova",
       mention("r1:Кириллово/182-5-305/1888/marriage/5/bride", "anna_nikitichna_egorova"),
       mention("r1:Кириллово/182-5-305/1890/birth/m17/mother", "anna_nikitichna_malchikova"))
