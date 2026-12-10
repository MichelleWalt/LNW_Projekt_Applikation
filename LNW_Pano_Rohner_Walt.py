# ==============================================================================
# KI-DEKLARATION / VERWENDUNGSÜBERSICHT
# ==============================================================================
# Eingesetzte Systeme: ChatGPT (GPT-6, auch GPT-6.2 bei der abschliessenden
# Überarbeitung der Deklaration und Kommentare) und Claude (Modell nicht erfasst).
# Die KI-Systeme wurden projektweit eingesetzt. Nahezu der gesamte Programmcode
# und die dazugehörigen Kommentare wurden mithilfe generativer KI erstellt.
# Unsere Eigenleistung bestand in der Formulierung der Anforderungen, der
# Durchsicht, Auswahl, Zusammenführung und Anpassung der generierten Inhalte
# sowie der Auseinandersetzung mit deren Funktionsweise.
# Die Verantwortung für das Endprodukt liegt bei uns als Gruppe.
#
# Die Gruppenmitglieder bearbeiteten ihre jeweiligen Programmteile einzeln
# und nutzten dabei eigene KI-Chatverläufe. Die Entwicklung erfolgte iterativ
# durch zahlreiche Prompts, Rückfragen und Anpassungsaufträge. Anschliessend
# wurden die einzelnen Programmteile zusammengeführt und weiterentwickelt.
# Eine vollständige Sammlung und eindeutige Zuordnung aller Einzelprompts
# aus den Chatverläufen der drei Gruppenmitglieder ist daher schwierig.
# Die nachfolgenden Beispielprompts sind nachträgliche sinngemässe
# Zusammenfassungen der Arbeitsaufträge und keine wörtlichen Originalprompts.
#
# Deklarationsmatrix (projektweit eingesetzte Systeme: ChatGPT und Claude):
# 1. Ideenfindung und Konzeption: Ideen, Aufbau und Anforderungen konkretisieren.
# 2. Erstellung von Programmcode: Generierung nahezu des gesamten Python-Codes.
# 3. Korrekturen von Code-Bausteinen: Fehlersuche und Korrekturvorschläge.
# 4. Interpretation von Code: Erklärungen zu Funktionen und Programmabläufen.
# 5. Erstellung von Visualisierungen: Generierung des py5-Codes für Laufbahn,
#    Läufer, Diagramm, Formel-Karte und Bedienelemente.
# 6. Text- / Code-Formulierung: Generierung von Kommentaren, Beschriftungen
#    und Bedienhinweisen.
# 7. Überarbeitung und Korrektur: Vereinfachung und Anpassung des Codes;
#    abschliessende Überarbeitung der Kommentare.
# 8. Weitere Einsatzbereiche: Unterstützung bei der Verwendung
#    von GitHub Desktop und PyCharm sowie bei der Organisation der
#    Zusammenarbeit und der gemeinsamen Bearbeitung des Programmcodes.
# ==============================================================================

# Fremdbibliothek: py5
# Verwendung: Grafische Darstellung, Animation und Interaktion.
# Quelle: https://py5coding.org/

import py5


# ==============================================================================
# BERECHNUNGEN
# ==============================================================================
# KI-Einsatz: Generierung und Überarbeitung der Berechnungsfunktionen.
# KI-Quelle: ChatGPT und Claude (projektweit eingesetzt).
# Beispielprompt (sinngemäss rekonstruiert):
# Erstelle und vereinfache Python-Funktionen zur Berechnung der Strecke, des Einholpunkts und der Diagrammskalierung.

def strecke(zeit, tempo, vorsprung=0):  # Weg-Zeit-Formel: s = Vorsprung + v · t
    return vorsprung + tempo * zeit  # Gibt die Strecke zum Zeitpunkt t zurück


def schoene_schrittweite(maximum):  # Bestimmt Abstände der Diagramm-Striche
    for grenze, schritt in ((20, 2), (50, 5), (100, 10), (200, 20)):  # Geht die Bereiche von klein nach gross durch
        if maximum <= grenze: return schritt  # Passende Schrittweite zurückgeben
    return 50  # Ganz grosse Werte: 50er-Schritte


