# Verlustrechnung für FERT-47 · Alle sechs Schutzoptionen

**Rechenstand 28.10.2026 · drei Jahre · vor dem Übungsbefund**

Für Tabelle 2 im Beitrag lesen Sie bei „Verbleibender Verlust“ jeweils die sechs Zeilen mit **40 Euro je Stunde** im Hauptfall und im Stressfall. Die Spalten **Mittelwert** und **ES95** enthalten die Eurobeträge auf vier Nachkommastellen gerundet. Für die Kosten in Tabelle 1 benötigen Sie die Spalte **Mehrkosten** bei 40 Euro je Stunde im Abschnitt „Arbeit innerhalb der bezahlten Zeit“.

## Welche Annahmen liegen der Rechnung zugrunde?

Nach einem Ransomware-Angriff kann die Schicht sich nicht mehr anmelden und keine Aufträge mehr freigeben. Datensicherungen und benötigte Konfigurationen stehen zur Verfügung. Die Ausfallzeit beginnt mit dem Alarm. Die Rechnung betrachtet die anschließende Wiederherstellung, nicht die Zeit bis zur Entdeckung des Angriffs.

- **O0** steht für den Bestand. Die erwartete Zahl der Störungen in drei Jahren beträgt hier 0,3078698211 im Hauptfall und 0,8 im Stressfall. Bei der angenommenen Poisson-Verteilung kann es in einem Verlauf keine, eine oder mehrere Störungen geben. Die beiden Fälle werden nicht miteinander gewichtet.
- **O1** verstärkt den Zugriffsschutz in der Cloud und vor Ort. Für jährlich 144 Fernwartungsaufträge sind je fünf zusätzliche Minuten und für weitere 144 je zwei Minuten vorgesehen. Im ersten Abrechnungsfall passt die Arbeit in die bereits bezahlte Zeit. Im zweiten löst jeder Auftrag einen weiteren 45-Minuten-Block zu 71,25 Euro aus. Das kostet in drei Jahren zusätzlich 61.560 Euro und betrifft auch O4 und O5.
- **O2** umfasst zusätzliche Tests der Anmeldung und der Auftragssoftware sowie eine jährliche Übergabe- und Funktionsprobe mit dem externen Vorfallsdienst. Der Betrieb testet im Beispiel vierteljährlich statt halbjährlich. Für die zusätzlichen Aufträge fallen 11.970 Euro an, dazu 124 interne Stunden. Bei 40 Euro je Stunde ergibt das 16.930 Euro Mehrkosten. Die Rechnung unterstellt, dass die Vorsorge die Wahrscheinlichkeit eines funktionsfähigen Wiederanlaufs verändert.
- **O3** erhöht die Versicherungssummen von einer auf zwei Millionen Euro je Fall und von zwei auf vier Millionen Euro je Jahr. Die Mehrkosten bestehen aus 1.760,01 Euro zusätzlicher Prämie einschließlich Steuer und 31 internen Arbeitsstunden.
- **O4** verbindet O1 und O2. Für das gemeinsame Entscheidungsregister und die Priorisierung fallen acht Arbeitsstunden nur einmal an. **O5** ergänzt O4 um die höheren Versicherungssummen.

Der interne Stundensatz von 40 Euro ist ein gerundeter Beispielwert für 47 Beschäftigte mit je 1.600 Stunden pro Jahr und einem Personalaufwand von 2.950.000 Euro. Die Varianten mit 35 und 45 Euro verändern auch die Bewertung der internen Arbeit im Schadenfall. Alle Beträge sind nominal und nicht abgezinst.

## Wie hoch ist die Versicherungszahlung?

Für alle Optionen gelten 500 Euro Selbstbehalt, bei Betriebsunterbrechung zusätzlich ein zeitlicher Selbstbehalt von acht Stunden, der hier in Geld verrechnet wird. Für Vertragsstrafen gilt eine gesonderte Grenze von 250.000 Euro je Fall und Jahr. Die Rechnung zieht vom Schaden die Hälfte des vertraglich begrenzten Anspruchs ab. Diese Hälfte ist ein angenommener Auszahlungsanteil, keine Eintrittswahrscheinlichkeit.

