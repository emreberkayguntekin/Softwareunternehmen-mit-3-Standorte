# Computernetze – Lösungen zu den Aufgaben 6–10

Kıvanç Kahraman, Alp Akkaya, Mehmet Mesut Mıhoğlu, Emir Daştekin, Emre Berkay Güntekin

## Gruppenspezifische Parameter

| Parameter | Wert | Herleitung |
| --- | --- | --- |
| G (Gruppennummer) | 4 | Vom Dozenten zugewiesene Gruppennummer |
| K (Identifikationskonstante) | 5 | (31 + 38 + 28 + 47 + 69) mod 10 + 2 = 213 mod 10 + 2 = 5 |

## Aufgabe 6 – IPv6-Adressierung (EUI-64) und NAT/PAT

### (a) SLAAC-Adresse nach dem EUI-64-Verfahren

Mit G = 4 und K = 5 ergibt sich (10 + G) = 14 = 0x0E und (20 + K) = 25 = 0x19. Die Klammerausdrücke werden dabei als Dezimalwerte berechnet und anschließend hexadezimal dargestellt. Die MAC-Adresse lautet somit **90:42:FE:0E:19:13**, das Präfix **2001:0db8:00a0:0004::/64**.

**Schritt 1 – Teilung der MAC-Adresse** in den Herstelleranteil (OUI) 90:42:FE und den gerätespezifischen Anteil 0E:19:13.

**Schritt 2 – Einfügen von FF:FE** in der Mitte: 90:42:FE:FF:FE:0E:19:13. Das im OUI enthaltene FE ist Teil der ursprünglichen MAC-Adresse und bleibt erhalten.

**Schritt 3 – Invertieren des U/L-Bits** (zweitniedrigstes Bit des ersten Oktetts):

```
0x90 = 1001 0000
XOR    0000 0010
     = 1001 0010 = 0x92
```

Der Interface Identifier lautet damit 9242:feff:fe0e:1913.

**Schritt 4 – Zusammensetzen von Präfix und Interface Identifier:**

- Vollständige Form: **2001:0db8:00a0:0004:9242:feff:fe0e:1913/64**
- Komprimierte Form: **2001:db8:a0:4:9242:feff:fe0e:1913/64**

Bei der Komprimierung werden führende Nullen innerhalb jedes 16-Bit-Blocks gestrichen. Die Kurzschreibweise „::“ ist nicht anwendbar, da die Adresse keinen vollständig aus Nullen bestehenden Block enthält.

Bei SLAAC (Stateless Address Autoconfiguration) erhält der Host das Präfix aus einem Router Advertisement und bildet den Interface Identifier selbst. Ein DHCPv6-Server ist hierfür nicht erforderlich. Vor der Nutzung prüft der Host die Eindeutigkeit mittels Duplicate Address Detection. Da EUI-64 die MAC-Adresse offenlegt und damit die Nachverfolgung eines Geräts ermöglicht, werden heute häufig zufällige oder stabile, nicht aus der MAC abgeleitete Identifier verwendet.

### (b) NAT/PAT-Übersetzungstabelle

Die drei Clients erhalten beispielhaft die Adressen 10.0.4.1 bis 10.0.4.3. Die WAN-Adresse ist 138.76.29.14, das Ziel 128.119.40.186:80. Die Quellports sind frei gewählte Beispielwerte.

| Client | LAN-Seite (IP:Port) | WAN-Seite (IP:Port) | Ziel (IP:Port) | Protokoll |
| --- | --- | --- | --- | --- |
| 1 | 10.0.4.1:3345 | 138.76.29.14:5001 | 128.119.40.186:80 | TCP |
| 2 | 10.0.4.2:3345 | 138.76.29.14:5002 | 128.119.40.186:80 | TCP |
| 3 | 10.0.4.3:4120 | 138.76.29.14:5003 | 128.119.40.186:80 | TCP |

Die Clients 1 und 2 verwenden absichtlich denselben Quellport. Erst die Vergabe unterschiedlicher WAN-Ports macht die Verbindungen nach außen unterscheidbar (Port Address Translation).

**Ablauf:**

