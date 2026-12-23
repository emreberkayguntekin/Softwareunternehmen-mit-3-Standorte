# Softwareunternehmen-mit-3-Standorte- / Üç Coğrafi Ofisli Yazılım Şirketi
## Rechnernetze - Abschlussprojekt / Bilgisayar Ağları - Final Projesi

- **Modul / Ders:** INF 209 – Rechnernetze / Bilgisayar Ağları
- **Dozent / Ders Sorumlusu:** Prof. Dr. Murat BEKEN
- **Format / Çalışma Biçimi:** Gruppenprojekt (4–5 Personen) / 4–5 Kişilik Grup
- **Simulationswerkzeug / Simülasyon Aracı:** Cisco Packet Tracer / GNS3
- **Teilnahmebedingung / Katılım Koşulu:** Alle Gruppenmitglieder sind in die Umsetzung und Präsentation eingebunden / Tüm grup üyeleri uygulama ve sunum sürecinde yer alır

---

## Gruppenspezifische Originalitätsparameter / Gruba Özel Özgünlük Parametreleri

Für die Ausarbeitung von **Teil A** / **Bölüm A** werden individuelle Parameter verwendet:

- **G (Gruppennummer / Grup Numarası):** Vom Dozenten zugewiesene Gruppennummer (`G = 1, 2, 3, ...`)
- **K (Gruppenkonstante / Grup Kimlik Sabiti):** `K = ( Σ (MatrikelNr_i mod 100) ) mod 10 + 2` (`2 ≤ K ≤ 11`)

> Herleitung und Nachweise / Türetme ve doğrulama notları: `part-a-analytics/parameters.md`

---

## Überblick zu Szenario 2 / Senaryo 2 Özeti (Teil B / Bölüm B – 50 Punkte / Puan)

- **Geografische Standorte / Coğrafi Yerleşkeler:** Zentrale Istanbul + Filiale Ankara (A) + Filiale Izmir (B) über ein **Dreiecks-WAN** (inkl. WAN-/ISP-Backbone mit mindestens 2 Routern) — İstanbul Merkez + Ankara Şubesi (A) + İzmir Şubesi (B) üzerinden **Üçgen WAN** omurgası
- **Benutzerrollen / Kullanıcı Rolleri:** Geschäftsführung/Admin, Mitarbeitende, Filialleitung (getrennte VLANs/Subnetze sowie 3 Geräte-Admin-Berechtigungsstufen)
- **Routing & Redundanz / Yönlendirme ve Yedeklilik:** OSPF / EIGRP (bzw. OSPFv3), HSRP-Redundanz für Gateways, DHCP-Relay
- **Mehrschichtige Sicherheit / Çok Katmanlı Güvenlik (Defense-in-Depth):** VLANs, Port Security, DHCP Snooping, Named Extended ACL / IPv6-ACL, SSHv2 (Telnet deaktiviert), AAA/RADIUS, Syslog, NTP sowie bei Bedarf IPSec VPN / NAT
- **Standortübergreifende Transfers & Tests / Şubeler Arası Transferler ve Testler:**
  - **FTP-, SMTP- und POP3-Transfers** aus den Filialen an die Zentrale
  - Konvergenz- und Routenanalyse bei Ausfall einer WAN-Verbindung
  - Mindestens **20 Pings** (Ø RTT, Paketverlust %) und **Tracert**-Protokolle
  - **Simulation-Mode**-Nachweise sowie kommentiertes Funktionsnachweis-Video

---

## Pflichtbestandteile / Zorunlu Teslim Kalemleri (4 Materialien / Materyal)

| Nr. / No. | Bestandteil / Materyal | Pfad im Repository / Depodaki Yol | Status / Durum |
| :- | :--- | :--- | :---: |
| 1 | **Teil A – 10 analytische Aufgaben & Lösungen** / Bölüm A – 10 analitik soru ve çözümleri | `part-a-analytics/solutions-part-a.md` | [ ] |
| 2 | **Technischer Projektbericht (PDF)** / Teknik proje raporu (PDF) | `docs/report/INF209_GruppeX_Bericht.pdf` | [ ] |
| 3 | **Simulationsdatei (`.pkt` / GNS3)** / Simülasyon dosyası | `simulation/packet-tracer/inf209_scenario2_final.pkt` | [ ] |
| 4 | **Funktionsnachweis-Video (`.mp4`)** / Çalıştığının ispatı videosu | `media/demo-proof.mp4` (bzw. `simulation/evidence/simulation-video-link.md`) | [ ] |

---

## Verzeichnisübersicht / Dizin Yapısı

- `docs/addressing/` – VLSM-/IPv6-Adressierungspläne und VLAN-Matrizen / VLSM/IPv6 adresleme planları ve VLAN matrisleri
- `docs/security/` – ACL-Regeln, AAA/RADIUS-Konzept und SSHv2-Rollen / ACL kuralları, AAA/RADIUS kurgusu ve SSHv2 rolleri
- `docs/diagrams/` – Topologie-, Failover- und Analyse-Diagramme / Topoloji, failover ve analiz diyagramları
- `part-a-analytics/` – `G`/`K`-Parameter und schrittweise Lösungen der 10 Aufgaben
- `simulation/configs/` – Gerätespezifische Konfigurationssicherungen (`show running-config`)
- `simulation/evidence/` – Ping-/Tracert-Tabellen, Konvergenz-Logs und Videolink

---

## Test- und Prüfungs-Checkliste / Test ve Kontrol Listesi

- [ ] Ungenutzte Switch-Ports sind administrativ deaktiviert (`shutdown`) / Boş switch portları kapalı
- [ ] Port Security und DHCP Snooping sind aktiv und getestet
- [ ] FTP-, SMTP- und POP3-Zugriffe zwischen Filialen und Zentrale funktionieren
- [ ] HSRP-Failover und Routing-Konvergenz nach WAN-Trennung sind dokumentiert
- [ ] 20+ Pings, `tracert`-Ausgaben und `Simulation-Mode`-Belege sind hinterlegt
- [ ] Aufgabenverteilung innerhalb der Gruppe ist klar dokumentiert / Grup içi görev dağılımı net

---

## Bewertungsrubrik / Değerlendirme Rubriği (Gesamt / Toplam: 100 Punkte / Puan)

- **Teil A / Bölüm A (10 analytische Aufgaben / analitik soru):** 40 Punkte / Puan
- **Teil B.1 / Bölüm B.1 (Multi-Standort-Topologie & Dienste):** 15 Punkte / Puan
- **Teil B.2 / Bölüm B.2 (Sicherheitsschichten & Rollen):** 15 Punkte / Puan
- **Teil B.3 / Bölüm B.3 (Datentransfer & Leistungstests):** 20 Punkte / Puan
- **Bericht, `.pkt`-Datei & Gesamtstruktur:** 10 Punkte / Puan
