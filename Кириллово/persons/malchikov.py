# ai: Кириллово: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Старший Григорий Иванович, жена Анисья Яковлевна. Отец Василия, р. 1837 (№ 8, мать Параскева
# ai: Яковлева), — не он, а младший тёзка (семья 525 сказки 1834 года, рекрут 1836 года): сказка
# ai: 1850 года пишет Василия его сыном (семья 413, № 7).
person("grigorij_ivanovich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/532/member1", "grigorij_ivanovich_malchikov"),
       mention("r1:Кириллово/57-6-217/1841/death/m14/deceased", "grigorij_ivanovich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member1", "grigorij_ivanovich_malchikov"))

person("ivan_ivanovich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/525/member4", "ivan_ivanovich_malchikov"),
       mention("r1:Кириллово/57-1-411/1843/death/m1/deceased", "ivan_ivanovich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/413/member3", "ivan_ivanovich_malchikov"))

person("andrej_ivanovich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/525/member2", "andrej_ivanovich_malchikov"),
       mention("r1:Кириллово/57-6-181/1838/marriage/49/witness3", "andrej_ivanovich_malchikov"),
       mention("r1:Кириллово/57-6-217/1841/marriage/17/witness2", "andrej_ivanovich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/413/member2", "andrej_ivanovich_malchikov"),
       mention("r1:Кириллово/57-1-427а/1852/death/m53/deceased", "andrej_ivanovich_malchikov"))

person("emeljan_grigorevich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/532/member2", "emeljan_grigorevich_malchikov"),
       mention("r1:Кириллово/57-6-172/1837/birth/f19/godfather", "emeljan_grigorevich_malchikov"),
       mention("r1:Кириллово/57-6-192/1839/marriage/5/witness4", "emeljan_grigorevich_malchikov"),
       mention("r1:Кириллово/57-6-192/1839/marriage/17/relative2", "emeljan_grigorevich_malchikov"),
       mention("r1:Кириллово/57-1-411/1843/marriage/1/witness4", "emeljan_grigorevich_malchikov"),
       mention("r1:Кириллово/57-1-411/1843/marriage/37/witness3", "emeljan_grigorevich_malchikov"),
       mention("r1:Кириллово/57-1-415а/1845/marriage/33/witness3", "emeljan_grigorevich_malchikov"),
       mention("r1:Кириллово/57-1-418/1846/marriage/5/witness2", "emeljan_grigorevich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member2", "emeljan_grigorevich_malchikov"),
       mention("r1:Кириллово/57-1-427а/1852/marriage/11/witness3", "emeljan_grigorevich_malchikov"))

person("iakim_grigorevich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/534/member1", "iakim_grigorevich_malchikov"),
       mention("r1:Кириллово/57-6-172/1837/death/f48/relative1", "iakim_grigorevich_malchikov"),
       mention("r1:Кириллово/57-6-181/1838/birth/m88/father", "iakim_grigorevich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member14", "iakim_grigorevich_malchikov"))

person("adrian_grigorevich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/533/member1", "adrian_grigorevich_malchikov"),
       mention("r1:Кириллово/57-6-172/1837/death/m38/relative1", "adrian_grigorevich_malchikov"),
       mention("r1:Кириллово/57-1-411/1843/marriage/37/witness1", "adrian_grigorevich_malchikov"),
       mention("r1:Кириллово/57-1-411/1843/marriage/41/witness2", "adrian_grigorevich_malchikov"),
       mention("r1:Кириллово/57-6-261/1844/marriage/10/witness3", "adrian_grigorevich_malchikov"),
       mention("r1:Кириллово/57-6-261/1844/marriage/29/witness1", "adrian_grigorevich_malchikov"),
       mention("r1:Кириллово/57-1-425а/1850/marriage/14/witness1", "adrian_grigorevich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member8", "adrian_grigorevich_malchikov"),
       mention("r1:Кириллово/57-1-425/1853/marriage/2/witness3", "adrian_grigorevich_malchikov"),
       mention("r1:Кириллово/57-1-425/1854/marriage/30/witness1", "adrian_grigorevich_malchikov"),
       mention("r1:Кириллово/57-6-397/1856/marriage/28/witness1", "adrian_grigorevich_malchikov"),
       mention("r1:Кириллово/57-6-421б/1858/death/f7/relative1", "adrian_grigorevich_malchikov"),
       mention("r1:Кириллово/57-6-477/1864/marriage/_1/witness1", "adrian_grigorevich_malchikov"))

person("petr_grigorevich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/534/member3", "petr_grigorevich_malchikov"),
       mention("r1:Кириллово/57-6-172/1837/death/f49/relative1", "petr_grigorevich_malchikov"),
       mention("r1:Кириллово/57-6-181/1838/birth/f42/father", "petr_grigorevich_malchikov"),
       mention("r1:Кириллово/57-6-181/1838/birth/m88/godfather", "petr_grigorevich_malchikov"),
       mention("r1:Кириллово/57-1-415а/1845/marriage/33/witness2", "petr_grigorevich_malchikov"),
       mention("r1:Кириллово/57-1-418/1846/marriage/13/witness1", "petr_grigorevich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member16", "petr_grigorevich_malchikov"),
       mention("r1:Кириллово/57-1-425а/1850/birth/m107/father", "petr_grigorevich_malchikov"),
       mention("r1:Кириллово/57-1-427/1851/marriage/15/witness3", "petr_grigorevich_malchikov"),
       mention("r1:Кириллово/57-1-427а/1852/marriage/15/witness2", "petr_grigorevich_malchikov"),
       mention("r1:Кириллово/57-1-425/1853/birth/m30/father", "petr_grigorevich_malchikov"),
       mention("r1:Кириллово/57-1-425/1854/death/m25/deceased", "petr_grigorevich_malchikov"))

person("semen_emeljanovich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/532/member5", "semen_emeljanovich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member6", "semen_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-425а/1850/birth/f98/father", "semen_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-425а/1850/birth/m107/godfather", "semen_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-427/1851/birth/f9/godfather", "semen_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-427а/1852/marriage/28/witness3", "semen_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1853/marriage/1/witness1", "semen_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1853/birth/m30/godfather", "semen_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1853/marriage/25/witness1", "semen_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1853/birth/f113/godfather", "semen_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1854/birth/f34/relative1", "semen_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1854/birth/m59/godfather", "semen_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1854/marriage/30/witness3", "semen_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-6-397/1856/birth/f14/father", "semen_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-6-397/1856/death/f69/relative1", "semen_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-6-421б/1858/marriage/34/witness1", "semen_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-6-457/1862/birth/f57/relative1", "semen_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-6-468а/1863/birth/m95/father", "semen_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-6-477/1864/marriage/_1/witness2", "semen_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-6-477/1864/birth/m121/father", "semen_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-6-488/1865/birth/m9/godfather", "semen_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-6-488/1865/marriage/33/witness1", "semen_emeljanovich_malchikov"),
       mention("r1:Кириллово/182-5-710/1867/marriage/47/witness2", "semen_emeljanovich_malchikov"))

person("emeljan_emeljanovich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/532/member3", "emeljan_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-6-181/1838/birth/m119/godfather", "emeljan_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-6-192/1839/marriage/18/groom", "emeljan_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-6-200/1840/birth/m15/godfather", "emeljan_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-411/1843/birth/f3/father", "emeljan_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-415а/1845/birth/f4/godfather", "emeljan_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-415а/1845/birth/m76/father", "emeljan_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-415а/1845/birth/m83/godfather", "emeljan_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-418/1846/birth/m42/godfather", "emeljan_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-425а/1850/marriage/14/groom", "emeljan_emeljanovich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member3", "emeljan_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-427/1851/birth/m41/father", "emeljan_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1853/birth/f19/father", "emeljan_emeljanovich_malchikov"))

person("dmitrij_emeljanovich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/532/member4", "dmitrij_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-6-261/1844/marriage/29/groom", "dmitrij_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-6-261/1844/birth/f29/godfather", "dmitrij_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-415а/1845/birth/f26/father", "dmitrij_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-415а/1845/birth/f65/godfather", "dmitrij_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-425а/1850/marriage/14/witness4", "dmitrij_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-425а/1850/birth/f46/father", "dmitrij_emeljanovich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member5", "dmitrij_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1853/birth/m62/father", "dmitrij_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1853/death/m35/relative1", "dmitrij_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1854/birth/f64/father", "dmitrij_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1854/birth/f94/godfather", "dmitrij_emeljanovich_malchikov"))

person("evdokim_emeljanovich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/532/member6", "evdokim_emeljanovich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member7", "evdokim_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1853/birth/f79/godfather", "evdokim_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1854/marriage/30/groom", "evdokim_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-6-457/1862/birth/f89/father", "evdokim_emeljanovich_malchikov"))