1. Ausgehend ersetzt der Router die private Quell-IP und den Quellport durch die WAN-IP und einen freien Port und speichert die Zuordnung.
2. Der Server antwortet an 138.76.29.14 und den jeweiligen WAN-Port.
3. Eingehend sucht der Router den Zielport in der Tabelle und setzt die ursprüngliche private Adresse samt Port wieder ein.
4. In beiden Richtungen werden die IP- und die TCP-Prüfsumme angepasst.

### Verletzung des OSI-Schichtenprinzips

- Ein Router ist ein Gerät der Schicht 3, PAT liest und verändert jedoch die Portnummern der Schicht 4. Auch die TCP-Prüfsumme muss neu berechnet werden, da ihr Pseudo-Header die IP-Adressen einschließt.
- Portnummern dienen eigentlich der Adressierung von Prozessen, werden hier aber zur Unterscheidung von Hosts verwendet.
- Das Ende-zu-Ende-Prinzip wird durchbrochen: Die Kommunikationspartner sehen nicht die tatsächlichen Adressen des Gegenübers, und im Netzinneren wird Verbindungszustand gehalten.

Praktische Folgen sind, dass eingehende Verbindungen Portweiterleitungen oder NAT-Traversal (z. B. STUN, TURN) erfordern und dass Protokolle wie IPsec AH oder das klassische FTP ohne Zusatzmaßnahmen gestört werden.

## Aufgabe 7 – Stop-and-Wait-Effizienz und UDP-Prüfsumme

### (a) Auslastung und effektive Datenrate

**Gegebene Größen** (dezimale Einheiten: 1 KB = 1000 Byte):

- D = 4000 + 300 · 4 = 5200 km
- L = 1 + (5 mod 3) = 3 KB = 24 000 bit
- R = 1 Gbit/s, c = 300 000 km/s, t\_ACK = 1 µs

**Berechnung:**

```
Übertragungszeit:     t_t   = L / R = 24 000 / 10^9 = 24 µs
Ausbreitungsverzög.:  t_p   = D / c = 5200 / 300 000 = 17,3333 ms
Zykluszeit:           T     = t_t + 2·t_p + t_ACK
                            = 0,024 + 34,6667 + 0,001 = 34,6917 ms
Auslastung:           U     = t_t / T = 0,024 / 34,6917 ≈ 0,000692 = 0,0692 %
Effektive Rate:       R_eff = L / T = 3 KB / 0,0346917 s ≈ 86,48 KB/s
```

Verarbeitungs- und Warteschlangenverzögerungen werden vernachlässigt. Obwohl die Leitung 125 000 KB/s übertragen könnte, werden nur etwa 86,48 KB/s erreicht, weil der Sender fast die gesamte Zeit auf die Bestätigung wartet.

### Vergleich mit Go-Back-N und Selective Reject

Beide Verfahren nutzen Pipelining: Bis zu N Pakete dürfen unbestätigt unterwegs sein. Ohne Verluste gilt U = min(1, N · t\_t / T). Für eine vollständige Auslastung ist hier N ≥ 34 691,67 / 24, also **N = 1446**, erforderlich.

| Merkmal | Stop-and-Wait | Go-Back-N | Selective Reject (Repeat) |
| --- | --- | --- | --- |
| Sendefenster | 1 | N | N |
| Empfangsfenster | 1 | 1 | N |
| Bestätigung | einzeln (Bit 0/1) | kumulativ | selektiv je Paket |
| Bei Paketverlust | Paket wiederholen | verlorenes und alle folgenden wiederholen | nur fehlerhaftes Paket wiederholen |
| Pufferung beim Empfänger | nicht nötig | nicht nötig | erforderlich |
| Sequenznummernraum | mindestens 2 | mindestens N + 1 | mindestens 2N |
| Bits bei N = 1446 | entfällt | 11 | 12 |

Go-Back-N ist einfach zu implementieren, verschwendet bei großem Bandbreiten-Verzögerungs-Produkt im Fehlerfall jedoch viel Kapazität. Selective Reject ist effizienter, benötigt aber mehr Speicher und Verwaltungsaufwand.

### (b) UDP-Prüfsumme

Das zweite Wort wird um G = 4 (binär 100) erhöht: 11010101 01010101 + 100 = 11010101 01011001.