Bei 40 Euro je Stunde bleibt schon der höchste Jahresanspruch im Bestand unter der Grenze für einen einzelnen Versicherungsfall. Deshalb ändern die höheren Summen in diesen Verläufen die Zahlung nicht. Die beobachteten Höchstwerte sind keine theoretischen Schadenobergrenzen.

## So lesen Sie die Tabellen

Für jeden Häufigkeitsfall wurden zwei Läufe mit jeweils 150.000 Dreijahresverläufen gemeinsam ausgewertet (Startwerte 20260826 und 20260827). Die Optionen beruhen auf denselben Zufallsziehungen. Das erleichtert den direkten Vergleich. Alle Kennzahlen beziehen sich auf die gemeinsame Stichprobe von 300.000 Verläufen je Fall.

- **P95 und P99** sind die 95- und 99-Prozent-Quantile der verbleibenden Verluste nach Versicherungszahlung, ohne Schutzkosten. **ES95 und ES99** sind die Mittelwerte der teuersten fünf bzw. ein Prozent aller Verläufe.
- **Kosten** sind die berücksichtigten Auszahlungen zuzüglich der bewerteten internen Stunden. **Mehrkosten** beziehen sich auf O0. Gemeinsame, nicht bezifferte Bestandskosten sind darin nicht enthalten.
- **Nettonutzen** ist die Verlustminderung gegenüber O0 abzüglich der Mehrkosten. **P(NB > 0)** gibt den Anteil der Verläufe mit positivem Nettonutzen zwischen 0 und 1 an. Das **Nutzen-Kosten-Verhältnis (BCR)** teilt die mittlere Verlustminderung durch die Mehrkosten. Für O0 ist es wegen der fehlenden Mehrkosten nicht definiert.
- Die Detailtabellen verwenden den Punkt als Dezimalzeichen. Geldwerte sind in Euro angegeben. Der interne Stundensatz steht in der ersten Spalte.

## Ergänzende Ergebnisse bei 40 Euro je Stunde

| Kennzahl in Euro | Hauptfall | Stressfall |
|---|---:|---:|
| Größte jährliche Summe vertraglicher Ansprüche O0 (EUR) | 525030.79379437 | 783704.75799866 |
| Größte ES95-Abweichung zwischen den beiden Simulationsläufen über alle Optionen (EUR) | 211.14038719 | 548.72121468 |
| O2 mittlere Verlustminderung / Kosten-Break-even bei gleicher Wirkung (EUR) | 1026.97888582 | 2659.13178382 |
| O2 ES95-Minderung (EUR) | 11509.27568569 | 16712.35371157 |
| Zusätzliche Kosten O4 gegenüber O2 (EUR) | 47956.45 | 47956.45 |
| Zusätzliche ES95-Minderung O4 gegenüber O2 (EUR) | 4335.98989279 | 7055.78356297 |

## Hauptfall

### Verbleibender Verlust