def einholpunkt(tempo_a, tempo_b, vorsprung_b):  # Berechnet, wann und wo A den Läufer B einholt
    if tempo_a <= tempo_b: return None  # A nicht schneller als B -> kein Einholpunkt
    t = vorsprung_b / (tempo_a - tempo_b)  # Zeit = Vorsprung : Tempounterschied
    return t, strecke(t, tempo_a)  # Gibt Zeit und Ort zurück


def achsen_maximum(wert):  # Rundet das Achsen-Ende auf
    schritt = schoene_schrittweite(wert)  # Holt die passende Schrittweite
    return int(wert / schritt + 1) * schritt  # Nächstes strikt grösseres Vielfaches der Schrittweite


def teilstriche(maximum):  # Liste, wo die Striche hinkommen (0, 10, 20 ...)
    schritt = schoene_schrittweite(maximum)  # Holt die passende Schrittweite
    return [i * schritt for i in range(int(round(maximum / schritt)) + 1)]  # Erstellt die Liste der Striche


def zahl(wert): return format(wert, "g")  # Zahl ohne unnötige Nullen anzeigen (4.0 -> 4)


# ==============================================================================
# EINSTELLUNGEN
# ==============================================================================
# KI-Einsatz: Generierung und Anpassung der Einstellungen und Hilfsfunktionen.
# KI-Quelle: ChatGPT und Claude (projektweit eingesetzt).
# Beispielprompt (sinngemäss rekonstruiert):
# Strukturiere die Variablen und Einstellungen übersichtlich
# und gestalte die Parameter flexibel anpassbar.

FPS, ZIEL_DAUER = 60, 12  # Bilder pro Sekunde / angestrebte Animationsdauer in Sekunden
zeit, laeuft, loesung_zeigen, aktiver_regler, meldung = 0, False, False, None, ""  # Startzustand (Zeit, Pause, Lösung aus, kein Regler, keine Meldung)
blau, gruen, rot = (40, 90, 210), (30, 150, 60), (215, 50, 50)  # Farben für Läufer A, Läufer B und den Einholpunkt
orange, lila, tuerkis = (225, 140, 0), (140, 60, 190), (0, 140, 150)  # Farben für Vorsprung s0, Tempo v und Zeit t
regler_start, regler_ende = 270, 600  # x-Bereich der Regler-Linien

regler = [  # Einstellungen der drei Schieberegler
    {"text": "Tempo Läufer A (m/s)", "y": 695, "min": 1, "max": 8, "wert": 4.4, "schritt": 0.1, "farbe": blau},
    {"text": "Tempo Läufer B (m/s)", "y": 750, "min": 1, "max": 8, "wert": 3.1, "schritt": 0.1, "farbe": gruen},
    {"text": "Vorsprung B (m)", "y": 805, "min": 0, "max": 30, "wert": 14, "schritt": 1, "farbe": orange},
]
bahn = {"x": 160, "breite": 780, "y_a": 145, "y_b": 220}  # Laufbahn: Start-x, Länge, Fusslinie von A und B
diagramm = {"x": 90, "y": 600, "breite": 510, "hoehe": 245}  # Diagramm: Ursprung unten links und Grösse
button_start, button_reset, button_loesung = (790, 667, 170, 48), (790, 725, 170, 48), (790, 783, 170,
                                                                                        48)  # Buttons (x, y, Breite, Höhe)


def tempo_a(): return regler[0]["wert"]  # Aktuelles Tempo von A


def tempo_b(): return regler[1]["wert"]  # Aktuelles Tempo von B


def vorsprung_b(): return regler[2]["wert"]  # Aktueller Vorsprung von B


def treffpunkt(): return einholpunkt(tempo_a(), tempo_b(), vorsprung_b())  # Aktueller Einholpunkt (oder None)


def sichtbar():  # Soll der Einholpunkt angezeigt werden?
    p = treffpunkt()  # Treffpunkt holen
    return p is not None and (loesung_zeigen or zeit >= p[0])  # Ja, wenn Lösung an ODER Punkt schon erreicht


def max_zeit():  # Wie weit geht die Zeitachse?
    p = treffpunkt()  # Treffpunkt holen
    return 20 if p is None or p[0] == 0 else achsen_maximum(
        max(p[0] * 1.4, 5))  # Ohne positiven Treffzeitpunkt 20 s, sonst 40 % Zuschlag (mind. 5 s), aufgerundet


