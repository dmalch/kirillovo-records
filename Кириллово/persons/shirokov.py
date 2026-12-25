# ai: Кириллово: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("petr_shirokov",
       mention("r1:Кириллово/2854-17-д.10/1922/birth/m_bv/father", "petr_shirokov"),
       mention("r1:Кириллово/2854-17-д.10/1922/birth/m_by/father", "petr_shirokov"))

person("natalja_shirokova",
       mention("r1:Кириллово/2854-17-д.10/1922/birth/m_bv/mother", "natalja_shirokova"),
       mention("r1:Кириллово/2854-17-д.10/1922/birth/m_by/mother", "natalja_shirokova"))