person("spiridon_emeljanovich_malchikov",
       mention("r1:Кириллово/57-6-200/1840/birth/f40/godfather", "spiridon_emeljanovich_malchikov"))

person("pelageja_semenovna_malchikova",
       mention("r1:Кириллово/57-1-425а/1850/birth/f98/child", "pelageja_semenovna_malchikova"))

person("evdokija_semenovna_malchikova",
       mention("r1:Кириллово/57-6-397/1856/birth/f14/child", "evdokija_semenovna_malchikova"),
       mention("r1:Кириллово/57-6-397/1856/death/f69/deceased", "evdokija_semenovna_malchikova"))

person("matvej_semenovich_malchikov",
       mention("r1:Кириллово/57-6-468а/1863/birth/m95/child", "matvej_semenovich_malchikov"))

person("andrej_semenovich_malchikov",
       mention("r1:Кириллово/57-6-477/1864/birth/m121/child", "andrej_semenovich_malchikov"))

person("nikolaj_vasilevich_malchikov",
       mention("r1:Кириллово/182-5-305/1890/birth/m69/child", "nikolaj_vasilevich_malchikov"),
       mention("r1:Кириллово/1068-1-1195/1917/listed/1238/person", "nikolaj_vasilevich_malchikov"),
       mention("r1:Кириллово/2854-17-10/1922/birth/m484/father", "nikolaj_vasilevich_malchikov"),
       mention("r1:Кириллово/2854-17-13/1926/birth/m82/father", "nikolaj_vasilevich_malchikov"))

person("jakov_vasilevich_malchikov",
       mention("r1:Кириллово/1068-1-1195/1917/listed/1155/person", "jakov_vasilevich_malchikov"),
       mention("r1:Кириллово/2854-17-10/1922/birth/f151/father", "jakov_vasilevich_malchikov"),
       mention("r1:Кириллово/2854-17-13/1925/birth/m138/father", "jakov_vasilevich_malchikov"))

person("fedor_nikolaevich_malchikov",
       mention("r1:Кириллово/2854-17-10/1922/birth/m484/child", "fedor_nikolaevich_malchikov"))

person("aleksej_nikolaevich_malchikov",
       mention("r1:Кириллово/2854-17-13/1926/birth/m82/child", "aleksej_nikolaevich_malchikov"))

person("anisja_jakovlevna_malchikova",
       mention("r1:Кириллово/57-1-425а/1850/death/f5/deceased", "anisja_jakovlevna_malchikova"))

# ai: Отчество: Семёновна в сказке 1850 года, Степановна во всех метриках, где она мать или
# ai: восприемница. Принято «Степановна», второе чтение сохранено как вариант.
person("akilina_stepanovna_malchikova",
       mention("r1:Кириллово/12-1-1768/1850/household/420/member24", "akilina_semenovna_malchikova"),
       mention("r1:Кириллово/57-1-425а/1850/birth/f98/mother", "akilina_stepanovna_malchikova"),
       mention("r1:Кириллово/57-1-427/1851/birth/f20/godmother", "akilina_stepanovna_malchikova"),
       mention("r1:Кириллово/57-1-427/1851/birth/m19/godmother", "akilina_stepanovna_malchikova"),
       mention("r1:Кириллово/57-1-427а/1852/birth/m7/godmother", "akilina_stepanovna_malchikova"),
       mention("r1:Кириллово/57-1-427а/1852/birth/m47/godmother", "akilina_stepanovna_malchikova"),
       mention("r1:Кириллово/57-1-427а/1852/birth/m98/godmother", "akilina_stepanovna_malchikova"),
       mention("r1:Кириллово/57-1-427а/1852/birth/m124/godmother", "akilina_stepanovna_malchikova"),
       mention("r1:Кириллово/57-1-425/1853/birth/f79/godmother", "akilina_stepanovna_malchikova"),
       mention("r1:Кириллово/57-1-425/1854/birth/f34/godmother", "akilina_stepanovna_malchikova"),
       mention("r1:Кириллово/57-1-425/1854/birth/f64/godmother", "akilina_stepanovna_malchikova"),
       mention("r1:Кириллово/57-1-425/1854/birth/m78/godmother", "akilina_stepanovna_malchikova"),
       mention("r1:Кириллово/57-6-397/1856/birth/f14/mother", "akilina_stepanovna_malchikova"),
       mention("r1:Кириллово/57-6-397/1856/birth/m33/godmother", "akilina_stepanovna_malchikova"),
       mention("r1:Кириллово/57-6-397/1856/birth/m44/godmother", "akilina_stepanovna_malchikova"),
       mention("r1:Кириллово/57-6-397/1856/birth/f73/godmother", "akilina_stepanovna_malchikova"),
       mention("r1:Кириллово/57-6-457/1862/birth/f57/godmother", "akilina_stepanovna_malchikova"),
       mention("r1:Кириллово/57-6-457/1862/birth/m90/godmother", "akilina_stepanovna_malchikova"),
       mention("r1:Кириллово/57-6-468а/1863/birth/m95/mother", "akilina_stepanovna_malchikova"),
       mention("r1:Кириллово/57-6-477/1864/birth/m121/mother", "akilina_stepanovna_malchikova"),
       mention("r1:Кириллово/57-6-488/1865/birth/m48/godmother", "akilina_stepanovna_malchikova"),
       name=Name(patronymic="Степановна", aliases=["Семеновна"]))

person("anna_florovna_malchikova",
       mention("r1:Кириллово/182-5-305/1890/birth/m69/mother", "anna_florovna_malchikova"))

person("praskovja_ivanovna_malchikova",
       mention("r1:Кириллово/1068-1-1195/1917/listed/1156/person", "praskovja_ivanovna_malchikova"),
       mention("r1:Кириллово/2854-17-10/1922/birth/f151/mother", "praskovja_ivanovna_malchikova"),
       mention("r1:Кириллово/2854-17-13/1925/birth/m138/mother", "praskovja_ivanovna_malchikova"))

person("olga_fedorovna_janina",
       mention("r1:Кириллово/182-5-305/1891/birth/f37/child", "olga_fedorovna_janina"),
       mention("r1:Кириллово/1068-1-1195/1917/listed/1239/person", "olga_fedorovna_malchikova"),
       mention("r1:Кириллово/2854-17-10/1922/birth/m484/mother", "olga_fedorovna_malchikova"),
       mention("r1:Кириллово/2854-17-13/1926/birth/m82/mother", "olga_fedorovna_malchikova"))

# ai: Муж Марии Ермолаевны. Отец Павла, умершего трёх недель (смерть 1887 № 6), Домники (рождение
# ai: 1891 № 3; умерла в июле того же года, № 63, полугода от роду) и Натальи (рождение 1892 № 40; в
# ai: списке 1917 года под № 1176, рядом с матерью).
person("vasilij_konstantinovich_malchikov",
       mention("r1:Кириллово/182-5-305/1887/death/m6/relative1", "vasilij_konstantinovich_malchikov"),
       mention("r1:Кириллово/182-5-305/1891/birth/f3/father", "vasilij_konstantinovich_malchikov"),
       mention("r1:Кириллово/182-5-305/1891/death/f63/relative1", "vasilij_konstantinovich_malchikov"),
       mention("r1:Кириллово/182-5-305/1892/birth/f40/father", "vasilij_konstantinovich_malchikov"))

person("domnika_vasilevna_malchikova",
       mention("r1:Кириллово/182-5-305/1891/birth/f3/child", "domnika_vasilevna_malchikova"),
       mention("r1:Кириллово/182-5-305/1891/death/f63/deceased", "domnika_vasilevna"))

# ai: Вторая жена Петра Герасимовича: вышла замуж в 1923 году (№ 82, 20 лет, первым браком), мать
# ai: его детей 1924 (№ 592) и 1926 (№ 252) годов. Не путать с Татьяной Ивановной, женой Андрея
# ai: Матвеевича и матерью Ивана, р. 1902 (№ 74): когда он родился, этой не было и года.
person("tatjana_ivanovna_schipkova",
       mention("r1:Кириллово/2854-17-15/1923/marriage/82/bride", "tatjana_ivanovna_schipkova"),
       mention("r1:Кириллово/2854-17-13/1924/birth/f592/mother", "tatjana_ivanovna_malchikova"),
       mention("r1:Кириллово/2854-17-13/1926/birth/f252/mother", "tatjana_ivanovna_malchikova"))

# ai: Иван Герасимович и Анастасия Ивановна венчаны в 1895 году (№ 17), в списке избирателей 1917
# ai: года стоят рядом (№ 1230–1231). Невеста в записи о браке — под девичьей фамилией, её строка в
# ai: списке найдена через мужа.
person("ivan_gerasimovich_malchikov",
       mention("r1:Кириллово/182-5-306/1895/marriage/17/groom", "ivan_gerasimovich_malchikov"),
       mention("r1:Кириллово/1068-1-1195/1917/listed/1230/person", "ivan_gerasimovich_malchikov"))