| €/h | Option | Mittelwert | P95 | P99 | ES95 | ES99 |
| --- | --- | --- | --- | --- | --- | --- |
| 35 | O0 | 6000.3390 | 33459.3199 | 65266.5416 | 53410.3451 | 87833.8387 |
| 35 | O1 | 4837.2424 | 28648.0813 | 59663.7205 | 48062.7547 | 81517.2589 |
| 35 | O2 | 4976.6025 | 25615.1451 | 51510.0222 | 41938.0358 | 71781.7404 |
| 35 | O3 | 6000.3390 | 33459.3199 | 65266.5416 | 53410.3451 | 87833.8387 |
| 35 | O4 | 4014.9613 | 22922.7976 | 46202.7651 | 37623.7857 | 66069.7891 |
| 35 | O5 | 4014.9613 | 22922.7976 | 46202.7651 | 37623.7857 | 66069.7891 |
| 40 | O0 | 6029.9881 | 33608.0489 | 65520.0353 | 53629.5754 | 88182.6608 |
| 40 | O1 | 4861.1541 | 28777.9202 | 59893.0396 | 48260.0601 | 81838.0378 |
| 40 | O2 | 5003.0092 | 25755.0004 | 51695.5170 | 42120.2997 | 72071.0650 |
| 40 | O3 | 6029.9881 | 33608.0489 | 65520.0353 | 53629.5754 | 88182.6608 |
| 40 | O4 | 4036.2671 | 23010.6832 | 46411.2279 | 37784.3098 | 66335.7657 |
| 40 | O5 | 4036.2671 | 23010.6832 | 46411.2279 | 37784.3098 | 66335.7657 |
| 45 | O0 | 6059.6372 | 33757.5216 | 65786.5589 | 53849.1431 | 88531.8058 |
| 45 | O1 | 4885.0657 | 28894.8821 | 60148.3711 | 48457.7146 | 82159.0877 |
| 45 | O2 | 5029.4160 | 25889.3792 | 51886.4080 | 42303.2197 | 72360.5574 |
| 45 | O3 | 6059.6372 | 33757.5216 | 65786.5589 | 53849.1431 | 88531.8058 |
| 45 | O4 | 4057.5729 | 23098.7191 | 46579.4286 | 37945.1846 | 66601.9639 |
| 45 | O5 | 4057.5729 | 23098.7191 | 46579.4286 | 37945.1846 | 66601.9639 |

### Arbeit innerhalb der bezahlten Zeit

| €/h | Option | Kosten | Auszahlungen | Stunden | Mehrkosten | Mittlerer Nettonutzen | P(NB > 0) | BCR |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 35 | O0 | 36531.4800 | 35796.4800 | 21.0000 | 0.0000 | 0.0000 | 0.0000 | — |
| 35 | O1 | 83355.9300 | 72456.9300 | 311.4000 | 46824.4500 | -45661.3534 | 0.0039 | 0.0248 |
| 35 | O2 | 52841.4800 | 47766.4800 | 145.0000 | 16310.0000 | -15286.2635 | 0.0251 | 0.0628 |
| 35 | O3 | 39376.4900 | 37556.4900 | 52.0000 | 2845.0100 | -2845.0100 | 0.0000 | 0.0000 |
| 35 | O4 | 99385.9300 | 84426.9300 | 427.4000 | 62854.4500 | -60869.0723 | 0.0033 | 0.0316 |
| 35 | O5 | 102230.9400 | 86186.9400 | 458.4000 | 65699.4600 | -63714.0823 | 0.0028 | 0.0302 |
| 40 | O0 | 36636.4800 | 35796.4800 | 21.0000 | 0.0000 | 0.0000 | 0.0000 | — |
| 40 | O1 | 84912.9300 | 72456.9300 | 311.4000 | 48276.4500 | -47107.6160 | 0.0036 | 0.0242 |
| 40 | O2 | 53566.4800 | 47766.4800 | 145.0000 | 16930.0000 | -15903.0211 | 0.0244 | 0.0607 |
| 40 | O3 | 39636.4900 | 37556.4900 | 52.0000 | 3000.0100 | -3000.0100 | 0.0000 | 0.0000 |
| 40 | O4 | 101522.9300 | 84426.9300 | 427.4000 | 64886.4500 | -62892.7290 | 0.0029 | 0.0307 |
| 40 | O5 | 104522.9400 | 86186.9400 | 458.4000 | 67886.4600 | -65892.7390 | 0.0025 | 0.0294 |
| 45 | O0 | 36741.4800 | 35796.4800 | 21.0000 | 0.0000 | 0.0000 | 0.0000 | — |
| 45 | O1 | 86469.9300 | 72456.9300 | 311.4000 | 49728.4500 | -48553.8785 | 0.0034 | 0.0236 |
| 45 | O2 | 54291.4800 | 47766.4800 | 145.0000 | 17550.0000 | -16519.7788 | 0.0235 | 0.0587 |
| 45 | O3 | 39896.4900 | 37556.4900 | 52.0000 | 3155.0100 | -3155.0100 | 0.0000 | 0.0000 |
| 45 | O4 | 103659.9300 | 84426.9300 | 427.4000 | 66918.4500 | -64916.3857 | 0.0027 | 0.0299 |
| 45 | O5 | 106814.9400 | 86186.9400 | 458.4000 | 70073.4600 | -68071.3957 | 0.0023 | 0.0286 |