def max_strecke():  # Wie weit geht die Streckenachse?
    t = max_zeit()  # Ende der Zeitachse
    return achsen_maximum(
        max(strecke(t, tempo_a()), strecke(t, tempo_b(), vorsprung_b())))  # Wer am weitesten kommt, schön aufgerundet


def zeitraffer(): return max(1, round(
    max_zeit() / ZIEL_DAUER))  # Berechnet einen ganzzahligen Zeitraffer anhand der Zieldauer


# ==============================================================================
# STEUERUNG, LOGIK & INTERAKTION
# ==============================================================================
# KI-Einsatz: Generierung und Überarbeitung der Zeit-, Maus- und Tastatursteuerung.
# KI-Quelle: ChatGPT und Claude (projektweit eingesetzt).
# Beispielprompt (sinngemäss rekonstruiert):
# Erstelle und optimiere die Steuerung der Simulation mit
# Start, Pause, Reset, Schiebereglern und Tastaturbedienung.

def setup():  # Wird einmal beim Programmstart ausgeführt
    py5.size(1000, 850)  # Fenstergrösse in Pixeln
    py5.frame_rate(FPS)  # Bilder pro Sekunde


def zeit_weiterzaehlen():  # Lässt die Zeit weiterlaufen
    global zeit, laeuft, meldung  # Diese globalen Variablen werden verändert
    if not laeuft: return  # Bei Pause nichts tun
    neue_zeit = zeit + zeitraffer() / FPS  # Nächster Zeitpunkt (inkl. Zeitraffer)
    p = treffpunkt()  # Wo ist der Treffpunkt?
    if p is not None and zeit < p[0] <= neue_zeit:  # Treffpunkt wird genau jetzt erreicht:
        zeit, laeuft = p[0], False  # Zeit genau auf Treffpunkt setzen und stoppen
        meldung = f"A holt B nach {p[0]:.1f} s bei {p[1]:.1f} m ein!"  # Meldung mit Treffzeit und Treffstrecke erstellen
    elif neue_zeit >= max_zeit():  # Ende des Diagramms erreicht:
        zeit, laeuft = max_zeit(), False  # Am Ende stehen bleiben und stoppen
        if p is None: meldung = "A ist nicht schneller als B - A holt B nie ein."  # Meldung, wenn A zu langsam ist
    else:
        zeit = neue_zeit  # Sonst: neue Zeit übernehmen


def regler_unter_maus():  # Welcher Regler liegt unter der Maus?
    for r in regler:  # Alle Regler durchgehen
        if abs(py5.mouse_y - r[
            "y"]) < 15 and regler_start - 15 < py5.mouse_x < regler_ende + 15: return r  # Maus nahe an der Linie -> gefunden
    return None  # Keinen gefunden


def regler_setzen(r):  # Verändert den Reglerwert beim Ziehen
    global zeit, meldung  # Zeit und Meldung werden verändert
    roh = py5.remap(py5.constrain(py5.mouse_x, regler_start, regler_ende), regler_start, regler_ende, r["min"],
                    r["max"])  # Pixel -> Zahlenwert
    neuer_wert = round(round(roh / r["schritt"]) * r["schritt"], 2)  # Auf die Schrittweite runden (z. B. 0.1)
    if neuer_wert != r["wert"]: r[
        "wert"], zeit, meldung = neuer_wert, 0, ""  # Neuer Wert -> Animation auf 0, Meldung löschen


def ist_ueber(button):  # Liegt die Maus über dem Button?
    x, y, b, h = button  # Button-Koordinaten entpacken
    return x < py5.mouse_x < x + b and y < py5.mouse_y < y + h  # Wahr, wenn Maus im Rechteck ist


def start_pause():  # Start/Pause-Button
    global laeuft, zeit, meldung  # Diese globalen Variablen werden verändert
    if laeuft: laeuft = False; return  # Läuft es -> Pause
    if zeit >= max_zeit(): zeit = 0  # Am Ende der Zeitachse -> von vorne beginnen
    meldung, laeuft = "", True  # Meldung löschen und Animation starten


def zuruecksetzen():  # Reset-Button
    global laeuft, zeit, meldung  # Diese globalen Variablen werden verändert
    zeit, laeuft, meldung = 0, False, ""  # Alles auf Anfang setzen