# ai: Глава семьи 525 в сказке 1834 года; в сказке 1850-го (семья 413) записан умершим в 1834-м.
person("ivan_feodosievich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/525/member1", "ivan_feodosievich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/413/member1", "ivan_feodosievich_malchikov"))

person("varvara_jakovlevna_malchikova",
       mention("r1:Кириллово/12-1-1377/1834/household/533/member5", "varvara_malchikova"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member25", "varvara_jakovlevna_malchikova"))

person("andrej_ionovich_malchikov",
       mention("r1:Кириллово/57-1-425а/1850/death/m47/deceased", "andrej_ionovich_malchikov"))

person("nikita_fedorovich_malchikov",
       mention("r1:Кириллово/57-6-172/1837/birth/m45/child", "nikita_fedorovich_malchikov"))

person("trofim_iakimovich_malchikov",
       mention("r1:Кириллово/57-6-181/1838/birth/m88/child", "trofim_iakimovich_malchikov"))

person("ivan_vasilevich_malchikov",
       mention("r1:Кириллово/57-6-172/1837/death/m45/deceased", "ivan_vasilevich_malchikov"))

person("andrej_konstantinovich_malchikov",
       mention("r1:Кириллово/57-6-217/1841/birth/m64/child", "andrej_konstantinovich_malchikov"),
       mention("r1:Кириллово/57-6-468а/1863/birth/f101/father", "andrej_konstantinovich_malchikov"))

person("andrej_mihajlovich_malchikov",
       mention("r1:Кириллово/57-6-217/1841/birth/m50/child", "andrej_mihajlovich_malchikov"))

person("egor_ionovich_malchikov",
       mention("r1:Кириллово/57-6-217/1841/death/m38/deceased", "egor_ionovich_malchikov"))

person("petr_andreevich_malchikov",
       mention("r1:Кириллово/57-1-411/1843/birth/m37/child", "petr_andreevich_malchikov"))

person("nikolaj_konstantinovich_malchikov",
       mention("r1:Кириллово/57-6-261/1844/birth/m40/child", "nikolaj_konstantinovich_malchikov"),
       mention("r1:Кириллово/182-5-710/1866/marriage/8/groom", "nikolaj_konstantinovich_malchikov"))

person("marfa_andreevna_malchikova",
       mention("r1:Кириллово/57-1-425а/1850/birth/f86/child", "marfa_andreevna_malchikova"),
       mention("r1:Кириллово/182-5-732/1872/birth/f12/mother", "marfa_andreevna_malchikova"),
       mention("r1:Кириллово/182-5-732/1875/birth/m6/mother", "marfa_andreevna_malchikova"),
       mention("r1:Кириллово/57-6-477/1864/marriage/_1/bride", "marfa_andreevna_burlina"))

person("ermolaj_kuzmich_malchikov",
       mention("r1:Кириллово/57-1-415а/1845/birth/m73/child", "ermolaj_kuzmich_malchikov"),
       mention("r1:Кириллово/57-1-418/1846/death/m10/deceased", "ermolaj_kuzmich_malchikov"))

person("vasilij_nikolaevich_malchikov",
       mention("r1:Кириллово/57-1-415а/1845/birth/m38/child", "vasilij_nikolaevich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/412/member7", "vasilij_nikolaevich_malchikov"))

person("ivan_ionovich_malchikov",
       mention("r1:Кириллово/57-1-415а/1845/birth/m20/child", "ivan_ionovich_malchikov"))

person("prokopij_fedorovich_malchikov",
       mention("r1:Кириллово/57-1-418/1846/birth/m56/child", "prokopij_fedorovich_malchikov"))

person("andrej_petrovich_malchikov",
       mention("r1:Кириллово/57-1-425а/1850/birth/m107/child", "andrej_petrovich_malchikov"))

person("grigorij_sofronovich_malchikov",
       mention("r1:Кириллово/57-1-425а/1850/birth/m95/child", "grigorij_sofronovich_malchikov"))

person("maksim_emeljanovich_malchikov",
       mention("r1:Кириллово/57-1-427/1851/birth/m41/child", "maksim_emeljanovich_malchikov"))

person("semen_kuzmich_malchikov",
       mention("r1:Кириллово/57-1-427а/1852/birth/m69/child", "semen_kuzmich_malchikov"))

person("georgij_stepanovich_malchikov",
       mention("r1:Кириллово/57-1-427а/1852/birth/m115/child", "georgij_stepanovich_malchikov"))

person("ivan_dmitrievich_malchikov",
       mention("r1:Кириллово/57-1-425/1853/birth/m62/child", "ivan_dmitrievich_malchikov"),
       mention("r1:Кириллово/57-1-425/1853/death/m35/deceased", "ivan_dmitrievich_malchikov"))

person("vasilij_petrovich_malchikov",
       mention("r1:Кириллово/57-1-425/1853/birth/m30/child", "vasilij_petrovich_malchikov"))

person("prokopij_andreevich_malchikov",
       mention("r1:Кириллово/57-1-425/1853/birth/m21/child", "prokopij_andreevich_malchikov"))

person("david_stepanovich_malchikov",
       mention("r1:Кириллово/57-6-397/1856/birth/m47/child", "david_stepanovich_malchikov"))

person("mihail_vasilevich_malchikov",
       mention("r1:Кириллово/57-6-421б/1858/birth/m101/child", "mihail_vasilevich_malchikov"))

person("pavel_egorovich_malchikov",
       mention("r1:Кириллово/57-6-488/1865/birth/m100/child", "pavel_egorovich_malchikov"))

person("georgij_nikitich_malchikov",
       mention("r1:Кириллово/182-5-300/1882/birth/m38/child", "georgij_nikitich_malchikov"))

person("andrej_nikolaevich_malchikov",
       mention("r1:Кириллово/182-5-305/1889/birth/m76/child", "andrej_nikolaevich_malchikov"))

person("mihail_matveevich_malchikov",
       mention("r1:Кириллово/182-5-305/1890/birth/m46/child", "mihail_matveevich_malchikov"),
       mention("r1:Кириллово/2854-17-13/1924/birth/m248/father", "mihail_matveevich_malchikov"),
       mention("r1:Кириллово/2854-17-13/1925/birth/m287/father", "mihail_matveevich_malchikov"),
       mention("r1:Кириллово/1068-1-1195/1917/listed/1143/person", "mihail_matveevich_malchikov"))

person("grigorij_mihajlovich_malchikov",
       mention("r1:Кириллово/2854-17-13/1924/birth/m248/child", "grigorij_mihajlovich_malchikov"))

person("grigorij_jakovlevich_malchikov",
       mention("r1:Кириллово/2854-17-13/1925/birth/m138/child", "grigorij_jakovlevich_malchikov"))

person("pavel_mihajlovich_malchikov",
       mention("r1:Кириллово/2854-17-13/1925/birth/m287/child", "pavel_mihajlovich_malchikov"))

person("boris_pavlovich_malchikov",
       mention("r1:Кириллово/2854-17-13/1926/birth/m253/child", "boris_pavlovich_malchikov"))

person("ivan_vladimirovich_malchikov",
       mention("r1:Кириллово/2854-17-13/1926/birth/m150/child", "ivan_vladimirovich_malchikov"))

person("mihail_adrianovich_malchikov",
       mention("r1:Кириллово/57-6-172/1837/death/m38/deceased", "mihail_adrianovich_malchikov"),
       mention("r1:Кириллово/12-1-1377/1834/household/533/member4", "mihail_adrianovich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member13", "mihail_adrianovich_malchikov"))

person("nikolaj_stepanovich_malchikov",
       mention("r1:Кириллово/57-6-488/1865/birth/m113/child", "nikolaj_stepanovich_malchikov"),
       mention("r1:Кириллово/182-5-305/1889/death/m21/deceased", "nikolaj_stepanovich_malchikov"))

person("nestor_dmitrievich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/523/member4", "nestor_dmitrievich_malchikov"),
       mention("r1:Кириллово/57-6-172/1837/birth/f82/father", "nestor_dmitrievich_malchikov"),
       mention("r1:Кириллово/57-6-172/1837/birth/f6/godfather", "nestor_dmitrievich_malchikov"),
       mention("r1:Кириллово/57-6-181/1838/birth/f26/godfather", "nestor_dmitrievich_malchikov"),
       mention("r1:Кириллово/57-6-200/1840/marriage/35/witness2", "nestor_dmitrievich_malchikov"),
       mention("r1:Кириллово/57-6-217/1841/birth/m42/godfather", "nestor_dmitrievich_malchikov"),
       mention("r1:Кириллово/57-6-217/1841/marriage/32/witness1", "nestor_dmitrievich_malchikov"),
       mention("r1:Кириллово/57-1-411/1843/marriage/4/witness1", "nestor_dmitrievich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/411/member2", "nestor_dmitrievich_malchikov"))

person("mihail_pavlovich_malchikov",
       mention("r1:Кириллово/57-6-217/1841/death/m86/deceased", "mihail_pavlovich_malchikov"),
       mention("r1:Кириллово/57-6-217/1841/birth/m50/father", "mihail_pavlovich_malchikov"),
       mention("r1:Кириллово/57-6-192/1839/birth/m1/godfather", "mihail_pavlovich_malchikov"),
       mention("r1:Кириллово/57-6-217/1841/marriage/32/groom", "mihail_pavlovich_malchikov"),
       mention("r1:Кириллово/12-1-1377/1834/household/524/member2", "mihail_pavlovich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/412/member2", "mihail_pavlovich_malchikov"))

person("vasilij_gerasimovich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/553/member2", "vasilij_gerasimovich_malchikov"),
       mention("r1:Кириллово/57-6-192/1839/birth/m65/godfather", "vasilij_gerasimovich_malchikov"),
       mention("r1:Кириллово/57-6-261/1844/marriage/2/witness1", "vasilij_gerasimovich_malchikov"),
       mention("r1:Кириллово/57-6-261/1844/marriage/35/groom", "vasilij_gerasimovich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/431/member2", "vasilij_gerasimovich_malchikov"),
       mention("r1:Кириллово/57-6-488/1865/marriage/46/witness3", "vasilij_gerasimovich_malchikov"))

