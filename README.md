# Softwareunternehmen-mit-3-Standorte-
## Rechnernetze - Abschlussprojekt

- **Modul:** INF 209 – Rechnernetze
- **Dozent:** Prof. Dr. Murat BEKEN
- **Format:** Gruppenprojekt 
- **Simulationswerkzeug:** Cisco Packet Tracer / GNS3
- **Teilnahmebedingung:** Alle Gruppenmitglieder sind in die Umsetzung und Präsentation eingebunden

---

## Gruppenspezifische Originalitätsparameter

Für die Ausarbeitung von **Teil A** werden individuelle Parameter verwendet:

- **G (Gruppennummer):** Vom Dozenten zugewiesene Gruppennummer (`G  = 1, 2, 3, ...`)
- **K (Gruppenkonstante):** `K = ( Σ (MatrikelNr_i mod 100) ) mod 10 + 2` (`2 ≤ K ≤ 11`)

> Herleitung und Nachweise: `part-a-analytics/parameters.md`

---

## Überblick zu Szenario 2 

- **Geografische Standorte:** Zentrale Istanbul + Filiale Ankara (A) + Filiale Izmir (B) über ein **Dreiecks-WAN** (inkl. WAN-/ISP-Backbone mit mindestens 2 Routern)
- **Benutzerrollen:** Geschäftsführung/Admin, Mitarbeitende, Filialleitung (getrennte VLANs/Subnetze sowie 3 Geräte-Admin-Berechtigungsstufen)
- **Routing & Redundanz:** OSPF / EIGRP (bzw. OSPFv3), HSRP-Redundanz für Gateways, DHCP-Relay
- **Mehrschichtige Sicherheit (Defense-in-Depth):** VLANs, Port Security, DHCP Snooping, Named Extended ACL / IPv6-ACL, SSHv2 (Telnet deaktiviert), AAA/RADIUS, Syslog, NTP sowie bei Bedarf IPSec VPN / NAT
- **Standortübergreifende Transfers & Tests:**
  - **FTP-, SMTP- und POP3-Transfers** aus den Filialen an die Zentrale
  - Konvergenz- und Routenanalyse bei Ausfall einer WAN-Verbindung
  - Mindestens **20 Pings** (Ø RTT, Paketverlust %) und **Tracert**-Protokolle
  - **Simulation-Mode**-Nachweise sowie kommentiertes Funktionsnachweis-Video

---

## Pflichtbestandteile (4 Materialien)

| Nr. | Bestandteil | Pfad im Repository | Status |
| :- | :--- | :--- | :---: |
| 1 | **Teil A – 10 analytische Aufgaben & Lösungen** | `part-a-analytics/solutions-part-a.md` | [ ] |
| 2 | **Technischer Projektbericht (PDF)** | `docs/report/INF209_GruppeX_Bericht.pdf` | [ ] |
| 3 | **Simulationsdatei (`.pkt` / GNS3)** | `simulation/packet-tracer/inf209_scenario2_final.pkt` | [ ] |
| 4 | **Funktionsnachweis-Video (`.mp4`)** | `media/demo-proof.mp4` (bzw. `simulation/evidence/simulation-video-link.md`) | [ ] |

---

## Verzeichnisübersicht

- `docs/addressing/` – VLSM-/IPv6-Adressierungspläne und VLAN-Matrizen
- `docs/security/` – ACL-Regeln, AAA/RADIUS-Konzept und SSHv2-Rollen
- `docs/diagrams/` – Topologie-, Failover- und Analyse-Diagramme
- `part-a-analytics/` – `G`/`K`-Parameter und schrittweise Lösungen der 10 Aufgaben
- `simulation/configs/` – Gerätespezifische Konfigurationssicherungen (`show running-config`)
- `simulation/evidence/` – Ping-/Tracert-Tabellen, Konvergenz-Logs und Videolink

---

# Üç Coğrafi Ofisli Yazılım Şirketi
## Bilgisayar Ağları - Final Projesi 

---

- **Ders:** INF 209 – Bilgisayar Ağları[span_0](start_span)[span_0](end_span)
- **Ders Sorumlusu:** Prof. Dr. Murat BEKEN[span_1](start_span)[span_1](end_span)
- **Çalışma Biçimi:** 4–5 Kişilik Grup[span_2](start_span)[span_2](end_span)
- **Simülasyon Aracı:** Cisco Packet Tracer / GNS3[span_3](start_span)[span_3](end_span)
- **Katılım Koşulu:** Tüm grup üyeleri uygulama ve sunum sürecinde yer alır[span_4](start_span)[span_4](end_span)

