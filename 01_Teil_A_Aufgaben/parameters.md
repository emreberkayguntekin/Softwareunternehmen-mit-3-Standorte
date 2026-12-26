# 1. Allgemeine Regeln und gruppenspezifische Originalitätsparameter

## Originalitätsregel (für Teil A)
Jede Gruppe ist verpflichtet, durch die Verwendung unterschiedlicher numerischer Werte eigenständige Ergebnisse zu erzielen. Die folgenden zwei Parameter müssen berechnet und auf der ersten Seite des Berichts deutlich angegeben werden:

* **$G$ (Gruppennummer):** Die der Gruppe vom Dozenten zugewiesene Nummer ($G = 1, 2, 3, \dots$). *(Bitte tragen Sie hier Ihre zugewiesene Gruppennummer ein.)*
* **$K$ (Gruppen-Identifikationskonstante):** Der Modulo 10 der Summe der *letzten beiden Ziffern* aller Matrikelnummern der Gruppenmitglieder $+ 2$ ($2 \le K \le 11$).

### Berechnungsformel

$$K = \left( \sum (\text{Matrikelnummer}_i \bmod 100) \right) \bmod 10 + 2$$

---

## 2. Gruppenmitglieder und Matrikelnummern

| Nr. | Name | Matrikelnummer | Letzte zwei Ziffern ($\bmod 100$) |
| :--- | :--- | :--- | :--- |
| 1 | Kıvanç Kahraman | `240503031` | $31$ |
| 2 | Alp Akkaya | `240503038` | $38$ |
| 3 | Mehmet Mesut Mıhoğlu | `240503028` | $28$ |
| 4 | Emir Daştekin | `230503047` | $47$ |
| 5 | Emre Berkay Güntekin | `250503069` | $69$ |

---

## 3. Schrittweise Berechnung von $K$

1. **Extraktion der letzten beiden Ziffern ($\text{Matrikelnummer}_i \bmod 100$):**
   * Kıvanç Kahraman: $240503031 \bmod 100 = 31$
   * Alp Akkaya: $240503038 \bmod 100 = 38$
   * Mehmet Mesut Mıhoğlu: $240503028 \bmod 100 = 28$
   * Emir Daştekin: $230503047 \bmod 100 = 47$
   * Emre Berkay Güntekin: $250503069 \bmod 100 = 69$

2. **Summe der letzten beiden Ziffern:**
   $$\sum (\text{Matrikelnummer}_i \bmod 100) = 31 + 38 + 28 + 47 + 69 = 213$$

3. **Modulo 10 der Summe:**
   $$213 \bmod 10 = 3$$

4. **Addition von 2:**
   $$K = 3 + 2 = 5$$

---

## 4. Zusammenfassung der Parameter

* **$G$ (Gruppennummer):** `[Bitte eintragen]`
* **$K$ (Gruppen-Identifikationskonstante):** **$5$** *(Hinweis: $2 \le 5 \le 11$ ist erfüllt)*