person("vasilij_dmitrievich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/523/member2", "vasilij_dmitrievich_malchikov"),
       mention("r1:Кириллово/57-6-172/1837/death/m45/relative1", "vasilij_dmitrievich_malchikov"),
       mention("r1:Кириллово/57-6-181/1838/marriage/52/witness3", "vasilij_dmitrievich_malchikov"),
       mention("r1:Кириллово/57-6-181/1838/marriage/44/witness4", "vasilij_dmitrievich_malchikov"),
       mention("r1:Кириллово/57-6-200/1840/marriage/1/witness3", "vasilij_dmitrievich_malchikov"),
       mention("r1:Кириллово/57-6-261/1844/marriage/28/witness2", "vasilij_dmitrievich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/411/member3", "vasilij_dmitrievich_malchikov"))

person("fedor_pavlovich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/524/member4", "fedor_pavlovich_malchikov"),
       mention("r1:Кириллово/57-6-172/1837/birth/m45/father", "fedor_pavlovich_malchikov"),
       mention("r1:Кириллово/57-6-200/1840/birth/f4/father", "fedor_pavlovich_malchikov"),
       mention("r1:Кириллово/57-1-418/1846/birth/m56/father", "fedor_pavlovich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/412/member3", "fedor_pavlovich_malchikov"))

person("iona_gerasimovich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/553/member6", "iona_gerasimovich_malchikov"),
       mention("r1:Кириллово/57-6-421б/1858/birth/m101/relative1", "iona_gerasimovich_malchikov"),
       mention("r1:Кириллово/57-6-172/1837/birth/f3/father", "iona_gerasimovich_malchikov"),
       mention("r1:Кириллово/57-6-181/1838/birth/f65/father", "iona_gerasimovich_malchikov"),
       mention("r1:Кириллово/57-1-415а/1845/birth/m20/father", "iona_gerasimovich_malchikov"),
       mention("r1:Кириллово/57-1-425а/1850/birth/f49/father", "iona_gerasimovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1854/birth/f63/father", "iona_gerasimovich_malchikov"),
       mention("r1:Кириллово/57-6-217/1841/death/m38/relative1", "iona_gerasimovich_malchikov"),
       mention("r1:Кириллово/57-1-425а/1850/death/m47/relative1", "iona_gerasimovich_malchikov"),
       mention("r1:Кириллово/57-6-397/1856/death/f46/relative1", "iona_gerasimovich_malchikov"),
       mention("r1:Кириллово/57-6-261/1844/marriage/2/witness2", "iona_gerasimovich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/431/member5", "iona_gerasimovich_malchikov"),
       mention("r1:Кириллово/57-6-488/1865/death/m82/deceased", "iona_gerasimovich_malchikov"))

person("andrej_vasilevich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/553/member3", "andrej_vasilevich_malchikov"),
       mention("r1:Кириллово/57-1-411/1843/birth/m37/father", "andrej_vasilevich_malchikov"),
       mention("r1:Кириллово/57-1-425а/1850/birth/f86/father", "andrej_vasilevich_malchikov"),
       mention("r1:Кириллово/57-6-477/1864/death/f60/relative1", "andrej_vasilevich_malchikov"),
       mention("r1:Кириллово/57-6-261/1844/marriage/2/witness4", "andrej_vasilevich_malchikov"),
       mention("r1:Кириллово/57-1-415а/1845/birth/f42/godfather", "andrej_vasilevich_malchikov"),
       mention("r1:Кириллово/57-1-418/1846/birth/m59/godfather", "andrej_vasilevich_malchikov"),
       mention("r1:Кириллово/57-1-425а/1850/birth/f1/godfather", "andrej_vasilevich_malchikov"),
       mention("r1:Кириллово/57-6-397/1856/marriage/16/witness3", "andrej_vasilevich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/431/member3", "andrej_vasilevich_malchikov"))

person("ilja_pavlovich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/524/member5", "ilja_pavlovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1853/birth/m108/relative1", "ilja_pavlovich_malchikov"),
       mention("r1:Кириллово/57-1-427/1851/birth/f81/father", "ilja_pavlovich_malchikov"),
       mention("r1:Кириллово/57-6-200/1840/marriage/35/groom", "ilja_pavlovich_malchikov"),
       mention("r1:Кириллово/57-1-411/1843/marriage/5/witness2", "ilja_pavlovich_malchikov"),
       mention("r1:Кириллово/57-6-261/1844/birth/f38/godfather", "ilja_pavlovich_malchikov"),
       mention("r1:Кириллово/57-6-261/1844/marriage/51/witness2", "ilja_pavlovich_malchikov"),
       mention("r1:Кириллово/57-1-415а/1845/birth/m21/godfather", "ilja_pavlovich_malchikov"),
       mention("r1:Кириллово/57-1-415а/1845/marriage/8/witness2", "ilja_pavlovich_malchikov"),
       mention("r1:Кириллово/57-1-418/1846/birth/f73/godfather", "ilja_pavlovich_malchikov"),
       mention("r1:Кириллово/57-1-425а/1850/birth/m25/godfather", "ilja_pavlovich_malchikov"),
       mention("r1:Кириллово/57-1-425а/1850/birth/m116/godfather", "ilja_pavlovich_malchikov"),
       mention("r1:Кириллово/57-1-427а/1852/marriage/36/witness2", "ilja_pavlovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1854/marriage/28/witness2", "ilja_pavlovich_malchikov"),
       mention("r1:Кириллово/57-6-397/1856/birth/m43/godfather", "ilja_pavlovich_malchikov"),
       mention("r1:Кириллово/57-6-468а/1863/marriage/11/witness1", "ilja_pavlovich_malchikov"),
       mention("r1:Кириллово/57-6-468а/1863/marriage/32/witness1", "ilja_pavlovich_malchikov"),
       mention("r1:Кириллово/57-6-488/1865/birth/m100/godfather", "ilja_pavlovich_malchikov"),
       mention("r1:Кириллово/57-6-488/1865/marriage/12/witness1", "ilja_pavlovich_malchikov"),
       mention("r1:Кириллово/182-5-710/1866/marriage/9/witness4", "ilja_pavlovich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/412/member5", "ilja_pavlovich_malchikov"))

person("kuzma_adrianovich_malchikov_1823",
       mention("r1:Кириллово/12-1-1377/1834/household/533/member2", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-6-261/1844/birth/m25/father", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-1-415а/1845/birth/m73/father", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-1-425а/1850/birth/m86/father", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1853/birth/m12/father", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-6-457/1862/birth/f35/father", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-6-477/1864/birth/f37/father", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-1-418/1846/death/m10/relative1", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-6-397/1856/death/m47/relative1", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-6-421б/1858/death/f55/relative1", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-6-217/1841/marriage/17/groom", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-1-415а/1845/birth/m76/godfather", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-1-425а/1850/marriage/14/witness3", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-1-427/1851/birth/f13/godfather", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-1-427/1851/birth/m41/godfather", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-1-427а/1852/marriage/32/witness3", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-1-427а/1852/marriage/20/witness4", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-1-427а/1852/marriage/52/witness4", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1853/birth/f11/godfather", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1853/birth/m90/godfather", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1854/birth/f10/godfather", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-6-397/1856/birth/m100/godfather", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-6-421б/1858/marriage/26/witness2", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-6-421б/1858/marriage/20/witness3", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-6-457/1862/marriage/17/witness1", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member9", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-1-411/1843/birth/f3/godfather", "kuzma_adrianovich_malchikov"))

