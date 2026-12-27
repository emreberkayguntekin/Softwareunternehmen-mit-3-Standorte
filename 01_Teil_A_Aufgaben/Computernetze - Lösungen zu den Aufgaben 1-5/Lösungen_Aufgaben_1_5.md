## Notizen

Matrikelnummern:
- 240503028
- 240503038
- 240503031
- 230503047
- 250503069

Gruppennummer $G = 4$

Gruppenkonstante $K = ((28 + 38 + 31 + 47 + 69) \bmod 10) + 2 = (213 \bmod 10) + 2 = 5$

*(Konvention: $1 \; \text{M} = 10^{6}$ und $1 \; \text{K} = 10^{3}$)*

## AUFGABE 1

- Glasfaserleitung $L = (1000 + 1000) \; \text{km}= 2000 \; \text{km} = 2 \cdot 10^{6} \; \text{m}$
- Geschwindigkeit $v = 2 \cdot 10^{8} \; \frac{\text{m}}{\text{s}} = 2 \cdot 10^{5} \; \frac{\text{m}}{\text{ms}}$
- Datenrate $r = 100 \cdot 5 \; \text{Mbps} = 500 \; \text{Mbps} = 5 \cdot 10^{8} \; \frac{\text{bit}}{\text{s}}$
- Dateigröße $S = 128 \cdot 5 \; \text{KB} = 640 \; \text{KB} = 2^{9} \cdot 10^{4} \; \text{bit}$

1. Ausbreitungsverzögerung (Propagation Delay) $d_{prop} = \frac{L}{v} = \frac{2 \cdot 10^{6}}{2 \cdot 10^{5}} \; \frac{\text{m}}{\frac{\text{m}}{\text{ms}}}= 10 \; \text{ms} = 10^{-2} \; \text{s} = 0,01 \; \text{s}$
2. Bandwidth-Delay Product (BDP) = $d_{prop} \cdot r = 10^{-2} \; \text{s} \cdot 500 \; \text{Mbps} = 5 \; \text{Mbit} = 5 \cdot 10^{6} \; \text{bit}$
3. Gesamtübertragungszeit
	1. Übertragungszeit (Transmission Time) $T_{trans} = \frac{S}{r} = \frac{2^{10} \cdot 10^{3}}{10^{8}} \; \text{s} = \frac{2^{10}}{10^{5}} \; \text{s} = 0,01024 \; \text{s} = 10,24 \; \text{ms}$
	2. Gesamtübertragungszeit (Total Transmission Time) $T_{total} = (\frac{2^{10}}{10^{5}} + 10^{-2}) \; \text{s} = 0,02024 \; \text{s} = 20,24 \; \text{ms}$

## AUFGABE 2

- Hops $H = 4$ (drei Router)
- Rate $R = 10 \cdot 5 \; \text{Mbps} = 50 \; \text{Mbps} = 5 \cdot 10^{7} \; \frac{\text{bit}}{\text{s}}$
- Nachrichtengröße $M = 80 \cdot 4 \; \text{Kbit} = 320 \; \text{Kbit} = 32 \cdot 10^{4} \; \text{bit}$
- Paketanzahl $P = 4 + 0 = 4$
- Header: $20 \; \text{Byte} = 160 \; \text{bit}$

1. Übertragungsverzögerung
	1. Übertragungsverzögerung für jeden Hop: $T_{hop} = \frac{\text{M}}{\text{R}} = \frac{32 \cdot 10^{4}}{5 \cdot 10^{7}} \frac{\text{bit}}{\frac{\text{bit}}{\text{s}}} = 0,0064 \; \text{s} = 6,4 \; \text{ms}$
	2. Gesamtübertragungsverzögerung $T_{total \; (a)} = H \cdot T_{hop} = 4 \cdot 6,4 \; \text{ms} = 25,6 \; \text{ms}$

### Übertragung mittels Fragmentierung und Pipelining

Die Daten werden in Pakete fragmentiert und wie unten abgebildet übertragen:

| Zeitschlitz | Hop 1 (Quelle zu R1) | Hop 2 (R1 zu R2) | Hop 3 (R2 zu R3) | Hop 4 (R3 zu Ziel) |
| ----------- | -------------------- | ---------------- | ---------------- | ------------------ |
| 1           | P1                   | -                | -                | -                  |
| 2           | P2                   | P1               | -                | -                  |
| 3           | P3                   | P2               | P1               | -                  |
| 4           | P4                   | P3               | P2               | P1 kommt an        |
| 5           | -                    | P4               | P3               | P2 kommt an        |
| 6           | -                    | -                | P4               | P3 kommt an        |
| 7           | -                    | -                | -                | P4 kommt an        |

Formel: $$T_{total \; (b)} = (H + P - 1) \cdot t_{pkt}$$

wobei $t_{pkt}$ (Übertragungszeit für einen Hop) wie folgt berechnet wird:

