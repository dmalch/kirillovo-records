# ai: Кириллово: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("vasilij_nikolaevich_lebedev",
       mention("r1:Кириллово/2854-17-д.10/1922/birth/m_r/father", "vasilij_nikolaevich_lebedev"),
       mention("r1:Кириллово/2854-17-д.10/1922/birth/f_p/father", "vasilij_nikolaevich_lebedev"))

person("marija_pavlovna_lebedeva",
       mention("r1:Кириллово/2854-17-д.10/1922/birth/m_r/mother", "marija_pavlovna_lebedeva"),
       mention("r1:Кириллово/2854-17-д.10/1922/birth/f_p/mother", "marija_pavlovna_lebedeva"))