### Zusätzlicher Zeitblock

| €/h | Option | Kosten | Auszahlungen | Stunden | Mehrkosten | Mittlerer Nettonutzen | P(NB > 0) | BCR |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 35 | O0 | 36531.4800 | 35796.4800 | 21.0000 | 0.0000 | 0.0000 | 0.0000 | — |
| 35 | O1 | 144915.9300 | 134016.9300 | 311.4000 | 108384.4500 | -107221.3534 | 0.0003 | 0.0107 |
| 35 | O2 | 52841.4800 | 47766.4800 | 145.0000 | 16310.0000 | -15286.2635 | 0.0251 | 0.0628 |
| 35 | O3 | 39376.4900 | 37556.4900 | 52.0000 | 2845.0100 | -2845.0100 | 0.0000 | 0.0000 |
| 35 | O4 | 160945.9300 | 145986.9300 | 427.4000 | 124414.4500 | -122429.0723 | 0.0002 | 0.0160 |
| 35 | O5 | 163790.9400 | 147746.9400 | 458.4000 | 127259.4600 | -125274.0823 | 0.0002 | 0.0156 |
| 40 | O0 | 36636.4800 | 35796.4800 | 21.0000 | 0.0000 | 0.0000 | 0.0000 | — |
| 40 | O1 | 146472.9300 | 134016.9300 | 311.4000 | 109836.4500 | -108667.6160 | 0.0002 | 0.0106 |
| 40 | O2 | 53566.4800 | 47766.4800 | 145.0000 | 16930.0000 | -15903.0211 | 0.0244 | 0.0607 |
| 40 | O3 | 39636.4900 | 37556.4900 | 52.0000 | 3000.0100 | -3000.0100 | 0.0000 | 0.0000 |
| 40 | O4 | 163082.9300 | 145986.9300 | 427.4000 | 126446.4500 | -124452.7290 | 0.0002 | 0.0158 |
| 40 | O5 | 166082.9400 | 147746.9400 | 458.4000 | 129446.4600 | -127452.7390 | 0.0002 | 0.0154 |
| 45 | O0 | 36741.4800 | 35796.4800 | 21.0000 | 0.0000 | 0.0000 | 0.0000 | — |
| 45 | O1 | 148029.9300 | 134016.9300 | 311.4000 | 111288.4500 | -110113.8785 | 0.0002 | 0.0106 |
| 45 | O2 | 54291.4800 | 47766.4800 | 145.0000 | 17550.0000 | -16519.7788 | 0.0235 | 0.0587 |
| 45 | O3 | 39896.4900 | 37556.4900 | 52.0000 | 3155.0100 | -3155.0100 | 0.0000 | 0.0000 |
| 45 | O4 | 165219.9300 | 145986.9300 | 427.4000 | 128478.4500 | -126476.3857 | 0.0002 | 0.0156 |
| 45 | O5 | 168374.9400 | 147746.9400 | 458.4000 | 131633.4600 | -129631.3957 | 0.0002 | 0.0152 |

## Stressfall

### Verbleibender Verlust