def mouse_pressed():  # Wird beim Mausklick aufgerufen
    global loesung_zeigen, aktiver_regler  # Diese globalen Variablen werden verändert
    if ist_ueber(button_start):
        start_pause()  # Start/Pause gedrückt?
    elif ist_ueber(button_reset):
        zuruecksetzen()  # Zurücksetzen gedrückt?
    elif ist_ueber(button_loesung):
        loesung_zeigen = not loesung_zeigen  # Lösung ein-/ausschalten
    elif not laeuft:  # Regler nur verstellbar, wenn pausiert:
        aktiver_regler = regler_unter_maus()  # Welcher Regler wurde angeklickt?
        if aktiver_regler: regler_setzen(aktiver_regler)  # Wert direkt anpassen


def mouse_dragged():  # Wird beim Ziehen mit gedrückter Maus aufgerufen
    if aktiver_regler and not laeuft: regler_setzen(aktiver_regler)  # Gefassten Regler laufend anpassen


def mouse_released():  # Wird beim Loslassen der Maus aufgerufen
    global aktiver_regler  # Globale Variable wird verändert
    aktiver_regler = None  # Regler loslassen


def key_pressed():  # Wird bei Tastendruck aufgerufen
    global loesung_zeigen  # Globale Variable wird verändert
    if py5.key == " ":
        start_pause()  # Leertaste = Start/Pause
    elif py5.key == "r":
        zuruecksetzen()  # r = Zurücksetzen
    elif py5.key == "l":
        loesung_zeigen = not loesung_zeigen  # l = Lösung zeigen


# ==============================================================================
# DARSTELLUNG, ZEICHNEN & GRAFIK
# ==============================================================================
# KI-Einsatz: Generierung und Überarbeitung der Zeichenfunktionen und des Layouts.
# KI-Quelle: ChatGPT und Claude (projektweit eingesetzt).
# Beispielprompt (sinngemäss rekonstruiert):
# Gestalte eine übersichtliche und interaktive Visualisierung
# des Einholproblems mit py5. Verwende eine animierte Laufbahn,
# ein Weg-Zeit-Diagramm, farbige Formeln und Bedienelemente.
# Optimiere das Layout hinsichtlich der Verständlichkeit.

def schrift(inhalt, x, y, groesse=16, farbe=30, ausr="l"):  # Hilfsfunktion: Text mit Grösse, Farbe und Ausrichtung
    py5.fill(*farbe) if isinstance(farbe, tuple) else py5.fill(farbe)  # Farbe setzen (Grauwert oder RGB)
    py5.text_size(groesse);
    py5.text_align({"l": py5.LEFT, "c": py5.CENTER, "r": py5.RIGHT}[ausr], py5.BASELINE)  # Grösse und Ausrichtung
    py5.text(inhalt, x, y)  # Text schreiben


def karte(x, y, b, h):  # Zeichnet eine weisse Karte mit Schatten
    py5.no_stroke();
    py5.fill(0, 25);
    py5.rect(x + 3, y + 3, b, h, 12)  # Leichter Schatten
    py5.fill(255);
    py5.rect(x, y, b, h, 12)  # Weisse Fläche mit runden Ecken


def gestrichelte_linie(x1, y1, x2, y2, strich=6):  # Zeichnet eine gestrichelte Linie
    anzahl = int(py5.dist(x1, y1, x2, y2) / strich)  # Wie viele Abschnitte passen hinein?
    for i in range(0, anzahl, 2):  # Jeden zweiten Abschnitt zeichnen
        a, b = i / anzahl, min(i + 1, anzahl) / anzahl  # Start und Ende des Strichs (in %)
        py5.line(py5.lerp(x1, x2, a), py5.lerp(y1, y2, a), py5.lerp(x1, x2, b), py5.lerp(y1, y2, b))  # Strich zeichnen


def draw():  # Haupt-Zeichenschleife, angestrebt sind 60 Bilder pro Sekunde
    zeit_weiterzaehlen()  # Zeit einen Schritt weitersetzen
    py5.background(232, 240, 250)  # Hellblauer Hintergrund (löscht altes Bild)
    py5.no_stroke();
    py5.fill(30, 60, 110);
    py5.rect(0, 0, py5.width, 60)  # Dunkelblaue Titelleiste
    schrift("Einholproblem: Wann holt Läufer A den Läufer B ein?", 30, 40, 26, 255)  # Haupttitel
    laufbahn_zeichnen();
    meldung_zeichnen();
    diagramm_zeichnen();
    formeln_zeichnen();
    steuerung_zeichnen()  # Alle Bereiche zeichnen