- Payload: $\frac{M}{P} = \frac{32 \cdot 10^{4}}{4} \; \text{bit} = 8 \cdot 10^{4} \; \text{bit}$
- Gesamte Paketgröße (für jedes Paket): $L_{pkt} = (80000 + 160) \; \text{bit} = 80160 \; \text{bit}$
- $t_{pkt} = \frac{L_{pkt}}{R} = \frac{80160}{50000000} \frac{\text{bit}}{\frac{\text{bit}}{s}} = 0,0016032 \; \text{s}$
- $T_{total \; (b)} = (4 + 4 - 1) \cdot 0,0016032 \; \text{s} = 7 \cdot 0,0016032 \; \text{s} = 0,0112224 \; \text{s} = 11,2224 \; \text{ms}$

> Warum ist Übertragung mittels Fragmentierung und Pipelining schneller als ohne Fragmentierung?

Obwohl jedes Paket zusätzliche Header-Daten (Overhead) hat, gibt es deutlich weniger Daten pro Hop zu übertragen und die Pakete werden über die verschiedenen Hops parallel weitergeleitet. Erst wenn es eine extrem große Anzahl von Paketen gäbe, wäre die Übertragungszeit mit Fragmentierung größer als die ohne Fragmentierung.

## AUFGABE 3

Diagramm für die X-Y-Z Topologie (am Anfang):

```tikz

\begin{tikzpicture}[
    node style/.style={
        circle,
        draw=black,
        thick,
        minimum size=1cm,
        font=\bfseries
    },
    edge style/.style={
        thick
    }
]
    \node[node style] (X) at (0, 1.71) {X};
    \node[node style] (Y) at (-1.48, -0.85) {Y};
    \node[node style] (Z) at (1.48, -0.86) {Z};

    \draw[edge style] (Z) -- node[above right] {65} (X);
    \draw[edge style] (X) -- node[above left] {5} (Y);
    \draw[edge style] (Y) -- node[below] {2} (Z);
\end{tikzpicture}
```

Die Bellman-Ford-Gleichung für Distanz-Vektor-Routing:
$$D_{ich}(X) = \min(\text{direkte Kosten zu} \; X, \; \text{Kosten zum Nachbarn} + D_{Nachbar}(X))$$
$$D_{x}(y) = \min_{v}\{ c(x,v) + D_{v}(y) \}$$

### A: konvergierte Distanztabellen

| $D_{Y}$ | $X$ | $Z$ |
| ------- | --- | --- |
| $X$     | $5$ | $9$ |
$D_{Y}(X) = 5 \; \text{über} \; X$

| $D_{Z}$ | $X$  | $Y$ |
| ------- | ---- | --- |
| $X$     | $65$ | $7$ |
$D_Z(X) = 7 \; \text{über} \; Y$

### B: ohne Poisoned Reverse

zum Zeitpunkt $t_{0}$:

```tikz

\begin{tikzpicture}[
    node style/.style={
        circle,
        draw=black,
        thick,
        minimum size=1cm,
        font=\bfseries
    },
    edge style/.style={
        thick
    }
]
    \node[node style] (X) at (0, 1.71) {X};
    \node[node style] (Y) at (-1.48, -0.85) {Y};
    \node[node style] (Z) at (1.48, -0.86) {Z};

    \draw[edge style] (Z) -- node[above right] {65} (X);
    \draw[edge style] (X) -- node[above left] {80} (Y);
    \draw[edge style] (Y) -- node[below] {2} (Z);
\end{tikzpicture}
```

| Zeit    | $D_{Y}(X)$              | $D_{Z}(X)$              |
| ------- | ----------------------- | ----------------------- |
| $t_{1}$ | $\min(80, 2 + 7) = 9$   | $\min(65, 2 + 5) = 7$   |
| $t_{2}$ | $\min(80, 2 + 7) = 9$   | $\min(65, 2 + 9) = 11$  |
| $t_{3}$ | $\min(80, 2 + 11) = 13$ | $\min(65, 2 + 9) = 11$  |
| $t_{4}$ | $\min(80, 2 + 11) = 13$ | $\min(65, 2 + 13) = 15$ |

### C: Konvergenz mit Poisoned Reverse

| Zeit               | $D_{Y}(X)$                  | $D_{Z}(X)$                  |
| ------------------ | --------------------------- | --------------------------- |
| $\text{vor }t_{0}$ | $\min(5, 2 + \infty) = 5$   | $\min(65, 2 + 5) = 7$       |
| $t_{1}$            | $\min(80, 2 + \infty) = 80$ | $\min(65, 2 + 5) = 7$       |
| $t_{2}$            | $\min(80, 2 + \infty) = 80$ | $\min(65, 2 + 80) = 65$     |
| $t_{3}$            | $\min(80, 2 + 65) = 67$     | $\min(65, 2 + 80) = 65$     |
| $t_{4}$            | $\min(80, 2 + 65) = 67$     | $\min(65, 2 + \infty) = 65$ |

> Warum ist dieses Verfahren für 4-Knoten-Schleifen nicht geeignet?