---

## Gruba Özel Özgünlük Parametreleri

**Bölüm A** çözümlerinde gruba özel sayısal parametreler kullanılır[span_5](start_span)[span_5](end_span):

- **G (Grup Numarası):** Ders sorumlusu tarafından atanan grup numarası (`G = 1, 2, 3, ...`)[span_6](start_span)[span_6](end_span)
- **K (Grup Kimlik Sabiti):** `K = ( Σ (ÖğrenciNo_i mod 100) ) mod 10 + 2` (`2 ≤ K ≤ 11`)[span_7](start_span)[span_7](end_span)

> Türetme ve doğrulama notları: `part-a-analytics/parameters.md`

---

## Senaryo 2 Özeti (Bölüm B – 50 Puan)

- **Coğrafi Yerleşkeler:** İstanbul Merkez + Ankara Şubesi (A) + İzmir Şubesi (B) üzerinden **Üçgen WAN** omurgası (en az 2 yönlendiricili WAN/ISS yapısı dahil)[span_8](start_span)[span_8](end_span)
- **Kullanıcı Rolleri:** Yönetim/Admin, Çalışanlar, Şube Müdürlüğü (ayrı VLAN/alt ağlar ve 3 cihaz yönetim yetki seviyesi)[span_9](start_span)[span_9](end_span)
- **Yönlendirme ve Yedeklilik:** OSPF / EIGRP (veya OSPFv3), ağ geçitleri için HSRP yedekliliği, DHCP Relay[span_10](start_span)[span_10](end_span)
- **Çok Katmanlı Güvenlik (Defense-in-Depth):** VLAN'lar, Port Security, DHCP Snooping, Named Extended ACL / IPv6 ACL, SSHv2 (Telnet kapalı), AAA/RADIUS, Syslog, NTP ve gerektiğinde IPSec VPN / NAT[span_11](start_span)[span_11](end_span)
- **Şubeler Arası Transferler ve Testler:**
  - Şubelerden merkeze **FTP, SMTP ve POP3** aktarımları[span_12](start_span)[span_12](end_span)
  - WAN bağlantısı koptuğunda yakınsama ve rota analizi[span_13](start_span)[span_13](end_span)
  - En az **20 ping** (ort. RTT, paket kaybı %) ve **tracert** kayıtları[span_14](start_span)[span_14](end_span)
  - **Simulation Mode** kanıtları ve açıklamalı çalıştığının ispatı videosu[span_15](start_span)[span_15](end_span)

---

## Zorunlu Teslim Kalemleri (4 Materyal)

| No. | Materyal | Depodaki Yol | Durum |
| :- | :--- | :--- | :---: |
| 1 | **Bölüm A – 10 analitik soru ve çözümleri** | `part-a-analytics/solutions-part-a.md` | [ ] |
| 2 | **Teknik proje raporu (PDF)** | `docs/report/INF209_GruppeX_Bericht.pdf` | [ ] |
| 3 | **Simülasyon dosyası (`.pkt` / GNS3)** | `simulation/packet-tracer/inf209_scenario2_final.pkt` | [ ] |
| 4 | **Çalıştığının ispatı videosu (`.mp4`)** | `media/demo-proof.mp4` (veya `simulation/evidence/simulation-video-link.md`) | [ ] |

---

## Dizin Yapısı

- `docs/addressing/` – VLSM/IPv6 adresleme planları ve VLAN matrisleri[span_16](start_span)[span_16](end_span)
- `docs/security/` – ACL kuralları, AAA/RADIUS kurgusu ve SSHv2 rolleri[span_17](start_span)[span_17](end_span)
- `docs/diagrams/` – Topoloji, failover ve analiz diyagramları[span_18](start_span)[span_18](end_span)
- `part-a-analytics/` – `G`/`K` parametreleri ve 10 sorunun adım adım çözümleri[span_19](start_span)[span_19](end_span)
- `simulation/configs/` – Cihaz bazlı yedek konfigürasyonlar (`show running-config`)
- `simulation/evidence/` – Ping/tracert tabloları, yakınsama günlükleri ve video bağlantısı[span_20](start_span)[span_20](end_span)

---

## Test ve Kontrol Listesi