person("stepan_ivanovich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/525/member10", "stepan_ivanovich_malchikov"),
       mention("r1:Кириллово/57-1-418/1846/marriage/5/groom", "stepan_ivanovich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/413/member8", "stepan_ivanovich_malchikov"),
       name=Name(surname="Мальчиков", aliases=["Малчиков"]))

person("nikolaj_pavlovich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/524/member6", "nikolaj_pavlovich_malchikov"),
       mention("r1:Кириллово/57-1-415а/1845/birth/m38/father", "nikolaj_pavlovich_malchikov"),
       mention("r1:Кириллово/57-1-411/1843/marriage/4/groom", "nikolaj_pavlovich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/412/member6", "nikolaj_pavlovich_malchikov"))

person("grigorij_vasilevich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/523/member3", "grigorij_vasilevich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/411/member4", "grigorij_vasilevich_malchikov"))

person("konstantin_ivanovich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/525/member11", "konstantin_ivanovich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/413/member9", "konstantin_ivanovich_malchikov"))

person("andrej_grigorevich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/525/member6", "andrej_grigorevich_malchikov"),
       mention("r1:Кириллово/57-1-425/1853/birth/m21/father", "andrej_grigorevich_malchikov"),
       mention("r1:Кириллово/57-6-397/1856/birth/m55/father", "andrej_grigorevich_malchikov"),
       mention("r1:Кириллово/57-6-421б/1858/birth/f20/father", "andrej_grigorevich_malchikov"),
       mention("r1:Кириллово/57-6-397/1856/death/m46/relative1", "andrej_grigorevich_malchikov"),
       mention("r1:Кириллово/57-1-427/1851/marriage/15/witness1", "andrej_grigorevich_malchikov"),
       mention("r1:Кириллово/57-1-427а/1852/marriage/11/groom", "andrej_grigorevich_malchikov"),
       mention("r1:Кириллово/57-6-421б/1858/birth/m74/godfather", "andrej_grigorevich_malchikov"),
       mention("r1:Кириллово/182-5-710/1866/marriage/7/witness1", "andrej_grigorevich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/413/member5", "andrej_grigorevich_malchikov"))

person("karp_vasilevich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/553/member4", "karp_vasilevich_malchikov"),
       mention("r1:Кириллово/57-1-427а/1852/birth/f45/godfather", "karp_vasilevich_malchikov"),
       mention("r1:Кириллово/57-1-425/1853/birth/m34/godfather", "karp_vasilevich_malchikov"),
       mention("r1:Кириллово/57-1-425/1853/birth/f111/godfather", "karp_vasilevich_malchikov"),
       mention("r1:Кириллово/57-1-425/1853/birth/m105/godfather", "karp_vasilevich_malchikov"),
       mention("r1:Кириллово/57-6-397/1856/birth/m74/godfather", "karp_vasilevich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/431/member4", "karp_vasilevich_malchikov"),
       mention("r1:Кириллово/57-6-477/1864/death/m73/deceased", "karp_vasilevich_malchikov"),
       mention("r1:Кириллово/57-6-397/1856/marriage/16/groom", "karp_vasilevich_malchikov"))

person("nikita_grigorevich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/525/member7", "nikita_grigorevich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/413/member6", "nikita_grigorevich_malchikov"))

person("petr_iakimovich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/534/member2", "petr_iakimovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1853/birth/f11/father", "petr_iakimovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1854/birth/f10/father", "petr_iakimovich_malchikov"),
       mention("r1:Кириллово/57-6-397/1856/birth/m100/father", "petr_iakimovich_malchikov"),
       mention("r1:Кириллово/57-6-477/1864/birth/f58/father", "petr_iakimovich_malchikov"),
       mention("r1:Кириллово/57-6-488/1865/birth/f41/father", "petr_iakimovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1853/death/f22/relative1", "petr_iakimovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1853/birth/m108/godfather", "petr_iakimovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1853/marriage/1/groom", "petr_iakimovich_malchikov"),
       mention("r1:Кириллово/57-6-421б/1858/marriage/18/witness3", "petr_iakimovich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member15", "petr_iakimovich_malchikov"))

person("grigorij_ivanovich_malchikov_1813",
       mention("r1:Кириллово/12-1-1377/1834/household/525/member5", "grigorij_ivanovich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/413/member4", "grigorij_ivanovich_malchikov"),
       mention("r1:Кириллово/57-6-172/1837/birth/m8/father", "grigorij_ivanovich_malchikov"))

person("nikita_kuzmich_malchikov",
       mention("r1:Кириллово/57-6-261/1844/birth/m25/child", "nikita_kuzmich_malchikov"),
       mention("r1:Кириллово/182-5-300/1882/birth/m38/father", "nikita_kuzmich_malchikov"),
       mention("r1:Кириллово/182-5-305/1889/birth/m33/father", "nikita_kuzmich_malchikov"),
       mention("r1:Кириллово/57-6-468а/1863/marriage/40/groom", "nikita_kuzmich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member10", "nikita_kuzmich_malchikov"))

person("matvej_kuzmich_malchikov",
       mention("r1:Кириллово/57-1-425а/1850/birth/m86/child", "matvej_kuzmich_malchikov"),
       mention("r1:Кириллово/182-5-305/1890/birth/m46/father", "matvej_kuzmich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member11", "matvej_kuzmich_malchikov"),
       mention("r1:Кириллово/1068-1-1195/1917/listed/1138/person", "matvej_kuzmich_malchikov"))

person("stepan_emeljanovich_malchikov",
       mention("r1:Кириллово/57-1-415а/1845/birth/m76/child", "stepan_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-6-488/1865/birth/m113/father", "stepan_emeljanovich_malchikov"),
       mention("r1:Кириллово/57-6-477/1864/marriage/_1/groom", "stepan_emeljanovich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member4", "stepan_emeljanovich_malchikov"))

person("vasilij_stepanovich_malchikov",
       mention("r1:Кириллово/182-5-305/1891/marriage/14/groom", "vasilij_stepanovich_malchikov"),
       mention("r1:Кириллово/182-5-306/1896/birth/f68/father", "vasilij_stepanovich_malchikov"),
       mention("r1:Кириллово/1068-1-1195/1917/listed/1150/person", "vasilij_stepanovich_malchikov"))

person("stepan_stepanovich_malchikov",
       mention("r1:Кириллово/182-5-306/1895/marriage/16/groom", "stepan_stepanovich_malchikov"),
       mention("r1:Кириллово/182-5-306/1896/birth/f69/father", "stepan_stepanovich_malchikov"),
       mention("r1:Кириллово/1068-1-1195/1917/listed/1153/person", "stepan_stepanovich_malchikov"))

person("grigorij_stepanovich_malchikov",
       mention("r1:Кириллово/182-5-306/1896/birth/f69/godfather", "grigorij_stepanovich_malchikov"),
       mention("r1:Кириллово/2854-17-10/1922/birth/f365/father", "grigorij_stepanovich_malchikov"),
       mention("r1:Кириллово/2854-17-13/1925/birth/f107/father", "grigorij_stepanovich_malchikov"),
       mention("r1:Кириллово/1068-1-1195/1917/listed/1163/person", "grigorij_stepanovich_malchikov"))

person("pavel_stepanovich_malchikov",
       mention("r1:Кириллово/182-5-305/1887/birth/m33/child", "pavel_stepanovich_malchikov"),
       mention("r1:Кириллово/2854-17-10/1922/birth/f432/father", "pavel_stepanovich_malchikov"),
       mention("r1:Кириллово/2854-17-13/1924/birth/f625/father", "pavel_stepanovich_malchikov"),
       mention("r1:Кириллово/2854-17-13/1926/birth/m253/father", "pavel_stepanovich_malchikov"),
       mention("r1:Кириллово/1068-1-1195/1917/listed/1160/person", "pavel_stepanovich_malchikov"))

# ai: В списке избирателей 1917 года — № 1176, «Наталья Васильева», 24 года; перед ней, под № 1175,
# ai: «Мария Ермолаева», 60 лет: так зовут мать в её записи о рождении 1892 года.
person("natalja_vasilevna_malchikova",
       mention("r1:Кириллово/182-5-305/1892/birth/f40/child", "natalja_vasilevna_malchikova"),
       mention("r1:Кириллово/1068-1-1195/1917/listed/1176/person", "natalja_vasilevna_malchikova"))