**Senderseite:**

```
  1110 0110 0110 0110   (0xE666)
+ 1101 0101 0101 1001   (0xD559)
---------------------
1 1011 1011 1011 1111   (Übertrag aus Bit 16)
+                   1   (Übertrag zurückaddieren)
---------------------
  1011 1011 1100 0000   (0xBBC0)

Einerkomplement:
  0100 0100 0011 1111   (0x443F) = Prüfsumme
```

**Empfängerprüfung:** Der Empfänger addiert beide Datenwörter und die Prüfsumme.

```
  1011 1011 1100 0000   (Summe der Daten, 0xBBC0)
+ 0100 0100 0011 1111   (Prüfsumme, 0x443F)
---------------------
  1111 1111 1111 1111   (0xFFFF)
```

Das Ergebnis besteht ausschließlich aus Einsen, somit wird kein Fehler erkannt. Jede Null würde auf einen Übertragungsfehler hinweisen. Bestimmte Mehrbitfehler, die sich gegenseitig aufheben, bleiben allerdings unentdeckt. In einem realen UDP-Segment gehen zusätzlich der UDP-Header und ein IP-Pseudo-Header in die Berechnung ein.

## Aufgabe 8 – TCP-Staukontrolle und Flusskontrolle

Gegeben sind MSS = 1 KB, cwnd₀ = 1 MSS und ssthresh = 16 + 2 · 5 = **26 MSS**.

### (a) Verlauf von cwnd für RTT 1 bis 12

| RTT | cwnd (MSS) | Phase |
| --- | --- | --- |
| 1 | 1 | Slow Start |
| 2 | 2 | Slow Start |
| 3 | 4 | Slow Start |
| 4 | 8 | Slow Start |
| 5 | 16 | Slow Start |
| 6 | 26 | Schwellwert erreicht |
| 7 | 27 | Congestion Avoidance |
| 8 | 28 | Congestion Avoidance |
| 9 | 29 | Congestion Avoidance |
| 10 | 30 | Congestion Avoidance |
| 11 | 31 | Congestion Avoidance |
| 12 | 32 | Congestion Avoidance |

Im Slow Start verdoppelt sich cwnd je RTT (exponentielles Wachstum). Die nächste Verdopplung auf 32 würde den Schwellwert überschreiten, daher wird cwnd in RTT 6 auf 26 begrenzt. Danach wächst das Fenster in der Congestion Avoidance um 1 MSS je RTT (additive increase).

### Sägezahn-Diagramm

Das Diagramm zeigt RTT 1 bis 12 und zur Veranschaulichung des Sägezahns eine angenommene Fortsetzung: Nach RTT 12 treten drei doppelte ACKs auf (TCP Reno, vereinfacht).

![Chart: cwnd (MSS) je RTT: Halbierung nach 3 Duplicate ACKs (TCP-Sägezahn · cwnd über RTT)](images/chart-b4db21727628a28a.png)

*The text below describes the image above and may be incomplete or inexact.*

+ 0
+ 8
+ 16
+ 24
+ 32
+ ssthresh = 26
+ ssthresh = 16
+ 1 · 1
+ 2 · 2
+ 4 · 3
+ 8 · 4
+ 16 · 5
+ 26 · 6
+ 27 · 7
+ 28 · 8
+ 29 · 9
+ 30 · 10
+ 31 · 11
+ 32 · 12
+ 16 · 13
+ 17 · 14
+ 18 · 15
+ 19 · 16
+ 20 · 17
+ RTT (ab RTT 13 angenommene Fortsetzung)

### (b) Reaktion auf Verlustereignisse nach RTT 12 (cwnd = 32 MSS)

| Ereignis | neues ssthresh | neues cwnd | nächste Phase |
| --- | --- | --- | --- |
| (1) Timeout | 16 MSS | 1 MSS | Slow Start |
| (2) 3 Duplicate ACKs (Reno) | 16 MSS | 16 MSS | Congestion Avoidance |

