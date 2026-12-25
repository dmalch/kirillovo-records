# ai: Кириллово: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("anna_pavlovna_nazarova",
       mention("r1:Кириллово/2854-17-14/1920/marriage/65/bride", "anna_pavlovna_nazarova"),
       mention("r1:Кириллово/2854-17-41/1920/marriage/65/bride", "anna_pavlovna_kazakova"))