# ai: В списке избирателей 1917 года — № 1175, «Мария Ермолаева», 60 лет, рядом (№ 1176) дочь
# ai: Наталья, р. 1892. Мать Домники (рождение 1891 № 3) — она же: тот же муж, Василий
# ai: Константинович. Наталья родилась в августе 1892 года (№ 40, год сверен по скану), и список
# ai: 1917 года даёт то же: Домника (январь 1891) и Наталья рождены через полтора года.
person("marija_ermolaevna_malchikova",
       mention("r1:Кириллово/182-5-305/1892/birth/f40/mother", "marija_ermolaevna_malchikova"),
       mention("r1:Кириллово/1068-1-1195/1917/listed/1175/person", "marija_ermolaevna_malchikova"),
       mention("r1:Кириллово/182-5-305/1891/birth/f3/mother", "marija_ermolaevna_malchikova"))

# ai: В списке избирателей 1917 года Пётр Герасимов, 23 года, и Марфа Михайлова, 23 года, стоят
# ai: рядом (№ 1271–1272): это родители ребёнка, рождённого в 1923 году (№ 93). В 1923 году он
# ai: развёлся с Марфой Михайловной, урождённой Пялкиной (29 лет), и вторым браком женился на
# ai: Татьяне Ивановне Щипковой (№ 82, 29 лет — столько же выходит и по списку 1917 года); от неё
# ai: дети 1924 (№ 592) и 1926 (№ 252) годов.
person("petr_gerasimovich_malchikov",
       mention("r1:Кириллово/2854-17-12/1923/birth/f93/father", "petr_gerasimovich_malchikov"),
       mention("r1:Кириллово/1068-1-1195/1917/listed/1271/person", "petr_gerasimovich_malchikov"),
       mention("r1:Кириллово/2854-17-15/1923/marriage/82/groom", "petr_gerasimovich_malchikov"),
       mention("r1:Кириллово/2854-17-13/1924/birth/f592/father", "petr_gerasimovich_malchikov"),
       mention("r1:Кириллово/2854-17-13/1926/birth/f252/father", "petr_gerasimovich_malchikov"))

person("marfa_mihajlovna_malchikova",
       mention("r1:Кириллово/2854-17-12/1923/birth/f93/mother", "marfa_mihajlovna_malchikova"),
       mention("r1:Кириллово/1068-1-1195/1917/listed/1272/person", "marfa_mihajlovna_malchikova"))

# ai: В списке избирателей 1917 года — № 1240, «Василий Семенов», 55 лет; рядом, под № 1238, сын
# ai: Николай, р. 1890, у которого отец в записи — Василий Семёнович.
person("vasilij_semenovich_malchikov",
       mention("r1:Кириллово/182-5-305/1890/birth/m69/father", "vasilij_semenovich_malchikov"),
       mention("r1:Кириллово/1068-1-1195/1917/listed/1240/person", "vasilij_semenovich_malchikov"))

person("andrej_matveevich_malchikov",
       mention("r1:Кириллово/182-5-307/1902/birth/m74/father", "andrej_matveevich_malchikov"),
       mention("r1:Кириллово/1068-1-1195/1917/listed/30/person", "andrej_matveevich_malchikov"))

person("ivan_andreevich_malchikov_1902",
       mention("r1:Кириллово/182-5-307/1902/birth/m74/child", "ivan_andreevich_malchikov"),
       mention("r1:Кириллово/2854-17-15/1923/marriage/73/groom", "ivan_andreevich_malchikov"))

person("ivan_andreevich_malchikov_1856",
       mention("r1:Кириллово/57-6-397/1856/birth/m55/child", "ivan_andreevich_malchikov"),
       mention("r1:Кириллово/57-6-397/1856/death/m46/deceased", "ivan_andreevich_malchikov"))

person("vassa_savelevna_malchikova",
       mention("r1:Кириллово/57-6-172/1837/birth/f82/mother", "vassa_savelevna_malchikova"))

person("agafja_ivanovna_malchikova",
       mention("r1:Кириллово/12-1-1768/1850/household/412/member10", "agafja_ivanovna_malchikova"))