# ---------- Laufbahn mit Läufern ----------
# KI-Einsatz: Generierung der Laufbahn und Läuferanimation.
# KI-Quelle: ChatGPT und Claude (projektweit eingesetzt).
# Beispielprompt (sinngemäss rekonstruiert):
# Zeichne eine Laufbahn mit zwei animierten Läufern und
# visualisiere den Vorsprung und den Einholpunkt.

def bahn_x(meter): return bahn["x"] + meter / max_strecke() * bahn["breite"]  # Meter -> x-Pixel auf der Laufbahn


def laufbahn_zeichnen():  # Zeichnet Rasen, Laufbahn und Läufer
    py5.no_stroke();
    py5.fill(90, 170, 80);
    py5.rect(0, 60, py5.width, 215)  # Grüner Rasen
    py5.fill(200, 85, 60);
    py5.rect(140, 85, 840, 150)  # Rote Tartanbahn
    py5.stroke(255);
    py5.stroke_weight(2)  # Weisse Linien
    for y in (85, 160, 235): py5.line(140, y, 980, y)  # Bahnlinien
    py5.stroke_weight(4);
    py5.line(bahn_x(0), 85, bahn_x(0), 235)  # Startlinie
    py5.stroke(255, 210, 0);
    py5.stroke_weight(5);
    py5.line(bahn_x(0), 229, bahn_x(vorsprung_b()), 229)  # Gelbe Linie = Vorsprung von B
    schrift("Läufer A", 15, 130, 17, 255);
    schrift("Läufer B", 15, 200, 17, 255)  # Bahn-Beschriftungen
    schrift(f"+{zahl(vorsprung_b())} m Vorsprung", 15, 220, 12, (255, 220, 0))  # Vorsprung von B anschreiben
    for m in teilstriche(max_strecke()):  # Meter-Markierungen
        py5.stroke(255);
        py5.stroke_weight(2);
        py5.line(bahn_x(m), 235, bahn_x(m), 243)  # Kurzer Strich unter der Bahn
        schrift(f"{zahl(m)} m", bahn_x(m), 258, 12, 255, "c")  # Meter-Zahl
    if sichtbar():  # Lösung an oder Treffpunkt erreicht:
        py5.stroke(*rot);
        py5.stroke_weight(3);
        gestrichelte_linie(bahn_x(treffpunkt()[1]), 75, bahn_x(treffpunkt()[1]), 245)  # Rote Treff-Linie
    laeufer_zeichnen(strecke(zeit, tempo_a()), bahn["y_a"], blau, "A")  # Läufer A an aktueller Position
    laeufer_zeichnen(strecke(zeit, tempo_b(), vorsprung_b()), bahn["y_b"], gruen, "B")  # Läufer B an aktueller Position


def laeufer_zeichnen(meter, y, farbe, name):  # Zeichnet ein Läufer-Männchen
    x, w = bahn_x(meter), py5.sin(meter * 1.3) * 0.7  # x-Position und sinusförmiger Schwingwinkel für Arme und Beine
    hx, hy, sx, sy = x, y - 20, x + 4, y - 36  # Hüfte und Schulter (leicht nach vorne gebeugt)
    py5.no_stroke();
    py5.fill(0, 50);
    py5.ellipse(x, y + 2, 34, 7)  # Schatten am Boden
    py5.stroke(*farbe);
    py5.stroke_weight(6)  # Dicke Linien in der Läuferfarbe
    for s in (w, -w):  # Zwei Beine und zwei Arme, gegengleich
        py5.line(hx, hy, hx + 20 * py5.sin(s), hy + 20 * py5.cos(s))  # Bein
        py5.line(sx, sy, sx - 15 * py5.sin(s), sy + 15 * py5.cos(s))  # Arm (schwingt gegen das Bein)
    py5.line(hx, hy, sx, sy)  # Oberkörper
    py5.no_stroke();
    py5.fill(*farbe);
    py5.circle(sx + 3, sy - 10, 18)  # Kopf
    schrift(name, sx + 3, sy - 6, 12, 255, "c")  # Buchstabe A oder B im Kopf


