<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:1f3347,100:0284c7&height=170&section=header&text=Softwareunternehmen%20mit%203%20Standorten&fontSize=30&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=INF%20209%20%E2%80%93%20Rechnernetze%20%7C%20Gruppe%204%20(G%3D4%2C%20K%3D5)&descAlignY=58&descSize=16" width="100%" alt="Header Banner" />

<a href="https://github.com/emreberkayguntekin/Softwareunternehmen-mit-3-Standorte">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=18&duration=3200&pause=900&color=38BDF8&center=true&vCenter=true&width=720&lines=Zentrale+Istanbul+%E2%86%94+Filiale+Ankara+%E2%86%94+Filiale+Izmir;Dreiecks-WAN+%7C+VLAN+10%2F20%2F30+%7C+SSHv2+(Level+1%2F5%2F15);Port+Security+(SecureSticky%2C+0+Violations)+%7C+Extended+ACL" alt="Typing Animation" />
</a>

<p>
  <img src="https://img.shields.io/badge/Modul-INF%20209%20Rechnernetze-1f3347?style=for-the-badge" alt="Modul" />
  <img src="https://img.shields.io/badge/Gruppe-4%20(G%3D4%2C%20K%3D5)-2563eb?style=for-the-badge" alt="Gruppe" />
  <img src="https://img.shields.io/badge/Szenario-2%20%7C%203%20Standorte-0f766e?style=for-the-badge" alt="Szenario" />
  <img src="https://img.shields.io/badge/Simulation-Cisco%20Packet%20Tracer-0284c7?style=for-the-badge" alt="Simulation" />
</p>

<p>
  <b>Türkisch-Deutsche Universität (TAÜ) · Technische Fakultät · Fachbereich Technische Informatik</b><br />
  <b>Dozent:</b> Prof. Dr. Murat BEKEN · <b>Abgabe:</b> 30.12.2026 (10:00–11:00 Uhr, Raum C 305)
</p>

</div>

---

## 📋 Überblick

Dieses Repository enthält das Abschlussprojekt für **Szenario 2: Softwareunternehmen mit 3 Standorten** (**Zentrale Istanbul**, **Filiale Ankara** und **Filiale Izmir**). Das Netzwerk verbindet alle drei Standorte über eine **Dreiecks-WAN-Architektur** und setzt durchgängige Segmentierung (`VLAN 10 / 20 / 30`), Layer-2-Härtung (**Port Security**), rollenbasierten **SSHv2-Zugriff** (Level 1 / 5 / 15) sowie **Extended ACLs** um.

Zusätzlich umfasst **Teil A** die vollständigen, schrittweisen Lösungen aller 10 analytischen Netzwerkaufgaben mit den gruppenspezifischen Originalitätsparametern **`G = 4`** und **`K = 5`**.

---

## 👥 Projektgruppe & Originalitätsparameter

| Nr. | Vor- und Nachname | Matrikelnummer | `mod 100` |
| :-: | :--- | :---: | :---: |
| 1 | Kıvanç Kahraman | `240503031` | `31` |
| 2 | Alp Akkaya | `240503038` | `38` |
| 3 | Mehmet Mesut Mıhoğlu | `240503028` | `28` |
| 4 | Emir Daştekin | `230503047` | `47` |
| 5 | Emre Berkay Güntekin | `250503069` | `69` |

> **Gruppennummer:** `G = 4`  
> **Gruppenkonstante:** `K = (31 + 38 + 28 + 47 + 69) mod 10 + 2 = 213 mod 10 + 2 = 5`

---

## 🏗️ Animierte Dreiecks-WAN-Topologie

<div align="center">
    <img src="assets/wan_topology.svg" alt="Animierte Dreiecks-WAN-Topologie (Istanbul, Ankara, Izmir)" width="100%" />
</div>

### Geräte- und IP-Übersicht

| Standort | Adressraum | Router | Layer-3-Switch(es) | Access-Switch | Gesicherte Ports |
| :--- | :---: | :--- | :--- | :--- | :---: |
| **Istanbul (Zentrale)** | `10.30.0.x` | `ISTANBUL` (`10.30.0.161`) | `L3-SW-ISTANBUL1` (`.130`)<br>`L3-SW-ISTANBUL2` (`.131`) | `SW-ISTANBUL-ACC` (`.140`) | `Fa0/1 – Fa0/8` |
| **Ankara (Filiale A)** | `10.10.0.x` | `ANKARA` (`10.10.0.161`) | `L3-SW-ANK1` (`.130`) | `SW-ANKARA-ACC` (`.140`) | `Fa0/1 – Fa0/4` |
| **Izmir (Filiale B)** | `10.20.0.x` | `IZMIR` (`10.20.0.161`) | `L3-SW-IZMIR1` (`.130`) | `SW-IZMIR-ACC` (`.140`) | `Fa0/1 – Fa0/4` |

---

## 🔒 Sicherheitskonzept

### Rollenbasierter SSHv2-Zugriff (alle Router, L3- und Access-Switches)

| Konto | Protokoll | Privilege Level | Berechtigungen |
| :--- | :---: | :---: | :--- |
| `admin` | SSHv2 | **15** | Vollzugriff (Konfiguration & Verwaltung, `#`) |
| `operator` | SSHv2 | **5** | Eingeschränkter Betriebs- & Prüfzugriff (`#`) |
| `spectator` | SSHv2 | **1** | Nur Lesezugriff (User EXEC Mode, `>`) |

### Schicht 2 & Schicht 3/4

