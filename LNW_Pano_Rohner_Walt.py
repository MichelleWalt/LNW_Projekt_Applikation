import py5

# ==============================================================================
# BERECHNUNGEN
# ==============================================================================
# KI-Einsatz: Generierung und Überarbeitung der Berechnungsfunktionen.
# KI-Quelle: ChatGPT und Claude (projektweit eingesetzt).
# Beispielprompt (sinngemäss rekonstruiert):
# Erstelle und vereinfache Python-Funktionen zur Berechnung der Strecke, des Einholpunkts und der Diagrammskalierung.

def strecke(zeit, tempo, vorsprung=0):                                      # Weg-Zeit-Formel: s = Vorsprung + v · t
    return vorsprung + tempo * zeit                                         # Gibt die Strecke zum Zeitpunkt t zurück

def schoene_schrittweite(maximum):                                          # Bestimmt Abstände der Diagramm-Striche
    for grenze, schritt in ((20, 2), (50, 5), (100, 10), (200, 20)):        # Geht die Bereiche von klein nach gross durch
        if maximum <= grenze: return schritt                                # Passende Schrittweite zurückgeben
    return 50                                                               # Ganz grosse Werte: 50er-Schritte

def einholpunkt(tempo_a, tempo_b, vorsprung_b):                             # Berechnet, wann und wo A den Läufer B einholt
    if tempo_a <= tempo_b: return None                                      # A nicht schneller als B -> kein Einholpunkt
    t = vorsprung_b / (tempo_a - tempo_b)                                   # Zeit = Vorsprung : Tempounterschied
    return t, strecke(t, tempo_a)                                           # Gibt Zeit und Ort zurück

def achsen_maximum(wert):                                                   # Rundet das Achsen-Ende auf
    schritt = schoene_schrittweite(wert)                                    # Holt die passende Schrittweite
    return int(wert / schritt + 1) * schritt                                # Nächstes strikt grösseres Vielfaches der Schrittweite

def teilstriche(maximum):                                                   # Liste, wo die Striche hinkommen (0, 10, 20 ...)
    schritt = schoene_schrittweite(maximum)                                 # Holt die passende Schrittweite
    return [i * schritt for i in range(int(round(maximum / schritt)) + 1)]  # Erstellt die Liste der Striche

def zahl(wert): return format(wert, "g")                                    # Zahl ohne unnötige Nullen anzeigen (4.0 -> 4)


# ---------- Weg-Zeit-Diagramm ----------
# KI-Einsatz: Generierung der Diagramm- und Schnittpunktdarstellung.
# KI-Quelle: ChatGPT und Claude (projektweit eingesetzt).
# Beispielprompt (sinngemäss rekonstruiert):
# Zeichne ein dynamisches Weg-Zeit-Diagramm mit passenden
# Achsen, Geraden und einer Markierung des Einholpunkts.

def zu_pixel(t, s):                                                         # (Zeit, Strecke) -> Pixel im Diagramm
    return (diagramm["x"] + t / max_zeit() * diagramm["breite"],            # x: Anteil der Zeit * Breite
            diagramm["y"] - s / max_strecke() * diagramm["hoehe"])          # y: Anteil der Strecke * Höhe (y geht nach oben!)

