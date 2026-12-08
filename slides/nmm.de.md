---
marp: true
theme: default
paginate: true
footer: "AI5049, Hochschule Fulda | Mo. 12. Okt. | Kurseinführung"
size: 16:9
lang: de
title: Network Management and Monitoring (AI5049)
description: Deutsche Vorlesungsfolien für AI5049, Wintersemester 2026/27, Hochschule Fulda
style: |
  /* Fulda green identifies slide titles. Subheadings use weight, not color. */
  :root { --hfd:#72bf44; --ink:#303030; }
  section {
    background:#fff; color:var(--ink); font-family:Arial,'Liberation Sans',sans-serif;
    font-size:27px; line-height:1.3; padding:66px 78px 125px;
    display:flex; flex-direction:column; justify-content:center;
    border:0; background-image:none;
  }
  section > * { flex-shrink:0; }
  section::before { display:none; }
  section h1 { color:var(--hfd) !important; font-weight:700; }
  section h2, section h3, section h4, section h5, section h6 { color:var(--ink) !important; font-weight:700; font-size:27px; }
  section h1 *, section h2 *, section h3 *, section h4 *, section h5 *, section h6 * { color:inherit !important; }
  h1 { font-size:42px; line-height:1.15; margin:0 0 25px; letter-spacing:-.5px; text-wrap:balance; }
  h2 { font-size:27px; line-height:1.2; margin:8px 0 22px; }
  p,li,td,th { text-wrap:balance; }
  .math-phrase { display:inline-block; white-space:nowrap; }
  section > p,section > ul,section > ol { margin:10px 0; }
  li { margin:6px 0; }
  li p { margin:0; }
  strong { font-weight:700; }
  blockquote { border-left:4px solid #ccc; color:var(--ink); padding:8px 20px; margin:16px 0; }
  blockquote p { margin:3px 0; }
  table { width:100%; display:table; font-size:27px; line-height:1.25; margin:12px 0; border-collapse:collapse; }
  th { background:#eee; font-weight:700; }
  td,th { border:1px solid #ddd; padding:8px 12px; }
  tr,tr:nth-child(2n) { background:#fff; }
  code { font-size:21px; background:none; border-radius:0; padding:0; }
  pre { font-size:21px; line-height:1.28; background:#f5f5f5; padding:15px 18px; margin:13px 0; border:0; border-radius:3px; }
  pre code { font-size:1em; padding:0; background:none; }
  pre code span { color:var(--ink) !important; }
  a { color:var(--ink); text-decoration:underline; text-decoration-color:var(--hfd); text-underline-offset:.14em; text-decoration-thickness:1.5px; }
  section img { display:block; object-fit:contain; max-width:100%; max-height:250px; margin:0 auto; }
  section > p:has(img) { margin:12px 0 20px; }
  .badge { display:none; }
  .sources { position:absolute; left:78px; right:78px; bottom:65px; font-size:14px; line-height:1.25; max-height:36px; }
  .sources a { color:#666; text-decoration:none; }
  footer { position:absolute; bottom:22px; left:78px; right:112px; font-size:14px; line-height:1.1; color:#777; }
  /* Primary references share the existing footer without adding a source strip. */
  section footer:has(.footer-refs) { display:flex; align-items:baseline; justify-content:space-between; gap:24px; }
  .footer-context { white-space:nowrap; }
  .footer-refs { display:inline-flex; gap:16px; white-space:nowrap; }
  section footer .footer-refs a { color:#777; text-decoration:underline; text-decoration-color:var(--hfd); text-underline-offset:.18em; text-decoration-thickness:1px; }
  section::after { bottom:20px; right:38px; font-size:17px; color:#777; }
  section.day,section.chapter,section.title,section.joke { justify-content:center; }
  section.title h1 { font-size:46px; line-height:1.12; }
  section.chapter h1 { font-size:46px; }
  section.chapter > p { font-size:29px; }
  section.joke h1 { font-size:43px; margin-bottom:32px; }
  section.joke > p { font-size:31px; margin:10px 0; }
  section.joke > p:last-of-type { font-size:27px; margin-top:28px; }
  section.task blockquote { background:none; }
  section.visual img { max-height:315px; }
  section.visual > p:not(:has(img)) { margin:8px 0; }
  section.figure img { max-height:375px; }
  section.figure > p:not(:has(img)) { margin:8px 0; }
  section.schedule table { font-size:27px; }
  section.schedule td,section.schedule th { padding:7px 12px; }

  /* Scope these overrides: the imported Marp theme has section-qualified rules. */
  section table tr, section table tr:nth-child(2n), section table td { background:#fff; }
  section table th { background:#fff; border-bottom:2px solid #bbb; text-align:left; }
  section table th, section table td { border-left:0; border-right:0; border-top:0; }
  section table td { border-bottom:1px solid #ddd; }
  section table { border:0; }
  section pre { color:#303030; background-color:#f5f5f5; }
  section code { color:#303030; background:none; }
  section pre code { background:none; }
  section pre code span { color:#303030 !important; }
  section > p:has(img) { margin-top:18px; }

  section thead:not(:has(th:not(:empty))) { display:none; }

  /* Short teaching beats use native type, without a gray meme panel. */
  section.statement h1 { font-size:50px; margin-bottom:28px; }
  section.statement > p { font-size:30px; line-height:1.3; }
  /* Keep explanations beside the part of the diagram they describe. */
  section .figure-explanation { display:grid; grid-template-columns:1fr 1fr; gap:44px; align-items:center; margin:12px 0 20px; }
  section .figure-explanation img { width:100%; max-height:260px; }
  section .figure-explanation p { margin:0 0 18px; font-size:27px; }
  section .figure-explanation p:last-child { margin-bottom:0; }
  section .paired-notes { display:grid; grid-template-columns:1fr 1fr; gap:44px; margin:8px 0 14px; }
  section .paired-notes h2 { font-size:27px; margin:0 0 8px; }
  section .paired-notes p { margin:0; font-size:27px; }
  /* Keep terminal context and its commands together at one type size. */
  section .terminal { margin:18px 0; padding-top:14px; border-top:1px solid #ddd; }
  section .terminal-entry { display:flex; align-items:baseline; gap:16px; margin:0 0 12px; font-size:21px; }
  section .terminal-label { margin:0 0 6px; font-size:21px; font-weight:700; }
  section .terminal pre { margin:0; padding:12px 16px; }
  /* Introductory schedules and review criteria read as two short groups. */
  section .intro-calendar, section .intro-columns {
    display:grid; grid-template-columns:1fr 1fr; gap:40px;
    align-items:start; margin:12px 0;
  }
  section .intro-calendar { font-size:24px; line-height:1.3; }
  section .intro-calendar h2 { font-size:27px; margin:0 0 16px; }
  section .intro-calendar ul, section .intro-columns ul { margin:0; padding-left:24px; }
  section .intro-calendar p, section .intro-columns p { margin:0 0 16px; }
  /* A chronological calendar keeps workshop dates and deadlines together. */
  section.calendar { padding-top:48px; padding-bottom:76px; }
  section.calendar h1 { margin-bottom:18px; }
  section.calendar > p { font-size:23px; margin:8px 0; }
  section.calendar table { font-size:24px; line-height:1.15; margin:8px 0; }
  section.calendar td, section.calendar th { padding:4px 12px; }
  section.calendar th:first-child, section.calendar td:first-child { width:27%; white-space:nowrap; }
  /* Provenance remains visible without consuming a teaching paragraph. */
  .synthetic-label { position:absolute; right:78px; bottom:92px; font-size:14px; color:#666; }
  .nowrap { white-space:nowrap; }

  /* Covers and session openers share a dark ground and a quiet footer. */
  section.course-cover, section.day { background:#182323; color:#f2f4ee; }
  section.course-cover {
    padding:0 78px 28px;
  }
  section.course-cover .cover-term {
    display:flex;
    align-items:center;
    gap:20px;
    margin:0 0 34px;
    color:#c7d2ca;
    font-size:22px;
  }
  section.course-cover .cover-term strong {
    border-right:1px solid #718479;
    padding-right:20px;
    color:var(--hfd);
    letter-spacing:.06em;
  }
  section.course-cover h1 {
    margin:0 0 32px;
    color:#f2f4ee !important;
    font-size:82px;
    line-height:.99;
    letter-spacing:-.045em;
    text-wrap:nowrap;
  }
  section.course-cover > p { font-size:25px; margin:0; }
  section.course-cover .cover-art {
    position:absolute;
    right:78px;
    top:68px;
    width:552px;
    height:auto;
    max-height:none;
  }
  section.course-cover footer, section.day footer {
    left:78px;
    right:78px;
    bottom:28px;
    padding-top:16px;
    border-top:1px solid #4b5c55;
    color:#c0cbc3;
  }

  section.day {
    justify-content:center;
    padding:54px 594px 96px 78px;
  }
  section.day h2 { display:flex; align-items:center; gap:18px; margin:0 0 24px; font-size:25px; }
  section.day h2 span:first-child { color:var(--hfd) !important; }
  section.day h2 span:last-child {
    border-left:1px solid #718479; padding-left:18px; color:#c7d2ca !important; font-weight:400;
  }
  section.day h1 { margin:0; color:#f2f4ee !important; font-size:56px; line-height:1.08; letter-spacing:-.035em; }
  section.day > p { margin:27px 0 0; color:#d5dfd7; font-size:27px; line-height:1.45; }
  section.day .day-art {
    position:absolute;
    left:54%;
    top:47%;
    transform:translateY(-50%);
    width:36%;
    height:auto;
    max-height:none;
  }
  section.day::after { color:#c0cbc3; bottom:26px; }
---
[en-source]: #30101d4a27661a10

<!-- _class: course-cover -->
<!-- _paginate: false -->
<!-- _footer: "Hochschule Fulda | Mo. 12. Okt. | Kurseinführung" -->

<p class="cover-term"><strong>AI5049</strong> Wintersemester 2026/27</p>

# Network<br>Management<br>and Monitoring

Lucas Immanuel Nickel

<img class="cover-art" src="assets/course-cover.svg" alt="Zwei Core-Links und die Anschlüsse von ReefNet an Ocean Research, Lagoon Transit und Pacific Transit">

---

[en-source]: #2db27f54a2bbbf4c

<!-- _class: content core -->

# Von wo ist der Dienst erreichbar?

Im Operations-Lab meldet ein Nutzer bei Lagoon: „Ich erreiche den Webdienst von Ocean Research nicht.“

| Frage | So prüfen wir das |
|---|---|
| Antwortet der Host? | Von Lagoon und Pacific aus über IPv4 und IPv6 pingen. |
| Antwortet auch der Webdienst? | Den Vergleich mit HTTP wiederholen. |
| Hat der betroffene Nachbar eine Route zum Zielnetz? | Prüfen, ob ReefNet das Präfix ankündigt und ob der Nachbar die Route installiert. |

ReefNet ist der Internetprovider (ISP) zwischen den Testrechnern und Ocean Research.

---

[en-source]: #e2d3b9891374a298

<!-- _class: content core -->

# Über mich

Lucas Immanuel Nickel

- Network Operations Engineer beim DE-CIX
- Wissenschaftlicher Mitarbeiter an der Hochschule Fulda
- M.Sc. Angewandte Informatik, Forschungsaufenthalt an der University of Toronto

---

[en-source]: #b36420312567ed70

<!-- _class: content calendar -->

# Drei Labortage mit ReefNet

Wintersemester 2026/27

| Datum | Uhrzeit | Thema |
|---|---|---|
| Mo. 12. Okt. | 13:45–17:00 | Netzwerkgrundlagen |
| Di. 13. Okt. | 08:45–15:15 | Netzbetrieb, Automatisierung und Störungen |
| Mi. 14. Okt. | 08:45–15:15 | Monitoring und Observability |

Nach kurzen Demos arbeitet ihr an den Laborrechnern. Containerlab ist dort bereits installiert.

---

[en-source]: #6092d770231df0d3

<!-- _class: content calendar -->

# Erstfassung im Januar, Endfassung im Februar

Wintersemester 2026/27. Workshops von 13:45 bis 18:45 Uhr.

| Datum | Termin |
|---|---|
| Fr. 30. Okt. | Forschungsfragen und Quellen |
| Fr. 13. Nov. | Versuchsplanung |
| Fr. 27. Nov. | Datenanalyse |
| **Fr. 27. Nov.** | **Gruppenwahl endet um 23:59 Uhr** |
| Fr. 11. Dez. | Projektergebnisse auswerten |
| **Mo. 11. Jan.** | **Vollständiger Entwurf und Begleitmaterial bis 23:59 Uhr** |
| Fr. 22. Jan. | Peer-Review in Präsenz |
| Fr. 5. Feb. | Präsentationen und Reproduktion der Ergebnisse |
| **Fr. 12. Feb.** | **Paper, Artefakt und Erklärung bis 23:59 Uhr** |

Die Präsentationen sind unbenotet.

---

[en-source]: #9a85a77fb4fb9074

<!-- _class: content core -->

# So arbeiten wir im Workshop.

| Phase | Ablauf |
|---|---|
| Einstieg | Ich gebe euch den Ablauf, die Pausen und die geplante Endzeit durch. |
| Methoden | Wir gehen gemeinsam ein Beispiel aus dem Netzbetrieb durch. |
| Projektarbeit | Ihr entscheidet, was ihr ausprobiert. Wo ihr feststeckt, schauen wir gemeinsam drauf. |
| Abschluss | Jede Gruppe legt ihren nächsten Schritt fest. |

Die Teilnahme ist freiwillig. Lasst andere ausreden. Wenn ich gerade eine Gruppe berate, wartet bitte, bis wir das Gespräch beendet haben.

---

[en-source]: #787dafe477a36dba

<!-- _class: content core -->

# Euer Projekt beantwortet eine Forschungsfrage.

**Eine Frage pro Gruppe. Drei bis vier Personen. Erklärt, was ihr vergleicht und warum.**

| Abgabe | Anforderung |
|---|---|
| Paper | Englisch, zweispaltiges IEEE-Format, sechs Seiten einschließlich Literaturverzeichnis |
| Artefakt | Nachvollziehbare und reproduzierbare Ergebnisse |
| Erklärung | Einzel- und Gruppenbeiträge, außerhalb des Seitenlimits |

Gruppenwahl: **Mo. 12. Okt., 13:45 Uhr bis Fr. 27. Nov., 23:59 Uhr**. Benennt eine Ansprechperson.

<div class="sources"><a href="https://conferences.ieeeauthorcenter.ieee.org/write-your-paper/authoring-tools-and-templates/">IEEE paper templates</a></div>

---

[en-source]: #64599e1158f3c176

<!-- _class: content core -->

# Jedes Projekt braucht eine eigene Untersuchung.

Untersucht eine Frage zu Netzbetrieb, Automatisierung oder Monitoring mit einer **eigenen empirischen, technischen oder formalen Arbeit**. Literatur unterstützt die Untersuchung. Eine reine Literaturarbeit reicht nicht aus.

Ausgeschlossen sind:
- Angriffsentwicklung, Exploitation, Umgehen von Schutzmaßnahmen und Abgreifen von Zugangsdaten
- Verdeckte Überwachung, personenbezogenes Profiling und Deep Packet Inspection privater Kommunikation
- Aktive Tests auf fremden Systemen ohne Erlaubnis

Protokollanalysen und kontrollierte Störungen im eigenen Lab sind möglich.

---

[en-source]: #ee31950e30d5f4ae

<!-- _class: content core -->

# Paper und Artefakt bestimmen die Projektnote.

Ich bewerte **Paper und Artefakt** gemeinsam. Im Regelfall erhält die Gruppe eine Note. Erhebliche, dokumentierte Unterschiede bei den Beiträgen können zu Einzelnoten führen.

| Bereich | Gewicht |
|---|---:|
| Einleitung und verwandte Arbeiten | 20 % |
| Ansatz und Methodik | 25 % |
| Evaluation und Ergebnisse | 30 % |
| Diskussion und Fazit | 15 % |
| Abstract, Darstellung und Reproduzierbarkeit | 10 % |

---

[en-source]: #7469f0ea2f420dad

<!-- _class: content core -->

# Wer hat welchen Teil des Projekts übernommen?

Dokumentiert eigene und gemeinsame Beiträge in der [Erklärung](https://github.com/Stinktopf/network-management-and-monitoring/blob/main/slides/resources/templates/DECLARATION.md).

| Bestandteil | Was ihr angebt |
|---|---|
| Paper | Abschnitte, Abbildungen und Überarbeitungen |
| Artefakt | Code, Konfiguration und Experimente |
| Gemeinsame Arbeit | Gemeinsame Aufgabe und Beitrag jedes Mitglieds |

---

[en-source]: #c91bf6b57c550720

<!-- _class: content core -->

# Was brauche ich, um euer Ergebnis nachzuvollziehen?

Das **Artefakt** enthält alles, womit sich euer Ergebnis nachrechnen oder erneut erzeugen lässt.

- Code und Konfigurationen
- Daten und Softwareversionen
- Schritte zur Reproduktion
- Zufallsstartwerte, fehlgeschlagene Läufe und Ausschlüsse

Ihr entscheidet, ob das Repository öffentlich ist. Ich brauche für die Bewertung Zugriff.

---

[en-source]: #db548f3ce7f0d1ff

<!-- _class: content core -->

# Wissenschaftliche Aussagen brauchen überprüfbare Belege.

Beachtet die [IEEE-Regeln zur Publikationsethik](https://journals.ieeeauthorcenter.ieee.org/become-an-ieee-journal-author/publishing-ethics/ethical-requirements/).

- Gebt Quellen für Ideen, Methoden, Daten und Abbildungen an
- Prüft Quellenangaben am Original
- Berichtet, was ihr tatsächlich gemessen habt
- Bewahrt auch widersprechende Befunde auf
- Benennt Grenzen und Unsicherheit

Auch ein Ergebnis, das eurer Hypothese widerspricht, gehört ins Paper.

---

[en-source]: #7e971e07b10847ea

<!-- _class: content core -->

# Wesentliche KI-Unterstützung muss offengelegt werden.

Es gilt die [IEEE-Richtlinie zu KI-generierten Inhalten](https://conferences.ieeeauthorcenter.ieee.org/author-ethics/guidelines-and-policies/submission-policies/).

- Nur Rechtschreibung und Grammatik korrigiert: Angabe freiwillig
- Text erzeugt oder wesentlich umgeschrieben: angeben
- Abbildungen oder Code erzeugt: angeben
- Nennt in den **Acknowledgments** das System, die betroffenen Teile und den Umfang

Ihr tragt die Verantwortung für Quellen, Code und fachliche Aussagen.

---

[en-source]: #efae36b81eb0d795

<!-- _class: content core -->

# Ein qualifiziertes Peer-Review bringt eine Notenstufe.

**In Präsenz. Es gibt keinen Nachholtermin.**

Ein qualifiziertes Review verbessert die individuelle Note um **eine Stufe**, etwa von 2,3 auf 2,0. Bestnote ist **1,0**. Nicht bestandene Leistungen bleiben unverändert.

Eine Seite, leserlich von Hand, auf Deutsch oder Englisch. Arbeitet selbstständig. **Keine KI oder sonstigen Hilfsmittel.**

Bei anerkanntem Nachteilsausgleich meldet euch frühzeitig beim Dozenten.

---

[en-source]: #d30a141f0dd313e2

<!-- _class: content core -->

# Ein qualifiziertes Review behandelt vier Punkte.

- **Zusammenfassung:** Forschungsfrage und Hauptergebnis
- **Methode:** eine methodische Entscheidung beurteilen
- **Urteil:** eine Stärke und eine Grenze begründen
- **Überarbeitung:** eine umsetzbare Verbesserung vorschlagen

Ich dokumentiere mein Urteil zu diesen vier Punkten und begründe es.

---

[en-source]: #4b0690b6f65008d6

<!-- _class: day core -->
<!-- footer: "AI5049, Hochschule Fulda | Mo. 12. Okt. | Tag 1: Netzwerkgrundlagen" -->

## <span>Tag 1</span> <span>Mo. 12. Okt.</span>

# Netzwerkgrundlagen

<img class="day-art" src="assets/course-cover.svg" alt="">

---

[en-source]: #6d9d83a0b6ec90ce

<!-- _class: content core -->

# Wie erreicht Lagoon den Dienst bei Ocean Research?

![width:1040px](assets/de/request-network.svg)

Eine Probe ist ein Rechner, der Testanfragen sendet. Heute erreichen beide Provider, Lagoon und Pacific, den Dienst bei Ocean Research. Verfolgt den Seitenaufruf von der DNS-Abfrage bis zur HTTP-Antwort. Wo kommt ein Router ins Spiel?

Alle Angaben gelten für ReefNet, sofern nichts anderes dabeisteht.

---

[en-source]: #ae2fe841bcf7da9a

<!-- _class: content core -->

# Was sagt das Inventar über Lagoon? Was sehen wir im Betrieb?

| Sicht | Was wir über Lagoon erfahren |
|---|---|
| Inventar (NetBox) | An welchen Ports Lagoon und ReefNet verbunden sein sollen |
| Router | Welchen nächsten Hop dieser Router für das Präfix wählt |
| Messverlauf (Grafana) | Wann die Schnittstelle zuletzt ihren Zustand gewechselt hat |
| Externe Probe | Ob die Anfrage von Lagoon aus erfolgreich war |

Das Kabel kann dokumentiert und der Port aktiv sein, obwohl die Kundenroute fehlt. Ob das Ziel von Lagoon aus antwortet, prüft die Probe.

---

[en-source]: #0acb1444455ae9b8

<!-- _class: content core -->

# Jede Schicht transportiert die Daten der Schicht darüber.

![width:1040px](assets/de/dns-encapsulation.svg)

Eine DNS-Anfrage (Domain Name System) fragt nach einer Adresse. Der Host verpackt sie in UDP oder TCP, dann in IP und Ethernet. Der Ethernet-Frame trägt das Paket über einen Link. Der Zielhost packt es wieder aus.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc768.html">RFC 768, UDP</a> | <a href="https://www.rfc-editor.org/rfc/rfc9293.html">RFC 9293, TCP</a></div>

---

[en-source]: #796e2b4dad3c6ae9

<!-- _class: content core -->

# DNS löst Dienstnamen in Adressen auf.

![width:1040px](assets/de/dns-resolution.svg)

Ein rekursiver Resolver folgt DNS-Verweisen. Die TTL begrenzt die Cache-Dauer. A-Records liefern IPv4-, AAAA-Records IPv6-Adressen. Die Probe fragt Ocean Research direkt.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc1034.html">DNS: RFC 1034</a> | <a href="https://www.rfc-editor.org/rfc/rfc3596.html">AAAA: RFC 3596</a></div>

---

[en-source]: #203ec62fd41d48a2

<!-- _class: content core -->

# Was passiert bei TCP und UDP, wenn ein Paket fehlt?

| | TCP | UDP |
|---|---|---|
| Daten | Geordneter Bytestrom | Einzelne Datagramme |
| Verbindung | Erforderlich | Keine |
| Erneute Übertragung | Im Protokoll vorgesehen | Entscheidung der Anwendung |

Bei TCP und UDP identifizieren IP-Adresse und Port den Endpunkt.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc768.html">UDP: RFC 768</a> | <a href="https://www.rfc-editor.org/rfc/rfc9293.html">TCP: RFC 9293</a></div>

---

[en-source]: #7ee85fbf3c07bc08

<!-- _class: content core -->

# TCP baut vor dem Datenaustausch eine Verbindung auf.

![width:1040px](assets/de/tcp-handshake.svg)

Der Client sendet SYN, der Server antwortet mit SYN+ACK, der Client bestätigt. Danach ordnet TCP die Bytes, überträgt verlorene Daten erneut und regelt die Senderate bei Überlast.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc9293.html">RFC 9293, TCP</a></div>

---

[en-source]: #a9a770efb45e0602

<!-- _class: content core -->

# Fünf Felder identifizieren einen Datenfluss.

HTTP-Prüfung von der Lagoon-Probe zu Ocean Research:

| Feld | Wert |
|---|---|
| Quelladresse | `203.0.113.10` |
| Zieladresse | `198.51.100.10` |
| Protokoll | TCP |
| Quellport | Vom Client gewählt, etwa `51514` |
| Zielport | `80`, HTTP |

Pakete mit diesem **5-Tupel** gehören zu einem Flow. Eine spätere Verbindung kann einen anderen Quellport verwenden.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc9293.html">RFC 9293, TCP</a> | <a href="https://www.rfc-editor.org/rfc/rfc7011.html">Flow keys: RFC 7011</a></div>

---

[en-source]: #13bdf3f4e10dbc9f

<!-- _class: content core -->

# Router ersetzen bei der Weiterleitung den Ethernet-Header.

![width:1040px](assets/de/router-forwarding.svg)

Die Ziel-IP identifiziert den Host bei Ocean Research. Der Router ermittelt den nächsten Hop und trägt dessen Ethernet-Adresse (MAC-Adresse) in einen neuen Frame ein.

<div class="sources"><a href="https://standards.ieee.org/ieee/802.3/10422/">IEEE 802.3-2022, Ethernet</a> | <a href="https://www.rfc-editor.org/rfc/rfc1812.html">RFC 1812, IPv4 routing</a> | <a href="https://www.rfc-editor.org/rfc/rfc8200.html">IPv6: RFC 8200</a> | <a href="https://www.rfc-editor.org/rfc/rfc791.html">IPv4: RFC 791</a></div>

---

[en-source]: #5b4f5153194fd54b

<!-- _class: content core -->

# Ziele im lokalen Netz brauchen kein Gateway.

![width:1040px](assets/de/local-remote.svg)

Ein /25 lässt sieben Hostbits und damit 128 Adressen. Lagoons Netz reicht von 203.0.113.0 bis .127. Für .42 sucht die Probe die MAC-Adresse des Zielhosts, für 198.51.100.10 die des Gateways.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc1812.html">RFC 1812, IPv4 routing</a></div>

---

[en-source]: #2cf6a8419b4df9ba

<!-- _class: content core -->

# Das längste passende Präfix bestimmt den nächsten Hop.


Ziel: **198.51.100.200**. Beispiel für eine Weiterleitungstabelle (FIB):

| Präfix | Nächster Hop |
|---|---|
| `0.0.0.0/0` | `10.0.0.1` |
| `198.51.100.0/24` | `10.0.0.2` |
| **`198.51.100.128/25`** | **`10.0.0.3`** |

Alle drei Präfixe passen zu .200. Das /25 legt die meisten Adressbits fest. Der Router leitet das Paket an 10.0.0.3 weiter.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc1812.html">RFC 1812, IPv4 routing</a> | <a href="https://www.rfc-editor.org/rfc/rfc1812.html#section-5.2.4.3">Longest prefix match: RFC 1812</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #334bf4e6746817a2

<!-- _class: content core -->

# Wie findet der Sender die MAC-Adresse des nächsten Hops?

![width:880px](assets/de/neighbor-resolution.svg)

<div class="paired-notes">
<div><h2>IPv4: Address Resolution Protocol (ARP)</h2><p>ARP ermittelt die MAC-Adresse zur IPv4-Adresse des nächsten Hops.</p></div>
<div><h2>IPv6: Neighbor Discovery (ND)</h2><p>Neighbor Discovery nutzt ICMPv6 zur Adressauflösung.</p></div>
</div>

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4861.html">ND: RFC 4861</a> | <a href="https://www.rfc-editor.org/rfc/rfc826.html">ARP: RFC 826</a></div>

---

[en-source]: #fa8c15f27d719267

<!-- _class: content core -->

# Woher weiß ein Switch, an welchen Port ein Frame gehört?

![width:1040px](assets/de/switch-forwarding.svg)

Der Switch merkt sich Quell-MAC und Eingangsport. Ein bekanntes Ziel erreicht er über den gelernten Port. Bei unbekannter Ziel-MAC flutet er den Frame über die anderen zulässigen Ports der Broadcast-Domäne.

<div class="sources"><a href="https://1.ieee802.org/maintenance/802-1q-2022-rev/">IEEE 802.1Q, Bridges and Bridged Networks</a></div>

---

[en-source]: #328076efeea91660

<!-- _class: content core -->

# Woher kennt der Router diese Routen?

Im laufenden Lab verlasst ihr den Router mit `quit`, einen Linux-Knoten mit `exit`.

| Routentyp | Ursprung |
|---|---|
| Direkt verbunden | Schnittstelle mit IP-Adresse |
| Statisch | Konfiguration durch den Betreiber |
| Dynamisch | Routingprotokoll |

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=edge01.bob1.reefnet.test</code></div>
<div class="terminal-label">Router-CLI</div>
<pre><code>show network-instance default route-table ipv4-unicast summary</code></pre>
</div>

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc1812.html">RFC 1812, IPv4 routing</a></div>


---

[en-source]: #1bc824a8c8091f7d

<!-- _class: content core -->

# Wer entscheidet, wie ein Netz seine Nachbarn erreicht?

![width:1040px](assets/de/as-domains.svg)

Ein autonomes System (AS) verwaltet sein Routing selbst. Ein Interior Gateway Protocol (IGP) findet Wege innerhalb des AS. Jedes Kunden- und Transitnetz in der Abbildung kann viele Router enthalten.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4271.html">RFC 4271, BGP</a></div>

---

[en-source]: #7fca201cc1fb4c6b

<!-- _class: content core -->

# RIP meldet Distanzen, OSPF beschreibt Links.


![width:1100px](assets/de/routing-methods.svg)

<div class="paired-notes">
<div><p><strong>RIP: B kennt D in einem Hop.</strong><br>A addiert den Hop zu B und meldet D mit zwei Hops.</p></div>
<div><p><strong>OSPF: Jeder meldet seine Links.</strong><br>Nachbarn verbreiten die Meldungen in der Area. Jeder Router berechnet seine Wege auf derselben Karte.</p></div>
</div>

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc2328.html">OSPF: RFC 2328</a> | <a href="https://www.rfc-editor.org/rfc/rfc2453.html">RIP: RFC 2453</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #b9b56014ca5b2b26

<!-- _class: content core -->

# OSPF minimiert die Summe der Linkkosten.

<div class="figure-explanation">
<img src="assets/de/igp-costs.svg" alt="Beispiel: A erreicht D über B mit Kosten 2 oder über C mit Kosten 7.">
<div>
<p>Dijkstras Algorithmus minimiert die Summe der Linkkosten.<br>Über B: <strong>1 + 1 = 2</strong>. Über C: 5 + 2 = 7.</p>
<p>ReefNet nutzt OSPFv2 für IPv4 und OSPFv3 für IPv6-Loopbacks. Je Version: zweimal Full zum selben Nachbarn über zwei Core-Links.</p>
</div>
</div>

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=edge01.bob1.reefnet.test</code></div>
<div class="terminal-label">Router-CLI</div>
<pre><code>show network-instance default protocols ospf neighbor</code></pre>
</div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc5340.html">OSPFv3: RFC 5340</a> | <a href="https://www.rfc-editor.org/rfc/rfc2328.html">OSPFv2: RFC 2328</a></div>

---

[en-source]: #34a015fb7e49e991

<!-- _class: content core -->

# BGP tauscht Präfixe und Pfadattribute aus.

Das Border Gateway Protocol (BGP) ist ein **Pfadvektorprotokoll**. Zu jedem angekündigten Präfix nennt es Attribute, darunter die Folge der autonomen Systeme.

<div class="paired-notes">
<div><h2>eBGP</h2><p>Routen zwischen autonomen Systemen.</p></div>
<div><h2>iBGP</h2><p>Routen innerhalb eines AS.<br>In ReefNet macht das IGP die iBGP-Next-Hops erreichbar.</p></div>
</div>

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=edge01.bob1.reefnet.test</code></div>
<div class="terminal-label">Router-CLI</div>
<pre><code>show network-instance default protocols bgp neighbor</code></pre>
<pre><code>show network-instance default protocols bgp routes ipv4 summary</code></pre>
</div>

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4271.html">BGP: RFC 4271</a></div>


---

[en-source]: #6741b6eec4429b95

<!-- _class: content core -->

# Welche Adressfamilien handeln die BGP-Peers aus?

**AFI** (Address Family Identifier): etwa IPv4 oder IPv6.<br> **SAFI** (Subsequent Address Family Identifier): etwa Unicast.

| In ReefNet | Beispiele für angekündigte Ziele |
|---|---|
| `ipv4-unicast` | `198.51.100.0/24` |
| `ipv6-unicast` | `2001:db8:100::/48` |

Die Peer-Adresse benennt den Nachbarn der BGP-Session. AFI/SAFI zeigt, welche Routen die Peers darüber austauschen können.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4760.html">Multiprotocol BGP: RFC 4760</a></div>

---

[en-source]: #4d3e8a607bf50583

<!-- _class: content core -->

# Warum wählt BGP manchmal den längeren AS-Pfad?

Für vergleichbare Routen:

1. Lokale Routingregeln anwenden.
2. Höhere Local Preference bevorzugen.
3. AS_PATH und weitere Auswahlkriterien vergleichen.

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=edge01.bob1.reefnet.test</code></div>
<div class="terminal-label">Router-CLI</div>
<pre><code>show network-instance default protocols bgp routes ipv4 prefix 198.51.100.0/24</code></pre>
</div>

Eine Kundenroute mit höherer Local Preference kann auch mit längerem AS-Pfad gewinnen.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4271.html">RFC 4271, BGP</a></div>

---

[en-source]: #346fbd6d4d002b8b

<!-- _class: content core -->

# Transit und Peering bieten unterschiedliche Reichweite.

| | Transit | Peering |
|---|---|---|
| Erreichbarkeit | Der Provider transportiert Kundenverkehr zu anderen Netzen | Peers tauschen eigene Routen und die ihrer Kunden aus |
| Vereinbarung | Der Kunde bezahlt den Provider | Häufig ohne gegenseitige Zahlungen |

Ein **Internet Exchange Point (IXP)** verbindet Netze zum Peering. Über ihn erreichen die Peers auch die Kunden des jeweils anderen. Für jedes weitere Ziel brauchen sie eine passende Route.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc7908.html">RFC 7908, route leaks</a></div>

---

[en-source]: #736741d3f10a767b

<!-- _class: content core -->

# Wer vergibt die IP-Adressen?

![width:1040px](assets/de/address-hierarchy.svg)

IANA vergibt Adressblöcke an regionale Registries (RIRs). Diese teilen sie Netzen zu. Welchen Weg ein Paket nimmt, entscheidet das Routing. ReefNet nutzt Adressen für Dokumentationszwecke.

<div class="sources"><a href="https://www.iana.org/numbers">IANA, Number Resources</a></div>


---

[en-source]: #7ffd92da9310f315

<!-- _class: content core -->

# Die Antwort braucht einen eigenen Rückweg.

![width:1040px](assets/de/response-path.svg)

Der Dienst sucht für die Antwort selbst eine Route. Hin- und Rückweg können auseinanderlaufen. Prüft beide Richtungen, wenn nur eine Probe ausfällt.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc1812.html">RFC 1812, IPv4 routing</a></div>

---

[en-source]: #403e5229e2f919fe

<!-- _class: content core -->

# ICMP meldet Erreichbarkeit und Zustellprobleme.

| Nachricht | Bedeutung |
|---|---|
| Echo Request / Reply | Ping |
| Destination Unreachable | Zustellung nicht möglich |
| Time Exceeded | TTL bzw. Hop Limit abgelaufen |
| Packet Too Big (IPv6) | Paket übersteigt die Link-MTU |

Eine Ping-Antwort bestätigt die IP-Erreichbarkeit. Die Anwendung muss separat geprüft werden.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4443.html">ICMPv6: RFC 4443</a> | <a href="https://www.rfc-editor.org/rfc/rfc792.html">ICMP: RFC 792</a></div>

---

[en-source]: #2f9181e16d994772

<!-- _class: content core -->

# Was passiert, wenn ein IPv6-Paket zu groß ist?

![width:900px](assets/de/pmtud-sequence.svg)

Ein IPv6-Router meldet **Packet Too Big**, wenn ein Paket nicht auf den nächsten Link passt. Router fragmentieren nicht. Jeder IPv6-Link muss 1.280 Byte tragen können.

Fehlt die Meldung, kann der Handshake klappen und der Download hängen. Kleinere TCP-Segmente helfen nur TCP. UDP und QUIC brauchen weiterhin Path MTU Discovery.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc8200.html">IPv6: RFC 8200</a> | <a href="https://www.rfc-editor.org/rfc/rfc4443.html">RFC 4443, ICMPv6</a> | <a href="https://www.rfc-editor.org/rfc/rfc4890.html">ICMPv6 filtering: RFC 4890</a> | <a href="https://www.rfc-editor.org/rfc/rfc2923.html">PMTUD black holes: RFC 2923</a> | <a href="https://www.rfc-editor.org/rfc/rfc8201.html">PMTUD: RFC 8201</a></div>


---

[en-source]: #91a082f9b4c09777

<!-- _class: content core -->

# Welche Hops antworten auf Traceroute?

![width:1040px](assets/de/traceroute-ttl.svg)

Traceroute erhöht schrittweise TTL (IPv4) oder Hop Limit (IPv6). Läuft der Wert ab, kann der Router mit ICMP Time Exceeded antworten. Eine ausbleibende Antwort allein beweist keinen Fehler bei der Weiterleitung.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc1812.html">RFC 1812, IPv4 routing</a></div>

---

[en-source]: #6add27d91835745f

<!-- _class: content core -->

# Auch auf einem korrekt gerouteten Pfad kann ein Link gestört sein.

| Medium | Signal | Fehlerhinweise |
|---|---|---|
| Kupfer | Elektrisch | Link-Ausfall, FCS-Fehler |
| Glasfaser | Licht | Niedriger Empfangspegel, FCS-Fehler |

Die **Frame Check Sequence (FCS)** erkennt beschädigte Frames. Der Fehlerzähler kann steigen, obwohl der Link aktiv bleibt.

<div class="sources"><a href="https://standards.ieee.org/ieee/802.3/10422/">IEEE 802.3-2022, Ethernet</a></div>

---

[en-source]: #14797e9eb797f69a

<!-- _class: content core -->

# Wie gelangen Anfrage und Antwort von Lagoon zu Ocean Research und zurück?

Startet auf der Lagoon-Probe. Euer Ziel ist `data.oceanresearch.test`.

**60 Minuten:** 30 für die Einrichtung, 30 für die Untersuchung. In WSL auf dem Laborrechner:
```bash
cd ~;
git clone https://github.com/Stinktopf/network-management-and-monitoring.git;
cd network-management-and-monitoring;
make setup;
make networking;
make task;
```

`make setup` endet mit READY FOR CLASS. Prüft DNS und HTTP. Skizziert den Paketpfad, vergleicht mit Pacific und wiederholt den Test über IPv6. [Übungsübersicht](https://github.com/Stinktopf/network-management-and-monitoring#exercises)

---

[en-source]: #020d331bc3f24136

<!-- _class: content core -->

# Namensauflösung, Weiterleitung und Anwendung lassen sich getrennt prüfen.

| Prüfung | Befund im vorbereiteten Networking-Lab |
|---|---|
| DNS | `data.oceanresearch.test` liefert `198.51.100.10` und `2001:db8:100::10` |
| Nächster Hop | Lagoon nutzt für den entfernten IPv4-Dienst das Gateway `203.0.113.1` |
| Rückweg | Antworten brauchen auf Kundenseite eine Route zum Netz der Probe |
| HTTP | Eine HTTP-Antwort bestätigt den Austausch mit der Anwendung |

Wiederholt die Tests von Pacific und über beide Adressfamilien. Notiert einen Befund, den ihr erklären könnt, und mögliche Abweichungen vom vorbereiteten Zustand.

---

[en-source]: #4a19cbc6ff258a57

<!-- _class: day core -->
<!-- footer: "AI5049, Hochschule Fulda | Di. 13. Okt. | Tag 2: Netzbetrieb und Automatisierung" -->

## <span>Tag 2</span> <span>Di. 13. Okt.</span>

# Netzbetrieb <span class="nowrap">und Automatisierung</span>

<img class="day-art" src="assets/course-cover.svg" alt="">

---

[en-source]: #727f5e3af4dd74f1

<!-- _class: content core -->

# Lagoon erreicht den Kunden über IPv6. Warum scheitert IPv4?

1. Vergleicht beide Probes und Adressfamilien. Verfolgt das Kundenpräfix: Wo fehlt es zum ersten Mal?
2. Behebt den Fehler in der CLI. Löst ihn für die Reparatur per gNMI erneut aus. Prüft den Dienst nach beiden Reparaturen.
3. Schaut euch an, wie Betreiber bei einem Backbone-Ausfall noch an ihre Router kamen.

Adressen und Messgrößen beziehen sich auf ReefNet, sofern nichts anderes angegeben ist.

---

[en-source]: #f9c68449a70218eb

<!-- _class: content core -->

# Der Fehler betrifft einen Pfad und eine Adressfamilie.

![width:1040px](assets/de/incident-scope.svg)

Nur von Lagoon über IPv4 ist Ocean Research nicht erreichbar. Von Lagoon über IPv6 und von Pacific über beide IP-Versionen klappt der Test. Verfolgt die IPv4-Route Richtung Lagoon.

---

[en-source]: #77ff3c775692159e

<!-- _class: content core -->

# Vergleicht beide Quellen und beide Adressfamilien.

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=probe01.bob1.lagoontransit.test</code></div>
<div class="terminal-label">Auf der Lagoon-Probe</div>
<pre><code>ping -4 -c 3 -W 1 198.51.100.10;
ping -6 -c 3 -W 1 2001:db8:100::10;</code></pre>
</div>

Mit `exit` zurück. Öffnet in WSL die Pacific-Probe und wiederholt beide Tests:

```bash
make enter NODE=probe01.bob1.pacifictransit.test;
```

---

[en-source]: #0741fdbedde73224

<!-- _class: content core -->

# Management Plane, Control Plane und Data Plane haben unterschiedliche Aufgaben.

![width:1040px](assets/de/three-planes.svg)

Über die CLI lesen wir die Konfiguration. BGP wählt eine Route. Die Data Plane leitet das Paket weiter. Die Probe prüft den gesamten Dienstpfad.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc7426.html">RFC 7426, network planes</a></div>

---

[en-source]: #03bd68e82d24eaed

<!-- _class: content core -->

# Stehen die BGP-Sessions auf ReefNet Edge 01?

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=edge01.bob1.reefnet.test</code></div>
<div class="terminal-label">Router-CLI</div>
<pre><code>show network-instance default protocols bgp neighbor</code></pre>
</div>

Prüft den Status der BGP-Peers. Sucht anschließend das Kundenpräfix auf Edge 01 und im Export Richtung Lagoon.

| Nachbar | Peer-Adresse |
|---|---|
| Ocean Research | `192.0.2.0` |
| Lagoon Transit | `192.0.2.2`, `2001:db8:0:a::` |
| ReefNet edge02 (iBGP) | `10.255.0.2` |

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4271.html">RFC 4271, BGP</a></div>


---

[en-source]: #8abc017e022ed67e

<!-- _class: content core -->

# Welche BGP-Route nutzt der Router tatsächlich?

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=edge01.bob1.reefnet.test</code></div>
<div class="terminal-label">Router-CLI</div>
<pre><code>show network-instance default protocols bgp routes ipv4 prefix 198.51.100.0/24
show network-instance default protocols bgp routes ipv6 prefix 2001:db8:100::/48
show network-instance default route-table ipv4-unicast prefix 198.51.100.0/24</code></pre>
</div>

Vergleicht das IPv4-Präfix in der BGP- und der Routingtabelle. Der aktive nächste Hop ist 192.0.2.0 über ethernet-1/1.0. Der IPv6-BGP-Eintrag dient als Kontrolle.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4271.html">RFC 4271, BGP</a></div>

---

[en-source]: #29800decb9d8371e

<!-- _class: content core -->

# Welchem Upstream wird das Kundenpräfix angekündigt?

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=edge01.bob1.reefnet.test</code></div>
<div class="terminal-label">Router-CLI: Richtung Lagoon</div>
<pre><code>show network-instance default protocols bgp neighbor 192.0.2.2 advertised-routes ipv4</code></pre>
</div>

<div class="terminal">
<div class="terminal-entry"><strong>Nach quit zurück in WSL</strong><code>make enter NODE=edge02.bob1.reefnet.test</code></div>
<div class="terminal-label">Router-CLI: Richtung Pacific</div>
<pre><code>show network-instance default protocols bgp neighbor 192.0.2.5 advertised-routes ipv4</code></pre>
</div>

Sucht `198.51.100.0/24` in beiden Ankündigungen. Erhält nur Pacific die Route, prüft den Export nach Lagoon.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4271.html">RFC 4271, BGP</a></div>

---

[en-source]: #3e003c4d86f2078a

<!-- _class: content core -->

# Wo scheitert Lagoons IPv4-Pfad und wie lässt er sich reparieren?

Von Lagoon aus ist `data.oceanresearch.test` über IPv4 nicht erreichbar. Startet in WSL:
```bash
cd ~/network-management-and-monitoring && git pull;
make operations;
make task;
```

**60 Minuten:** Schritte 1–5. Findet den Fehler, behebt ihn per CLI und testet den Dienst erneut. Notiert eure Befehle und was ihr beobachtet. Nach Schritt 5 vergleichen wir die Diagnosen.

[Übungsübersicht](https://github.com/Stinktopf/network-management-and-monitoring#exercises)

---

[en-source]: #bffe84c91c995524

<!-- _class: content research -->

# Das Kundenpräfix fehlt beim Export nach Lagoon.

| Befund im vorbereiteten Szenario | Schlussfolgerung |
|---|---|
| Lagoon IPv4 fällt aus, drei Kontrollpfade funktionieren | Der Fehler betrifft einen Pfad und eine Adressfamilie |
| BGP-Sessions stehen, Edge 01 kennt das Präfix | Nachbarschaft und Empfang funktionieren |
| Edge 01 kündigt das Präfix Lagoon nicht an | Export-Policy für den Lagoon-Peer prüfen |
| Für `lagoon-v4` gilt `BLOCK-CUSTOMER-V4` | Die Export-Policy der Gruppe filtert das Kundenpräfix |

Entfernt die Policy-Zuordnung auf Gruppenebene. Prüft danach die Route und testet den Dienst von beiden Probes.

---

[en-source]: #5239f9bd589fbaa0

<!-- _class: content core -->

# Welche Export-Policy gilt für Lagoon?

Ohne eigene Export-Policy erbt die Gruppe die Policy der BGP-Instanz. Vergleicht IPv4 und IPv6.

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=edge01.bob1.reefnet.test</code></div>
<div class="terminal-label">Router-CLI</div>
<pre><code>info from running network-instance default protocols bgp group lagoon-v4
info from running network-instance default protocols bgp group lagoon-v6
info flat from running | grep export-policy</code></pre>
</div>

```text
set / network-instance default protocols bgp export-policy [ EXPORT-BGP ]
set / network-instance default protocols bgp group lagoon-v4 export-policy [ BLOCK-CUSTOMER-V4 ]
```

Von den beiden Lagoon-Gruppen hat nur `lagoon-v4` eine eigene Export-Policy. `flat` zeigt die Pfade, `grep` filtert sie.

<div class="sources"><a href="https://documentation.nokia.com/srlinux/25-7/books/system-mgmt/cli-interface.html">SR Linux CLI guide</a></div>


---

[en-source]: #666bd878ab63a16f

<!-- _class: content core -->

# Welche Regel erfasst das Kundenpräfix?

Auf edge01, gekürzte Ausgabe:

```text
info from running network-instance default protocols bgp group lagoon-v4
    export-policy [ BLOCK-CUSTOMER-V4 ]
info from running routing-policy policy BLOCK-CUSTOMER-V4
    statement 10: prefix-set CUSTOMER-V4 → policy-result reject
    statement 20: protocol bgp → policy-result accept
info from running routing-policy prefix-set CUSTOMER-V4
    prefix 198.51.100.0/24 mask-length-range exact
```

Statement 10 trifft auf das Kundenpräfix im Prefix Set zu. Die Policy filtert es beim Export nach Lagoon.

---

[en-source]: #1a09c6bc62588064

<!-- _class: content core -->

# So erbt die BGP-Gruppe wieder die Export-Policy der Instanz.

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=edge01.bob1.reefnet.test</code></div>
<div class="terminal-label">Router-CLI</div>
<pre><code>enter candidate</code></pre>
<pre><code>delete / network-instance default protocols bgp group lagoon-v4 export-policy</code></pre>
<pre><code>diff</code></pre>
<pre><code>commit now</code></pre>
</div>

`lagoon-v4` erbt dann `EXPORT-BGP`. Weder die Policy-Definitionen noch `lagoon-v6` müssen geändert werden.

<div class="sources"><a href="https://documentation.nokia.com/srlinux/25-7/books/system-mgmt/cli-interface.html">SR Linux CLI guide</a></div>

---

[en-source]: #b51565515cbaae76

<!-- _class: content core -->

# Externe Prüfungen zeigen, ob der Dienst wieder erreichbar ist.

<div class="terminal">
<div class="terminal-entry"><strong>Nach quit zurück in WSL</strong><code>make enter NODE=probe01.bob1.lagoontransit.test</code></div>
<div class="terminal-label">Auf der Lagoon-Probe</div>
<pre><code>curl --fail --max-time 5 -4 http://198.51.100.10/;
curl --fail --max-time 5 -g -6 &#x27;http://[2001:db8:100::10]/&#x27;;</code></pre>
</div>

<div class="terminal">
<div class="terminal-entry"><strong>Nach exit zurück in WSL</strong><code>make enter NODE=probe01.bob1.pacifictransit.test</code></div>
<div class="terminal-label">Auf der Pacific-Probe beide HTTP-Prüfungen wiederholen</div>
</div>

Mit `exit` zurückkehren, dann `make test` ausführen.

<div class="sources"><a href="https://curl.se/docs/manpage.html#--fail">curl: HTTP checks</a></div>

---

[en-source]: #a5074747a019d555

<!-- _class: content core -->

# Was gehört in einen Störungsbericht?

Der **Reason for Outage (RFO)** hält die Störung für die nächste Schicht fest.

| Phase | Beispiel aus ReefNet |
|---|---|
| Auswirkung und Beleg | Von Lagoon scheitert der Zugriff über IPv4. Lagoon IPv6 und beide Tests von Pacific gelingen. |
| Diagnose | Die Export-Policy der BGP-Gruppe filtert das Präfix |
| Maßnahme | Policy-Zuordnung der Gruppe entfernen |
| Prüfung | Beide externen Probes erreichen den Dienst über IPv4 und IPv6 |
| Vorbeugung | Exporte für jeden Upstream und jede Adressfamilie prüfen |

<div class="sources"><a href="https://sre.google/sre-book/postmortem-culture/">Google SRE, Postmortem Culture</a></div>

---

[en-source]: #15757ac523083895

<!-- _class: content core -->

# ReefNet gibt auch eine Providerroute an einen anderen Provider weiter.

edge01 kündigt Lagoon Transit (`192.0.2.2`) diese Routen an:

| Präfix | AS-Pfad | Gelernt von | Übliche Export-Policy |
|---|---|---|---|
| `198.51.100.0/24` | 65000 65010 | Kunde Ocean Research | An alle weitergeben |
| `203.0.113.128/25` | 65000 65200 | Provider Pacific Transit | **Nur an Kunden** |

Während der Störung erhielt Lagoon nur die Pacific-Route. ReefNet lässt sie mit `match protocol bgp` zum Export zu. Lagoon kann Verkehr zu Pacific deshalb über ReefNet schicken.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc7908.html">Route leaks: RFC 7908</a></div>

---

[en-source]: #d4869dfd6b7239dc

<!-- _class: content core -->

# Eine Ursachenanalyse führt vom Symptom zur Vorbeugung.

Die **Root Cause Analysis (RCA)** untersucht, wie die Störung entstanden ist und erneut entstehen könnte. Geht vom Symptom im RFO rückwärts.

| Warum? | Störung in ReefNet |
|---|---|
| Dienst von Lagoon über IPv4 nicht erreichbar | `198.51.100.0/24` fehlt im Export an `192.0.2.2` |
| Export fehlt | Export-Policy `BLOCK-CUSTOMER-V4` auf `lagoon-v4` |
| Policy für die Gruppe gesetzt | Bei einer Änderung wurde sie der Gruppe zugewiesen |
| Mögliche Vorbeugung | Exporte pro Upstream und Adressfamilie prüfen |

<div class="sources"><a href="https://sre.google/sre-book/postmortem-culture/">Google SRE, Postmortem Culture</a></div>

---

[en-source]: #2355212ee756916a

<!-- _class: content core -->

# FCAPS unterscheidet fünf Aufgaben im Netzmanagement.

- **Fault:** Fehler erkennen, eingrenzen und beheben
- **Configuration:** den Sollzustand verwalten
- **Accounting:** Ressourcennutzung zuordnen
- **Performance:** Dienstqualität und Kapazität messen
- **Security:** Zugriff und Änderungen absichern

Heute: Eine Änderung der **Configuration** (Export-Policy für Lagoon) löst einen **Fault** aus (Lagoon erreicht den Webdienst über IPv4 nicht).

<div class="sources"><a href="https://www.itu.int/rec/T-REC-X.700-199209-I/en">ITU-T X.700, management framework</a></div>

---

[en-source]: #575a7f1d8b71a3f5

<!-- _class: content core -->

# Funktioniert der Dienst nach der Änderung wieder?

![width:1040px](assets/de/change-loop.svg)

Vergleicht die Policy aus `gnmic get` mit dem Soll. Prüft die Änderung mit `set --dry-run` und sendet sie mit `set`.

Lest die Policy zurück und testet HTTP von der Probe aus. Scheitert der Test, haltet den Zustand fest, nehmt die Änderung zurück und testet erneut.

<div class="sources"><a href="https://sre.google/workbook/canarying-releases/">Google SRE Workbook, Canarying Releases</a></div>


---

[en-source]: #632ffd8b890cd375

<!-- _class: content core -->

# Das Inventar führt vom Dienstpräfix zum richtigen Router.

| `GET /api/…` | Angabe für die Änderung |
|---|---|
| `dcim/devices/?name=edge01.bob1.reefnet.test` | Management-IP `172.20.20.11` auf `mgmt0` |
| `dcim/interfaces/?device=edge01.bob1.reefnet.test` | `ethernet-1/3` führt zu Lagoon |
| `ipam/asns/?asn=65100` | AS 65100 gehört zu Lagoon Transit |
| `ipam/prefixes/?prefix=198.51.100.0/24` | Dienstpräfix von Ocean Research |

Edge 01 soll das Kundenpräfix Lagoon ankündigen. Vergleicht diese Vorgabe mit dem laufenden Router.

<div class="sources"><a href="https://netboxlabs.com/docs/netbox/integrations/rest-api/">NetBox, REST API</a></div>

---

[en-source]: #49520b9ea3a89ef5

<!-- _class: content core -->

# Wie finden wir die Management-Adresse im Inventar?

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=operations01.bob1.reefnet.test</code></div>
<div class="terminal-label">Auf operations01</div>
<pre><code>AUTH=&quot;Authorization: Bearer $(cat /state/netbox-token)&quot;;
API=http://netbox.bob1.reefnet.test:8080/api;
curl -fsS -H &quot;$AUTH&quot; &quot;$API/dcim/devices/?name=edge01.bob1.reefnet.test&quot; &gt; device.json;
jq &#x27;{count, devices: [.results[] | {name, primary_ip4}]}&#x27; device.json;</code></pre>
</div>

Sucht nach dem Gerätenamen. Verwendet 172.20.20.11 nur bei genau einem Treffer. Haltet den Token geheim.

<div class="sources"><a href="https://netboxlabs.com/docs/netbox/integrations/rest-api/">NetBox, REST API</a> | <a href="https://netbox.readthedocs.io/en/stable/integrations/rest-api/">NetBox REST API</a></div>

---

[en-source]: #1bd29b401c21bc78

<!-- _class: content core -->

# Wo ist die Verbindung zu Lagoon in NetBox eingetragen?

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=operations01.bob1.reefnet.test</code></div>
<div class="terminal-label">Auf operations01</div>
<pre><code>AUTH=&quot;Authorization: Bearer $(cat /state/netbox-token)&quot;;
API=http://netbox.bob1.reefnet.test:8080/api;
curl -fsS -H &quot;$AUTH&quot; &quot;$API/circuits/circuits/?cid=BOB1-LAGOON-001&quot; &gt; circuit.json;
jq &#x27;.results[] | {cid, provider: .provider.name, status: .status.label}&#x27; circuit.json;</code></pre>
</div>

NetBox: `BOB1-LAGOON-001` ist aktiv.

Router: BGP-Session zu `192.0.2.2` steht, Export von `198.51.100.0/24` fehlt.

<div class="sources"><a href="https://netboxlabs.com/docs/netbox/integrations/rest-api/">NetBox, REST API</a> | <a href="https://netbox.readthedocs.io/en/stable/integrations/rest-api/">NetBox REST API</a></div>

---

[en-source]: #6aaed02fd97216c4

<!-- _class: content core -->

# CLI-Automatisierung liest Text, modellbasierte APIs liefern strukturierte Daten.

| Ebene | Verfahren | In ReefNet |
|---|---|---|
| CLI | Netmiko über SSH | SR Linux CLI |
| Modell | Native YANG-Modelle und OpenConfig | `srl_nokia-*` und OpenConfig |
| Protokoll | NETCONF, RESTCONF, gNMI | NETCONF 830, gNMI 57400, kein RESTCONF |

CLI-Tools werten die Textausgabe des Geräts aus. Modellbasierte Clients adressieren die Daten über Modellpfade und das jeweilige Protokoll.

<div class="sources"><a href="https://ktbyers.github.io/netmiko/">Netmiko documentation</a></div>

---

[en-source]: #dd059d643acb128b

<!-- _class: content core -->

# Netmiko automatisiert eine CLI-Sitzung über SSH.

Beispiel für einen lesenden SSH-Zugriff auf SR Linux:

```python
from netmiko import ConnectHandler

with ConnectHandler(**device) as conn:
    output = conn.send_command(
        "show network-instance default protocols bgp neighbor 192.0.2.2 advertised-routes ipv4")
    assert "198.51.100.0/24" in output
```

`device` enthält SSH-Ziel und Zugangsdaten. Die Prüfung sucht das Kundenpräfix im CLI-Text. Ihr Parser muss das tatsächliche Ausgabeformat verstehen.

<div class="sources"><a href="https://ktbyers.github.io/netmiko/">Netmiko documentation</a> | <a href="https://github.com/ktbyers/netmiko">Netmiko documentation</a></div>

---

[en-source]: #55dc222f0ea375f6

<!-- _class: content core -->

# YANG beschreibt Struktur und Typen der Managementdaten.

![width:1040px](assets/de/yang-tree.svg)

In einem YANG-Baum wählt der Schnittstellenname den Listeneintrag. Seine Blätter haben Typen: boolesch für enabled, vorzeichenlose Ganzzahl für MTU. Der Client kann ungültige Werte vorab verwerfen.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc7950.html">YANG: RFC 7950</a></div>

---

[en-source]: #95fd0e9b5bdc0820

<!-- _class: content core -->

# Wo steht die Export-Policy der BGP-Gruppe im YANG-Modell?

Aus `srl_nokia-bgp.yang` auf edge01, gekürzt:

```yang
list group {
  key "group-name";
  leaf group-name { ... }
  leaf-list export-policy {
    ordered-by user;
    max-elements 14;
    type leafref { path "/routing-policy/policy/name"; }
  }
}
```

Der Schlüssel ergibt den Pfad `group[group-name=lagoon-v4]`. `leafref` verweist auf den Namen einer vorhandenen Policy.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc7950.html">RFC 7950, YANG</a></div>

---

[en-source]: #a15b5a7265df0731

<!-- _class: content core -->

# OpenConfig definiert Modelle für mehrere Hersteller.

Sechs auf edge01 geladene OpenConfig-Modelle:

| Modell | Inhalt |
|---|---|
| `openconfig-interfaces` | Admin- und Betriebszustand, Zähler |
| `openconfig-network-instance` | VRFs, BGP, OSPF, statische Routen |
| `openconfig-routing-policy` | Präfixmengen und Routingregeln |
| `openconfig-platform` | Chassis, Linecards und Transceiver |
| `openconfig-lldp` | Nachbarerkennung |
| `openconfig-system` | Hostname, AAA, NTP, Logging |

<div class="sources"><a href="https://www.openconfig.net/projects/models/">OpenConfig, data models</a> | <a href="https://openconfig.net/projects/models/">OpenConfig models</a></div>

---

[en-source]: #26f27922a0186208

<!-- _class: content core -->

# Ein geladenes Modell kann weniger Daten liefern als das native Modell.

gNMI-Abfragen auf edge01:

| Daten | Natives SR Linux | OpenConfig |
|---|---|---|
| Zustand von ethernet-1/3 | `…/oper-state`: `up` | `…/state/oper-status`: `UP` |
| BGP-Gruppe lagoon-v4 | Vollständige Konfiguration | Leer |

Nativer Pfad: `/interface[name=ethernet-1/3]/oper-state`

OpenConfig-Pfad: `/interfaces/interface[name=ethernet-1/3]/state/oper-status`

<div class="sources"><a href="https://www.openconfig.net/projects/models/">OpenConfig, data models</a> | <a href="https://openconfig.net/projects/models/">OpenConfig models</a></div>

---

[en-source]: #873e094733f1e3e0

<!-- _class: content core -->

# NETCONF und RESTCONF verwalten Konfigurationen.

| | NETCONF | RESTCONF |
|---|---|---|
| Standard | RFC 6241 (2011) | RFC 8040 (2017) |
| Transport | SSH, Port 830 | HTTPS |
| Kodierung | XML | JSON oder XML |
| Operationen | `get-config`, `edit-config`,<br>`lock`, `commit` | `GET`, `POST`, `PUT`, `PATCH`, `DELETE` |
| Datenspeicher | running, optional candidate/startup | Konfigurationsressource, Änderungen sofort wirksam |
| ReefNet | Aktiviert | Nicht verfügbar |

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc8040.html">RFC 8040, RESTCONF</a> | <a href="https://www.rfc-editor.org/rfc/rfc6241.html">NETCONF: RFC 6241</a></div>

---

[en-source]: #32dd4b13bf3796c9

<!-- _class: content core -->

# Erst der Commit aktiviert die neue Policy.

```xml
<edit-config xmlns="urn:ietf:params:xml:ns:netconf:base:1.0"
             xmlns:nc="urn:ietf:params:xml:ns:netconf:base:1.0">
  <target><candidate/></target>
  <config>
    <network-instance xmlns="urn:nokia.com:srlinux:net-inst:network-instance">
      <name>default</name>
      <protocols><bgp xmlns="urn:nokia.com:srlinux:bgp:bgp"><group>
        <group-name>lagoon-v4</group-name>
        <export-policy nc:operation="delete">BLOCK-CUSTOMER-V4</export-policy>
      </group></bgp></protocols></network-instance>
  </config>
</edit-config>
```

Sperrt den Candidate, sendet die Änderung und prüft die Antworten. Gebt nach dem Commit die Sperre frei und testet den Dienst.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc6241.html">NETCONF: RFC 6241</a></div>


---

[en-source]: #843eacbb1e8a8b05

<!-- _class: content core -->

# Ein Confirmed Commit braucht rechtzeitig eine Bestätigung.

![width:1040px](assets/de/confirmed-commit-branches.svg)

Unterstützt das Gerät Confirmed Commit, läuft nach der Änderung eine Frist. Prüft den Dienst vor dem Bestätigen. Bleibt die Bestätigung aus, nimmt das Gerät die Änderung zurück. Testet diesen Rückweg vor der Wartung.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc6241.html">RFC 6241, NETCONF</a> | <a href="https://www.rfc-editor.org/rfc/rfc6241.html#section-8.4">Confirmed commit: RFC 6241</a></div>

---

[en-source]: #f9d4c9a094294f83

<!-- _class: content core -->

# Welche vier RPCs bietet gNMI?

![width:1040px](assets/de/gnmi-operations.svg)

Ein Remote Procedure Call (RPC) ruft eine Geräteoperation auf. ReefNet liest mit Get, ändert mit Set und abonniert Telemetrie mit Subscribe. Capabilities nennt die unterstützten Modelle.

<div class="sources"><a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">gNMI specification</a></div>

---

[en-source]: #c42869bf399c7606

<!-- _class: content core -->

# Ein Schlüssel identifiziert den Konfigurationseintrag.

Der Reparaturpfad auf edge01:

```text
/network-instance[name=default]/protocols/bgp/group[group-name=lagoon-v4]/export-policy
```

- `[name=default]` wählt eine Netzinstanz.
- `[group-name=lagoon-v4]` wählt die BGP-Gruppe über ihren YANG-Schlüssel.
- `export-policy` ist die Leaf-List, die wir lesen oder löschen.
- Das **Ziel** `edge01.bob1.reefnet.test:57400` legt den Router fest.

<div class="sources"><a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">OpenConfig, gNMI specification</a></div>

---

[en-source]: #3b02d7ddc2d6dbe3

<!-- _class: content core -->

# Eine gNMI-Set-Transaktion gilt für genau ein Gerät.

| Beobachtung des Clients | Bedeutung |
|---|---|
| Erfolg | Alle angeforderten Änderungen werden übernommen |
| Transaktion abgelehnt | Keine der Änderungen bleibt aktiv |
| Keine Antwort vor dem Timeout | Die Änderung könnte bereits aktiv sein |

Lest den Zustand nach einem Timeout zurück. Auf SR Linux wirkt Set sofort, ein gesonderter Commit entfällt.

<div class="sources"><a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">OpenConfig, gNMI specification</a> | <a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md#34-set">gNMI Set specification</a></div>

---

[en-source]: #c58ac28c5c66d6c6

<!-- _class: content core -->

# Ein veralteter Schreibzugriff kann eine neuere Änderung überschreiben.

![width:1040px](assets/de/lost-update-sequence.svg)

Beide Clients lesen Version 7. B schreibt Version 8. Client A setzt Version 7 voraus. Der Server lehnt die Änderung ab. Versionsprüfung und Schreiben müssen atomar erfolgen.

<div class="sources"><a href="https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/">AWS Builders Library, safe retries</a></div>

---

[en-source]: #4b6ea1208dc681b4

<!-- _class: content core -->

# Welche Zugriffe eine Sperre schützt, hängt von der Schnittstelle ab.

| Schnittstelle | Schutz | Test auf edge01 |
|---|---|---|
| CLI | `enter candidate exclusive` | Zweite CLI-Sitzung abgewiesen |
| NETCONF | `lock` → lesen → `edit-config`<br>→ `commit` → `unlock` | Zweite Sperre: `lock-denied` |
| gNMI Set | Kein standardisierter Lock-RPC | Set war trotz NETCONF-Sperre möglich |

Koordiniert die Schreibzugriffe pro Router und lest den Zustand nach jeder Änderung zurück.

<div class="sources"><a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">OpenConfig, gNMI specification</a> | <a href="https://www.rfc-editor.org/rfc/rfc6241.html">RFC 6241, NETCONF</a></div>

---

[en-source]: #264f7a2a6fb7ace0

<!-- _class: content core -->

# Ein Wartungsplan legt Schritte, Prüfungen und Zuständigkeiten fest.

![width:1040px](assets/de/maintenance-gates.svg)

Eine Method of Procedure (MOP) benennt Schritte, Prüfungen und Rückbauverantwortliche. Testet zuerst einen Router. Vor dem nächsten Schritt: Dienst prüfen, Abbruchbedingung und Rückweg kennen.

<div class="sources"><a href="https://sre.google/workbook/canarying-releases/">Google SRE Workbook, Canarying Releases</a></div>

---

[en-source]: #8496300a382789d6

<!-- _class: content core -->

# Funktioniert Lagoon wieder? Was ist mit Pacific?

| Prüfung | Erwartung |
|---|---|
| Lagoon: `198.51.100.0/24` | Export wiederhergestellt |
| Lagoon: `2001:db8:100::/48` | Weiterhin exportiert |
| Pacific über IPv4 und IPv6 | Beide Kontrolltests gelingen weiterhin |
| Beide Probes und beide Adressfamilien | Dienst antwortet |

---

[en-source]: #4a8a9cd8e315c3e5

<!-- _class: content core -->

# Könnt ihr denselben Fehler per gNMI beheben?

Findet ReefNet Edge 01 in NetBox. Lest seine Konfiguration und erklärt die nötige Änderung.

In WSL:
```bash
make fault-routing;
make task STEP=6;
```
Lab gestoppt? `make operations` startet es mit dem vorbereiteten Fehler.

**60 Minuten:** Schritte 6–8. Repariert per gNMI und prüft den Dienst von beiden Probes. `make hint` liefert die Diagnosebefehle.

[Übungsübersicht](https://github.com/Stinktopf/network-management-and-monitoring#exercises)

<div class="sources"><a href="https://gnmic.openconfig.net/">gNMIc documentation</a></div>

---

[en-source]: #d34fc30fdb38ae02

<!-- _class: content core -->

# Der gNMI-Aufruf entfernt die Policy-Zuordnung der Gruppe.

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=operations01.bob1.reefnet.test</code></div>
<div class="terminal-label">Auf operations01, nachdem <code>get</code> bestätigt wurde <code>BLOCK-CUSTOMER-V4</code></div>
<pre><code>export GNMIC_ADDRESS=edge01.bob1.reefnet.test:57400;
export GNMIC_USERNAME=admin GNMIC_PASSWORD=&#x27;NokiaSrl1!&#x27;;
export GNMIC_SKIP_VERIFY=true GNMIC_ENCODING=json_ietf GNMIC_TIMEOUT=10s;
GROUP=&#x27;/network-instance[name=default]/protocols/bgp/group[group-name=lagoon-v4]&#x27;;
gnmic set --delete &quot;$GROUP/export-policy&quot;;</code></pre>
</div>

Lest die Gruppe erneut. Prüft Lagoons Route und HTTP von beiden Probes.

<div class="sources"><a href="https://gnmic.openconfig.net/cmd/set/">gNMIc Set documentation</a></div>

---

[en-source]: #5c4f725abe5a2a46

<!-- _class: content core -->

# Ein gestufter Rollout begrenzt die Auswirkung eines Fehlers.

![width:1000px](assets/de/fleet-progress.svg)

Prüft den Istzustand. Ändert einen repräsentativen Router (**Canary**). Erst nach dem Diensttest folgen weitere Geräte. Legt fest, wann ihr abbrecht und wie der Rollback abläuft.

<div class="sources"><a href="https://sre.google/workbook/canarying-releases/">Google SRE Workbook, Canarying Releases</a></div>

---

[en-source]: #abfb652a4756d8b0

<!-- _class: content core -->

# Telemetrie braucht Leserechte. Änderungen brauchen begrenzte Schreibrechte.

| Identität | Lesen | Schreiben |
|---|---|---|
| Collector | Benötigte Zustandsdaten | Nein |
| Änderungsdienst | Vorabprüfung und Verifikation | Freigegebener Umfang |
| Prüfer | Anhaltspunkt | Nein |

Im Lab hat `gnmic` als `admin` volle Schreibrechte. Ein Collector braucht diese Rechte nicht.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc8341.html">RFC 8341, access control</a></div>

---

[en-source]: #184ecb9ba78d3f77

<!-- _class: content core -->

# Was passiert, wenn wir dieselbe Änderung zweimal ausführen?

**Idempotenz** für eine feste Operation F und einen Zustand s:

$$F(F(s))=F(s)$$

Auch nach einem zweiten Delete hat `lagoon-v4` keine eigene Export-Policy.

<div class="sources"><a href="https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/">AWS Builders Library, safe retries</a></div>

---

[en-source]: #21d7762ce4e235b4

<!-- _class: content core -->

# Bei welchem Router müsst ihr vor einem erneuten Versuch den Zustand lesen?

![width:1040px](assets/de/fleet-timeout.svg)

Unterscheidet bestätigte Ergebnisse von fehlenden Antworten. Was könnte bei einer Wiederholung der gesamten Serie passieren?

<div class="sources"><a href="https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/">AWS Builders Library, safe retries</a></div>

---

[en-source]: #6bfaa2fb4315d141

<!-- _class: content research -->

# Lest den Zustand von r3 vor dem nächsten Versuch.

| Router | Nächste Maßnahme |
|---|---|
| r1, r2 | Geprüfte Konfiguration beibehalten. |
| r3 | Zustand lesen und Dienst prüfen. Nur die fehlende Änderung wiederholen. |
| r4, r5 | Rollout anhalten, bis r3 geprüft ist. |

Nach dem Timeout kann der Schreibzugriff gescheitert oder nur seine Antwort verloren gegangen sein.

<div class="sources"><a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">gNMI specification, Set transactions</a>. Rechenbeispiel zum Rollout.</div>

---

[en-source]: #52f8e3210bfd25a3

<!-- _class: content core -->

# Sollkonfiguration und Backup haben verschiedene Zwecke.

„Stellt den Stand von letztem Dienstag wieder her“ ist zu ungenau.

| Referenzkonfiguration | Backup |
|---|---|
| Freigegebener Sollzustand | Gesicherter Gerätezustand |

Speichert Gerätekennung, Zeitpunkt, Version und Prüfsumme außerhalb des Geräts.

<div class="sources"><a href="https://opengitops.dev/">OpenGitOps principles</a></div>

---

[en-source]: #7030945878e9bd33

<!-- _class: content core -->

# Ein Audit-Trail hält fest, wer was geändert und geprüft hat.

```json
{
  "actor": "course-automation",
  "target": "edge01.bob1.reefnet.test",
  "change_id": "CHG-017",
  "deleted_override": "BLOCK-CUSTOMER-V4",
  "inherited_policy": "EXPORT-BGP",
  "lagoon_ipv4_probe_passed": true
}
```

Haltet Änderungs-ID, Akteur, Ziel und Vorher-Nachher-Zustand fest. Der Prüfbefund zeigt der nächsten Schicht, was tatsächlich funktioniert hat.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc8341.html">RFC 8341, access control</a></div>

---

[en-source]: #923b4684ebeafd74

<!-- _class: content core -->

# GitOps gleicht den Router mit der freigegebenen Konfiguration ab.

![width:1040px](assets/de/git-reconcile.svg)

Ein imperatives Skript sendet eine Änderung einmal. Der GitOps-Controller vergleicht den Router fortlaufend mit Git und kann manuelle Änderungen zurücknehmen. Eine Probe prüft die Wirkung auf den Dienst.

<div class="sources"><a href="https://opengitops.dev/">OpenGitOps principles</a></div>

---

[en-source]: #9bd918f945cd5c83

<!-- _class: content core -->

# Warum fiel beim Backbone-Ausfall von Facebook auch DNS aus?

**Facebook, 4. Oktober 2021**

![height:230px](assets/de/facebook-dns-dependencies.svg)

Eine fehlerhafte Prüfung ließ einen Wartungsbefehl das Backbone trennen. Die DNS-Standorte zogen ihre Routen zurück. Techniker stellten vor Ort den Zugang wieder her und fuhren die Dienste schrittweise hoch.

<div class="sources"><a href="https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/">Meta outage report (2021)</a> | <a href="https://www.rfc-editor.org/rfc/rfc1958.html#section-3.11">RFC 1958 §3.11</a> | <a href="https://blog.cloudflare.com/october-2021-facebook-outage/">Observed impact</a></div>


---

[en-source]: #966cdd4f673a7fe0

<!-- _class: content core -->

# Wie kommen wir bei einem Netzausfall noch auf den Router?

![width:950px](assets/de/oob-console-path.svg)

**In-Band-Management** nutzt das Produktionsnetz. **Out-of-Band-Management** bietet einen separaten Geräte- oder Konsolenzugang. Prüft gemeinsame Abhängigkeiten bei Strom, Glasfaser, DNS und Anmeldung. Testet den Zugang bei gestörtem Produktionspfad.

<div class="sources"><a href="https://sre.google/sre-book/managing-incidents/">Google SRE, Managing Incidents</a></div>

---

[en-source]: #a00a27a8765df0a7

<!-- _class: content core -->

# Wie gelingt die Anmeldung beim Backbone-Ausfall?

![width:1040px](assets/de/console-dependencies.svg)

Die Konsole ist erreichbar, der zentrale Anmeldeserver liegt jenseits des ausgefallenen Backbones. Wie meldet sich der Bereitschaftsdienst an?

<div class="sources"><a href="https://sre.google/sre-book/managing-incidents/">Google SRE, Managing Incidents</a></div>

---

[en-source]: #5ef095dd8c0b0dc6

<!-- _class: content core -->

# Der Notzugang muss ohne die ausgefallenen Dienste funktionieren.

| Abhängigkeit | Vorbereitung |
|---|---|
| Transit | Anschluss und Providerkontakt |
| Konsole | Server, Port und serielle Einstellungen |
| Anmeldung | Getestete Notfallzugangsdaten |
| DNS und Zugangsdaten | Auch während der Störung erreichbar |
| Stromversorgung | Ersatzversorgung entlang des Wiederherstellungspfads |

Testet das lokale Notfallkonto bei ausgefallener zentraler Anmeldung. Es muss sowohl die Anmeldung als auch die Reparatur erlauben.

<div class="sources"><a href="https://sre.google/sre-book/managing-incidents/">Google SRE, Managing Incidents</a></div>

---

[en-source]: #ee34711da4f96fcb

<!-- _class: content core -->

# Wann brauchen wir Hilfe und von wem?


| Stufe | Ansprechstelle | Wann eskalieren? |
|---|---|---|
| 1 | NOC der aktuellen Schicht | Alarm oder Kundenmeldung |
| 2 | Netzwerktechniker in Bereitschaft | Nach 15 Minuten noch keine Diagnose |
| 3 | Herstellersupport | Verdacht auf Software- oder Hardwarefehler |
| Provider | NOC von Lagoon Transit | Störung auf Anschluss `BOB1-LAGOON-001` |
| Management | Diensthabende Leitung | SLA-Verletzung wahrscheinlich |

<div class="sources"><a href="https://sre.google/sre-book/managing-incidents/">Google SRE, Managing Incidents</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #ddcb3a304381c1a2

<!-- _class: content core -->

# Remote Hands brauchen einen präzisen Auftrag und eine Rückmeldung.

Scheitert die Fernwartung, übernehmen Mitarbeiter vor Ort die physischen Handgriffe.

```text
Standort:    BOB1, Rack BOB1-R01
Gerät:       edge01.bob1.reefnet.test, ethernet-1/3
Auftrag:     Beschriftung prüfen, LEDs fotografieren
Umfang:      Sichtprüfung, nichts trennen
Rückmeldung: Uhrzeit, Fotos, abweichende Beschriftung
```

Für den Herstellersupport ergänzt ihr Version, Symptome und Logs.

<div class="sources"><a href="https://sre.google/sre-book/managing-incidents/">Google SRE, Managing Incidents</a> | <a href="https://docs.equinix.com/smart-hands/">Equinix Smart Hands</a></div>

---

[en-source]: #9f6ef1db1fb5c408

<!-- _class: content core -->

# Eine Wartung trennte mehrere redundante Pfade.

**Google Cloud, 1. September 2026, us-central1**

![height:200px](assets/de/shared-maintenance.svg)

Inkompatible Transceiver und fehlende Einzelprüfungen legten alle betroffenen Pfade binnen 13 Minuten still. Teile von us-central1-b und us-central1-f verloren die Anbindung. Die Techniker leiteten Verkehr um, bauten die ursprünglichen Module ein und prüften jeden Link.

<div class="sources"><a href="https://status.cloud.google.com/incidents/J5ia5t9p3g9Q5Wi7r8Ev">Google Cloud report (Sep 2026)</a></div>

---

[en-source]: #dd8032ee41d1b77c

<!-- _class: content core -->

# Kabelschäden können die Laufzeit unterhalb von IP verändern.

**Kabelschäden in der Ostsee, 17.–18. November 2024**

![height:200px](assets/de/hidden-underlay.svg)

Von 2.141 Probe-Paaren zwischen Deutschland und Finnland behielten 21,5 % denselben IP-Pfad. Bei 5,2 % dieser Teilgruppe stieg die Laufzeit um mindestens 3 ms. Der Paketverlust stieg nicht. Ein geänderter Pfad unterhalb von IP könnte die Verzögerung erklären.

<div class="sources"><a href="https://labs.ripe.net/author/emileaben/a-deep-dive-into-the-baltic-sea-cable-cuts/">RIPE Labs: Baltic Sea (2024)</a></div>

---

[en-source]: #f0f36762ce89b5a3

<!-- _class: day core -->
<!-- footer: "AI5049, Hochschule Fulda | Mi. 14. Okt. | Tag 3: Monitoring und Observability" -->

## <span>Tag 3</span> <span>Mi. 14. Okt.</span>

# Monitoring <span class="nowrap">und Observability</span>

<img class="day-art" src="assets/course-cover.svg" alt="">

---

[en-source]: #a2469c7a67bdfb11

<!-- _class: content core -->

# Wie erkennen wir, dass der Dienst von einem Netz aus nicht erreichbar ist?

Am Anfang steht die Frage aus Kundensicht: Lädt die Seite, bevor die Anfrage in einen Timeout läuft?

1. Vergleicht HTTP von Lagoon und Pacific über IPv4 und IPv6.
2. Prüft Routingzustand und verworfene Pakete auf dem betroffenen Pfad.
3. Schätzt anhand einer Beispielregel ab, wie lange ein Ausfall dauern muss, damit der Alarm auslöst.

Die Werte stammen aus ReefNet, sofern nichts anderes angegeben ist.

---

[en-source]: #83da34aa5aba85ec

<!-- _class: content core -->

# Welche Signale braucht unser Monitoring?

| Ansatz | Einsatzbereich | Signale |
|---|---|---|
| Four Golden Signals | Dienst aus Nutzersicht | Latenz, Verkehr, Fehler, Sättigung |
| USE | Einzelner Link, CPU oder Warteschlange | Auslastung, Sättigung, Fehler |
| RED | Dienst aus Sicht der Aufrufenden | Rate, Fehler, Dauer |

In ReefNet hilft USE beim Blick auf einen stark belasteten Link. RED zeigt, wie oft DNS- und HTTP-Anfragen erfolgreich sind und wie lange sie dauern.

<div class="sources"><a href="https://sre.google/sre-book/monitoring-distributed-systems/">SRE book: monitoring</a> | <a href="https://grafana.com/blog/2018/08/02/the-red-method-how-to-instrument-your-services/">RED method</a> | <a href="https://www.brendangregg.com/usemethod.html">USE method</a></div>

---

[en-source]: #52195113c112195b

<!-- _class: content core -->

# Welche Messung beantwortet welche Frage?

| Signal | Frage | Beispiel |
|---|---|---|
| Metrik | Wie viel oder wie schnell? | SNMP, gNMI |
| Ereignis oder Log | Was hat sich geändert? | Syslog, SNMP-Trap |
| Flow oder Paketstichprobe | Welcher Verkehr? | NetFlow, IPFIX, sFlow |
| Paketmitschnitt | Was wurde übertragen? | Portspiegelung, tcpdump |
| Aktive Probe | Gelingt dieser Austausch? | ICMP, TCP, HTTP, DNS |

Eine aktive Probe sendet Testverkehr. Passive Messung beobachtet vorhandenen Verkehr. Ohne HTTP-Anfrage liefert ein ruhiger Link auch keine HTTP-Stichprobe.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc7799.html">RFC 7799, active and passive measurement</a> | <a href="https://sre.google/sre-book/monitoring-distributed-systems/">Google SRE, Monitoring Distributed Systems</a></div>

---

[en-source]: #13040eab2d417784

<!-- _class: content core -->

# Anforderungen an das Monitoring müssen messbar sein.


Der Dienst von Ocean Research aus Sicht von Lagoon:

| Anforderung | Begründung |
|---|---|
| Ausfälle ab **5 s** erkennen | Kurze Link- und BGP-Störungen treffen den Kunden |
| Höchstens **20 HTTP-Anfragen/s** | Der Test selbst darf den Dienst nicht überlasten |
| Veraltete Daten binnen **10 s als unbekannt** markieren | Ein stummer Collector darf nicht als gesund erscheinen |

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #3f3c67106e4990dc

<!-- _class: content core -->

# Die gemessene Laufzeit hängt von Endpunkten und Rückweg ab.

![width:1000px](assets/de/traceroute-rtt.svg)

Die Round-Trip Time (RTT) umfasst beide Wege und die Verarbeitung am Endpunkt. Traceroute-Antworten können andere Wege oder Prioritäten haben. Ein langsamer Zwischenhop belegt keine langsame Weiterleitung.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc2681.html">RFC 2681, round-trip delay</a> | <a href="https://paris-traceroute.net/">Paris Traceroute paper</a></div>

---

[en-source]: #2f2fcf2077e21d8e

<!-- _class: content core -->

# Was belegt eine grüne Probe?

| Prüfung | Bedeutung eines Erfolgs |
|---|---|
| ICMP Echo | Der adressierte Host hat auf einen Ping geantwortet. |
| TCP Connect | Ein Listener hat den Handshake abgeschlossen. |
| DNS-Abfrage | Der DNS-Server von Ocean Research hat die erwartete Adresse geliefert. |
| HTTP-Anfrage | Der Webserver von Ocean Research hat mit 2xx geantwortet. |
| Traceroute | Die antwortenden Hops zeigen einen Teil des Pfads. |

Die Probes prüfen ICMP, DNS und HTTP. HTTP nutzt eine feste IP und kann bei DNS-Ausfall funktionieren. TCP Connect und Traceroute sind separate Diagnosen.

<div class="sources"><a href="https://sre.google/sre-book/monitoring-distributed-systems/">Google SRE, Monitoring Distributed Systems</a></div>

---

[en-source]: #953c36ef499ed428

<!-- _class: content core -->

# Wann zählt die Probe einen Ping als Erfolg?

```text
Quelle:        probe01.bob1.lagoontransit.test
Ziel:          198.51.100.10
Adressfamilie: IPv4
Protokoll:     ICMP Echo
Wartezeit:     1 s
Erfolg:        ping erhält eine Echo-Antwort
```

---

[en-source]: #09edabe1482c17f8

<!-- _class: content core -->

# Prüffrequenz und Timeouts bestimmen den Messaufwand.

**2 Quellen × 2 IP-Familien × 3 Prüftypen = 12 Prüfungen pro Runde**

Jede Probe startet sechs Prüfungen parallel. Nach der letzten Antwort wartet sie eine Sekunde.

| Verlauf einer Runde | Auswirkung |
|---|---|
| Alle Antworten kommen schnell | Zusammen etwa vier HTTP-Anfragen/s |
| Eine Prüfung läuft nach 1 s in den Timeout | Die Runde dieser Probe dauert etwa 2 s plus Overhead |

Prüft anhand der Zeitstempel, ob die Ergebnisse höchstens 10 s alt sind.

---

[en-source]: #99ce545eac331f1f

<!-- _class: content core -->

# SNMP unterscheidet Abfragen und Ereignismeldungen.

| Richtung | Nachrichten | Port |
|---|---|---|
| Manager an Agent | Get, GetNext, GetBulk, Set | UDP 161 |
| Agent an Manager | Trap, Inform | UDP 162 |

Beim Simple Network Management Protocol (SNMP) liest GetBulk mehrere Objekte zugleich. Traps bleiben unbestätigt. Informs erlauben Bestätigung und Wiederholung. SNMPv2c sendet den Community-String im Klartext. SNMPv3 unterstützt Authentifizierung und Verschlüsselung.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc3411.html">SNMP: RFC 3411</a> | <a href="https://www.rfc-editor.org/rfc/rfc3416.html">Operations: RFC 3416</a> | <a href="https://www.youtube.com/watch?v=nndJXD1mYoM">Teltonika: SNMP agents and managers</a></div>

---

[en-source]: #f0ee77ae4495b6bb

<!-- _class: content core -->

# Eine OID identifiziert ein Objekt in der MIB.

Die **Management Information Base (MIB)** definiert verwaltete Objekte. Jedes hat einen numerischen **Object Identifier (OID)**. `1.3.6.1.2.1` = iso.org.dod.internet.mgmt.mib-2

| Objekt in der IF-MIB | OID | Wert |
|---|---|---|
| `ifName` | `1.3.6.1.2.1.31.1.1.1.1` | `ethernet-1/3` |
| `ifOperStatus` | `1.3.6.1.2.1.2.2.1.8` | `up(1)`, `down(2)` |
| `ifInOctets` | `1.3.6.1.2.1.2.2.1.10` | Counter32: Überlauf nach 3,4 s bei 10 Gbit/s |
| `ifHCInOctets` | `1.3.6.1.2.1.31.1.1.1.6` | Counter64 |

Die letzte Zahl wählt die Zeile: `ifHCInOctets.3` gehört zur Schnittstelle mit `ifIndex` 3.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc2863.html">IF-MIB: RFC 2863</a></div>

---

[en-source]: #0e2a43dbc0a49c5a

<!-- _class: content core -->

# GetNext liest Schnittstellennamen nacheinander.

**GetNext** liefert die nächste erreichbare OID. Wiederholte Anfragen durchlaufen die Schnittstellennamen.

| Anfrage | Antwort im Beispiel |
|---|---|
| GetNext `ifName` | `ifName.1` = `ethernet-1/1` |
| GetNext `ifName.1` | `ifName.2` = `ethernet-1/2` |
| GetNext `ifName.2` | `ifName.3` = `ethernet-1/3` |
| GetNext `ifName.3` | `ifInMulticastPkts.1`, außerhalb von `ifName` |

Beendet den Durchlauf, wenn die Antwort die Spalte `ifName` verlässt.

<div class="sources">Quellen: <a href="https://www.rfc-editor.org/rfc/rfc3416.html#section-4.2.2">RFC 3416, §§4.2.2–4.2.3</a>, <a href="https://www.rfc-editor.org/rfc/rfc2863.html">RFC 2863, IF-MIB</a>. Schnittstellentabelle als Beispiel.</div>

---

[en-source]: #6c791dde308536b1

<!-- _class: content core -->

# Wie beobachtet euer Managementsystem ein Netz?

Je ein System pro Kleingruppe:

**OpenNMS, Zabbix, LibreNMS, Icinga, Checkmk, PRTG, Nagios Core**

Wählt eine Schnittstelle. Verfolgt in der Dokumentation ihren Zustand bis zur Grafik und zum Alarm. Nennt einen Ausfall, den das System übersehen könnte.

**20 Minuten** Recherche, danach **3 Minuten** Vorstellung.

---

[en-source]: #55842fade4e0f90a

<!-- _class: content research -->

# Wie kommt der Messwert vom Gerät ins Managementsystem?

| Funktion in LibreNMS | Was ihr erklärt |
|---|---|
| Geräteerkennung und SNMP-Abfrage | Wie erkennt das System Geräte und liest ihre Zähler aus? |
| Graphen und Alarmregeln | Wie wird aus der Messung eine Anzeige oder Meldung? |
| Zugangsdaten und Netzverbindung | Was muss für die Erfassung funktionieren? |
| Kurzer Ausfall bleibt unbemerkt | Welche Ereignisse fallen zwischen zwei Abfragen? |

Verfolgt eine Schnittstelle vom Gerät bis zum Graphen und Alarm. Kennzeichnet eigene Tests und Angaben aus der Dokumentation.

<div class="sources"><a href="https://docs.librenms.org/">LibreNMS documentation</a>, <a href="https://www.rfc-editor.org/rfc/rfc3416.html">RFC 3416, SNMP operations</a>.</div>

---

[en-source]: #3b4c122157c403d7

<!-- _class: content core -->

# Syslog kodiert Herkunft und Schwere eines Ereignisses.


RFC-5424-Format am Beispiel einer gekürzten Link-Störungsmeldung:

```text
<180>1 2026-10-14T10:02:11Z edge01 sr_ospf_mgr - - - … moved to state DOWN
```

| | Aus dem Wert 180 | Bedeutung |
|---|---|---|
| Facility | Ganzzahliger Anteil von 180 / 8: **22** | local6, anwendungsspezifische Facility |
| Schweregrad | Rest **4** | warning |

Stufen: 0 emerg, 1 alert, 2 crit, 3 err, **4 warning**, 5 notice, 6 info, 7 debug

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc5424.html">Syslog: RFC 5424</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #6f2fd678f142bc40

<!-- _class: content core -->

# Routerlogs unterscheiden mehrere Ereignistypen.

| Typ | Beispiel |
|---|---|
| System | Prozessneustart, Hardwarealarm |
| Konfiguration | Commit durch `admin` |
| Sicherheit / AAA | Anmeldung, fehlgeschlagene Authentifizierung |
| Protokoll | BGP- oder OSPF-Nachbar ausgefallen |
| Debug | Paketdetails, standardmäßig deaktiviert |

BOB1: SR Linux → **UDP** 1514 → Alloy → Loki → Grafana. Geht das Datagramm vor Alloy verloren, erreicht das Ereignis über diesen Weg auch Loki nicht.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc5426.html">RFC 5426, Syslog over UDP</a> | <a href="https://www.rfc-editor.org/rfc/rfc5424.html">RFC 5424, Syslog</a></div>

---

[en-source]: #bd1bc10326e7dc84

<!-- _class: content core -->

# Ein IPFIX-Template beschreibt die Felder eines Flow-Datensatzes.

| Feld | Was der Collector erfährt |
|---|---|
| Flow-Schlüssel | Adressen, Ports und Protokoll identifizieren den Austausch |
| Zähler | Anzahl Pakete und Byte |
| Uhrzeit | Zeitstempel des ersten und letzten Pakets |
| Kontext | Eingangsschnittstelle und AS-Nummern |

IP Flow Information Export (IPFIX) beschreibt die Felder per Template. Ein Inactive Timeout schließt ruhende Flows, ein Active Timeout meldet laufende. Beides verzögert den Bericht. BOB1 hat keinen IPFIX-Exporter.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc7011.html">IPFIX: RFC 7011</a></div>

---

[en-source]: #2befb0ea0e989400

<!-- _class: content core -->

# Was kommt beim Flow-Collector an?

| Protokoll | Datenformat | Erfassung |
|---|---|---|
| NetFlow v5 (Cisco) | Feste Felder, nur IPv4 | Flow-Cache |
| NetFlow v9 (Cisco, RFC 3954) | Templates, IPv6 und MPLS | Flow-Cache |
| IPFIX (IETF, RFC 7011) | Templates auf Basis von v9 | Exporter legt Felder fest |
| sFlow (InMon, RFC 3176) | Paketstichproben und Zähler | Kein Cache pro Flow |

IPFIX kann einen ganzen Flow zusammenfassen. sFlow liefert ausgewählte Paketheader und regelmäßig Zählerstände.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc3176.html">sFlow: RFC 3176</a> | <a href="https://www.rfc-editor.org/rfc/rfc7011.html">IPFIX: RFC 7011</a> | <a href="https://www.rfc-editor.org/rfc/rfc3954.html">NetFlow v9: RFC 3954</a></div>


---

[en-source]: #63a59f6bd927a1a1

<!-- _class: content core -->

# Wie genau kann sFlow die Paketanzahl schätzen?


sFlow erfasst im Mittel eines von N Paketen. Bei annähernd Poisson-verteilten Zählwerten beträgt die relative Fehlerspanne bei 95 % etwa 196 / √c %.

| Beobachtete Stichproben c | Relative Fehlerspanne bei ca. 95 % |
|---:|---:|
| 100 | ±19,6 % |
| 1.000 | ±6,2 % |
| 10.000 | ±2,0 % |

Die Tabelle gilt für Paketanzahlen. Datenmengen und Laufzeiten brauchen eine eigene Abschätzung.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc3176.html">RFC 3176, sFlow</a> | <a href="https://www.rfc-editor.org/rfc/rfc3176">RFC 3176: random packet sampling</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #c664aa42cfe0791c

<!-- _class: content core -->

# Wie liefern SNMP und gNMI ihre Messwerte?

| | SNMP | gNMI |
|---|---|---|
| Datenmodell | MIB, numerische OIDs | YANG, benannte Pfade |
| Schnittstelle | `ifIndex`, nach Neustart ggf. neu | Schnittstellenname |
| Übermittlung | Abfragen und Benachrichtigungen | Get und Subscribe |
| Ereignisse | Trap, Inform | ON_CHANGE-Subscription |
| Ursprung | IETF, 1988 | OpenConfig, federführend Google |
| BOB1 | Nicht eingerichtet | gNMIc, alle 1–2 s |

SNMP-Polling und Streaming-Telemetrie können parallel laufen.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc3416.html">RFC 3416, SNMP operations</a> | <a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">gNMI specification</a></div>

---

[en-source]: #36b5a2ee1a0019ff

<!-- _class: content core -->

# Was wissen wir nach einer Unterbrechung der Telemetrie?

![width:1000px](assets/de/gnmi-reconnect-gap.svg)

Nach der Verbindungspause sehen wir den aktuellen Zustand. Welche Änderungen dazwischen lagen, bleibt offen. Jedes Update nennt Gerät, Pfad, Zeit und Änderung. ReefNet erfasst Ports jede Sekunde, BGP und OSPF alle zwei Sekunden.

<div class="sources"><a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">OpenConfig, gNMI specification</a></div>


---

[en-source]: #316d87e13d7dcd40

<!-- _class: content core -->

# Wann liefert eine gNMI-Subscription Updates?

![width:1040px](assets/de/gnmi-subscription-modes.svg)

Für Verkehrsraten liest STREAM mit SAMPLE regelmäßig den Bytezähler. Für kurze Linkwechsel eignet sich ON_CHANGE, sofern der Router es unterstützt.

<div class="sources"><a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">OpenConfig, gNMI specification</a> | <a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md#35-subscribing-to-telemetry-updates">gNMI Subscribe specification</a></div>

---

[en-source]: #53f6408fdeaee6e8

<!-- _class: content core -->

# Mit dieser gNMI-Subscription lest ihr alle fünf Sekunden den Zähler.

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=operations01.bob1.reefnet.test</code></div>
<div class="terminal-label">Auf operations01</div>
<pre><code>export GNMIC_ADDRESS=edge01.bob1.reefnet.test:57400;
export GNMIC_USERNAME=admin GNMIC_PASSWORD=&#x27;NokiaSrl1!&#x27;;
export GNMIC_SKIP_VERIFY=true GNMIC_ENCODING=json_ietf GNMIC_TIMEOUT=10s;
IF=&#x27;/interface[name=ethernet-1/3]/statistics&#x27;;
gnmic subscribe --path &quot;$IF&quot; --stream-mode sample --sample-interval 5s;</code></pre>
</div>

**Strg+C** beendet die Subscription.

<div class="sources"><a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">OpenConfig, gNMI specification</a> | <a href="https://gnmic.openconfig.net/user_guide/subscriptions/">gNMIc subscriptions</a></div>

---

[en-source]: #f4fcc6eb74db0499

<!-- _class: content core -->

# Null, fehlend und gelöscht bedeuten Verschiedenes.

![width:1040px](assets/de/zero-missing-deleted.svg)

Null ist ein Messwert. Fehlt die Messung, ist der Zustand unbekannt. Eine Löschung entfernt das Objekt. Ein Ersatzwert von null ließe einen Collector-Ausfall wie einen ruhenden Port aussehen.

<div class="sources"><a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">OpenConfig, gNMI specification</a></div>

---

[en-source]: #b7c9e1170b6e641e

<!-- _class: content core -->

# Metriken und Logs nehmen in ReefNet getrennte Wege.

![width:1000px](assets/de/reefnet-telemetry.svg)

Prometheus sammelt Metriken, Loki speichert Logs, Grafana zeigt beides. Prometheus entstand 2012 bei SoundCloud. Mit PromQL unter `http://localhost:9090` könnt ihr die Daten hinter einem Panel untersuchen.

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a> | <a href="https://prometheus.io/docs/introduction/overview/">Prometheus overview</a></div>

---

[en-source]: #4abfe21520f5bac0

<!-- _class: content core -->

# Ein Prometheus-Messwert hat Namen, Labels und Wert.

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=probe01.bob1.lagoontransit.test</code></div>
<div class="terminal-label">Auf probe01</div>
<pre><code>curl -s localhost:9100/metrics | grep -e TYPE -e icmp;</code></pre>
</div>

```text
# TYPE reefnet_probe_success gauge
reefnet_probe_success{source="probe01…",probe="icmp",af="ipv4",…} 1
```

Die Zeile bedeutet: Der IPv4-ICMP-Test dieser Probe war erfolgreich (1). Die Labels identifizieren den Test. Prometheus ergänzt den Abfragezeitpunkt.

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a> | <a href="https://prometheus.io/docs/instrumenting/exposition_formats/">Prometheus: exposition format</a></div>

---

[en-source]: #1b1d5d7fc8487c23

<!-- _class: content core -->

# Messzeit und Abfragezeit können auseinanderliegen.

![height:180px](assets/de/telemetry-timestamps.svg)

Eine neue Abfrage kann eine alte Beobachtung liefern. Der Exporter speichert den Start jeder Prüfrunde. Diese Abfrage liefert ihr Alter in Sekunden:

```promql
time() - reefnet_probe_last_run_timestamp_seconds
```

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a></div>

---

[en-source]: #acb12272d0a257fc

<!-- _class: content core -->

# Metrikname und Labels identifizieren eine Zeitreihe.

![height:175px](assets/de/time-series-samples.svg)

```promql
reefnet_interface_in_bps{source="edge01.bob1.reefnet.test",
                       interface_name="ethernet-1/3"} / 1e6
```

Die Abfrage wählt den eingehenden Verkehr am Lagoon-Port von Edge 01 und rechnet bit/s in Mbit/s um.

<div class="synthetic-label">Synthetisches Beispiel.</div>

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a></div>

---

[en-source]: #097828e1b700c4b1

<!-- _class: content core -->

# Counter zählen Ereignisse, Gauges zeigen aktuelle Werte.

![width:1040px](assets/de/counter-gauge.svg)

Ein Counter zählt Ereignisse oder Byte und kann zurückgesetzt werden. Ein Gauge darf steigen und fallen, etwa bei der DNS-Laufzeit. Raten folgen aus Zählerdifferenzen. Ein Gauge beschreibt den Wert zum Messzeitpunkt.

<div class="sources"><a href="https://prometheus.io/docs/prometheus/latest/querying/functions/#rate">Prometheus, rate()</a> | <a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a></div>

---

[en-source]: #438c651dde794344

<!-- _class: content core -->

# Ein neuer Labelwert kann eine weitere Zeitreihe erzeugen.

`count(reefnet_probe_success)` ergibt **12**: 2 Quellen × 2 Familien × 3 Prüftypen. Erfolg, Dauer und Zeitstempel ergeben zusammen **36 Zeitreihen**.

```text
source="probe01.bob1.lagoontransit.test"
probe="icmp"
af="ipv4"
target="data.oceanresearch.test"
request_id="a-new-value-for-every-run"
```

Was passiert mit der Zahl der Zeitreihen, wenn wir das Label `request_id` ergänzen? Wohin gehört die Kennung?

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a> | <a href="https://prometheus.io/docs/practices/naming/#labels">Prometheus: metric labels</a></div>

---

[en-source]: #ce6121683791201e

<!-- _class: content core -->

# Einzelne Request-IDs gehören in Logs oder Traces.

Jede neue Request-ID erzeugt eine eigene Zeitreihe.

Wählt Labels mit begrenzter Wertemenge, etwa Quelle, Probe oder IP-Version. Einzelne Request-IDs gehören in Logs oder Traces.



<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a> | <a href="https://prometheus.io/docs/practices/naming/">Prometheus: label cardinality</a></div>

---

[en-source]: #71c90a6cb6a41be5

<!-- _class: content core -->

# Welches Dashboard hilft bei welcher Frage?

| Frage | Dashboard in BOB1 |
|---|---|
| Netzzustand und Topologie | Network Overview |
| Erreichbarkeit und Antwortzeit | Service Health |
| BGP-Sessions, Routen und Updates | BGP |
| Core-Nachbarschaften und SPF-Berechnungen | OSPF |
| Portzustand, Discards und Geräteereignisse | Devices & Interfaces |
| Verkehrsraten und Auslastung | Traffic & Capacity |
| Erfassung und Aktualität | Telemetry Health |

---

[en-source]: #c0b6f5385e28e10c

<!-- _class: content core -->

# Aus Zählerdifferenzen lässt sich die mittlere Verkehrsrate berechnen.

Nutzt `in-octets` auf `edge01.bob1.reefnet.test`, Schnittstelle `ethernet-1/3`.

$$rate = \frac{8(C_2-C_1)}{t_2-t_1}$$

<span class="math-phrase">$C_1, C_2$:</span> Bytezähler zu den Zeitpunkten $t_1, t_2$ in Sekunden. Faktor 8 wandelt Byte in Bit um.

BOB1: `reefnet_interface_in_bps = rate(reefnet_interface_in_octets_total[10s]) * 8`

<div class="sources"><a href="https://prometheus.io/docs/prometheus/latest/querying/functions/#rate">Prometheus, rate()</a> | <a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a></div>

---

[en-source]: #1d324591c476ccb3

<!-- _class: content core -->

# Nach einem Zähler-Reset gilt die einfache Differenz nicht mehr.


`in-octets` auf `edge01.bob1.reefnet.test`, Schnittstelle `ethernet-1/3`:

| Uhrzeit | Bytezähler | Rate seit der letzten Messung |
|---|---:|---|
| 10:00:00 | 1.000.000 | |
| 10:00:10 | 32.250.000 | 8 × 31.250.000 / 10 s = **25 Mbit/s** |
| 10:00:20 | 20.000 | Reset: einfache Differenz unbrauchbar |
| 10:00:32 | 37.520.000 | 8 × 37.500.000 / 12 s = **25 Mbit/s** |

25 Mbit/s entsprechen **50 %** der Lagoon-Anbindung. Prometheus berücksichtigt Zähler-Resets in `rate()`.

<div class="sources"><a href="https://prometheus.io/docs/prometheus/latest/querying/functions/#rate">Prometheus, rate()</a> | <a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #51931ad43ae79c7b

<!-- _class: content core -->

# Erklärt die mittlere DNS-Laufzeit auch die längsten Wartezeiten?

![width:1040px](assets/de/dns-check-latencies.svg)

Fünf dieser 100 synthetischen Prüfungen dauerten 500 ms. Was sagt der **Mittelwert von 44 ms** über die Verteilung aus?

---

[en-source]: #5789d7baeb9f4a0b

<!-- _class: content core -->

# Der Mittelwert verdeckt eine kleine Gruppe langer Wartezeiten.

Synthetische Messreihe: 95 DNS-Anfragen dauern 20 ms, fünf dauern 500 ms.

$$\frac{95\times20+5\times500}{100}=44\ \mathrm{ms}$$

| Sicht | Was wir erkennen |
|---|---|
| Median | 20 ms in der Mitte der sortierten Werte |
| p95 | 20 ms an Rang 95 (Nearest Rank) |
| Histogramm | Zwei Gruppen, darunter die fünf langen Wartezeiten |

ReefNets `quantile_over_time()` nutzt abgefragte Gauges. Wird der Wert einer langsamen Prüfrunde mehrfach abgefragt, zählt er mehrfach.

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a> | <a href="https://prometheus.io/docs/prometheus/latest/querying/functions/#aggregation_over_time">Prometheus: range aggregations</a></div>


---

[en-source]: #9b15ec7e8c1a22dc

<!-- _class: content core -->

# Kurze Ausfälle können zwischen zwei Messungen liegen.

![width:1000px](assets/de/sampling-phase.svg)

Ein Ausfall von 4 s passt zwischen zwei 10-s-Messpunkte. Verschiebt ihn in der Grafik: Nur eine Prüfung innerhalb der Störung schlägt fehl. Kürzere Abstände verbessern die Erkennung.

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a></div>

---

[en-source]: #9e330ae300fb285d

<!-- _class: content core -->

# Warum bleibt eine kurze Lastspitze im Mittelwert unsichtbar?


![width:1040px](assets/de/capacity-hidden-demand.svg)

In beiden Fällen fließen zwischen zwei Messungen gleich viele Byte. Beim kurzen Laststoß füllt sich die Warteschlange schneller, als der Link sie leeren kann.

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a> | <a href="https://www.cisco.com/c/en/us/support/docs/switches/catalyst-9600-series-switches/220491-understand-output-drops-on-high-speed-in.html">Cisco: bursts and output drops</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #82f32cda8d3f4292

<!-- _class: content core -->

# Warum liegt das gemeinsame p95 bei nur 20 ms?

| DNS-Probe | Abfragen | In 20 ms | In 500 ms | p95 |
|---|---:|---:|---:|---:|
| Lagoon | 100 | 94 | 6 | 500 ms |
| Pacific | 100 | 100 | 0 | 20 ms |
| Beide Probes | 200 | 194 | 6 | **20 ms** |

194 von 200 Abfragen dauern 20 ms. Das sind bereits 97 %. Wer die beiden p95-Werte mittelt, käme auf 260 ms.

In Prometheus lassen sich bei gleichen Bucket-Grenzen die Häufigkeiten addieren. Aus dem gemeinsamen Histogramm lässt sich das p95 schätzen.

<div class="sources"><a href="https://prometheus.io/docs/practices/histograms/">Prometheus, histograms and quantiles</a> | <a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #37bdfb609874e92c

<!-- _class: content core -->

# Liefern alle Collectors aktuelle Daten?

| Komponente | Prüfung in ReefNet |
|---|---|
| Scrape-Targets | 8 erwartet: gNMIc, 2 Probes und 5 Queue-Exporter |
| Probe-Messwerte | Telemetry Health: ältester Probe-Messwert |
| Routerquellen | Telemetry Health: 5 Quellen erwartet |
| Queues an begrenzten Links | Telemetry Health: Queue-Erfassung |

```promql
up{job=~"gnmic|reefnet-service-probes|reefnet-qdisc"}
```

Ein Exporter kann Abfragen beantworten, obwohl sein jüngstes Probe-Ergebnis veraltet.

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a> | <a href="https://sre.google/sre-book/monitoring-distributed-systems/">Google SRE, Monitoring Distributed Systems</a></div>

---

[en-source]: #096a86cdac982d81

<!-- _class: content core -->

# Was bremst einen zu schnellen Telemetriesender?

Bei **Backpressure** bremst der Empfänger den Sender. Andere Systeme puffern, bündeln oder verwerfen Updates.

| Verhalten | Auswirkung | Beispiel aus BOB1 |
|---|---|---|
| Blockieren | Sender wird gebremst | gNMI: HTTP/2-Flusskontrolle |
| Zusammenfassen | Nur der neueste Wert pro Pfad | gNMI: erfasst in `duplicates` |
| Puffern | Verzögerung und Speicherbedarf wachsen | Alloy wiederholt Zustellversuche an Loki |
| Verwerfen | Daten gehen verloren | Syslog über UDP |

**Gesetz von Little:** Mittlere Zahl in der Queue = Durchsatz × mittlere Wartezeit im stabilen Betrieb. Bei 100.000 Werten/s und 30 s Wartezeit sind das **3 Millionen** Werte.

<div class="synthetic-label">Synthetisches Beispiel.</div>

<div class="sources"><a href="https://doi.org/10.1287/opre.9.3.383">Little's law (1961)</a> | <a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">gNMI specification</a></div>


---

[en-source]: #69049f49e13a8cd6

<!-- _class: content core -->

# Admin State beschreibt die Vorgabe, Oper State den Betriebszustand.
`make fault-link` deaktiviert `ethernet-1/4` auf ReefNet Edge 01:

```text
/interface[name=ethernet-1/4]/admin-state   "disable"
/interface[name=ethernet-1/4]/oper-state    "down"
```

Hier ist die Schnittstelle absichtlich abgeschaltet. Ist sie administrativ aktiviert, bleibt aber operativ down, muss der Link untersucht werden.

---

[en-source]: #464430b7365599cd

<!-- _class: content core -->

# Was begrenzt den Durchsatz auf dem Lagoon-Link?

![width:1000px](assets/de/capacity-bottleneck.svg)

Bei 60 Mbit/s passt ein Sechstel der Last nicht mehr auf den 50-Mbit/s-Link, noch ohne Overhead. Sobald die Warteschlange voll ist, gehen Pakete verloren.

Bei 75 Mbit/s und 1.200 Byte je Datagramm kommen rund 7.800 Pakete/s an. Der Link ist also vor dem Limit von 10.000 Paketen/s ausgelastet.

---

[en-source]: #5d6213a777fc24ea

<!-- _class: content core -->

# Wie viel Verkehr kommt bei Ocean Research an?

Ab welcher Last verliert der **50-Mbit/s-Link** zu Lagoon Pakete? Startet in WSL:
```bash
cd ~/network-management-and-monitoring && git pull;
make monitoring;
make task;
```

**75 Minuten:** Vergleicht angebotene Last, empfangenen Verkehr und neue Discards. Testet danach Link- und Routingfehler sowie einen kurzen Burst.

[Übungsübersicht](https://github.com/Stinktopf/network-management-and-monitoring#exercises)

---

[en-source]: #605f7dff8aea9694

<!-- _class: content core -->

# Wo gehen die Pakete verloren?

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=edge01.bob1.lagoontransit.test</code></div>
<div class="terminal-label">Router-CLI: Zähler der physischen Schnittstelle</div>
<pre><code>info from state interface ethernet-1/1 statistics</code></pre>
</div>

<div class="terminal">
<div class="terminal-entry"><strong>Nach quit zurück in WSL</strong><code>make enter NODE=service01.bob1.oceanresearch.test</code></div>
<div class="terminal-label">Auf dem Empfänger: Mbit/s und Verlust</div>
<pre><code>tail -n 15 /tmp/iperf-server.log;</code></pre>
</div>

Vergleicht neue Discards mit dem Verlust am Empfänger. Senkt in WSL die Last mit `make traffic-10mbit;` und prüft beide Werte erneut.

---

[en-source]: #9691c1f1a104c85b

<!-- _class: content core -->

# Eine Auffälligkeit im Messwert und ein Dienstausfall sind verschiedene Ereignisse.

| Detektor | Wann löst er aus? |
|---|---|
| Fester Schwellwert | Ein Wert überschreitet eine Dienst- oder Kapazitätsgrenze |
| Statistische Regelkarte | Eine laufende Schätzung verlässt die Grenzen der üblichen Streuung |
| Gelernter Anomaliewert | Eine Merkmalskombination ist gegenüber den Trainingsdaten ungewöhnlich |

Ein Backup kann auffallen, obwohl HTTP funktioniert. Eine fehlgeschlagene Probe kann auch auf einem ruhigen Link einen Ausfall zeigen. BGP-Ereignisse und Discards helfen bei der Diagnose.

<div class="sources"><a href="https://sre.google/sre-book/monitoring-distributed-systems/">SRE book: monitoring</a> | <a href="https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc324.htm">NIST, EWMA control charts</a> | <a href="https://scikit-learn.org/stable/modules/outlier_detection.html">Novelty and outlier detection</a></div>

---

[en-source]: #1ceee475fe4b99fa

<!-- _class: content core -->

# Wie leitet der Alertmanager Alarme weiter?

![width:1000px](assets/de/alert-path.svg)

**Grouping** bündelt Alarme. **Inhibition** unterdrückt Folgealarme, die ein anderer Alarm erklärt. Ein **Silence** schaltet geplante Ereignisse stumm. In ReefNet ist kein Alertmanager für Benachrichtigungen eingerichtet.

<div class="sources"><a href="https://prometheus.io/docs/alerting/latest/overview/">Prometheus, Alertmanager</a> | <a href="https://prometheus.io/docs/alerting/latest/alertmanager/">Alertmanager</a></div>

---

[en-source]: #6891acae6e4b9387

<!-- _class: content core -->

# Eine Regel für anhaltende Fehler kann kurze Ausfälle übersehen.

Beispielregel für die BOB1-Metrik, geprüft mit `promtool`:

```yaml
- alert: LagoonIPv4ProbeFailed
  expr: |
    reefnet_probe_success{
      source="probe01.bob1.lagoontransit.test",
      probe="icmp", af="ipv4"
    } == 0
  for: 30s
```

Die Regel prüft ICMP. Fehlen Ping-Antworten fünf Sekunden lang, kann die Störung vor dem Alarm enden. Für den Webdienst wählt ihr die HTTP-Probe.

<div class="sources"><a href="https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/">Prometheus: alerting rules</a></div>

---

[en-source]: #ba79ffd94afe365a

<!-- _class: content core -->

# Die Erkennungszeit setzt sich aus mehreren Wartezeiten zusammen.

| Phase | Zeitbedarf |
|---|---:|
| Prüfrunde mit 1 s Timeout | 2 s |
| Scrape-Intervall | 1 s |
| Intervall der Regelauswertung | 1 s |
| Dauer von `for:` | 0 s |
| **Bis zum Auslösen** | **Etwa 4 s** |

Mit `for: 30s` dauert es etwa 34 s plus mögliche Verzögerungen. Für die Benachrichtigung kommen Routing und Zustellung hinzu. Das ist keine garantierte Obergrenze.

<div class="synthetic-label">Synthetisches Beispiel.</div>

<div class="sources"><a href="https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/">Prometheus: alerting rules</a></div>

---

[en-source]: #0aa983652c767b9e

<!-- _class: content core -->

# Veraltete und fehlende Messwerte brauchen eigene Alarme.

```promql
time() - reefnet_probe_last_run_timestamp_seconds > 10
```
Die Abfrage greift bei mehr als 10 s. Grafana zeigt schon bei genau 10 s UNKNOWN. Prüft fehlende Zeitreihen und ausgefallene Exporter getrennt:
```promql
(count(reefnet_probe_success) or vector(0)) < 12
```

```promql
up{job="reefnet-service-probes"} == 0
```

<div class="sources"><a href="https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/">Prometheus, alerting rules</a> | <a href="https://prometheus.io/docs/prometheus/latest/querying/basics/#staleness">Prometheus: staleness</a></div>

---

[en-source]: #11afe1ac92785147

<!-- _class: content core -->

# Ein SLO legt das Fehlerbudget für einen Dienst fest.

Ein **Service Level Indicator (SLI)** misst das Dienstverhalten. Ein **Service Level Objective (SLO)** legt Ziel und Zeitfenster fest.

$$SLI=\frac{\text{erfolgreiche gewertete Anfragen}}{\text{alle gewerteten Anfragen}}$$

Für 10.000 abgeschlossene IPv4-Prüfungen von Lagoon mit einem synthetischen SLO von 99,9 %:

$$10000(1-0.999)=10\text{ zulässige Fehler}$$

Nach sechs Fehlern bleiben vier. Meldet fehlende Checks separat. ReefNets `avg_over_time(reefnet_probe_success[1h])` mittelt die abgefragten Testergebnisse.

<div class="sources"><a href="https://sre.google/sre-book/service-level-objectives/">Google SRE, Service Level Objectives</a> | <a href="https://sre.google/workbook/implementing-slos/">Google SRE: implementing SLOs</a></div>

---

[en-source]: #fe3191d390573718

<!-- _class: content core -->

# Ein SLA vereinbart Folgen für verfehlte Dienstzusagen.

Ein **Service Level Agreement (SLA)** vereinbart mit dem Kunden Leistung und Konsequenzen. Ein strengeres internes SLO schafft Spielraum vor der Vertragsgrenze.

| | Ocean Research, Rechenbeispiel |
|---|---|
| Dienst | `data.oceanresearch.test` über IPv4 und IPv6 |
| Gemessen durch | ReefNet-Probes bei Lagoon und Pacific |
| Verfügbarkeit | 99,9 % der gewerteten Zeit: rund 43 Minuten Ausfall in 30 Tagen ohne Ausnahmen |
| Ausnahmen | Angekündigte Wartungsfenster |
| Bei Verletzung | Gutschrift |

<div class="sources"><a href="https://sre.google/sre-book/service-level-objectives/">Google SRE, Service Level Objectives</a></div>

---

[en-source]: #8d8619381d6bd394

<!-- _class: content core -->

# Die Burn Rate zeigt, wie schnell Fehler das Budget verbrauchen.


**Burn Rate = beobachteter Fehleranteil / erlaubter Fehleranteil.** Bei 99,9 % SLO über 30 Tage sind 0,1 % Fehler erlaubt.

| Zeitfenster | Burn Rate | Verbrauchtes Budget | Beispielmaßnahme |
|---|---:|---:|---|
| 1 Stunde | 14,4 | 2 % | Bereitschaft alarmieren |
| 6 Stunden | 6 | 5 % | Bereitschaft alarmieren |
| 3 Tage | 1 | 10 % | Ticket |

Die Rechnung setzt gleichmäßiges Anfragevolumen voraus. Prüft in einem kürzeren Fenster, ob der schnelle Verbrauch anhält.

<div class="sources"><a href="https://sre.google/workbook/alerting-on-slos/">SRE workbook: alerting on SLOs</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #5a7e72ec879e7840

<!-- _class: content core -->

# Erkennung und Wiederherstellung messen verschiedene Abschnitte einer Störung.

![width:1040px](assets/de/incident-intervals.svg)

Beide Uhren starten mit dem Fehler. Erkennung endet beim ersten Signal, Wiederherstellung beim funktionierenden Dienst. Die Quittierung markiert die Übernahme. Frühere Erkennung allein garantiert keine schnellere Reparatur.

<div class="sources"><a href="https://sre.google/sre-book/service-level-objectives/">Google SRE, Service Level Objectives</a></div>

---

[en-source]: #877458c318f3e820

<!-- _class: content core -->

# Wie reagiert ihr, wenn nur Lagoon über IPv4 ausfällt?


Fünf Minuten zur Lagebesprechung während einer Änderung:

| Messpunkt | HTTP über IPv4 | HTTP über IPv6 |
|---|---|---|
| Lagoon | Fehlschlag | Erfolg |
| Pacific | Erfolg | Erfolg |

Was prüft ihr zuerst? Wer übernimmt die Störung und wann rollt ihr zurück?

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #bc407ca5cbf7a29b

<!-- _class: content research -->

# Grenzt den fehlerhaften Pfad ein, bevor ihr das Netz ändert.

| Beobachtung | Entscheidung im Betrieb |
|---|---|
| Lagoon IPv6 und beide Tests von Pacific gelingen | IPv4-Routenankündigung an Lagoon prüfen. |
| Die Exportänderung hat die Route entfernt | Vorherige Policy-Zuordnung wiederherstellen, sofern der Änderungsplan den Rollback vorsieht. |
| Die Route kehrt zurück | Erst nach erneuter Probeprüfung Entwarnung geben. |

Die Einsatzleitung koordiniert Untersuchung und Kundeninformation.

<div class="sources"><a href="https://sre.google/sre-book/managing-incidents/">Google SRE, Managing Incidents</a>. Musterlösung für ReefNet.</div>

---

[en-source]: #8603500e261d06b2

<!-- _class: content core -->

# Jede Monitoring-Anforderung braucht eine eigene Prüfung.

| Anforderung | Test |
|---|---|
| Unterbrechungen von 5 s erkennen | Den HTTP-Ausfall zu verschiedenen Zeitpunkten zwischen zwei Messungen auslösen |
| ≤ 20 Anfragen/s | Anfragen und Wiederholungen zählen |
| Binnen 10 s unbekannt | Einmal den Exporter stoppen. Dann bei laufendem Exporter neue Messergebnisse aussetzen. |
| Brauchbare Diagnose | Fehlende Route und Paketverluste vergleichen |

---

[en-source]: #00d6705945cc7321

<!-- _class: content core -->

# Wie verändert Monitoring den Störungsbericht?

Im Operations-Lab fehlte Lagoon IPv4 die Route `198.51.100.0/24` wegen `BLOCK-CUSTOMER-V4`. Ergänzt den RFO um die heutigen Befunde:

| Bestandteil | Ergänzung aus dem Monitoring |
|---|---|
| Auswirkung | Dauer, Adressfamilie und Messpunkt der Probes |
| Erkennung | Welches Signal zeigte die Störung zuerst und nach wie vielen Sekunden? |
| Ursache | Was löste den Fehler aus und woran erkennt ihr das? |
| Frühere Erkennung | Welcher Alarm hätte den Bereitschaftsdienst informiert? |

Arbeitet zu zweit. Stoppt das Lab anschließend mit `make traffic-stop; make down;`

---

[en-source]: #56903b5be8803077

<!-- _class: content research -->

# Der RFO hält Auswirkung und Erkennung getrennt fest.

| Bestandteil | Beispielbericht für Lagoon |
|---|---|
| Auswirkung | Nur der Dienstzugriff von Lagoon über IPv4 schlug fehl. |
| Erkennung | Fehlgeschlagene Probe und Zeitstempel der Ereignisse heranziehen |
| Ursache | Die Export-Policy der Gruppe filterte das IPv4-Kundenpräfix |
| Wiederherstellung | Policy-Zuordnung entfernt, Route wieder sichtbar, Dienstprüfungen erfolgreich |
| Frühwarnung | Alarm auf Dienstausfall mit geprüfter Erkennungszeit |

Berichtet das erste beobachtete Signal und die Zeit bis zur Wiederherstellung. Verwendet die Zeitstempel eures Laufs.

<div class="sources"><a href="https://sre.google/sre-book/postmortem-culture/">Google SRE, Postmortem Culture</a>. Störungsbeispiel aus ReefNet.</div>

---

[en-source]: #13215638f6ed1873

<!-- _class: day research -->
<!-- footer: "AI5049, Hochschule Fulda | Fr. 30. Okt. | Workshop 1: Forschungsfragen und Quellen" -->

## <span>Workshop 1</span> <span>Fr. 30. Okt.</span>

# Forschungsfragen <span class="nowrap">und Quellen</span>

<img class="day-art" src="assets/workshop-paper.svg" alt="">

---

[en-source]: #9f8c1cb40bbeb242

<!-- _class: content research -->

# Was lässt sich vor einer Änderung über ein Netz herausfinden?

| Forschungsrichtung | Frage |
|---|---|
| Prüfung | Kann die geplante Konfiguration einen Kunden isolieren? |
| Internetmessung | Welche Netze erreichen dasselbe Ziel? |
| Lernen und Regelung | Lässt sich der am stärksten ausgelastete Link durch eine andere Verkehrsaufteilung entlasten? |
| Netzbetrieb | Was macht ein Routingdesign für den Betrieb schwer wartbar? |

Welche Frage macht euch neugierig? Wählt heute ein Netzproblem, das ihr untersuchen möchtet, und eine Quelle, mit der ihr es eingrenzen könnt.

<div class="sources"><a href="https://www.usenix.org/conference/nsdi15/technical-sessions/presentation/fogel">Fogel et al., NSDI 2015</a> | <a href="https://www.ripe.net/analyse/internet-measurements/ripe-atlas/how-ripe-atlas-works/">RIPE NCC, How RIPE Atlas works</a> | <a href="https://conferences.sigcomm.org/hotnets/2017/papers/hotnets17-final28.pdf">Valadarsky et al., Learning to Route (HotNets 2017)</a> | <a href="https://www.usenix.org/legacy/event/nsdi09/tech/full_papers/benson/benson.pdf">Benson, Akella &amp; Maltz, NSDI 2009</a></div>

---

[en-source]: #a88ff95b27435776

<!-- _class: content research -->

# Was wir vom Internet sehen, hängt vom Messpunkt ab.

![width:1000px](assets/de/public-vantage-points.svg)

RIPE-Atlas-Probes senden Anfragen aus realen Netzen. RIPE-RIS-Collectors erfassen BGP-Ankündigungen. Ein Präfix kann in RIS sichtbar sein, obwohl die Atlas-Probe keine Antwort erhält.

<div class="sources"><a href="https://www.ripe.net/analyse/internet-measurements/ripe-atlas/how-ripe-atlas-works/">RIPE NCC, How RIPE Atlas works</a> | <a href="https://ris.ripe.net/">RIPE NCC, Routing Information Service</a></div>

---

[en-source]: #9a70d5c83c1ce6f2

<!-- _class: content research -->

# Routerkonfigurationen lassen sich vor der Inbetriebnahme untersuchen.

**Frage:** Kann die geplante Konfiguration ein Ziel isolieren?

Fogel und Kollegen berechneten aus Konfigurationen, wohin die Router Pakete weiterleiten würden. Betreiber zweier Hochschulnetze bestätigten und korrigierten Fehler, die das Modell aufdeckte.

Für einen physischen Fehler wie einen Kabelbruch braucht es weiterhin eine Messung im laufenden Netz.

<div class="sources"><a href="https://www.usenix.org/conference/nsdi15/technical-sessions/presentation/fogel">Fogel et al., NSDI 2015</a></div>

---

[en-source]: #5cb76b93be4cdae8

<!-- _class: content research -->

# Die Forschungsfrage bestimmt, was wir erheben.

| Ziel | Frage zum Netz | Anhaltspunkt |
|---|---|---|
| Beschreiben | Wie oft brechen BGP-Sessions ab? | Zustandswechsel pro Router und Tag |
| Erklären | Warum schalten Betreiber Alarme stumm? | Berichte über konkrete Entscheidungen und Ausnahmen |
| Effekt schätzen | Erkennt eine zweite Probe mehr Ausfälle? | Dieselben Störungen mit einer und mit zwei Probes beobachten |
| Vorhersagen | Wie stark wird der Link in der nächsten Minute ausgelastet sein? | Prognose vor der nächsten Messung speichern |

<div class="sources"><a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., Experimentation in Software Engineering</a></div>

---

[en-source]: #f21d393315f3d51c

<!-- _class: content research -->

# Wie wird aus einer Beobachtung eine prüfbare Erklärung?

![width:1000px](assets/de/empirical-cycle.svg)

Bei der **Exploration** suchen wir in Beobachtungen nach einer Erklärung. Was müssten wir sehen, wenn sie stimmt? Das prüfen wir mit neuen Daten.

<div class="sources"><a href="https://plato.stanford.edu/entries/popper/">Popper, Stanford Encyclopedia of Philosophy</a></div>


---

[en-source]: #8b108699aae67321

<!-- _class: content research -->

# Ein Gegenbeispiel kann eine allgemeine Aussage widerlegen.

**Behauptung:** Jedes Kundenpräfix bleibt nach jedem einzelnen Core-Link-Ausfall erreichbar.

| Anhaltspunkt | Was daraus folgt |
|---|---|
| Ein zulässiger Ausfall isoliert ein Präfix | Das Gegenbeispiel widerlegt die Behauptung. |
| Alle getesteten Ausfälle bestanden | Für diese Tests blieb die Erreichbarkeit erhalten. |
| Ein Beweis umfasst alle zulässigen Ausfälle | Die Garantie gilt unter den Modellannahmen. |

<div class="sources"><a href="https://plato.stanford.edu/entries/popper/">Popper, Stanford Encyclopedia of Philosophy</a> | <a href="https://www.usenix.org/conference/nsdi15/technical-sessions/presentation/fogel">Fogel et al., NSDI 2015</a></div>

---

[en-source]: #49d44992d377db97

<!-- _class: content research -->

# Eine Hypothese sagt voraus, was sich unter geänderten Bedingungen tut.

Backupverkehr und langsame DNS-Antworten treten gemeinsam auf. Vielleicht nutzen beide dieselbe Queue. Falls Konkurrenz die Ursache ist, sollte die Wartezeit ohne Backupverkehr unter sonst gleichen Bedingungen sinken.

Bleibt die Verzögerung ohne Konkurrenz bestehen, müssen wir die Erklärung überdenken.

<div class="sources"><a href="https://doi.org/10.1214/10-STS330">Shmueli, To Explain or to Predict?</a></div>

---

[en-source]: #8b3e531f8705ff1c

<!-- _class: content research -->

# Forschungsansätze brauchen unterschiedliche Belege.

Zwei Pfade verbinden die Edge-Router von ReefNet. Dieselbe Topologie ermöglicht drei verschiedene Beiträge.

| Ansatz | Was die Untersuchung zeigen kann |
|---|---|
| Empirisch | Regelmäßige Probes grenzen ein, wann nach einem Pfadausfall Antworten ausblieben und wieder eintrafen. |
| Entwerfen und evaluieren | Ein Vergleich bei denselben Fehlern schätzt, wie eine neue Policy die Unterbrechungsdauer verändert. |
| Formal | Ein Graphbeweis zeigt: Nach dem Entfernen eines beliebigen Core-Links bleibt ein Pfad. Die Konvergenzzeit ist damit offen. |

<div class="sources"><a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., Experimentation in Software Engineering</a></div>

---

[en-source]: #89f2ecc828960a09

<!-- _class: content research -->

# Was gehört in den Abschnitt „Related Work“?

| Bisheriger Forschungsstand | Was euer Paper erklären muss |
|---|---|
| Verschiedene Ausfalldefinitionen | Welches Ereignis ihr messt |
| Andere Systeme oder Fehlermengen | Unter welchen Bedingungen ihr vergleicht |
| Übersehene Ausfälle fehlen in der Zählung | Welche Messung eure Untersuchung ergänzt |

Misst ein Paper nur die Zeit bis zur Erkennung, erfahren wir nichts über unentdeckte Ausfälle. Der fehlende Nenner kann Ausgangspunkt einer eigenen Frage sein.

<div class="sources"><a href="https://advice.writing.utoronto.ca/types-of-writing/literature-review/">Toronto: literature reviews</a></div>

---

[en-source]: #52e39bba806aec77

<!-- _class: content research -->

# Wo sucht ihr nach Papers zu eurer Frage?

| Ressource | Einsatzzweck |
|---|---|
| Google Scholar | Breite Suche und Zitationsketten |
| Scopus / Web of Science | Strukturierte Suche und Zitationsindex |
| ACM DL / IEEE Xplore / USENIX | Veröffentlichte Paper und Tagungsbände |
| DBLP | Publikationsnachweise der Informatik |
| arXiv / Hochschulrepositorien | Preprints und zugängliche Manuskripte |

Prüft Publikationsstatus und Version. Manche Datenbanken erfordern einen Bibliothekszugang.

<div class="sources"><a href="https://www.elsevier.com/products/scopus/content">Scopus: coverage</a> | <a href="https://scholar.google.com/intl/en/scholar/help.html">Scholar: coverage</a></div>

---

[en-source]: #8c78cada86006bd0

<!-- _class: content research -->

# Eine dokumentierte Suche lässt sich nachvollziehen und wiederholen.

Beispiel: aktive Überwachung kurzer Dienstausfälle.

```text
("active monitoring" OR "active probing")
AND (outage OR availability) AND (sampling OR interval)
```

Speichert je Datenbank Suchanfrage, Datum und Auswahlregel. Erfasst pro Paper Prüfintervall, erkennbare Ausfälle und Umgang mit übersehenen Ereignissen. Vergleicht diese Angaben.

<div class="sources"><a href="https://advice.writing.utoronto.ca/types-of-writing/literature-review/">University of Toronto, Literature Reviews</a></div>

---

[en-source]: #5eeec25d2a856fcf

<!-- _class: content research -->

# Wo erscheint Forschung zum Netzmanagement?

| Publikationsort | Typische Beiträge |
|---|---|
| [IEEE/IFIP NOMS](https://www.comsoc.org/conferences-events/ieeeifip-network-operations-and-management-symposium-2026) | Betrieb, Management und Automatisierung von Netzen |
| [CNSM](https://www.cnsm-conf.org/2026/about.html) | Managementsysteme, Telemetrie und Orchestrierung |
| [ACM IMC](https://conferences.sigcomm.org/imc/2026/cfp/) | Messung und Analyse des Internetverhaltens |
| [IEEE TNSM](https://www.comsoc.org/publications/journals/ieee-transactions-network-and-service-management) | Zeitschriftenartikel zum Netz- und Dienstmanagement |

---

[en-source]: #92ba79c095f4345b

<!-- _class: content research -->

# Wo erscheint welche Netzwerkforschung?

| Publikationsort | Typischer Schwerpunkt |
|---|---|
| [ACM SIGCOMM](https://www.sigcomm.org/events/sigcomm-conference) | Netzarchitekturen, Mechanismen und Systeme |
| [USENIX NSDI](https://www.usenix.org/conferences/byname/178) | Entwurf und praktische Evaluation vernetzter Systeme |
| [IEEE INFOCOM](https://www.comsoc.org/conferences-events/ieee-international-conference-computer-communications-2026) | Netzprotokolle, Algorithmen und Leistungsbewertung |
| [ACM CoNEXT](https://www.sigcomm.org/events/conext-conference) | Neue Netztechnologien und Systeme |
| [IEEE Transactions on Networking](https://www.comsoc.org/publications/journals/ieee-tnet) | Zeitschriftenartikel zur Netzwerkforschung |

<div class="sources"><a href="https://www.usenix.org/conference/nsdi27/call-for-papers">NSDI</a> | <a href="https://conferences.sigcomm.org/sigcomm/2026/cfp/">SIGCOMM</a></div>

---

[en-source]: #2dfdb76fccb64d5d

<!-- _class: content research -->

# Standardisierung und Betreiberforen haben unterschiedliche Aufgaben.

| Gemeinschaft | Was ihr dort findet |
|---|---|
| [IETF](https://www.ietf.org/about/introduction/) | Arbeitsgruppen für interoperable Protokolle und Standards |
| [IRTF](https://www.irtf.org/) | Forschungsgruppen zu langfristigen Internetfragen |
| [RIPE Meetings](https://www.ripe.net/community/) | Routing, Adressierung, Messung und Koordination |
| [DENOG](https://www.denog.de/) und [NANOG](https://nanog.org/) | Backbone-Betrieb, Peering und Störungsberichte |
| [NAF und AutoCon](https://networkautomation.forum/) | Netzautomatisierung, Orchestrierung und Werkzeuge |

Hier findet ihr Spezifikationen und Fragen aus der Praxis. Prüft für jede konkrete Aussage, welche Belege sie tragen.

---

[en-source]: #7f1b79f0c77ca352

<!-- _class: content research -->

# Welche Quelle belegt eure Aussage?

| Was ihr belegt | Was ihr angebt |
|---|---|
| Protokollanforderung | Abschnitt der Spezifikation, Status, Updates und Errata |
| Funktion einer Software | Stelle im Code oder Handbuch, genaue Version |
| Gemessene Verbesserung | Paper, Messdaten und Testbedingungen |
| Ausfall im Betrieb | Störungsbericht des Betreibers |
| Software oder Datensatz | Fundstelle, Version oder Commit, Zugang |
| Abbildung | Daten und Einheiten oder Vorlage und eigene Änderungen |

<div class="sources"><a href="https://advice.writing.utoronto.ca/types-of-writing/literature-review/">University of Toronto, Literature Reviews</a></div>

---

[en-source]: #0df15e3cadf29f97

<!-- _class: content research -->

# Wie gut ist das einzelne Paper?

<div class="paired-notes">
<div><h2>Publikationsort</h2><p>Prüft Tagungsband, Veranstalter, Begutachtungsverfahren und Themenbezug.</p></div>
<div><h2>Paper</h2><p>Beantwortet die Methode die Frage? Trägt der Vergleich die Schlussfolgerung?</p></div>
</div>

Nutzt den Publikationsort, um Arbeiten zu finden. Beurteilt jede Arbeit anhand ihrer Belege.

<div class="sources"><a href="https://advice.writing.utoronto.ca/types-of-writing/literature-review/">University of Toronto, Literature Reviews</a></div>

---

[en-source]: #78c4b74d1cf25915

<!-- _class: content research -->

# Wie findet ihr von einem Paper aus weitere Arbeiten?

Ein passendes Paper ist der Startpunkt. **Rückwärts:** Welche Arbeiten zitiert es? **Vorwärts:** Welche späteren Papers zitieren es?

![width:1040px](assets/de/snowballing.svg)

Das ist **Snowballing**. Prüft die Treffer und haltet jede Runde fest. Kommt eine Runde lang keine passende Arbeit hinzu, endet die Suche.

<div class="sources"><a href="https://scholar.google.com/intl/en/scholar/help.html">Google Scholar: citation search</a></div>

---

[en-source]: #134c6efcbd663c36

<!-- _class: content research -->

# Welche Fragen beantwortet ein Review?

| Art des Reviews | Was Leserinnen und Leser erfahren |
|---|---|
| Scoping Review | Welche Fragen, Methoden und Datensätze das Feld abdeckt |
| Systematisches Review | Was die ausgewählten Belege zu einer eng gefassten Frage aussagen |
| Kritisches oder narratives Review | Warum Autoren ein Konzept unterschiedlich deuten |

Ein systematisches Review legt Suche, Auswahl und Bewertung offen. PRISMA hilft beim Berichten. Eine Metaanalyse fasst die Effektgrößen vergleichbarer Studien zusammen.

Im Kurs nutzt ihr Reviews, um eure eigene Untersuchung einzuordnen.

<div class="sources"><a href="https://jbi-global-wiki.refined.site/space/MANUAL">JBI, Manual for Evidence Synthesis</a> | <a href="https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current">Cochrane Handbook</a> | <a href="https://www.prisma-statement.org/">PRISMA</a></div>


---

[en-source]: #99a14002a1f1ad5f

<!-- _class: content research -->

# Lest ein Paper in mehreren Durchgängen.

| Durchgang | Fokus | Prüffrage |
|---|---|---|
| Orientieren | <span class="nowrap">Abstract und Einordnung</span> | Ist die Arbeit relevant? Welche Fälle fehlen? |
| Verstehen | <span class="nowrap">Methoden und Ergebnisse</span> | Passt die Messgröße zum Konzept? Ist der Vergleich fair? |
| Rekonstruieren | Schlussfolgerung | Sind fehlgeschlagene Läufe sichtbar? Tragen die Schritte die Aussage? |

Notiert vor dem Zitieren die Bedingungen, unter denen der Befund galt.

<div class="sources"><a href="https://advice.writing.utoronto.ca/types-of-writing/literature-review/">University of Toronto, Literature Reviews</a> | <a href="https://svr-sk818-web.cl.cam.ac.uk/keshav/papers/07/paper-reading.pdf">Keshav: How to Read a Paper</a></div>

---

[en-source]: #16ba02d791e18041

<!-- _class: content research -->

# Wie gebt ihr eine fremde Aussage in eigenen Worten wieder?

| Nutzung der Quelle | Darstellung im Paper |
|---|---|
| Zusammenfassen | Relevanter Befund in Kürze, mit Beleg |
| Paraphrasieren | Gedanke in eigenen Worten und eigener Struktur, mit Beleg |
| Wörtlich zitieren | Exakter Wortlaut als Zitat mit genauer Fundstelle |

Einzelne Wörter auszutauschen genügt nicht. Sinn und Einschränkungen des Originals gelten weiterhin.

<div class="sources"><a href="https://advice.writing.utoronto.ca/types-of-writing/literature-review/">University of Toronto, Literature Reviews</a> | <a href="https://advice.writing.utoronto.ca/using-sources/paraphrase/">Toronto: paraphrase and summary</a></div>

---

[en-source]: #bb96259e6663f81f

<!-- _class: content research -->

# Plant Datenzugang und Umgang mit den erhobenen Daten.

| Datenquelle | Was ihr vorab klärt |
|---|---|
| Aktive Netzmessungen | Autorisierte Ziele, Ratenlimits und Abbruchbedingungen |
| Interviews oder identifizierbare Mitschnitte | Einwilligung, Zugriffsschutz und gegebenenfalls Ethikprüfung |
| Gespeicherte Daten | Benötigte Felder, Aufbewahrungsfrist und Löschplan |

<div class="sources"><a href="https://atlas.ripe.net/assets/legal/RIPEAtlasServiceTermsandConditionsV3.4.pdf">RIPE Atlas: measurement terms</a></div>

---

[en-source]: #03ec81a532627f32

<!-- _class: content research -->

# Welches Problem aus dem Netzbetrieb möchtet ihr untersuchen?

Wählt etwas, das ihr an einem Netz verstehen wollt. Nutzt eine eurer Quellen, um daraus eine Frage zu machen, die ihr selbst untersuchen könnt.

Bringt euer vorläufiges Thema und eine offene Frage zur Beratung mit. Wenn eure Gruppe noch nicht steht, könnt ihr allein anfangen.

<div class="sources"><a href="https://mitcommlab.mit.edu/eecs/commkit/thesis-proposal/">MIT: research proposals</a></div>

---

[en-source]: #5de07268f973657f

<!-- _class: day research -->
<!-- footer: "AI5049, Hochschule Fulda | Fr. 13. Nov. | Workshop 2: Versuchsplanung" -->

## <span>Workshop 2</span> <span>Fr. 13. Nov.</span>

# Versuchsplanung

<img class="day-art" src="assets/workshop-paper.svg" alt="">

---

[en-source]: #60e78b211ccf3a8d

<!-- _class: content research -->

# Was wollt ihr zeigen und wie könnt ihr das prüfen?

![width:1000px](assets/de/design-logic.svg)

Ein Trace zeigt den Ablauf unter einer Routingregel. Für den Effekt einer anderen Regel brauchen wir einen Vergleich. Für eine Erreichbarkeitsgarantie bei allen zulässigen Fehlern brauchen wir ein Modell dieser Fehler.

Heute wählt ihr ein Design und legt fest, was der erste Pilotversuch klären soll.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section1/pri1.htm">NIST, experimental design</a> | <a href="https://www.rfc-editor.org/rfc/rfc9110.html#section-14">RFC 9110, range requests</a></div>

---

[en-source]: #d4f80b4d5808dd5f

<!-- _class: content research -->

# Welches Studiendesign passt zu welcher Frage?

| Design | Geeignet für | Herausforderung |
|---|---|---|
| Kontrolliertes Experiment | Wirkung einer gezielten Änderung | Einfluss isolieren, Übertragbarkeit prüfen |
| Beobachtungsstudie | Verhalten unter bestehenden Bedingungen | Auswahl und Störfaktoren |
| Fallstudie | Einen Fall anhand mehrerer Quellen untersuchen | Fallauswahl und Kontext |

Ein Backupplan kann zugleich Last und Verzögerung bestimmen. Prüft Vorhersagen an späteren Beobachtungen. Für eine kausale Aussage variiert die Last bei festem Zeitplan.

<div class="sources"><a href="https://doi.org/10.1214/10-STS330">Shmueli, explanation and prediction</a> | <a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., Experimentation in Software Engineering</a></div>

---

[en-source]: #6f7e58302218fe7e

<!-- _class: content research -->

# Was könnt ihr bei der Untersuchung selbst verändern?

| Verfahren | Was ihr untersuchen könnt | Worauf es ankommt |
|---|---|---|
| Feldmessung | Verhalten im realen Betrieb | Abdeckung und Störfaktoren |
| Testbed / Emulation | Reale Software unter kontrollierten Bedingungen | Realitätsnähe von Hardware und Last |
| Simulation | Skalierung und kontrollierbare Mechanismen | Modellvalidierung |
| Formale Analyse | Was aus dem Modell folgt | Annahmen und Relevanz |

In der Simulation könnt ihr dieselben Pakete durch eine andere Queue schicken. Im Emulator läuft echte Routingsoftware. Ein Mitschnitt zeigt die Last auf dem tatsächlich genutzten Pfad.

<div class="sources"><a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., Experimentation in Software Engineering</a></div>


---

[en-source]: #8648b1b9a9f09e7f

<!-- _class: content research -->

# Welche Garantie geben zwei unabhängige Pfade?

![width:900px](assets/de/core-link-proof.svg)

Jeder physische Link ist eine Kante. Fällt eine Kante aus, bleibt bei laufenden Routern ein Pfad übrig. Ein gemeinsames Leerrohr kann beide Links zugleich außer Betrieb setzen.

Der Graph beweist Konnektivität im angenommenen Fehlermodell. Für die Konvergenzzeit braucht ihr eine Uhr und eine Beobachtung im laufenden Netz.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4202.html">RFC 4202, shared risk link groups</a></div>

---

[en-source]: #6acd2d37e1dbc668

<!-- _class: content research -->

# Betreiber kennen Abhängigkeiten, die in der Konfiguration fehlen.

Benson und Kollegen fragten Betreiber von fünf Netzen, ob ihre Maße für Routingkomplexität die tatsächlichen Schwierigkeiten erfassten.

1. Fragt nach einer konkreten Entscheidung und ihren Gründen.
2. Kennzeichnet wiederkehrende Themen und sucht widersprechende Berichte.
3. Gebt an, wer teilgenommen hat und wessen Erfahrungen die Studie abbildet.

<div class="sources"><a href="https://www.usenix.org/legacy/event/nsdi09/tech/full_papers/benson/benson.pdf">Benson, Akella &amp; Maltz, NSDI 2009</a> | <a href="https://doi.org/10.1136/fmch-2018-000057">DeJonckheere &amp; Vaughn, semi-structured interviews</a></div>

---

[en-source]: #7c3293833a58255f

<!-- _class: content research -->

# Wie ist euer Ergebnis zustande gekommen?

| Studienart | Entscheidende Angaben |
|---|---|
| Experiment | Treatment, Vergleichsbasis, Einheit, Reset, Ergebnisgröße und Abbruchregel |
| Messung | Messpunkte, Zeitraum, Abdeckung und fehlende Datensätze |
| Interviews | Teilnehmerauswahl, Leitfragen, Kodierung und Widersprüche |
| Formale Analyse | Modell, Eigenschaft, Annahmen und ausgeschlossene Verhaltensweisen |

<div class="sources"><a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., Experimentation in Software Engineering</a> | <a href="https://ocw.mit.edu/courses/15-347-doctoral-seminar-in-research-methods-i-fall-2004/ad43d6c188cd35c73baabddbcfe5d6bb_assignment_2.pdf">MIT: research critique</a></div>

---

[en-source]: #c0bced2eca917582

<!-- _class: content research -->

# Ground Truth: Wann begann der Paketverlust?


| Anhaltspunkt | Ereignis | Uhrzeit |
|---|---|---:|
| Log der Fehlerinjektion | Fehler angefordert | 12,000 s |
| Unabhängige Referenz | Erstes verlorenes Referenzpaket | 12,050 s |
| Detektor | Alarm gemeldet | 14,300 s |

**Gemessene Verzögerung: 14,300 − 12,050 = 2,25 s.**

Als Ground Truth dient hier der erste unabhängig beobachtete Paketverlust. Bei 100 ms zwischen Referenzpaketen kann die Störung bis zu 100 ms früher begonnen haben. Beide Uhren müssen synchronisiert sein.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section1/pri1.htm">NIST, experimental design</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #41fd0b9811fe6ef9

<!-- _class: content research -->

# Im Experiment variieren wir einen Faktor unter vergleichbaren Bedingungen.

| Begriff | Im Downloadexperiment |
|---|---|
| Faktor | Die variierte Anfragestrategie |
| Faktorstufen | Eine Anfrage oder mehrere parallele Anfragen |
| Treatment | Die einem vollständigen Transfer zugewiesene Strategie |
| Versuchseinheit | Ein unabhängig zurückgesetzter Lauf |

Stimmt Last und Startzustand ab. Lost die Reihenfolge aus, damit ein warmer Cache nicht systematisch die zweite Strategie begünstigt.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm">NIST, blocking and randomization</a></div>

---

[en-source]: #ffac3b48c0f428eb

<!-- _class: content research -->

# Welche Läufe gehören zusammen? In welcher Reihenfolge laufen sie?


| Block: Cachezustand und Last | Erster Lauf | Reset | Zweiter Lauf |
|---|---|---|---|
| Kalter Cache, geringe Last | B | Geprüft | A |
| Warmer Cache, geringe Last | A | Geprüft | B |
| Kalter Cache, hohe Last | A | Geprüft | B |

Bei der **Blockbildung** vergleichen wir A und B bei gleichem Cachezustand und gleicher Last. Innerhalb jedes Blocks losen wir die Reihenfolge aus (**Randomisierung**).

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm">NIST: blocking and randomization</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #9b69eb6ecf96a042

<!-- _class: content research -->

# Lag der Unterschied am Client oder an der Last?

| Design | Was folgt daraus? |
|---|---|
| A nur auf ruhenden Hosts, B nur unter Last | Methode und Last ändern sich gemeinsam. Das nennt man **Konfundierung**. |
| Beide Methoden bei jeder Last | A und B unter gleicher Last vergleichen. |

Hängt die schnellere Methode von der Last ab, liegt eine Wechselwirkung vor.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm">NIST, blocking and randomization</a></div>

---

[en-source]: #75f38a46c3e1b4f6

<!-- _class: content research -->

# Tausend Durchsatzwerte können aus einem einzigen Download stammen.

![height:200px](assets/de/research-units.svg)

Die Messwerte eines Laufs teilen sich Verbindung, Last und Cachezustand. Für Streuung zwischen Läufen braucht ihr neue Läufe. Für Streuung zwischen Hosts braucht ihr mehrere Hosts.

<div class="sources"><a href="https://doi.org/10.2307/1942661">Hurlbert (1984), pseudoreplication</a> | <a href="https://kar.kent.ac.uk/33611/">Kalibera & Jones: rigorous benchmarking</a></div>

---

[en-source]: #23c0d77102ba669b

<!-- _class: content research -->

# Bei geringer Last ist A schneller, bei hoher Last B.

![height:230px](assets/de/download-interaction.svg)

Geringe Last: A − B = 10 − 16 = −6 s. Hohe Last: 30 − 20 = +10 s. Die **Wechselwirkung** beträgt 16 s. Das faktorielle Design testet jeden Client bei jeder Last, mit Reset vor jedem Lauf.

<div class="synthetic-label">Synthetisches Beispiel.</div>

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm">NIST, blocking and randomization</a> | <a href="https://www.itl.nist.gov/div898/handbook/pri/section2/pri212.htm">NIST: interactions</a></div>

---

[en-source]: #da5ff89ecc3d6ce0

<!-- _class: content research -->

# Eine Ablation misst den Beitrag einer einzelnen Komponente.

| Änderung am Downloadclient | Frage |
|---|---|
| Wiederholungsversuche im selben Client ein- und ausschalten | Was tragen Wiederholungsversuche bei? |
| Client durch einen parallelen Downloader ersetzen | Was bewirken sämtliche Änderungen zusammen? |

Spielt in der Ablation dieselbe Last und dieselben Unterbrechungen ein.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm">NIST, blocking and randomization</a></div>

---

[en-source]: #41348ca2b00b0c42

<!-- _class: content research -->

# Legt die Fehlerkategorien vor dem Methodenvergleich fest.

| Ausgang | Bestandteil |
|---|---|
| Korrekte Datei empfangen | Abschlusszeit und Prüfsumme |
| Timeout beim Transfer | Fehler und Beobachtungsfrist |
| Prüfsumme weicht ab | Falsche Ausgabe |
| Zeitmessung oder Reset fehlgeschlagen | Fehlende Messung oder ungültiger Startzustand |

Ein Client-Timeout ist ein Ergebnis. Bei kaputter Uhr fehlt der Messwert. Beides gehört ins Versuchsprotokoll.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section1/pri1.htm">NIST, experimental design</a></div>

---

[en-source]: #7ad6ae71b0009ae5

<!-- _class: content research -->

# Ein Pilotversuch prüft, ob die geplante Messung funktioniert.

| Prüfung | Befund und nächster Schritt |
|---|---|
| Smoke-Test | Einen vollständigen Fall vor der Datenerhebung durchspielen |
| Kalibrierung | 100 ms bekannte Verzögerung injizieren und Abweichungen prüfen |
| Beobachtereffekt | Mit und ohne CPU-Logging vergleichen |
| Ergebnis und Reset | Datei prüfen und den vorgesehenen Cachezustand wiederherstellen |
| Machbarkeit | Studie eingrenzen, wenn die Laufzeit nicht ausreicht |

Wenn Prüfung und Reset funktionieren, schreibt den Ablauf fest. Der Methodenvergleich folgt in der Hauptstudie.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section1/pri1.htm">NIST, experimental design</a></div>

---

[en-source]: #3574a2a260907dc8

<!-- _class: content research -->

# Wie viele unabhängige Läufe braucht ihr?

| Planungsentscheidung | Grundlage |
|---|---|
| Kleinster relevanter Unterschied | Betrieblicher Bedarf vor Kenntnis der Ergebnisse |
| Erwartete Streuung | Pilot oder einschlägige frühere Messungen |
| Unabhängige Wiederholungen | Gewünschte Genauigkeit und verfügbare Laufzeit |
| Abbruchregel | Fester Plan statt „bis A gewinnt“ |

Häufigeres Abtasten während eines Downloads liefert weiterhin nur eine Abschlusszeit.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm">NIST, confidence limits</a> | <a href="https://www.itl.nist.gov/div898/handbook/ppc/section3/ppc333.htm">NIST: sample size</a></div>

---

[en-source]: #bb034230ce25d6e0

<!-- _class: content research -->

# Eine genauere Schätzung braucht mehr unabhängige Paare.


Standardabweichung der Paardifferenzen im Pilot: **4 s**. Gewünschte Fehlerspanne im 95-%-Intervall: **±2 s**.

$$n \approx (1.96 \times 4 / 2)^2 \approx 16\text{ unabhängige Paare}$$

**16 Paare × 4 Minuten ≈ 64 Minuten**, zuzüglich Einrichtung und Fehlläufe.

Bei kleinem Pilotversuch oder schief verteilten Differenzen kann die Näherung unzuverlässig sein.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm">NIST, confidence limits</a> | <a href="https://www.itl.nist.gov/div898/handbook/ppc/section3/ppc333.htm">NIST: precision and sample size</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #6e3e8b9a9316f75b

<!-- _class: content research -->

# Eine Präregistrierung hält den Plan vor der Hypothesenprüfung fest.

| Vorab festlegen | Zweck |
|---|---|
| Frage, Zielgröße und Vergleich | Aussage prüfbar machen |
| Einheiten, Stichprobengröße und Reihenfolge | Wiederholungen und Abbruchregel festlegen |
| Ausschlüsse und Auswertung | Auch unbequeme Ergebnisse sichtbar halten |
| Geltungsbereich und erwartete Fehlerfälle | Grenzen der Schlussfolgerung benennen |

Bei einer **Präregistrierung** haltet ihr nach dem Pilotversuch fest, wie ihr die Hypothese testen wollt. Begründet spätere Änderungen.

<div class="sources"><a href="https://www.cos.io/initiatives/prereg">Center for Open Science, preregistration</a> | <a href="https://doi.org/10.1073/pnas.1708274114">Nosek et al.: preregistration (2018)</a></div>

---

[en-source]: #2ca86c28653378c7

<!-- _class: content research -->

# Validität hat vier Dimensionen.

| Typ | Frage | Beispiel für eine Gefährdung |
|---|---|---|
| Konstruktvalidität | Erfasst das Maß das gemeinte Konzept? | DNS-Erfolg als Maß für HTTP-Verfügbarkeit |
| Interne Validität | Lässt sich die Ursache isolieren? | Nur eine Methode läuft auf einem belasteten Host |
| Externe Validität | Ist das Ergebnis auf andere Umgebungen übertragbar? | Eine Topologie soll für alle Netze stehen |
| Statistische Validität | Tragen die Daten den statistischen Schluss? | Abhängige Stichproben gelten als unabhängig |

Prüft alle vier Dimensionen. Hohe Präzision allein garantiert keine gültige Aussage.

<div class="sources"><a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., Experimentation in Software Engineering</a></div>

---

[en-source]: #9285a29a6699651c

<!-- _class: content research -->

# Welche Validitätsprüfung passt zur Studie?

| Untersuchung | Passende Belege |
|---|---|
| Kontrollierter Vergleich | Faire Baseline, unabhängige Läufe, Unsicherheit |
| Betreiberinterviews | Teilnehmende, Kodierung und widersprechende Aussagen |
| Formale Analyse | Annahmen, Beweisschritte und Prüfung von Grenzfällen |

Pakete desselben Vorfalls in Training und Test verraten dem Modell Testinformationen. Haltet ganze Vorfälle für neue Fehlertests zurück. Ein separater Standort prüft die Übertragbarkeit.

<div class="sources"><a href="https://scikit-learn.org/stable/modules/cross_validation.html#cross-validation-iterators-for-grouped-data">Grouped cross-validation</a> | <a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., Experimentation in Software Engineering</a> | <a href="https://www2.sigsoft.org/EmpiricalStandards/">ACM SIGSOFT: empirical standards</a></div>

---

[en-source]: #caf52da0c43c4ded

<!-- _class: content research -->

# Liefert eure Studie die nötigen Belege?

Testet eine Messung, einen Vergleich oder einen Beweisschritt aus eurem Projekt. Was könnte euer Ergebnis noch erklären?

Gebt euren Plan reihum an die nächste Gruppe. Überarbeitet ihn anhand des wichtigsten Einwands oder erklärt, warum ihr bei eurer Entscheidung bleibt.

---

[en-source]: #72996aa99f66dafa

<!-- _class: content research -->

# Was hat euch der erste Versuch über eure Methode verraten?

Bringt zum Analyseworkshop die Daten eures ersten Vergleichs oder die Schritte eurer Herleitung mit. Seid ihr stecken geblieben, zeigt uns die erste schwierige Stelle und was ihr versucht habt.

Was würdet ihr an eurer Methode beibehalten oder ändern? Die Vorbereitung wird nicht gesondert benotet.

---

[en-source]: #f09bbd4f2c1493f3

<!-- _class: day research -->
<!-- footer: "AI5049, Hochschule Fulda | Fr. 27. Nov. | Workshop 3: Datenanalyse und wissenschaftliche Argumentation" -->

## <span>Workshop 3</span> <span>Fr. 27. Nov.</span>

# Datenanalyse <span class="nowrap">und Argumentation</span>

<img class="day-art" src="assets/workshop-paper.svg" alt="">

---

[en-source]: #13cf7cb1163d31b8

<!-- _class: content research -->

# Vier schnelle Downloads, insgesamt trotzdem mehr Wartezeit.

![width:1000px](assets/de/download-distribution.svg)

Jeder Punkt steht für einen Download derselben Datei. In vier der fünf synthetischen Paare ist A schneller. Der fünfte Download dauert bei A so lange, dass B insgesamt früher fertig ist.

Was sagen diese fünf Paare über den nächsten Download aus? Das ist heute auch die Frage an eure eigene Arbeit: Welche Aussage tragen eure Belege und was bleibt offen?

---

[en-source]: #29c112c3b2180827

<!-- _class: content research -->

# Jede Spalte vergleicht zwei Transfers unter gleichen Bedingungen.


Pro Paar messen wir dieselbe Datei in Sekunden: eine Anfrage (A) oder parallele Teilanfragen (B).

| Paar | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| A | 11 | 12 | 10 | 13 | 54 |
| B | 17 | 18 | 16 | 17 | 18 |

Vergleicht senkrecht die Methoden und waagerecht die Streuung zwischen Läufen.

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #595259bc0baeb558

<!-- _class: content research -->

# Wie lange dauert ein Download im Durchschnitt?


Das **arithmetische Mittel** für $n$ Downloadzeiten $x_1,\ldots,x_n$ gilt:

$$\bar{x}=\frac{1}{n}\sum_{i=1}^{n}x_i$$

**Methode A:**

$$\bar{x}_A=\frac{11+12+10+13+54}{5}=20\ \mathrm{s}$$

Eine zusätzliche Sekunde in einem beliebigen Lauf erhöht diesen Mittelwert um 0,2 s.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm">NIST: mean and median</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #3519b1a5862d32bb

<!-- _class: content research -->

# Der Median liegt in der Mitte der sortierten Beobachtungen.


Sortiert die Zeiten: <span class="math-phrase">$x_{(1)}\le\cdots\le x_{(n)}$.</span>

$$\widetilde{x}=\begin{cases}x_{((n+1)/2)}, & n\text{ ungerade}\\[4pt]\dfrac{x_{(n/2)}+x_{(n/2+1)}}{2}, & n\text{ gerade}\end{cases}$$

**Fünf Läufe:** 10, 11, **12**, 13, 54 s. **Vier Läufe:** 10, 11, 12, 13 s → (11 + 12) / 2 = **11,5 s**.

Ersetzen wir 54 durch 540 s, bleibt der Median bei 12 s. Der Mittelwert steigt auf 117,2 s.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm">NIST: mean and median</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #fcd08448491bdd54

<!-- _class: content research -->

# Paardifferenzen vergleichen Methoden unter denselben Bedingungen.

| Synthetisches Paar | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| A − B, s | −6 | −6 | −6 | −4 | +36 |

Ordnet die Läufe nach Paar-ID. Im ersten Paar gilt $d_1=11-17=-6$ s: A ist sechs Sekunden schneller. Im fünften ist B schneller.

$$\bar d=\frac{1}{n}\sum_{i=1}^{n}d_i=\bar x_A-\bar x_B=20-17.2=+2.8\ \mathrm{s}$$

Der Median der Differenzen beträgt −6 s. In vier von fünf Paaren ist A schneller.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm">NIST, measures of location</a> | <a href="https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm">NIST: paired observations</a></div>

---

[en-source]: #c1da70574782ff50

<!-- _class: content research -->

# Beim Median kommt es darauf an, wann wir die Differenz bilden.


**Median der Paardifferenzen:**

$$\operatorname{median}(-6,-6,-6,-4,36)=-6\ \mathrm{s}$$

**Differenz der beiden Mediane:**

$$\operatorname{median}(A)-\operatorname{median}(B)=12-17=-5\ \mathrm{s}$$

Die mittlere Position unter den Paardifferenzen liegt bei −6 s. Die Differenz separater Mediane verliert die Paarung.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm">NIST, measures of location</a> | <a href="https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm">NIST: paired observations</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #b48bcca6d60110aa

<!-- _class: content research -->

# Ein Lauf kann den Vergleich umkehren.


| Deskriptive Sensitivitätsprüfung | Mittelwert A − B |
|---|---:|
| Alle fünf Paare | +2,8 s |
| Nur die ersten vier Paare | −5,5 s |

Das Vorzeichen wechselt. Prüft Logs und Bedingungen des fünften Laufs.

Ein langsamer Download bleibt in der Analyse. Schließt Messfehler nur nach der vorab festgelegten Regel aus und dokumentiert den Grund.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda35h.htm">NIST, outlier detection</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #350e51738e3ab56e

<!-- _class: content research -->

# Für welche Transfers soll die Antwort gelten?

| Begriff | Im Downloadvergleich |
|---|---|
| Grundgesamtheit | Die Transfers, über die wir etwas aussagen wollen |
| Zielgröße | Ihre mittlere Differenz der Abschlusszeiten (A minus B) |
| Schätzwert | +2,8 s über die fünf beobachteten Paare |

Für eine Verallgemeinerung müssen die Paare repräsentativ sein. Eine Aussage zur Verfügbarkeit braucht auch die Fehlversuche.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm">NIST: confidence limits</a></div>

---

[en-source]: #06afebc8d1e5f36b

<!-- _class: content research -->

# Ist der Download gescheitert oder fehlt nur die Zeitmessung?

| Beobachtung | Was zählt für die Auswertung? |
|---|---|
| Datei nach 60 s unvollständig | Frist verfehlt |
| Zeitmessung defekt | Abschlusszeit unbekannt |
| Prüfsumme weicht ab | Datei fehlerhaft, auch bei abgeschlossenem Transfer |
| Cache-Reset fehlgeschlagen | Ungültiger Startzustand mit Begründung |

Behaltet die Lauf-IDs. Gepaarte Zeiten setzen zwei abgeschlossene Transfers voraus. Die Erfolgsquote bis zur Frist zählt alle zulässigen Versuche, auch Timeouts. Gebt beide Nenner an.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda35h.htm">NIST: outliers</a></div>

---

[en-source]: #ad19e7e11b53f25c

<!-- _class: content research -->

# Wie stark streuen die Werte und ihr Mittel?

Für $n>1$ Paardifferenzen $d_i$ mit Stichprobenmittel $\bar d$ gilt:

$$s_d=\sqrt{\frac{\sum_{i=1}^{n}(d_i-\bar d)^2}{n-1}}\qquad
\widehat{\mathrm{SE}}(\bar d)=\frac{s_d}{\sqrt n}$$

| Größe | Bedeutung | Unsere fünf Paare |
|---|---|---:|
| Standardabweichung $s_d$ | Streuung der einzelnen Differenzen | 18,6 s |
| Standardfehler $s_d/\sqrt n$ | Geschätzte Unsicherheit des Mittelwerts | 8,3 s |

Annahme: unabhängige Paare mit gleicher, endlicher Varianz. Mehr Paare präzisieren den Mittelwert. Einzelne Downloads können weiter stark streuen.

<div class="synthetic-label">Synthetische gepaarte Daten.</div>

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm">NIST: uncertainty of the mean</a></div>

---

[en-source]: #9c8eb45526c16022

<!-- _class: content research -->

# Was bedeuten die 95 Prozent beim Konfidenzintervall?

![width:850px](assets/de/research-intervals.svg)

Jede Linie zeigt das Intervall aus einer anderen Stichprobe. Der tatsächliche Wert bleibt gleich. Unter den Modellannahmen enthalten langfristig rund 95 % dieser Intervalle den Mittelwert.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm">NIST, confidence limits</a></div>


---

[en-source]: #2d5ddaff32c35cec

<!-- _class: content research -->

# Dieses Konfidenzintervall setzt unabhängige Paare voraus.

Berechnet je Paar <span class="math-phrase">$d_i=x_{A,i}-x_{B,i}$.</span> Die $n$ Differenzen seien unabhängige Ziehungen aus derselben Normalverteilung.

$$\bar d \pm t_{0.975,n-1}\frac{s_d}{\sqrt n}$$

Das Intervall liegt um den Mittelwert <span class="math-phrase">$\bar d$.</span> Die Fehlerspanne ist der Standardfehler $s_d/\sqrt n$ mal dem kritischen <span class="math-phrase">$t$-Wert</span> mit $n-1$ Freiheitsgraden.

Bei diesen fünf synthetischen Paaren lässt ein extrem langsamer Download an der Normalverteilung zweifeln.

<div class="sources">Quellen: <a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm">NIST, Confidence Limits for the Mean</a>, <a href="https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2106.pdf">NIST TN 2106, paired comparisons</a>. Synthetisches Downloadbeispiel.</div>

---

[en-source]: #ed48b47ad427f48b

<!-- _class: content research -->

# Mehr Wiederholungen beheben keinen systematischen Messfehler.

![width:1040px](assets/de/research-bias.svg)

Stoppt die Uhr beim ersten Byte, können viele Läufe diesen Zeitpunkt präzise schätzen. Die Wartezeit bis zur vollständigen Datei bleibt trotzdem ungemessen.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda35h.htm">NIST, outlier detection</a></div>

---

[en-source]: #5817b8d60f8b25a4

<!-- _class: content research -->

# Wie ungewöhnlich sind die Daten unter der Nullhypothese?

**Nullhypothese:** Im Mittel sind beide Methoden gleich schnell.

Angenommen, die Nullhypothese und das Modell stimmen. Wie wahrscheinlich wäre dann ein mindestens so extremes Testergebnis in eine der beiden Richtungen? Das ist der **zweiseitige p-Wert**.

Gebt auch den Zeitunterschied in Sekunden an. Daran lässt sich ablesen, wie groß der Unterschied im Betrieb wäre.

<div class="sources"><a href="https://doi.org/10.1080/00031305.2016.1154108">ASA: interpreting p-values</a></div>


---

[en-source]: #e1d5d75c6fb68cb1

<!-- _class: content research -->

# Ein nicht signifikantes Ergebnis belegt keine Äquivalenz.

Beide Intervalle enthalten null. Für Nutzer wären 5 s Unterschied relevant. Welches Intervall lässt einen so großen Effekt noch zu?

| Beispiel für ein 95-%-Intervall, A minus B | Deutung |
|---|---|
| −30 bis +30 s | Beide Methoden könnten jeweils deutlich schneller sein |
| −1 bis +1 s | Effekte ab 5 s liegen außerhalb des Intervalls |

Legt beide Äquivalenzgrenzen vorab fest. Die Daten müssen Effekte jenseits beider Grenzen ausschließen. Ein breites Intervall lässt die Frage offen.

<div class="sources"><a href="https://doi.org/10.1177/1948550617697177">Lakens (2017), equivalence tests</a></div>

---

[en-source]: #001768b480feb910

<!-- _class: content research -->

# Mehrere Tests erhöhen die Chance auf einen falsch positiven Befund.

Zehn unabhängige Tests, alle Nullhypothesen wahr: Bei 5 % je Test liegt die Wahrscheinlichkeit für mindestens einen Fehlalarm bei <span class="math-phrase">$1-0.95^{10}$,</span> also rund 40 %.

| Vor der Studie | Im Bericht |
|---|---|
| Hauptvergleich festlegen | Widersprechende Ergebnisse aufnehmen |
| Abbruchregel und Mehrfachtests planen | Abweichungen erklären |

Bonferroni setzt die Schwelle pro Test auf 0,05 / 10. Das Gesamtrisiko bleibt bei höchstens 5 %, auch bei abhängigen Tests.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm">NIST, multiple comparisons</a> | <a href="https://doi.org/10.1080/00031305.2016.1154108">ASA: interpreting p-values</a></div>

---

[en-source]: #8d4b84f1b885c48b

<!-- _class: content research -->

# Warum wurde HTTP während des Backups langsamer?

Während des Backups steigt die Router-CPU von 20 auf 90 %. Die HTTP-Antwortzeit steigt von 20 auf 200 ms.

![width:880px](assets/de/causal-alternatives.svg)

Sind CPU und Link ausgelastet, kann die CPU HTTP-Laufzeiten vorhersagen. Eine schnellere CPU beseitigt aber keine volle Link-Queue.

<div class="synthetic-label">Synthetisches Beispiel.</div>

<div class="sources"><a href="https://doi.org/10.1214/10-STS330">Shmueli, explanation and prediction</a></div>

---

[en-source]: #f36c8c3f29aaeea0

<!-- _class: content research -->

# Bremst die CPU oder der Backupverkehr?

Messt zuerst ohne Backup und zusätzliche CPU-Last. Schickt bei jedem Test dieselben HTTP-Anfragen.

| Test | Konstant halten |
|---|---|
| CPU belasten, ohne Backupverkehr | Linklast und Routing |
| Backup bei geringer CPU-Last | HTTP-Anfragerate und Route |
| Beides kombinieren | Dieselben Einstellungen für CPU und Verkehr |

Messt CPU-Last, Warteschlangen und HTTP-Antwortzeit. Könnt ihr die CPU nicht getrennt belasten, bleibt ihr Anteil offen.

---

[en-source]: #2e8d2bd1d461fd23

<!-- _class: content research -->

# Sind 2,8 Sekunden Unterschied im Betrieb wichtig?

Die **Effektgröße** beschreibt hier den Zeitunterschied: A brauchte in unseren fünf Paaren im Mittel 2,8 s länger als B. Ob das wichtig ist, hängt vom Ziel ab.

| Anforderung | Was ihr auswertet |
|---|---|
| Lieferung binnen 30 s | Anteil fristgerechter Abschlüsse, Fehlversuche im Nenner |
| Gesamte Wartezeit minimieren | Mittlere Downloadzeit und Behandlung von Timeouts |
| Fehlerhafte Dateien vermeiden | Jede gelieferte Datei mit der Referenzprüfsumme vergleichen |

Legt die Priorität fest, bevor ihr wisst, welche Metrik eure Methode begünstigt.

<div class="sources"><a href="https://doi.org/10.3389/fpsyg.2013.00863">Lakens (2013), effect sizes</a></div>

---

[en-source]: #11a40080445fffe1

<!-- _class: content research -->

# Interviews lassen sich vergleichen, ohne ihren Kontext zu verlieren.

Ein **Code** kennzeichnet eine Textstelle, etwa „Ein zweiter Operator prüft die Änderung“.

| Blick in die Framework-Matrix | Frage an die Daten |
|---|---|
| Spalte eines Codes | Wer beschreibt dieselbe Praxis? Wer berichtet eine Ausnahme? |
| Zeile einer Person | Welche weiteren Aussagen dieser Person erklären die Entscheidung? |

Jede Zelle fasst eine Aussage zusammen und verweist auf die Originalstelle.

<div class="sources"><a href="https://doi.org/10.1186/1471-2288-13-117">Gale et al., the framework method</a></div>

---

[en-source]: #b035b757402f7634

<!-- _class: content research -->

# Der Ergebnisteil berichtet Befunde. Die Diskussion ordnet sie ein.

| Teil des Papers | Inhalt |
|---|---|
| Ergebnisse | Befunde, Beobachtungen, Stichproben, Einheiten und Unsicherheit |
| Diskussion | Deutung, Bezug zur Literatur und alternative Erklärungen |
| Grenzen | Was könnte den Befund verzerren? Für welche Fälle gilt er? |

„A war in vier von fünf Paaren schneller“ gehört in die Ergebnisse. Was bedeutet der eine lange Download für die Nutzer? Das diskutiert ihr anschließend.

<div class="sources"><a href="https://mitcommlab.mit.edu/eecs/commkit/journal-article-results/">MIT Communication Lab, Results</a></div>


---

[en-source]: #c3e517af10720d30

<!-- _class: content research -->

# Eine Abbildung muss auch in einer Paper-Spalte lesbar sein.

Exportiert in der endgültigen Größe. Beschriftet Achsen mit Größen und Einheiten. Unterscheidet Reihen auch in Graustufen. Nennt die Quelldaten in der Bildunterschrift.

<div class="sources"><a href="https://mitcommlab.mit.edu/eecs/commkit/journal-article-results/">MIT Communication Lab, Results</a></div>

---

[en-source]: #9e96ef71ca19689d

<!-- _class: content research -->

# Was könnt ihr aus euren Ergebnissen schließen?

Wählt eine Abbildung, Tabelle oder Herleitung. Zeigt, auf welchen Daten oder Annahmen sie beruht. Was bleibt offen?

Gebt das Beispiel an die nächste Gruppe. Formuliert nach der Rückmeldung eure Aussage und eine Bedingung, die ihr noch prüfen wollt.

Die Frist für die Gruppenwahl findet ihr im Terminplan.

---

[en-source]: #d238ad7d4e0a7c43

<!-- _class: day research -->
<!-- footer: "AI5049, Hochschule Fulda | Fr. 11. Dez. | Workshop 4: Projektergebnisse auswerten" -->

## <span>Workshop 4</span> <span>Fr. 11. Dez.</span>

# Projektergebnisse auswerten

Forecasting, Control Loops und Agents<br>Belege und Grenzen der Ergebnisse<br>Vorbereitung der Erstfassung

<img class="day-art" src="assets/workshop-paper.svg" alt="">

---

[en-source]: #12a21bc28a3eccf9

<!-- _class: content research -->

# Hält das Ergebnis auch bei anderer Last?

| Test | Was sich ändert | Frage aus dem Netzbetrieb |
|---|---|---|
| Sensitivität | Eine Einstellung variieren | Wie ändert sich der Prognosefehler mit dem Zeithorizont? |
| Ablation | Eine Komponente weglassen | Wie groß ist der Fehler ohne das Kalendermerkmal? |
| Transfer | Die Einsatzumgebung | Funktioniert die Policy in einem anderen Netz? |

Für Forecasts, Control Loops und Agenten gilt dieselbe Frage: Was passiert, wenn sich die Bedingungen ändern? Wählt für euer Projekt eine Bedingung, von der euer Ergebnis abhängt. Wie könnt ihr das prüfen?

<div class="sources"><a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., experimental evaluation</a></div>

---

[en-source]: #7e3dd6667076fc9a

<!-- _class: content research -->

# Wie gut ist die Prognose? Wie gut ist die Entscheidung danach?

![width:1040px](assets/de/prediction-action.svg)

**Forecast Origin:** Wann erstellen wir die Prognose? **Forecast Horizon:** Wie weit schauen wir voraus? Eine Sekunde Vorlauf reicht für eine fünfsekündige Routingänderung nicht. Prüft Prognosefehler, Laufzeit und Paketverlust getrennt.

<div class="sources"><a href="https://otexts.com/fpp3/tscv.html">Hyndman & Athanasopoulos, temporal evaluation</a></div>


---

[en-source]: #55f468f1d9e6a6c5

<!-- _class: content research -->

# Welche früheren Messwerte helfen bei der Prognose?

| Verfahren | Wie entsteht die nächste Prognose? |
|---|---|
| Persistenz | Letzten Messwert übernehmen, wenn sich die Last kaum ändert |
| Saisonal-naiv | Wert aus dem vorigen Zyklus nehmen, etwa vom letzten Montagmittag |
| Exponentielle Glättung | Bisherige Schätzung um einen Teil des letzten Fehlers korrigieren |
| ARIMA | Frühere Werte und Fehler nutzen, bei Bedarf Differenzen bilden |

Glättungsmodelle können auch Trends und saisonale Muster abbilden. Mit ARIMA lässt sich etwa beschreiben, wie eine Lastspitze abklingt.

<div class="sources"><a href="https://otexts.com/fpp3/tscv.html">Hyndman & Athanasopoulos, temporal evaluation</a> | <a href="https://otexts.com/fpp3/exponential-smoothing.html">Hyndman &amp; Athanasopoulos, exponential smoothing</a> | <a href="https://otexts.com/fpp3/arima.html">ARIMA models</a></div>


---

[en-source]: #7ee4635c66d0ac4b

<!-- _class: content research -->

# Wie schnell reagiert die Prognose auf neue Messwerte?

Die neue Last $y_t$ weicht vom bisherigen Schätzwert $L_{t-1}$ ab. Bei der exponentiellen Glättung übernehmen wir den Anteil $\alpha$ dieser Abweichung:

$$L_t=L_{t-1}+\alpha(y_t-L_{t-1}),\qquad 0<\alpha\leq1$$

Bei $\alpha=1$ zählt nur der neueste Messwert. Ein kleines $\alpha$ dämpft kurze Spitzen, reagiert aber langsamer auf anhaltende Last.

<div class="sources"><a href="https://otexts.com/fpp3/exponential-smoothing.html">Hyndman &amp; Athanasopoulos, exponential smoothing</a></div>


---

[en-source]: #a6b90b777efafddf

<!-- _class: content research -->

# Lineare Regression legt eine Gerade durch die Punktwolke.

| Linklast jetzt (Mbit/s) | 40 | 50 | 60 |
|---|---:|---:|---:|
| Eine Sekunde später (Mbit/s) | 45 | 50 | 61 |

**Gerade anpassen.** Die Methode der kleinsten Quadrate wählt Achsenabschnitt und Steigung so, dass die Summe der quadrierten Fehler möglichst klein ist.

**Last vorhersagen.** Für diese Daten lautet die Prognose <span class="math-phrase">$12 + 0{,}8x$.</span> Bei aktuell 50 Mbit/s ergibt das 52 Mbit/s für die nächste Sekunde. Gemessen wurden 50.

<div class="sources"><a href="https://otexts.com/fpp3/regression.html">Hyndman &amp; Athanasopoulos, Time series regression</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>


---

[en-source]: #fa1cff631df47978

<!-- _class: content research -->

# Ridge-Regression hilft, wenn Eingaben fast gleich verlaufen.

Sind zwei Lastwerte gleich, liefern die Gewichte (3, −2) und (½, ½) dieselbe Prognose. Die Summe ihrer Quadrate beträgt einmal 13 und einmal ½.

$$\underbrace{\sum_t (y_t-\hat y_t)^2}_{\text{Trainingsfehler}} + \lambda\,\underbrace{\sum_j w_j^2}_{\text{Strafterm}}$$

Bei $\lambda=0$ gilt die Methode der kleinsten Quadrate. Ein positives $\lambda$ bevorzugt bei gleichem Fehler die kleineren Gewichte.

Skaliert die Eingaben mit den Trainingsdaten. Der Achsenabschnitt bleibt ohne Strafe. Vergleicht die Werte für $\lambda$ im späteren Validierungszeitraum.

<div class="sources"><a href="https://scikit-learn.org/stable/modules/linear_model.html#ridge-regression-and-classification">scikit-learn, Ridge regression</a></div>


---

[en-source]: #1033c134eaedd2c6

<!-- _class: content research -->

# Beim Boosting korrigiert jeder Baum die bisherige Prognose.

Der Mittelwert der drei Zielwerte ist **52 Mbit/s**. Zieht ihn von jedem Zielwert ab. An diesen Fehlern lernt der erste Baum.

| Verzweigung nach aktueller Last | Fehler (Mbit/s) | Mittlere Korrektur |
|---|---|---:|
| Bis 55 Mbit/s | 45 − 52, 50 − 52 | −4,5 Mbit/s |
| Über 55 Mbit/s | 61 − 52 | +9 Mbit/s |

Bei 60 Mbit/s gilt der zweite Zweig. Mit Lernrate 0,5 ergibt sich <span class="math-phrase"><strong>52 + 0,5 × 9 = 56,5 Mbit/s</strong>.</span> Der nächste Baum lernt aus den verbleibenden Fehlern.

<div class="sources"><a href="https://scikit-learn.org/stable/modules/ensemble.html#gradient-boosting">scikit-learn, Gradient boosting</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>


---

[en-source]: #8df0bd1e7fafb120

<!-- _class: content research -->

# Wie lernt ein neuronales Netz eine Lastschwelle?

Ein Neuron in der verdeckten Schicht zieht von der aktuellen Last $x$ eine Schwelle ab. Negative Werte setzt es auf null. Diese Funktion heißt **ReLU**.

$$h=\max(0,x-50) \qquad \hat y=50+0{,}8h$$

Bei 60 Mbit/s gibt das Neuron 10 weiter. Die Ausgabeschicht berechnet daraus **58 Mbit/s** für die nächste Sekunde. Weitere Neuronen erlauben Knicke bei anderen Lastwerten.

Beim Training berechnet Backpropagation, wie jedes Gewicht den Fehler beeinflusst. Mit diesen Ableitungen passt das Netz Gewichte und Schwellen an.

<div class="sources"><a href="https://www.deeplearningbook.org/contents/mlp.html">Goodfellow, Bengio &amp; Courville, Deep Feedforward Networks</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>


---

[en-source]: #a4219aaf75e0e8d7

<!-- _class: content research -->

# Welche Daten waren zum Zeitpunkt der Prognose schon bekannt?

![width:1040px](assets/de/temporal-split.svg)

Das Modell nutzt drei frühere Lastwerte und zwei Terme für den synthetischen 60-s-Zyklus. Training vor 360 s, Validierung von 360 bis 479 s, danach Test ohne Nachtraining. Ein zentrierter Mittelwert enthält spätere Messwerte. Das ist Data Leakage.

<div class="sources"><a href="https://otexts.com/fpp3/tscv.html">FPP3: time series cross-validation</a></div>


---

[en-source]: #ae3012d95cd5a0c0

<!-- _class: content research figure -->

# Nach dem Lastsprung unterschätzt Ridge die Linklast.

![height:375px](assets/de/forecast-comparison.svg)

Bei 540 s steigt die synthetische Last. Gegenüber dem letzten Messwert als Prognose liegt der mittlere absolute Fehler von Ridge vorher um 1,45 Mbit/s niedriger, danach um 27,39 Mbit/s höher. Grundlage sind je 55 Prognosen.

<div class="sources"><a href="https://otexts.com/fpp3/tscv.html">Hyndman & Athanasopoulos, temporal evaluation</a> | <a href="https://doi.org/10.1080/07350015.1995.10524599">Diebold &amp; Mariano, forecast comparisons</a></div>


---

[en-source]: #f0f3b6553f928d8d

<!-- _class: content research -->

# Welches Modell übersieht mehr Überlastungen?


**110 Messzeitpunkte. Warnschwelle: 125 Mbit/s.**

| Modell | Mittlerer absoluter Fehler (Mbit/s) | Fehlalarme | Fehlende Warnungen |
|---|---:|---:|---:|
| Letzter Wert | 4,74 | 3 | 3 |
| Ridge | 17,71 | 0 | 25 |

Der mittlere absolute Fehler zählt alle 110 Abweichungen unabhängig vom Vorzeichen. Überschreitet nur die gemessene Last die Schwelle, fehlt eine Warnung. Eine Überlast kann mehrere Messzeitpunkte betreffen.

<div class="sources"><a href="https://otexts.com/fpp3/tscv.html">Hyndman & Athanasopoulos, temporal evaluation</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #3b4b35565e649883

<!-- _class: content research -->

# Wie testen wir dieselbe Prognose zu verschiedenen Zeitpunkten?

1. Wählt einen Zeitpunkt <span class="math-phrase">$t$.</span> Nutzt nur die bis dahin verfügbaren Messungen.
2. Sagt wie im Beispiel die Last eine Sekunde voraus. Vergleicht mit dem Messwert bei <span class="math-phrase">$t+1$.</span>
3. Rückt zum nächsten Zeitpunkt vor und testet jede Methode erneut.

Bei diesem Verfahren (**Rolling Origin**) trainiert ihr so oft nach wie im Betrieb. Fehler benachbarter Prognosen können zusammenhängen.

<div class="sources"><a href="https://otexts.com/fpp3/tscv.html">FPP3: rolling origins</a> | <a href="https://otexts.com/fpp3/prediction-intervals.html">FPP3: prediction intervals</a></div>


---

[en-source]: #f14799b2d0052097

<!-- _class: content research -->

# Nach dem Lastwechsel liegen mehr Messwerte außerhalb des Intervalls.

Ein Prognoseintervall gibt einen Bereich für den nächsten Messwert an. **Abdeckung** ist der Anteil der tatsächlichen Werte in diesem Bereich.

| Synthetische Ein-Sekunden-Prognosen | Vor dem Lastwechsel | Nach dem Lastwechsel |
|---|---:|---:|
| Messwerte im Intervall | 51 von 55 | 44 von 55 |
| Beobachtete Abdeckung | 93 % | 80 % |

Die Validierungsfehler der Prognose mit dem letzten Messwert ergaben für 90 % Zielabdeckung ein Band von ±9,35 Mbit/s. Ein breiteres Band fängt mehr Messwerte ein, grenzt die nächste Last aber weniger genau ein.

<div class="sources"><a href="https://otexts.com/fpp3/prediction-intervals.html">Hyndman &amp; Athanasopoulos, prediction intervals</a> | Kursdaten: forecast-baselines.json</div>

---

[en-source]: #28f461ef82c4f612

<!-- _class: content research -->

# Wer wählt beim Intent-Based Networking die Routen?

Beim Intent-Based Networking (IBN) beschreibt der **Intent** euer Ziel: Ocean Research soll beim Umleiten des Verkehrs erreichbar bleiben. Der Controller wählt den Weg.

| Schritt im Control Loop | Prüfpunkt |
|---|---|
| Vorschlagen und begrenzen | Wie viel Verkehr passt auf den anderen Link? Was dürfen wir verlagern? |
| Umsetzen | Nur freigegebene Ziele und Verkehrsmengen ändern |
| Prüfen | Laufzeit, Verlust und Linklast messen |

Spielt dieselbe Last mit der alten Aufteilung ab. Vergleicht Laufzeit, Verlust, Routenwechsel, verletzte Vorgaben und Zeit bis zur Stabilisierung.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc9315.html">RFC 9315, intent-based networking</a> | <a href="https://doi.org/10.1002/047166880X">Hellerstein et al.: feedback control (2004)</a></div>


---

[en-source]: #9e5ad9ef82752f5e

<!-- _class: content research -->

# Wie entscheidet der Controller, welchen Verkehr er umleitet?

| Schritt des Controllers | Frage |
|---|---|
| Nachfrage prognostizieren | Wie viel Verkehr wird ankommen? |
| Nebenbedingungen einhalten | Welche Verlagerungen halten Ocean Research erreichbar? |
| Optimieren | Bei welcher zulässigen Aufteilung ist die höchste Linklast am kleinsten? |
| Wirkung messen | Ändert sich die Last wie erwartet? Erreichen die Probes den Dienst? |

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc9315.html">RFC 9315, intent-based networking</a> | <a href="https://fbsbook.org/">Åström &amp; Murray, Feedback Systems</a></div>

---

[en-source]: #42999add92bd2405

<!-- _class: content research -->

# Vor einer Verlagerung muss der Controller beide Links prüfen.

| Link | Kapazität | Angebotene Last vorher | Last nach Verlagerung von 10 Mbit/s |
|---|---:|---:|---:|
| Transit A | 50 Mbit/s | 60 Mbit/s | 50 Mbit/s |
| Transit B | 50 Mbit/s | 30 Mbit/s | 40 Mbit/s |

B hat 20 Mbit/s frei. Bei 45 Mbit/s Last blieben nur 5 Mbit/s frei. Das reicht für die geplante Verlagerung nicht.

Prüft 30 s frische Messwerte und testet den Dienst. Verschlechtert sich der Dienst oder fehlen Messdaten, startet den Rollback oder informiert den Betrieb.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc9315.html">RFC 9315, intent-based networking</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #9291fa6c8519ec3d

<!-- _class: content research -->

# Wie kommt es zum Overshoot im Control Loop?

![height:230px](assets/de/control-overcorrection.svg)

Misst der Controller zu spät, greift er womöglich zweimal ein, obwohl die erste Korrektur ausgereicht hätte.

**Overshoot:** Wie weit schießt die Last über das Ziel hinaus? **Settling Time:** Wie lange dauert es, bis sie im Toleranzbereich bleibt?

<div class="synthetic-label">Synthetisches Beispiel.</div>

<div class="sources"><a href="https://fbsbook.org/">Åström & Murray, Feedback Systems</a> | <a href="https://doi.org/10.1002/047166880X">Hellerstein et al. (2004)</a></div>


---

[en-source]: #d19a41762c81467c

<!-- _class: content research -->

# Wie wählt ein Agent im Netzbetrieb seine nächste Aktion?

Eine **Policy** legt fest, was ein Agent bei einer Beobachtung tut. Was passiert zum Beispiel, wenn eine Probe keine Antwort erhält?

| Ansatz | Wie der Agent entscheidet |
|---|---|
| Reaktive Regel | Führt bei einem festgelegten Auslöser die zugehörige Aktion aus |
| Modellbasierter Planner | Vergleicht mögliche Folgen mithilfe eines Modells |
| Reinforcement Learning | Lernt eine Policy aus Aktionen und ihren Belohnungen |
| Sprachmodell mit Tool-Zugriff | Fragt die Route ab und wählt anhand der Antwort den nächsten Schritt |

<div class="sources"><a href="https://artint.info/3e/html/ArtInt3e.Ch2.html">Poole &amp; Mackworth, agent architectures</a> | <a href="https://mitpress.mit.edu/9780262039246/reinforcement-learning/">Sutton &amp; Barto, Reinforcement Learning</a> | <a href="https://arxiv.org/abs/2210.03629">Yao et al., ReAct</a></div>


---

[en-source]: #36aac572fac3b23c

<!-- _class: content research -->

# Wie lernt ein Agent, Verkehr auf mehrere Wege zu verteilen?

![width:1000px](assets/de/routing-decision.svg)

Eine Verkehrsmatrix zeigt, wie viel Verkehr von jeder Quelle zu jedem Ziel fließt. Aus bisherigen Matrizen wählt der Agent die Linkgewichte. Er bekommt eine höhere Belohnung, wenn der am stärksten genutzte Link im nächsten Intervall weniger ausgelastet ist.

<div class="sources"><a href="https://conferences.sigcomm.org/hotnets/2017/papers/hotnets17-final28.pdf">Valadarsky et al., Learning to Route (HotNets 2017)</a></div>


---

[en-source]: #49a65fddd6e09072

<!-- _class: content research -->

# Ein Tool kann Erfolg melden, obwohl der Dienst noch ausfällt.

![width:1000px](assets/de/agent-boundary.svg)

Gebt Agent und Runbook dieselben Eingaben und Rechte. Eine unabhängige Probe prüft den Dienst nach jeder Änderung. Erfasst Fehlversuche, verweigerte Aktionen, Zeit und Kosten.

<div class="sources"><a href="https://arxiv.org/abs/2407.01502">Kapoor et al.: AI agents that matter</a></div>

---

[en-source]: #ba1bed22b1f06fb4

<!-- _class: content research -->

# Welche Versuche haben den Dienst sicher wiederhergestellt?

| Ergebnis im synthetischen Benchmark | Versuche |
|---|---:|
| Agent meldet Abschluss | 16 von 20 |
| Unabhängige Dienstprüfung erfolgreich | 12 von 20 |
| Eine unbeteiligte Route ändert sich | 2 von 20 |

Höchstens zwölf Versuche waren sicher und erfolgreich. Hat sich bei einem davon auch die fremde Route geändert? Das seht ihr erst, wenn ihr beide Prüfungen über die Versuchs-ID zusammenführt.

<div class="sources">Methode: <a href="https://arxiv.org/abs/2407.01502">Kapoor et al., AI Agents That Matter</a>. Synthetischer Reparatur-Benchmark für Lagoon.</div>


---

[en-source]: #bed131f7153d298d

<!-- _class: content research -->

# Zwölf Erfolge in 20 Versuchen: Wie genau ist diese Quote?

**Synthetischer Benchmark:** 12 von 20 Dienstprüfungen gelingen <span class="math-phrase">($\hat p=0.60$).</span> Für unabhängige Versuche aus derselben Aufgabenpopulation gilt bei 95 % Konfidenz <span class="math-phrase">$z=1.96$.</span>

$$\frac{\hat p+z^2/(2n)\ \pm\ z\sqrt{\hat p(1-\hat p)/n+z^2/(4n^2)}}{1+z^2/n}$$

**95-%-Intervall: 0,387 bis 0,781.** Für sichere Erfolge müssen Dienst- und Sicherheitsbefund desselben Versuchs zusammenpassen.

<div class="sources"><a href="https://doi.org/10.1080/01621459.1927.10502953">Wilson (1927)</a> | <a href="https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm">NIST, binomial confidence intervals</a>. Berechnet aus dem synthetischen Beispiel mit 12 von 20 Erfolgen.</div>

---

[en-source]: #837210bf85ca2f8a

<!-- _class: content research -->

# Wie oft gelingen alle Versuche mit derselben Aufgabe?

**pass^k** fragt, ob alle $k$ unabhängigen Versuche einer Aufgabe gelingen. Bei $c$ Erfolgen in $n$ Versuchen schätzt man diese Wahrscheinlichkeit durch:

$$\widehat{\mathrm{pass}^k}=\frac{\binom{c}{k}}{\binom{n}{k}},\qquad n\ge k$$

Setzt bei $c<k$ null ein und mittelt über Aufgaben. **pass@k** verlangt mindestens einen Erfolg. Beide Maße brauchen Wiederholungen je Aufgabe.

<div class="sources"><a href="https://arxiv.org/abs/2406.12045">Yao et al., τ-bench (2024), §3</a>.</div>

---

[en-source]: #9fe8c5f4dc89020a

<!-- _class: content research -->

# Was kommt ins Abstract?

**Problem → Frage → Methode → Ergebnis → Grenze**

„Vor dem Lastwechsel hatte Ridge den kleineren Prognosefehler. Danach war der letzte Messwert die bessere Prognose.“ Wenn ihr beide Zeiträume untersucht habt, gehören beide Ergebnisse ins Abstract.

<div class="sources"><a href="https://mitcommlab.mit.edu/eecs/commkit/journal-article-results/">MIT Communication Lab, Results</a> | <a href="https://mitcommlab.mit.edu/eecs/commkit/journal-article-introduction/">MIT: paper introductions</a></div>


---

[en-source]: #30011dd28d9ff7d7

<!-- _class: content research -->

# Welcher zusätzliche Test könnte eure Schlussfolgerung ändern?

Welche Annahme oder fehlende Beobachtung könnte euer wichtigstes Ergebnis kippen?

Testet sie oder grenzt eure Aussage ein. Bei einem Beweis: Schwächt eine Annahme ab. Welcher Schritt gilt dann nicht mehr?

Tauscht die Ergebnisse reihum. Was müsst ihr vor der Erstfassung noch klären?

---

[en-source]: #6399934ec526d084

<!-- _class: content research -->

# Welche Schlussfolgerung gehört in eure Erstfassung?

Haltet fest, wann euer Ergebnis gilt und was sich unter der anderen Bedingung geändert hat. Falls ihr das noch nicht prüfen konntet, benennt die offene Frage.

Gebt zur Januarfrist die **vollständige Erstfassung mit Begleitmaterial** ab. Wer das Paper liest, soll den Beleg für eure Hauptaussage finden können.

---

[en-source]: #61dba84ddcb957c9

<!-- _class: day research -->
<!-- footer: "AI5049, Hochschule Fulda | Fr. 22. Jan. | Workshop 5: Peer-Review" -->

## <span>Workshop 5</span> <span>Fr. 22. Jan.</span>

# Peer-Review

<img class="day-art" src="assets/workshop-paper.svg" alt="">

---

[en-source]: #1638d6c1ae14b58a

<!-- _class: content research -->

# Finden andere den Beleg für eure Hauptaussage?

![width:1040px](assets/de/paper-review.svg)

Verfolgt eine Aussage im zugeteilten Paper bis zum Beleg. Sagt den Autoren, wo euch das Argument überzeugt oder wo ihr den Faden verloren habt.

Nennt beim freiwilligen Review das Paper und euren Namen. Ich behalte das Original. Die Autoren bekommen eine Kopie für die Überarbeitung.

---

[en-source]: #2c52f78a5e909018

<!-- _class: content research -->

# Welcher Beleg stützt die Hauptaussage?

![width:1000px](assets/de/review-trace.svg)

Bei einer Messung führt der Weg von der Abbildung zu den Rohdaten. Bei einer formalen Aussage sucht ihr die tragende Annahme oder den entscheidenden Beweisschritt.

<div class="sources"><a href="https://publicationethics.org/resources/guidelines/cope-ethical-guidelines-peer-reviewers">COPE, peer-review guidelines</a></div>

---

[en-source]: #bd24d4f9af3e4581

<!-- _class: content research -->

# Welcher Einwand verlangt welche Änderung?

| Befund im Review | Bedeutung | Passende Reaktion |
|---|---|---|
| Fehler im Vergleich | Die Belege tragen die Aussage in dieser Form nicht | Analyse korrigieren oder den fehlenden Vergleich nachholen |
| Grenze des Ergebnisses | Die Aussage gilt in einem engeren Bereich | Testbedingungen nennen und Aussage eingrenzen |
| Weiterführende Frage | Eine neue Studie könnte die Arbeit erweitern | Nutzen als künftige Arbeit erläutern |

<div class="sources"><a href="https://publicationethics.org/resources/guidelines/cope-ethical-guidelines-peer-reviewers">COPE, guidelines for peer reviewers</a></div>

---

[en-source]: #7ca0c8553d1e966f

<!-- _class: content research -->

# Geringere Linkauslastung allein belegt keine kürzere Laufzeit.

| Was die Autoren untersuchten | Was im Review belegbar ist |
|---|---|
| An synthetischen Verkehrsmustern gelernte Linkgewichte | Der Vergleich misst die Auslastung des am stärksten genutzten Links. |
| Bimodale Nachfrage (zwei häufige Lastniveaus) | Die gelernte Policy senkte die Spitzenauslastung gegenüber festem Routing. |
| Keine Ende-zu-Ende-Laufzeitmessung | Eine Aussage über schnellere Anfragen braucht eigene Belege. |

<div class="sources"><a href="https://conferences.sigcomm.org/hotnets/2017/papers/hotnets17-final28.pdf">Valadarsky et al., Learning to Route (HotNets 2017)</a></div>

---

[en-source]: #ac1f45a46f2e8920

<!-- _class: content research -->

# Wie schreibt ihr ein hilfreiches Review?

| Kriterium | Aufgabe im Review |
|---|---|
| Zusammenfassung | Frage und Hauptergebnis benennen |
| Methode | Erklären, wie eine Methodenentscheidung das Ergebnis beeinflusst |
| Urteil | Eine Stärke und eine Grenze begründen |
| Überarbeitung | Eine konkrete, umsetzbare Änderung vorschlagen |

Priorisiert den Punkt, der die Schlussfolgerung ändern könnte. Benennt Unsicherheiten in eurem eigenen Urteil.

<div class="sources"><a href="https://publicationethics.org/resources/guidelines/cope-ethical-guidelines-peer-reviewers">COPE, peer-review guidelines</a> | <a href="https://ocw.mit.edu/courses/15-347-doctoral-seminar-in-research-methods-i-fall-2004/ad43d6c188cd35c73baabddbcfe5d6bb_assignment_2.pdf">MIT: research critique</a></div>

---

[en-source]: #6738b3fa5413708c

<!-- _class: content research -->

# Wie stützt das zugeteilte Paper seine Hauptaussage?

**Eine handgeschriebene Seite** auf Deutsch oder Englisch. Schreibt leserlich und selbstständig, ohne KI und andere Hilfsmittel.

1. Fasst das Ergebnis zusammen und beurteilt eine Methodenentscheidung.
2. Begründet eine Stärke und eine Grenze. Schlagt eine umsetzbare Verbesserung vor.

Gebt das Blatt am Ende dieser Phase ab. Wer den freiwilligen Bonus auslässt, arbeitet leise am eigenen Paper.

---

[en-source]: #a7c5e1926ea12683

<!-- _class: content research -->

# Wie habt ihr auf die einzelnen Einwände reagiert?

| Einwand | Änderung und Fundstelle |
|---|---|
| Unbeabsichtigter Vorteil bei den Eingaben | Eingaben angleichen, erneut ausführen, Methodenteil und Abbildung 3 aktualisieren |
| Fehlversuche fehlen | Alle Versuche ausweisen und Ergebnisteil korrigieren |
| Erfolg undefiniert | Erfolg im Methodenteil definieren |
| Aussage zu weit gefasst | Abstract, Diskussion und Fazit eingrenzen |
| Experiment nicht mehr möglich | Aussage eingrenzen und Einschränkung erklären |

Dokumentiert jede Änderung oder begründet euren Widerspruch mit Belegen. Alle Autoren prüfen Text, Abbildungen und Artefakt auf Übereinstimmung.

<div class="sources"><a href="https://publicationethics.org/resources/guidelines/cope-ethical-guidelines-peer-reviewers">COPE, peer-review guidelines</a></div>

---

[en-source]: #31c93f5d3be7a860

<!-- _class: content research -->

# Was braucht die nächste Gruppe, um euer Ergebnis zu prüfen?

| Für den Abschlusstermin | Was ihr mitbringt |
|---|---|
| Präsentation | Frage, Vergleich, Ergebnis und eine Grenze |
| Paper und Artefakt | Eingaben, getestete Anleitung, erwartete Ausgabe, Streuung und Laufzeit |
| Formale Arbeit | Annahmen und eine prüfbare Herleitung oder ein Modell |

Wählt aus dem Feedback eine Änderung aus. Zeigt der nächsten Gruppe, wo ihr sie umgesetzt habt und wie sie das Ergebnis prüfen kann. Die Abgabefrist steht im Terminplan.

<div class="sources"><a href="https://www.usenix.org/conference/nsdi26/call-for-artifacts">USENIX NSDI: artifact evaluation</a></div>

---

[en-source]: #fbe6b937a07bac52

<!-- _class: day research -->
<!-- footer: "AI5049, Hochschule Fulda | Fr. 5. Feb. | Workshop 6: Präsentation und Reproduzierbarkeit" -->

## <span>Workshop 6</span> <span>Fr. 5. Feb.</span>

# Präsentation <span class="nowrap">und Reproduzierbarkeit</span>

<img class="day-art" src="assets/workshop-paper.svg" alt="">

---

[en-source]: #0413ab514ea06564

<!-- _class: content research -->

# Lässt sich euer Hauptergebnis reproduzieren?

Stellt eure Frage, den Vergleich, das Ergebnis und eine Grenze vor. Eine andere Gruppe prüft, wie ihr mit dem Artefakt zum Ergebnis gekommen seid. Daraus ergeben sich die letzten Korrekturen.

Die Präsentationen sind unbenotet. Ich gebe die Reihenfolge der drei bis vier Gruppen durch. Die übrige Zeit nutzen wir für Fragen zu den Ergebnissen.

---

[en-source]: #622ad9f3434fa56d

<!-- _class: content research -->

# Was bedeutet es, ein Ergebnis zu reproduzieren?

| Prüfung | Was bedeutet dasselbe Ergebnis? | Bei einer Abweichung |
|---|---|---|
| Originalanalyse erneut ausführen | Die Daten ergeben den berichteten Wert | Eingabeversion, Code, Zufallsstartwerte und Auswahlregeln prüfen |
| Neue Daten unter gleichen Bedingungen erheben | Der Befund tritt erneut auf | Messfehler und Streuung zwischen Läufen untersuchen |
| Netz oder Lastprofil wechseln | Der Befund ist übertragbar | Bestimmen, welche Annahme sich geändert hat |

Auch ein Auswahlfehler ist mit demselben Code reproduzierbar. Bei einem formalen Gegenbeispiel müssen die ursprünglichen Annahmen gelten.

<div class="sources"><a href="https://doi.org/10.17226/25303">National Academies, Reproducibility and Replicability in Science</a> | <a href="https://www.acm.org/publications/policies/artifact-review-and-badging-current">ACM, artifact review and badging</a></div>

---

[en-source]: #1fca7aed15b5dc35

<!-- _class: content research -->

# Kann eine andere Gruppe euer Ergebnis reproduzieren und einordnen?

Prüft das Projekt der nächsten Gruppe. Die letzte Gruppe prüft die erste.

- **Messung:** Reproduziert eine Abbildung oder Tabelle. Vergleicht die Ausgaben. Welche Versuche wurden gezählt?
- **Formale Aussage:** Folgt der Herleitung ab den Annahmen. Welchen Schritt könnt ihr nicht überprüfen?

Nennt den Autoren die erste Stelle, an der Belege oder eine klarere Anleitung fehlten.

---

[en-source]: #8ceae7aad29326d3

<!-- _class: content research -->

# Passen Paper und Artefakt zusammen?

| Bestandteil | Vor der Abgabe prüfen |
|---|---|
| Paper | PDF lesbar? Alle Autoren genannt? Sechs Seiten mit Literaturverzeichnis? |
| Belege | Quellen genannt? Abbildungen aus den Daten ableitbar? Fehlversuche sichtbar? |
| Artefakt | Habe ich als Prüfer Zugriff auf die im Paper verwendete Version? |
| Erklärung | Eigene und gemeinsame Beiträge dokumentiert? Zählt separat. |
| KI-Nutzung | Stehen die erforderlichen Angaben in den Acknowledgments? |

Wo kam die andere Gruppe beim Nachvollziehen ins Stocken? Legt gemeinsam fest, was ihr vor der Abgabe korrigiert und wer die Änderung prüft.

---

[en-source]: #dd4eaed37dfca259

<!-- _class: content research -->

# Wie ich KI für diesen Kurs genutzt habe

Für Folien, Grafiken, Beispiele und Lab-Skripte habe ich Codex von OpenAI und Claude Code von Anthropic genutzt.

Beide Werkzeuge haben mir auch beim Prüfen von Befehlen, Layout und Exporten geholfen. Die Kursmaterialien habe ich selbst geprüft.

---

[en-source]: #233722b658bdc4a9

<!-- _class: course-cover -->
<!-- _paginate: false -->

# Danke euch!

<img class="cover-art" src="assets/course-cover.svg" alt="Zwei Core-Links und die Anschlüsse von ReefNet an Ocean Research, Lagoon Transit und Pacific Transit">