- [ ] Boş switch portları yönetimsel olarak kapalı (`shutdown`)[span_21](start_span)[span_21](end_span)
- [ ] Port Security ve DHCP Snooping etkin ve test edilmiş[span_22](start_span)[span_22](end_span)
- [ ] Şubeler ile merkez arasında FTP, SMTP ve POP3 erişimi çalışıyor[span_23](start_span)[span_23](end_span)
- [ ] WAN kopması sonrası HSRP failover ve yönlendirme yakınsaması belgelenmiş[span_24](start_span)[span_24](end_span)
- [ ] 20+ ping, `tracert` çıktıları ve `Simulation Mode` kanıtları eklenmiş[span_25](start_span)[span_25](end_span)
- [ ] Grup içi görev dağılımı açıkça yazılmış[span_26](start_span)[span_26](end_span)

---

## Değerlendirme Rubriği (Toplam: 100 Puan)

- **Bölüm A (10 analitik soru):** 40 Puan[span_27](start_span)[span_27](end_span)
- **Bölüm B.1 (Çok şubeli topoloji ve servisler):** 15 Puan[span_28](start_span)[span_28](end_span)
- **Bölüm B.2 (Güvenlik katmanları ve roller):** 15 Puan[span_29](start_span)[span_29](end_span)
- **Bölüm B.3 (Veri transferi ve performans testleri):** 20 Puan[span_30](start_span)[span_30](end_span)
- **Rapor, `.pkt` dosyası ve genel yapı:** 10 Puan[span_31](start_span)[span_31](end_span)


## Test- und Prüfungs-Checkliste

- [ ] Ungenutzte Switch-Ports sind administrativ deaktiviert (`shutdown`)
- [ ] Port Security und DHCP Snooping sind aktiv und getestet
- [ ] FTP-, SMTP- und POP3-Zugriffe zwischen Filialen und Zentrale funktionieren
- [ ] HSRP-Failover und Routing-Konvergenz nach WAN-Trennung sind dokumentiert
- [ ] 20+ Pings, `tracert`-Ausgaben und `Simulation-Mode`-Belege sind hinterlegt
- [ ] Aufgabenverteilung innerhalb der Gruppe ist klar dokumentiert

---


- **Ders:** INF 209 – Bilgisayar Ağları[span_0](start_span)[span_0](end_span)
- **Ders Sorumlusu:** Prof. Dr. Murat BEKEN[span_1](start_span)[span_1](end_span)
- **Çalışma Biçimi:** 4–5 Kişilik Grup[span_2](start_span)[span_2](end_span)
- **Simülasyon Aracı:** Cisco Packet Tracer / GNS3[span_3](start_span)[span_3](end_span)
- **Katılım Koşulu:** Tüm grup üyeleri uygulama ve sunum sürecinde yer alır[span_4](start_span)[span_4](end_span)

---

## Gruba Özel Özgünlük Parametreleri

**Bölüm A** çözümlerinde gruba özel sayısal parametreler kullanılır[span_5](start_span)[span_5](end_span):

- **G (Grup Numarası):** Ders sorumlusu tarafından atanan grup numarası (`G = 1, 2, 3, ...`)[span_6](start_span)[span_6](end_span)
- **K (Grup Kimlik Sabiti):** `K = ( Σ (ÖğrenciNo_i mod 100) ) mod 10 + 2` (`2 ≤ K ≤ 11`)[span_7](start_span)[span_7](end_span)

> Türetme ve doğrulama notları: `part-a-analytics/parameters.md`

---

## Senaryo 2 Özeti 

- **Coğrafi Yerleşkeler:** İstanbul Merkez + Ankara Şubesi (A) + İzmir Şubesi (B) üzerinden **Üçgen WAN** omurgası (en az 2 yönlendiricili WAN/ISS yapısı dahil)[span_8](start_span)[span_8](end_span)
- **Kullanıcı Rolleri:** Yönetim/Admin, Çalışanlar, Şube Müdürlüğü (ayrı VLAN/alt ağlar ve 3 cihaz yönetim yetki seviyesi)[span_9](start_span)[span_9](end_span)
- **Yönlendirme ve Yedeklilik:** OSPF / EIGRP (veya OSPFv3), ağ geçitleri için HSRP yedekliliği, DHCP Relay[span_10](start_span)[span_10](end_span)
- **Çok Katmanlı Güvenlik (Defense-in-Depth):** VLAN'lar, Port Security, DHCP Snooping, Named Extended ACL / IPv6 ACL, SSHv2 (Telnet kapalı), AAA/RADIUS, Syslog, NTP ve gerektiğinde IPSec VPN / NAT[span_11](start_span)[span_11](end_span)
- **Şubeler Arası Transferler ve Testler:**
  - Şubelerden merkeze **FTP, SMTP ve POP3** aktarımları[span_12](start_span)[span_12](end_span)
  - WAN bağlantısı koptuğunda yakınsama ve rota analizi[span_13](start_span)[span_13](end_span)
  - En az **20 ping** (ort. RTT, paket kaybı %) ve **tracert** kayıtları[span_14](start_span)[span_14](end_span)
  - **Simulation Mode** kanıtları ve açıklamalı çalıştığının ispatı videosu[span_15](start_span)[span_15](end_span)

