# ai: Кириллово: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("dmitrij_alekseevich_ikonnikov",
       mention("r1:Кириллово/57-6-91/1816/birth/m111/father", "dmitrij_alekseevich_ikonnikov"),
       mention("r1:Кириллово/57-6-91/1816/birth/f111/father", "dmitrij_alekseevich_ikonnikov"))