def diagramm_zeichnen():                                                    # Zeichnet das ganze Weg-Zeit-Diagramm
    dx, dy, b, h = diagramm["x"], diagramm["y"], diagramm["breite"], diagramm["hoehe"]  # Werte kurz zwischenspeichern
    karte(20, 325, 615, 320); py5.stroke_weight(1)                          # Weisse Karte als Hintergrund
    for t in teilstriche(max_zeit()):                                       # Senkrechte Rasterlinien (Zeit)
        x = zu_pixel(t, 0)[0]; py5.stroke(225); py5.line(x, dy, x, dy - h)  # Graue Linie
        schrift(zahl(t), x, dy + 18, 13, 80, "c")                           # Zeit-Beschriftung
    for s in teilstriche(max_strecke()):                                    # Waagrechte Rasterlinien (Strecke)
        y = zu_pixel(0, s)[1]; py5.stroke(225); py5.line(dx, y, dx + b, y)  # Graue Linie
        schrift(zahl(s), dx - 8, y + 5, 13, 80, "r")                        # Strecken-Beschriftung
    py5.stroke(50); py5.stroke_weight(2); py5.line(dx, dy, dx + b, dy); py5.line(dx, dy, dx, dy - h)  # Hauptachsen
    schrift("Zeit t (s)", dx + b, dy + 36, 14, 30, "r"); schrift("Strecke s (m)", 30, dy - h - 10, 14, 30)  # Achsentitel
    if loesung_zeigen:                                                      # Vorhersage: blasse Geraden bis zum Ende
        gerade_zeichnen(max_zeit(), tempo_a(), 0, blau, 70); gerade_zeichnen(max_zeit(), tempo_b(), vorsprung_b(), gruen, 70)
    gerade_zeichnen(zeit, tempo_a(), 0, blau, 255); gerade_zeichnen(zeit, tempo_b(), vorsprung_b(), gruen, 255)  # Kräftige Geraden bis jetzt
    einholpunkt_zeichnen()                                                  # Schnittpunkt (falls sichtbar)

def gerade_zeichnen(t_ende, tempo, vorsprung, farbe, deckkraft):            # Zeichnet eine Gerade im Diagramm
    py5.stroke(*farbe, deckkraft); py5.stroke_weight(3)                     # Farbe, Deckkraft und Dicke
    py5.line(*zu_pixel(0, vorsprung), *zu_pixel(t_ende, strecke(t_ende, tempo, vorsprung)))  # Von Start bis t_ende

def einholpunkt_zeichnen():                                                 # Zeichnet den berechneten Einholpunkt mit Hilfslinien
    p = treffpunkt()                                                        # Treffpunkt holen
    if p is None and loesung_zeigen:                                        # Kein berechneter Einholpunkt, aber Lösung eingeschaltet:
        schrift("Die Geraden schneiden sich nicht: A holt B nie ein.", diagramm["x"] + 15, 375, 14, rot)  # Warntext
    if not sichtbar(): return                                               # Sonst nichts zeichnen
    x, y = zu_pixel(*p)                                                     # Punkt in Pixel umrechnen
    py5.stroke(*rot); py5.stroke_weight(1.5)                                # Rote, dünne Linien
    gestrichelte_linie(x, y, x, diagramm["y"]); gestrichelte_linie(x, y, diagramm["x"], y)  # Hilfslinien zu beiden Achsen
    py5.no_stroke(); py5.fill(*rot); py5.circle(x, y, 12)                   # Roter Punkt
    rechts = x > diagramm["x"] + diagramm["breite"] - 200                   # Droht der Text rechts rauszurutschen?
    schrift(f"t = {p[0]:.1f} s,  s = {p[1]:.1f} m", x - 12 if rechts else x + 12, y + 24, 14, rot, "r" if rechts else "l")  # Beschriftung


# ---------- Formel-Karte ----------
# KI-Einsatz: Generierung der farbigen Formeln und Lösungsschritte.
# KI-Quelle: ChatGPT und Claude (projektweit eingesetzt).
# Beispielprompt (sinngemäss rekonstruiert):
# Zeige die Weg-Zeit-Formel und die aktuellen Werte farbig
# an und stelle die Berechnung des Einholpunkts dar.

def formel(teile, x, y, groesse, ausr="l"):                                             # Schreibt eine Formel aus farbigen Teilen
    teile = [(t, 30) if isinstance(t, str) else t for t in teile]                       # Reiner Text -> dunkelgrau
    def g(t): return groesse * 0.6 if len(t) > 2 else groesse                           # Teile mit einem dritten Tupeleintrag werden kleiner dargestellt
    if ausr == "c":                                                                     # Bei "c" die Formel zentrieren:
        for t in teile: py5.text_size(g(t)); x -= py5.text_width(t[0]) / 2              # Um die halbe Gesamtbreite nach links rücken
    for t in teile:                                                                     # Teil für Teil schreiben
        schrift(t[0], x, y + (groesse * 0.25 if len(t) > 2 else 0), g(t), t[1]); x += py5.text_width(t[0])  # Text schreiben, ggf. tiefer setzen und um seine Breite weiterrücken