---

# INF 209 – Bilgisayar Ağları (Rechnernetze)
## Final Projesi – Senaryo 2: Üç Coğrafi Ofisli Yazılım Şirketi

- **Ders:** INF 209 – Bilgisayar Ağları[span_0](start_span)[span_0](end_span)
- **Ders Sorumlusu:** Prof. Dr. Murat BEKEN[span_1](start_span)[span_1](end_span)
- **Çalışma Biçimi:** 4–5 Kişilik Grup[span_2](start_span)[span_2](end_span)
- **Simülasyon Aracı:** Cisco Packet Tracer / GNS3[span_3](start_span)[span_3](end_span)
- **Katılım Koşulu:** Tüm grup üyeleri uygulama ve sunum sürecinde yer alır[span_4](start_span)[span_4](end_span)

---

## Gruba Özel Özgünlük Parametreleri

**Bölüm A** çözümlerinde gruba özel sayısal parametreler kullanılır[span_5](start_span)[span_5](end_span):

- **G (Grup Numarası):** Ders sorumlusu tarafından atanan grup numarası (`G = 1, 2, 3, ...`)[span_6](start_span)[span_6](end_span)
- **K (Grup Kimlik Sabiti):** `K = ( Σ (ÖğrenciNo_i mod 100) ) mod 10 + 2` (`2 ≤ K ≤ 11`)[span_7](start_span)[span_7](end_span)

> Türetme ve doğrulama notları: `part-a-analytics/parameters.md`

---

## Senaryo 2 Özeti (Bölüm B – 50 Puan)

- **Coğrafi Yerleşkeler:** İstanbul Merkez + Ankara Şubesi (A) + İzmir Şubesi (B) üzerinden **Üçgen WAN** omurgası (en az 2 yönlendiricili WAN/ISS yapısı dahil)[span_8](start_span)[span_8](end_span)
- **Kullanıcı Rolleri:** Yönetim/Admin, Çalışanlar, Şube Müdürlüğü (ayrı VLAN/alt ağlar ve 3 cihaz yönetim yetki seviyesi)[span_9](start_span)[span_9](end_span)
- **Yönlendirme ve Yedeklilik:** OSPF / EIGRP (veya OSPFv3), ağ geçitleri için HSRP yedekliliği, DHCP Relay[span_10](start_span)[span_10](end_span)
- **Çok Katmanlı Güvenlik (Defense-in-Depth):** VLAN'lar, Port Security, DHCP Snooping, Named Extended ACL / IPv6 ACL, SSHv2 (Telnet kapalı), AAA/RADIUS, Syslog, NTP ve gerektiğinde IPSec VPN / NAT[span_11](start_span)[span_11](end_span)
- **Şubeler Arası Transferler ve Testler:**
  - Şubelerden merkeze **FTP, SMTP ve POP3** aktarımları[span_12](start_span)[span_12](end_span)
  - WAN bağlantısı koptuğunda yakınsama ve rota analizi[span_13](start_span)[span_13](end_span)
  - En az **20 ping** (ort. RTT, paket kaybı %) ve **tracert** kayıtları[span_14](start_span)[span_14](end_span)
  - **Simulation Mode** kanıtları ve açıklamalı çalıştığının ispatı videosu[span_15](start_span)[span_15](end_span)

---

## Zorunlu Teslim Kalemleri (4 Materyal)

| No. | Materyal | Depodaki Yol | Durum |
| :- | :--- | :--- | :---: |
| 1 | **Bölüm A – 10 analitik soru ve çözümleri** | `part-a-analytics/solutions-part-a.md` | [ ] |
| 2 | **Teknik proje raporu (PDF)** | `docs/report/INF209_GruppeX_Bericht.pdf` | [ ] |
| 3 | **Simülasyon dosyası (`.pkt` / GNS3)** | `simulation/packet-tracer/inf209_scenario2_final.pkt` | [ ] |
| 4 | **Çalıştığının ispatı videosu (`.mp4`)** | `media/demo-proof.mp4` (veya `simulation/evidence/simulation-video-link.md`) | [ ] |

