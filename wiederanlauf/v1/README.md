# Wann sind wir sicher genug? Wie Bayes-Netze bei der Wahl von Schutzmaßnahmen helfen

**Begleitmaterial · Wiederanlauf · Version 1**

Im Übungsprotokoll des fiktiven Fertigungsbetriebs FERT-47 steht „verfehlt“. Ob die Schicht den Auftrag tatsächlich zu spät freigegeben hat, lässt sich daraus allein nicht ablesen. Hier können Sie nachrechnen, wie der Eintrag die Einschätzung des Wiederanlaufs verändert.

## Was lässt sich aus der Übung schließen?

Nehmen wir 100 Übungen an. In 20 Fällen ist der Wiederanlauf schwach. Davon enden 16 mit dem Eintrag „verfehlt“. Bei den übrigen 80 Übungen mit tragfähigem Wiederanlauf kommt der Eintrag achtmal vor. Von den 24 Übungen mit diesem Eintrag entfallen also 16 auf einen schwachen Wiederanlauf. Das sind zwei Drittel. Die Häufigkeiten veranschaulichen Modellannahmen, keine gemessenen Betriebsdaten.

## Tabelle 1 · Wie groß ist das Risiko nach der Übung?

Fällt die Auftragssoftware in den nächsten drei Jahren infolge eines Ransomware-Angriffs zusammen mit der Anmeldung aus, zählt die Zeit vom Alarm bis zur ersten wieder möglichen Auftragsfreigabe. Die Tabelle zeigt, wie wahrscheinlich es ist, dass in diesem Zeitraum eine solche Störung beginnt und die Freigabe beim **ersten** Ausfall länger als 24 Stunden auf sich warten lässt. Zeiträume ohne Störung zählen mit.

| Schutzoption | Mehrkosten zu O0, drei Jahre | Erster Ausfall über 24 h: Hauptfall | Erster Ausfall über 24 h: Stressfall |
|:--|--:|--:|--:|
| O0 · Bestand | 0 € | 12,3 % | 26,0 % |
| O1 · Zugriffsschutz | 48.276 € | 9,9 % | 21,8 % |
| O2 · Wiederanlaufvorsorge | 16.930 € | 5,9 % | 12,6 % |
| O3 · höhere Deckung | 3.000 € | 12,3 % | 26,0 % |
| O4 · Zugriffsschutz und Wiederanlaufvorsorge | 64.886 € | 4,8 % | 10,5 % |
| O5 · O4 mit höherer Deckung | 67.886 € | 4,8 % | 10,5 % |

Im Hauptfall hält O2 die vorgegebene Grenze von acht Prozent zu den geringsten Mehrkosten ein. Im Stressfall reicht dafür keine der sechs Optionen. Beide Fälle stehen für unterschiedliche Annahmen zur Häufigkeit der Störung. Sie werden getrennt ausgewertet. Für die Kosten sind 40 Euro je interner Stunde angesetzt. Die zusätzlichen Arbeiten an bestehenden Fernwartungsaufträgen passen hier in die bereits bezahlte Zeit. Die Tabelle zeigt gerundete Beträge.

## Tabelle 2 · Wie hoch waren die Verluste in der früheren Rechnung?

Die FAIR™-Simulation vom 28.10.2026 berücksichtigt alle Störungen in drei Jahren, auch Wiederholungen. Die Übung war damals noch nicht Teil der Rechnung. Angegeben sind die Verluste nach Versicherungszahlung, ohne die Kosten der Schutzmaßnahmen. Der ES95 ist der durchschnittliche Verlust in den teuersten fünf Prozent der simulierten Verläufe.

| Option | Mittlerer Verlust: Hauptfall | ES95: Hauptfall | Mittlerer Verlust: Stressfall | ES95: Stressfall |
|:--|--:|--:|--:|--:|
| O0 | 6.030 € | 53.630 € | 15.634 € | 85.239 € |
| O1 | 4.861 € | 48.260 € | 12.653 € | 76.857 € |
| O2 | 5.003 € | 42.120 € | 12.975 € | 68.526 € |
| O3 | 6.030 € | 53.630 € | 15.634 € | 85.239 € |
| O4 | 4.036 € | 37.784 € | 10.500 € | 61.470 € |
| O5 | 4.036 € | 37.784 € | 10.500 € | 61.470 € |

**Alle Ergebnistabellen der Verlustrechnung** mit Annahmen, Stundensätzen und beiden Abrechnungsvarianten:  
<https://github.com/bguenther557/fachartikel-begleitmaterial/blob/main/wiederanlauf/v1/verlustrechnung.md>

## Das Bayes-Netz selbst nachrechnen

Laden Sie auf der Startseite des Repositories über **Code → Download ZIP** die Dateien herunter und entpacken Sie das Archiv. Öffnen Sie ein Terminal im Ordner `wiederanlauf/v1`. Sie brauchen Python ab Version 3.9, keine Zusatzpakete. Unter Windows können Sie `python3` durch `py -3` ersetzen.

**Tabelle 1 mit und ohne Übungsbefund**

```text
python3 rechnen.py tabelle
```

Vergleichen Sie die Zeile O0 im Hauptfall: Ohne Übungsbefund beträgt das Risiko 6,8 Prozent, nach dem Eintrag „verfehlt“ 12,3 Prozent. Das Skript vergleicht die ungerundeten Werte mit der Grenze und zeigt die Mehrkosten auf den Cent genau.

**Den Rückschluss aus der Übung prüfen**

```text
python3 rechnen.py query O0 haupt Z=schwach B=verfehlt
```

`probability_exact` ist die gesuchte Wahrscheinlichkeit als Bruch (2/3). `evidence_mass_exact` gibt an, wie oft „verfehlt“ unter den Modellannahmen vorkommt (6/25, also 24 Prozent).

**Zwei verschiedene Fragen zum Ausfall stellen**

```text
python3 rechnen.py query O2 haupt L=ja B=verfehlt
python3 rechnen.py query O2 haupt L=ja B=verfehlt E=ja
```

Die erste Abfrage liefert das Dreijahresrisiko von rund 5,9 Prozent. Die zweite setzt eine Störung voraus. Dann liegt die Wahrscheinlichkeit für mehr als 24 Stunden Ausfall bei rund 22,8 Prozent.

## Was steht in den Dateien?

- `f47-netz.json` enthält die Annahmen, Wahrscheinlichkeiten und Mehrkosten. Unter `nodes` stehen die Definitionen der Variablen und die Wahrscheinlichkeitstabellen (`cpd`). `figure_views` ordnet die Variablen den Abbildungen im Beitrag zu.
- `f47-netz.schema.json` beschreibt das Datenformat. Das Skript braucht die Schemadatei nicht.
- `rechnen.py` berechnet die Wahrscheinlichkeiten durch Aufsummieren der möglichen Zustände. Mit `python3 rechnen.py report` erhalten Sie die Ergebnisse als JSON mit exakten Brüchen.
- `verlustrechnung.md` und `paarvergleiche.md` dokumentieren die frühere Simulation. Das Bayes-Netz übernimmt daraus die Mehrkosten und die gerundeten Ausgangswahrscheinlichkeiten einer Störung. Es berechnet keine Euroverluste und erzeugt Tabelle 2 nicht neu.