- **VLAN-Segmentierung:** Einheitliche Trennung in `VLAN 10`, `VLAN 20` und `VLAN 30` an allen drei Standorten (`802.1Q`-Trunking).
- **Port Security:** `SecureSticky` auf allen aktiven Access-Ports (`MaxSecureAddr = 2`, Aktion `Shutdown`, **0 Verstöße** in den verifizierten Tests).
- **Extended ACLs:** Selektive Filterung zwischen VLANs und Standorten — verifizierte Blockierung unerlaubter Zugriffe auf Management-IPs (`.140`, ICMP `Destination host unreachable`, 100 % Verlust) bei gleichzeitiger Erreichbarkeit freigegebener Ziele (`10.30.0.180`, 0 % Verlust, `0–3 ms` RTT).

---

## 🧮 Teil A – Ergebnisse im Überblick (`G = 4`, `K = 5`)

<details>
<summary><b>Alle 10 analytischen Lösungen anzeigen</b></summary>

| Aufg. | Thema | Zentrale Ergebnisse |
| :---: | :--- | :--- |
| **1** | Ausbreitungsverzögerung & BDP | `d_prop = 10 ms` · `BDP = 5 Mbit` · `T_total = 20,24 ms` |
| **2** | Pipelining / Fragmentierung | Ohne: `25,6 ms` · Mit (`P = 4`): `11,2224 ms` |
| **3** | Distanzvektor & Count-to-Infinity | Vor `t0`: `D_Y(X)=5`, `D_Z(X)=7` · Nach `t0` (`c=80`): `t1–t4` inkl. Poisoned Reverse |
| **4** | BGP-Policies & Stretch-Faktor | Kein Transit über B/X · Overlay-Stretch `14/5 = 2,8` |
| **5** | VLSM (`172.20.0.0/22`) & LPM | F&E `/24`, Produktion `/25`, Verwaltung `/27`, 3× `/30` · LPM: **Interface 1** |
| **6** | IPv6 EUI-64 & NAT/PAT | `2001:db8:a0:4:9242:feff:fe0e:1913/64` · PAT-Tabelle (WAN `138.76.29.14`) |
| **7** | Stop-and-Wait & UDP-Checksum | `U = 0,0692 %` · `R_eff = 86,48 KB/s` · Checksum `0x443F` |
| **8** | TCP-Stau- & Flusskontrolle | `ssthresh = 26 MSS` · `rwnd = 53.537 Byte (≈ 52,28 KB)` + Sägezahn-Diagramm |
| **9** | Warteschlangentheorie (Little) | `m_min = 6` · M/M/7: `ρ = 0,7619`, `T = 24,91 s` vs. 7×M/M/1: `84 s` |
| **10** | Multicast-MAC & RPF/Pruning | `01-00-5E-0E-19-05` (31 Kollisionen) · Pruned Tree `R1 → R2 → {R3, R4}` |

</details>

---

## 📂 Repository-Struktur

```text
Softwareunternehmen-mit-3-Standorte/
├── README.md
├── assets/
│   └── wan_topology.gif                        # Animierte Dreiecks-WAN-Grafik
├── 01_Teil_A_Aufgaben/
│   ├── Parameters/
│   │   └── gruppenparameter.md                 # G=4, K=5 Herleitung
│   ├── Computernetze_Lösungen_Aufgaben_1_5/    # Lösungen 1–5 (MD & PDF)
│   ├── Computernetze_Lösungen_Aufgaben_6_10/   # Lösungen 6–10 (MD & Diagramme)
│   └── Solutions/
│       └── Computernetze_Aufgaben_1_10.ipynb   # Notebook mit Berechnungen
├── 02_Projektbericht/
│   ├── INF209_Gruppe4_Projektbericht.pdf       # Finaler Projektbericht (PDF)
│   └── security/                               # Sicherheits- & ACL-Vorlagen
├── 03_Simulation/
│   ├── projekt_bitti.pkt                       # Packet Tracer Projekt
│   ├── projekt_bitti2.pkt                      # Aktuelle Packet Tracer Datei
│   ├── Eskiler/                                # Frühere Zwischenstände
│   └── pingler/                                # CLI-Nachweise (Ping, ACL, Port Security, SSHv2)
│       ├── ankara/
│       ├── istanbul/
│       ├── izmir/
│       ├── extend-acl(pingler)/
│       ├── şehirler arası ping .png
│       └── şehirler arası ping1).png
└── GitHub Release (Tag: demo-proof.video)
    └── demo-proof.mp4                          # Bildschirmaufnahme / Funktionsnachweis-Video

```

---

## ✅ Nachweise im Repository

- [x] Gruppenspezifische Parameter (`G = 4`, `K = 5`) und vollständige Lösungen **Teil A (Aufgaben 1–10)**
- [x] Diagramme für **TCP-Sägezahn** (Aufgabe 8) und **Multicast RPF/Pruning** (Aufgabe 10)
- [x] Lauffähige Cisco Packet Tracer Simulation (`03_Simulation/projekt_bitti2.pkt`)
- [x] Standortübergreifende **Ping-Tests** (`10.10.0.x` ↔ `10.20.0.x` ↔ `10.30.0.x`)
- [x] **Extended-ACL**-Verifikation (blockierte Management-IPs vs. erreichbare Hosts)
- [x] **Port-Security**-Nachweise (`SecureSticky`, `Shutdown`, 0 Violations) für Istanbul, Ankara & Izmir
- [x] **SSHv2-Rollennachweise** (Privilege Level 15 / 5 / 1) auf allen Routern, L3- und Access-Switches

<div align="center">

<sub>INF 209 – Rechnernetze · Türkisch-Deutsche Universität · Gruppe 4 (2026)</sub>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0284c7,50:1f3347,100:0d1117&height=90&section=footer" width="100%" alt="Footer Banner" />

</div>