In beiden Fällen gilt ssthresh = cwnd / 2. Ein Timeout deutet auf eine schwere Überlastung hin, weshalb TCP von vorn beginnt. Doppelte ACKs zeigen dagegen, dass weiterhin Segmente ankommen, sodass eine Halbierung genügt (multiplicative decrease). Während der Fast-Recovery-Phase setzt Reno nach RFC 5681 zunächst cwnd = ssthresh + 3 = 19 MSS und reduziert nach Bestätigung der Lücke auf 16 MSS. TCP Tahoe würde auch bei drei doppelten ACKs auf 1 MSS zurückfallen.

### (c) Advertised Window (rwnd)

Für den Puffer wird die binäre Einheit verwendet: 64 KB = 65 536 Byte. LastByteRead = 4000, NextByteExpected = 16 000.

```
rwnd = MaxRcvBuffer − ((NextByteExpected − 1) − LastByteRead)
     = 65 536 − (15 999 − 4000)
     = 65 536 − 11 999
     = 53 537 Byte ≈ 52,28 KB
```

Der Empfänger darf somit noch 53 537 Byte annehmen. Die Flusskontrolle schützt den Empfängerpuffer, die Staukontrolle dagegen das Netz. Der Sender darf höchstens min(cwnd, rwnd) unbestätigte Daten im Netz haben.

## Aufgabe 9 – Warteschlangentheorie und Gesetz von Little

Gegeben sind λ = 12 + 4 = 16 Anfragen/min und 1/µ = 20 s, also µ = 3 Anfragen/min. Das Verkehrsangebot beträgt a = λ/µ = 5,3333 Erlang.

### (a) Minimale Serveranzahl

Stabilität erfordert ρ = λ/(m · µ) < 1, also m > 5,3333. Daraus folgt **m\_min = 6**.

### (b) M/M/m-System mit m = 7

**Auslastung:** ρ = 16 / (7 · 3) = 16/21 ≈ **0,7619**

**Leerwahrscheinlichkeit:**

```
p0 = [ Σ(k=0..6) a^k/k!  +  a^7 / (7! · (1 − ρ)) ]^(-1)

Summe (k=0..6) = 1 + 5,3333 + 14,2222 + 25,2840 + 33,7119 + 35,9594 + 31,9639
               = 147,4747
Zusatzterm     = 102,2845
p0             = 1 / 249,7593 ≈ 0,00400
```

**Erlang-C-Wahrscheinlichkeit** (eine Anfrage muss warten):

```
δ = a^7 / (7! · (1 − ρ)) · p0 = 102,2845 · 0,004004 ≈ 0,4095
```

**Mittlere Anzahl im System:**

```
N_q = δ · ρ / (1 − ρ) ≈ 1,3105
N̄   = N_q + a = 1,3105 + 5,3333 ≈ 6,6438
```

**Mittlere Verweilzeit:**

```
T = N̄ / λ = 6,6438 / 16 min ≈ 0,4152 min ≈ 24,91 s
W = T − 1/µ ≈ 24,91 s − 20 s = 4,91 s
```

### (c) Vergleich mit sieben getrennten M/M/1-Warteschlangen

Jede Warteschlange erhält λ' = 16/7 ≈ 2,2857 Anfragen/min bei gleicher Auslastung ρ = 0,7619.

```
T_MM1 = 1 / (µ − λ') = 1 / (3 − 2,2857) = 1,4 min = 84 s
N_MM1 = ρ / (1 − ρ) = 3,2 je Warteschlange, insgesamt 22,4
```

| Kenngröße | M/M/7 (gemeinsame Schlange) | 7 × M/M/1 |
| --- | --- | --- |
| Auslastung ρ | 0,7619 | 0,7619 |
| Anfragen im Gesamtsystem | 6,64 | 22,40 |
| Verweilzeit T | 24,91 s | 84 s |
| Wartezeit W | 4,91 s | 64 s |

**Begründung mit dem Gesetz von Little (N = λ · T):** Beide Systeme bearbeiten denselben Ankunftsstrom λ. Daher ist T direkt proportional zu N. Bei getrennten Schlangen kann ein Server leer stehen, während sich vor einem anderen Anfragen stauen. Die gemeinsame Schlange verhindert dies (Bündelungsgewinn, statistisches Multiplexing). Folglich sinken N von 22,4 auf 6,64 und T im selben Verhältnis, nämlich um den Faktor von etwa 3,37.