person("ksenija_vasilevna_malchikova",
       mention("r1:Кириллово/12-1-1377/1834/household/534/member5", "ksenija_malchikova"),
       mention("r1:Кириллово/57-6-181/1838/birth/f42/mother", "ksenija_vasilevna_malchikova"),
       mention("r1:Кириллово/57-1-425а/1850/birth/m107/mother", "ksenija_vasilevna_malchikova"),
       mention("r1:Кириллово/57-1-425/1853/birth/m30/mother", "ksenija_vasilevna_malchikova"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member33", "ksenija_vasilevna_malchikova"))

person("praskovja_jakovlevna_malchikova",
       mention("r1:Кириллово/57-6-172/1837/birth/m8/mother", "praskovja_jakovlevna_malchikova"))

person("akilina_romanovna_malchikova",
       mention("r1:Кириллово/12-1-1768/1850/household/431/member10", "akilina_romanovna_malchikova"),
       mention("r1:Кириллово/57-6-172/1837/birth/f3/mother", "akilina_romanovna_malchikova"),
       mention("r1:Кириллово/57-6-181/1838/birth/f65/mother", "akilina_romanovna_malchikova"),
       mention("r1:Кириллово/57-1-415а/1845/birth/m20/mother", "akilina_romanovna_malchikova"),
       mention("r1:Кириллово/57-1-425а/1850/birth/f49/mother", "akilina_romanovna_malchikova"),
       mention("r1:Кириллово/57-1-425/1854/birth/f63/mother", "akilina_romanovna_malchikova"))

person("irina_grigorevna_malchikova",
       mention("r1:Кириллово/57-6-192/1839/marriage/18/bride", "irina_grigorevna_ragozhihina"),
       mention("r1:Кириллово/57-1-411/1843/birth/f3/mother", "irina_grigorevna_malchikova"),
       mention("r1:Кириллово/57-1-415а/1845/birth/m76/mother", "irina_grigorevna_malchikova"))

person("pelageja_ivanovna_malchikova",
       mention("r1:Кириллово/57-6-200/1840/birth/f4/mother", "pelageja_ivanovna_malchikova"),
       mention("r1:Кириллово/57-1-418/1846/birth/m56/mother", "pelageja_ivanovna_malchikova"))

person("praskovja_ermolaevna_malchikova",
       mention("r1:Кириллово/12-1-1768/1850/household/431/member7", "praskovja_ermolaevna_malchikova"),
       mention("r1:Кириллово/57-1-411/1843/birth/m37/mother", "praskovja_ermolaevna_malchikova"),
       mention("r1:Кириллово/57-1-425а/1850/birth/f86/mother", "praskovja_ermolaevna_malchikova"))

person("pelageja_mihajlovna_malchikova",
       mention("r1:Кириллово/57-6-217/1841/marriage/17/bride", "pelageja_mihajlovna_kuranova"),
       mention("r1:Кириллово/57-6-261/1844/birth/m25/mother", "pelageja_mihajlovna_malchikova"),
       mention("r1:Кириллово/57-1-415а/1845/birth/m73/mother", "pelageja_mihajlovna_malchikova"),
       mention("r1:Кириллово/57-1-425а/1850/birth/m86/mother", "pelageja_mihajlovna_malchikova"),
       mention("r1:Кириллово/57-1-425/1853/birth/m12/mother", "pelageja_mihajlovna_malchikova"),
       mention("r1:Кириллово/57-6-421б/1858/death/f55/deceased", "pelageja_mihajlovna_malchikova"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member29", "pelageja_mihajlovna_malchikova"))

person("feodora_ivanovna_malchikova",
       mention("r1:Кириллово/57-1-425а/1850/marriage/14/bride", "feodora_ivanovna_bubenchikova"),
       mention("r1:Кириллово/57-1-427/1851/birth/m41/mother", "feodora_ivanovna_malchikova"),
       mention("r1:Кириллово/57-1-425/1853/birth/f19/mother", "feodora_ivanovna_malchikova"))

person("anisja_petrovna_malchikova",
       mention("r1:Кириллово/57-1-415а/1845/marriage/33/bride", "anisja_petrovna_spirjaeva"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member31", "anisja_petrovna_malchikova"),
       mention("r1:Кириллово/57-1-427а/1852/birth/m69/mother", "anisja_petrovna_malchikova"),
       mention("r1:Кириллово/57-1-425/1854/birth/f94/mother", "anisja_petrovna_malchikova"),
       mention("r1:Кириллово/57-6-488/1865/death/f68/relative1", "anisja_petrovna_malchikova"))

person("akilina_ivanovna_malchikova",
       mention("r1:Кириллово/57-1-427а/1852/marriage/11/bride", "akilina_ivanovna_dunaeva"),
       mention("r1:Кириллово/57-1-425/1853/birth/m21/mother", "akilina_ivanovna_malchikova"),
       mention("r1:Кириллово/57-6-397/1856/birth/m55/mother", "akilina_ivanovna_malchikova"),
       mention("r1:Кириллово/57-6-421б/1858/birth/f20/mother", "akilina_ivanovna_malchikova"))

person("anna_jakovlevna_malchikova",
       mention("r1:Кириллово/57-1-427а/1852/birth/m115/mother", "anna_jakovlevna_malchikova"),
       mention("r1:Кириллово/57-6-397/1856/birth/m47/mother", "anna_jakovlevna_malchikova"))

person("pelageja_andreevna_malchikova",
       mention("r1:Кириллово/57-6-457/1862/birth/f35/mother", "pelageja_andreevna_malchikova"),
       mention("r1:Кириллово/57-6-477/1864/birth/f37/mother", "pelageja_andreevna_malchikova"))

person("aleksandra_petrovna_malchikova",
       mention("r1:Кириллово/57-6-421б/1858/birth/m101/mother", "aleksandra_petrovna_malchikova"))

person("ksenija_zinovevna_malchikova",
       mention("r1:Кириллово/57-6-457/1862/birth/f89/mother", "ksenija_zinovevna_malchikova"))

person("matrona_andreevna_malchikova",
       mention("r1:Кириллово/182-5-305/1889/birth/f19/mother", "matrona_andreevna_malchikova"),
       mention("r1:Кириллово/182-5-305/1890/birth/m18/mother", "matrona_andreevna_malchikova"),
       mention("r1:Кириллово/182-5-305/1890/death/f57/deceased", "matrona_andreevna_malchikova"))

person("darja_nikitichna_malchikova",
       mention("r1:Кириллово/182-5-300/1882/birth/m38/mother", "darja_nikitichna_malchikova"))

person("anna_mihajlovna_malchikova",
       mention("r1:Кириллово/182-5-305/1887/birth/f66/mother", "anna_mihajlovna_malchikova"),
       mention("r1:Кириллово/182-5-305/1889/birth/m76/mother", "anna_mihajlovna_malchikova"))

# ai: Невеста 1891 года — Анна Никитина Макушина, 17 лет, первым браком (л. 91об); мать в рождении
# ai: 1896 года (№ 68, л. 182об) — жена того же Василия Степановича, фамилия в записи не указана.
# ai: Мать в рождении 1890 года (№ 17) — другая женщина, жена Алексея Герасимовича, урождённая
# ai: Егорова: `anna_nikitichna_egorova`.
person("anna_nikitichna_malchikova",
       mention("r1:Кириллово/182-5-305/1891/marriage/14/bride", "anna_nikitichna_makushina"),
       mention("r1:Кириллово/182-5-306/1896/birth/f68/mother", "anna_nikitichna_malchikova"),
       mention("r1:Кириллово/1068-1-1195/1917/listed/1152/person", "anna_nikitichna_malchikova"))

person("aleksej_gerasimovich_malchikov",
       mention("r1:Кириллово/182-5-305/1888/marriage/5/groom", "aleksej_gerasimovich_malchikov"),
       mention("r1:Кириллово/182-5-305/1890/birth/m17/father", "aleksej_gerasimovich_malchikov"),
       mention("r1:Кириллово/182-5-305/1891/death/m40/relative1", "aleksej_gerasimovich_malchikov"))

# ai: Крещён в 1890 году (№ 17), умер 8 мая 1891 года (№ 40), 1 года, от коклюша. Отец в записи о
# ai: смерти — «Алексей Герасимов Мальчиковъ», тот же, что в записи о рождении.
person("gavriil_alekseevich_malchikov",
       mention("r1:Кириллово/182-5-305/1890/birth/m17/child", "gavriil_alekseevich_malchikov"),
       mention("r1:Кириллово/182-5-305/1891/death/m40/deceased", "gavriil_alekseevich_malchikov"))

person("mihail_petrovich_malchikov",
       mention("r1:Кириллово/12-1-1768/1850/household/420/member17", "mihail_petrovich_malchikov"),
       mention("r1:Кириллово/182-5-305/1889/birth/f19/father", "mihail_petrovich_malchikov"),
       mention("r1:Кириллово/182-5-305/1890/birth/m18/father", "mihail_petrovich_malchikov"),
       mention("r1:Кириллово/182-5-305/1889/death/f9/relative1", "mihail_petrovich_malchikov"),
       mention("r1:Кириллово/182-5-305/1890/death/m11/relative1", "mihail_petrovich_malchikov"),
       mention("r1:Кириллово/182-5-305/1890/death/f57/relative1", "mihail_petrovich_malchikov"))

person("aleksandra_egorovna_malchikova",
       mention("r1:Кириллово/2854-17-13/1926/birth/f60/mother", "aleksandra_egorovna_malchikova"))

person("evdokija_ivanovna_malchikova",
       mention("r1:Кириллово/2854-17-12/1923/birth/m126/mother", "evdokija_ivanovna_malchikova"),
       mention("r1:Кириллово/2854-17-13/1925/birth/f419/mother", "evdokija_ivanovna_malchikova"))

person("elena_markovna_malchikova",
       mention("r1:Кириллово/2854-17-13/1926/birth/m150/mother", "elena_markovna_malchikova"),
       mention("r1:Кириллово/1068-1-1195/1917/listed/1142/person", "elena_markovna_malchikova"))

person("vladimir_matveevich_malchikov",
       mention("r1:Кириллово/2854-17-13/1926/birth/m150/father", "vladimir_matveevich_malchikov"),
       mention("r1:Кириллово/1068-1-1195/1917/listed/1144/person", "vladimir_matveevich_malchikov"))

person("mavra_petrovna_malchikova",
       mention("r1:Кириллово/2854-17-13/1925/birth/m287/mother", "mavra_petrovna_malchikova"))

# ai: Жена Андрея Матвеевича: в списке избирателей 1917 года (№ 31) стоит рядом с ним. Невеста 1923
# ai: года, Татьяна Ивановна Щипкова (№ 82, 20 лет, р. около 1903), — другая: матерью в 1902 году
# ai: она быть не могла. См. `tatjana_ivanovna_schipkova`.
person("tatjana_ivanovna_malchikova",
       mention("r1:Кириллово/182-5-307/1902/birth/m74/mother", "tatjana_ivanovna_malchikova"),
       mention("r1:Кириллово/1068-1-1195/1917/listed/31/person", "tatjana_ivanovna_malchikova"))

person("dmitrij_davidovich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/523/member1", "dmitrij_davidovich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/411/member1", "dmitrij_davidovich_malchikov"))

person("pavel_davidovich_malchikov",
       mention("r1:Кириллово/12-1-1377/1834/household/524/member1", "pavel_davidovich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/412/member1", "pavel_davidovich_malchikov"))

person("agrippina_semenovna_malchikova",
       mention("r1:Кириллово/12-1-1377/1834/household/532/member8", "agrippina_malchikova"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member18", "agrippina_semenovna_malchikova"))

person("marija_alekseevna_malchikova",
       mention("r1:Кириллово/57-6-172/1837/birth/m45/godmother", "marija_alekseevna_malchikova"))

person("glikerija_stepanovna_malchikova",
       mention("r1:Кириллово/182-5-305/1890/birth/m46/mother", "glikerija_stepanovna_malchikova"),
       mention("r1:Кириллово/1068-1-1195/1917/listed/1139/person", "glikerija_stepanovna_malchikova"))

person("anastasija_leontievna_malchikova",
       mention("r1:Кириллово/57-6-468а/1863/birth/f101/mother", "anastasija_leontievna_malchikova"))

person("marina_agapitovna_malchikova",
       mention("r1:Кириллово/57-1-425/1853/marriage/1/bride", "marina_agapitovna_lapshina"),
       mention("r1:Кириллово/57-1-425/1853/birth/f11/mother", "marina_agapitovna_malchikova"),
       mention("r1:Кириллово/57-1-425/1854/birth/f10/mother", "marina_agapitovna_malchikova"),
       mention("r1:Кириллово/57-6-397/1856/birth/m100/mother", "marina_agapitovna_malchikova"),
       mention("r1:Кириллово/57-6-477/1864/birth/f58/mother", "marina_agapitovna_malchikova"),
       mention("r1:Кириллово/57-6-488/1865/birth/f41/mother", "marina_agapitovna_malchikova"))

person("varvara_ivanovna_malchikova",
       mention("r1:Кириллово/57-6-261/1844/marriage/29/bride", "varvara_ivanovna_parshikova"),
       mention("r1:Кириллово/57-1-415а/1845/birth/f26/mother", "varvara_ivanovna_malchikova"),
       mention("r1:Кириллово/57-1-425а/1850/birth/f46/mother", "varvara_ivanovna_malchikova"),
       mention("r1:Кириллово/57-1-425/1853/birth/m62/mother", "varvara_ivanovna_malchikova"))

person("praskovja_malchikova",
       mention("r1:Кириллово/12-1-1377/1834/household/524/member7", "praskovja_malchikova"))

person("ekaterina_malchikova_1776",
       mention("r1:Кириллово/12-1-1377/1834/household/553/member11", "ekaterina_malchikova"))

person("ekaterina_malchikova_1781",
       mention("r1:Кириллово/12-1-1377/1834/household/525/member12", "ekaterina_malchikova"))

person("irina_malchikova",
       mention("r1:Кириллово/12-1-1377/1834/household/525/member14", "irina_malchikova"))

person("gerasim_fedorovich_malchikov",
       mention("r1:Кириллово/57-1-393/1814/birth/m80/father", "gerasim_fedorovich_malchikov"),
       mention("r1:Кириллово/57-6-172/1837/marriage/30/relative1", "gerasim_fedorovich_malchikov"))

# ai: Р. 29.01.1837 (№ 8); в сказке 1850 года — 14 лет, сын младшего Григория Ивановича; отец
# ai: Михаила, р. 1858 (№ 101).
person("vasilij_grigorevich_malchikov_1837",
       mention("r1:Кириллово/12-1-1768/1850/household/413/member7", "vasilij_grigorevich_malchikov"),
       mention("r1:Кириллово/57-6-172/1837/birth/m8/child", "vasilij_grigorevich_malchikov"),
       mention("r1:Кириллово/57-6-421б/1858/birth/m101/father", "vasilij_grigorevich_malchikov"))

person("fedor_grigorevich_malchikov",
       mention("r1:Кириллово/57-1-415а/1845/marriage/12/witness3", "fedor_grigorevich_malchikov"))

person("sofron_dmitrievich_malchikov",
       mention("r1:Кириллово/57-1-425а/1850/birth/m95/father", "sofron_dmitrievich_malchikov"))

person("jakov_stepanovich_malchikov",
       mention("r1:Кириллово/57-6-477/1864/marriage/20/groom", "jakov_stepanovich_malchikov"))

person("petr_nikitich_malchikov",
       mention("r1:Кириллово/182-5-307/1902/marriage/35/groom", "petr_nikitich_malchikov"),
       mention("r1:Кириллово/1068-1-1195/1917/listed/1149/person", "petr_nikitich_malchikov"))

person("ivan_semenovich_malchikov",
       mention("r1:Кириллово/182-5-734/1878/marriage/18/witness2", "ivan_semenovich_malchikov"))

person("semen_maksimovich_malchikov",
       mention("r1:Кириллово/2854-17-13/1926/birth/f60/father", "semen_maksimovich_malchikov"))

person("stepan_mihajlovich_malchikov_1850",
       mention("r1:Кириллово/57-1-425а/1850/birth/m127/father", "stepan_mihajlovich_malchikov"),
       mention("r1:Кириллово/57-1-427а/1852/birth/m115/father", "stepan_mihajlovich_malchikov"),
       mention("r1:Кириллово/57-6-397/1856/birth/m47/father", "stepan_mihajlovich_malchikov"),
       mention("r1:Кириллово/57-1-425а/1850/birth/m37/godfather", "stepan_mihajlovich_malchikov"),
       mention("r1:Кириллово/57-1-427а/1852/marriage/23/witness1", "stepan_mihajlovich_malchikov"))

person("praskovja_ivanovna_malchikova_1887",
       mention("r1:Кириллово/182-5-305/1887/birth/m33/mother", "praskovja_ivanovna_malchikova"))

person("ekaterina_grigorevna_malchikova",
       mention("r1:Кириллово/12-1-1377/1834/household/534/member4", "ekaterina_malchikova"),
       mention("r1:Кириллово/57-6-181/1838/birth/m88/mother", "ekaterina_grigorevna_malchikova"),
       mention("r1:Кириллово/57-1-411/1843/birth/f3/godmother", "ekaterina_grigorevna_malchikova"),
       mention("r1:Кириллово/57-1-415а/1845/birth/m76/godmother", "ekaterina_grigorevna_malchikova"),
       mention("r1:Кириллово/57-1-425/1853/birth/f19/godmother", "ekaterina_grigorevna_malchikova"))

person("konstantin_kuzmich_malchikov",
       mention("r1:Кириллово/57-6-217/1841/birth/m64/father", "konstantin_kuzmich_malchikov"),
       mention("r1:Кириллово/57-6-421б/1858/birth/f8/relative1", "konstantin_kuzmich_malchikov"),
       mention("r1:Кириллово/57-6-261/1844/birth/m40/father", "konstantin_kuzmich_malchikov"),
       mention("r1:Кириллово/57-6-181/1838/birth/f40/godfather", "konstantin_kuzmich_malchikov"),
       mention("r1:Кириллово/57-1-411/1843/birth/m29/godfather", "konstantin_kuzmich_malchikov"),
       mention("r1:Кириллово/57-1-427а/1852/marriage/11/witness1", "konstantin_kuzmich_malchikov"),
       mention("r1:Кириллово/57-6-397/1856/marriage/50/witness1", "konstantin_kuzmich_malchikov"))

person("kuzma_adrianovich_malchikov_1825",
       mention("r1:Кириллово/12-1-1377/1834/household/533/member3", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-1-415а/1845/marriage/33/groom", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member12", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-1-427а/1852/birth/m69/father", "kuzma_adrianovich_malchikov"),
       mention("r1:Кириллово/57-1-425/1854/birth/f94/father", "kuzma_adrianovich_malchikov"))

person("egor_konstantinovich_malchikov",
       mention("r1:Кириллово/57-6-397/1856/marriage/28/groom", "egor_konstantinovich_malchikov"),
       mention("r1:Кириллово/57-6-488/1865/birth/m100/father", "egor_konstantinovich_malchikov"))

person("ivan_kuzmich_malchikov",
       mention("r1:Кириллово/57-1-425/1853/birth/m12/child", "ivan_kuzmich_malchikov"))

person("nikolaj_petrovich_malchikov",
       mention("r1:Кириллово/57-6-397/1856/birth/m100/child", "nikolaj_petrovich_malchikov"),
       mention("r1:Кириллово/182-5-305/1887/birth/f66/father", "nikolaj_petrovich_malchikov"),
       mention("r1:Кириллово/182-5-305/1889/birth/m76/father", "nikolaj_petrovich_malchikov"))

person("feodosija_ionovna_malchikova",
       mention("r1:Кириллово/57-1-425а/1850/birth/f49/child", "feodosija_ionovna_malchikova"),
       mention("r1:Кириллово/12-1-1768/1850/household/431/member13", "feodosija_ionovna_malchikova"))

person("evdokija_andreevna_malchikova",
       mention("r1:Кириллово/12-1-1768/1850/household/431/member8", "evdokija_andreevna_malchikova"),
       mention("r1:Кириллово/57-6-477/1864/death/f60/deceased", "evdokija_andreevna_malchikova"))

person("tatjana_petrovna_malchikova",
       mention("r1:Кириллово/57-1-425/1853/birth/f11/child", "tatjana_petrovna_malchikova"),
       mention("r1:Кириллово/57-1-425/1853/death/f22/deceased", "tatjana_petrovna_malchikova"))

person("marina_ionovna_malchikova",
       mention("r1:Кириллово/57-1-425/1854/birth/f63/child", "marina_ionovna_malchikova"),
       mention("r1:Кириллово/57-6-397/1856/death/f46/deceased", "marina_ionovna_malchikova"))

person("aleksandra_mihajlovna_malchikova",
       mention("r1:Кириллово/182-5-305/1889/birth/f19/child", "aleksandra_mihajlovna_malchikova"),
       mention("r1:Кириллово/182-5-305/1889/death/f9/deceased", "aleksandra_mihajlovna"))

person("stepan_mihajlovich_malchikov_1890",
       mention("r1:Кириллово/182-5-305/1890/birth/m18/child", "stepan_mihajlovich_malchikov"),
       mention("r1:Кириллово/182-5-305/1890/death/m11/deceased", "stepan_mihajlovich_malchikov"))

person("feodosija_adrianovna_malchikova",
       mention("r1:Кириллово/12-1-1377/1834/household/533/member7", "feodosija_adrianovna_malchikova"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member27", "feodosija_adrianovna_malchikova"))

person("justina_adrianovna_malchikova",
       mention("r1:Кириллово/12-1-1377/1834/household/533/member6", "justina_adrianovna_malchikova"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member26", "justina_adrianovna_malchikova"))

person("elena_petrovna_malchikova",
       mention("r1:Кириллово/57-6-181/1838/birth/f42/child", "elena_petrovna_malchikova"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member35", "elena_petrovna_malchikova"))

person("evdokija_emeljanovna_malchikova",
       mention("r1:Кириллово/57-1-411/1843/birth/f3/child", "evdokija_emeljanovna_malchikova"),
       mention("r1:Кириллово/12-1-1768/1850/household/420/member20", "evdokija_emeljanovna_malchikova"))

person("praskovja_kuzminichna_malchikova",
       mention("r1:Кириллово/12-1-1768/1850/household/420/member32", "praskovja_kuzminichna_malchikova"),
       mention("r1:Кириллово/57-6-488/1865/death/f68/deceased", "praskovja"))