def meldung_zeichnen():  # Zeigt Meldung oder Hinweis unter der Bahn
    text = meldung or "Regler einstellen und Start drücken   (Leertaste = Start/Pause, R = Zurück, L = Lösung)"  # Meldung oder Bedienhinweis
    py5.no_stroke();
    py5.fill(*(rot if meldung else (255, 255, 255)));
    py5.rect(180, 283, 640, 32, 16)  # Rotes bzw. weisses Band
    schrift(text, 500, 305, 18 if meldung else 13, 255 if meldung else 90, "c")  # Text mittig ins Band


# ---------- Weg-Zeit-Diagramm ----------
# KI-Einsatz: Generierung der Diagramm- und Schnittpunktdarstellung.
# KI-Quelle: ChatGPT und Claude (projektweit eingesetzt).
# Beispielprompt (sinngemäss rekonstruiert):
# Zeichne ein dynamisches Weg-Zeit-Diagramm mit passenden
# Achsen, Geraden und einer Markierung des Einholpunkts.

def zu_pixel(t, s):  # (Zeit, Strecke) -> Pixel im Diagramm
    return (diagramm["x"] + t / max_zeit() * diagramm["breite"],  # x: Anteil der Zeit * Breite
            diagramm["y"] - s / max_strecke() * diagramm["hoehe"])  # y: Anteil der Strecke * Höhe (y geht nach oben!)


def diagramm_zeichnen():  # Zeichnet das ganze Weg-Zeit-Diagramm
    dx, dy, b, h = diagramm["x"], diagramm["y"], diagramm["breite"], diagramm["hoehe"]  # Werte kurz zwischenspeichern
    karte(20, 325, 615, 320);
    py5.stroke_weight(1)  # Weisse Karte als Hintergrund
    for t in teilstriche(max_zeit()):  # Senkrechte Rasterlinien (Zeit)
        x = zu_pixel(t, 0)[0];
        py5.stroke(225);
        py5.line(x, dy, x, dy - h)  # Graue Linie
        schrift(zahl(t), x, dy + 18, 13, 80, "c")  # Zeit-Beschriftung
    for s in teilstriche(max_strecke()):  # Waagrechte Rasterlinien (Strecke)
        y = zu_pixel(0, s)[1];
        py5.stroke(225);
        py5.line(dx, y, dx + b, y)  # Graue Linie
        schrift(zahl(s), dx - 8, y + 5, 13, 80, "r")  # Strecken-Beschriftung
    py5.stroke(50);
    py5.stroke_weight(2);
    py5.line(dx, dy, dx + b, dy);
    py5.line(dx, dy, dx, dy - h)  # Hauptachsen
    schrift("Zeit t (s)", dx + b, dy + 36, 14, 30, "r");
    schrift("Strecke s (m)", 30, dy - h - 10, 14, 30)  # Achsentitel
    if loesung_zeigen:  # Vorhersage: blasse Geraden bis zum Ende
        gerade_zeichnen(max_zeit(), tempo_a(), 0, blau, 70);
        gerade_zeichnen(max_zeit(), tempo_b(), vorsprung_b(), gruen, 70)
    gerade_zeichnen(zeit, tempo_a(), 0, blau, 255);
    gerade_zeichnen(zeit, tempo_b(), vorsprung_b(), gruen, 255)  # Kräftige Geraden bis jetzt
    einholpunkt_zeichnen()  # Schnittpunkt (falls sichtbar)


def gerade_zeichnen(t_ende, tempo, vorsprung, farbe, deckkraft):  # Zeichnet eine Gerade im Diagramm
    py5.stroke(*farbe, deckkraft);
    py5.stroke_weight(3)  # Farbe, Deckkraft und Dicke
    py5.line(*zu_pixel(0, vorsprung), *zu_pixel(t_ende, strecke(t_ende, tempo, vorsprung)))  # Von Start bis t_ende