## Aufgabe 10 – IP-Multicast-Abbildung und Multicast-Routing

### (a) Abbildung auf die Ethernet-Multicast-MAC

Die Adresse lautet **226.14.25.5**.

```
IP binär:       11100010 . 00001110 . 00011001 . 00000101
Präfix 1110:    Kennzeichen der Klasse D
Untere 23 Bit:             0001110   00011001   00000101

MAC:            01-00-5E-0E-19-05
```

Die ersten 25 Bit der MAC-Adresse sind fest vorgegeben (01-00-5E und eine führende 0). Danach folgen die unteren 23 Bit der IP-Adresse.

**Kollisionen:** Eine Klasse-D-Adresse besitzt 28 variable Bits, übertragen werden nur 23. Fünf Bits gehen verloren, daher werden **2⁵ = 32 IP-Multicast-Adressen** auf dieselbe MAC-Adresse abgebildet. Zu 226.14.25.5 existieren also **31 weitere** kollidierende Adressen. Es sind alle Adressen der Form x.y.25.5 mit x von 224 bis 239 und y ∈ {14, 142}, beispielsweise 224.14.25.5 oder 239.142.25.5. Die Netzwerkkarte kann diese nicht unterscheiden, sodass die IP-Schicht unerwünschte Pakete verwerfen muss.

### (b) RPF und Pruning im 6-Router-Backbone

Da die Aufgabe keine Verbindungen vorgibt, wird folgende Topologie mit gleichen Linkkosten angenommen: R1–R2, R1–R5, R2–R3, R2–R4, R3–R4, R4–R6, R5–R6. Die Quelle liegt an R1, IGMP-Empfänger befinden sich an R3 und R4.

### Topologieskizze

![Diagram: Nach dem Pruning bleibt nur der Baum R1, R2, R3 und R4 (Multicast-Topologie · 6 Router)](images/chart-8d0fd7285800c98d.png)

+ R1
+ Quelle
+ R2
+ R5
+ R3
+ IGMP-Empfänger
+ R4
+ IGMP-Empfänger
+ R6
+ Durchgezogen: Verteilbaum · gestrichelt: abgeschnitten (Prune)
+ R1 ┄ R5
+ R5 ┄ R6
+ R3 ┄ R4
+ R4 ┄ R6
+ R1 — R2 (highlighted)
+ R2 — R3 (highlighted)
+ R2 — R4 (highlighted)

**Reverse Path Forwarding:** Ein Router leitet ein Multicast-Paket nur dann weiter, wenn es über die Schnittstelle eintrifft, die er selbst für den kürzesten Weg zurück zur Quelle verwenden würde. Andernfalls wird es verworfen.

| Router | RPF-Nachbar (Richtung Quelle) | verworfene Kopien von |
| --- | --- | --- |
| R2 | R1 | keine |
| R5 | R1 | keine |
| R3 | R2 | R4 |
| R4 | R2 | R3, R6 |
| R6 | R5 | R4 |

Ohne RPF würden Pakete in den Zyklen R2–R3–R4 und R1–R2–R4–R6–R5 wiederholt kreisen. Mit RPF verarbeitet jeder Router das Paket nur einmal weiter. Beim ersten Fluten entstehen 9 Übertragungen, von denen 4 verworfen werden.

**Pruning:**

1. R6 hat weder Empfänger noch nachgelagerte Router und sendet eine Prune-Nachricht an R5.
2. R5 hat danach ebenfalls keinen Bedarf und sendet Prune an R1.
3. Auf Verbindungen, die nicht zum RPF-Baum gehören (R3–R4, R4–R6), wird die Weiterleitung ebenfalls unterbunden.

Es verbleibt der Verteilbaum R1 → R2 → {R3, R4} mit nur 3 statt 9 Übertragungen je Paket. Tritt später ein neuer Empfänger bei (IGMP Membership Report), kann der betreffende Zweig durch eine Graft-Nachricht wieder angeschlossen werden. Da Prune-Zustände zeitlich begrenzt sind, wird bei Verfahren wie PIM Dense Mode zudem periodisch erneut geflutet.
