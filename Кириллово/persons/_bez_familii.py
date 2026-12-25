# ai: Кириллово: какие записи — об одном человеке.
from verso.ru.dsl.persons import different, mention, person

# ai: Пётр Насонович, р. около 1659 (сказка 1719 года, семья 58): старший из предков Мальчиковых,
# ai: кого называют книги.
person("petr_nasonovich",
       mention("r1:Кириллово/350-2-4083/1719/household/58/member1", "petr_nasonovich"))

# ai: Сын Петра Насоновича по сказке 1719 года (семья 58). Феодосий Петрович в ней не назван; сыном
# ai: Петра он считается по отчеству.
person("iov_petrovich",
       mention("r1:Кириллово/350-2-4083/1719/household/58/member2", "iov_petrovich"))

person("jakov_petrovich",
       mention("r1:Кириллово/350-2-4083/1719/household/58/member3", "jakov_petrovich"))

# ai: Давыд (р. около 1754, ум. 1791) — вероятно, сын Феодосия Петровича: связь только по отчеству.
person("david_feodosievich",
       mention("r1:Кириллово/627-298-26/1791/death/m4~май/deceased", "david_feodosievich"))

# ai: Афиноген (р. около 1742, ум. 1802), в книгах — Финоген. Вероятно, сын Феодосия Петровича:
# ai: связь только по отчеству.
person("afinogen_feodosievich",
       mention("r1:Кириллово/627-298-26/1791/death/f1~b/witness1", "afinogen_feodosievich"),
       mention("r1:Кириллово/1049-10-103/1802/death/m9~сент/deceased", "afinogen_feodosievich"))

# ai: Потап назван в записи 1783 года. Вероятно, сын Феодосия Петровича: связь только по отчеству.
person("potap_feodosievich",
       mention("r1:Кириллово/627-298-14/1783/death/f1~июль/witness1", "potap_feodosievich"))

# ai: Феодосий Петрович, ум. 20.09.1805 (смерть, мужская № 22); по отчеству — вероятно, отец Ивана
# ai: Феодосиевича. Свидетель 1770, 1772 и 1799 годов с теми же именем и отчеством — вероятно, он
# ai: же.
person("feodosij_petrovich",
       mention("r1:Кириллово/627-255-11/1770/death/m1/witness2", "feodosij_petrovich"),
       mention("r1:Кириллово/627-255-13/1772/death/m6/witness1", "feodosij_petrovich"),
       mention("r1:Кириллово/1049-10-94/1799/marriage/4~янв/witness1", "feodosij_petrovich"),
       mention("r1:Кириллово/57-6-52/1805/death/m22/deceased", "feodosij_petrovich"))

person("matrona_petrovna",
       mention("r1:Кириллово/57-6-79/1812/death/f4/deceased", "matrona_petrovna"),
       mention("r1:Кириллово/57-6-79/1812/death/f5/deceased", "matrona_petrovna"),
       mention("r1:Кириллово/57-6-79/1812/death/f5~b/deceased", "matrona_petrovna"))

person("petr_tarasovich",
       mention("r1:Кириллово/57-6-79/1812/death/f4/relative1", "petr_tarasovich"),
       mention("r1:Кириллово/57-6-79/1812/death/f5/relative1", "petr_tarasovich"),
       mention("r1:Кириллово/57-6-79/1812/death/f5~b/relative1", "petr_tarasovich"))

person("petr_agafonovich",
       mention("r1:Кириллово/627-298-28/1793/birth/f7~февр/godfather", "petr_agafonovich"),
       mention("r1:Кириллово/627-298-28/1793/birth/m7~февр/godfather", "petr_agafonovich"))

person("savva_alekseevich",
       mention("r1:Кириллово/57-6-76/1811/birth/m79/father", "savva_alekseevich"),
       mention("r1:Кириллово/57-6-76/1811/birth/m79~b/father", "savva_alekseevich"))

person("nikolaj_markovich",
       mention("r1:Кириллово/57-1-395/1817/birth/m130/father", "nikolaj_markovich"),
       mention("r1:Кириллово/57-1-395/1817/birth/f130/father", "nikolaj_markovich"))

person("kirill_vasilevich",
       mention("r1:Кириллово/57-6-96/1818/birth/m84/father", "kirill_vasilevich"),
       mention("r1:Кириллово/57-6-96/1818/birth/f84/father", "kirill_vasilevich"))

person("tihon_alekseevich",
       mention("r1:Кириллово/57-6-96/1818/birth/m137/father", "tihon_alekseevich"),
       mention("r1:Кириллово/57-6-96/1818/birth/f137/father", "tihon_alekseevich"))

# ai: Две записи 1809 года с этим именем не сведены в одну персону: что это один человек, не
# ai: доказано.
different(mention("r1:Кириллово/57-6-68/1809/death/m1/witness1", "anton_kalin"),
          mention("r1:Кириллово/57-6-68/1809/death/f1/witness1", "anton_kalin"))