def einholpunkt_zeichnen():  # Zeichnet den berechneten Einholpunkt mit Hilfslinien
    p = treffpunkt()  # Treffpunkt holen
    if p is None and loesung_zeigen:  # Kein berechneter Einholpunkt, aber Lösung eingeschaltet:
        schrift("Die Geraden schneiden sich nicht: A holt B nie ein.", diagramm["x"] + 15, 375, 14, rot)  # Warntext
    if not sichtbar(): return  # Sonst nichts zeichnen
    x, y = zu_pixel(*p)  # Punkt in Pixel umrechnen
    py5.stroke(*rot);
    py5.stroke_weight(1.5)  # Rote, dünne Linien
    gestrichelte_linie(x, y, x, diagramm["y"]);
    gestrichelte_linie(x, y, diagramm["x"], y)  # Hilfslinien zu beiden Achsen
    py5.no_stroke();
    py5.fill(*rot);
    py5.circle(x, y, 12)  # Roter Punkt
    rechts = x > diagramm["x"] + diagramm["breite"] - 200  # Droht der Text rechts rauszurutschen?
    schrift(f"t = {p[0]:.1f} s,  s = {p[1]:.1f} m", x - 12 if rechts else x + 12, y + 24, 14, rot,
            "r" if rechts else "l")  # Beschriftung


# ---------- Formel-Karte ----------
# KI-Einsatz: Generierung der farbigen Formeln und Lösungsschritte.
# KI-Quelle: ChatGPT und Claude (projektweit eingesetzt).
# Beispielprompt (sinngemäss rekonstruiert):
# Zeige die Weg-Zeit-Formel und die aktuellen Werte farbig
# an und stelle die Berechnung des Einholpunkts dar.

def formel(teile, x, y, groesse, ausr="l"):  # Schreibt eine Formel aus farbigen Teilen
    teile = [(t, 30) if isinstance(t, str) else t for t in teile]  # Reiner Text -> dunkelgrau

    def g(t):
        return groesse * 0.6 if len(
            t) > 2 else groesse  # Teile mit einem dritten Tupeleintrag werden kleiner dargestellt

    if ausr == "c":  # Bei "c" die Formel zentrieren:
        for t in teile: py5.text_size(g(t)); x -= py5.text_width(
            t[0]) / 2  # Um die halbe Gesamtbreite nach links rücken
    for t in teile:  # Teil für Teil schreiben
        schrift(t[0], x, y + (groesse * 0.25 if len(t) > 2 else 0), g(t), t[1]);
        x += py5.text_width(t[0])  # Text schreiben, ggf. tiefer setzen und um seine Breite weiterrücken


def kasten(x, y, b, h, farbe, rahmen=False):  # Farbig hinterlegter Kasten
    py5.no_stroke();
    py5.fill(*farbe, 30);
    py5.rect(x, y, b, h, 8)  # Helle Fläche in der Farbe
    if rahmen:
        py5.no_fill();
        py5.stroke(*farbe);
        py5.stroke_weight(3);
        py5.rect(x, y, b, h,
                 8)  # Kräftiger Rahmen (zum Hervorheben)
    else:
        py5.fill(*farbe);
        py5.rect(x, y, 6, h, 3)  # Sonst: farbiger Streifen links