def kasten(x, y, b, h, farbe, rahmen=False):                                                            # Farbig hinterlegter Kasten
    py5.no_stroke(); py5.fill(*farbe, 30); py5.rect(x, y, b, h, 8)                                      # Helle Fläche in der Farbe
    if rahmen: py5.no_fill(); py5.stroke(*farbe); py5.stroke_weight(3); py5.rect(x, y, b, h, 8)         # Kräftiger Rahmen (zum Hervorheben)
    else: py5.fill(*farbe); py5.rect(x, y, 6, h, 3)                                                     # Sonst: farbiger Streifen links

def formeln_zeichnen():                                                                                 # Zeigt die Weg-Zeit-Formel mit eingesetzten Zahlen
    karte(650, 325, 330, 320); x = 670                                                                  # Weisse Karte, linker Textrand
    a, b, v, z = zahl(tempo_a()), zahl(tempo_b()), zahl(vorsprung_b()), f"{zeit:.1f}"                   # Aktuelle Werte als Text
    schrift("Weg-Zeit-Formel", x, 352, 18, 30); schrift(f"t = {z} s", 962, 352, 16, tuerkis, "r")       # Überschrift und aktuelle Zeit
    kasten(665, 364, 300, 60, orange, True)                                         # Hervorgehobener Kasten für die Formel
    formel(["s = ", ("s", orange), ("0", orange, "tief"), " + ", ("v", lila), " · ", ("t", tuerkis)], 815, 405, 32, "c")        # Grosse Formel
    formel(["s = Weg (m)    ", ("s", orange), ("0", orange, "tief"), (" = Vorsprung (m)", orange)], x, 444, 13)                         # Legende Zeile 1
    formel([("v = Tempo (m/s)    ", lila), ("t = Zeit (s)", tuerkis)], x, 462, 13)                                                      # Legende Zeile 2
    for y, name, farbe, s0, tempo in ((474, "A", blau, "0", a), (534, "B", gruen, v, b)):                                                               # Ein Kasten pro Läufer
        kasten(665, y, 300, 54, farbe)                                                                                                         # Kasten mit Streifen in Läuferfarbe
        formel([(f"{name}:  ", farbe), "s = ", (s0, orange), " + ", (tempo, lila), " · ", ("t", tuerkis)], 680, y + 23, 18)             # Formel des Läufers
        weg = strecke(zeit, tempo_a()) if name == "A" else strecke(zeit, tempo_b(), vorsprung_b())  # Aktuelle Strecke
        formel(["jetzt:  s = ", (s0, orange), " + ", (tempo, lila), " · ", (z, tuerkis), " = ", (f"{weg:.1f} m", farbe)], 680, y + 45, 14)      # Eingesetzt
    if sichtbar():                                                                                                                                              # Lösung an oder Treffpunkt erreicht:
        kasten(665, 594, 300, 46, rot)                                                                                                              # Roter Lösungskasten
        formel([("Gleich weit:  ", rot), (a, lila), " · t = ", (v, orange), " + ", (b, lila), " · t"], 680, 612, 14)                         # Gleichung aufstellen
        formel([("t = ", rot), (v, orange), " : (", (a, lila), " - ", (b, lila), ") = ", (f"{treffpunkt()[0]:.1f} s", rot)], 680, 633, 16)   # Gleichung gelöst
    elif treffpunkt() is None: schrift("A ist nicht schneller -> kein Einholen", x, 622, 14, rot)                                                               # A zu langsam
    else: schrift("Tipp: Wann sind beide gleich weit?", x, 622, 14, 120)                                                                                        # Denkanstoss, solange Lösung verborgen
    if zeitraffer() > 1: schrift(f"Zeitraffer x{zeitraffer()}", 625, 345, 12, 120, "r")                                                                         # Hinweis oben rechts im Diagramm