Beim Poisoned-Reverse-Verfahren kennt jeder Knoten nur seinen direkten nächsten Hop (Nachbarn), nicht den gesamten Pfad zum Ziel. Deswegen verhindert das Verfahren nur direkte 2-Knoten-Schleifen. Bei Schleifen mit 3 oder mehr Routern (Knoten), zum Beispiel 4 Knoten inklusive Ziel $X\text{:} \; \; W \to Z \to Y \to X$, meldet $W$ zwar $\infty$ an $Z$, aber weiterhin eine endliche Distanz an $Y$, sodass dennoch eine Routing-Schleife ($Y \to W \to Z \to Y$) und Count-to-Infinity entstehen können.

## AUFGABE 4

- $A, B, C$: Provider-AS (ISPs)
- $W, Y$: Kunden (von $A$ bzw. $C$)
- $X$: Dual-Homed Kunde (bei B und C)

### A

$B$ annonciert diesen Pfad nicht an $C$, weil $W$ nur ein Kunde von $A$ ist. Nach den wirtschaftlichen BGP-Export-Policies leitet ein Provider-AS nur dann Transitverkehr weiter, wenn mindestens eine der beteiligten Seiten ein zahlender Kunde ist; andernfalls würde B kostenlos Transitverkehr zwischen A und C transportieren. 

Weil X nur ein Kunde ist, leitet X keinen Transitverkehr zwischen B und C weiter. Als Dual-Homed-Kunde nutzt X beide Provider nur für den eigenen Datenverkehr und Redundanz. Über BGP-Export-Policies verhindert X dies, indem es von B gelernte Routen nicht an C annonciert (und umgekehrt).

### B

$$\text{Stretch-Faktor} = \frac{\text{Gesamte IP-Hops über den Overlay-Pfad}}{\text{IP-Hops über den direkten IP-Pfad}} = \frac{5 + 3 + 6}{5} = \frac{14}{5} = 2,8$$

Dieser Faktor zeigt uns, dass der Overlay-Pfad 2,8-mal so viele IP-Hops benötigt wie der direkte IP-Pfad.

## AUFGABE 5

- `172.20.0.0/22`

### A

- $2^{h} - 2 \ge \; \text{benötigte Hosts}$
- $2^{h} = \text{ Blockgröße, } 32 - h = \text{ Präfix}$
- Subnetzmaske: $255.255.255.(256 - 2^{h})$ (für $h \le 8$)


| Subnetz        |          Bedarf           | Host-Bits ($h$) | Präfix        | Netzadresse (CIDR) | Subnetzmaske      | Nutzbarer Hostbereich           | Broadcast-Adresse |
| :------------- | :-----------------------: | :-------------: | ------------- | :----------------- | :---------------- | :------------------------------ | :---------------- |
| **F&E**        |  $120 + 25 = 145$ Hosts   | $h = 8$ ($254$) | $32 - 8 = 24$ | `172.20.0.0/24`    | `255.255.255.0`   | `172.20.0.1` – `172.20.0.254`   | `172.20.0.255`    |
| **Produktion** |   $60 + 10 = 70$ Hosts    | $h = 7$ ($126$) | $32 - 7 = 25$ | `172.20.1.0/25`    | `255.255.255.128` | `172.20.1.1` – `172.20.1.126`   | `172.20.1.127`    |
| **Verwaltung** |    $20 + 5 = 25$ Hosts    | $h = 5$ ($30$)  | $32 - 5 = 27$ | `172.20.1.128/27`  | `255.255.255.224` | `172.20.1.129` – `172.20.1.158` | `172.20.1.159`    |
| **WAN-Link 1** | $2$ (für eine Verbindung) |  $h = 2$ ($2$)  | $32 - 2 = 30$ | `172.20.1.160/30`  | `255.255.255.252` | `172.20.1.161` – `172.20.1.162` | `172.20.1.163`    |
| **WAN-Link 2** | $2$ (für eine Verbindung) |  $h = 2$ ($2$)  | $32 - 2 = 30$ | `172.20.1.164/30`  | `255.255.255.252` | `172.20.1.165` – `172.20.1.166` | `172.20.1.167`    |
| **WAN-Link 3** | $2$ (für eine Verbindung) |  $h = 2$ ($2$)  | $32 - 2 = 30$ | `172.20.1.168/30`  | `255.255.255.252` | `172.20.1.169` – `172.20.1.170` | `172.20.1.171`    |

### B

- Ziel-IP: $200.23.(24 + (4 \mod 4)).(10 \cdot 5)$ = `200.23.24.50` = `11001000 00010111 00011000 00110010`

```
11001000 00010111 00011000 00110010 - Ziel-IP
11001000 00010111 00010... - Interface 0
11001000 00010111 00011000 ... - Interface 1
11001000 00010111 00011... - Interface 2
Sonst - Interface 3
```

Sowohl Interface 1 (24 Bit) als auch Interface 2 (21 Bit) stimmen mit der Ziel-IP überein. Nach dem Prinzip des Longest Prefix Matching (LPM) wird **Interface 1** gewählt, weil es das längste übereinstimmende Präfix (24 Bit) hat.
