"""Computernetze - Aufgaben 6 bis 10 (nur Python-Standardbibliothek).

Läuft als Skript und in Jupyter. Gruppennummer unten bei G eintragen.
"""
import ipaddress
from collections import deque
from math import ceil, factorial, floor

MATRIKEL = [240503031, 240503038, 240503028, 230503047, 250503069]
G = 4   # Gruppennummer
K = sum(m % 100 for m in MATRIKEL) % 10 + 2


def titel(text):
    print(f"\n=== {text} ===")


def aufgabe6():
    titel("Aufgabe 6a: EUI-64")
    mac = [0x90, 0x42, 0xFE, 10 + G, 20 + K, 0x13]
    eui = mac[:3] + [0xFF, 0xFE] + mac[3:]          # FF:FE in der Mitte einfügen
    eui[0] ^= 0x02                                  # U/L-Bit invertieren
    iid = ":".join(f"{eui[i]:02x}{eui[i+1]:02x}" for i in range(0, 8, 2))
    adresse = ipaddress.IPv6Address(f"2001:0db8:00a0:{str(G).zfill(4)}:{iid}")
    print("MAC:          ", ":".join(f"{b:02X}" for b in mac))
    print("Vollständig:  ", adresse.exploded)
    print("Komprimiert:  ", adresse.compressed)

    titel("Aufgabe 6b: NAT/PAT")
    clients = [(f"10.0.{G}.1", 3345), (f"10.0.{G}.2", 3345), (f"10.0.{G}.3", 4120)]
    for wan_port, (ip, port) in enumerate(clients, start=5001):
        print(f"{ip}:{port:<5} -> 138.76.29.{10+G}:{wan_port} -> 128.119.40.186:80")


def aufgabe7():
    titel("Aufgabe 7a: Stop-and-Wait")
    d_km, c, rate, t_ack = 4000 + 300 * G, 300_000, 1e9, 1e-6
    kb = 1 + K % 3
    t_tx = kb * 1000 * 8 / rate                     # 1 KB = 1000 Byte
    zyklus = t_tx + 2 * d_km / c + t_ack
    print(f"Zykluszeit:    {zyklus*1000:.4f} ms")
    print(f"Auslastung:    {t_tx/zyklus*100:.4f} %")
    print(f"Effektive Rate: {kb/zyklus:.2f} KB/s")
    print(f"Fenster für 100 %: N = {ceil(zyklus/t_tx)}")

    titel("Aufgabe 7b: UDP-Prüfsumme")

    def addiere(a, b):                              # Übertrag zurückaddieren
        s = a + b
        return (s & 0xFFFF) + (s >> 16)

    w1, w2 = 0b1110011001100110, (0b1101010101010101 + G) & 0xFFFF
    summe = addiere(w1, w2)
    pruefsumme = ~summe & 0xFFFF
    print(f"Summe:        {summe:016b}")
    print(f"Prüfsumme:    {pruefsumme:016b} (0x{pruefsumme:04X})")
    print(f"Empfänger:    {addiere(summe, pruefsumme):016b}")


def aufgabe8():
    titel("Aufgabe 8a: cwnd")
    ssthresh, cwnd = 16 + 2 * K, 1
    for rtt in range(1, 13):
        print(f"RTT {rtt:2}: {cwnd:3} MSS  {'#' * cwnd}")
        letzte = cwnd
        cwnd = min(2 * cwnd, ssthresh) if cwnd < ssthresh else cwnd + 1

    titel("Aufgabe 8b: Verlust nach RTT 12")
    halb = max(letzte // 2, 2)
    print(f"Timeout:         ssthresh = {halb}, cwnd = 1")
    print(f"3 Dup-ACKs:      ssthresh = {halb}, cwnd = {halb} (Fast Recovery: {halb+3})")

    titel("Aufgabe 8c: rwnd")
    gelesen, erwartet = 1000 * G, 1000 * G + 12000
    print(f"rwnd = {64*1024 - ((erwartet - 1) - gelesen)} Byte")


def aufgabe9():
    titel("Aufgabe 9: Warteschlangen (Zeiten in Sekunden)")
    lam, mu = (12 + G) / 60, 1 / 20
    a = lam / mu
    m_min = floor(a) + 1                            # rho muss < 1 sein
    m = m_min + 1
    rho = a / m
    letzter = a**m / (factorial(m) * (1 - rho))
    p0 = 1 / (sum(a**k / factorial(k) for k in range(m)) + letzter)
    erlang_c = letzter * p0
    n = erlang_c * rho / (1 - rho) + a
    t = n / lam                                     # Gesetz von Little
    t_mm1 = 1 / (mu - lam / m)
    print(f"m_min = {m_min}, m = {m}, rho = {rho:.4f}")
    print(f"p0 = {p0:.5f}, Erlang-C = {erlang_c:.4f}")
    print(f"M/M/{m}:     N = {n:.3f}, T = {t:.2f} s")
    print(f"{m} x M/M/1: N = {lam*t_mm1:.3f}, T = {t_mm1:.2f} s")


def aufgabe10():
    titel("Aufgabe 10a: Multicast-MAC")
    ip = ipaddress.IPv4Address(f"226.{10+G}.{20+K}.5")
    unten = int(ip) & 0x7FFFFF                      # untere 23 Bit
    mac = (0x01005E << 24) | unten
    print("IP:  ", ip, "=", ".".join(f"{b:08b}" for b in ip.packed))
    print("MAC: ", "-".join(f"{b:02X}" for b in mac.to_bytes(6, "big")))
    print(f"IP-Adressen je MAC: {2**(28-23)}")

    titel("Aufgabe 10b: RPF und Pruning (angenommene Topologie)")
    kanten = [(1, 2), (1, 5), (2, 3), (2, 4), (3, 4), (4, 6), (5, 6)]
    nachbarn = {r: set() for r in range(1, 7)}
    for x, y in kanten:
        nachbarn[x].add(y)
        nachbarn[y].add(x)
    rpf, offen = {1: None}, deque([1])              # Breitensuche ab der Quelle
    while offen:
        r = offen.popleft()
        for n in sorted(nachbarn[r]):
            if n not in rpf:
                rpf[n] = r
                offen.append(n)
    fluten = sum(len(nachbarn[r] - {rpf[r]}) for r in nachbarn)
    baum = set()
    for router in (3, 4):                           # von den Empfängern zur Quelle
        while router != 1:
            baum.add((rpf[router], router))
            router = rpf[router]
    for r in range(2, 7):
        print(f"R{r}: RPF-Nachbar R{rpf[r]}")
    print(f"Übertragungen beim Fluten: {fluten}")
    print("Baum nach Pruning:", ", ".join(f"R{x}->R{y}" for x, y in sorted(baum)))


if __name__ == "__main__":
    print(f"G = {G}, K = {K}")
    for aufgabe in (aufgabe6, aufgabe7, aufgabe8, aufgabe9, aufgabe10):
        aufgabe()