---

## Dizin Yapısı

- `docs/addressing/` – VLSM/IPv6 adresleme planları ve VLAN matrisleri[span_16](start_span)[span_16](end_span)
- `docs/security/` – ACL kuralları, AAA/RADIUS kurgusu ve SSHv2 rolleri[span_17](start_span)[span_17](end_span)
- `docs/diagrams/` – Topoloji, failover ve analiz diyagramları[span_18](start_span)[span_18](end_span)
- `part-a-analytics/` – `G`/`K` parametreleri ve 10 sorunun adım adım çözümleri[span_19](start_span)[span_19](end_span)
- `simulation/configs/` – Cihaz bazlı yedek konfigürasyonlar (`show running-config`)
- `simulation/evidence/` – Ping/tracert tabloları, yakınsama günlükleri ve video bağlantısı[span_20](start_span)[span_20](end_span)

---

## Test ve Kontrol Listesi

- [ ] Boş switch portları yönetimsel olarak kapalı (`shutdown`)[span_21](start_span)[span_21](end_span)
- [ ] Port Security ve DHCP Snooping etkin ve test edilmiş[span_22](start_span)[span_22](end_span)
- [ ] Şubeler ile merkez arasında FTP, SMTP ve POP3 erişimi çalışıyor[span_23](start_span)[span_23](end_span)
- [ ] WAN kopması sonrası HSRP failover ve yönlendirme yakınsaması belgelenmiş[span_24](start_span)[span_24](end_span)
- [ ] 20+ ping, `tracert` çıktıları ve `Simulation Mode` kanıtları eklenmiş[span_25](start_span)[span_25](end_span)
- [ ] Grup içi görev dağılımı açıkça yazılmış[span_26](start_span)[span_26](end_span)

---

## Değerlendirme Rubriği (Toplam: 100 Puan)

- **Bölüm A (10 analitik soru):** 40 Puan[span_27](start_span)[span_27](end_span)
- **Bölüm B.1 (Çok şubeli topoloji ve servisler):** 15 Puan[span_28](start_span)[span_28](end_span)
- **Bölüm B.2 (Güvenlik katmanları ve roller):** 15 Puan[span_29](start_span)[span_29](end_span)
- **Bölüm B.3 (Veri transferi ve performans testleri):** 20 Puan[span_30](start_span)[span_30](end_span)
- **Rapor, `.pkt` dosyası ve genel yapı:** 10 Puan[span_31](start_span)[span_31](end_span)

## Dizin Yapısı

- `docs/addressing/` – VLSM/IPv6 adresleme planları ve VLAN matrisleri[span_16](start_span)[span_16](end_span)
- `docs/security/` – ACL kuralları, AAA/RADIUS kurgusu ve SSHv2 rolleri[span_17](start_span)[span_17](end_span)
- `docs/diagrams/` – Topoloji, failover ve analiz diyagramları[span_18](start_span)[span_18](end_span)
- `part-a-analytics/` – `G`/`K` parametreleri ve 10 sorunun adım adım çözümleri[span_19](start_span)[span_19](end_span)
- `simulation/configs/` – Cihaz bazlı yedek konfigürasyonlar (`show running-config`)
- `simulation/evidence/` – Ping/tracert tabloları, yakınsama günlükleri ve video bağlantısı[span_20](start_span)[span_20](end_span)

---

## Test ve Kontrol Listesi

- [ ] Boş switch portları yönetimsel olarak kapalı (`shutdown`)[span_21](start_span)[span_21](end_span)
- [ ] Port Security ve DHCP Snooping etkin ve test edilmiş[span_22](start_span)[span_22](end_span)
- [ ] Şubeler ile merkez arasında FTP, SMTP ve POP3 erişimi çalışıyor[span_23](start_span)[span_23](end_span)
- [ ] WAN kopması sonrası HSRP failover ve yönlendirme yakınsaması belgelenmiş[span_24](start_span)[span_24](end_span)
- [ ] 20+ ping, `tracert` çıktıları ve `Simulation Mode` kanıtları eklenmiş[span_25](start_span)[span_25](end_span)
- [ ] Grup içi görev dağılımı açıkça yazılmış[span_26](start_span)[span_26](end_span)

---