| €/h | Option | Mittelwert | P95 | P99 | ES95 | ES99 |
| --- | --- | --- | --- | --- | --- | --- |
| 35 | O0 | 15557.0121 | 60069.1171 | 99801.5311 | 84883.5884 | 126620.4976 |
| 35 | O1 | 12590.7633 | 52814.1760 | 90430.7295 | 76538.4282 | 116939.0194 |
| 35 | O2 | 12906.2740 | 47396.8976 | 80231.4576 | 68226.6779 | 104591.2231 |
| 35 | O3 | 15557.0121 | 60069.1171 | 99801.5311 | 84883.5884 | 126620.4976 |
| 35 | O4 | 10444.1521 | 41306.3669 | 72673.0137 | 61202.9928 | 96251.5308 |
| 35 | O5 | 10444.1521 | 41306.3669 | 72673.0137 | 61202.9928 | 96251.5308 |
| 40 | O0 | 15634.1142 | 60338.7314 | 100215.0433 | 85238.5346 | 127135.0526 |
| 40 | O1 | 12653.1184 | 53036.6818 | 90768.1330 | 76856.7838 | 117409.5208 |
| 40 | O2 | 12974.9824 | 47611.2050 | 80569.4587 | 68526.1809 | 105025.4197 |
| 40 | O3 | 15634.1142 | 60338.7314 | 100215.0433 | 85238.5346 | 127135.0526 |
| 40 | O4 | 10499.7103 | 41498.0472 | 72993.4501 | 61470.3973 | 96646.5724 |
| 40 | O5 | 10499.7103 | 41498.0472 | 72993.4501 | 61470.3973 | 96646.5724 |
| 45 | O0 | 15711.2163 | 60604.3264 | 100663.6350 | 85593.9261 | 127650.0936 |
| 45 | O1 | 12715.4735 | 53250.6636 | 91106.7295 | 77175.5955 | 117880.2416 |
| 45 | O2 | 13043.6908 | 47829.0332 | 80880.9670 | 68826.2976 | 105460.1615 |
| 45 | O3 | 15711.2163 | 60604.3264 | 100663.6350 | 85593.9261 | 127650.0936 |
| 45 | O4 | 10555.2686 | 41700.7777 | 73300.7574 | 61738.2936 | 97042.2519 |
| 45 | O5 | 10555.2686 | 41700.7777 | 73300.7574 | 61738.2936 | 97042.2519 |

### Arbeit innerhalb der bezahlten Zeit

| €/h | Option | Kosten | Auszahlungen | Stunden | Mehrkosten | Mittlerer Nettonutzen | P(NB > 0) | BCR |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 35 | O0 | 36531.4800 | 35796.4800 | 21.0000 | 0.0000 | 0.0000 | 0.0000 | — |
| 35 | O1 | 83355.9300 | 72456.9300 | 311.4000 | 46824.4500 | -43858.2012 | 0.0106 | 0.0633 |
| 35 | O2 | 52841.4800 | 47766.4800 | 145.0000 | 16310.0000 | -13659.2619 | 0.0644 | 0.1625 |
| 35 | O3 | 39376.4900 | 37556.4900 | 52.0000 | 2845.0100 | -2845.0100 | 0.0000 | 0.0000 |
| 35 | O4 | 99385.9300 | 84426.9300 | 427.4000 | 62854.4500 | -57741.5900 | 0.0100 | 0.0813 |
| 35 | O5 | 102230.9400 | 86186.9400 | 458.4000 | 65699.4600 | -60586.6000 | 0.0086 | 0.0778 |
| 40 | O0 | 36636.4800 | 35796.4800 | 21.0000 | 0.0000 | 0.0000 | 0.0000 | — |
| 40 | O1 | 84912.9300 | 72456.9300 | 311.4000 | 48276.4500 | -45295.4542 | 0.0099 | 0.0617 |
| 40 | O2 | 53566.4800 | 47766.4800 | 145.0000 | 16930.0000 | -14270.8682 | 0.0623 | 0.1571 |
| 40 | O3 | 39636.4900 | 37556.4900 | 52.0000 | 3000.0100 | -3000.0100 | 0.0000 | 0.0000 |
| 40 | O4 | 101522.9300 | 84426.9300 | 427.4000 | 64886.4500 | -59752.0461 | 0.0091 | 0.0791 |
| 40 | O5 | 104522.9400 | 86186.9400 | 458.4000 | 67886.4600 | -62752.0561 | 0.0079 | 0.0756 |
| 45 | O0 | 36741.4800 | 35796.4800 | 21.0000 | 0.0000 | 0.0000 | 0.0000 | — |
| 45 | O1 | 86469.9300 | 72456.9300 | 311.4000 | 49728.4500 | -46732.7072 | 0.0093 | 0.0602 |
| 45 | O2 | 54291.4800 | 47766.4800 | 145.0000 | 17550.0000 | -14882.4745 | 0.0604 | 0.1520 |
| 45 | O3 | 39896.4900 | 37556.4900 | 52.0000 | 3155.0100 | -3155.0100 | 0.0000 | 0.0000 |
| 45 | O4 | 103659.9300 | 84426.9300 | 427.4000 | 66918.4500 | -61762.5023 | 0.0083 | 0.0770 |
| 45 | O5 | 106814.9400 | 86186.9400 | 458.4000 | 70073.4600 | -64917.5123 | 0.0073 | 0.0736 |

