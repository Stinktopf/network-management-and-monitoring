---
marp: true
theme: default
paginate: true
footer: "Mo. 12. Okt. | Kurseinführung"
size: 16:9
lang: de
title: Network Management and Monitoring (AI5049)
description: Deutsche Vorlesungsfolien für AI5049, Wintersemester 2026/27, Hochschule Fulda
style: |
  /*
    Corporate design of Hochschule Fulda (manual v1.4, PowerPoint template 2024-02), set for Marp.
    - Nunito Sans: Regular for text, ExtraBold and Light for headings. Sizes step by 1.618 from 24 px.
    - Text black on white only. Green marks graphics, links and positive statements, never text or a ground.
    - Light grey for info boxes and table rules, never as a full ground.
    - Margins of one twelfth of the width. Slide number bottom left, leaf icon bottom centre.
  */
  @font-face { font-family:'Nunito Sans'; font-weight:400; font-style:normal; src:url('theme/fonts/NunitoSans-Regular.ttf'); }
  @font-face { font-family:'Nunito Sans'; font-weight:400; font-style:italic; src:url('theme/fonts/NunitoSans-Italic.ttf'); }
  @font-face { font-family:'Nunito Sans'; font-weight:300; font-style:normal; src:url('theme/fonts/NunitoSans-Light.ttf'); }
  @font-face { font-family:'Nunito Sans'; font-weight:800; font-style:normal; src:url('theme/fonts/NunitoSans-ExtraBold.ttf'); }
  :root { --green:#72bf44; --ink:#000; --grey:#f4f1f2; --margin:107px; }
  section {
    background:#fff url('theme/hs-fulda-leaf.svg') no-repeat center bottom 22px / 46px 46px;
    color:var(--ink); font-family:'Nunito Sans',Arial,sans-serif; font-weight:400;
    font-size:24px; line-height:1.4; padding:70px var(--margin) 128px;
    display:flex; flex-direction:column; justify-content:flex-start;
    border:0;
  }
  section > * { flex-shrink:0; }
  section::before { display:none; }
  section h1, section h2, section h3, section h4, section h5, section h6 { color:var(--ink) !important; }
  section h1 *, section h2 *, section h3 *, section h4 *, section h5 *, section h6 * { color:inherit !important; }
  /* Slide titles are full sentences: H5 of the manual, ExtraBold in sentence case. */
  h1 { font-size:39px; font-weight:800; line-height:1.15; margin:0 0 24px; letter-spacing:0; text-wrap:balance; }
  /* Subheadings: H3 of the manual, ExtraBold capitals with wide tracking. */
  h2, h3, h4, h5, h6 { font-size:20px; font-weight:800; line-height:1.25; text-transform:uppercase; letter-spacing:.1em; margin:8px 0 16px; }
  /* Body text fills the line; balance would shorten every line of a two-line paragraph. */
  p, li, td, th { text-wrap:pretty; }
  strong, b, th { font-weight:800; }
  em { font-style:italic; }
  .math-phrase { display:inline-block; white-space:nowrap; }
  section > p, section > ul, section > ol { margin:10px 0; }
  /* Lists use the single guillemet of the manual. */
  section ul { list-style:none; padding-left:1.1em; }
  section ul > li { position:relative; margin:6px 0; }
  section ul > li::before { content:'›'; position:absolute; left:-1.1em; font-weight:800; }
  section ol { padding-left:1.4em; }
  section ol > li { margin:6px 0; }
  li p { margin:0; }
  blockquote { border-left:4px solid var(--grey); color:var(--ink); padding:8px 20px; margin:16px 0; }
  blockquote p { margin:3px 0; }
  /* Links: underlined in green, 3 pt below the text. The text stays black for contrast. */
  a, section a { color:var(--ink); text-decoration:underline; text-decoration-color:var(--green);
    text-decoration-thickness:2px; text-underline-offset:4px; }
  section img { display:block; object-fit:contain; max-width:100%; max-height:250px; margin:0 auto; }
  section > p:has(img) { margin:14px 0 18px; }
  .badge { display:none; }

  section table { width:100%; display:table; font-size:22px; line-height:1.3; margin:12px 0; border-collapse:collapse; border:0; }
  section table tr, section table tr:nth-child(2n), section table td, section table th { background:#fff; }
  section table th { text-align:left; border:0; border-bottom:2px solid var(--ink); padding:7px 12px; }
  section table td { border:0; border-bottom:2px solid var(--grey); padding:7px 12px; }
  section thead:not(:has(th:not(:empty))) { display:none; }

  section code { font-family:'DejaVu Sans Mono',Consolas,monospace; font-size:.84em; color:var(--ink); background:none; padding:0; border-radius:0; }
  section pre { font-size:19px; line-height:1.32; color:var(--ink); background:var(--grey); padding:14px 18px; margin:12px 0; border:0; border-radius:0; }
  section pre code { font-size:1em; background:none; }
  section pre code span { color:var(--ink) !important; }

  /* Sources, provenance and the footer sit above the leaf at caption size. */
  .sources { position:absolute; left:var(--margin); right:var(--margin); bottom:84px; font-size:15px; line-height:1.3; max-height:40px; }
  .sources a { color:var(--ink); text-decoration-thickness:1px; text-underline-offset:3px; }
  .synthetic-label { position:absolute; right:var(--margin); bottom:62px; font-size:15px; }
  footer { position:absolute; left:calc(50% + 48px); right:var(--margin); bottom:30px; font-size:15px; line-height:1.2; color:var(--ink); text-align:right; white-space:nowrap; }
  section::after { left:var(--margin); right:auto; bottom:30px; font-size:15px; font-weight:800; color:var(--ink); padding:0; }
  .nowrap { white-space:nowrap; }

  /* Explanations beside the part of a figure they describe. */
  section .figure-explanation { display:grid; grid-template-columns:1fr 1fr; gap:44px; align-items:center; margin:12px 0 20px; }
  section .figure-explanation img { width:100%; max-height:260px; }
  section .figure-explanation p { margin:0 0 18px; }
  section .figure-explanation p:last-child { margin-bottom:0; }
  section .paired-notes { display:grid; grid-template-columns:1fr 1fr; gap:44px; margin:8px 0 14px; }
  section .paired-notes h2 { margin:0 0 8px; }
  section .paired-notes p { margin:0; }
  /* A terminal keeps where to type and what to type together. */
  section .terminal { margin:16px 0; }
  section .terminal-entry { display:flex; align-items:baseline; gap:16px; margin:0 0 8px; font-size:19px; }
  section .terminal-entry strong { font-size:15px; text-transform:uppercase; letter-spacing:.1em; }
  section .terminal-label { margin:0 0 6px; font-size:15px; font-weight:800; text-transform:uppercase; letter-spacing:.1em; }
  section .terminal pre { margin:0 0 4px; padding:12px 16px; }
  section .intro-calendar, section .intro-columns { display:grid; grid-template-columns:1fr 1fr; gap:40px; align-items:start; margin:12px 0; }
  section .intro-calendar ul, section .intro-columns ul { margin:0; }
  section .intro-calendar p, section .intro-columns p { margin:0 0 16px; }
  section.calendar table { font-size:21px; line-height:1.15; margin:8px 0; }
  section.calendar td, section.calendar th { padding:5px 12px; }
  section.calendar th:first-child, section.calendar td:first-child { width:24%; white-space:nowrap; }
  section.calendar > p { margin:6px 0; }
  section.visual img { max-height:315px; }
  section.figure img { max-height:310px; }
  section.bridge { justify-content:center; }
  section.bridge ol { list-style:none; display:flex; gap:28px; padding:0; margin:64px 0 0; }
  section.bridge ol > li { flex:1; position:relative; margin:0; padding-top:36px; font-size:24px; line-height:1.3; }
  section.bridge ol > li::before { content:''; position:absolute; left:0; top:0; width:11px; height:11px; border-radius:50%; border:1.5px solid var(--ink); background:#fff; }
  section.bridge ol > li:not(:last-child)::after { content:''; position:absolute; left:20px; right:-20px; top:6.5px; border-top:1.5px solid var(--green); }
  section.bridge ol > li:has(.was) { color:#777; }
  section.bridge ol > li:has(.was)::before { background:#777; border-color:#777; }
  section.figure > p:not(:has(img)), section.visual > p:not(:has(img)) { margin:8px 0; }

  /*
    Cover and session slides: the title layouts of the template. A picture fills the type area,
    the title stands on it in white boxes, H1 in ExtraBold and H2 in Light, both in tracked capitals.
  */
  section.course-cover, section.day { padding:0; justify-content:flex-start; }
  section.course-cover { background-image:none; }
  section.course-cover .band, section.day .band {
    position:absolute; left:var(--margin); top:var(--margin); width:1066px; height:506px; max-height:none; margin:0;
  }
  section.course-cover h1, section.day h1, section.day h2, section.course-cover .cover-sub {
    position:relative; z-index:1; align-self:flex-start; margin:0 0 0 134px; padding:0;
    font-size:33px; line-height:1; text-transform:uppercase; letter-spacing:.1em; white-space:nowrap;
  }
  section.course-cover h1 span, section.day h1 span, section.day h2 span, section.course-cover .cover-sub span {
    display:inline-block; background:#fff; padding:12px 20px 11px; margin:0 0 10px;
  }
  section.course-cover h1, section.day h1 { order:1; font-weight:800; margin-top:134px; display:flex; flex-direction:column; align-items:flex-start; }
  section.course-cover .cover-sub, section.day h2 { order:2; font-weight:300; }
  section.day h2 { display:flex; }
  section.day h2 span + span { padding-left:0; }
  section.day h2 span:first-child::after { content:','; }
  section.course-cover .logo { position:absolute; right:var(--margin); top:30px; width:200px; height:auto; max-height:none; margin:0; }
  section.course-cover .cover-author {
    position:absolute; right:var(--margin); bottom:36px; margin:0; text-align:right;
    font-size:15px; line-height:1.45; text-transform:uppercase; letter-spacing:.1em;
  }
  section.course-cover footer, section.day footer { display:none; }
---

[en-source]: #eb3d96f42c224fcc

<!-- _class: course-cover -->
<!-- _paginate: false -->
<!-- _footer: "Mo. 12. Okt. | Kurseinführung" -->

<img class="band" src="assets/band-cover.svg" alt="">

# <span>Network Management</span> <span>and Monitoring</span>

<p class="cover-sub"><span>AI5049, Wintersemester 2026/27</span></p>

<img class="logo" src="theme/hs-fulda-logo.svg" alt="Hochschule Fulda">

<p class="cover-author">Lucas Immanuel Nickel<br>Fachbereich Angewandte Informatik</p>

---

[en-source]: #e2d3b9891374a298

<!-- _class: content core -->

# Über mich

Lucas Immanuel Nickel

- Network Operations Engineer beim DE-CIX
- Wissenschaftlicher Mitarbeiter an der Hochschule Fulda
- M.Sc. Angewandte Informatik, Forschungsaufenthalt an der University of Toronto

---

[en-source]: #8d5c39b6b374ad79

<!-- _class: content core -->

# Von wo ist der Dienst erreichbar?

Stellt euch das Lab von Tag 2 vor: Ein Nutzer bei Lagoon meldet: „Ich erreiche den Webdienst von Ocean Research nicht.“

| Frage | So prüfen wir das |
|---|---|
| Antwortet der Host? | Von Lagoon und Pacific aus über IPv4 und IPv6 pingen. |
| Antwortet auch der Webdienst? | Den Vergleich mit HTTP wiederholen. |
| Hat der betroffene Nachbar eine Route zum Zielnetz? | Prüfen, ob ReefNet das Präfix ankündigt und ob der Nachbar die Route installiert. |

ReefNet ist der Internetprovider (ISP) zwischen den Testrechnern und Ocean Research.

---

[en-source]: #e229a87f6651ec2a


<!-- _class: content core -->

# Wer ist wer in ReefNet?

![width:1040px](assets/de/reefnet-overview.svg)

- ReefNet (AS 65000): der Provider, den wir betreiben.
- Kunde Ocean Research (AS 65010) betreibt `data.oceanresearch.test`.
- Transit: Lagoon (AS 65100) und Pacific (AS 65200).
- Je ein Messpunkt pro Provider prüft von außen. BOB1 = dieser Laborstandort.

---

[en-source]: #dfce8ebd1c226207

<!-- _class: content core -->

# Netzmanagement hält ein Netz im gewollten Zustand.

Netzmanagement umfasst Betrieb, Verwaltung, Wartung und Bereitstellung von Netzen.

| Tätigkeit | Frage | Im Kurs |
|---|---|---|
| Bereitstellen | Welche Konfiguration soll das Netz haben? | Tag 2: Inventar und Änderung |
| Betreiben | Läuft es wie gewollt? | Tag 1: eine Anfrage verfolgen. Tag 3: Monitoring |
| Warten | Wie reparieren und ändern wir es sicher? | Tag 2: Reparatur, Commit und Rollback |
| Verwalten | Wer darf was ändern, und wie wird es festgehalten? | Tag 2: Zugriff und Audit |

Monitoring beobachtet den laufenden Zustand. Management entscheidet zusätzlich und handelt danach.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc6632.html">RFC 6632, overview of IETF network management standards</a></div>

---

[en-source]: #bac490d0f54686c9

<!-- _class: content calendar -->

# Drei Labortage mit ReefNet

Wintersemester 2026/27

| Datum | Uhrzeit | Thema |
|---|---|---|
| Mo. 12. Okt. | 13:45–17:00 | Netzwerkgrundlagen |
| Di. 13. Okt. | 08:45–15:15 | Netzbetrieb, Automatisierung und Störungen |
| Mi. 14. Okt. | 08:45–15:15 | Monitoring und Observability |

Eine Geschichte verbindet die drei Tage: An Tag 1 erreicht eine Anfrage Ocean Research, an Tag 2 scheitert sie und ihr repariert sie, an Tag 3 lernt ihr, den nächsten Ausfall zuerst zu bemerken.

Nach kurzen Demos arbeitet ihr an den Laborrechnern. Containerlab ist dort bereits installiert.

---

[en-source]: #db1830e9575580b3

<!-- _class: content calendar -->

# Erstfassung im Januar, Endfassung im Februar

Wintersemester 2026/27. Workshops von 13:45 bis 18:45 Uhr.

| Datum | Termin |
|---|---|
| Fr. 30. Okt. | Forschungsfragen und Quellen |
| Fr. 13. Nov. | Versuchsplanung |
| Fr. 27. Nov. | Datenanalyse |
| **Fr. 27. Nov.** | **Gruppenwahl endet um 23:59 Uhr** |
| Fr. 11. Dez. | Robustheit und Automatisierung |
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

[en-source]: #9da819305d233f5a

<!-- _class: content core -->

# Euer Projekt beantwortet eine Forschungsfrage.

Jede Gruppe aus drei bis vier Personen beantwortet eine Frage und erklärt, was sie vergleicht und warum.

| Abgabe | Anforderung |
|---|---|
| Paper | Englisch, zweispaltiges IEEE-Format, sechs Seiten einschließlich Literaturverzeichnis |
| Artefakt | Nachvollziehbare und reproduzierbare Ergebnisse |
| Erklärung | Einzel- und Gruppenbeiträge, außerhalb des Seitenlimits |

Gruppenwahl: **Mo. 12. Okt., 13:45 Uhr bis Fr. 27. Nov., 23:59 Uhr**. Benennt eine Ansprechperson.

<div class="sources"><a href="https://conferences.ieeeauthorcenter.ieee.org/write-your-paper/authoring-tools-and-templates/">IEEE paper templates</a></div>

---

[en-source]: #72630114fee80e2c

<!-- _class: content core -->

# In sechs Workshops wird aus eurer Frage ein geprüftes Ergebnis.

| Workshop | Schritt im Projekt | Ergebnis |
|---|---|---|
| 1 Fragen und Quellen | Aus einem Thema eine Frage machen | Eine Frage und verwandte Arbeiten |
| 2 Versuchsplanung | Planen, wie ihr sie beantwortet | Ein Design und ein Pilotversuch |
| 3 Datenanalyse | Aus Daten eine Aussage machen | Ein Ergebnis mit seiner Unsicherheit |
| 4 Robustheit | Prüfen, wann die Aussage nicht mehr gilt | Eine Erstfassung |
| 5 Peer Review | Andere prüfen die Argumentation | Gutachten und ein Revisionsplan |
| 6 Reproduzierbarkeit | Andere prüfen die Belege | Endfassung und Artefakt |

Die Folien begleiten eine ReefNet-Studie durch alle sechs Schritte: Erkennt das Monitoring jeden Ausfall ab 5 s?

---

[en-source]: #fd40b5f136b1031c


<!-- _class: content core -->

# Jedes Projekt braucht eine eigene Untersuchung.

Untersucht Netzbetrieb, Automatisierung oder Monitoring mit **eigener empirischer, technischer oder formaler Arbeit**.

Eine reine Literaturarbeit reicht nicht aus.

Ausgeschlossen sind:
- Angriffe, Exploitation, Umgehen von Schutzmaßnahmen, Abgreifen von Zugangsdaten
- Verdeckte Überwachung, personenbezogenes Profiling, DPI privater Kommunikation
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

[en-source]: #7d6806788f9773e4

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

# Legt offen, wo KI euch wesentlich unterstützt hat.

Es gilt die [IEEE-Richtlinie zu KI-generierten Inhalten](https://conferences.ieeeauthorcenter.ieee.org/author-ethics/guidelines-and-policies/submission-policies/).

- Nur Rechtschreibung und Grammatik korrigiert: Angabe freiwillig
- Text erzeugt oder wesentlich umgeschrieben: angeben
- Abbildungen oder Code erzeugt: angeben
- Nennt in den **Acknowledgments** das System, die betroffenen Teile und den Umfang

Ihr tragt die Verantwortung für Quellen, Code und fachliche Aussagen.

---

[en-source]: #5052f56717d34efb

<!-- _class: content core -->

# Ein qualifiziertes Peer-Review bringt eine Notenstufe.

In Präsenz. Es gibt keinen Nachholtermin.

Ein qualifiziertes Review verbessert die individuelle Note um eine Stufe, etwa von 2,3 auf 2,0. Bestnote ist 1,0. Nicht bestandene Leistungen bleiben unverändert.

Eine Seite, leserlich von Hand, auf Deutsch oder Englisch. Arbeitet selbstständig. **Keine KI oder sonstigen Hilfsmittel.**

Bei anerkanntem Nachteilsausgleich meldet euch frühzeitig bei mir.

---

[en-source]: #3369399d39ec0ef5

<!-- _class: day core -->
<!-- footer: "Mo. 12. Okt. | Tag 1: Netzwerkgrundlagen" -->

## <span>Tag 1</span> <span>Mo. 12. Okt.</span>

# <span>Netzwerkgrundlagen</span>

<img class="band" src="assets/band-session.svg" alt="">

---

[en-source]: #0a4cbd7e70a31d4d

<!-- _class: content core bridge -->

# Heute verfolgt ihr eine Anfrage von Lagoon zu Ocean Research und zurück.

Heute Abend könnt ihr jeden Schritt einer Anfrage prüfen.

1. Vom Namen zur Adresse
2. Erster Hop bei Lagoon
3. Route über die Provider
4. Verbindung und Rückweg

---

[en-source]: #187dba5dc34a428b


<!-- _class: content core -->

# Was muss passieren, bevor Lagoon die Seite sieht?

![width:1040px](assets/de/request-network.svg)

Der Messpunkt bei Lagoon fragt `data.oceanresearch.test` an. Wir verfolgen diese eine Anfrage.

Fünf Schritte: Adresse für den Namen · erster Hop · Route durch jedes Netz · Verbindung · Rückweg

Alle Angaben gelten für ReefNet, sofern nichts anderes dabeisteht.

---

[en-source]: #2e43c0203ec29b3e

<!-- _class: content core -->

# Jede Schicht übernimmt einen Teil der Zustellung.

| Schicht | Aufgabe | Einheit | Kennung | In unserer Anfrage |
|---|---|---|---|---|
| Anwendung | Inhalte austauschen | Nachricht | Name, URL | DNS, HTTP |
| Transport | Zwei Programme verbinden | Segment, Datagramm | Port | TCP, UDP |
| Vermittlung | Über Netze zustellen | Paket | IP-Adresse | IPv4, IPv6 |
| Sicherung | Über einen Link zustellen | Frame | MAC-Adresse | Ethernet |
| Bitübertragung | Bits bewegen | Signal | Port, Kabel | Kupfer, Glasfaser |

Jede Schicht nutzt die darunter und kennt die Details darüber nicht. Prüft von unten nach oben: Ein gestörter Link stört alle Schichten darüber.

---

[en-source]: #0aa94d085ffaf5e7


<!-- _class: content core -->

# Jede Schicht transportiert die Daten der Schicht darüber.

![width:1040px](assets/de/dns-encapsulation.svg)

Eine DNS-Anfrage (Domain Name System) steckt in UDP oder TCP, dann in IP, dann in Ethernet.

Ethernet überquert einen Link; das Ziel packt die Schichten wieder aus.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc768.html">RFC 768, UDP</a> | <a href="https://www.rfc-editor.org/rfc/rfc9293.html">RFC 9293, TCP</a></div>

---

[en-source]: #28c1ef572219e4bd


<!-- _class: content core -->

# Welche Adresse gehört zu data.oceanresearch.test?

Schritt 1 von 5: eine Adresse für den Namen.

![width:940px](assets/de/dns-resolution.svg)

- Ein rekursiver Resolver folgt DNS-Verweisen.
- TTL: wie lange eine Antwort wiederverwendet werden darf.
- A = IPv4, AAAA = IPv6. Der Messpunkt fragt Ocean Research direkt.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc1034.html">DNS: RFC 1034</a> | <a href="https://www.rfc-editor.org/rfc/rfc3596.html">AAAA: RFC 3596</a></div>

---

[en-source]: #1d13a7a676ac75e4

<!-- _class: content core -->

# IP-Adressen benennen Schnittstellen, Präfixe benennen Netze.

| | IPv4 | IPv6 |
|---|---|---|
| Länge | 32 Bit | 128 Bit |
| Schreibweise | `198.51.100.10` | `2001:db8:100::10` |
| Netzpräfix | `198.51.100.0/24` | `2001:db8:100::/48` |
| MAC des nächsten Hops | ARP | Neighbor Discovery |

Die Zahl nach dem Schrägstrich zählt die Bits, die das Netz benennen. Die übrigen Bits nummerieren die Hosts darin. ReefNet betreibt beide Familien nebeneinander.

---

[en-source]: #1fc2d21d4148782c


<!-- _class: content core -->

# Liegt der Dienst im eigenen Netz von Lagoon?

Schritt 2 von 5: ein erster Hop.

![width:1040px](assets/de/local-remote.svg)

- /25: sieben Hostbits, 128 Adressen. Lagoons Netz reicht von 203.0.113.0 bis .127.
- Für .42 sucht der Messpunkt die MAC-Adresse des Zielhosts.
- Für 198.51.100.10 sucht er die MAC-Adresse des Gateways.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc1812.html">RFC 1812, IPv4 routing</a></div>

---

[en-source]: #334bf4e6746817a2

<!-- _class: content core -->

# Wie findet der Sender die <span class="nowrap">MAC-Adresse</span> des nächsten Hops?

![width:800px](assets/de/neighbor-resolution.svg)

<div class="paired-notes">
<div><h2>IPv4: Address Resolution Protocol (ARP)</h2><p>ARP ermittelt die MAC-Adresse zur IPv4-Adresse des nächsten Hops.</p></div>
<div><h2>IPv6: Neighbor Discovery (ND)</h2><p>Neighbor Discovery nutzt ICMPv6 zur Adressauflösung.</p></div>
</div>

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4861.html">ND: RFC 4861</a> | <a href="https://www.rfc-editor.org/rfc/rfc826.html">ARP: RFC 826</a></div>

---

[en-source]: #1794d814c353d00a


<!-- _class: content core -->

# Woher weiß ein Switch, an welchen Port ein Frame gehört?

![width:1040px](assets/de/switch-forwarding.svg)

- Lernen: Quell-MAC am Eingangsport.
- Bekanntes Ziel: Weiterleiten an den gelernten Port.
- Unbekanntes Ziel: Fluten an die zulässigen Ports der Broadcast-Domäne.

<div class="sources"><a href="https://1.ieee802.org/maintenance/802-1q-2022-rev/">IEEE 802.1Q, Bridges and Bridged Networks</a></div>

---

[en-source]: #2e108a4626944ae0

<!-- _class: content core -->

# Welchen nächsten Hop wählt der Router?


Ziel: **198.51.100.200**. Beispiel für eine Weiterleitungstabelle (FIB):

| Präfix | Nächster Hop |
|---|---|
| `0.0.0.0/0` | `10.0.0.1` |
| `198.51.100.0/24` | `10.0.0.2` |
| **`198.51.100.128/25`** | **`10.0.0.3`** |

Alle drei Präfixe passen zu .200. Das /25 legt die meisten Adressbits fest. Der Router leitet das Paket an 10.0.0.3 weiter.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc1812.html">RFC 1812, IPv4 routing</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #13bdf3f4e10dbc9f

<!-- _class: content core -->

# Router ersetzen bei der Weiterleitung den Ethernet-Header.

![width:1040px](assets/de/router-forwarding.svg)

Die Ziel-IP identifiziert den Host bei Ocean Research. Der Router ermittelt den nächsten Hop und trägt dessen Ethernet-Adresse (MAC-Adresse) in einen neuen Frame ein.

<div class="sources"><a href="https://standards.ieee.org/ieee/802.3/10422/">IEEE 802.3-2022, Ethernet</a> | <a href="https://www.rfc-editor.org/rfc/rfc1812.html">RFC 1812, IPv4 routing</a> | <a href="https://www.rfc-editor.org/rfc/rfc8200.html">IPv6: RFC 8200</a> | <a href="https://www.rfc-editor.org/rfc/rfc791.html">IPv4: RFC 791</a></div>

---

[en-source]: #c8141f414b4b4fae

<!-- _class: content core -->

# Woher kennt der Router diese Routen?

Schritt 3 von 5: eine Route durch jedes Netz.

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



---

[en-source]: #214102b2be2ba016


<!-- _class: content core -->

# Wer entscheidet, wie ein Netz seine Nachbarn erreicht?

![width:1040px](assets/de/as-domains.svg)

- AS: eine Routingdomäne mit eigener Verwaltung und externer Routing-Policy.
- Innerhalb des AS findet ein Interior Gateway Protocol (IGP) die Wege.
- Jedes Netz in der Abbildung kann viele Router enthalten.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4271.html">RFC 4271, BGP</a></div>

---

[en-source]: #6b211e820427584d

<!-- _class: content core -->

# Innerhalb von ReefNet wählt OSPF den günstigsten Pfad, zwischen Netzen wählt BGP nach Policy.

| Protokoll | Reichweite | Router teilen | In ReefNet |
|---|---|---|---|
| RIP | Innerhalb eines AS | Distanzen zu Zielen (Distanzvektor) | Nicht genutzt |
| OSPF, <span class="nowrap">IS-IS</span> | Innerhalb eines AS | Beschreibungen aller Links (Link State) | OSPF zwischen den Edge-Routern |
| BGP | Zwischen AS, intern als iBGP | Präfixe mit AS-Pfad und Policy (Pfadvektor) | Zum Kunden und zu beiden Providern |

Innerhalb eines AS gewinnt meist der kürzeste Pfad. Zwischen AS entscheidet zuerst die Geschäftspolicy.

---

[en-source]: #ecd999b021e4cd38


<!-- _class: content core -->

# OSPF minimiert die Summe der Linkkosten.

<div class="figure-explanation">
<img src="assets/de/igp-costs.svg" alt="Beispiel: A erreicht D über B mit Kosten 2 oder über C mit Kosten 7.">
<div>
<p>Dijkstra minimiert die Summe der Linkkosten.<br>Über B: <strong>1 + 1 = 2</strong>. Über C: 5 + 2 = 7.</p>
<p>ReefNet: OSPFv2 für IPv4, OSPFv3 für IPv6-Loopbacks.</p>
<p>Je Version: zwei Full-Nachbarschaften zu einem Nachbarn über zwei Core-Links.</p>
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

[en-source]: #44de7aa768509f03


<!-- _class: content core -->

# BGP tauscht Präfixe und Pfadattribute aus.

BGP (Border Gateway Protocol) ist ein **Pfadvektorprotokoll**: Jedes angekündigte Präfix trägt Attribute wie den AS-Pfad.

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

[en-source]: #2b5d219fd1a41b18

<!-- _class: content core -->

# Welche Adressfamilien handeln die BGP-Peers aus?

- **AFI** (Address Family Identifier): etwa IPv4 oder IPv6.
- **SAFI** (Subsequent Address Family Identifier): etwa Unicast.

| In ReefNet | Beispiele für angekündigte Ziele |
|---|---|
| `ipv4-unicast` | `198.51.100.0/24` |
| `ipv6-unicast` | `2001:db8:100::/48` |

Die Peer-Adresse benennt den Nachbarn der BGP-Session. AFI/SAFI zeigt, welche Routen die Peers darüber austauschen können.

Jede Familie wird getrennt aktiviert und gefiltert.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4760.html">Multiprotocol BGP: RFC 4760</a></div>

---

[en-source]: #d7827fdf263d7a77

<!-- _class: content core -->

# Warum wählt BGP manchmal den längeren AS-Pfad?

Für vergleichbare Routen:

1. Lokale Routingregeln anwenden.
2. Höhere Local Preference bevorzugen, einen Wert, den der Betreiber im eigenen AS vergibt.
3. AS_PATH und weitere Auswahlkriterien vergleichen.

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=edge01.bob1.reefnet.test</code></div>
<div class="terminal-label">Router-CLI</div>
<pre><code>show network-instance default protocols bgp routes ipv4 prefix 198.51.100.0/24</code></pre>
</div>

Eine Kundenroute mit höherer Local Preference kann auch mit längerem AS-Pfad gewinnen.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4271.html">RFC 4271, BGP</a></div>

---

[en-source]: #143be780dc296368

<!-- _class: content core -->

# Transit erreicht das ganze Internet, Peering nur den Peer und seine Kunden.

| | Transit | Peering |
|---|---|---|
| Erreichbarkeit | Der Provider transportiert Kundenverkehr zu anderen Netzen | Peers tauschen eigene Routen und die ihrer Kunden aus |
| Vereinbarung | Der Kunde bezahlt den Provider | Häufig ohne gegenseitige Zahlungen |

Ein **Internet Exchange Point (IXP)** verbindet Netze zum Peering. Über ihn erreichen die Peers auch die Kunden des jeweils anderen. Für jedes weitere Ziel brauchen sie eine passende Route.

Lagoon und Pacific sind die Transit-Provider von ReefNet.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc7908.html">RFC 7908, route leaks</a></div>

---

[en-source]: #a918626da9cd562e


<!-- _class: content core -->

# Wer vergibt die IP-Adressen?

Wer entscheidet, dass Ocean Research `198.51.100.0/24` nutzen darf?

![width:1040px](assets/de/address-hierarchy.svg)

- IANA → regionale Registries (RIRs) → Netze
- Registries entscheiden, wer ein Präfix nutzen darf; das Routing, wohin Pakete gehen.
- ReefNet nutzt Adressen für Dokumentationszwecke.

<div class="sources"><a href="https://www.iana.org/numbers">IANA, Number Resources</a></div>


---

[en-source]: #b70313ba32b432bc

<!-- _class: content core -->

# Was passiert bei TCP und UDP, wenn ein Paket fehlt?

Schritt 4 von 5: eine Verbindung.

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

HTTP-Prüfung vom Messpunkt bei Lagoon zu Ocean Research:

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

[en-source]: #7a7f1cdd9a164681

<!-- _class: content core -->

# Die Antwort braucht einen eigenen Rückweg.

Schritt 5 von 5: ein Rückweg.

![width:1040px](assets/de/response-path.svg)

Der Dienst sucht für die Antwort selbst eine Route. Hin- und Rückweg können auseinanderlaufen. Prüft beide Richtungen, wenn die Prüfung nur von einem Messpunkt aus scheitert.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc1812.html">RFC 1812, IPv4 routing</a></div>

---

[en-source]: #fc0d3ec1ef26998d


<!-- _class: content core -->

# Was meldet das Netz, wenn die Zustellung scheitert?

| Nachricht | Bedeutung |
|---|---|
| Echo Request / Reply | Ping |
| Destination Unreachable | Zustellung nicht möglich |
| Time Exceeded | TTL bzw. Hop Limit abgelaufen |
| Packet Too Big (IPv6) | Paket übersteigt die Link-MTU |

- ICMP (Internet Control Message Protocol) überträgt diese Meldungen.
- MTU (Maximum Transmission Unit): das größte Paket, das ein Link trägt.
- TTL zählt hier die verbleibenden Hops; nichts mit der DNS-TTL zu tun.
- Eine Ping-Antwort zeigt, dass der Host erreichbar ist; HTTP prüft ihr separat.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4443.html">ICMPv6: RFC 4443</a> | <a href="https://www.rfc-editor.org/rfc/rfc792.html">ICMP: RFC 792</a></div>

---

[en-source]: #8417d2c78c58a127


<!-- _class: content core -->

# Welche Hops antworten auf Traceroute?

![width:1040px](assets/de/traceroute-ttl.svg)

- Proben mit steigender TTL (IPv4) bzw. steigendem Hop Limit (IPv6)
- Läuft der Wert ab, kann der Router mit ICMP Time Exceeded antworten.
- Eine fehlende Antwort allein beweist keinen Weiterleitungsfehler.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc1812.html">RFC 1812, IPv4 routing</a></div>

---

[en-source]: #3b97b1406c14ffa2

<!-- _class: content core -->

# Warum klappt der Handshake, aber der Download hängt?

![width:900px](assets/de/pmtud-sequence.svg)

IPv6-Router fragmentieren keine Pakete. Jeder Link muss mindestens 1.280 Byte tragen.

Fehlt die Meldung, kann der Handshake klappen und der Download hängen. Kleinere TCP-Segmente helfen nur TCP. UDP und QUIC brauchen weiterhin Path MTU Discovery.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc8200.html">IPv6: RFC 8200</a> | <a href="https://www.rfc-editor.org/rfc/rfc4890.html">ICMPv6 filtering: RFC 4890</a> | <a href="https://www.rfc-editor.org/rfc/rfc8201.html">PMTUD: RFC 8201</a></div>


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

[en-source]: #16429a245494f949


<!-- _class: content core -->

# Wie gelangen Anfrage und Antwort von Lagoon zu Ocean Research und zurück?

Start am Lagoon-Messpunkt, Ziel `data.oceanresearch.test`. **60 Minuten**, in WSL:
```bash
cd ~;
git clone https://github.com/Stinktopf/network-management-and-monitoring.git;
cd network-management-and-monitoring;
make setup;
make networking;
make task;
```

- `make setup` endet mit READY FOR CLASS.
- Prüft DNS und HTTP, skizziert den Paketpfad. Vergleicht mit Pacific, wiederholt über IPv6.

[Übungsübersicht](https://github.com/Stinktopf/network-management-and-monitoring#exercises)

---

[en-source]: #b37b547e9ec00a14

<!-- _class: content core -->

# Namensauflösung, Weiterleitung und Anwendung lassen sich getrennt prüfen.

| Prüfung | Befund im vorbereiteten Networking-Lab |
|---|---|
| DNS | `data.oceanresearch.test` liefert `198.51.100.10` und `2001:db8:100::10` |
| Nächster Hop | Lagoon nutzt für den entfernten IPv4-Dienst das Gateway `203.0.113.1` |
| Rückweg | Antworten brauchen auf Kundenseite eine Route zum Netz des Messpunkts |
| HTTP | Eine HTTP-Antwort bestätigt den Austausch mit der Anwendung |

Wiederholt die Tests von Pacific und über beide Adressfamilien. Notiert einen Befund, den ihr erklären könnt, und mögliche Abweichungen vom vorbereiteten Zustand.

Ihr könnt jetzt jeden Schritt prüfen, von dem eine Anfrage abhängt. Morgen geht etwas kaputt.

---

[en-source]: #dc0833226def6987

<!-- _class: day core -->
<!-- footer: "Di. 13. Okt. | Tag 2: Netzbetrieb und Automatisierung" -->

## <span>Tag 2</span> <span>Di. 13. Okt.</span>

# <span>Netzbetrieb</span> <span>und Automatisierung</span>

<img class="band" src="assets/band-session.svg" alt="">

---

[en-source]: #a5335542870229cc

<!-- _class: content core bridge -->

# Heute findet und repariert ihr einen Fehler, erst von Hand, dann über eine API.

Gestern hat jede Prüfung geklappt. Heute schlägt eine fehl, und ihr findet heraus, warum.

1. Fehler eingrenzen
2. Von Hand reparieren
3. Über eine API wiederholen
4. Änderungen absichern

---

[en-source]: #5e3012797267d499

<!-- _class: content core -->

# Wo fangt ihr an, wenn ein Nutzer bei Lagoon meldet, dass die Seite von Ocean Research nicht erreichbar ist?

1. Vergleicht beide Messpunkte und Adressfamilien. Verfolgt das Kundenpräfix: Wo fehlt es zum ersten Mal?
2. Behebt den Fehler in der CLI. Löst ihn für die Reparatur per gNMI, der Management-API des Routers, erneut aus. Prüft den Dienst nach beiden Reparaturen.
3. Schaut euch an, wie Betreiber bei einem Backbone-Ausfall noch an ihre Router kamen.

Adressen und Messgrößen beziehen sich auf ReefNet, sofern nichts anderes angegeben ist.

---

[en-source]: #77ff3c775692159e

<!-- _class: content core -->

# Vergleicht beide Quellen und beide Adressfamilien.

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=probe01.bob1.lagoontransit.test</code></div>
<div class="terminal-label">Auf dem Messpunkt bei Lagoon</div>
<pre><code>ping -4 -c 3 -W 1 198.51.100.10;
ping -6 -c 3 -W 1 2001:db8:100::10;</code></pre>
</div>

Mit `exit` zurück. Öffnet in WSL den Messpunkt bei Pacific und wiederholt beide Tests:

```bash
make enter NODE=probe01.bob1.pacifictransit.test;
```

---

[en-source]: #f9c68449a70218eb

<!-- _class: content core -->

# Der Fehler betrifft einen Pfad und eine Adressfamilie.

![width:1040px](assets/de/incident-scope.svg)

Nur von Lagoon über IPv4 ist Ocean Research nicht erreichbar. Von Lagoon über IPv6 und von Pacific über beide IP-Versionen klappt der Test. Verfolgt die IPv4-Route Richtung Lagoon.

---

[en-source]: #d96db37b0343d214

<!-- _class: content core -->

# Eine Route kann konfiguriert und von BGP gewählt sein und trotzdem nicht weitergeleitet werden.

Bevor ihr sucht: Welcher Teil des Routers könnte die Route verlieren?

![width:1040px](assets/de/three-planes.svg)

Über die CLI lesen wir die Konfiguration. BGP wählt eine Route. Die Data Plane leitet das Paket weiter. Der Messpunkt prüft den gesamten Dienstpfad.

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

[en-source]: #7c5df6c902f17c69

<!-- _class: content core -->

# Welche BGP-Route nutzt der Router tatsächlich?

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=edge01.bob1.reefnet.test</code></div>
<div class="terminal-label">Router-CLI</div>
<pre><code>show network-instance default protocols bgp routes ipv4 prefix 198.51.100.0/24
show network-instance default protocols bgp routes ipv6 prefix 2001:db8:100::/48
show network-instance default route-table ipv4-unicast prefix 198.51.100.0/24</code></pre>
</div>

Vergleicht das IPv4-Präfix in der BGP- und der Routingtabelle. Der aktive nächste Hop ist 192.0.2.0 über <code class="nowrap">ethernet-1/1.0</code>. Der IPv6-BGP-Eintrag dient als Kontrolle.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4271.html">RFC 4271, BGP</a></div>

---

[en-source]: #29800decb9d8371e

<!-- _class: content core -->

# Welchem vorgelagerten Provider wird das Kundenpräfix angekündigt?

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

[en-source]: #ae4acc465c45ee2d

<!-- _class: content research -->

# Das Kundenpräfix fehlt beim Export nach Lagoon.

| Befund im vorbereiteten Szenario | Schlussfolgerung |
|---|---|
| Lagoon IPv4 fällt aus, die anderen drei Prüfungen gelingen | Der Fehler betrifft einen Pfad und eine Adressfamilie |
| BGP-Sessions stehen, Edge 01 kennt das Präfix | Nachbarschaft und Empfang funktionieren |
| Edge 01 kündigt das Präfix Lagoon nicht an | Export-Policy für den Lagoon-Peer prüfen |

Welche Export-Policy gilt für die Lagoon-Gruppe? Findet sie, bevor ihr etwas ändert.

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
<div class="terminal-label">Auf dem Messpunkt bei Lagoon</div>
<pre><code>curl --fail --max-time 5 -4 http://198.51.100.10/;
curl --fail --max-time 5 -g -6 &#x27;http://[2001:db8:100::10]/&#x27;;</code></pre>
</div>

<div class="terminal">
<div class="terminal-entry"><strong>Nach exit zurück in WSL</strong><code>make enter NODE=probe01.bob1.pacifictransit.test</code></div>
<div class="terminal-label">Auf dem Messpunkt bei Pacific beide HTTP-Prüfungen wiederholen</div>
</div>

Kehrt mit `exit` zurück und führt `make test` aus.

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
| Prüfung | Beide externen Messpunkte erreichen den Dienst über IPv4 und IPv6 |
| Vorbeugung | Exporte für jeden vorgelagerten Provider und jede Adressfamilie prüfen |

<div class="sources"><a href="https://sre.google/sre-book/postmortem-culture/">Google SRE, Postmortem Culture</a></div>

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
| Mögliche Vorbeugung | Exporte pro vorgelagertem Provider und Adressfamilie prüfen |

<div class="sources"><a href="https://sre.google/sre-book/postmortem-culture/">Google SRE, Postmortem Culture</a></div>

---

[en-source]: #e0f42e2a8108c89a

<!-- _class: content core -->

# ReefNet gibt auch eine Providerroute an einen anderen Provider weiter.

Beim Prüfen der Exporte fiel ein zweites Problem auf, das die Messpunkte nicht zeigten.

edge01 kündigt Lagoon Transit (`192.0.2.2`) diese Routen an:

| Präfix | AS-Pfad | Gelernt von | Übliche Export-Policy |
|---|---|---|---|
| `198.51.100.0/24` | 65000 65010 | Kunde Ocean Research | An alle weitergeben |
| `203.0.113.128/25` | 65000 65200 | Provider Pacific Transit | **Nur an Kunden** |

Während der Störung erhielt Lagoon nur die Pacific-Route. ReefNet lässt sie mit `match protocol bgp` zum Export zu. Lagoon kann Verkehr zu Pacific deshalb über ReefNet schicken.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc7908.html">Route leaks: RFC 7908</a></div>

---

[en-source]: #7cbbd32af07613de

<!-- _class: content core bridge -->

# Was, wenn der Fehler, den ihr von Hand behoben habt, auf fünfzig Routern sitzt?

Um eine Reparatur sicher zu wiederholen, brauchen wir drei Dinge.

1. <span class="was">Ein Router, von Hand</span>
2. Inventar: welcher Router?
3. API: ändern
4. Prüfung: hat es gewirkt?

---

[en-source]: #3e395d1ab4a43e90

<!-- _class: content core -->

# Was sagt das Inventar über Lagoon? Was sehen wir im Betrieb?

| Sicht | Was wir über Lagoon erfahren |
|---|---|
| Inventardatenbank (NetBox) | An welchen Ports Lagoon und ReefNet verbunden sein sollen |
| Router | Welchen nächsten Hop dieser Router für das Präfix wählt |
| Messverlauf in Dashboards (Grafana) | Wann die Schnittstelle zuletzt ihren Zustand gewechselt hat |
| Externer Messpunkt | Ob die Anfrage von Lagoon aus erfolgreich war |

Das Kabel kann dokumentiert und der Port aktiv sein, obwohl die Kundenroute fehlt. Ob das Ziel von Lagoon aus antwortet, prüft der Messpunkt.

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

[en-source]: #22b4731a7034fc53


<!-- _class: content core -->

# CLI-Automatisierung liest Text, modellbasierte APIs liefern strukturierte Daten.

| Ebene | Verfahren | In ReefNet |
|---|---|---|
| CLI | Netmiko über SSH | SR Linux CLI |
| Modell | Native YANG-Modelle und OpenConfig | `srl_nokia-*` und OpenConfig |
| Protokoll | NETCONF, RESTCONF, gNMI | NETCONF 830, gNMI 57400, kein RESTCONF |

- CLI-Tools werten die Textausgabe des Geräts aus.
- Modellbasierte Clients tauschen typisierte Daten über NETCONF oder gNMI (gRPC Network Management Interface).
- YANG: eine Sprache für typisierte Konfigurations- und Zustandsdaten.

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

[en-source]: #cb86bad4db0326f1

<!-- _class: content core bridge -->

# Was bricht, wenn ein Software-Update den Text ändert, den die Netmiko-Prüfung liest?

Die Textprüfung bricht unbemerkt. YANG gibt jedem Wert einen typisierten Pfad, im Lab nutzen wir ihn über gNMI.

1. <span class="was">Netmiko liest Text</span>
2. YANG beschreibt die Daten
3. NETCONF aktiviert per Commit
4. gNMI liest und schreibt Pfade

---

[en-source]: #5a056d379179f48e


<!-- _class: content core -->

# YANG beschreibt Struktur und Typen der Managementdaten.

![width:1040px](assets/de/yang-tree.svg)

- YANG ordnet Daten als Baum; der Schnittstellenname wählt den Listeneintrag.
- Typisierte Blätter: boolesch für enabled, vorzeichenlose Ganzzahl für MTU.
- Der Client kann ungültige Werte vorab verwerfen.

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

[en-source]: #99684fbb19c9db50

<!-- _class: content core -->

# OpenConfig definiert Modelle für mehrere Hersteller.

Die meisten Netze betreiben Router mehrerer Hersteller. Kann ein Skript sie alle lesen?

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

[en-source]: #17b5cf110727ce11


<!-- _class: content core -->

# Ein Confirmed Commit braucht rechtzeitig eine Bestätigung.

![width:1040px](assets/de/confirmed-commit-branches.svg)

- Sofern unterstützt, gilt die Änderung mit einer Frist zur Bestätigung.
- Keine Bestätigung rechtzeitig: Das Gerät nimmt die Änderung zurück.
- Prüft den Dienst vor dem Bestätigen. Testet den Rückweg vor der Wartung.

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

[en-source]: #2bf06235ccefdaf1


<!-- _class: content core -->

# Ein Wartungsplan legt Schritte, Prüfungen und Zuständigkeiten fest.

![width:1040px](assets/de/maintenance-gates.svg)

- Eine Method of Procedure (MOP) nennt Schritte, Prüfungen und wer den Rollback verantwortet.
- Testet zuerst einen Router.
- Weiter erst nach einer Dienstprüfung, mit Abbruchbedingung und funktionierendem Rückweg.

<div class="sources"><a href="https://sre.google/workbook/canarying-releases/">Google SRE Workbook, Canarying Releases</a></div>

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

**60 Minuten:** Schritte 6–8. Repariert per gNMI und prüft den Dienst von beiden Messpunkten. `make hint` liefert die Diagnosebefehle.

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

Lest die Gruppe erneut. Prüft Lagoons Route und HTTP von beiden Messpunkten.

<div class="sources"><a href="https://gnmic.openconfig.net/cmd/set/">gNMIc Set documentation</a></div>

---

[en-source]: #0b8b41db0426365b

<!-- _class: content core bridge -->

# Was macht eine Reparatur, die auf einem Router geklappt hat, auf vielen sicher?

Sie muss abbrechbar, wiederholbar, umkehrbar und nachvollziehbar sein.

1. Abbrechen: gestufter Rollout
2. Wiederholen: idempotent
3. Umkehren: Sollzustand
4. Nachvollziehen: <span class="nowrap">Audit-Trail</span>

---

[en-source]: #5c4f725abe5a2a46

<!-- _class: content core -->

# Ein gestufter Rollout begrenzt die Auswirkung eines Fehlers.

![width:1000px](assets/de/fleet-progress.svg)

Prüft den Istzustand. Ändert einen repräsentativen Router (**Canary**). Erst nach dem Diensttest folgen weitere Geräte. Legt fest, wann ihr abbrecht und wie der Rollback abläuft.

<div class="sources"><a href="https://sre.google/workbook/canarying-releases/">Google SRE Workbook, Canarying Releases</a></div>

---

[en-source]: #1c3fb396e9f70f49

<!-- _class: content core -->

# Telemetrie braucht Leserechte.<br>Änderungen brauchen begrenzte Schreibrechte.

| Identität | Lesen | Schreiben |
|---|---|---|
| Collector | Benötigte Zustandsdaten | Nein |
| Änderungsdienst | Vorabprüfung und Verifikation | Freigegebener Umfang |
| Prüfer | Belege | Nein |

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

[en-source]: #da4ffde0e350650b

<!-- _class: content core -->

# Bei welchem Router müsst ihr vor einem erneuten Versuch den Zustand lesen?

![width:1040px](assets/de/fleet-timeout.svg)

Ein Rollout auf fünf Router, r1 bis r5, läuft in einen Timeout. Unterscheidet bestätigte Ergebnisse von fehlenden Antworten. Was könnte bei einer Wiederholung der gesamten Serie passieren?

<div class="sources"><a href="https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/">AWS Builders Library, safe retries</a></div>

---

[en-source]: #7c4fba4e9794c1a9

<!-- _class: content research -->

# Lest den Zustand von r3 vor dem nächsten Versuch.

| Router | Nächste Maßnahme |
|---|---|
| r1, r2 | Geprüfte Konfiguration beibehalten. |
| r3 | Zustand lesen und Dienst prüfen. Nur die fehlende Änderung wiederholen. |
| r4, r5 | Rollout anhalten, bis r3 geprüft ist. |

Nach dem Timeout kann der Schreibzugriff gescheitert oder nur seine Antwort verloren gegangen sein.

<div class="sources"><a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">gNMI specification, Set transactions</a>.</div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #1af1e689066d46a3

<!-- _class: content core -->

# Stellt den freigegebenen Sollzustand wieder her; ein Backup braucht ihr nur für den exakt gesicherten Stand.

„Stellt den Stand von letztem Dienstag wieder her“ sagt nicht, welchen der beiden ihr meint.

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

[en-source]: #3505baabdcd2ef0f


<!-- _class: content core -->

# GitOps gleicht den Router mit der freigegebenen Konfiguration ab.

![width:1040px](assets/de/git-reconcile.svg)

- Imperatives Skript: sendet eine Änderung einmal.
- GitOps-Controller: gleicht laufend mit Git ab; nimmt Handänderungen zurück.
- Ein Messpunkt prüft die Wirkung auf den Dienst.

<div class="sources"><a href="https://opengitops.dev/">OpenGitOps principles</a></div>

---

[en-source]: #c2091f614c546259

<!-- _class: content core bridge -->

# Jede Reparatur heute setzte voraus, dass ihr den Router noch erreicht.

Inventar, gNMI und GitOps laufen über das Netz, das ihr repariert. Im Oktober 2021 fiel das Backbone von Facebook aus und mit ihm der Fernzugang.

1. Facebook, Oktober 2021
2. Out-of-Band-Zugang
3. Notzugang
4. Eskalation und Remote Hands

---

[en-source]: #2e83fa5e62a4010d


<!-- _class: content core -->

# Warum fiel beim <span class="nowrap">Backbone-Ausfall</span> von Facebook auch DNS aus?

**Facebook, 4. Oktober 2021**

![height:195px](assets/de/facebook-dns-dependencies.svg)

- Eine fehlerhafte Prüfung ließ einen Wartungsbefehl das Backbone trennen.
- Die DNS-Standorte zogen daraufhin ihre Routen zurück.
- Ohne Fernzugang: Reparatur vor Ort, Dienste schrittweise wieder hochgefahren.

<div class="sources"><a href="https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/">Meta outage report (2021)</a> | <a href="https://www.rfc-editor.org/rfc/rfc1958.html#section-3.11">RFC 1958 §3.11</a> | <a href="https://blog.cloudflare.com/october-2021-facebook-outage/">Observed impact</a></div>


---

[en-source]: #71a78cdc828db900

<!-- _class: content core -->

# Wie kommen wir bei einem Netzausfall noch auf den Router?

![width:800px](assets/de/oob-console-path.svg)

- **In-Band-Management** nutzt das Produktionsnetz.
- **Out-of-Band-Management** bietet einen separaten Geräte- oder Konsolenzugang.

Prüft gemeinsame Abhängigkeiten bei Strom, Glasfaser, DNS und Anmeldung. Testet den Zugang bei gestörtem Produktionspfad.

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

[en-source]: #204db1716f16f63f

<!-- _class: content core -->

# Wann brauchen wir Hilfe und von wem?


| Stufe | Ansprechstelle | Wann eskalieren? |
|---|---|---|
| 1 | NOC der aktuellen Schicht | Alarm oder Kundenmeldung |
| 2 | Netzwerktechniker in Bereitschaft | Nach 15 Minuten noch keine Diagnose |
| 3 | Herstellersupport | Verdacht auf Software- oder Hardwarefehler |
| Provider | NOC von Lagoon Transit | Störung auf Anschluss `BOB1-LAGOON-001` |
| Management | Diensthabende Leitung | SLA-Verletzung wahrscheinlich |

NOC: Network Operations Center, rund um die Uhr besetzt. SLA: Service Level Agreement mit dem Kunden (Tag 3).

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

[en-source]: #7c0f35af7eb5bd62

<!-- _class: content core bridge -->

# Zwei weitere Ausfälle, die keine Prüfung eines einzelnen Routers gefunden hätte.

Die Ursache lag außerhalb des Routers, den man zuerst prüft: ein Wartungsauftrag, ein Kabel unterhalb von IP.

1. Eine Wartung trennt Redundanz
2. Ein Kabelschaden unterhalb von IP
3. FCAPS: fünf Aufgaben

---

[en-source]: #9a14a4a78f3b92de


<!-- _class: content core -->

# Eine Wartung trennte mehrere redundante Pfade.

**Google Cloud, 1. September 2026, us-central1**

![height:200px](assets/de/shared-maintenance.svg)

- Inkompatible Transceiver, keine Einzelprüfungen: alle betroffenen Pfade binnen 13&nbsp;Minuten offline.
- Teile von us-central1-b und us-central1-f verloren die Anbindung.
- Behebung: Verkehr umleiten, Originalmodule einbauen, jeden Link prüfen.

<div class="sources"><a href="https://status.cloud.google.com/incidents/J5ia5t9p3g9Q5Wi7r8Ev">Google Cloud report (Sep 2026)</a></div>

---

[en-source]: #1ec4e4482532c8eb


<!-- _class: content core -->

# Kabelschäden können die Laufzeit unterhalb von IP verändern.

**Kabelschäden in der Ostsee, 17.–18. November 2024**

![height:200px](assets/de/hidden-underlay.svg)

- 2.141 Messpunkt-Paare Deutschland–Finnland; 21,5 % behielten denselben IP-Pfad.
- Davon 5,2 % mit mindestens 3 ms mehr Laufzeit; kein zusätzlicher Paketverlust.
- Eine Änderung unterhalb von IP könnte die Verzögerung erklären.

<div class="sources"><a href="https://labs.ripe.net/author/emileaben/a-deep-dive-into-the-baltic-sea-cable-cuts/">RIPE Labs: Baltic Sea (2024)</a></div>

---

[en-source]: #a740eeabc480ea0e

<!-- _class: content core -->

# FCAPS unterscheidet fünf Aufgaben im Netzmanagement.

- **Fault:** Fehler erkennen, eingrenzen und beheben
- **Configuration:** den Sollzustand verwalten
- **Accounting:** Ressourcennutzung zuordnen
- **Performance:** Dienstqualität und Kapazität messen
- **Security:** Zugriff und Änderungen absichern

Heute: Eine Änderung der Configuration (Export-Policy für Lagoon) löst einen Fault aus (Lagoon erreicht den Webdienst über IPv4 nicht).

Morgen fragen wir, wie ReefNet den Fehler vor der Meldung eines Nutzers hätte bemerken können.

<div class="sources"><a href="https://www.itu.int/rec/T-REC-X.700-199209-I/en">ITU-T X.700, management framework</a></div>

---

[en-source]: #b08e4f26d42a32e6

<!-- _class: day core -->
<!-- footer: "Mi. 14. Okt. | Tag 3: Monitoring und Observability" -->

## <span>Tag 3</span> <span>Mi. 14. Okt.</span>

# <span>Monitoring</span> <span>und Observability</span>

<img class="band" src="assets/band-session.svg" alt="">

---

[en-source]: #8e79edb888eaf537

<!-- _class: content core -->

# Heute bemerkt ReefNet den Ausfall bei Lagoon, bevor ein Nutzer ihn meldet.

Am Anfang steht die Frage aus Kundensicht: Lädt die Seite, bevor die Anfrage in einen Timeout läuft?

1. Vergleicht HTTP von Lagoon und Pacific über IPv4 und IPv6.
2. Prüft Routingzustand und verworfene Pakete auf dem betroffenen Pfad.
3. Schätzt anhand einer Beispielregel ab, wie lange ein Ausfall dauern muss, damit der Alarm auslöst.

Die Werte stammen aus ReefNet, sofern nichts anderes angegeben ist.

---

[en-source]: #293379dd2b2b5f0c

<!-- _class: content core -->

# Jedes Monitoring-Signal durchläuft dieselbe Kette.

| Stufe | Frage | Heute |
|---|---|---|
| Messen | Was wird beobachtet? | Messpunkte, Zähler, Logs und Flows |
| Sammeln | Wie kommt es zum Collector? | SNMP, gNMI, Syslog und IPFIX |
| Speichern | Wo liegt die Zeitreihe? | Prometheus |
| Abfragen | Was zeigt sie? | PromQL und Dashboards |
| Alarmieren | Wer muss es wissen? | Regeln und Alarmrouting |
| Reagieren | Was tun wir? | Störungsbericht und RFO |

Fällt eine Stufe aus, sieht das aus wie Stille. Deshalb brauchen veraltete Daten einen eigenen Alarm.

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
| Aktive Prüfung | Gelingt dieser Austausch? | ICMP, TCP, HTTP, DNS |

Eine aktive Prüfung sendet Testverkehr. Passive Messung beobachtet vorhandenen Verkehr. Ohne HTTP-Anfrage liefert ein ruhiger Link auch keine HTTP-Stichprobe.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc7799.html">RFC 7799, active and passive measurement</a> | <a href="https://sre.google/sre-book/monitoring-distributed-systems/">Google SRE, Monitoring Distributed Systems</a></div>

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

[en-source]: #1af0e0200791884a

<!-- _class: content core -->

# Anforderungen an das Monitoring müssen messbar sein.


ReefNets Anforderungen an den Dienst von Ocean Research, gemessen von Lagoon aus:

| Anforderung | Begründung |
|---|---|
| Jeden Ausfall ab **5 s** erkennen | Kurze Link- und BGP-Störungen treffen den Kunden |
| Höchstens **20 HTTP-Anfragen/s** | Der Test selbst darf den Dienst nicht überlasten |
| Veraltete Daten binnen **10 s als unbekannt** markieren | Ein stummer Collector darf nicht als funktionsfähig erscheinen |

---

[en-source]: #43cafb545bb61aaa

<!-- _class: content core -->

# Die gemessene Laufzeit hängt von Endpunkten und Rückweg ab.

![width:1000px](assets/de/traceroute-rtt.svg)

- Die Round-Trip Time (RTT) umfasst beide Wege und die Verarbeitung am Endpunkt.
- Traceroute-Antworten können andere Wege oder Prioritäten haben.
- Ein langsamer Zwischenhop belegt keine langsame Weiterleitung.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc2681.html">RFC 2681, round-trip delay</a> | <a href="https://paris-traceroute.net/">Paris Traceroute paper</a></div>

---

[en-source]: #e7990f695d8518d4

<!-- _class: content core -->

# Was belegt eine erfolgreiche Prüfung?

| Prüfung | Bedeutung eines Erfolgs |
|---|---|
| ICMP Echo | Der adressierte Host hat auf einen Ping geantwortet. |
| TCP Connect | Ein Listener hat den Handshake abgeschlossen. |
| DNS-Abfrage | Der DNS-Server von Ocean Research hat die erwartete Adresse geliefert. |
| HTTP-Anfrage | Der Webserver von Ocean Research hat mit 2xx geantwortet. |
| Traceroute | Die antwortenden Hops zeigen einen Teil des Pfads. |

Die Messpunkte prüfen ICMP, DNS und HTTP. HTTP nutzt eine feste IP und kann bei DNS-Ausfall funktionieren. TCP Connect und Traceroute sind separate Diagnosen.

<div class="sources"><a href="https://sre.google/sre-book/monitoring-distributed-systems/">Google SRE, Monitoring Distributed Systems</a></div>

---

[en-source]: #953c36ef499ed428

<!-- _class: content core -->

# Wann zählt der Messpunkt einen Ping als Erfolg?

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

Jeder Messpunkt startet sechs Prüfungen parallel. Nach der letzten Antwort wartet er eine Sekunde.

| Verlauf einer Runde | Auswirkung |
|---|---|
| Alle Antworten kommen schnell | Zusammen etwa vier HTTP-Anfragen/s |
| Eine Prüfung läuft nach 1 s in den Timeout | Die Runde dieses Messpunkts dauert etwa 2 s plus Overhead |

Prüft anhand der Zeitstempel, ob die Ergebnisse höchstens 10 s alt sind.

---

[en-source]: #785b77107c49a2cd

<!-- _class: content core bridge -->

# Ein Messpunkt zeigt, dass Lagoon ausfällt; Zähler und Logs des Routers zeigen, warum.

Messpunkte prüfen von außen. Zähler, Logs und Flows kommen von innen.

1. SNMP: Zähler
2. Syslog: Ereignisse
3. sFlow: Verkehr
4. gNMI: Streams

---

[en-source]: #ebf63b613ded7e6f

<!-- _class: content core -->

# SNMP unterscheidet Abfragen und Ereignismeldungen.

| Richtung | Nachrichten | Port |
|---|---|---|
| Manager an Agent | Get, GetNext, GetBulk, Set | UDP 161 |
| Agent an Manager | Trap, Inform | UDP 162 |

Simple Network Management Protocol (SNMP):

- GetBulk liest mehrere Objekte zugleich.
- Trap: unbestätigt. Inform: Bestätigung und Wiederholung.
- SNMPv2c: Community-String im Klartext. SNMPv3: Authentifizierung und Verschlüsselung.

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

[en-source]: #f311914021d63559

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

<div class="sources">Quellen: <a href="https://www.rfc-editor.org/rfc/rfc3416.html#section-4.2.2">RFC 3416, §§4.2.2–4.2.3</a>, <a href="https://www.rfc-editor.org/rfc/rfc2863.html">RFC 2863, IF-MIB</a>.</div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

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

[en-source]: #c519a777df799d9a

<!-- _class: content core -->

# Wann ist die OSPF-Nachbarschaft auf edge01 ausgefallen?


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

[en-source]: #ad82d455abf6d180

<!-- _class: content core -->

# Syslog über UDP kann genau das Ereignis verlieren, das ihr braucht.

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

[en-source]: #efda1312d9778a04

<!-- _class: content core -->

# Welcher Verkehr füllt den Lagoon-Link?

| Protokoll | Datenformat | Erfassung |
|---|---|---|
| NetFlow v5 (Cisco) | Feste Felder, nur IPv4 | Flow-Cache |
| NetFlow v9 (Cisco, RFC 3954) | Templates, IPv6 und MPLS | Flow-Cache |
| IPFIX (IETF, RFC 7011) | Templates auf Basis von v9 | Exporter legt Felder fest |
| sFlow (InMon, RFC 3176) | Paketstichproben und Zähler | Kein Cache pro Flow |

IPFIX kann einen ganzen Flow zusammenfassen. sFlow liefert ausgewählte Paketheader und regelmäßig Zählerstände.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc3176.html">sFlow: RFC 3176</a> | <a href="https://www.rfc-editor.org/rfc/rfc7011.html">IPFIX: RFC 7011</a> | <a href="https://www.rfc-editor.org/rfc/rfc3954.html">NetFlow v9: RFC 3954</a></div>


---

[en-source]: #075ec36ca7c0731a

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

---

[en-source]: #7fdbafc43d4829b8

<!-- _class: content core -->

# BOB1 streamt gNMI alle 1–2 s, statt SNMP abzufragen.

| | SNMP | gNMI |
|---|---|---|
| Datenmodell | MIB, numerische OIDs | YANG, benannte Pfade |
| Schnittstelle | `ifIndex`, nach Neustart ggf. neu | Schnittstellenname |
| Übermittlung | Abfragen und Benachrichtigungen | Get und Subscribe |
| Ereignisse | Trap, Inform | ON_CHANGE-Subscription |
| BOB1 | Nicht eingerichtet | gNMIc, alle 1–2 s |

SNMP-Polling und Streaming-Telemetrie können parallel laufen.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc3416.html">RFC 3416, SNMP operations</a> | <a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">gNMI specification</a></div>

---

[en-source]: #dbb723a3c74ead2d

<!-- _class: content core -->

# Was wissen wir nach einer Unterbrechung der Telemetrie?

![width:1000px](assets/de/gnmi-reconnect-gap.svg)

- Jedes Update nennt Gerät, Pfad, Zeit und Änderung.
- Nach der Pause sehen wir den aktuellen Zustand; Änderungen dazwischen können fehlen.
- ReefNet erfasst Ports jede Sekunde, BGP und OSPF alle zwei Sekunden.

<div class="sources"><a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">OpenConfig, gNMI specification</a></div>


---

[en-source]: #316d87e13d7dcd40

<!-- _class: content core -->

# Wann liefert eine gNMI-Subscription Updates?

![width:1040px](assets/de/gnmi-subscription-modes.svg)

Für Verkehrsraten liest STREAM mit SAMPLE regelmäßig den Bytezähler. Für kurze Linkausfälle (Flaps) eignet sich ON_CHANGE, sofern der Router es unterstützt.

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

[en-source]: #a8f93ed45d359742

<!-- _class: content core -->

# Behandelt eine fehlende Messung als unbekannt, nie als null.

![width:1040px](assets/de/zero-missing-deleted.svg)

Null ist ein Messwert. Fehlt die Messung, ist der Zustand unbekannt. Eine Löschung entfernt das Objekt. Ein Ersatzwert von null ließe einen Collector-Ausfall wie einen ruhenden Port aussehen.

<div class="sources"><a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">OpenConfig, gNMI specification</a></div>

---

[en-source]: #c9bfb556d3a25069

<!-- _class: content core bridge -->

# Wo liegen die Daten, und wie stellen wir ihnen Fragen?

Prometheus speichert die Werte, PromQL und Dashboards fragen sie ab.

1. Prometheus speichert Zeitreihen
2. PromQL berechnet Raten
3. Dashboards beantworten Fragen
4. Perzentile zeigen lange Wartezeiten

---

[en-source]: #cdce392687421fcc

<!-- _class: content core -->

# Metriken und Logs nehmen in ReefNet getrennte Wege.

![width:1000px](assets/de/reefnet-telemetry.svg)

Prometheus sammelt Metriken, Loki speichert Logs, Grafana zeigt beides. Mit PromQL unter `http://localhost:9090` könnt ihr die Daten hinter einem Panel untersuchen.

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

Die Zeile bedeutet: Der IPv4-ICMP-Test dieses Messpunkts war erfolgreich (1). Die Labels identifizieren den Test. Prometheus ergänzt den Abfragezeitpunkt.

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a> | <a href="https://prometheus.io/docs/instrumenting/exposition_formats/">Prometheus: exposition format</a></div>

---

[en-source]: #1bd41bd076fd9bc4

<!-- _class: content core -->

# Eine neue Abfrage kann eine alte Messung liefern.

![height:180px](assets/de/telemetry-timestamps.svg)

Der Exporter speichert den Start jeder Prüfrunde. Diese Abfrage liefert ihr Alter in Sekunden:

```promql
time() - reefnet_probe_last_run_timestamp_seconds
```

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a></div>

---

[en-source]: #4ce8daeed074743e

<!-- _class: content core -->

# Metrikname und Labels identifizieren eine Zeitreihe.

![height:175px](assets/de/time-series-samples.svg)

```promql
reefnet_interface_in_bps{source="edge01.bob1.reefnet.test",
                       interface_name="ethernet-1/3"} / 1e6
```

Die Abfrage wählt den eingehenden Verkehr am Lagoon-Port von Edge 01 und rechnet bit/s in Mbit/s um.

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a></div>

---

[en-source]: #406a0d73cf00216b

<!-- _class: content core -->

# Counter zählen Ereignisse, Gauges zeigen aktuelle Werte.

![width:1040px](assets/de/counter-gauge.svg)

- Counter: zählt Ereignisse oder Byte, kann zurückgesetzt werden. Raten aus Zählerdifferenzen.
- Gauge: steigt und fällt, etwa die DNS-Laufzeit. Gilt zum Messzeitpunkt.

<div class="sources"><a href="https://prometheus.io/docs/prometheus/latest/querying/functions/#rate">Prometheus, rate()</a> | <a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a></div>

---

[en-source]: #b1dfc4e45b961696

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

Was passiert mit der Zahl der Zeitreihen (Kardinalität), wenn wir das Label `request_id` ergänzen? Wohin gehört die Kennung?

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a> | <a href="https://prometheus.io/docs/practices/naming/#labels">Prometheus: metric labels</a></div>

---

[en-source]: #ce6121683791201e

<!-- _class: content core -->

# Einzelne Request-IDs gehören in Logs oder Traces.

Jede neue Request-ID erzeugt eine eigene Zeitreihe.

Wählt Labels mit begrenzter Wertemenge, etwa Quelle, Prüftyp oder IP-Version. Einzelne Request-IDs gehören in Logs oder Traces.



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

[en-source]: #4bdf2a3a84f8701c

<!-- _class: content core -->

# Nach einem Zähler-Reset gilt die einfache Differenz nicht mehr.


`in-octets` auf `edge01.bob1.reefnet.test`, Schnittstelle `ethernet-1/3`:

![height:200px](assets/de/counter-reset.svg)

$$\frac{8 \times 31{,}25\ \mathrm{MB}}{10\ \mathrm{s}}=\frac{8 \times 37{,}5\ \mathrm{MB}}{12\ \mathrm{s}}=25\ \mathrm{Mbit/s} \qquad \text{über den Reset: } \frac{8 \times (0{,}02-32{,}25)\ \mathrm{MB}}{10\ \mathrm{s}}=-25{,}8\ \mathrm{Mbit/s}$$

25 Mbit/s sind **50 %** der Lagoon-Anbindung. Prometheus berücksichtigt Resets in `rate()`.

<div class="sources"><a href="https://prometheus.io/docs/prometheus/latest/querying/functions/#rate">Prometheus, rate()</a> | <a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #51931ad43ae79c7b

<!-- _class: content core -->

# Erklärt die mittlere DNS-Laufzeit auch die längsten Wartezeiten?

![width:1040px](assets/de/dns-check-latencies.svg)

Fünf dieser 100 synthetischen Prüfungen dauerten 500 ms. Was sagt der **Mittelwert von 44 ms** über die Verteilung aus?

---

[en-source]: #fa146221303e6f0e

<!-- _class: content core -->

# Der Mittelwert verdeckt die langen Wartezeiten.

Synthetische Messreihe: 95 DNS-Anfragen dauern 20 ms, fünf dauern 500 ms.

$$\frac{95\times20+5\times500}{100}=44\ \mathrm{ms}$$

| Sicht | Was wir erkennen |
|---|---|
| Median | 20 ms in der Mitte der sortierten Werte |
| p95 | 20 ms an Rang 95 (Nearest Rank) |
| p99 | Der 99. sortierte Wert ist 500 ms: die langen Wartezeiten werden sichtbar |
| Histogramm | Zwei Gruppen, darunter die fünf langen Wartezeiten |

ReefNets `quantile_over_time()` nutzt abgefragte Gauges. Wird der Wert einer langsamen Prüfrunde mehrfach abgefragt, zählt er mehrfach.

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a> | <a href="https://prometheus.io/docs/prometheus/latest/querying/functions/#aggregation_over_time">Prometheus: range aggregations</a></div>


---

[en-source]: #adb8a78777c2ec0c

<!-- _class: content core -->

# Kurze Ausfälle können zwischen zwei Messungen liegen.

![width:1000px](assets/de/sampling-phase.svg)

- Ein Ausfall von 6&nbsp;s passt zwischen zwei Messungen im Abstand von 10&nbsp;s.
- Verschiebt ihn in der Grafik: Nur eine Prüfung innerhalb der Störung schlägt fehl.
- Kürzere Abstände verbessern die Erkennung.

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

| DNS-Messpunkt | Abfragen | In 20 ms | In 500 ms | p95 |
|---|---:|---:|---:|---:|
| Lagoon | 100 | 94 | 6 | 500 ms |
| Pacific | 100 | 100 | 0 | 20 ms |
| Beide Messpunkte | 200 | 194 | 6 | **20 ms** |

194 von 200 Abfragen dauern 20 ms. Das sind bereits 97 %. Wer die beiden p95-Werte mittelt, käme auf 260 ms.

In Prometheus lassen sich bei gleichen Bucket-Grenzen die Häufigkeiten addieren. Aus dem gemeinsamen Histogramm lässt sich das p95 schätzen.

<div class="sources"><a href="https://prometheus.io/docs/practices/histograms/">Prometheus, histograms and quantiles</a> | <a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #096a86cdac982d81

<!-- _class: content core -->

# Was bremst einen zu schnellen Telemetriesender?

Bei **Gegendruck** (Backpressure) bremst der Empfänger den Sender. Andere Systeme puffern, bündeln oder verwerfen Updates.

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

[en-source]: #9c331829f1d590ca

<!-- _class: content core -->

# Was begrenzt den Durchsatz auf dem Lagoon-Link?

![width:1000px](assets/de/capacity-bottleneck.svg)

Lagoon-Link: 50&nbsp;Mbit/s, höchstens 10.000 Pakete/s. Erst vorhersagen, dann messen:

- Welche Grenze erreicht ihr zuerst bei 60&nbsp;Mbit/s?
- Und bei 75&nbsp;Mbit/s mit Datagrammen von 1.200 Byte?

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

[en-source]: #e3560514d26e2b34

<!-- _class: content core bridge -->

# Weckt jemanden nur, wenn der Dienst 5&nbsp;s oder länger ausgefallen ist.

Ungewöhnliche Werte, bei denen der Dienst weiterläuft, gehören aufs Dashboard.

1. Alarm bei gescheiterter Prüfung
2. Alarm weiterleiten
3. Erkennungszeit messen
4. Fehlerbudget einteilen

---

[en-source]: #7b0aff2c54af0aec

<!-- _class: content core -->

# Alarmiert, wenn HTTP-Prüfungen scheitern; Anomaliewerte dienen der Diagnose.

| Detektor | Wann löst er aus? |
|---|---|
| Fester Schwellwert | Ein Wert überschreitet eine Dienst- oder Kapazitätsgrenze |
| Statistische Regelkarte | Eine laufende Schätzung verlässt die Grenzen der üblichen Streuung |
| Gelernter Anomaliewert | Merkmalskombination ungewöhnlich gegenüber Trainingsdaten |

- Ein Backup kann auffallen, obwohl HTTP funktioniert.
- Eine gescheiterte HTTP-Prüfung kann auch auf ruhigem Link einen Ausfall zeigen.
- BGP-Ereignisse und Discards helfen bei der Diagnose.

<div class="sources"><a href="https://sre.google/sre-book/monitoring-distributed-systems/">SRE book: monitoring</a> | <a href="https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc324.htm">NIST, EWMA control charts</a> | <a href="https://scikit-learn.org/stable/modules/outlier_detection.html">Novelty and outlier detection</a></div>

---

[en-source]: #32d1bd08f570a07d

<!-- _class: content core -->

# Wie leitet der Alertmanager Alarme weiter?

![width:1000px](assets/de/alert-path.svg)

- **Grouping** bündelt Alarme.
- **Inhibition** unterdrückt Folgealarme, die ein anderer Alarm erklärt.
- Ein **Silence** schaltet geplante Ereignisse stumm.

In ReefNet ist kein Alertmanager für Benachrichtigungen eingerichtet.

<div class="sources"><a href="https://prometheus.io/docs/alerting/latest/overview/">Prometheus, Alertmanager</a> | <a href="https://prometheus.io/docs/alerting/latest/alertmanager/">Alertmanager</a></div>

---

[en-source]: #f03913b41fbac10b

<!-- _class: content core -->

# Eine Regel, die 30 s wartet, übersieht jeden kürzeren Ausfall.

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

- Die Regel prüft ICMP; `for: 30s` hält den Alarm zurück, bis der Fehler 30 s anhält.
- Fehlen Ping-Antworten fünf Sekunden lang, endet die Störung vor dem Alarm.
- Für den Webdienst wählt ihr die HTTP-Prüfung.

<div class="sources"><a href="https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/">Prometheus: alerting rules</a></div>

---

[en-source]: #fc0001f3adcdd81a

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

<div class="sources"><a href="https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/">Prometheus: alerting rules</a>. Zeiten aus den Einstellungen des ReefNet-Labs abgeleitet.</div>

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

[en-source]: #8fdcdc0de7083c8b

<!-- _class: content core -->

# Wie viele fehlgeschlagene Prüfungen verträgt der Dienst im Monat?

Ein **Service Level Indicator (SLI)** misst das Dienstverhalten. Ein **Service Level Objective (SLO)** legt Ziel und Zeitfenster fest.

$$SLI=\frac{\text{erfolgreiche gewertete Anfragen}}{\text{alle gewerteten Anfragen}}$$

Für 10.000 abgeschlossene IPv4-Prüfungen von Lagoon mit einem SLO von 99,9 %:

$$10000(1-0.999)=10\text{ zulässige Fehler}$$

Nach sechs Fehlern bleiben vier. Meldet fehlende Prüfungen separat. ReefNets `avg_over_time(reefnet_probe_success[1h])` mittelt die abgefragten Testergebnisse.

<div class="sources"><a href="https://sre.google/sre-book/service-level-objectives/">Google SRE, Service Level Objectives</a> | <a href="https://sre.google/workbook/implementing-slos/">Google SRE: implementing SLOs</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #e37aa6188af1d7c8

<!-- _class: content core -->

# Ein SLA vereinbart Folgen für verfehlte Dienstzusagen.

Ein **Service Level Agreement (SLA)** vereinbart mit dem Kunden Leistung und Konsequenzen. Ein strengeres internes SLO schafft Spielraum vor der Vertragsgrenze.

| | Ocean Research, Beispiel |
|---|---|
| Dienst | `data.oceanresearch.test` über IPv4 und IPv6 |
| Gemessen durch | ReefNet-Messpunkte bei Lagoon und Pacific |
| Verfügbarkeit | 99,9 % der gewerteten Zeit: rund 43 Minuten Ausfall in 30 Tagen ohne Ausnahmen |
| Ausnahmen | Angekündigte Wartungsfenster |
| Bei Verletzung | Gutschrift |

<div class="sources"><a href="https://sre.google/sre-book/service-level-objectives/">Google SRE, Service Level Objectives</a></div>

---

[en-source]: #80aa389c3450898b

<!-- _class: content core -->

# Wie schnell verbrauchen Fehler das Budget?


Burn Rate = beobachteter Fehleranteil / erlaubter Fehleranteil. Bei 99,9 % SLO über 30 Tage sind 0,1 % Fehler erlaubt.

<div class="figure-explanation">

![Verbrauchtes Fehlerbudget über 30 Tage für Burn Rates 1, 6 und 14,4](assets/de/burn-rate-budget.svg)

<div>

$$\text{Verbrauch}=\text{Burn Rate}\times\frac{\text{Fenster}}{30\ \text{d}}$$

| Fenster | Burn | Verbrauch | Maßnahme |
|---|---:|---:|---|
| 1 h | 14,4 | 2 % | Alarm |
| 6 h | 6 | 5 % | Alarm |
| 3 d | 1 | 10 % | Ticket |

Das gilt bei gleichmäßigem Volumen. Prüft vorher ein kürzeres Fenster.

</div>
</div>

<div class="sources"><a href="https://sre.google/workbook/alerting-on-slos/">SRE workbook: alerting on SLOs</a></div>

---

[en-source]: #92d0ae320d3853e8

<!-- _class: content core bridge -->

# Was passiert, nachdem der Alarm ausgelöst hat?

Jemand übernimmt, stellt den Dienst wieder her und hält fest, wann der Fehler erkannt wurde und wann der Dienst zurückkam.

1. Zeit bis zur Erkennung
2. Zeit bis zur Wiederherstellung
3. Bericht: der RFO

---

[en-source]: #69dcfbe7223bfa88

<!-- _class: content core -->

# Haltet Erkennungs- und Wiederherstellungszeit getrennt fest.

![width:1040px](assets/de/incident-intervals.svg)

- Beide Uhren starten mit dem Fehler.
- Erkennung endet beim ersten Signal, Wiederherstellung beim funktionierenden Dienst.
- Quittierung: jemand übernimmt den Fall.

<div class="sources"><a href="https://sre.google/sre-book/service-level-objectives/">Google SRE, Service Level Objectives</a></div>

---

[en-source]: #2c71bde3f7c7702a

<!-- _class: content core -->

# Jede Monitoring-Anforderung braucht eine eigene Prüfung.

| Anforderung | Test |
|---|---|
| Jeden Ausfall ab 5&nbsp;s erkennen | Den HTTP-Ausfall zu verschiedenen Zeitpunkten zwischen zwei Messungen auslösen |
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
| Auswirkung | Dauer, Adressfamilie und betroffene Messpunkte |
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
| Erkennung | Fehlgeschlagene Prüfung und Zeitstempel der Ereignisse heranziehen |
| Ursache | Die Export-Policy der Gruppe filterte das IPv4-Kundenpräfix |
| Wiederherstellung | Policy-Zuordnung entfernt, Route wieder sichtbar, Dienstprüfungen erfolgreich |
| Frühwarnung | Alarm auf Dienstausfall mit geprüfter Erkennungszeit |

Berichtet das erste beobachtete Signal und die Zeit bis zur Wiederherstellung. Verwendet die Zeitstempel eures Laufs.

<div class="sources"><a href="https://sre.google/sre-book/postmortem-culture/">Google SRE, Postmortem Culture</a>. Störungsbeispiel aus ReefNet.</div>

---

[en-source]: #aea5be0f784a8cab

<!-- _class: day research -->
<!-- footer: "Fr. 30. Okt. | Workshop 1: Forschungsfragen und Quellen" -->

## <span>Workshop 1</span> <span>Fr. 30. Okt.</span>

# <span>Forschungsfragen</span> <span>und Quellen</span>

<img class="band" src="assets/band-session.svg" alt="">

---

[en-source]: #2dc2be3c4d104803

<!-- _class: content research bridge -->

# Die Lab-Tage haben eine Frage hinterlassen, die kein Dashboard beantwortet.

An Tag 3 fiel ein Ausfall von 6&nbsp;s zwischen zwei Messungen im Abstand von 10&nbsp;s. Erkennt eine Prüfung jede Sekunde jeden Ausfall ab 5&nbsp;s?

1. Ein Netz erkunden
2. Die Frage stellen
3. Mit einer Hypothese vorhersagen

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

[en-source]: #55d2b6723e1e0473

<!-- _class: content research -->

# Ein Präfix kann in RIS sichtbar und für Atlas-Probes trotzdem unerreichbar sein.

![width:1000px](assets/de/public-vantage-points.svg)

RIPE-Atlas-Probes senden Anfragen aus realen Netzen. RIPE-RIS-Collectors erfassen BGP-Ankündigungen. Ein Präfix kann in RIS sichtbar sein, obwohl die Atlas-Probe keine Antwort erhält.

<div class="sources"><a href="https://www.ripe.net/analyse/internet-measurements/ripe-atlas/how-ripe-atlas-works/">RIPE NCC, How RIPE Atlas works</a> | <a href="https://ris.ripe.net/">RIPE NCC, Routing Information Service</a></div>

---

[en-source]: #9e8e028faaee8eb1

<!-- _class: content research -->

# Routerkonfigurationen lassen sich vor der Inbetriebnahme untersuchen.

Wie der Exportfehler von Tag 2 lässt sich ein Policy-Fehler finden, bevor er in Betrieb geht.

**Frage:** Kann die geplante Konfiguration ein Ziel isolieren?

- Fogel et al. berechneten aus Konfigurationen, wohin die Router Pakete weiterleiten würden.
- Betreiber zweier Hochschulnetze bestätigten und korrigierten die aufgedeckten Fehler.
- Ein physischer Fehler wie ein Kabelbruch braucht weiterhin eine Messung im laufenden Netz.

<div class="sources"><a href="https://www.usenix.org/conference/nsdi15/technical-sessions/presentation/fogel">Fogel et al., NSDI 2015</a></div>

---

[en-source]: #3d141ed51eba369d

<!-- _class: content research -->

# Die Forschungsfrage bestimmt, was wir erheben.

| Ziel | Frage zum Netz | Beleg |
|---|---|---|
| Beschreiben | Wie oft brechen BGP-Sessions ab? | Zustandswechsel pro Router und Tag |
| Erklären | Warum schalten Betreiber Alarme stumm? | Berichte über konkrete Entscheidungen und Ausnahmen |
| Effekt schätzen | Erkennt eine Prüfung jede Sekunde mehr Ausfälle? | Dieselben Störungen mit Prüfungen im Abstand von einer und von fünf Sekunden beobachten |
| Vorhersagen | Wie stark wird der Link in der nächsten Minute ausgelastet sein? | Prognose vor der nächsten Messung speichern |

<div class="sources"><a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., Experimentation in Software Engineering</a></div>

---

[en-source]: #9a0ca341cb331a96

<!-- _class: content research -->

# Wie wird aus einer Beobachtung eine prüfbare Erklärung?

![width:1000px](assets/de/empirical-cycle.svg)

- Exploration: Beobachtungen legen eine Erklärung nahe.
- Bestätigung: Was müssten wir sehen, wenn sie stimmt?
- Das prüfen wir mit neuen Daten, sodass die Erklärung scheitern kann.

<div class="sources"><a href="https://plato.stanford.edu/entries/popper/">Popper, Stanford Encyclopedia of Philosophy</a></div>


---

[en-source]: #8b108699aae67321

<!-- _class: content research -->

# Ein Gegenbeispiel kann eine allgemeine Aussage widerlegen.

**Behauptung:** Jedes Kundenpräfix bleibt nach jedem einzelnen Core-Link-Ausfall erreichbar.

| Beleg | Was daraus folgt |
|---|---|
| Ein zulässiger Ausfall isoliert ein Präfix | Das Gegenbeispiel widerlegt die Behauptung. |
| Alle getesteten Ausfälle bestanden | Für diese Tests blieb die Erreichbarkeit erhalten. |
| Ein Beweis umfasst alle zulässigen Ausfälle | Die Garantie gilt unter den Modellannahmen. |

<div class="sources"><a href="https://plato.stanford.edu/entries/popper/">Popper, Stanford Encyclopedia of Philosophy</a> | <a href="https://www.usenix.org/conference/nsdi15/technical-sessions/presentation/fogel">Fogel et al., NSDI 2015</a></div>

---

[en-source]: #180b1f3034918519

<!-- _class: content research -->

# Eine Hypothese sagt voraus, was sich unter geänderten Bedingungen tut.

Tag 3: Ein Ausfall von 6&nbsp;s passte zwischen zwei Messungen im Abstand von 10&nbsp;s. ReefNet muss jeden Ausfall ab 5&nbsp;s erkennen.

Entscheidet die Abtastung, was wir verpassen, dann sollte:

- eine Prüfung jede Sekunde jeden solchen Ausfall erkennen
- eine Prüfung alle fünf Sekunden einige verpassen
- von der Länge abhängen, ob ein Ausfall verpasst wird

Verpasst auch die sekündliche Prüfung solche Ausfälle, ist die Erklärung falsch.

<div class="sources"><a href="https://doi.org/10.1214/10-STS330">Shmueli, To Explain or to Predict?</a></div>

---

[en-source]: #50f7ad3b6728d9a5

<!-- _class: content research bridge -->

# Bevor wir eine Studie planen: Wer hat das schon gemessen?

Hat jemand unsere Frage beantwortet, bauen wir darauf auf. Wenn nicht, begründen wir, warum sie offen ist.

1. Literatur suchen
2. Quelle bewerten
3. In Durchgängen lesen
4. Korrekt wiedergeben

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

[en-source]: #fcdf7da2865c3c8a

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

[en-source]: #e513a662d0a2e143

<!-- _class: content research -->

# An diesen Orten erscheint Netzwerkforschung.

| Publikationsort | Typische Beiträge |
|---|---|
| [IEEE/IFIP NOMS](https://www.comsoc.org/conferences-events/ieeeifip-network-operations-and-management-symposium-2026) | Betrieb, Management und Automatisierung von Netzen |
| [CNSM](https://www.cnsm-conf.org/2026/about.html) | Managementsysteme, Telemetrie und Orchestrierung |
| [ACM IMC](https://conferences.sigcomm.org/imc/2026/cfp/) | Messung und Analyse des Internetverhaltens |
| [IEEE TNSM](https://www.comsoc.org/publications/journals/ieee-transactions-network-and-service-management) | Zeitschriftenartikel zum Netz- und Dienstmanagement |
| [ACM SIGCOMM](https://www.sigcomm.org/events/sigcomm-conference) | Netzarchitekturen, Mechanismen und Systeme |
| [USENIX NSDI](https://www.usenix.org/conferences/byname/178) | Entwurf und praktische Evaluation vernetzter Systeme |
| [IEEE INFOCOM](https://www.comsoc.org/conferences-events/ieee-international-conference-computer-communications-2026) | Netzprotokolle, Algorithmen und Leistungsbewertung |
| [ACM CoNEXT](https://www.sigcomm.org/events/conext-conference) | Neue Netztechnologien und Systeme |
| [IEEE Transactions on Networking](https://www.comsoc.org/publications/journals/ieee-tnet) | Zeitschriftenartikel zur Netzwerkforschung |
---

[en-source]: #8b5c45f21c8c5082

<!-- _class: content research -->

# RFCs sagen, was Protokolle leisten müssen; Betreibertreffen zeigen, was in der Praxis kaputtging.

| Gemeinschaft | Was ihr dort findet |
|---|---|
| [IETF](https://www.ietf.org/about/introduction/) | Arbeitsgruppen für interoperable Protokolle und Standards |
| [IRTF](https://www.irtf.org/) | Forschungsgruppen zu langfristigen Internetfragen |
| [RIPE Meetings](https://www.ripe.net/community/) | Routing, Adressierung, Messung und Koordination |
| [DENOG](https://www.denog.de/) und [NANOG](https://nanog.org/) | Backbone-Betrieb, Peering und Störungsberichte |
| [NAF und AutoCon](https://networkautomation.forum/) | Netzautomatisierung, Orchestrierung und Werkzeuge |

Prüft für jede Aussage, die ihr dort findet, welche Belege sie trägt.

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

[en-source]: #85dd0c218d1b84c0

<!-- _class: content research -->

# Welches Problem aus dem Netzbetrieb möchtet ihr untersuchen?

Wählt etwas, das ihr an einem Netz verstehen wollt. Nutzt eine eurer Quellen, um daraus eine Frage zu machen, die ihr selbst untersuchen könnt.

Bringt euer vorläufiges Thema und eine offene Frage zur Beratung mit. Wenn eure Gruppe noch nicht steht, könnt ihr allein anfangen.

Aus euren Quellen entsteht später der Abschnitt zu verwandten Arbeiten.

<div class="sources"><a href="https://mitcommlab.mit.edu/eecs/commkit/thesis-proposal/">MIT: research proposals</a></div>

---

[en-source]: #dbd185121cf38aa4

<!-- _class: day research -->
<!-- footer: "Fr. 13. Nov. | Workshop 2: Versuchsplanung" -->

## <span>Workshop 2</span> <span>Fr. 13. Nov.</span>

# <span>Versuchsplanung</span>

<img class="band" src="assets/band-session.svg" alt="">

---

[en-source]: #1621363ec6ad0da4

<!-- _class: content research bridge -->

# Wie überzeugt ihr ein skeptisches Betriebsteam, dass eine Alarmregel jeden Ausfall ab 5&nbsp;s erkennt?

Heute entwerft ihr einen fairen Vergleich zweier Regeln und testet ihn im Pilotlauf.

1. Aussage festlegen
2. Design wählen
3. Studie pilotieren

---

[en-source]: #1da1f19ce9e819e2

<!-- _class: content research -->

# Was wollt ihr zeigen und wie könnt ihr das prüfen?

![width:1000px](assets/de/design-logic.svg)

- Ein Trace zeigt den Ablauf unter einer Routingregel.
- Effekt einer anderen Regel? Dafür brauchen wir einen Vergleich.
- Erreichbarkeit bei allen zulässigen Fehlern? Dafür brauchen wir ein Modell dieser Fehler.

Heute wählt ihr ein Design und legt fest, was der erste Pilotversuch klären soll.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section1/pri1.htm">NIST, experimental design</a></div>

---

[en-source]: #5b47ac8a0d540f03

<!-- _class: content research -->

# Welches Studiendesign passt zu welcher Frage?

| Design | Geeignet für | Herausforderung |
|---|---|---|
| Kontrolliertes Experiment | Wirkung einer gezielten Änderung | Einfluss isolieren, Übertragbarkeit prüfen |
| Beobachtungsstudie | Verhalten unter bestehenden Bedingungen | Auswahl und Störfaktoren |
| Fallstudie | Einen Fall anhand mehrerer Quellen untersuchen | Fallauswahl und Kontext |

Ein nächtliches Backup kann Last und Verzögerung zugleich erhöhen. Prüft Vorhersagen an späteren Beobachtungen. Für eine kausale Aussage variiert ihr die Last bei festem Backupzeitplan.

<div class="sources"><a href="https://doi.org/10.1214/10-STS330">Shmueli, explanation and prediction</a> | <a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., Experimentation in Software Engineering</a></div>

---

[en-source]: #8648b1b9a9f09e7f

<!-- _class: content research -->

# Welche Garantie geben zwei unabhängige Pfade?

![width:900px](assets/de/core-link-proof.svg)

Jeder physische Link ist eine Kante. Fällt eine Kante aus, bleibt bei laufenden Routern ein Pfad übrig. Ein gemeinsames Leerrohr kann beide Links zugleich außer Betrieb setzen.

Der Graph beweist Konnektivität im angenommenen Fehlermodell. Für die Konvergenzzeit braucht ihr eine Uhr und eine Beobachtung im laufenden Netz.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4202.html">RFC 4202, shared risk link groups</a></div>

---

[en-source]: #a808e97639525741

<!-- _class: content research -->

# Betreiber kennen Abhängigkeiten, die in der Konfiguration fehlen.

Benson und Kollegen prüften Maße für Routingkomplexität an sieben Netzen. In Interviews klärten sie mit den Betreibern, ob die Maße die tatsächlichen Schwierigkeiten erfassten.

1. Fragt nach einer konkreten Entscheidung und ihren Gründen.
2. Kennzeichnet wiederkehrende Themen und sucht widersprechende Berichte.
3. Gebt an, wer teilgenommen hat und wessen Erfahrungen die Studie abbildet.

<div class="sources"><a href="https://www.usenix.org/legacy/event/nsdi09/tech/full_papers/benson/benson.pdf">Benson, Akella &amp; Maltz, NSDI 2009</a> | <a href="https://doi.org/10.1136/fmch-2018-000057">DeJonckheere &amp; Vaughn, semi-structured interviews</a></div>

---

[en-source]: #d21db9e75f089368

<!-- _class: content research bridge -->

# Unsere Studie ist ein kontrolliertes Experiment: Wir spielen Ausfälle ein und messen beide Regeln.

Heute bauen wir es Schritt für Schritt auf. Euer Projekt kann ein anderes Design nutzen.

1. Regel A gegen Regel B
2. Referenzmessung
3. Fairer Vergleich
4. Genug unabhängige Ausfälle

---

[en-source]: #e0cd8a5be0c0cf90

<!-- _class: content research -->

# Regel A und Regel B unterscheiden sich nur im Prüfintervall.

Beide Regeln werten dieselbe HTTP-Prüfung von Lagoon zu Ocean Research über IPv4 aus.

| | Regel A | Regel B |
|---|---|---|
| Prüfintervall | 1&nbsp;s | 5&nbsp;s |
| Prüfung scheitert bei | keiner Antwort binnen 1&nbsp;s | keiner Antwort binnen 1&nbsp;s |
| Alarm nach | 2 gescheiterten Prüfungen in Folge | 2 gescheiterten Prüfungen in Folge |
| Sicher erkannt | Ausfälle ab 2&nbsp;s | Ausfälle ab 10&nbsp;s |

- Ein Ausfall von 6&nbsp;s enthält nur dann zwei Prüfungen von Regel B, wenn er in der letzten Sekunde vor einer Prüfung beginnt: 1 von 5.
- Je Ausfall zählt die Erkennungszeit; ohne Alarm binnen 60&nbsp;s gilt er als verpasst.

---

[en-source]: #84469591a5035980

<!-- _class: content research -->

# Referenzmessung: Wann begann der Paketverlust?


| Beleg | Ereignis | Uhrzeit |
|---|---|---:|
| Log der Fehlerinjektion | Fehler angefordert | 12,000 s |
| Unabhängige Referenz | Erstes verlorenes Referenzpaket | 12,050 s |
| Regel A | Alarm gemeldet | 15,300 s |

Gemessene Verzögerung: 15,300 − 12,050 = 3,25 s.

- Referenz ist der erste unabhängig beobachtete Paketverlust.
- Referenzpakete im Abstand von 100 ms: Die Störung kann bis zu 100 ms früher begonnen haben.
- Beide Uhren müssen synchronisiert sein.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section1/pri1.htm">NIST, experimental design</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #dbe59783c414f86c

<!-- _class: content research -->

# Im Experiment variieren wir einen Faktor unter vergleichbaren Bedingungen.

| Begriff | Im Alarmexperiment |
|---|---|
| Faktor | Prüfintervall der Alarmregel |
| Faktorstufen | 1 s (Regel A) und 5 s (Regel B) |
| Behandlung | Eine Regel beobachtet einen Ausfall |
| Versuchseinheit | Ein eingespielter Ausfall aus fehlerfreiem Ausgangszustand |

Beide Regeln können denselben Ausfall beobachten, also liefert jeder Ausfall ein Paar.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm">NIST, blocking and randomization</a></div>

---

[en-source]: #8845fe52f751a0a5

<!-- _class: content research -->

# Im Block bleiben Länge und Last fest, ausgelost wird der Start jedes Fehlers.


| Block | Fest im Block | Ausgelost |
|---|---|---|
| 1 | Ausfälle von 6 s, geringe Last | Start jedes Fehlers |
| 2 | Ausfälle von 6 s, hohe Last | Start jedes Fehlers |
| 3 | Ausfälle von 20 s, geringe Last | Start jedes Fehlers |

- Beide Regeln beobachten jeden Ausfall.
- Ausfälle von 6&nbsp;s prüfen die Anforderung; bei 20&nbsp;s alarmieren beide, die Zeiten sind vergleichbar.
- Ein zufälliger Start verhindert, dass Fehler immer kurz nach einer Prüfung beginnen.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm">NIST: blocking and randomization</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #df2a71fe17170103

<!-- _class: content research -->

# Lag der Unterschied an der Regel oder an der Last?

| Design | Was folgt daraus? |
|---|---|
| A nur an ruhigen Tagen, B nur an vollen Tagen | Regel und Last ändern sich gemeinsam. Das nennt man **Konfundierung**. |
| Beide Regeln bei jeder Last | A und B unter gleicher Last vergleichen. |

Hängt die frühere Regel von der Last ab, liegt eine Wechselwirkung vor.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm">NIST, blocking and randomization</a></div>

---

[en-source]: #fa512caf927cd973

<!-- _class: content research -->

# Tausend Prüfergebnisse können aus einem einzigen Ausfall stammen.

![height:200px](assets/de/research-units.svg)

- Ergebnisse eines Ausfalls teilen Fehler, Last und Collector-Zustand.
- Für Streuung zwischen Ausfällen braucht ihr neue Ausfälle.
- Für Streuung zwischen Links braucht ihr mehrere Links.

<div class="sources"><a href="https://doi.org/10.2307/1942661">Hurlbert (1984), pseudoreplication</a> | <a href="https://kar.kent.ac.uk/33611/">Kalibera & Jones: rigorous benchmarking</a></div>

---

[en-source]: #d02fd3554c09d71b

<!-- _class: content research -->

# Bei geringer Last alarmiert A früher, bei hoher Last B.

![height:230px](assets/de/download-interaction.svg)

- Geringe Last: A − B = 4 − 10 = −6 s. Hohe Last: 24 − 14 = +10 s.
- Unter Last stauen sich die Ergebnisse der sekündlichen Prüfung am Collector.
- Die **Wechselwirkung** beträgt +10 − (−6) = 16 s.
- Das faktorielle Design testet jede Regel bei jeder Last, jeden Ausfall aus fehlerfreiem Zustand.

<div class="synthetic-label">Synthetisches Beispiel.</div>

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm">NIST, blocking and randomization</a> | <a href="https://www.itl.nist.gov/div898/handbook/pri/section2/pri212.htm">NIST: interactions</a></div>

---

[en-source]: #271a3aa4edf564e0

<!-- _class: content research -->

# Eine Ablation misst den Beitrag einer einzelnen Komponente.

| Änderung an der Alarmierung | Frage |
|---|---|
| Wiederholung vor dem Alarm in derselben Regel ein- und ausschalten | Was trägt die Wiederholung bei? |
| Regel durch einen neuen Monitoring-Stack ersetzen | Was bewirken sämtliche Änderungen zusammen? |

Spielt in der Ablation dieselben Fehler und dieselbe Last ein.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm">NIST, blocking and randomization</a></div>

---

[en-source]: #43c459172ef48fbc

<!-- _class: content research -->

# Legt die Fehlerkategorien vor dem Regelvergleich fest.

| Ausgang | Bestandteil |
|---|---|
| Alarm für den eingespielten Pfad | Erkennungszeit und Alarmtext |
| Kein Alarm binnen 60 s | Verpasster Ausfall und Beobachtungsfrist |
| Alarm für den falschen Pfad | Falsche Diagnose |
| Injektor-Log oder Reset fehlgeschlagen | Fehlende Messung oder ungültiger Startzustand |

Zählt einen verpassten Ausfall als verpasst und ein kaputtes Injektor-Log als fehlenden Messwert. Beides gehört ins Versuchsprotokoll.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section1/pri1.htm">NIST, experimental design</a></div>

---

[en-source]: #24564cd6c6f4d839

<!-- _class: content research -->

# Ein Pilotversuch prüft, ob die geplante Messung funktioniert.

| Prüfung | Befund und nächster Schritt |
|---|---|
| Smoke-Test | Einen vollständigen Fall vor der Datenerhebung durchspielen |
| Kalibrierung | Fehler zu protokollierter Zeit einspielen und die Uhr des Injektors prüfen |
| Beobachtereffekt | Mit und ohne CPU-Logging vergleichen |
| Ergebnis und Reset | Prüfen, ob der Alarm den eingespielten Pfad nennt, und das Lab in den fehlerfreien Zustand zurücksetzen |
| Machbarkeit | Studie eingrenzen, wenn die Laufzeit nicht ausreicht |

Wenn Prüfung und Reset funktionieren, schreibt den Ablauf fest. Der Regelvergleich folgt in der Hauptstudie.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section1/pri1.htm">NIST, experimental design</a></div>

---

[en-source]: #1cec5a571ff079e8

<!-- _class: content research -->

# Wie viele unabhängige Ausfälle braucht ihr?

| Planungsentscheidung | Grundlage |
|---|---|
| Kleinster relevanter Unterschied | Betrieblicher Bedarf vor Kenntnis der Ergebnisse |
| Erwartete Streuung | Pilot oder einschlägige frühere Messungen |
| Unabhängige Wiederholungen | Gewünschte Genauigkeit und verfügbare Laufzeit |
| Abbruchregel | Eine vorab festgelegte Zahl von Ausfällen |

Häufigeres Prüfen während eines Ausfalls liefert weiterhin nur eine Erkennungszeit.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm">NIST, confidence limits</a> | <a href="https://www.itl.nist.gov/div898/handbook/ppc/section3/ppc333.htm">NIST: sample size</a></div>

---

[en-source]: #755889170ed4240e

<!-- _class: content research -->

# Eine genauere Schätzung braucht mehr unabhängige Paare.


Standardabweichung der Paardifferenzen im Pilot (typischer Abstand vom Mittelwert): **4 s**. Gewünschte Fehlerspanne im 95-%-Intervall: **±2 s**.

$$n \approx (1.96 \times 4 / 2)^2 = 3.92^2 \approx 15.4 \rightarrow 16\text{ unabhängige Paare}$$

16 Paare × 4 Minuten ≈ 64 Minuten, zuzüglich Einrichtung und Fehlläufe.

Bei kleinem Pilotversuch oder schief verteilten Differenzen kann die Näherung unzuverlässig sein.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm">NIST, confidence limits</a> | <a href="https://www.itl.nist.gov/div898/handbook/ppc/section3/ppc333.htm">NIST: precision and sample size</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #6e3e8b9a9316f75b

<!-- _class: content research -->

# Haltet euren Plan fest, bevor ihr die Hypothese prüft.

| Vorab festlegen | Zweck |
|---|---|
| Frage, Zielgröße und Vergleich | Aussage prüfbar machen |
| Einheiten, Stichprobengröße und Reihenfolge | Wiederholungen und Abbruchregel festlegen |
| Ausschlüsse und Auswertung | Auch unbequeme Ergebnisse sichtbar halten |
| Geltungsbereich und erwartete Fehlerfälle | Grenzen der Schlussfolgerung benennen |

Bei einer **Präregistrierung** haltet ihr nach dem Pilotversuch fest, wie ihr die Hypothese testen wollt. Begründet spätere Änderungen.

<div class="sources"><a href="https://www.cos.io/initiatives/prereg">Center for Open Science, preregistration</a> | <a href="https://doi.org/10.1073/pnas.1708274114">Nosek et al.: preregistration (2018)</a></div>

---

[en-source]: #b55da5b028384fba

<!-- _class: content research -->

# Auch ein präzises Ergebnis kann das Falsche messen, Ursachen vermischen oder nicht übertragbar sein.

| Typ | Frage | Beispiel für eine Gefährdung |
|---|---|---|
| Konstruktvalidität | Erfasst das Maß das gemeinte Konzept? | DNS-Erfolg als Maß für HTTP-Verfügbarkeit |
| Interne Validität | Lässt sich die Ursache isolieren? | Nur Regel A wird unter Last getestet |
| Externe Validität | Ist das Ergebnis auf andere Umgebungen übertragbar? | Eine Topologie soll für alle Netze stehen |
| Statistische Validität | Tragen die Daten den statistischen Schluss? | Abhängige Stichproben gelten als unabhängig |

Prüft alle vier für eure eigene Studie.

<div class="sources"><a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., Experimentation in Software Engineering</a></div>

---

[en-source]: #b5aa69b5c49ac685

<!-- _class: content research -->

# Liefert eure Studie die nötigen Belege?

Führt heute einen vollständigen Durchlauf eures Designs aus und notiert, was scheiterte. Was könnte euer Ergebnis noch erklären?

Gebt euren Plan reihum an die nächste Gruppe. Überarbeitet ihn anhand des wichtigsten Einwands oder erklärt, warum ihr bei eurer Entscheidung bleibt.

---

[en-source]: #25cfdca44ace1d74

<!-- _class: content research -->

# Was hat euch der erste Versuch über eure Methode verraten?

Bringt zum Analyseworkshop die Daten eures ersten Vergleichs oder die Schritte eurer Herleitung mit. Seid ihr stecken geblieben, zeigt uns die erste schwierige Stelle und was ihr versucht habt.

Was würdet ihr an eurer Methode beibehalten oder ändern? Die Vorbereitung wird nicht gesondert benotet.

Euer Design beschreibt ihr später im Methodenteil.


---

[en-source]: #ac6330a7f31a26c2

<!-- _class: day research -->
<!-- footer: "Fr. 27. Nov. | Workshop 3: Datenanalyse und Argumentation" -->

## <span>Workshop 3</span> <span>Fr. 27. Nov.</span>

# <span>Datenanalyse</span> <span>und Argumentation</span>

<img class="band" src="assets/band-session.svg" alt="">

---

[en-source]: #d052262f7294f828

<!-- _class: content research -->

# Vier frühere Alarme, im Mittel trotzdem später.

![height:170px](assets/de/download-distribution.svg)

Fünf gepaarte Ausfälle aus Workshop 2. Jeder Punkt: Erkennungszeit für einen Ausfall bei Lagoon.

Regel A ist bei vier von fünf schneller. Beim fünften hängt ihr Collector: Alarm erst nach 46 s.

Welche Regel würdet ihr einsetzen? Welche Aussage tragen eure Belege, und wann?

---

[en-source]: #dbf222086c53d58d

<!-- _class: content research -->

# Jede Spalte ist ein Ausfall, beobachtet von beiden Regeln.

- Erkennungszeit in Sekunden, derselbe Ausfall von 20&nbsp;s für beide Regeln
- A prüft jede Sekunde, B alle 5&nbsp;s; beide alarmieren nach zwei Fehlschlägen in Folge

| Ausfall | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| A | 3 | 4 | 3 | 4 | 46 |
| B | 9 | 10 | 9 | 8 | 10 |

Spaltenweise: Unterschied der Regeln. Zeilenweise: Streuung zwischen den Ausfällen.

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #37c5e460621100a3

<!-- _class: content research -->

# Vier Fragen führen durch die Auswertung.

| Frage an die fünf Ausfälle | Werkzeug |
|---|---|
| Welche Erkennungszeit ist für jede Regel typisch? | Mittelwert und Median |
| Wie unterscheiden sich die Regeln am selben Ausfall? | Paardifferenzen |
| Wie genau kennen wir diesen Unterschied? | Standardfehler und Konfidenzintervall |
| Könnte Zufall allein ihn erzeugen? | p-Wert |

Eine fünfte Frage stellt die Anforderung: Hat jede Regel jeden Ausfall ab 5&nbsp;s erkannt?

---

[en-source]: #f938f8d5ada5d964

<!-- _class: content research -->

# Ein hängender Collector hebt den Mittelwert von Regel A auf 12 s.


Für $n$ Erkennungszeiten $x_1,\ldots,x_n$ ist das **arithmetische Mittel**:

$$\bar{x}=\frac{1}{n}\sum_{i=1}^{n}x_i$$

**Regel A:**

$$\bar{x}_A=\frac{3+4+3+4+46}{5}=12\ \mathrm{s}$$

Eine zusätzliche Sekunde bei einem beliebigen Ausfall erhöht diesen Mittelwert um 0,2 s.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm">NIST: mean and median</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #9a8a47211731a366

<!-- _class: content research -->

# Der Median liegt in der Mitte der sortierten Beobachtungen.


Sortiert die Zeiten: <span class="math-phrase">$x_{(1)}\le\cdots\le x_{(n)}$.</span>

$$\widetilde{x}=\begin{cases}x_{((n+1)/2)}, & n\text{ ungerade}\\[4pt]\dfrac{x_{(n/2)}+x_{(n/2+1)}}{2}, & n\text{ gerade}\end{cases}$$

**Fünf Ausfälle:** 3, 3, **4**, 4, 46 s. **Die ersten vier:** 3, 3, 4, 4 s → (3 + 4) / 2 = **3,5 s**.

Ersetzen wir 46 durch 460 s, bleibt der Median bei 4 s. Der Mittelwert steigt auf 94,8 s.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm">NIST: mean and median</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #6d2360abcc607acf

<!-- _class: content research -->

# Paardifferenzen vergleichen die Regeln am selben Ausfall.

![height:210px](assets/de/paired-differences.svg)

$$d_i=x_{A,i}-x_{B,i} \qquad \bar d=\frac{1}{n}\sum_{i=1}^{n}d_i=\bar x_A-\bar x_B=12-9{,}2=+2{,}8\ \mathrm{s}$$

Erst paaren, dann subtrahieren: $d_1=3-9=-6$&nbsp;s. Vier Differenzen liegen unter null (Median −6&nbsp;s), Ausfall 5 zieht den Mittelwert darüber.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm">NIST, measures of location</a> | <a href="https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm">NIST: paired observations</a></div>

---

[en-source]: #c02db38cc5378c2d

<!-- _class: content research -->

# Beim Median kommt es darauf an, wann wir die Differenz bilden.


**Median der Paardifferenzen:**

$$\operatorname{median}(-6,-6,-6,-4,36)=-6\ \mathrm{s}$$

**Differenz der beiden Mediane:**

$$\operatorname{median}(A)-\operatorname{median}(B)=4-9=-5\ \mathrm{s}$$

Die mittlere Position unter den Paardifferenzen liegt bei −6 s. Die Differenz separater Mediane verliert die Paarung.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm">NIST, measures of location</a> | <a href="https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm">NIST: paired observations</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #aa9ac80c6461d2ae

<!-- _class: content research -->

# Ein Ausfall kann den Vergleich umkehren.


| Deskriptive Sensitivitätsprüfung | Mittelwert A − B |
|---|---:|
| Alle fünf Ausfälle | +2,8 s |
| Nur die ersten vier Ausfälle | −5,5 s |

Das Vorzeichen wechselt. Prüft die Collector-Logs zum fünften Ausfall.

Ein später Alarm bleibt in der Analyse. Schließt Messfehler nur nach der vorab festgelegten Regel aus und dokumentiert den Grund.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda35h.htm">NIST, outlier detection</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #e99753d237d35bdc

<!-- _class: content research -->

# Für welche Ausfälle soll die Antwort gelten?

| Begriff | Im Regelvergleich |
|---|---|
| Grundgesamtheit | Die Ausfälle, über die wir etwas aussagen wollen |
| Zielgröße | Ihre mittlere Differenz der Erkennungszeiten (A minus B) |
| Schätzwert | +2,8 s über die fünf eingespielten Ausfälle |

Für eine Verallgemeinerung müssen die Ausfälle repräsentativ sein. Eine Aussage zur Erkennung braucht auch die Ausfälle, die keine Regel bemerkt hat.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm">NIST: confidence limits</a></div>

---

[en-source]: #8e828bf6aacbab73

<!-- _class: content research -->

# Wie stark streuen die Werte und ihr Mittel?

Für $n>1$ Paardifferenzen $d_i$ mit Stichprobenmittel $\bar d$ gilt:

$$s_d=\sqrt{\frac{\sum_{i=1}^{n}(d_i-\bar d)^2}{n-1}}\qquad
\widehat{\mathrm{SE}}(\bar d)=\frac{s_d}{\sqrt n}$$

| Größe | Bedeutung | Unsere fünf Paare |
|---|---|---:|
| Standardabweichung $s_d$ | Streuung der einzelnen Differenzen | 18,6 s |
| Standardfehler $s_d/\sqrt n$ | Geschätzte Unsicherheit des Mittelwerts | 8,3 s |

Annahme: unabhängige Paare mit gleicher, endlicher Varianz. Mehr Paare präzisieren den Mittelwert. Einzelne Erkennungszeiten können weiter stark streuen.

<div class="synthetic-label">Synthetisches Beispiel.</div>

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm">NIST: uncertainty of the mean</a></div>

---

[en-source]: #9c8eb45526c16022

<!-- _class: content research -->

# Was bedeuten die 95 Prozent beim Konfidenzintervall?

![width:850px](assets/de/research-intervals.svg)

Jede Linie zeigt das Intervall aus einer anderen Stichprobe. Der tatsächliche Wert bleibt gleich. Unter den Modellannahmen enthalten langfristig rund 95 % dieser Intervalle den wahren Wert.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm">NIST, confidence limits</a></div>


---

[en-source]: #ba29bf8fc79b16a3

<!-- _class: content research -->

# Dieses Konfidenzintervall setzt unabhängige Paare voraus.

Je Paar <span class="math-phrase">$d_i=x_{A,i}-x_{B,i}$.</span> Annahme: $n$ unabhängige Ziehungen aus einer Normalverteilung.

$$\bar d \pm t_{0.975,n-1}\frac{s_d}{\sqrt n}$$

Mitte: Mittelwert <span class="math-phrase">$\bar d$.</span> Spanne: Standardfehler $s_d/\sqrt n$ mal kritischer <span class="math-phrase">$t$-Wert</span> mit $n-1$ Freiheitsgraden.

Unsere fünf Paare: 2,8 ± 2,776 × 8,31 = 2,8 ± 23,1, also **−20,3 s bis +25,9 s**.

Workshop 2 plante 16 Paare. Der hängende Collector lässt an der Normalverteilung zweifeln.

<div class="sources">Quellen: <a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm">NIST, Confidence Limits for the Mean</a>, <a href="https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2106.pdf">NIST TN 2106, paired comparisons</a>.</div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #bdfb86d7b59c175d

<!-- _class: content research -->

# Mehr Wiederholungen beheben keinen systematischen Messfehler.

![width:1040px](assets/de/research-bias.svg)

Startet die Uhr erst bei der ersten fehlgeschlagenen Prüfung, können viele Ausfälle diesen Wert präzise schätzen. Die Zeit vom Fehler bis zu dieser Prüfung bleibt trotzdem ungemessen.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda35h.htm">NIST, outlier detection</a></div>

---

[en-source]: #936db5080355afed

<!-- _class: content research -->

# Wie ungewöhnlich sind die Daten unter der Nullhypothese?

![height:200px](assets/de/p-value-null.svg)

$$t=\frac{\bar d}{s_d/\sqrt{n}}=\frac{2{,}8}{8{,}31}=0{,}34 \qquad p=P(|T_4|\ge 0{,}34)\approx 0{,}75$$

**Nullhypothese:** Im Mittel sind beide Regeln gleich schnell. Der zweiseitige p-Wert gibt an, wie wahrscheinlich dann ein mindestens so extremes Ergebnis ist. Nennt auch die Sekunden.

<div class="sources"><a href="https://doi.org/10.1080/00031305.2016.1154108">ASA: interpreting p-values</a></div>


---

[en-source]: #f6b5007949347ded

<!-- _class: content research -->

# Ein nicht signifikantes Ergebnis belegt keine Äquivalenz.

Unser Intervall von −20,3 bis +25,9 s enthält null. Angenommen, bei 5 s Unterschied würde der Betrieb eine andere Regel wählen. Welches Intervall schließt einen so großen Effekt aus?

![height:230px](assets/de/equivalence-intervals.svg)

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

[en-source]: #7c7ab03c5d51c09c

<!-- _class: content research -->

# In der synthetischen Studie erkannte nur Regel A jeden Ausfall ab 5&nbsp;s.

Die **Effektgröße**, im Mittel 2,8&nbsp;s später für A, beantwortet die Studienfrage nicht. Das tut die Anforderung.

| Anforderung | Regel A | Regel B |
|---|---:|---:|
| Jeden Ausfall ab 5&nbsp;s erkennen (20 Ausfälle von 6&nbsp;s) | 20 von 20 | 4 von 20 |
| Median der Erkennungszeit (fünf Ausfälle von 20&nbsp;s) | 4&nbsp;s | 9&nbsp;s |

B erkannte 4 von 20, wie erwartet: einen von fünf Ausfällen mit 6&nbsp;s.

20 von 20 ist kein Beweis: Das 95-%-Intervall für die Erkennungsrate von A reicht von 84 % bis 100 %.

<div class="sources"><a href="https://doi.org/10.3389/fpsyg.2013.00863">Lakens (2013), effect sizes</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #60bd2d0c8d63824a

<!-- _class: content research bridge -->

# Nicht jedes Projekt vergleicht zwei Regeln an denselben Ausfällen.

Zwei kurze Beispiele zeigen andere Designs.

1. <span class="was">Kontrolliertes Experiment</span>
2. Zwei Ursachen zugleich
3. Interviews mit Betriebsteams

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

[en-source]: #041e68154b145061

<!-- _class: content research -->

# Was könnt ihr aus euren Ergebnissen schließen?

Wählt eine Abbildung, Tabelle oder Herleitung. Zeigt, auf welchen Daten oder Annahmen sie beruht. Was bleibt offen?

Gebt das Beispiel an die nächste Gruppe. Formuliert nach der Rückmeldung eure Aussage und eine Bedingung, die ihr noch prüfen wollt.

Diese Ergebnisse gehören später in den Ergebnisteil. In Workshop 4 setzen wir alle Abschnitte zusammen.



---

[en-source]: #28c16d1333f75e10

<!-- _class: day research -->
<!-- footer: "Fr. 11. Dez. | Workshop 4: Robustheit und Automatisierung" -->

## <span>Workshop 4</span> <span>Fr. 11. Dez.</span>

# <span>Robustheit</span> <span>und Automatisierung</span>


<img class="band" src="assets/band-session.svg" alt="">

---

[en-source]: #acfd9d04d8aef564

<!-- _class: content research bridge -->

# Heute prüft ihr euer Ergebnis unter neuen Bedingungen und plant eure Erstfassung.

Vier Schritte führen von eurem Ergebnis zur Erstfassung.

1. Regel A unter Last prüfen
2. Überlast vorhersagen
3. Intent und Agenten
4. Erstfassung planen

---

[en-source]: #ce294225fc342224

<!-- _class: content research -->

# Hält euer Ergebnis, wenn sich die Bedingungen ändern?

In Workshop 3 erkannte Regel A jeden Ausfall von 6&nbsp;s und alarmierte bei vier von fünf Ausfällen von 20&nbsp;s früher. Beim fünften stockte ihr Collector, und der Alarm kam erst nach 46&nbsp;s.

| Test | Was sich ändert | Frage aus dem Netzbetrieb |
|---|---|---|
| Sensitivität | Eine Einstellung variieren | Erkennt A auch bei hoher Collector-Last jeden Ausfall? |
| Ablation | Eine Komponente weglassen | Wie viele Fehlalarme gibt A ohne die zweite Prüfung? |
| Transfer | Die Einsatzumgebung | Gilt das Ergebnis auch auf dem Pacific-Link oder über IPv6? |

Wählt für euer Projekt eine Bedingung, von der euer Ergebnis abhängt, und plant, wie ihr sie prüft.

<div class="sources"><a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., experimental evaluation</a></div>

---

[en-source]: #92fc6946775df73d

<!-- _class: content research -->

# Sieht ReefNet eine Überlast kommen, bevor sie zum Ausfall wird?

An Tag 3 verlor der Lagoon-Link über 50&nbsp;Mbit/s Pakete. Auch die schnellere Alarmregel löst erst aus, wenn der Ausfall schon begonnen hat.

| Schritt | Frage | Heute |
|---|---|---|
| Beobachten | Wie ist der Zustand jetzt? | Tag 3: Messpunkte, Metriken und Alarme |
| Vorhersagen | Wie hoch wird die Last? | Prognoseverfahren |
| Entscheiden und handeln | Welche Änderung hält den Dienst im Ziel? | Controller und <span class="nowrap">Intent-based</span> Networking |
| Aktion wählen | Was ist der nächste Schritt, ohne feste Regel? | Agenten |

---

[en-source]: #d480cf8e4b4325ee

<!-- _class: content research -->

# Bewertet Prognose und Aktion getrennt.

![height:200px](assets/de/origin-horizon.svg)

- **Prognosezeitpunkt:** letzter Zeitpunkt mit gemessener Last; die Prognose nutzt nichts danach.
- **Horizont:** wie weit die Prognose vorausschaut.

Eine Sekunde Vorlauf reicht nicht für eine Routingänderung, die fünf Sekunden braucht. Bewertet den Prognosefehler getrennt von der Wirkung der Aktion.

<div class="sources"><a href="https://otexts.com/fpp3/tscv.html">Hyndman & Athanasopoulos, temporal evaluation</a></div>


---

[en-source]: #76b67b003a7e91da

<!-- _class: content research -->

# Alle Prognosen folgen vier Schritten und unterscheiden sich vor allem im zweiten.

1. **Eingaben wählen:** letzte Lastwerte, die Position im Tages- oder Wochenzyklus, bekannte Ereignisse.
2. **Eine Regel an vergangenen Daten anpassen:** Welcher spätere Wert folgte auf solche Eingaben?
3. **Die Regel am Prognosezeitpunkt anwenden** und die Last am Horizont vorhersagen.
4. **Vergleichen** mit dem Messwert, der später eintrifft.

Die Verfahren unterscheiden sich vor allem im zweiten Schritt: wie flexibel die Regel ist und wie viele Daten sie braucht.

<div class="sources"><a href="https://otexts.com/fpp3/">Hyndman &amp; Athanasopoulos, Forecasting: Principles and Practice</a></div>

---

[en-source]: #c1c9f2b2a6bffffc

<!-- _class: content research -->

# Prognoseverfahren reichen vom Kopieren bis zum Lernen.

| Familie | So prognostiziert sie | Braucht | Scheitert, wenn |
|---|---|---|---|
| Baselines: Persistenz, saisonal naiv | Kopiert einen früheren Messwert | Kein Training | sich das Muster im Horizont ändert |
| Zeitreihenmodelle: Glättung, ARIMA | Folgt Niveau, Trend und Zyklus einer Reihe | Verlauf dieser Reihe | sie einem Sprung hinterherläuft |
| Regression: linear, Ridge | Gewichtete Summe gewählter Eingaben | Eingaben und Trainingsdaten | der echte Zusammenhang abknickt |
| Maschinelles Lernen: Boosted Trees, neuronale Netze | Lernt eine flexible Funktion vieler Eingaben | Viele Trainingsdaten | die Bedingungen den Trainingsbereich verlassen |

Beginnt mit einer Baseline. Ein komplexeres Modell muss sie an späteren Daten schlagen.

<div class="sources"><a href="https://otexts.com/fpp3/">Hyndman &amp; Athanasopoulos, Forecasting: Principles and Practice</a></div>

---

[en-source]: #207d9ddfef2a5714

<!-- _class: content research -->

# Wie schnell reagiert die Prognose auf neue Messwerte?

Jeder Messwert $y_t$ verschiebt das Niveau $L_t$ (die Prognose) um den Anteil $\alpha$ der Abweichung:

$$L_t=L_{t-1}+\alpha(y_t-L_{t-1}),\qquad 0<\alpha\leq1$$

![height:215px](assets/de/smoothing-alpha.svg)

Bei $\alpha=1$ zählt nur der neueste Messwert. Ein kleines $\alpha$ dämpft die Spitze, folgt dem anhaltenden Wechsel aber langsamer.

<div class="sources"><a href="https://otexts.com/fpp3/exponential-smoothing.html">Hyndman &amp; Athanasopoulos, exponential smoothing</a></div>


---

[en-source]: #0fed06714cff4a33

<!-- _class: content research -->

# Lineare Regression legt eine Gerade durch die Punktwolke.

<div class="figure-explanation">

![Drei Lastpaare und die angepasste Gerade](assets/de/regression-least-squares.svg)

<div>

$$\hat y=b_0+b_1x$$

Die Gerade sagt die Last in einer Sekunde aus der Last jetzt voraus.

Kleinste Quadrate: $b_0$ und $b_1$ minimieren die Summe der quadrierten Abstände.

Hier gilt $\hat y=8+0{,}8x$: Bei 35&nbsp;Mbit/s ist die Prognose **36&nbsp;Mbit/s**.

</div>
</div>

<div class="sources"><a href="https://otexts.com/fpp3/regression.html">Hyndman &amp; Athanasopoulos, Time series regression</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>


---

[en-source]: #4eeb1ac4ce70a697

<!-- _class: content research -->

# Jede Eingabe ist ein Messwert aus ReefNet mit eigenem Gewicht.

Lagoon-Link, eine Sekunde voraus: $\hat y=b_0+w_1x_1+w_2x_2+w_3x_3$ mit Achsenabschnitt $b_0=3$. Ein Gewicht sagt, wie stark sein Messwert die Prognose bewegt.

| Eingabe | Messwert | Gewicht | Beitrag |
|---|---:|---:|---:|
| $x_1$: Last auf dem Lagoon-Link jetzt | 35&nbsp;Mbit/s | 0,6 | 21,0 |
| $x_2$: Last auf dem Lagoon-Link vor 1&nbsp;s | 33&nbsp;Mbit/s | 0,3 | 9,9 |
| $x_3$: Last auf dem Pacific-Link jetzt | 20&nbsp;Mbit/s | 0,1 | 2,0 |
| Prognose $\hat y$: 3 + 21 + 9,9 + 2 | | | 35,9&nbsp;Mbit/s |

Das Training legt Gewichte und $b_0$ aus vergangenen Messwerten fest; die Messwerte selbst bleiben unverändert.

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #3807cf9213e6476b

<!-- _class: content research -->

# Ridge bestraft große Gewichte, nicht große Fehler.

<div class="figure-explanation">

![Gewichtsraum: die Gerade w1 + w2 = 1 und zwei Strafkreise](assets/de/ridge-weight-space.svg)

<div>

$$\underbrace{\sum_t (y_t-\hat y_t)^2}_{\text{Trainingsfehler}} + \lambda\,\underbrace{\sum_j w_j^2}_{\text{Strafterm}}$$

Fehlerterm wie bei kleinsten Quadraten. Die Strafe wächst nur mit den Gewichten.

Bei gleichen Lastwerten passen (3, −2) und (½, ½) gleich gut.

Die Strafe wählt (½, ½).

</div>
</div>

Das Training nimmt etwas mehr Fehler für kleinere Gewichte in Kauf; $\lambda=0$ ergibt kleinste Quadrate.

<div class="sources"><a href="https://scikit-learn.org/stable/modules/linear_model.html#ridge-regression-and-classification">scikit-learn, Ridge regression</a></div>


---

[en-source]: #6cf551b992b1c7dc

<!-- _class: content research -->

# Wie findet das Modell seine Gewichte?

<div class="figure-explanation">

![Kosten des Gewichts w mit Schritten bergab bis zum Minimum bei 0,8](assets/de/gradient-descent.svg)

<div>

$$w \leftarrow w-\eta\,\frac{\partial C}{\partial w}$$

Start bei $w=0$. Die Steigung der Kostenkurve zeigt, wo es bergab geht.

Jeder Schritt geht gegen die Steigung: 0 → 0,46 → 0,66 → 0,74 → 0,8.

</div>
</div>

Das ist das **Gradientenverfahren**. Ridge addiert $\lambda\sum_j w_j^2$ zu $C$; $\lambda$ wählt ihr auf Validierungsdaten.

<div class="sources"><a href="https://www.deeplearningbook.org/contents/numerical.html">Goodfellow, Bengio &amp; Courville, gradient-based optimization</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #7755c4c122abf25c

<!-- _class: content research -->

# Boosting fügt Korrekturschichten hinzu, statt feste Gewichte anzupassen.

<div class="figure-explanation">

![Ein Boosting-Schritt an den drei Lastpaaren](assets/de/boosting-step.svg)

<div>

$$F_1(x)=F_0+\eta\,h_1(x)$$

Start: $F_0=32$&nbsp;Mbit/s, der Mittelwert.

Bei 40&nbsp;Mbit/s lag die Last danach bei 41: Residuum <span class="nowrap">41 − 32 = 9</span>.

Baum $h_1$: +9 oberhalb von 35&nbsp;Mbit/s, −4,5 darunter.

Lernrate $\eta=0{,}5$: <span class="math-phrase"><strong>32 + 0,5 × 9 = 36,5 Mbit/s</strong>.</span>

</div>
</div>

Frühere Bäume bleiben fest; der nächste lernt die verbleibenden 4,5&nbsp;Mbit/s.

<div class="sources"><a href="https://scikit-learn.org/stable/modules/ensemble.html#gradient-boosting">scikit-learn, Gradient boosting</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>


---

[en-source]: #fdbee20390b57e2e

<!-- _class: content research -->

# Ein neuronales Netz verbindet viele gewichtete Summen.

<div class="figure-explanation">

![Drei Messwerte, zwei verdeckte Neuronen, eine Prognose](assets/de/neural-network.svg)

<div>

**Neuron:** gewichtete Summe seiner Eingaben, danach eine Aktivierung.

**Schichten:** Die Eingaben speisen die verdeckte Schicht, diese die Ausgabe.

**Training:** Gradientenverfahren; Backpropagation berechnet die Ableitungen.

</div>
</div>

<div class="sources"><a href="https://www.deeplearningbook.org/contents/mlp.html">Goodfellow, Bengio &amp; Courville, Deep Feedforward Networks</a></div>

---

[en-source]: #0adae4b12ae0bcba

<!-- _class: content research -->

# Die Aktivierung lässt das Netz die Prognose knicken.

<div class="figure-explanation">

![Ein ReLU-Neuron: flach bis 30 Mbit/s, danach Steigung 0,8](assets/de/relu-bend.svg)

<div>

$$h=\max(0,x-30) \qquad \hat y=30+0{,}8\,h$$

**ReLU** gibt nur Last über 30&nbsp;Mbit/s weiter. Bei 40&nbsp;Mbit/s: **38&nbsp;Mbit/s**.

Sigmoid und tanh biegen weich.

Ohne Aktivierung bleiben alle Schichten eine Gerade.

</div>
</div>

<div class="sources"><a href="https://www.deeplearningbook.org/contents/mlp.html">Goodfellow, Bengio &amp; Courville, Deep Feedforward Networks</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #64ebb07ce7eb4fba

<!-- _class: content research -->

# Welche Daten waren zum Zeitpunkt der Prognose schon bekannt?

![width:1040px](assets/de/temporal-split.svg)

- Eingaben: drei frühere Lagoon-Lastwerte, zwei für die Position im 60-s-Zyklus
- Training vor 360 s, Validierung 360–479 s, dann Test ohne Nachtraining
- Ein zentrierter Mittelwert nutzt spätere Werte: Die kennt keine echte Prognose

<div class="sources"><a href="https://otexts.com/fpp3/tscv.html">FPP3: time series cross-validation</a></div>


---

[en-source]: #f50dfac5937ca372

<!-- _class: content research figure -->

# Nach dem Lastsprung unterschätzt Ridge die Linklast.

![height:375px](assets/de/forecast-comparison.svg)

Lastsprung bei 540 s. Mittlerer absoluter Fehler (MAE) von Ridge gegenüber letztem Messwert: vorher 0,46&nbsp;Mbit/s niedriger, danach 8,76&nbsp;Mbit/s höher (je 55 Prognosen).

<div class="sources"><a href="https://otexts.com/fpp3/tscv.html">Hyndman & Athanasopoulos, temporal evaluation</a> | <a href="https://doi.org/10.1080/07350015.1995.10524599">Diebold &amp; Mariano, forecast comparisons</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #d0a149937c0166b7

<!-- _class: content research -->

# Welches Modell übersieht mehr Überlastungen?


110 Messzeitpunkte. Warnschwelle: 40 Mbit/s, 80 % des Links zu Lagoon.

| Modell | Mittlerer absoluter Fehler (Mbit/s) | Fehlalarme | Fehlende Warnungen |
|---|---:|---:|---:|
| Letzter Wert | 1,52 | 3 | 3 |
| Ridge | 5,67 | 0 | 25 |

- Mittlerer absoluter Fehler: durchschnittliche Größe aller 110 Abweichungen
- Fehlende Warnung: Nur die gemessene Last überschreitet die Schwelle
- Eine Überlast kann mehrere Messzeitpunkte betreffen

<div class="sources"><a href="https://otexts.com/fpp3/tscv.html">Hyndman & Athanasopoulos, temporal evaluation</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #ce6088cb9db61698

<!-- _class: content research -->

# Nach dem Lastwechsel liegen mehr Messwerte außerhalb des Intervalls.

Ein Prognoseintervall gibt einen Bereich für den nächsten Messwert an. **Abdeckung** ist der Anteil der Werte darin.

![height:210px](assets/de/interval-coverage.svg)

90 % der Validierungsfehler waren höchstens 2,99&nbsp;Mbit/s groß; das legt das Band fest. Ein breiteres Band deckt mehr ab, ist aber ungenauer.

<div class="sources"><a href="https://otexts.com/fpp3/prediction-intervals.html">Hyndman &amp; Athanasopoulos, prediction intervals</a> | Kursdaten: forecast-baselines.json</div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #a0ff4b8f9afd403f

<!-- _class: content research -->

# Ein Control Loop misst, vergleicht mit dem Ziel und korrigiert.

Eine Prognose nützt nur, wenn ReefNet rechtzeitig danach handelt.

| Teil | Aufgabe | Beispiel in ReefNet |
|---|---|---|
| Sollwert | Was der Kreis einhält | Am stärksten ausgelasteter Link unter 80 % |
| Sensor | Misst den Zustand | gNMI-Zähler und Messpunkte |
| Regler | Wählt die Korrektur | Verkehr zwischen Providern verschieben |
| Stellglied | Setzt sie um | Routingänderung über gNMI |
| Rückkopplung | Misst die Wirkung | Der nächste Zählerwert |

Eine Steuerung prüft nie nach; ein Control Loop kann bei später Rückmeldung überkorrigieren.

---

[en-source]: #8bb28ec1139d4cd7

<!-- _class: content research bridge -->

# An Tag 2 habt ihr dem Router genau gesagt, was er ändern soll.

Ihr habt die Änderung selbst gewählt: imperativ. Bei **Intent** nennt der Betrieb nur das Ziel, das System findet und prüft die Änderung.

1. <span class="was">Tag 2: ihr gebt die Änderung vor</span>
2. Intent: ihr gebt das Ziel vor
3. Der Controller prüft und handelt

---

[en-source]: #5cdb48f4c36e5b87

<!-- _class: content research -->

# Wer wählt die Routen, wenn der Betrieb nur das Ziel vorgibt?

Beim Intent-Based Networking (IBN) beschreibt der **Intent** euer Ziel: Kein Link über 80&nbsp;%, und Ocean Research bleibt erreichbar. Der Controller wählt den Weg.

| Schritt im Control Loop | Prüfpunkt |
|---|---|
| Vorschlagen und begrenzen | Wie viel Verkehr passt auf den anderen Link? Was dürfen wir verlagern? |
| Umsetzen | Nur freigegebene Ziele und Verkehrsmengen ändern |
| Prüfen | Laufzeit, Verlust und Linklast messen |

Spielt dieselbe Last mit der alten Aufteilung ab. Vergleicht Laufzeit, Verlust, Routenwechsel, verletzte Vorgaben und Zeit bis zur Stabilisierung.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc9315.html">RFC 9315, intent-based networking</a> | <a href="https://doi.org/10.1002/047166880X">Hellerstein et al.: feedback control (2004)</a></div>


---

[en-source]: #2a7a0d7059ca2a6d

<!-- _class: content research -->

# Vor einer Verlagerung muss der Controller beide Links prüfen.

| Link | Kapazität | Angebotene Last vorher | Last nach Verlagerung von 10 Mbit/s |
|---|---:|---:|---:|
| Transit A | 50 Mbit/s | 60 Mbit/s | 50 Mbit/s |
| Transit B | 50 Mbit/s | 30 Mbit/s | 40 Mbit/s |

Die Verlagerung von 10 Mbit/s beendet die Überlast auf A und lässt B 10 Mbit/s Reserve. Trüge B schon 45 Mbit/s, würde dieselbe Verlagerung B überlasten.

Wartet 30&nbsp;s auf frische Messwerte und prüft den Dienst. Verschlechtert er sich oder fehlen Messdaten, nehmt die Änderung zurück oder übergebt an den Betrieb.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc9315.html">RFC 9315, intent-based networking</a></div>

<div class="synthetic-label">Synthetisches Beispiel.</div>

---

[en-source]: #a10b64b8a975c8bd

<!-- _class: content research -->

# Warum schießt der Control Loop über das Ziel hinaus?

![height:205px](assets/de/control-overcorrection.svg)

Misst der Controller zu spät, greift er womöglich zweimal ein, obwohl die erste Korrektur ausgereicht hätte.

- **Überschwingen:** Wie weit schießt die Last über das Ziel hinaus?
- **Einschwingzeit:** Wie lange dauert es, bis sie im Toleranzbereich bleibt?

<div class="sources"><a href="https://fbsbook.org/">Åström & Murray, Feedback Systems</a> | <a href="https://doi.org/10.1002/047166880X">Hellerstein et al. (2004)</a></div>


---

[en-source]: #138d561dbb3d6498

<!-- _class: content research bridge -->

# Was, wenn niemand die Regel des Controllers vorab schreiben kann?

Für viele Fehler gibt es keine feste Regel. Ein **Agent** wählt seinen nächsten Schritt aus dem, was er beobachtet. Hat sich der Dienst danach erholt?

1. <span class="was">Controller: feste Regel</span>
2. Agent: wählt den nächsten Schritt
3. Prüfung: läuft der Dienst wieder?
4. Messung: wie oft es gelingt

---

[en-source]: #d01f7b3a5ba73d6f

<!-- _class: content research -->

# Wie wählt ein Agent im Netzbetrieb seine nächste Aktion?

Eine **Policy**, hier eine Entscheidungsregel und keine BGP-Export-Policy, legt fest, was ein Agent bei einer Beobachtung tut. Was passiert zum Beispiel, wenn eine Prüfung keine Antwort erhält?

| Ansatz | Wie der Agent entscheidet |
|---|---|
| Reaktive Regel | Führt bei einem festgelegten Auslöser die zugehörige Aktion aus |
| Modellbasierter Planer | Vergleicht mögliche Folgen mithilfe eines Modells |
| Reinforcement Learning | Lernt eine Policy aus Aktionen und ihren Belohnungen |
| Sprachmodell mit Tool-Zugriff | Fragt die Route ab und wählt anhand der Antwort den nächsten Schritt |

<div class="sources"><a href="https://artint.info/3e/html/ArtInt3e.Ch2.html">Poole &amp; Mackworth, agent architectures</a> | <a href="https://mitpress.mit.edu/9780262039246/reinforcement-learning/">Sutton &amp; Barto, Reinforcement Learning</a> | <a href="https://arxiv.org/abs/2210.03629">Yao et al., ReAct</a></div>


---

[en-source]: #94e80bf24b295e96

<!-- _class: content research -->

# Reinforcement Learning verbessert eine Policy anhand von Belohnungen.

| Begriff | Bedeutung | Beispiel Lastverteilung |
|---|---|---|
| Zustand | Was der Agent beobachtet | Letzte Nachfrage und Linklasten |
| Aktion | Was er ändert | Linkgewichte |
| Belohnung | Eine Zahl, die das Ergebnis bewertet | Geringere Last auf dem meistgenutzten Link |
| Policy | Die Regel vom Zustand zur Aktion | Die gelernte Gewichtswahl |

Der Agent bevorzugt Aktionen mit mehr Belohnung, muss aber auch unerprobte testen.

Im laufenden Netz ist das riskant: Training im Simulator oder mit aufgezeichnetem Verkehr.

<div class="sources"><a href="https://mitpress.mit.edu/9780262039246/reinforcement-learning/">Sutton &amp; Barto, Reinforcement Learning</a></div>

---

[en-source]: #130f1ad228bad9bd

<!-- _class: content research -->

# Wie lernt ein Agent, Verkehr auf mehrere Wege zu verteilen?

![width:1000px](assets/de/routing-decision.svg)

Eingabe: bisherige Verkehrsmatrizen (Verkehr je Quelle und Ziel). Ausgabe: Linkgewichte. Belohnung: geringere Last auf dem meistgenutzten Link im nächsten Intervall.

<div class="sources"><a href="https://conferences.sigcomm.org/hotnets/2017/papers/hotnets17-final28.pdf">Valadarsky et al., Learning to Route (HotNets 2017)</a></div>


---

[en-source]: #5d9ab3b8415468c0

<!-- _class: content research -->

# Ein Tool kann Erfolg melden, obwohl der Dienst noch ausfällt.

![width:1000px](assets/de/agent-boundary.svg)

Agent und Betriebshandbuch: gleiche Eingaben, gleiche Rechte. Ein unabhängiger Messpunkt prüft den Dienst nach jeder Änderung. Erfasst Fehlversuche, Verweigerungen, Zeit, Kosten.

<div class="sources"><a href="https://arxiv.org/abs/2407.01502">Kapoor et al.: AI agents that matter</a></div>

---

[en-source]: #4f20b693767dc7d3

<!-- _class: content research -->

# Welche Versuche haben den Dienst sicher wiederhergestellt?

| Ergebnis im synthetischen Benchmark | Versuche |
|---|---:|
| Agent meldet Abschluss | 16 von 20 |
| Unabhängige Dienstprüfung erfolgreich | 12 von 20 |
| Eine unbeteiligte Route ändert sich | 2 von 20 |

Sichere Erfolge: zwischen 12 − 2 = 10 und 12.

Welcher der zwölf auch die fremde Route änderte, zeigt erst der Abgleich über die Versuchs-ID.

<div class="sources">Methode: <a href="https://arxiv.org/abs/2407.01502">Kapoor et al., AI Agents That Matter</a>. Synthetischer Reparatur-Benchmark für Lagoon.</div>


---

[en-source]: #bed131f7153d298d

<!-- _class: content research -->

# Zwölf Erfolge in 20 Versuchen: Wie genau ist diese Quote?

**Synthetischer Benchmark:** 12 von 20 Dienstprüfungen gelingen <span class="math-phrase">($\hat p=0{,}60$).</span> Für unabhängige Versuche aus derselben Aufgabenpopulation gilt bei 95 % Konfidenz <span class="math-phrase">$z=1{,}96$.</span>

$$\frac{\hat p+z^2/(2n)\ \pm\ z\sqrt{\hat p(1-\hat p)/n+z^2/(4n^2)}}{1+z^2/n}$$

**95-%-Intervall: 0,387 bis 0,781.** Für sichere Erfolge müssen Dienst- und Sicherheitsbefund desselben Versuchs zusammenpassen.

<div class="sources"><a href="https://doi.org/10.1080/01621459.1927.10502953">Wilson (1927)</a> | <a href="https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm">NIST, binomial confidence intervals</a>. Berechnet aus dem synthetischen Beispiel mit 12 von 20 Erfolgen.</div>

---

[en-source]: #342226981da48075

<!-- _class: content research -->

# Wie oft gelingen alle Versuche mit derselben Aufgabe?

Ein Agent hat 12 von 20 Versuchen bestanden. Besteht er dieselbe Reparatur dreimal hintereinander?

**pass^k** fragt, ob alle $k$ unabhängigen Versuche einer Aufgabe gelingen. Bei $c$ Erfolgen in $n$ Versuchen schätzt man diese Wahrscheinlichkeit durch:

$$\widehat{\mathrm{pass}^k}=\frac{\binom{c}{k}}{\binom{n}{k}},\qquad n\ge k$$

$\binom{c}{k}$ zählt die Möglichkeiten, $k$ von $c$ Versuchen auszuwählen. Wären alle 20 Versuche dieselbe Reparatur: $220/1140\approx0{,}19$, gegenüber 0,60 für einen einzelnen Versuch.

Setzt bei $c<k$ null ein und mittelt über Aufgaben. **pass@k** verlangt mindestens einen Erfolg. Beide Maße brauchen Wiederholungen je Aufgabe.

<div class="sources"><a href="https://arxiv.org/abs/2406.12045">Yao et al., τ-bench (2024), §3</a>.</div>

---

[en-source]: #73c10dd606a9e847

<!-- _class: content research bridge -->

# Wohin gehört welches Ergebnis in eurer Erstfassung zum 11. Januar?

Ein Paper bringt Frage, Studiendesign, Ergebnis und Grenzen in eine feste Reihenfolge.

1. Methoden
2. Ergebnisse
3. Diskussion
4. Abstract

---

[en-source]: #efe069a2f77d9f80

<!-- _class: content research -->

# Jeder Abschnitt eines Papers hat seine Frage.

| Abschnitt | Welche Frage er beantwortet |
|---|---|
| Abstract | Was habt ihr gefunden, unter welchen Bedingungen? |
| Einleitung | Welches Problem geht ihr an, und was ist euer Beitrag? |
| Verwandte Arbeiten | Was ist bekannt, und warum ist eure Frage noch offen? |
| Methode | Wie könnten andere eure Studie wiederholen? |
| Ergebnisse | Was habt ihr beobachtet, mit Einheiten und Unsicherheit? |
| Diskussion und Grenzen | Was bedeutet es, und welche Bedingungen habt ihr nicht geprüft? |
| Fazit | Was folgt daraus, und was bleibt offen? |

Schreibt Methode und Ergebnisse zuerst, Einleitung und Abstract zuletzt.

<div class="sources"><a href="https://cs.stanford.edu/people/widom/paper-writing.html">Widom, Tips for Writing Technical Papers</a></div>

---

[en-source]: #bbf653777aade524

<!-- _class: content research -->

# Der Methodenteil nennt alles, was andere zum Wiederholen eurer Studie brauchen.

| Studienart | Entscheidende Angaben |
|---|---|
| Experiment | Behandlung, Vergleichsbasis, Einheit, Reset, Ergebnisgröße und Abbruchregel |
| Messung | Messpunkte, Zeitraum, Abdeckung und fehlende Datensätze |
| Interviews | Teilnehmerauswahl, Leitfragen, Kodierung und Widersprüche |
| Formale Analyse | Modell, Eigenschaft, Annahmen und ausgeschlossene Verhaltensweisen |

<div class="sources"><a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., Experimentation in Software Engineering</a> | <a href="https://ocw.mit.edu/courses/15-347-doctoral-seminar-in-research-methods-i-fall-2004/ad43d6c188cd35c73baabddbcfe5d6bb_assignment_2.pdf">MIT: research critique</a></div>

---

[en-source]: #1a26b17b0d71047d

<!-- _class: content research -->

# Der Befund gehört in die Ergebnisse, seine Deutung in die Diskussion.

| Teil des Papers | Inhalt |
|---|---|
| Ergebnisse | Befunde, Beobachtungen, Stichproben, Einheiten und Unsicherheit |
| Diskussion | Deutung, Bezug zur Literatur und alternative Erklärungen |
| Grenzen | Was könnte den Befund verzerren? Für welche Fälle gilt er? |

„A alarmierte bei vier von fünf Ausfällen früher“ gehört in die Ergebnisse. Ob ihr A trotz eines späten Alarms einsetzen würdet, diskutiert ihr anschließend.

<div class="sources"><a href="https://mitcommlab.mit.edu/eecs/commkit/journal-article-results/">MIT Communication Lab, Results</a></div>


---

[en-source]: #2fa3f9afe1275af2

<!-- _class: content research -->

# Eine Abbildung muss auch in einer Paper-Spalte lesbar sein.

![width:640px](assets/de/download-distribution.svg)


Exportiert in der endgültigen Größe. Beschriftet Achsen mit Größen und Einheiten. Unterscheidet Reihen auch in Graustufen. Nennt die Quelldaten in der Bildunterschrift.

Beispiel für eine Bildunterschrift: *Erkennungszeit je eingespieltem Ausfall für die Regeln A und B. Fünf synthetische Ausfälle, Daten in `outage-pairs.csv`.*

<div class="sources"><a href="https://mitcommlab.mit.edu/eecs/commkit/journal-article-results/">MIT Communication Lab, Results</a></div>

---

[en-source]: #fd4c4d63928cbd57

<!-- _class: content research -->

# Was kommt ins Abstract?

**Problem → Frage → Methode → Ergebnis → Grenze**

„Vor dem Lastwechsel hatte Ridge den kleineren Prognosefehler. Danach war der letzte Messwert die bessere Prognose.“

Untersucht ihr beide Zeiträume, gehören beide Ergebnisse ins Abstract.

<div class="sources"><a href="https://mitcommlab.mit.edu/eecs/commkit/journal-article-results/">MIT Communication Lab, Results</a> | <a href="https://mitcommlab.mit.edu/eecs/commkit/journal-article-introduction/">MIT: paper introductions</a></div>


---

[en-source]: #30011dd28d9ff7d7

<!-- _class: content research -->

# Welcher zusätzliche Test könnte eure Schlussfolgerung ändern?

Welche Annahme oder fehlende Beobachtung könnte euer wichtigstes Ergebnis kippen?

Testet sie oder grenzt eure Aussage ein. Bei einem Beweis: Schwächt eine Annahme ab. Welcher Schritt gilt dann nicht mehr?

Tauscht die Ergebnisse reihum. Was müsst ihr vor der Erstfassung noch klären?

---

[en-source]: #35bc96c4d212bc35

<!-- _class: content research -->

# Welche Schlussfolgerung gehört in eure Erstfassung?

Haltet fest, wann euer Ergebnis gilt und was sich unter der anderen Bedingung geändert hat. Falls ihr das noch nicht prüfen konntet, benennt die offene Frage.

Gebt die vollständige Erstfassung mit Begleitmaterial bis Mo. 11. Januar, 23:59&nbsp;Uhr, ab. Wer das Paper liest, soll den Beleg für eure Hauptaussage finden können.

---

[en-source]: #a3fdd3bcd2b27572

<!-- _class: day research -->
<!-- footer: "Fr. 22. Jan. | Workshop 5: Peer-Review" -->

## <span>Workshop 5</span> <span>Fr. 22. Jan.</span>

# <span>Peer-Review</span>

<img class="band" src="assets/band-session.svg" alt="">

---

[en-source]: #f4aeab50753c22f0

<!-- _class: content research -->

# Finden andere die Belege in eurem Entwurf?

![width:1040px](assets/de/paper-review.svg)

Verfolgt eine Aussage im zugeteilten Paper bis zum Beleg. Sagt den Autoren, wo euch das Argument überzeugt oder wo ihr den Faden verloren habt.

Nennt beim freiwilligen Review das Paper und euren Namen. Ich behalte das Original. Die Autoren bekommen eine Kopie für die Überarbeitung.

---

[en-source]: #fd390a6f1ba062a9

<!-- _class: content research -->

# Peer Review entscheidet, was ein Fach als Beleg anerkennt.

| Phase | Was passiert |
|---|---|
| Einreichung | Die Autoren schicken das Paper an eine Konferenz oder Zeitschrift |
| Begutachtung | Mehrere Fachleute bewerten es, oft ohne die Autoren zu kennen |
| Antwort | Die Autoren antworten auf die Gutachten und überarbeiten |
| Entscheidung | Annahme, Überarbeitung oder Ablehnung |
| Endfassung | Die Autoren setzen die zugesagten Änderungen um |

Heute habt ihr beide Rollen: Ihr begutachtet ein Paper und beantwortet die Gutachten zu eurem eigenen.

---

[en-source]: #3fd473adecf2cf7a

<!-- _class: content research -->

# Welcher Einwand verlangt welche Änderung?

| Befund im Review | Folge für die Aussage | Passende Reaktion |
|---|---|---|
| Fehler im Vergleich | Die Belege tragen die Aussage in dieser Form nicht | Analyse korrigieren oder den fehlenden Vergleich nachholen |
| Grenze des Ergebnisses | Die Aussage gilt in einem engeren Bereich | Testbedingungen nennen und Aussage eingrenzen |
| Weiterführende Frage | Eine neue Studie könnte die Arbeit erweitern | Nutzen als künftige Arbeit erläutern |

<div class="sources"><a href="https://publicationethics.org/resources/guidelines/cope-ethical-guidelines-peer-reviewers">COPE, guidelines for peer reviewers</a></div>

---

[en-source]: #610ae81d95de3524

<!-- _class: content research -->

# Geringere Linkauslastung allein belegt keine kürzere Laufzeit.

Beispiel: das Paper „Learning to Route“ aus Workshop 4, gelesen als Gutachter.

| Was die Autoren untersuchten | Was im Review belegbar ist |
|---|---|
| An synthetischen Verkehrsmustern gelernte Linkgewichte | Der Vergleich misst die Auslastung des am stärksten genutzten Links. |
| Bimodale Nachfrage (zwei häufige Lastniveaus) | Die gelernte Policy senkte die Spitzenauslastung gegenüber festem Routing. |
| Keine Ende-zu-Ende-Laufzeitmessung | Eine Aussage über schnellere Anfragen braucht eigene Belege. |

<div class="sources"><a href="https://conferences.sigcomm.org/hotnets/2017/papers/hotnets17-final28.pdf">Valadarsky et al., Learning to Route (HotNets 2017)</a></div>

---

[en-source]: #a7168f34c1b3a848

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

Wählt aus der Rückmeldung eine Änderung aus. Zeigt der nächsten Gruppe, wo ihr sie umgesetzt habt und wie sie das Ergebnis prüfen kann. Die Abgabefrist steht im Terminplan.

<div class="sources"><a href="https://www.usenix.org/conference/nsdi26/call-for-artifacts">USENIX NSDI: artifact evaluation</a></div>

---

[en-source]: #dfc06b0d6f0cdb10

<!-- _class: day research -->
<!-- footer: "Fr. 5. Feb. | Workshop 6: Präsentation und Reproduzierbarkeit" -->

## <span>Workshop 6</span> <span>Fr. 5. Feb.</span>

# <span>Präsentation</span> <span>und Reproduzierbarkeit</span>

<img class="band" src="assets/band-session.svg" alt="">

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

[en-source]: #2eb2c00b64a93924

<!-- _class: content research -->

# Lässt sich euer Hauptergebnis reproduzieren?

Stellt eure Frage, den Vergleich, das Ergebnis und eine Grenze vor. Eine andere Gruppe prüft, wie ihr mit dem Artefakt zum Ergebnis gekommen seid. Daraus ergeben sich die letzten Korrekturen.

Die Präsentationen sind unbenotet. Ich gebe die Reihenfolge der drei bis vier Gruppen durch. Die übrige Zeit nutzen wir für Fragen zu den Ergebnissen.

Prüft das Projekt der nächsten Gruppe. Die letzte Gruppe prüft die erste.

- **Messung:** Reproduziert eine Abbildung oder Tabelle. Vergleicht die Ausgaben. Welche Versuche wurden gezählt?
- **Formale Aussage:** Folgt der Herleitung ab den Annahmen. Welchen Schritt könnt ihr nicht überprüfen?

Nennt den Autoren die erste Stelle, an der Belege oder eine klarere Anleitung fehlten.


---

[en-source]: #f2b88c6d304195d6

<!-- _class: content research -->

# Ein kurzer Vortrag führt eine Aussage zu ihrem Beleg.

| Teil | Was das Publikum braucht |
|---|---|
| Problem | Was im Netz ohne Antwort schiefgeht |
| Frage | Die eine Sache, die ihr beantworten wolltet |
| Methode | Genug, um dem Ergebnis zu vertrauen |
| Ergebnis | Eine Abbildung, in einem Satz erklärt |
| Grenze | Bedingungen, die ihr nicht geprüft habt |

Eine Botschaft pro Folie, als Satz im Titel. Die Abbildung muss in der letzten Reihe lesbar sein.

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

[en-source]: #2c274586f549e318

<!-- _class: content research -->

# Was könnt ihr jetzt beantworten, was im Oktober offen war?

| Teil | Was ihr jetzt könnt |
|---|---|
| Tag 1 | Eine Anfrage durch Namensauflösung, Weiterleitung, Routing und Transport verfolgen |
| Tag 2 | Einen Konfigurationsfehler finden, sicher beheben und den Vorfall dokumentieren |
| Tag 3 | Einen Ausfall bemerken, bevor ein Nutzer ihn meldet, und sagen, wie schnell |
| Workshops | Aus einer Frage Belege machen, die andere prüfen können |

Die Studie: Prüfungen im Sekundentakt erkannten alle 20 Ausfälle von 6&nbsp;s, alle 5&nbsp;s nur 4. Nur Regel A erfüllt die Anforderung, solange ihr Collector mitkommt.

Die Frage vom ersten Tag beantwortet ihr jetzt mit Messdaten und benennt den Fehler, der die Antwort ändern würde.

---

[en-source]: #dd4eaed37dfca259

<!-- _class: content research -->

# Wie ich KI für diesen Kurs genutzt habe

Für Folien, Grafiken, Beispiele und Lab-Skripte habe ich Codex von OpenAI und Claude Code von Anthropic genutzt.

Beide Werkzeuge haben mir auch beim Prüfen von Befehlen, Layout und Exporten geholfen. Die Kursmaterialien habe ich selbst geprüft.

---

[en-source]: #d99837228e30bd50

<!-- _class: course-cover -->
<!-- _paginate: false -->

<img class="band" src="assets/band-cover.svg" alt="">

# <span>Danke euch!</span>

<img class="logo" src="theme/hs-fulda-logo.svg" alt="Hochschule Fulda">