def formeln_zeichnen():  # Zeigt die Weg-Zeit-Formel mit eingesetzten Zahlen
    karte(650, 325, 330, 320);
    x = 670  # Weisse Karte, linker Textrand
    a, b, v, z = zahl(tempo_a()), zahl(tempo_b()), zahl(vorsprung_b()), f"{zeit:.1f}"  # Aktuelle Werte als Text
    schrift("Weg-Zeit-Formel", x, 352, 18, 30);
    schrift(f"t = {z} s", 962, 352, 16, tuerkis, "r")  # Überschrift und aktuelle Zeit
    kasten(665, 364, 300, 60, orange, True)  # Hervorgehobener Kasten für die Formel
    formel(["s = ", ("s", orange), ("0", orange, "tief"), " + ", ("v", lila), " · ", ("t", tuerkis)], 815, 405, 32,
           "c")  # Grosse Formel
    formel(["s = Weg (m)    ", ("s", orange), ("0", orange, "tief"), (" = Vorsprung (m)", orange)], x, 444,
           13)  # Legende Zeile 1
    formel([("v = Tempo (m/s)    ", lila), ("t = Zeit (s)", tuerkis)], x, 462, 13)  # Legende Zeile 2
    for y, name, farbe, s0, tempo in ((474, "A", blau, "0", a), (534, "B", gruen, v, b)):  # Ein Kasten pro Läufer
        kasten(665, y, 300, 54, farbe)  # Kasten mit Streifen in Läuferfarbe
        formel([(f"{name}:  ", farbe), "s = ", (s0, orange), " + ", (tempo, lila), " · ", ("t", tuerkis)], 680, y + 23,
               18)  # Formel des Läufers
        weg = strecke(zeit, tempo_a()) if name == "A" else strecke(zeit, tempo_b(), vorsprung_b())  # Aktuelle Strecke
        formel(
            ["jetzt:  s = ", (s0, orange), " + ", (tempo, lila), " · ", (z, tuerkis), " = ", (f"{weg:.1f} m", farbe)],
            680, y + 45, 14)  # Eingesetzt
    if sichtbar():  # Lösung an oder Treffpunkt erreicht:
        kasten(665, 594, 300, 46, rot)  # Roter Lösungskasten
        formel([("Gleich weit:  ", rot), (a, lila), " · t = ", (v, orange), " + ", (b, lila), " · t"], 680, 612,
               14)  # Gleichung aufstellen
        formel([("t = ", rot), (v, orange), " : (", (a, lila), " - ", (b, lila), ") = ",
                (f"{treffpunkt()[0]:.1f} s", rot)], 680, 633, 16)  # Gleichung gelöst
    elif treffpunkt() is None:
        schrift("A ist nicht schneller -> kein Einholen", x, 622, 14, rot)  # A zu langsam
    else:
        schrift("Tipp: Wann sind beide gleich weit?", x, 622, 14, 120)  # Denkanstoss, solange Lösung verborgen
    if zeitraffer() > 1: schrift(f"Zeitraffer x{zeitraffer()}", 625, 345, 12, 120,
                                 "r")  # Hinweis oben rechts im Diagramm

    # ---------- Regler und Buttons ----------
    # KI-Einsatz: Generierung der grafischen Bedienelemente.
    # KI-Quelle: ChatGPT und Claude (projektweit eingesetzt).
    # Beispielprompt (sinngemäss rekonstruiert):
    # Gestalte Schieberegler und Buttons mit verständlichen
    # Beschriftungen und einer Anzeige ihres aktuellen Zustands.


def steuerung_zeichnen():  # Zeichnet den unteren Bereich
    karte(20, 655, 960, 180)  # Weisse Karte als Hintergrund
    for r in regler: regler_zeichnen(r)  # Alle Regler zeichnen
    start = "Pause" if laeuft else "Nochmals" if zeit >= max_zeit() else "Weiter" if zeit > 0 else "Start"  # Passende Beschriftung
    button_zeichnen(button_start, start, (70, 170, 90))  # Start/Pause-Button
    button_zeichnen(button_reset, "Zurücksetzen", (200, 200, 200))  # Reset-Button
    button_zeichnen(button_loesung, "Lösung verbergen" if loesung_zeigen else "Lösung zeigen",
                    (240, 190, 190))  # Lösungs-Button


def regler_zeichnen(r):  # Zeichnet einen Schieberegler
    grau, pos = (170 if laeuft else 30), py5.remap(r["wert"], r["min"], r["max"], regler_start,
                                                   regler_ende)  # Textfarbe und Knopf-Position
    schrift(r["text"], 40, r["y"] + 5, 16, grau)  # Beschriftung
    py5.stroke_weight(6);
    py5.stroke(220);
    py5.line(regler_start, r["y"], regler_ende, r["y"])  # Graue Führungslinie
    py5.stroke(*((200, 200, 200) if laeuft else r["farbe"]));
    py5.line(regler_start, r["y"], pos, r["y"])  # Farbiger Teil bis zum Knopf
    py5.no_stroke();
    py5.fill(*((190, 190, 190) if laeuft else r["farbe"]));
    py5.circle(pos, r["y"], 24)  # Runder Knopf
    schrift(zahl(r["wert"]), 620, r["y"] + 6, 18, grau)  # Zahlenwert rechts daneben
    if laeuft and r is regler[0]: schrift("Zum Ändern zuerst pausieren", regler_start, r["y"] - 16, 13,
                                          150)  # Hinweis, wenn gesperrt


def button_zeichnen(button, text, farbe):  # Zeichnet einen Button
    x, y, b, h = button  # Koordinaten entpacken
    py5.no_stroke();
    py5.fill(*[max(0, f - 25) for f in farbe] if ist_ueber(button) else farbe)  # Beim Hovern dunkler
    py5.rect(x, y, b, h, 10)  # Rechteck mit runden Ecken
    schrift(text, x + b / 2, y + h / 2 + 6, 17, 30, "c")  # Text mittig


py5.run_sketch()  # Startet das py5-Fenster