### Zusätzlicher Zeitblock

| €/h | Option | Kosten | Auszahlungen | Stunden | Mehrkosten | Mittlerer Nettonutzen | P(NB > 0) | BCR |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 35 | O0 | 36531.4800 | 35796.4800 | 21.0000 | 0.0000 | 0.0000 | 0.0000 | — |
| 35 | O1 | 144915.9300 | 134016.9300 | 311.4000 | 108384.4500 | -105418.2012 | 0.0007 | 0.0274 |
| 35 | O2 | 52841.4800 | 47766.4800 | 145.0000 | 16310.0000 | -13659.2619 | 0.0644 | 0.1625 |
| 35 | O3 | 39376.4900 | 37556.4900 | 52.0000 | 2845.0100 | -2845.0100 | 0.0000 | 0.0000 |
| 35 | O4 | 160945.9300 | 145986.9300 | 427.4000 | 124414.4500 | -119301.5900 | 0.0008 | 0.0411 |
| 35 | O5 | 163790.9400 | 147746.9400 | 458.4000 | 127259.4600 | -122146.6000 | 0.0007 | 0.0402 |
| 40 | O0 | 36636.4800 | 35796.4800 | 21.0000 | 0.0000 | 0.0000 | 0.0000 | — |
| 40 | O1 | 146472.9300 | 134016.9300 | 311.4000 | 109836.4500 | -106855.4542 | 0.0007 | 0.0271 |
| 40 | O2 | 53566.4800 | 47766.4800 | 145.0000 | 16930.0000 | -14270.8682 | 0.0623 | 0.1571 |
| 40 | O3 | 39636.4900 | 37556.4900 | 52.0000 | 3000.0100 | -3000.0100 | 0.0000 | 0.0000 |
| 40 | O4 | 163082.9300 | 145986.9300 | 427.4000 | 126446.4500 | -121312.0461 | 0.0007 | 0.0406 |
| 40 | O5 | 166082.9400 | 147746.9400 | 458.4000 | 129446.4600 | -124312.0561 | 0.0007 | 0.0397 |
| 45 | O0 | 36741.4800 | 35796.4800 | 21.0000 | 0.0000 | 0.0000 | 0.0000 | — |
| 45 | O1 | 148029.9300 | 134016.9300 | 311.4000 | 111288.4500 | -108292.7072 | 0.0006 | 0.0269 |
| 45 | O2 | 54291.4800 | 47766.4800 | 145.0000 | 17550.0000 | -14882.4745 | 0.0604 | 0.1520 |
| 45 | O3 | 39896.4900 | 37556.4900 | 52.0000 | 3155.0100 | -3155.0100 | 0.0000 | 0.0000 |
| 45 | O4 | 165219.9300 | 145986.9300 | 427.4000 | 128478.4500 | -123322.5023 | 0.0007 | 0.0401 |
| 45 | O5 | 168374.9400 | 147746.9400 | 458.4000 | 131633.4600 | -126477.5123 | 0.0006 | 0.0392 |

## Paarweise Vergleiche

Intervallgrenzen für alle Optionspaare und Kennzahlen:  
<https://github.com/bguenther557/fachartikel-begleitmaterial/blob/main/wiederanlauf/v1/paarvergleiche.md>
