# Softwareunternehmen mit 3 Standorten
## Rechnernetze – Abschlussprojekt

- **Modul:** INF 209 – Rechnernetze
- **Dozent:** Prof. Dr. Murat BEKEN
- **Format:** Gruppenprojekt (4–5 Personen)
- **Simulationswerkzeug:** Cisco Packet Tracer / GNS3
- **Teilnahmebedingung:** Alle Gruppenmitglieder sind in die Umsetzung und Präsentation eingebunden

---

## Gruppenspezifische Originalitätsparameter

Für die Ausarbeitung von **Teil A** werden individuelle Parameter verwendet:

- **G (Gruppennummer):** Vom Dozenten zugewiesene Gruppennummer (`G = 1, 2, 3, ...`)
- **K (Gruppenkonstante):** `K = ( Σ (MatrikelNr_i mod 100) ) mod 10 + 2` (`2 ≤ K ≤ 11`)

> Herleitung und Nachweise: `part-a-analytics/parameters.md`

---

## Überblick zu Szenario 2 (Teil B – 50 Punkte)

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

## Test- und Prüfungs-Checkliste

- [ ] Ungenutzte Switch-Ports sind administrativ deaktiviert (`shutdown`)
- [ ] Port Security und DHCP Snooping sind aktiv und getestet
- [ ] FTP-, SMTP- und POP3-Zugriffe zwischen Filialen und Zentrale funktionieren
- [ ] HSRP-Failover und Routing-Konvergenz nach WAN-Trennung sind dokumentiert
- [ ] 20+ Pings, `tracert`-Ausgaben und `Simulation-Mode`-Belege sind hinterlegt
- [ ] Aufgabenverteilung innerhalb der Gruppe ist klar dokumentiert

```text
Softwareunternehmen-mit-3-Standorte/
├── README.md
├── .gitignore
├── 01_Teil_A_Aufgaben/
│   ├── parameters.md
│   ├── solutions-part-a.md
│   └── calculations/
│       ├── q01-q05-notes.md
│       └── q06-q10-notes.md
├── 02_Projektbericht/
│   ├── INF209_GruppeX_Bericht.pdf
│   ├── addressing/
│   │   ├── vlsm-ip-plan.md
│   │   └── vlan-matrix.csv
│   ├── security/
│   │   ├── acl-policy.md
│   │   └── aaa-ssh-roles.md
│   └── diagrams/
│       ├── topology-triangle-wan.png
│       ├── failover-convergence.png
│       └── tcp-sawtooth-rpf.png
├── 03_Simulation/
│   ├── packet-tracer/
│   │   └── inf209_scenario2_final.pkt
│   ├── configs/
│   │   ├── istanbul-core-r1.cfg
│   │   ├── ankara-r2.cfg
│   │   ├── izmir-r3.cfg
│   │   ├── wan-isp1.cfg
│   │   ├── wan-isp2.cfg
│   │   └── switches-vlans.cfg
│   └── evidence/
│       ├── ping-tracert-20plus.md
│       ├── failover-logs.txt
│       └── simulation-video-link.md
└── 04_Simulationsvideo/
    └── demo-proof.mp4
```


