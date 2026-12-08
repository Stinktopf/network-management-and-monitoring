---
marp: true
theme: default
paginate: true
footer: "AI5049, Hochschule Fulda | Mon 12 Oct | Course introduction"
size: 16:9
lang: en
title: Network Management and Monitoring (AI5049)
description: Course slides for AI5049, winter semester 2026/27, Hochschule Fulda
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
<!-- _class: course-cover -->
<!-- _paginate: false -->
<!-- _footer: "Hochschule Fulda | Mon 12 Oct | Course introduction" -->

<p class="cover-term"><strong>AI5049</strong> Winter Semester 2026/27</p>

# Network<br>Management<br>and Monitoring

Lucas Immanuel Nickel

<img class="cover-art" src="assets/course-cover.svg" alt="ReefNet’s two core links and its connections to Ocean Research, Lagoon Transit and Pacific Transit">

---

<!-- _class: content core -->

# From which networks is the service reachable?

In the Operations lab, a user at Lagoon reports that the Ocean Research web service is unreachable.

| Question | How we test it |
|---|---|
| Does the host reply? | Ping its IPv4 and IPv6 addresses from Lagoon and Pacific. |
| Does the web service respond? | Repeat the comparison with HTTP. |
| Does the affected upstream have a route to the service? | Compare the prefix ReefNet advertises with the route the upstream installs. |

ReefNet is the Internet service provider (ISP) between the probes and Ocean Research.

---

<!-- _class: content core -->

# About me

Lucas Immanuel Nickel

- Network Operations Engineer at DE-CIX
- Research Associate at Fulda University of Applied Sciences
- M.Sc. Applied Computer Science, research stay at the University of Toronto

---

<!-- _class: content calendar -->

# Three lab days on ReefNet

Winter semester 2026/27

| Date | Time | Topic |
|---|---|---|
| Mon 12 Oct | 13:45–17:00 | Networking 101 |
| Tue 13 Oct | 08:45–15:15 | Operations, automation and incidents |
| Wed 14 Oct | 08:45–15:15 | Monitoring and observability |

Short demos, then exercises on the university lab PCs. Containerlab is already installed.

---

<!-- _class: content calendar -->

# Full draft in January, final paper in February

Winter semester 2026/27. Workshops: 13:45–18:45.

| Date | What |
|---|---|
| Fri 30 Oct | Questions and sources |
| Fri 13 Nov | Experimental design |
| Fri 27 Nov | Analysis |
| **Fri 27 Nov** | **Group selection closes, 23:59** |
| Fri 11 Dec | Evaluation of Project Results |
| **Mon 11 Jan** | **Full draft and supporting material, 23:59** |
| Fri 22 Jan | Peer review in class |
| Fri 5 Feb | Presentations and reproduction |
| **Fri 12 Feb** | **Paper, artifact and declaration, 23:59** |

Presentations are ungraded.

---

<!-- _class: content core -->

# How we work together in the workshops

| Phase | What happens |
|---|---|
| Opening | I outline the session, breaks and finish time. |
| Methods | We work through a network example together. |
| Project work | You choose what to try. If you get stuck, we look at it together. |
| Closing | Each group chooses its next step. |

Attendance is voluntary. Give others time to finish speaking. During a group consultation, please wait until the group has finished before joining in.

---

<!-- _class: content core -->

# Your project answers one question with a paper and artifact.

**One question. Teams of 3–4. Explain what you compare and why.**

| Submit | Requirement |
|---|---|
| Paper | English, IEEE two-column, six pages including references |
| Artifact | Reproducible evidence |
| Declaration | Contributions, outside the page limit |

Group selection: **Mon 12 Oct, 13:45 → Fri 27 Nov, 23:59**. Nominate one contact person.

<div class="sources"><a href="https://conferences.ieeeauthorcenter.ieee.org/write-your-paper/authoring-tools-and-templates/">IEEE paper templates</a></div>

---

<!-- _class: content core -->

# Projects require an original investigation within the course scope.

Investigate network operation, automation or monitoring through **original empirical, technical or formal work**. Use literature to inform your investigation. A literature review alone is not enough.

Outside the course scope:
- Attacks, exploitation, bypassing protections or credential capture
- Covert surveillance, personal profiling or DPI of private communication
- Active tests on third-party systems without permission

You can study protocols and introduce faults in your own lab.

---

<!-- _class: content core -->

# The paper and artifact determine the project grade.

The **paper and artifact** are assessed together. Normally one group grade. Substantial, documented contribution differences may lead to individual grades.

| Paper area | Weight |
|---|---:|
| Introduction & related work | 20% |
| Approach & methodology | 25% |
| Evaluation & results | 30% |
| Discussion & conclusion | 15% |
| Abstract, writing & reproducibility | 10% |

---

<!-- _class: content core -->

# The declaration records individual and joint contributions.

Record individual and joint work in [DECLARATION.md](https://github.com/Stinktopf/network-management-and-monitoring/blob/main/slides/resources/templates/DECLARATION.md).

| Record | Make it concrete |
|---|---|
| Paper | Sections, figures and revisions |
| Artifact | Code, configuration and experiments |
| Joint work | Shared task and each person’s contribution |

---

<!-- _class: content core -->

# The artifact lets a reader check the paper's evidence.

The paper makes the argument. The **artifact** lets me check it.

- Code and configurations
- Data and software versions
- Reproduction steps
- Seeds, failed runs and exclusions

Public repository: optional. Access for the examiner: required.

---

<!-- _class: content core -->

# Scientific integrity requires evidence others can check.

Follow the [IEEE publishing ethics requirements](https://journals.ieeeauthorcenter.ieee.org/become-an-ieee-journal-author/publishing-ethics/ethical-requirements/).

- Cite ideas, methods, data and figures
- Check references against the original
- Report what you actually measured
- Keep counter-evidence
- State limitations and uncertainty

A result against your hypothesis is still a result.

---

<!-- _class: content core -->

# You must disclose substantive AI assistance.

Follow the [IEEE policy on AI-generated content](https://conferences.ieeeauthorcenter.ieee.org/author-ethics/guidelines-and-policies/submission-policies/).

- Spelling and grammar fixes only: disclosure optional
- Generated or substantially rewritten text: disclose
- Generated figures or code: disclose
- Name the system, affected parts and extent in the **Acknowledgments**

You are responsible for the references, code and technical claims.

---

<!-- _class: content core -->

# One qualifying peer review earns one grade step.

**In class, no make-up date.**

One qualifying review improves the individual grade by **one step**, e.g. 2.3 → 2.0. Best possible grade: **1.0**. Failing grades remain unchanged.

One page, legibly handwritten, German or English. Work independently. **No AI or other aids.**

For recognized accommodations, contact the lecturer early.

---

<!-- _class: content core -->

# A qualifying review covers four criteria.

- **Summary:** question and main result
- **Method:** assess a methodological choice
- **Judgment:** strength and limitation with reasons
- **Revision:** propose a feasible improvement

I record the four criteria and my reasons.

---

<!-- _class: day core -->
<!-- footer: "AI5049, Hochschule Fulda | Mon 12 Oct | Day 1: Networking" -->

## <span>Day 1</span> <span>Mon 12 Oct</span>

# Networking

<img class="day-art" src="assets/course-cover.svg" alt="">

---

<!-- _class: content core -->

# Follow a request from Lagoon to Ocean Research.

![width:1040px](assets/diagrams/request-network.svg)

A probe is a host that sends test requests. Today both providers, Lagoon and Pacific, can reach Ocean Research. Follow a visit to the service from DNS lookup to HTTP reply. Where do the packets cross a router?

Lab addresses and values come from ReefNet unless marked otherwise.

---

<!-- _class: content core -->

# A network has a documented state and a running state.

| View | What it tells us about Lagoon |
|---|---|
| Inventory (NetBox) | Which handoff should connect the two networks |
| Router | Which next hop this router selects for the prefix |
| Measurement history (Grafana) | When the interface last changed state |
| External probe | Whether a request actually completed from Lagoon |

The cable can be documented and the port up while the customer route is missing. The probe can test reachability from Lagoon.

---

<!-- _class: content core -->

# Each layer carries the data of the layer above it.

![width:1040px](assets/diagrams/dns-encapsulation.svg)

A Domain Name System (DNS) lookup asks for an address. The host wraps it in UDP or TCP, then IP, then Ethernet. Ethernet carries the frame across one link. The destination unwraps it.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc768.html">RFC 768, UDP</a> | <a href="https://www.rfc-editor.org/rfc/rfc9293.html">RFC 9293, TCP</a></div>

---

<!-- _class: content core -->

# DNS resolves service names to address records.

![width:1040px](assets/diagrams/dns-resolution.svg)

A recursive resolver follows DNS referrals. The TTL limits how long it may reuse an answer. A records carry IPv4 addresses, AAAA records IPv6. Our probe asks Ocean Research directly.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc1034.html">DNS: RFC 1034</a> | <a href="https://www.rfc-editor.org/rfc/rfc3596.html">AAAA: RFC 3596</a></div>

---

<!-- _class: content core -->

# TCP and UDP offer different transport services.

| | TCP | UDP |
|---|---|---|
| Data | Ordered byte stream | Individual datagrams |
| Connection | Required | None |
| Retransmission | Built in | Application decides |

Within TCP or UDP, an IP address and port identify the endpoint.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc768.html">UDP: RFC 768</a> | <a href="https://www.rfc-editor.org/rfc/rfc9293.html">TCP: RFC 9293</a></div>

---

<!-- _class: content core -->

# TCP establishes a connection before application exchange.

![width:1040px](assets/diagrams/tcp-handshake.svg)

The client sends SYN, the server replies SYN+ACK and the client acknowledges before exchanging application data. TCP then orders bytes, retransmits loss and controls congestion.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc9293.html">RFC 9293, TCP</a></div>

---

<!-- _class: content core -->

# Five fields identify a transport flow.

HTTP check from the Lagoon probe to Ocean Research:

| Field | Value |
|---|---|
| Source address | `203.0.113.10` |
| Destination address | `198.51.100.10` |
| Protocol | TCP |
| Source port | Chosen by the client, such as `51514` |
| Destination port | `80`, HTTP |

Packets sharing this **5-tuple** form one flow. A later connection can use another source port.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc9293.html">RFC 9293, TCP</a> | <a href="https://www.rfc-editor.org/rfc/rfc7011.html">Flow keys: RFC 7011</a></div>

---

<!-- _class: content core -->

# Routers change link headers while forwarding the IP packet.

![width:1040px](assets/diagrams/router-forwarding.svg)

The destination IP identifies the Ocean Research host. The router finds the next hop and writes its Ethernet address (MAC address) into a new frame for that link.

<div class="sources"><a href="https://standards.ieee.org/ieee/802.3/10422/">IEEE 802.3-2022, Ethernet</a> | <a href="https://www.rfc-editor.org/rfc/rfc1812.html">RFC 1812, IPv4 routing</a> | <a href="https://www.rfc-editor.org/rfc/rfc8200.html">IPv6: RFC 8200</a> | <a href="https://www.rfc-editor.org/rfc/rfc791.html">IPv4: RFC 791</a></div>

---

<!-- _class: content core -->

# On-link destinations can be reached without a gateway.

![width:1040px](assets/diagrams/local-remote.svg)

A /25 leaves seven host bits: 128 addresses. Lagoon’s connected prefix spans 203.0.113.0 through .127. For .42 the probe looks up the destination’s MAC address. For 198.51.100.10 it looks up the gateway’s MAC address.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc1812.html">RFC 1812, IPv4 routing</a></div>

---

<!-- _class: content core -->

# The longest matching prefix selects the next hop.


Destination: **198.51.100.200**. Example Forwarding Information Base (FIB):

| Prefix | Next hop |
|---|---|
| `0.0.0.0/0` | `10.0.0.1` |
| `198.51.100.0/24` | `10.0.0.2` |
| **`198.51.100.128/25`** | **`10.0.0.3`** |

All three prefixes match .200. The /25 fixes the most address bits, so the router forwards this packet to 10.0.0.3.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc1812.html">RFC 1812, IPv4 routing</a> | <a href="https://www.rfc-editor.org/rfc/rfc1812.html#section-5.2.4.3">Longest prefix match: RFC 1812</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content core -->

# Neighbor resolution finds the next-hop MAC address.

![width:880px](assets/diagrams/neighbor-resolution.svg)

<div class="paired-notes">
<div><h2>IPv4: Address Resolution Protocol (ARP)</h2><p>Resolve the selected next hop’s IPv4 address to its MAC address.</p></div>
<div><h2>IPv6: Neighbor Discovery (ND)</h2><p>Resolve the selected next hop’s IPv6 address using ICMPv6.</p></div>
</div>

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4861.html">ND: RFC 4861</a> | <a href="https://www.rfc-editor.org/rfc/rfc826.html">ARP: RFC 826</a></div>

---

<!-- _class: content core -->

# Switches learn source MACs and forward by destination MAC.

![width:1040px](assets/diagrams/switch-forwarding.svg)

The switch learns a source MAC address on the ingress port. It forwards a known destination to the learned port and floods an unknown destination to eligible ports in the same broadcast domain.

<div class="sources"><a href="https://1.ieee802.org/maintenance/802-1q-2022-rev/">IEEE 802.1Q, Bridges and Bridged Networks</a></div>

---

<!-- _class: content core -->

# Where do these routes come from?

In the running lab, use `quit` to leave a router and `exit` to leave a Linux node.

| Route source | Origin |
|---|---|
| Connected | Addressed interface |
| Static | Operator configuration |
| Dynamic | Routing protocol |

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=edge01.bob1.reefnet.test</code></div>
<div class="terminal-label">Router CLI</div>
<pre><code>show network-instance default route-table ipv4-unicast summary</code></pre>
</div>

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc1812.html">RFC 1812, IPv4 routing</a></div>


---

<!-- _class: content core -->

# An autonomous system presents an external routing policy.

![width:1040px](assets/diagrams/as-domains.svg)

An autonomous system (AS) is an administrative routing domain with an external routing policy. An Interior Gateway Protocol (IGP) finds routes inside it. The customer and transit networks in the figure can each contain many routers.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4271.html">RFC 4271, BGP</a></div>

---

<!-- _class: content core -->

# RIP shares distances while OSPF shares link information.


![width:1100px](assets/diagrams/routing-methods.svg)

<div class="paired-notes">
<div><p><strong>RIP: B tells A its distance to D.</strong><br>A adds one hop to B and advertises D at two hops.</p></div>
<div><p><strong>OSPF: each router describes its links.</strong><br>Neighbors relay those descriptions across the area. Each router builds the map and computes paths from itself.</p></div>
</div>

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc2328.html">OSPF: RFC 2328</a> | <a href="https://www.rfc-editor.org/rfc/rfc2453.html">RIP: RFC 2453</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content core -->

# OSPF calculates least-cost paths from a shared topology.

<div class="figure-explanation">
<img src="assets/diagrams/igp-costs.svg" alt="Example: A reaches D through B at cost 2 rather than through C at cost 7.">
<div>
<p>Dijkstra’s algorithm minimizes the sum of link costs.<br>Via B: <strong>1 + 1 = 2</strong>. Via C: 5 + 2 = 7.</p>
<p>ReefNet uses OSPFv2 for IPv4 and OSPFv3 for IPv6 loopback reachability. Each version shows two full adjacencies: one neighbor over two core links.</p>
</div>
</div>

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=edge01.bob1.reefnet.test</code></div>
<div class="terminal-label">Router CLI</div>
<pre><code>show network-instance default protocols ospf neighbor</code></pre>
</div>

<div class="synthetic-label">Synthetic example.</div>

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc5340.html">OSPFv3: RFC 5340</a> | <a href="https://www.rfc-editor.org/rfc/rfc2328.html">OSPFv2: RFC 2328</a></div>

---

<!-- _class: content core -->

# BGP exchanges prefixes and path attributes.

The Border Gateway Protocol (BGP) is a **path-vector protocol**. An advertisement names a reachable prefix and carries attributes such as the path of autonomous systems.

<div class="paired-notes">
<div><h2>eBGP</h2><p>Routes between ASes.</p></div>
<div><h2>iBGP</h2><p>Routes within an AS.<br>The IGP reaches ReefNet's iBGP next hops.</p></div>
</div>

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=edge01.bob1.reefnet.test</code></div>
<div class="terminal-label">Router CLI</div>
<pre><code>show network-instance default protocols bgp neighbor</code></pre>
<pre><code>show network-instance default protocols bgp routes ipv4 summary</code></pre>
</div>

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4271.html">BGP: RFC 4271</a></div>

---

<!-- _class: content core -->

# BGP negotiates which route families a session carries.

**AFI** (Address Family Identifier): e.g. IPv4 or IPv6.<br> **SAFI** (Subsequent Address Family Identifier): e.g. unicast.

| In ReefNet | Routes to destinations such as |
|---|---|
| `ipv4-unicast` | `198.51.100.0/24` |
| `ipv6-unicast` | `2001:db8:100::/48` |

Read the peer address and the AFI/SAFI column separately. The peer address identifies the session endpoint. AFI/SAFI identifies the routes it can carry.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4760.html">Multiprotocol BGP: RFC 4760</a></div>

---

<!-- _class: content core -->

# Local policy can favor a longer BGP path.

For comparable routes:

1. Apply local policy.
2. Prefer higher local preference.
3. Compare AS_PATH and further tie-breakers.

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=edge01.bob1.reefnet.test</code></div>
<div class="terminal-label">Router CLI</div>
<pre><code>show network-instance default protocols bgp routes ipv4 prefix 198.51.100.0/24</code></pre>
</div>

If the customer route has higher local preference, it can win even when its AS path is longer.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4271.html">RFC 4271, BGP</a></div>

---

<!-- _class: content core -->

# Transit and peering exchange different sets of routes.

| | Transit | Peering |
|---|---|---|
| Reachability | Provider carries customer traffic to other networks | Peers exchange routes for their own networks and their customers |
| Agreement | Customer pays provider | Often settlement-free |

An **Internet exchange point (IXP)** connects networks for peering. Two peers can reach each other’s customers there. Reaching a third network requires a route to it.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc7908.html">RFC 7908, route leaks</a></div>

---

<!-- _class: content core -->

# Prefix delegation assigns address space to networks.

![width:1040px](assets/diagrams/address-hierarchy.svg)

IANA delegates address space to regional Internet registries (RIRs), which allocate it onward to networks. This is an administrative hierarchy, not the packet forwarding path. ReefNet uses documentation prefixes.

<div class="sources"><a href="https://www.iana.org/numbers">IANA, Number Resources</a></div>

---

<!-- _class: content core -->

# A reply needs its own route back to the client.

![width:1040px](assets/diagrams/response-path.svg)

The service performs its own route lookup for the reply. Its path may differ from the request path, so check both directions when only one probe fails.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc1812.html">RFC 1812, IPv4 routing</a></div>

---

<!-- _class: content core -->

# ICMP reports reachability and delivery problems.

| Message | Meaning |
|---|---|
| Echo Request / Reply | Ping |
| Destination Unreachable | Cannot deliver |
| Time Exceeded | TTL / Hop Limit expired |
| Packet Too Big (IPv6) | Exceeds link MTU |

A ping reply proves IP reachability, not application health.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4443.html">ICMPv6: RFC 4443</a> | <a href="https://www.rfc-editor.org/rfc/rfc792.html">ICMP: RFC 792</a></div>

---

<!-- _class: content core -->

# IPv6 uses Packet Too Big to discover path limits.

![width:900px](assets/diagrams/pmtud-sequence.svg)

IPv6 routers cannot fragment a packet. Links must carry at least 1,280 bytes.

If Packet Too Big is blocked, a handshake may succeed and a larger transfer hang. Limiting TCP segment size helps TCP alone. UDP and QUIC still need path-MTU discovery.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc8200.html">IPv6: RFC 8200</a> | <a href="https://www.rfc-editor.org/rfc/rfc4443.html">RFC 4443, ICMPv6</a> | <a href="https://www.rfc-editor.org/rfc/rfc4890.html">ICMPv6 filtering: RFC 4890</a> | <a href="https://www.rfc-editor.org/rfc/rfc2923.html">PMTUD black holes: RFC 2923</a> | <a href="https://www.rfc-editor.org/rfc/rfc8201.html">PMTUD: RFC 8201</a></div>

---

<!-- _class: content core -->

# Traceroute reveals responding hops by expiring packet lifetimes.

![width:1040px](assets/diagrams/traceroute-ttl.svg)

Traceroute sends probes with increasing IPv4 TTL or IPv6 Hop Limit values. Routers where the value expires can return ICMP Time Exceeded, revealing responding hops. A missing reply alone does not identify a forwarding failure.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc1812.html">RFC 1812, IPv4 routing</a></div>

---

<!-- _class: content core -->

# Link errors can interrupt a correctly routed path.

| Medium | Signal | Fault evidence |
|---|---|---|
| Copper | Electrical | Link loss, FCS errors |
| Fiber | Light | Low receive power, FCS errors |

A **frame check sequence (FCS)** detects frame corruption. Rising FCS errors can indicate trouble while the link stays up.

<div class="sources"><a href="https://standards.ieee.org/ieee/802.3/10422/">IEEE 802.3-2022, Ethernet</a></div>

---

<!-- _class: content core -->

# How does the request reach Ocean Research and return?

Start from the Lagoon probe. Your destination is `data.oceanresearch.test`.

**60 minutes:** 30 for setup, then 30 to explore. In WSL on the lab PC:
```bash
cd ~;
git clone https://github.com/Stinktopf/network-management-and-monitoring.git;
cd network-management-and-monitoring;
make setup;
make networking;
make task;
```

`make setup` ends with READY FOR CLASS. Check DNS and HTTP, then sketch where the packet goes. Compare the path from Pacific and repeat over IPv6. [Exercise overview](https://github.com/Stinktopf/network-management-and-monitoring#exercises)

---

<!-- _class: content core -->

# The checks separate naming, forwarding and application success.

| Check | Prepared Networking result and meaning |
|---|---|
| DNS | `data.oceanresearch.test` resolves to `198.51.100.10` and `2001:db8:100::10` |
| Next hop | Lagoon uses `203.0.113.1` for the remote IPv4 service |
| Return path | Replies need the customer-side route back to the probe network |
| HTTP | A response verifies the application exchange beyond ICMP reachability |

Repeat from Pacific and over both address families, then compare your observations with the prepared state. Keep one result you can explain and any unresolved difference in your notes.

---

<!-- _class: day core -->
<!-- footer: "AI5049, Hochschule Fulda | Tue 13 Oct | Day 2: Operations and automation" -->

## <span>Day 2</span> <span>Tue 13 Oct</span>

# Operations <span class="nowrap">and automation</span>

<img class="day-art" src="assets/course-cover.svg" alt="">

---

<!-- _class: content core -->

# Lagoon can reach the customer over IPv6. What happened to IPv4?

1. Compare both probes and address families. Follow the customer prefix until you find where it disappears.
2. Repair the fault in the CLI. Recreate it for the gNMI repair. Test the service after each repair.
3. In the operator cases, look for how engineers reached routers during a backbone outage.

Lab addresses and values come from ReefNet unless marked otherwise.

---

<!-- _class: content core -->

# The failure affects one path and one address family.

![width:1040px](assets/diagrams/incident-scope.svg)

Only Lagoon IPv4 fails to reach Ocean Research. Lagoon IPv6 and both Pacific checks work. Follow the missing IPv4 route toward Lagoon.

---

<!-- _class: content core -->

# Compare both sources and both address families.

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=probe01.bob1.lagoontransit.test</code></div>
<div class="terminal-label">Inside the Lagoon probe</div>
<pre><code>ping -4 -c 3 -W 1 198.51.100.10;
ping -6 -c 3 -W 1 2001:db8:100::10;</code></pre>
</div>

Return with `exit`. In WSL, open Pacific and repeat both tests:

```bash
make enter NODE=probe01.bob1.pacifictransit.test;
```

---

<!-- _class: content core -->

# Management, control and data planes have different jobs.

![width:1040px](assets/diagrams/three-planes.svg)

The CLI reads configuration. BGP selects a route. The data plane forwards the packet. The probe checks whether the request completed end to end.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc7426.html">RFC 7426, network planes</a></div>

---

<!-- _class: content core -->

# Are the BGP sessions on ReefNet Edge 01 established?

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=edge01.bob1.reefnet.test</code></div>
<div class="terminal-label">Router CLI</div>
<pre><code>show network-instance default protocols bgp neighbor</code></pre>
</div>

Check the peer state here. Then look for the customer prefix on Edge 01 and in its advertisements to Lagoon.

| Peer | Peer address |
|---|---|
| Ocean Research | `192.0.2.0` |
| Lagoon Transit | `192.0.2.2`, `2001:db8:0:a::` |
| ReefNet edge02 (iBGP) | `10.255.0.2` |

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4271.html">RFC 4271, BGP</a></div>


---

<!-- _class: content core -->

# A received BGP route still needs an active forwarding entry.

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=edge01.bob1.reefnet.test</code></div>
<div class="terminal-label">Router CLI</div>
<pre><code>show network-instance default protocols bgp routes ipv4 prefix 198.51.100.0/24
show network-instance default protocols bgp routes ipv6 prefix 2001:db8:100::/48
show network-instance default route-table ipv4-unicast prefix 198.51.100.0/24</code></pre>
</div>

Compare the IPv4 prefix in BGP and the route table. Its active next hop is 192.0.2.0 on ethernet-1/1.0. The IPv6 BGP entry is a separate control.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4271.html">RFC 4271, BGP</a></div>

---

<!-- _class: content core -->

# Compare the prefix advertised toward each upstream.

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=edge01.bob1.reefnet.test</code></div>
<div class="terminal-label">Router CLI: toward Lagoon</div>
<pre><code>show network-instance default protocols bgp neighbor 192.0.2.2 advertised-routes ipv4</code></pre>
</div>

<div class="terminal">
<div class="terminal-entry"><strong>WSL after quit</strong><code>make enter NODE=edge02.bob1.reefnet.test</code></div>
<div class="terminal-label">Router CLI: toward Pacific</div>
<pre><code>show network-instance default protocols bgp neighbor 192.0.2.5 advertised-routes ipv4</code></pre>
</div>

Look for `198.51.100.0/24` in both advertisements. If only Pacific gets it, inspect the export toward Lagoon.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4271.html">RFC 4271, BGP</a></div>

---

<!-- _class: content core -->

# Where does the Lagoon IPv4 path fail, and how can you repair it?

Users behind Lagoon Transit cannot reach `data.oceanresearch.test` over IPv4. Start in WSL:
```bash
cd ~/network-management-and-monitoring && git pull;
make operations;
make task;
```

**60 minutes:** steps 1–5. Find the fault, repair it with the CLI and verify recovery. Keep your commands and evidence. We compare diagnoses after step 5.

[Exercise overview](https://github.com/Stinktopf/network-management-and-monitoring#exercises)

---

<!-- _class: content research -->

# The missing Lagoon advertisement identifies the export boundary.

| Prepared scenario evidence | Reasoning |
|---|---|
| Lagoon IPv4 fails, three controls work | The failure is specific to one path and family |
| Sessions are up and Edge 01 has the prefix | Receipt and adjacency are working |
| Edge 01 omits the prefix toward Lagoon | Investigate export selection at that boundary |
| `lagoon-v4` attaches `BLOCK-CUSTOMER-V4` | The override rejects the customer prefix |

Remove the group override. Then check the route and test the service from both probes.

---

<!-- _class: content core -->

# Which export policy applies to Lagoon?

A group inherits the BGP instance policy unless it has its own. Compare the IPv4 and IPv6 groups.

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=edge01.bob1.reefnet.test</code></div>
<div class="terminal-label">Router CLI</div>
<pre><code>info from running network-instance default protocols bgp group lagoon-v4
info from running network-instance default protocols bgp group lagoon-v6
info flat from running | grep export-policy</code></pre>
</div>

```text
set / network-instance default protocols bgp export-policy [ EXPORT-BGP ]
set / network-instance default protocols bgp group lagoon-v4 export-policy [ BLOCK-CUSTOMER-V4 ]
```

Only `lagoon-v4` has an override. `flat` prints full paths and `grep` filters them.

<div class="sources"><a href="https://documentation.nokia.com/srlinux/25-7/books/system-mgmt/cli-interface.html">SR Linux CLI guide</a></div>


---

<!-- _class: content core -->

# Follow the policy attachment to its matching prefix.

Inside edge01, shortened output:

```text
info from running network-instance default protocols bgp group lagoon-v4
    export-policy [ BLOCK-CUSTOMER-V4 ]
info from running routing-policy policy BLOCK-CUSTOMER-V4
    statement 10: prefix-set CUSTOMER-V4 → policy-result reject
    statement 20: protocol bgp → policy-result accept
info from running routing-policy prefix-set CUSTOMER-V4
    prefix 198.51.100.0/24 mask-length-range exact
```

Group → policy → prefix-set: the customer prefix is rejected toward Lagoon.

---

<!-- _class: content core -->

# Removing the group override restores policy inheritance.

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=edge01.bob1.reefnet.test</code></div>
<div class="terminal-label">Router CLI</div>
<pre><code>enter candidate</code></pre>
<pre><code>delete / network-instance default protocols bgp group lagoon-v4 export-policy</code></pre>
<pre><code>diff</code></pre>
<pre><code>commit now</code></pre>
</div>

`lagoon-v4` then inherits `EXPORT-BGP`. Do not edit the policies, leave `lagoon-v6` alone.

<div class="sources"><a href="https://documentation.nokia.com/srlinux/25-7/books/system-mgmt/cli-interface.html">SR Linux CLI guide</a></div>

---

<!-- _class: content core -->

# External checks verify the repaired service and its controls.

<div class="terminal">
<div class="terminal-entry"><strong>WSL after quit</strong><code>make enter NODE=probe01.bob1.lagoontransit.test</code></div>
<div class="terminal-label">Inside the Lagoon probe</div>
<pre><code>curl --fail --max-time 5 -4 http://198.51.100.10/;
curl --fail --max-time 5 -g -6 &#x27;http://[2001:db8:100::10]/&#x27;;</code></pre>
</div>

<div class="terminal">
<div class="terminal-entry"><strong>WSL after exit</strong><code>make enter NODE=probe01.bob1.pacifictransit.test</code></div>
<div class="terminal-label">Inside the Pacific probe: repeat both HTTP checks</div>
</div>

Return with `exit`, then run `make test`.

<div class="sources"><a href="https://curl.se/docs/manpage.html#--fail">curl: HTTP checks</a></div>

---

<!-- _class: content core -->

# An incident record connects impact, cause and recovery.

A **Reason for Outage (RFO)** records what the next operator needs to know.

| Stage | ReefNet example |
|---|---|
| Impact and evidence | Lagoon cannot reach the customer over IPv4. Its IPv6 check and both Pacific checks pass. |
| Diagnosis | A group export-policy override filters the prefix |
| Action | Remove that override and restore policy inheritance |
| Verification | Both external probes reach the service over IPv4 and IPv6 |
| Prevention | Test exports for each upstream and address family |

<div class="sources"><a href="https://sre.google/sre-book/postmortem-culture/">Google SRE, Postmortem Culture</a></div>

---

<!-- _class: content core -->

# ReefNet also exports a provider route to another provider.

edge01 advertises to Lagoon Transit (`192.0.2.2`):

| Prefix | AS path | Learned from | Usual commercial export policy |
|---|---|---|---|
| `198.51.100.0/24` | 65000 65010 | customer Ocean Research | send to everyone |
| `203.0.113.128/25` | 65000 65200 | provider Pacific Transit | **customers only** |

During the fault, Lagoon received only the Pacific route. ReefNet’s `match protocol bgp` accepts it for export. Lagoon can therefore send Pacific-bound traffic through ReefNet.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc7908.html">Route leaks: RFC 7908</a></div>

---

<!-- _class: content core -->

# Root cause analysis connects the symptom to prevention.

A **root cause analysis (RCA)** asks why the incident happened and how it might recur. Start from the symptom recorded in the RFO and work backward.

| Why? | ReefNet incident |
|---|---|
| Service unreachable from Lagoon over IPv4 | `198.51.100.0/24` not exported to `192.0.2.2` |
| Not exported | Group override `BLOCK-CUSTOMER-V4` on `lagoon-v4` |
| Override present | A configuration change attached it |
| Prevention to investigate | Export checks per upstream and address family |

<div class="sources"><a href="https://sre.google/sre-book/postmortem-culture/">Google SRE, Postmortem Culture</a></div>

---

<!-- _class: content core -->

# FCAPS separates five management responsibilities.

- **Fault**: detect, isolate and recover
- **Configuration**: control intended state
- **Accounting**: attribute resource use
- **Performance**: measure service and capacity
- **Security**: control access and change

Today: a **Fault** (customer IPv4 service unreachable from Lagoon) caused by a **Configuration** change (group override).

<div class="sources"><a href="https://www.itu.int/rec/T-REC-X.700-199209-I/en">ITU-T X.700, management framework</a></div>

---

<!-- _class: content core -->

# Did the change restore the service?

![width:1040px](assets/diagrams/change-loop.svg)

Compare `gnmic get` with the intended policy. Preview with `set --dry-run`, then send with `set`.

Read back the policy and test HTTP from the probe. If the test fails, record the state, roll back and retest.

<div class="sources"><a href="https://sre.google/workbook/canarying-releases/">Google SRE Workbook, Canarying Releases</a></div>


---

<!-- _class: content core -->

# Inventory links the service prefix to the change target.

| `GET /api/…` | Fact used for the change |
|---|---|
| `dcim/devices/?name=edge01.bob1.reefnet.test` | Management IP `172.20.20.11` on `mgmt0` |
| `dcim/interfaces/?device=edge01.bob1.reefnet.test` | `ethernet-1/3` connects to Lagoon |
| `ipam/asns/?asn=65100` | AS 65100 identifies Lagoon Transit |
| `ipam/prefixes/?prefix=198.51.100.0/24` | Ocean Research service prefix |

Edge 01 should announce the customer prefix to Lagoon. Check this intended relationship against live device state.

<div class="sources"><a href="https://netboxlabs.com/docs/netbox/integrations/rest-api/">NetBox, REST API</a></div>

---

<!-- _class: content core -->

# The inventory identifies the device's management address.

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=operations01.bob1.reefnet.test</code></div>
<div class="terminal-label">Inside operations01</div>
<pre><code>AUTH=&quot;Authorization: Bearer $(cat /state/netbox-token)&quot;;
API=http://netbox.bob1.reefnet.test:8080/api;
curl -fsS -H &quot;$AUTH&quot; &quot;$API/dcim/devices/?name=edge01.bob1.reefnet.test&quot; &gt; device.json;
jq &#x27;{count, devices: [.results[] | {name, primary_ip4}]}&#x27; device.json;</code></pre>
</div>

Look up the device by name. Use 172.20.20.11 only if exactly one device matches. Keep the token private.

<div class="sources"><a href="https://netboxlabs.com/docs/netbox/integrations/rest-api/">NetBox, REST API</a> | <a href="https://netbox.readthedocs.io/en/stable/integrations/rest-api/">NetBox REST API</a></div>

---

<!-- _class: content core -->

# The circuit record identifies the intended Lagoon handoff.

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=operations01.bob1.reefnet.test</code></div>
<div class="terminal-label">Inside operations01</div>
<pre><code>AUTH=&quot;Authorization: Bearer $(cat /state/netbox-token)&quot;;
API=http://netbox.bob1.reefnet.test:8080/api;
curl -fsS -H &quot;$AUTH&quot; &quot;$API/circuits/circuits/?cid=BOB1-LAGOON-001&quot; &gt; circuit.json;
jq &#x27;.results[] | {cid, provider: .provider.name, status: .status.label}&#x27; circuit.json;</code></pre>
</div>

NetBox: `BOB1-LAGOON-001` is active.

The router: session to `192.0.2.2` up, `198.51.100.0/24` not exported.

<div class="sources"><a href="https://netboxlabs.com/docs/netbox/integrations/rest-api/">NetBox, REST API</a> | <a href="https://netbox.readthedocs.io/en/stable/integrations/rest-api/">NetBox REST API</a></div>

---

<!-- _class: content core -->

# CLI automation and model-driven APIs expose different interfaces.

| Layer | Mechanism | ReefNet support |
|---|---|---|
| CLI | Netmiko over SSH | SR Linux CLI |
| Model | Native YANG and OpenConfig | `srl_nokia-*` and OpenConfig |
| Protocol | NETCONF, RESTCONF, gNMI | NETCONF 830, gNMI 57400, no RESTCONF |

CLI tools parse the device's text output. Model-driven clients address structured data through the selected protocol.

<div class="sources"><a href="https://ktbyers.github.io/netmiko/">Netmiko documentation</a></div>

---

<!-- _class: content core -->

# Netmiko automates an SSH CLI session.

Illustrative SSH read on SR Linux:

```python
from netmiko import ConnectHandler

with ConnectHandler(**device) as conn:
    output = conn.send_command(
        "show network-instance default protocols bgp neighbor 192.0.2.2 advertised-routes ipv4")
    assert "198.51.100.0/24" in output
```

`device` supplies the SSH target and credentials. This illustrative check searches CLI text for the customer prefix, so its parser must handle the device's actual output.

<div class="sources"><a href="https://ktbyers.github.io/netmiko/">Netmiko documentation</a> | <a href="https://github.com/ktbyers/netmiko">Netmiko documentation</a></div>

---

<!-- _class: content core -->

# YANG defines the structure and types of management data.

![width:1040px](assets/diagrams/yang-tree.svg)

YANG organizes data in a tree. The interface name selects a list entry. Its leaves have types: boolean for enabled, unsigned integer for MTU. The client can reject invalid values locally.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc7950.html">YANG: RFC 7950</a></div>

---

<!-- _class: content core -->

# The BGP group key identifies the policy attachment.

From `srl_nokia-bgp.yang` on edge01, shortened:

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

The key makes the path `group[group-name=lagoon-v4]`. The leafref requires the referenced policy to exist.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc7950.html">RFC 7950, YANG</a></div>

---

<!-- _class: content core -->

# OpenConfig defines vendor-neutral management models.

Six OpenConfig models loaded on edge01:

| Model | Covers |
|---|---|
| `openconfig-interfaces` | Admin and oper state, counters |
| `openconfig-network-instance` | VRFs, BGP, OSPF, static routes |
| `openconfig-routing-policy` | Prefix sets and policies |
| `openconfig-platform` | Chassis, line cards, transceivers |
| `openconfig-lldp` | Neighbor discovery |
| `openconfig-system` | Hostname, AAA, NTP, logging |

<div class="sources"><a href="https://www.openconfig.net/projects/models/">OpenConfig, data models</a> | <a href="https://openconfig.net/projects/models/">OpenConfig models</a></div>

---

<!-- _class: content core -->

# A loaded model may expose less data than the native model.

gNMI reads on edge01:

| Data | Native SR Linux | OpenConfig |
|---|---|---|
| ethernet-1/3 state | `…/oper-state`: `up` | `…/state/oper-status`: `UP` |
| BGP group lagoon-v4 | full configuration | empty |

Native path: `/interface[name=ethernet-1/3]/oper-state`

OpenConfig path: `/interfaces/interface[name=ethernet-1/3]/state/oper-status`

<div class="sources"><a href="https://www.openconfig.net/projects/models/">OpenConfig, data models</a> | <a href="https://openconfig.net/projects/models/">OpenConfig models</a></div>

---

<!-- _class: content core -->

# NETCONF and RESTCONF manage configuration.

| | NETCONF | RESTCONF |
|---|---|---|
| Standard | RFC 6241 (2011) | RFC 8040 (2017) |
| Transport | SSH, port 830 | HTTPS |
| Encoding | XML | JSON or XML |
| Operations | `get-config`, `edit-config`,<br>`lock`, `commit` | `GET`, `POST`, `PUT`, `PATCH`, `DELETE` |
| Datastores | running, optional candidate/startup | Configuration resource, immediate edits |
| ReefNet | enabled | not offered |

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc8040.html">RFC 8040, RESTCONF</a> | <a href="https://www.rfc-editor.org/rfc/rfc6241.html">NETCONF: RFC 6241</a></div>

---

<!-- _class: content core -->

# NETCONF applies the candidate on commit.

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

Lock the candidate, send the edit and check the replies. After commit, unlock it and test the service.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc6241.html">NETCONF: RFC 6241</a></div>


---

<!-- _class: content core -->

# A confirmed commit reverts unless it is confirmed in time.

![width:1040px](assets/diagrams/confirmed-commit-branches.svg)

A supported confirmed commit applies a change with a deadline for confirmation. Verify service before confirming, because absence of confirmation triggers reversion. Test that fallback before relying on it during maintenance.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc6241.html">RFC 6241, NETCONF</a> | <a href="https://www.rfc-editor.org/rfc/rfc6241.html#section-8.4">Confirmed commit: RFC 6241</a></div>

---

<!-- _class: content core -->

# gNMI provides four remote procedure calls.

![width:1040px](assets/diagrams/gnmi-operations.svg)

A remote procedure call (RPC) asks a device to act. ReefNet reads with Get, repairs with Set and collects telemetry with Subscribe. Capabilities lists the supported models.

<div class="sources"><a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">gNMI specification</a></div>

---

<!-- _class: content core -->

# A keyed path identifies one configuration element.

Our repair path on edge01:

```text
/network-instance[name=default]/protocols/bgp/group[group-name=lagoon-v4]/export-policy
```

- `[name=default]` selects one network instance.
- `[group-name=lagoon-v4]` selects one BGP group, by its YANG key.
- `export-policy` is the leaf-list we read or delete.
- The **target** `edge01.bob1.reefnet.test:57400` selects the router.

<div class="sources"><a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">OpenConfig, gNMI specification</a></div>

---

<!-- _class: content core -->

# A gNMI Set transaction targets one device.

| What the client observes | What follows |
|---|---|
| Success | Apply all requested changes |
| Transaction rejected | None of its changes remain applied |
| No reply before the timeout | The change might already be active |

Read back after a timeout. On SR Linux, Set applies immediately: no commit step.

<div class="sources"><a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">OpenConfig, gNMI specification</a> | <a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md#34-set">gNMI Set specification</a></div>

---

<!-- _class: content core -->

# A stale write can overwrite another operator's update.

![width:1040px](assets/diagrams/lost-update-sequence.svg)

Both clients read version 7. B writes version 8. The device rejects A’s write because it requires version 7. Checking the version and writing must be one atomic operation.

<div class="sources"><a href="https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/">AWS Builders Library, safe retries</a></div>

---

<!-- _class: content core -->

# Lock behavior depends on the management interface.

| Interface | Protection | Tested on edge01 |
|---|---|---|
| CLI | `enter candidate exclusive` | Second CLI session refused |
| NETCONF | `lock` → read → `edit-config`<br>→ `commit` → `unlock` | Second lock: `lock-denied` |
| gNMI Set | No standard lock RPC | Set went through while NETCONF held the lock |

Keep one writer per router and read back after every write.

<div class="sources"><a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">OpenConfig, gNMI specification</a> | <a href="https://www.rfc-editor.org/rfc/rfc6241.html">RFC 6241, NETCONF</a></div>

---

<!-- _class: content core -->

# A maintenance procedure defines checks and recovery responsibilities.

![width:1040px](assets/diagrams/maintenance-gates.svg)

A Method of Procedure (MOP) names the steps, checks and recovery owner. Test one router first. Continue only after a service check, with a stop condition and a working rollback path.

<div class="sources"><a href="https://sre.google/workbook/canarying-releases/">Google SRE Workbook, Canarying Releases</a></div>

---

<!-- _class: content core -->

# Verification covers the changed path and working controls.

| Check | Expected |
|---|---|
| Lagoon: `198.51.100.0/24` | Export restored |
| Lagoon: `2001:db8:100::/48` | Still exported |
| Pacific over IPv4 and IPv6 | Both controls still pass |
| Both probes, both families | Service responds |

---

<!-- _class: content core -->

# Can you repair the same fault through gNMI?

Find ReefNet Edge 01 in NetBox. Read its configuration and explain what needs changing.

In WSL:
```bash
make fault-routing;
make task STEP=6;
```
Lab not running? `make operations` starts it with the fault already in place.

**60 minutes:** steps 6–8. Repair through gNMI and verify the service from both probes. Use `make hint` for investigation commands.

[Exercise overview](https://github.com/Stinktopf/network-management-and-monitoring#exercises)

<div class="sources"><a href="https://gnmic.openconfig.net/">gNMIc documentation</a></div>

---

<!-- _class: content core -->

# The API repair deletes the group's export-policy attachment.

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=operations01.bob1.reefnet.test</code></div>
<div class="terminal-label">Inside operations01, after <code>get</code> confirmed <code>BLOCK-CUSTOMER-V4</code></div>
<pre><code>export GNMIC_ADDRESS=edge01.bob1.reefnet.test:57400;
export GNMIC_USERNAME=admin GNMIC_PASSWORD=&#x27;NokiaSrl1!&#x27;;
export GNMIC_SKIP_VERIFY=true GNMIC_ENCODING=json_ietf GNMIC_TIMEOUT=10s;
GROUP=&#x27;/network-instance[name=default]/protocols/bgp/group[group-name=lagoon-v4]&#x27;;
gnmic set --delete &quot;$GROUP/export-policy&quot;;</code></pre>
</div>

Read back the group. Check Lagoon’s route and HTTP from both probes.

<div class="sources"><a href="https://gnmic.openconfig.net/cmd/set/">gNMIc Set documentation</a></div>

---

<!-- _class: content core -->

# A staged rollout limits the reach of a failed change.

![width:1000px](assets/diagrams/fleet-progress.svg)

Check live state. Change one representative router (the **canary**) and verify service before expanding the rollout. Set a stop time and keep rollback reachable if a later device fails.

<div class="sources"><a href="https://sre.google/workbook/canarying-releases/">Google SRE Workbook, Canarying Releases</a></div>

---

<!-- _class: content core -->

# A telemetry collector needs read access. A change service also needs scoped writes.

| Identity | Read | Write |
|---|---|---|
| Collector | Required state | No |
| Change service | Prechecks + verification | Approved scope |
| Reviewer | Evidence | No |

In the lab, `gnmic` logs in as `admin`, with full write access. A collector should not.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc8341.html">RFC 8341, access control</a></div>

---

<!-- _class: content core -->

# An idempotent operation leaves the same state when repeated.

**Idempotence**, for a fixed operation F and state s:

$$F(F(s))=F(s)$$

Deleting the `lagoon-v4` export-policy twice leaves the same state: no override.

<div class="sources"><a href="https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/">AWS Builders Library, safe retries</a></div>

---

<!-- _class: content core -->

# Which router needs a fresh read before retrying the change?

![width:1040px](assets/diagrams/fleet-timeout.svg)

For each router, distinguish a confirmed result from a missing reply. What could go wrong if you retried the whole batch?

<div class="sources"><a href="https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/">AWS Builders Library, safe retries</a></div>

---

<!-- _class: content research -->

# Read router r3 before deciding whether to retry.

| Router | Next action |
|---|---|
| r1, r2 | Keep their verified configuration. |
| r3 | Read back the write and check the service. Retry only a missing change. |
| r4, r5 | Pause the rollout until r3 is verified. |

A timeout leaves two possibilities: the write failed, or its reply never arrived.

<div class="sources"><a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">gNMI specification, Set transactions</a>. Worked fleet example.</div>

---

<!-- _class: content core -->

# A baseline and a backup describe different restoration targets.

“Restore last Tuesday” is not a precise instruction.

| Golden configuration | Backup |
|---|---|
| Approved baseline | Captured device state |

Keep identity, time, version and checksum outside the device.

<div class="sources"><a href="https://opengitops.dev/">OpenGitOps principles</a></div>

---

<!-- _class: content core -->

# An audit trail connects the actor, change and verification.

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

Record the change ID, actor, target and before/after state. The verification result lets the next operator see what actually worked.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc8341.html">RFC 8341, access control</a></div>

---

<!-- _class: content core -->

# GitOps reconciles approved configuration with observed state.

![width:1040px](assets/diagrams/git-reconcile.svg)

An imperative script sends an edit once. A GitOps reconciler keeps comparing the router with the version in Git, so it can undo a manual edit. A probe checks the effect on service.

<div class="sources"><a href="https://opengitops.dev/">OpenGitOps principles</a></div>

---

<!-- _class: content core -->

# Facebook lost DNS reachability when its backbone failed.

**Facebook, 4 October 2021**

![height:230px](assets/diagrams/facebook-dns-dependencies.svg)

A faulty audit check let a command disconnect the backbone. DNS sites withdrew their routes. With remote access lost, engineers went onsite, restored connectivity and brought services back gradually.

<div class="sources"><a href="https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/">Meta outage report (2021)</a> | <a href="https://www.rfc-editor.org/rfc/rfc1958.html#section-3.11">RFC 1958 §3.11</a> | <a href="https://blog.cloudflare.com/october-2021-facebook-outage/">Observed impact</a></div>

---

<!-- _class: content core -->

# Recovery access must survive a production-network failure.

![width:950px](assets/diagrams/oob-console-path.svg)

**In-band management** uses the production network. **Out-of-band management** provides separate device or console access. Check shared power, fiber, DNS and authentication dependencies. Test login and repair while the production path is unavailable.

<div class="sources"><a href="https://sre.google/sre-book/managing-incidents/">Google SRE, Managing Incidents</a></div>

---

<!-- _class: content core -->

# Which login fallback survives the failed backbone?

![width:1040px](assets/diagrams/console-dependencies.svg)

You can reach the console, but the central authentication server is across the failed backbone. How can the on-call engineer log in?

<div class="sources"><a href="https://sre.google/sre-book/managing-incidents/">Google SRE, Managing Incidents</a></div>

---

<!-- _class: content core -->

# Emergency access must work without the failed dependencies.

| Dependency | Prepare |
|---|---|
| Transit | Circuit and provider contact |
| Console | Server, port and serial settings |
| Login | Tested emergency credentials |
| DNS / secrets | Reachable during the outage |
| Power | Backup along the recovery path |

Test the local emergency account while central authentication is unavailable. It must allow the engineer to log in and make the repair.

<div class="sources"><a href="https://sre.google/sre-book/managing-incidents/">Google SRE, Managing Incidents</a></div>

---

<!-- _class: content core -->

# An escalation matrix identifies whom to contact and when.


| Level | Who | Escalate when |
|---|---|---|
| 1 | NOC on shift | Alert or customer report |
| 2 | Network engineer on call | No diagnosis after 15 minutes |
| 3 | Vendor support | Suspected software or hardware fault |
| Provider | Lagoon Transit NOC | Fault on circuit `BOB1-LAGOON-001` |
| Management | Duty manager | SLA breach likely |

<div class="sources"><a href="https://sre.google/sre-book/managing-incidents/">Google SRE, Managing Incidents</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content core -->

# Remote hands need an exact scope and return report.

If remote recovery is blocked, onsite staff become your eyes and hands.

```text
Location:   BOB1, rack BOB1-R01
Equipment:  edge01.bob1.reefnet.test, ethernet-1/3
Task:       verify label and photograph LEDs
Scope:      inspect only, no disconnect
Return:     timestamp, photos, label mismatch
```

For vendor escalation, add version, symptoms and logs.

<div class="sources"><a href="https://sre.google/sre-book/managing-incidents/">Google SRE, Managing Incidents</a> | <a href="https://docs.equinix.com/smart-hands/">Equinix Smart Hands</a></div>

---

<!-- _class: content core -->

# One maintenance job removed redundant paths.

**Google Cloud, 1 September 2026, us-central1**

![height:200px](assets/diagrams/shared-maintenance.svg)

Incompatible optics and missing per-router checks took all affected paths offline within 13 minutes. Parts of us-central1-b and us-central1-f lost connectivity. Crews diverted traffic, restored the optics and checked each link.

<div class="sources"><a href="https://status.cloud.google.com/incidents/J5ia5t9p3g9Q5Wi7r8Ev">Google Cloud report (Sep 2026)</a></div>

---

<!-- _class: content core -->

# Cable failures can alter delay below the IP layer.

**Baltic Sea cable cuts, 17–18 November 2024**

![height:200px](assets/diagrams/hidden-underlay.svg)

Of 2,141 Germany–Finland probe pairs, 21.5% kept the same IP path. Within that subset, 5.2% slowed by at least 3 ms. Loss did not increase. A change below IP could explain the delay.

<div class="sources"><a href="https://labs.ripe.net/author/emileaben/a-deep-dive-into-the-baltic-sea-cable-cuts/">RIPE Labs: Baltic Sea (2024)</a></div>

---

<!-- _class: day core -->
<!-- footer: "AI5049, Hochschule Fulda | Wed 14 Oct | Day 3: Monitoring and observability" -->

## <span>Day 3</span> <span>Wed 14 Oct</span>

# Monitoring <span class="nowrap">and observability</span>

<img class="day-art" src="assets/course-cover.svg" alt="">

---

<!-- _class: content core -->

# How do we detect a loss of service from one network?

Start with what a user would notice: does the customer page load before the request times out?

1. Compare HTTP from Lagoon and Pacific over IPv4 and IPv6.
2. Read routing state and interface discards on the affected path.
3. Use a sample alert rule to estimate how long a failure must last to be detected.

Lab values come from ReefNet unless marked otherwise.

---

<!-- _class: content core -->

# Monitoring frameworks help select the signals to collect.

| Framework | Apply to | Signals |
|---|---|---|
| Four golden signals | User-facing service | Latency, traffic, errors, saturation |
| USE | Each link, CPU or queue | Utilization, saturation, errors |
| RED | Service as seen by callers | Rate, errors, duration |

In ReefNet, use USE to examine a busy link and RED to check whether the customer’s DNS and HTTP requests succeed.

<div class="sources"><a href="https://sre.google/sre-book/monitoring-distributed-systems/">SRE book: monitoring</a> | <a href="https://grafana.com/blog/2018/08/02/the-red-method-how-to-instrument-your-services/">RED method</a> | <a href="https://www.brendangregg.com/usemethod.html">USE method</a></div>

---

<!-- _class: content core -->

# Which measurement answers the operator’s question?

| Signal | Question | Example source or tool |
|---|---|---|
| Metric | How much or how fast? | SNMP, gNMI |
| Event / log | What changed? | Syslog, SNMP trap |
| Flow record or packet sample | Which traffic? | NetFlow, IPFIX, sFlow |
| Packet capture | What was on the wire? | Port mirror, tcpdump |
| Active probe | Does this exchange work? | ICMP, TCP, HTTP, DNS |

An active probe sends test traffic. Passive measurement observes existing traffic. A quiet link may yield no HTTP samples until someone sends a request.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc7799.html">RFC 7799, active and passive measurement</a> | <a href="https://sre.google/sre-book/monitoring-distributed-systems/">Google SRE, Monitoring Distributed Systems</a></div>

---

<!-- _class: content core -->

# Monitoring requirements must be measurable.


Ocean Research's service, seen from Lagoon:

| Requirement | Reason |
|---|---|
| Detect outages of **5 s** or longer | Short link and BGP faults hurt the customer |
| At most **20 HTTP requests/s** | The probe must not become the load |
| Stale data **unknown within 10 s** | A silent collector must not look healthy |

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content core -->

# Delay measurements depend on their endpoints and reply paths.

![width:1000px](assets/diagrams/traceroute-rtt.svg)

Round-trip time (RTT) includes both paths and endpoint processing. Traceroute replies can take different paths or priorities. A slow reply from one router alone says little about forwarding delay.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc2681.html">RFC 2681, round-trip delay</a> | <a href="https://paris-traceroute.net/">Paris Traceroute paper</a></div>

---

<!-- _class: content core -->

# What does a green probe actually prove?

| Check | What a success tells us |
|---|---|
| ICMP echo | The addressed host replied to a ping. |
| TCP connect | A listener completed the handshake. |
| DNS query | Ocean Research’s DNS server returned the expected address. |
| HTTP request | Ocean Research’s web server returned a 2xx response. |
| Traceroute | The responding hops reveal part of the path. |

ReefNet checks ICMP, DNS and HTTP. HTTP uses a fixed IP and can pass when DNS fails. TCP connect and traceroute are separate tools.

<div class="sources"><a href="https://sre.google/sre-book/monitoring-distributed-systems/">Google SRE, Monitoring Distributed Systems</a></div>

---

<!-- _class: content core -->

# A probe definition fixes the meaning of success.

```text
source:          probe01.bob1.lagoontransit.test
target:          198.51.100.10
address family:  IPv4
protocol:        ICMP echo
reply wait:      1 s
success:         ping receives an echo reply
```

---

<!-- _class: content core -->

# Probe frequency and timeouts determine the measurement budget.

**2 sources × 2 IP families × 3 probe types = 12 checks per round**

Each probe runs six checks in parallel, then waits one second after the last reply.

| What happens in a round? | Effect |
|---|---|
| Replies arrive quickly | About four HTTP requests/s across both probes |
| One check times out after 1 s | That probe’s round takes about 2 s plus overhead |

Use timestamps to check the 10 s freshness limit.

---

<!-- _class: content core -->

# SNMP separates polling from event notifications.

| Direction | Messages | Port |
|---|---|---|
| Manager to agent | Get, GetNext, GetBulk, Set | UDP 161 |
| Agent to manager | Trap, Inform | UDP 162 |

In the Simple Network Management Protocol (SNMP), GetBulk reads several objects at once. Traps have no acknowledgment. Informs support acknowledgment and retries. SNMPv2c sends a clear-text community string. SNMPv3 supports authentication and encryption.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc3411.html">SNMP: RFC 3411</a> | <a href="https://www.rfc-editor.org/rfc/rfc3416.html">Operations: RFC 3416</a> | <a href="https://www.youtube.com/watch?v=nndJXD1mYoM">Teltonika: SNMP agents and managers</a></div>

---

<!-- _class: content core -->

# An OID identifies a value in a management information base.

A **Management Information Base (MIB)** defines managed objects. Each has a numeric **object identifier (OID)**. `1.3.6.1.2.1` = iso.org.dod.internet.mgmt.mib-2

| IF-MIB object | OID | Value |
|---|---|---|
| `ifName` | `1.3.6.1.2.1.31.1.1.1.1` | `ethernet-1/3` |
| `ifOperStatus` | `1.3.6.1.2.1.2.2.1.8` | `up(1)`, `down(2)` |
| `ifInOctets` | `1.3.6.1.2.1.2.2.1.10` | Counter32: wraps after 3.4 s at 10 Gbit/s |
| `ifHCInOctets` | `1.3.6.1.2.1.31.1.1.1.6` | Counter64 |

The last number selects the row: `ifHCInOctets.3` is the interface with `ifIndex` 3.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc2863.html">IF-MIB: RFC 2863</a></div>

---

<!-- _class: content core -->

# GetNext discovers interface names one at a time.

**GetNext** returns the next accessible object identifier (OID). Repeat the request to discover the interface names.

| Request | Response in this example |
|---|---|
| GetNext `ifName` | `ifName.1` = `ethernet-1/1` |
| GetNext `ifName.1` | `ifName.2` = `ethernet-1/2` |
| GetNext `ifName.2` | `ifName.3` = `ethernet-1/3` |
| GetNext `ifName.3` | `ifInMulticastPkts.1`, outside `ifName` |

Stop when the response leaves the `ifName` column.

<div class="sources">Sources: <a href="https://www.rfc-editor.org/rfc/rfc3416.html#section-4.2.2">RFC 3416, §§4.2.2–4.2.3</a>, <a href="https://www.rfc-editor.org/rfc/rfc2863.html">RFC 2863, IF-MIB</a>. Illustrative interface table.</div>

---

<!-- _class: content core -->

# How does your selected management system observe a network?

Small groups, one system each:

**OpenNMS, Zabbix, LibreNMS, Icinga, Checkmk, PRTG, Nagios Core**

Choose one interface. From the product documentation, trace how its state reaches a graph and how a failure would trigger an alert. Identify one outage the system could miss.

**20 minutes** to research, then **3 minutes** to present.

---

<!-- _class: content research -->

# A management-system comparison follows the collection path.

| LibreNMS feature | What to explain |
|---|---|
| Device discovery and SNMP polling | How the system identifies devices and retrieves counters |
| Graphs and alert rules | How observations become a view or notification |
| Credentials and network access | What must work for collection to succeed |
| Missed short failure | Why the polling interval limits what can be observed |

Trace one interface from device to graph and alert. Mark which features you tested and which the documentation describes.

<div class="sources"><a href="https://docs.librenms.org/">LibreNMS documentation</a>, <a href="https://www.rfc-editor.org/rfc/rfc3416.html">RFC 3416, SNMP operations</a>.</div>

---

<!-- _class: content core -->

# Syslog encodes event identity and severity.


RFC 5424 format, illustrated by a shortened link-fault event:

```text
<180>1 2026-10-14T10:02:11Z edge01 sr_ospf_mgr - - - … moved to state DOWN
```

| | From 180 | Meaning |
|---|---|---|
| Facility | Integer part of 180 / 8: **22** | local6, application facility |
| Severity | Remainder **4** | warning |

Severities: 0 emerg, 1 alert, 2 crit, 3 err, **4 warning**, 5 notice, 6 info, 7 debug

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc5424.html">Syslog: RFC 5424</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content core -->

# Router logs describe different kinds of events.

| Type | Example |
|---|---|
| System | Process restart, hardware alarm |
| Configuration | Commit by user `admin` |
| Security / AAA | Login, failed authentication |
| Protocol | BGP or OSPF neighbor down |
| Debug | Packet-level detail, off by default |

BOB1: SR Linux → **UDP** 1514 → Alloy → Loki → Grafana. If the datagram is lost on the way to Alloy, that event never reaches Loki through this pipeline.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc5426.html">RFC 5426, Syslog over UDP</a> | <a href="https://www.rfc-editor.org/rfc/rfc5424.html">RFC 5424, Syslog</a></div>

---

<!-- _class: content core -->

# IPFIX templates tell the collector how to read a flow record.

| Record field | What the collector learns |
|---|---|
| Flow key | Addresses, ports and protocol identify the conversation |
| Counters | Packet and byte volumes |
| Time | First and last packet timestamps |
| Context | Ingress interface and AS numbers |

IP Flow Information Export (IPFIX) sends a template describing the fields. An inactive timeout closes an idle flow. An active timeout reports an ongoing flow. Both delay reporting. BOB1 has no IPFIX exporter.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc7011.html">IPFIX: RFC 7011</a></div>

---

<!-- _class: content core -->

# What does a flow collector receive?

| Protocol | Record format | Collection |
|---|---|---|
| NetFlow v5 (Cisco) | Fixed fields, IPv4 only | Flow cache |
| NetFlow v9 (Cisco, RFC 3954) | Templates, IPv6 and MPLS | Flow cache |
| IPFIX (IETF, RFC 7011) | Templates based on v9 | Exporter defines records |
| sFlow (InMon, RFC 3176) | Packet samples and counters | No per-flow cache |

IPFIX can summarize a whole flow. sFlow exports sampled packet headers and periodic counters.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc3176.html">sFlow: RFC 3176</a> | <a href="https://www.rfc-editor.org/rfc/rfc7011.html">IPFIX: RFC 7011</a> | <a href="https://www.rfc-editor.org/rfc/rfc3954.html">NetFlow v9: RFC 3954</a></div>


---

<!-- _class: content core -->

# How precisely can sFlow estimate packet counts?


sFlow samples one packet in N on average. For approximately Poisson counts, the relative 95% margin is about 196 / √c %.

| Observed samples, c | Approximate 95% relative margin |
|---:|---:|
| 100 | ±19.6% |
| 1,000 | ±6.2% |
| 10,000 | ±2.0% |

This margin applies to packet counts. Byte volumes and delays need their own estimates.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc3176.html">RFC 3176, sFlow</a> | <a href="https://www.rfc-editor.org/rfc/rfc3176">RFC 3176: random packet sampling</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content core -->

# SNMP and gNMI use different models and delivery mechanisms.

| | SNMP | gNMI |
|---|---|---|
| Data model | MIB, numeric OIDs | YANG, named paths |
| Interface key | `ifIndex`, may change on reload | Interface name |
| Delivery | Polling and notifications | Get and Subscribe |
| Events | Trap, Inform | ON_CHANGE subscription |
| Origin | IETF, 1988 | OpenConfig, led by Google |
| BOB1 | Not provisioned | gNMIc, every 1–2 s |

SNMP polling and streaming telemetry can coexist.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc3416.html">RFC 3416, SNMP operations</a> | <a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">gNMI specification</a></div>

---

<!-- _class: content core -->

# A new telemetry snapshot cannot recover missed history.

![width:1000px](assets/diagrams/gnmi-reconnect-gap.svg)

Each update names the target, path, time and change. Reconnection restores current state. Events during the gap may be lost. ReefNet samples interfaces every second and BGP/OSPF every two seconds.

<div class="sources"><a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">OpenConfig, gNMI specification</a></div>

---

<!-- _class: content core -->

# Subscription modes control when updates are sent.

![width:1040px](assets/diagrams/gnmi-subscription-modes.svg)

To measure a traffic rate, use STREAM with SAMPLE and read the byte counter periodically. To catch a link flap, use ON_CHANGE if the router supports it.

<div class="sources"><a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">OpenConfig, gNMI specification</a> | <a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md#35-subscribing-to-telemetry-updates">gNMI Subscribe specification</a></div>

---

<!-- _class: content core -->

# A gNMI subscription delivers periodic counter observations.

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=operations01.bob1.reefnet.test</code></div>
<div class="terminal-label">Inside operations01</div>
<pre><code>export GNMIC_ADDRESS=edge01.bob1.reefnet.test:57400;
export GNMIC_USERNAME=admin GNMIC_PASSWORD=&#x27;NokiaSrl1!&#x27;;
export GNMIC_SKIP_VERIFY=true GNMIC_ENCODING=json_ietf GNMIC_TIMEOUT=10s;
IF=&#x27;/interface[name=ethernet-1/3]/statistics&#x27;;
gnmic subscribe --path &quot;$IF&quot; --stream-mode sample --sample-interval 5s;</code></pre>
</div>

**Ctrl+C** stops the subscription.

<div class="sources"><a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">OpenConfig, gNMI specification</a> | <a href="https://gnmic.openconfig.net/user_guide/subscriptions/">gNMIc subscriptions</a></div>

---

<!-- _class: content core -->

# Zero, missing and deleted data require different interpretations.

![width:1040px](assets/diagrams/zero-missing-deleted.svg)

Zero is a reading. A missing sample leaves the state unknown. A deletion removes the object. Substituting zero would make a failed collector look like an idle port.

<div class="sources"><a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">OpenConfig, gNMI specification</a></div>

---

<!-- _class: content core -->

# ReefNet collects metrics and logs through separate paths.

![width:1000px](assets/diagrams/reefnet-telemetry.svg)

Prometheus collects and stores metrics, while Loki stores logs and Grafana displays both. Prometheus began at SoundCloud in 2012. Use PromQL at `http://localhost:9090` to inspect the data behind a panel.

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a> | <a href="https://prometheus.io/docs/introduction/overview/">Prometheus overview</a></div>

---

<!-- _class: content core -->

# A Prometheus sample has a name, labels and a value.

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=probe01.bob1.lagoontransit.test</code></div>
<div class="terminal-label">Inside probe01</div>
<pre><code>curl -s localhost:9100/metrics | grep -e TYPE -e icmp;</code></pre>
</div>

```text
# TYPE reefnet_probe_success gauge
reefnet_probe_success{source="probe01…",probe="icmp",af="ipv4",…} 1
```

Read the line as a statement: the IPv4 ICMP check from this probe succeeded (1). The labels identify the check. Prometheus adds the scrape time.

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a> | <a href="https://prometheus.io/docs/instrumenting/exposition_formats/">Prometheus: exposition format</a></div>

---

<!-- _class: content core -->

# Measurement and scrape timestamps differ.

![height:180px](assets/diagrams/telemetry-timestamps.svg)

A fresh scrape can return an old observation. The ReefNet probe exporter timestamps the start of each check round. This query gives the age of that round in seconds:

```promql
time() - reefnet_probe_last_run_timestamp_seconds
```

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a></div>

---

<!-- _class: content core -->

# A time series follows one metric and label set.

![height:175px](assets/diagrams/time-series-samples.svg)

```promql
reefnet_interface_in_bps{source="edge01.bob1.reefnet.test",
                       interface_name="ethernet-1/3"} / 1e6
```

This selects incoming traffic on Edge 01’s Lagoon interface and converts bit/s to Mbit/s.

<div class="synthetic-label">Synthetic example.</div>

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a></div>

---

<!-- _class: content core -->

# Counters accumulate events while gauges describe current values.

![width:1040px](assets/diagrams/counter-gauge.svg)

A counter accumulates events or bytes and may reset. A gauge reports a value that can rise or fall, such as DNS-check duration. Use counter differences for rates and interpret gauge values at their observation times.

<div class="sources"><a href="https://prometheus.io/docs/prometheus/latest/querying/functions/#rate">Prometheus, rate()</a> | <a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a></div>

---

<!-- _class: content core -->

# A new label value can create a new time series.

`count(reefnet_probe_success)` returns **12**: 2 sources × 2 families × 3 probe types. Success, duration and timestamp metrics together produce **36 series**.

```text
source="probe01.bob1.lagoontransit.test"
probe="icmp"
af="ipv4"
target="data.oceanresearch.test"
request_id="a-new-value-for-every-run"
```

What happens to cardinality if we add this `request_id` label? Where should the identifier go instead?

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a> | <a href="https://prometheus.io/docs/practices/naming/#labels">Prometheus: metric labels</a></div>

---

<!-- _class: content core -->

# Request identifiers belong in logs or traces.

Every new request ID creates a new time series.

Use labels with a limited set of values, such as probe, source and IP version. Put individual request IDs in logs or traces.



<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a> | <a href="https://prometheus.io/docs/practices/naming/">Prometheus: label cardinality</a></div>

---

<!-- _class: content core -->

# The operational question determines which dashboard to use.

| Question | BOB1 dashboard |
|---|---|
| Network status and topology | Network Overview |
| Reachability and response time | Service Health |
| Sessions, routes and updates | BGP |
| Core adjacencies and SPF activity | OSPF |
| Port state, discards and device events | Devices & Interfaces |
| Rates and utilization | Traffic & Capacity |
| Collection and freshness | Telemetry Health |

---

<!-- _class: content core -->

# Counter differences estimate an average traffic rate.

Use `in-octets` on `edge01.bob1.reefnet.test`, interface `ethernet-1/3`.

$$rate = \frac{8(C_2-C_1)}{t_2-t_1}$$

<span class="math-phrase">$C_1, C_2$:</span> byte counter at the times $t_1, t_2$ in seconds. The 8 turns bytes into bits.

BOB1: `reefnet_interface_in_bps = rate(reefnet_interface_in_octets_total[10s]) * 8`

<div class="sources"><a href="https://prometheus.io/docs/prometheus/latest/querying/functions/#rate">Prometheus, rate()</a> | <a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a></div>

---

<!-- _class: content core -->

# Counter resets invalidate a simple difference.


`in-octets` on `edge01.bob1.reefnet.test`, interface `ethernet-1/3`:

| Time | Byte counter | Rate since the previous sample |
|---|---:|---|
| 10:00:00 | 1,000,000 | |
| 10:00:10 | 32,250,000 | 8 × 31,250,000 / 10 s = **25 Mbit/s** |
| 10:00:20 | 20,000 | Reset: the simple difference is invalid |
| 10:00:32 | 37,520,000 | 8 × 37,500,000 / 12 s = **25 Mbit/s** |

25 Mbit/s uses **50%** of the Lagoon handoff. Prometheus `rate()` adjusts for counter resets.

<div class="sources"><a href="https://prometheus.io/docs/prometheus/latest/querying/functions/#rate">Prometheus, rate()</a> | <a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content core -->

# Does the mean DNS delay explain the longest waits?

![width:1040px](assets/diagrams/dns-check-latencies.svg)

Of these 100 synthetic checks, five took 500 ms. Which part of the distribution does the **44 ms mean** describe?

---

<!-- _class: content core -->

# This mean hides a small group of long waits.

The synthetic sample has 95 checks at 20 ms and five at 500 ms:

$$\frac{95\times20+5\times500}{100}=44\ \mathrm{ms}$$

| View | What it shows |
|---|---|
| Median | The middle observation is 20 ms |
| p95 | With nearest rank, the 95th ordered check is still 20 ms |
| Histogram | Two groups, including the five long waits |

ReefNet's `quantile_over_time()` summarizes scraped gauge values, so repeated scrapes of one result can overweight slow probe rounds.

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a> | <a href="https://prometheus.io/docs/prometheus/latest/querying/functions/#aggregation_over_time">Prometheus: range aggregations</a></div>

---

<!-- _class: content core -->

# A short outage can fall between successive samples.

![width:1000px](assets/diagrams/sampling-phase.svg)

A 4 s outage fits between 10 s samples. Shift the outage across the diagram: only a check inside it fails. Shorter sampling gaps improve detection.

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a></div>

---

<!-- _class: content core -->

# A long averaging window can hide a short overload.


![width:1040px](assets/diagrams/capacity-hidden-demand.svg)

A burst and a steady stream can transfer equal bytes between readings. Their average rates match. Only the burst may fill the queue faster than the link drains it.

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a> | <a href="https://www.cisco.com/c/en/us/support/docs/switches/catalyst-9600-series-switches/220491-understand-output-drops-on-high-speed-in.html">Cisco: bursts and output drops</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content core -->

# Why is the overall p95 only 20 ms?

| DNS probe | Checks | At 20 ms | At 500 ms | p95 |
|---|---:|---:|---:|---:|
| Lagoon | 100 | 94 | 6 | 500 ms |
| Pacific | 100 | 100 | 0 | 20 ms |
| Both probes | 200 | 194 | 6 | **20 ms** |

194 of 200 checks finish in 20 ms. That already covers 97%. Averaging the two p95 values would give 260 ms.

In Prometheus, add the counts from histograms with matching buckets, then estimate p95 from the combined histogram.

<div class="sources"><a href="https://prometheus.io/docs/practices/histograms/">Prometheus, histograms and quantiles</a> | <a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content core -->

# Are all collectors reporting fresh data?

| Component | ReefNet check |
|---|---|
| Scrape targets | 8 expected: gNMIc, 2 probes and 5 queue exporters |
| Probe observations | Telemetry Health: oldest probe sample |
| Router sources | Telemetry Health: 5 expected sources |
| Capacity queues | Telemetry Health: queue collection |

```promql
up{job=~"gnmic|reefnet-service-probes|reefnet-qdisc"}
```

A target can answer a scrape while its last probe result grows stale.

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a> | <a href="https://sre.google/sre-book/monitoring-distributed-systems/">Google SRE, Monitoring Distributed Systems</a></div>

---

<!-- _class: content core -->

# What happens when telemetry arrives too fast?

With **backpressure**, the receiver slows the sender. Other systems buffer, merge or drop updates.

| Choice | Effect | BOB1 example |
|---|---|---|
| Block | Sender slows down | gNMI: HTTP/2 flow control |
| Coalesce | Only the newest value per path | gNMI: counted in `duplicates` |
| Buffer | Delay and memory grow | Alloy retries toward Loki |
| Drop | Data is lost | Syslog over UDP |

**Little’s law:** mean backlog = throughput × mean wait in a stable system. At 100,000 samples/s, a 30 s wait puts **3 million** samples in the queue.

<div class="synthetic-label">Synthetic example.</div>

<div class="sources"><a href="https://doi.org/10.1287/opre.9.3.383">Little's law (1961)</a> | <a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">gNMI specification</a></div>


---

<!-- _class: content core -->

# Admin state expresses intent and oper state reports behavior.
`make fault-link` disables `ethernet-1/4` on ReefNet Edge 01:

```text
/interface[name=ethernet-1/4]/admin-state   "disable"
/interface[name=ethernet-1/4]/oper-state    "down"
```

Here the interface is down by request. If admin state were enabled and oper state still down, the link would need investigation.

---

<!-- _class: content core -->

# What limits throughput on the Lagoon link?

![width:1000px](assets/diagrams/capacity-bottleneck.svg)

At 60 Mbit/s, one sixth of the load exceeds the 50 Mbit/s link capacity before overhead. Once the queue fills, packets drop.

At 75 Mbit/s, 1,200-byte datagrams arrive at about 7,800/s. The link reaches capacity before the 10,000 packets/s limit.

---

<!-- _class: content core -->

# How much traffic reaches Ocean Research?

At what load does the **50 Mbit/s** Lagoon handoff start losing packets? Start in WSL:
```bash
cd ~/network-management-and-monitoring && git pull;
make monitoring;
make task;
```

**75 minutes:** compare load, received traffic and new discards. Then try link and routing faults and a short burst.

[Exercise overview](https://github.com/Stinktopf/network-management-and-monitoring#exercises)

---

<!-- _class: content core -->

# Where are packets being lost?

<div class="terminal">
<div class="terminal-entry"><strong>WSL</strong><code>make enter NODE=edge01.bob1.lagoontransit.test</code></div>
<div class="terminal-label">Router CLI: physical interface counters</div>
<pre><code>info from state interface ethernet-1/1 statistics</code></pre>
</div>

<div class="terminal">
<div class="terminal-entry"><strong>WSL after quit</strong><code>make enter NODE=service01.bob1.oceanresearch.test</code></div>
<div class="terminal-label">Inside the receiver: Mbit/s and loss</div>
<pre><code>tail -n 15 /tmp/iperf-server.log;</code></pre>
</div>

Compare new discards with receiver loss. Reduce the load in WSL with `make traffic-10mbit;` and check both again.

---

<!-- _class: content core -->

# An unusual measurement and a service failure are different events.

| Detector | What makes it fire? |
|---|---|
| Fixed threshold | A value crosses a service or capacity limit |
| Statistical control chart | A running estimate moves outside limits derived from normal variation |
| Learned anomaly score | A combination of features is unusual relative to training observations |

A scheduled backup can look unusual while HTTP stays healthy. A failed HTTP probe can reveal an outage on an otherwise quiet link. BGP events and discards help explain the page.

<div class="sources"><a href="https://sre.google/sre-book/monitoring-distributed-systems/">SRE book: monitoring</a> | <a href="https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc324.htm">NIST, EWMA control charts</a> | <a href="https://scikit-learn.org/stable/modules/outlier_detection.html">Novelty and outlier detection</a></div>

---

<!-- _class: content core -->

# Alert routing turns related signals into an actionable notification.

![width:1000px](assets/diagrams/alert-path.svg)

**Grouping** combines related alerts. **Inhibition** suppresses alerts explained by another alert. A **silence** mutes a planned event. ReefNet has no Alertmanager to send notifications.

<div class="sources"><a href="https://prometheus.io/docs/alerting/latest/overview/">Prometheus, Alertmanager</a> | <a href="https://prometheus.io/docs/alerting/latest/alertmanager/">Alertmanager</a></div>

---

<!-- _class: content core -->

# A sustained-failure rule may miss a short outage requirement.

Example rule for the BOB1 metric, checked with `promtool`:

```yaml
- alert: LagoonIPv4ProbeFailed
  expr: |
    reefnet_probe_success{
      source="probe01.bob1.lagoontransit.test",
      probe="icmp", af="ipv4"
    } == 0
  for: 30s
```

This rule tests ICMP. A five-second loss of ping replies can clear before it fires. To monitor the web service, select the HTTP probe.

<div class="sources"><a href="https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/">Prometheus: alerting rules</a></div>

---

<!-- _class: content core -->

# Detection latency accumulates across collection and evaluation.

| Stage | Timing budget |
|---|---:|
| Probe round with a 1 s timeout | 2 s |
| Scrape interval | 1 s |
| Rule evaluation interval | 1 s |
| `for:` duration | 0 s |
| **Until the alert fires** | **about 4 s** |

With `for: 30s`, firing takes about 34 s plus stalls. Notification adds routing and delivery delay, so this is not a hard bound.

<div class="synthetic-label">Synthetic example.</div>

<div class="sources"><a href="https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/">Prometheus: alerting rules</a></div>

---

<!-- _class: content core -->

# Stale and missing observations need their own alerts.

```promql
time() - reefnet_probe_last_run_timestamp_seconds > 10
```
This query flags ages above 10 s. Grafana treats an age of exactly 10 s as UNKNOWN too. Check missing series and failed exporter scrapes separately:
```promql
(count(reefnet_probe_success) or vector(0)) < 12
```

```promql
up{job="reefnet-service-probes"} == 0
```

<div class="sources"><a href="https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/">Prometheus, alerting rules</a> | <a href="https://prometheus.io/docs/prometheus/latest/querying/basics/#staleness">Prometheus: staleness</a></div>

---

<!-- _class: content core -->

# An SLO turns a service measure into a failure budget.

A **service level indicator (SLI)** measures service. A **service level objective (SLO)** sets its target and time window.

$$SLI=\frac{\text{successful eligible requests}}{\text{all eligible requests}}$$

For 10,000 completed Lagoon IPv4 checks at a synthetic 99.9% SLO:

$$10000(1-0.999)=10\text{ allowed failures}$$

Six failures leave four. Report missing checks separately. ReefNet’s `avg_over_time(reefnet_probe_success[1h])` averages scraped probe results.

<div class="sources"><a href="https://sre.google/sre-book/service-level-objectives/">Google SRE, Service Level Objectives</a> | <a href="https://sre.google/workbook/implementing-slos/">Google SRE: implementing SLOs</a></div>

---

<!-- _class: content core -->

# An SLA attaches consequences to a service commitment.

**Service Level Agreement (SLA):** promise to a customer, with consequences. An internal SLO can leave margin before the contractual threshold.

| | Ocean Research, illustrative |
|---|---|
| Service | `data.oceanresearch.test` over IPv4 and IPv6 |
| Measured by | ReefNet probes from Lagoon and Pacific |
| Availability | 99.9% of eligible time: about 43 minutes of downtime in 30 days without exclusions |
| Exclusions | Announced maintenance windows |
| Breach | Service credit |

<div class="sources"><a href="https://sre.google/sre-book/service-level-objectives/">Google SRE, Service Level Objectives</a></div>

---

<!-- _class: content core -->

# Burn rate measures how quickly failures consume the budget.


**Burn rate = observed failure fraction / allowed failure fraction.** For a 99.9% SLO over 30 days, the allowed fraction is 0.1%.

| Sustained window | Burn rate | Budget used | Example action |
|---|---:|---:|---|
| 1 hour | 14.4 | 2% | Page |
| 6 hours | 6 | 5% | Page |
| 3 days | 1 | 10% | Ticket |

This assumes steady request volume. Confirm continued burning over a shorter window.

<div class="sources"><a href="https://sre.google/workbook/alerting-on-slos/">SRE workbook: alerting on SLOs</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content core -->

# Detection and recovery measure different parts of an incident.

![width:1040px](assets/diagrams/incident-intervals.svg)

Both clocks start at fault onset. Detection ends at the first signal. Recovery ends when service returns. Acknowledgment records when someone takes ownership. Earlier detection alone does not guarantee faster repair.

<div class="sources"><a href="https://sre.google/sre-book/service-level-objectives/">Google SRE, Service Level Objectives</a></div>

---

<!-- _class: content core -->

# How would you respond to a Lagoon-only IPv4 failure?


Five-minute tabletop during a change:

| Source | IPv4 HTTP | IPv6 HTTP |
|---|---|---|
| Lagoon | Fails | Works |
| Pacific | Works | Works |

What do you check first, who handles the incident, and when do you roll back?

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# Scope the failed path before changing the network.

| Observation | Operator decision |
|---|---|
| Lagoon IPv6 and both Pacific checks pass | Inspect the route advertised to Lagoon IPv4. |
| The export change removed the route | Restore the previous export if the change plan calls for rollback. |
| The route returns | Repeat the probe checks before reporting recovery. |

The incident lead coordinates the investigation and the customer update.

<div class="sources"><a href="https://sre.google/sre-book/managing-incidents/">Google SRE, Managing Incidents</a>. Worked ReefNet response.</div>

---

<!-- _class: content core -->

# Each monitoring requirement needs a separate test.

| Requirement | Test |
|---|---|
| Detect 5 s interruptions | Start the HTTP outage at different points between probes |
| ≤ 20 requests/s | Count requests and retries |
| Unknown within 10 s | Stop the exporter. Separately, keep it running but stop new probe results. |
| Useful diagnosis | Compare route loss and drops |

---

<!-- _class: content core -->

# How does monitoring change the incident report?

In the Operations exercise: Lagoon IPv4 lost `198.51.100.0/24` through `BLOCK-CUSTOMER-V4`. Rewrite the RFO with today's evidence:

| Record | Add from monitoring |
|---|---|
| Impact | Duration, address family and vantage point from the probes |
| Detection | Which signal showed it first, after how many seconds |
| Cause | What caused the failure, and how do you know? |
| Earlier detection | Which alert would have notified the operator? |

Work in pairs, then stop the lab: `make traffic-stop; make down;`

---

<!-- _class: content research -->

# A monitored RFO records impact and detection separately.

| Record | Worked Lagoon report |
|---|---|
| Impact | The service failed from Lagoon over IPv4. The other three checks passed. |
| Detection | Use the recorded probe failure and event timestamps |
| Cause | The attached group policy suppressed the customer IPv4 export |
| Recovery | Override removed, route restored and service checks passed |
| Earlier warning | A service-failure rule with verified detection delay |

Use your timestamps for the first signal and the return of service.

<div class="sources"><a href="https://sre.google/sre-book/postmortem-culture/">Google SRE, Postmortem Culture</a>. Worked ReefNet incident.</div>

---

<!-- _class: day research -->
<!-- footer: "AI5049, Hochschule Fulda | Fri 30 Oct | Workshop 1: Questions and sources" -->

## <span>Workshop 1</span> <span>Fri 30 Oct</span>

# Questions <span class="nowrap">and sources</span>

<img class="day-art" src="assets/workshop-paper.svg" alt="">

---

<!-- _class: content research -->

# What can we discover about a network before we change it?

| A research direction | The question behind it |
|---|---|
| Verification | Could a proposed configuration isolate a customer? |
| Internet measurement | Which networks can reach the same destination? |
| Learning and control | Can a network spread demand across paths to relieve its busiest link? |
| Network operations | What makes a routing design hard for people to maintain? |

Follow the questions that interest you. By the end of today, pick one network problem your group wants to investigate and a source that helps you narrow it down.

<div class="sources"><a href="https://www.usenix.org/conference/nsdi15/technical-sessions/presentation/fogel">Fogel et al., NSDI 2015</a> | <a href="https://www.ripe.net/analyse/internet-measurements/ripe-atlas/how-ripe-atlas-works/">RIPE NCC, How RIPE Atlas works</a> | <a href="https://conferences.sigcomm.org/hotnets/2017/papers/hotnets17-final28.pdf">Valadarsky et al., Learning to Route (HotNets 2017)</a> | <a href="https://www.usenix.org/legacy/event/nsdi09/tech/full_papers/benson/benson.pdf">Benson, Akella &amp; Maltz, NSDI 2009</a></div>

---

<!-- _class: content research -->

# The Internet looks different depending on where you measure it.

![width:1000px](assets/diagrams/public-vantage-points.svg)

RIPE Atlas probes send requests from real networks. RIPE RIS collectors record BGP announcements. A prefix can appear in RIS even when an Atlas probe gets no reply.

<div class="sources"><a href="https://www.ripe.net/analyse/internet-measurements/ripe-atlas/how-ripe-atlas-works/">RIPE NCC, How RIPE Atlas works</a> | <a href="https://ris.ripe.net/">RIPE NCC, Routing Information Service</a></div>

---

<!-- _class: content research -->

# A router configuration can be studied before it goes live.

**Question:** Can the proposed configuration isolate a destination?

Fogel and colleagues computed where the configured routers would forward packets. Operators at two universities confirmed and corrected errors the model exposed.

A physical fault, such as a broken cable, still needs a live measurement.

<div class="sources"><a href="https://www.usenix.org/conference/nsdi15/technical-sessions/presentation/fogel">Fogel et al., NSDI 2015</a></div>

---

<!-- _class: content research -->

# The question tells you what to collect.

| Purpose | Network question | Evidence |
|---|---|---|
| Describe | How often do sessions fail? | Transitions per router-day |
| Explain | Why do operators silence alerts? | Accounts of recent decisions and exceptions |
| Estimate an effect | Does a second probe detect more outages? | The same faults observed with one and two probes |
| Predict | How busy will a link be next minute? | Predictions saved before the next load reading |

<div class="sources"><a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., Experimentation in Software Engineering</a></div>

---

<!-- _class: content research -->

# Exploration develops explanations that confirmation can test.

![width:1000px](assets/diagrams/empirical-cycle.svg)

Exploration uses observations to propose an explanation. Confirmation asks what else should be true if that explanation holds. Testing that prediction on fresh observations gives the explanation a chance to fail.

<div class="sources"><a href="https://plato.stanford.edu/entries/popper/">Popper, Stanford Encyclopedia of Philosophy</a></div>

---

<!-- _class: content research -->

# A counterexample can overturn a universal claim.

**Claim:** Every customer prefix stays reachable after any single core-link failure.

| Evidence | What it establishes |
|---|---|
| One allowed failure isolates a prefix | A counterexample overturns the claim. |
| Every tested failure passes | Reachability holds for those tests. |
| A proof covers every allowed failure | The guarantee holds under the model’s assumptions. |

<div class="sources"><a href="https://plato.stanford.edu/entries/popper/">Popper, Stanford Encyclopedia of Philosophy</a> | <a href="https://www.usenix.org/conference/nsdi15/technical-sessions/presentation/fogel">Fogel et al., NSDI 2015</a></div>

---

<!-- _class: content research -->

# A hypothesis predicts what should happen when a condition changes.

An association between backup traffic and DNS delay suggests a mechanism: both may traverse the same queue. If contention causes the delay, removing the competing traffic should reduce the wait under otherwise comparable conditions.

If delay persists after contention disappears, the explanation needs revision.

<div class="sources"><a href="https://doi.org/10.1214/10-STS330">Shmueli, To Explain or to Predict?</a></div>

---

<!-- _class: content research -->

# Research approaches use different forms of evidence.

Consider two paths between ReefNet’s edge routers. The same topology supports three distinct contributions.

| Approach | What the study can establish |
|---|---|
| Empirical | Repeated probes bracket when replies stopped and resumed after one path failed. |
| Design and evaluate | A comparison on the same faults estimates how much a new policy changes interruption time. |
| Formal | A graph proof shows that removing any one core link leaves a path. This says nothing about convergence time. |

<div class="sources"><a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., Experimentation in Software Engineering</a></div>

---

<!-- _class: content research -->

# Related work should explain why your question remains open.

| What earlier work shows | What your paper needs to explain |
|---|---|
| Different definitions of an outage | Which outcome your study measures |
| Different systems or fault sets | Which conditions your comparison covers |
| Missing counts of undetected outages | What measurement your study adds |

If a paper times only detected outages, its delay figure cannot tell you how many events the monitor missed. That missing denominator gives you a question to investigate.

<div class="sources"><a href="https://advice.writing.utoronto.ca/types-of-writing/literature-review/">Toronto: literature reviews</a></div>

---

<!-- _class: content research -->

# Scholarly search tools serve different discovery needs.

| Resource | Use it for |
|---|---|
| Google Scholar | Broad discovery and citation trails |
| Scopus / Web of Science | Structured searches and citation indexes |
| ACM DL / IEEE Xplore / USENIX | Published papers and proceedings |
| DBLP | Computing publication records |
| arXiv / institutional repositories | Preprints and accessible manuscripts |

Check publication status and version. Database access may need a library login.

<div class="sources"><a href="https://www.elsevier.com/products/scopus/content">Scopus: coverage</a> | <a href="https://scholar.google.com/intl/en/scholar/help.html">Scholar: coverage</a></div>

---

<!-- _class: content research -->

# A recorded search can be checked and repeated.

Example: active monitoring of short service outages.

```text
("active monitoring" OR "active probing")
AND (outage OR availability) AND (sampling OR interval)
```

Save each database query, date and selection rule. For each paper, extract probe interval, detectable outages and treatment of misses. Compare studies on those fields.

<div class="sources"><a href="https://advice.writing.utoronto.ca/types-of-writing/literature-review/">University of Toronto, Literature Reviews</a></div>

---

<!-- _class: content research -->

# Management venues publish work close to this course.

| Venue | Typical contribution |
|---|---|
| [IEEE/IFIP NOMS](https://www.comsoc.org/conferences-events/ieeeifip-network-operations-and-management-symposium-2026) | operating, managing and automating networks |
| [CNSM](https://www.cnsm-conf.org/2026/about.html) | management systems, telemetry and orchestration |
| [ACM IMC](https://conferences.sigcomm.org/imc/2026/cfp/) | measuring and understanding Internet behavior |
| [IEEE TNSM](https://www.comsoc.org/publications/journals/ieee-transactions-network-and-service-management) | journal research on network and service management |

---

<!-- _class: content research -->

# Networking venues cover different kinds of contribution.

| Venue | Typical focus |
|---|---|
| [ACM SIGCOMM](https://www.sigcomm.org/events/sigcomm-conference) | Network architectures, mechanisms and systems |
| [USENIX NSDI](https://www.usenix.org/conferences/byname/178) | Design and practical evaluation of networked systems |
| [IEEE INFOCOM](https://www.comsoc.org/conferences-events/ieee-international-conference-computer-communications-2026) | Networking protocols, algorithms and performance |
| [ACM CoNEXT](https://www.sigcomm.org/events/conext-conference) | Emerging networking technologies and systems |
| [IEEE Transactions on Networking](https://www.comsoc.org/publications/journals/ieee-tnet) | Journal research across networking |

<div class="sources"><a href="https://www.usenix.org/conference/nsdi27/call-for-papers">NSDI</a> | <a href="https://conferences.sigcomm.org/sigcomm/2026/cfp/">SIGCOMM</a></div>

---

<!-- _class: content research -->

# Standards groups and operator meetings serve different purposes.

| Community | What you find there |
|---|---|
| [IETF](https://www.ietf.org/about/introduction/) | Working Groups developing interoperable protocols and standards |
| [IRTF](https://www.irtf.org/) | Research Groups studying long-term Internet questions |
| [RIPE Meetings](https://www.ripe.net/community/) | Routing, addressing, measurement and coordination |
| [DENOG](https://www.denog.de/) and [NANOG](https://nanog.org/) | Backbone operations, peering and incident experience |
| [NAF and AutoCon](https://networkautomation.forum/) | Network automation, orchestration and tooling |

Use these communities to locate specifications and operational questions, then examine the evidence for each claim.

---

<!-- _class: content research -->

# Which source supports this claim?

| Claim or artifact | Evidence to record |
|---|---|
| Protocol requirement | Specification and section, including status, updates and errata |
| Implemented feature | Official documentation or code, version and exact section |
| Measured improvement | Paper, evaluation data and tested conditions |
| Production failure | The operator's incident report |
| Software or dataset | Repository/identifier, commit or release, access conditions |
| Figure | Source data and units, or original source and adaptation |

<div class="sources"><a href="https://advice.writing.utoronto.ca/types-of-writing/literature-review/">University of Toronto, Literature Reviews</a></div>

---

<!-- _class: content research -->

# Venue reputation cannot substitute for assessing the paper.

<div class="paired-notes">
<div><h2>The venue</h2><p>Check the proceedings, organizers, review process and fit to the topic.</p></div>
<div><h2>The paper</h2><p>Do the methods answer the question? Does the comparison support the conclusion?</p></div>
</div>

Use the venue to find papers. Judge each paper by its evidence.

<div class="sources"><a href="https://advice.writing.utoronto.ca/types-of-writing/literature-review/">University of Toronto, Literature Reviews</a></div>

---

<!-- _class: content research -->

# How do you find papers related to one you have read?

Backward snowballing follows its references. Forward snowballing finds later papers that cite it.

![width:1040px](assets/diagrams/snowballing.svg)

Check each paper before following its references. Record each round and stop when a full round adds no eligible work.

<div class="sources"><a href="https://scholar.google.com/intl/en/scholar/help.html">Google Scholar: citation search</a></div>


---

<!-- _class: content research -->

# What can a review tell you about a field?

| Type of review | What the reader can learn |
|---|---|
| Scoping | Which questions, methods and datasets a field has covered |
| Systematic | What the eligible evidence says about one focused question |
| Critical or narrative | Why authors disagree about a concept or explanation |

Systematic reviews document the search, selection and appraisal. PRISMA guides reporting. A meta-analysis pools numerical effects from comparable studies.

Use reviews to put your own investigation in context.

<div class="sources"><a href="https://jbi-global-wiki.refined.site/space/MANUAL">JBI, Manual for Evidence Synthesis</a> | <a href="https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current">Cochrane Handbook</a> | <a href="https://www.prisma-statement.org/">PRISMA</a></div>


---

<!-- _class: content research -->

# Read a paper in passes and check the evidence in each pass.

| Pass | Focus | Evidence check |
|---|---|---|
| Orient | <span class="nowrap">Abstract and framing</span> | Check relevance and missing cases |
| Understand | <span class="nowrap">Methods and results</span> | Do measures represent the concept, and is the comparison fair? |
| Reconstruct | Reasoning | Are failed runs visible, and do the steps support the claim? |

Before citing a finding, record the conditions under which it held.

<div class="sources"><a href="https://advice.writing.utoronto.ca/types-of-writing/literature-review/">University of Toronto, Literature Reviews</a> | <a href="https://svr-sk818-web.cl.cam.ac.uk/keshav/papers/07/paper-reading.pdf">Keshav: How to Read a Paper</a></div>

---

<!-- _class: content research -->

# Paraphrasing retains the original meaning and attribution.

| Use of a source | How it appears in your paper |
|---|---|
| Summarize | The relevant finding, briefly, with a citation |
| Paraphrase | The idea in your own words and structure, with a citation |
| Quote | Exact wording, marked as a quotation, with its location |

Changing a few words is not a paraphrase. The original meaning and limits still apply.

<div class="sources"><a href="https://advice.writing.utoronto.ca/types-of-writing/literature-review/">University of Toronto, Literature Reviews</a> | <a href="https://advice.writing.utoronto.ca/using-sources/paraphrase/">Toronto: paraphrase and summary</a></div>

---

<!-- _class: content research -->

# Evidence collection requires access and data-handling plans.

| Evidence source | Planning requirement |
|---|---|
| Active network measurements | Authorized targets, rate limits and stop conditions |
| Interviews or identifiable traces | Consent, controlled access and any required ethics review |
| Stored data | Necessary fields, retention period and deletion plan |

<div class="sources"><a href="https://atlas.ripe.net/assets/legal/RIPEAtlasServiceTermsandConditionsV3.4.pdf">RIPE Atlas: measurement terms</a></div>

---

<!-- _class: content research -->

# Which network problem would you like to investigate?

Start with something in a network that you want to understand. Use one of your sources to narrow it to a question you could investigate.

Bring your provisional topic and one open question to the consultation. You can start on your own while your group is forming.

<div class="sources"><a href="https://mitcommlab.mit.edu/eecs/commkit/thesis-proposal/">MIT: research proposals</a></div>

---

<!-- _class: day research -->
<!-- footer: "AI5049, Hochschule Fulda | Fri 13 Nov | Workshop 2: Experimental design" -->

## <span>Workshop 2</span> <span>Fri 13 Nov</span>

# Experimental design

<img class="day-art" src="assets/workshop-paper.svg" alt="">

---

<!-- _class: content research -->

# The claim determines how a study should be designed.

![width:1000px](assets/diagrams/design-logic.svg)

A trace records what happened under one routing policy. To estimate what would change under another policy, we need a comparison. To establish reachability for every allowed failure, we need a model that covers those failures.

Today the group chooses a design and identifies what its first pilot must establish.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section1/pri1.htm">NIST, experimental design</a> | <a href="https://www.rfc-editor.org/rfc/rfc9110.html#section-14">RFC 9110, range requests</a></div>

---

<!-- _class: content research -->

# Study designs answer different kinds of question.

| Design | Useful for | Main challenge |
|---|---|---|
| Controlled&nbsp;experiment | Effects of a deliberate change | Isolation and transfer |
| Observational&nbsp;study | Behavior in existing conditions | Selection and confounding |
| Case study | Study one case using several sources | Case selection and context |

A backup schedule can drive both link load and delay. Test a prediction on later observations. To establish a cause, vary load while holding the schedule fixed.

<div class="sources"><a href="https://doi.org/10.1214/10-STS330">Shmueli, explanation and prediction</a> | <a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., Experimentation in Software Engineering</a></div>

---

<!-- _class: content research -->

# What can you control in each study setting?

| Technique | Gives you | What to check |
|---|---|---|
| Field measurement | Behavior in a real setting | Coverage and confounding |
| Testbed / emulation | Controlled real software | Hardware and workload fidelity |
| Simulation | Scale and controlled mechanisms | Model validation |
| Analysis | Deductions from a model | Assumptions and relevance |

A simulation can replay the same arrivals with a different queue. An emulator runs real routing software. A field trace records actual demand on the observed path.

<div class="sources"><a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., Experimentation in Software Engineering</a></div>


---

<!-- _class: content research -->

# Two independent paths give a precise guarantee.

![width:900px](assets/diagrams/core-link-proof.svg)

Each physical link is one edge. Removing either edge leaves a path, provided the routers stay up. A shared conduit can violate that assumption by taking out both links at once.

The graph proves connectivity under the stated failure model. Convergence time still requires a clock and an observation from the running network.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4202.html">RFC 4202, shared risk link groups</a></div>

---

<!-- _class: content research -->

# Operators can explain dependencies that a configuration hides.

Benson and colleagues asked operators at five networks whether routing-complexity measures reflected the problems they faced.

1. Ask about a specific decision. Follow up on what shaped it.
2. Label recurring themes and look for accounts that challenge them.
3. Report who took part so readers know whose experience is represented.

<div class="sources"><a href="https://www.usenix.org/legacy/event/nsdi09/tech/full_papers/benson/benson.pdf">Benson, Akella &amp; Maltz, NSDI 2009</a> | <a href="https://doi.org/10.1136/fmch-2018-000057">DeJonckheere &amp; Vaughn, semi-structured interviews</a></div>

---

<!-- _class: content research -->

# The Methods section tells a reader how the evidence was produced.

| Study | Details that determine the answer |
|---|---|
| Experiment | Treatment, baseline, unit, reset, outcome and stopping rule |
| Measurement | Vantage points, observation period, coverage and missing records |
| Interviews | Participant selection, prompts, coding and contradictory accounts |
| Formal analysis | Model, property, assumptions and excluded behaviors |

<div class="sources"><a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., Experimentation in Software Engineering</a> | <a href="https://ocw.mit.edu/courses/15-347-doctoral-seminar-in-research-methods-i-fall-2004/ad43d6c188cd35c73baabddbcfe5d6bb_assignment_2.pdf">MIT: research critique</a></div>

---

<!-- _class: content research -->

# Ground truth anchors the measurement of detection delay.


| Evidence | Event | Time |
|---|---|---:|
| Fault injector log | Fault requested | 12.000 s |
| Independent reference | First lost reference packet | 12.050 s |
| Detector | Alarm reported | 14.300 s |

**Measured delay: 14.300 − 12.050 = 2.25 s.**

Start the clock at the first observed loss. With 100 ms between reference packets, the outage may have begun up to 100 ms earlier. Align both clocks.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section1/pri1.htm">NIST, experimental design</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# An experiment changes a factor while preserving a fair comparison.

| Design term | In a download experiment |
|---|---|
| Factor | The request strategy you vary |
| Levels | One request or several parallel requests |
| Treatment | The strategy assigned to a complete transfer |
| Experimental unit | One independently reset run |

Match the workload and initial state. Randomize run order so a warm cache does not always favor the second strategy.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm">NIST, blocking and randomization</a></div>

---

<!-- _class: content research -->

# Blocking and randomization control different sources of variation.


| Block: case and host conditions | First run | Reset | Second run |
|---|---|---|---|
| Cold cache, low load | B | Verified | A |
| Warm cache, low load | A | Verified | B |
| Cold cache, high load | A | Verified | B |

A and B are two methods. A block holds cache state and load fixed while both run. Randomizing their order within each block prevents a deliberate link between method and run order.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm">NIST: blocking and randomization</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# Confounding leaves competing explanations entangled.

| Design | What can we learn? |
|---|---|
| Method A on idle hosts, B on busy hosts | Method and load vary together. Either could explain a delay. |
| Both methods at each load | Compare A with B under the same load. |

If the faster method depends on load, the two factors interact.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm">NIST, blocking and randomization</a></div>

---

<!-- _class: content research -->

# A thousand throughput samples can come from a single download.

![height:200px](assets/diagrams/research-units.svg)

Each row of samples belongs to one run and shares its connection, load and cache state. Variation between runs requires fresh runs. Variation between hosts requires more than one host.

<div class="sources"><a href="https://doi.org/10.2307/1942661">Hurlbert (1984), pseudoreplication</a> | <a href="https://kar.kent.ac.uk/33611/">Kalibera & Jones: rigorous benchmarking</a></div>

---

<!-- _class: content research -->

# An interaction makes the method difference depend on load.

![height:230px](assets/diagrams/download-interaction.svg)

Low load: A − B = 10 − 16 = −6 s. High load: 30 − 20 = +10 s. The **interaction** is 16 s. A factorial design tests both clients at both loads with a reset before each run.

<div class="synthetic-label">Synthetic example.</div>

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm">NIST, blocking and randomization</a> | <a href="https://www.itl.nist.gov/div898/handbook/pri/section2/pri212.htm">NIST: interactions</a></div>

---

<!-- _class: content research -->

# An ablation tests what one component contributes.

| Change to the download client | Question answered |
|---|---|
| Toggle retries in the same client | What do retries contribute? |
| Replace the client with a parallel downloader | What do all its design changes contribute together? |

For the retry ablation, replay the same workload and interruptions in both runs.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm">NIST, blocking and randomization</a></div>

---

<!-- _class: content research -->

# Define failure categories before comparing methods.

| Outcome | Record |
|---|---|
| Correct file received | Completion time and checksum |
| Transfer timed out | Failure and observation deadline |
| Checksum differs | Incorrect output |
| Timer or reset failed | Missing measurement or invalid start |

A client timeout is a result. A broken timer means the result is missing. Keep both in the run log.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section1/pri1.htm">NIST, experimental design</a></div>

---

<!-- _class: content research -->

# A pilot checks whether the study procedure can measure its outcome.

| Check | Finding and next step |
|---|---|
| Smoke test | Run one case end to end before collecting results |
| Calibration | Inject a known 100 ms delay and investigate a mismatch |
| Observer effect | Compare CPU logging on and off |
| Outcome and reset | Check the completed file and restore the intended cache state |
| Feasibility | Narrow the study if runs exceed the available runtime |

Once checks and reset work, freeze the procedure. Use the main study to compare methods.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section1/pri1.htm">NIST, experimental design</a></div>

---

<!-- _class: content research -->

# How many independent runs can answer the question?

| Planning decision | Basis |
|---|---|
| Smallest useful difference | Operational need, specified before results |
| Expected variation | Pilot or relevant prior measurements |
| Independent repetitions | Desired precision and available runtime |
| Stopping rule | Fixed plan, not “until A wins” |

Sampling throughput more often during one download still gives only one completion time.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm">NIST, confidence limits</a> | <a href="https://www.itl.nist.gov/div898/handbook/ppc/section3/ppc333.htm">NIST: sample size</a></div>

---

<!-- _class: content research -->

# More precise estimates require more independent pairs.


Pilot standard deviation of paired differences: **4 s**. Target margin for a 95% interval: **±2 s**.

$$n \approx (1.96 \times 4 / 2)^2 \approx 16\text{ independent pairs}$$

**16 pairs × 4 minutes ≈ 64 minutes**, plus setup and failures.

A small pilot or skewed differences can make this approximation unreliable.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm">NIST, confidence limits</a> | <a href="https://www.itl.nist.gov/div898/handbook/ppc/section3/ppc333.htm">NIST: precision and sample size</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# Preregistration records the plan before confirmatory results.

| Fix in advance | Why |
|---|---|
| Question, outcome, comparison | Make the claim testable |
| Units, sample size and run order | Define repetitions and the stopping rule |
| Exclusions and analysis | Keep inconvenient results visible |
| Scope and expected failure modes | State where the conclusions apply |

**Preregistration** records this plan before confirmatory results are known. Freeze it after the pilot and explain later changes.

<div class="sources"><a href="https://www.cos.io/initiatives/prereg">Center for Open Science, preregistration</a> | <a href="https://doi.org/10.1073/pnas.1708274114">Nosek et al.: preregistration (2018)</a></div>

---

<!-- _class: content research -->

# Validity has four distinct dimensions.

| Type | Question | Example threat |
|---|---|---|
| Construct | Does the measure fit the concept? | DNS used as HTTP health |
| Internal | Does it isolate causation? | Only one method runs under host load |
| External | Does it generalize to other settings? | One topology stands for all networks |
| Statistical | Is the inference supported? | Dependent samples treated as independent |

Check all four dimensions because precision alone cannot establish validity.

<div class="sources"><a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., Experimentation in Software Engineering</a></div>

---

<!-- _class: content research -->

# Different investigations need different validity checks.

| Investigation | Evidence that supports it |
|---|---|
| Controlled&nbsp;comparison | Fair baseline, independent runs, uncertainty |
| Operator interviews | Participants, coding and contradictory accounts |
| Formal analysis | Assumptions, proof steps and checks of boundary cases |

Splitting packets from one incident across training and testing leaks information. Hold out whole incidents to test new failures, or a whole site to test network transfer.

<div class="sources"><a href="https://scikit-learn.org/stable/modules/cross_validation.html#cross-validation-iterators-for-grouped-data">Grouped cross-validation</a> | <a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., Experimentation in Software Engineering</a> | <a href="https://www2.sigsoft.org/EmpiricalStandards/">ACM SIGSOFT: empirical standards</a></div>

---

<!-- _class: content research -->

# Can your study produce the evidence you need?

Pilot one permitted observation, comparison or step in a formal argument. Identify what could explain the result besides your proposed mechanism.

Pass the design to the next group, with the last group reviewing the first. Use their strongest objection to revise the design or explain your choice.

---

<!-- _class: content research -->

# What did your pilot tell you about the design?

For the analysis workshop, keep the data from your first comparison or the steps in your derivation. If you got stuck, bring the first step that failed and what you tried.

Which part of your method would you now keep or change? This preparation carries no additional grade.

---

<!-- _class: day research -->
<!-- footer: "AI5049, Hochschule Fulda | Fri 27 Nov | Workshop 3: Analysis and scientific argument" -->

## <span>Workshop 3</span> <span>Fri 27 Nov</span>

# Analysis <span class="nowrap">and scientific argument</span>

<img class="day-art" src="assets/workshop-paper.svg" alt="">

---

<!-- _class: content research -->

# Four fast runs can still mean more waiting overall.

![width:1000px](assets/diagrams/download-distribution.svg)

Each dot is one download of the same file. A wins four of five synthetic pairs. Its fifth download takes so long that B finishes sooner overall.

What can these five pairs tell us about the next download? Use the same question on your own work today: which claim does your evidence support, and where does it stop?

---

<!-- _class: content research -->

# Each column compares two transfers under matched conditions.


Each pair times the same file in seconds: one request (A) or parallel ranges (B).

| Pair | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| A | 11 | 12 | 10 | 13 | 54 |
| B | 17 | 18 | 16 | 17 | 18 |

Compare down a column for the method difference. Read across for variation between runs.

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# The mean allocates the total time across observations.


For $n$ download times <span class="math-phrase">$x_1,\ldots,x_n$,</span> the sample mean is

$$\bar{x}=\frac{1}{n}\sum_{i=1}^{n}x_i$$

**Method A:**

$$\bar{x}_A=\frac{11+12+10+13+54}{5}=20\ \mathrm{s}$$

One extra second in any run raises this mean by 0.2 s.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm">NIST: mean and median</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# The median is the middle of the ordered observations.


Write the sorted times as <span class="math-phrase">$x_{(1)}\le\cdots\le x_{(n)}$.</span>

$$\widetilde{x}=\begin{cases}x_{((n+1)/2)}, & n\text{ odd}\\[4pt]\dfrac{x_{(n/2)}+x_{(n/2+1)}}{2}, & n\text{ even}\end{cases}$$

**Five runs:** 10, 11, **12**, 13, 54 s. **Four runs:** 10, 11, 12, 13 s → (11 + 12) / 2 = **11.5 s**.

Changing 54 to 540 s leaves the median at 12 s. The mean rises to 117.2 s.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm">NIST: mean and median</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# Paired differences retain the matched conditions of each run.

| Synthetic pair | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| A − B, s | −6 | −6 | −6 | −4 | +36 |

Match by pair ID before subtracting. In pair 1, $d_1=11-17=-6$ s: A finishes six seconds sooner. Pair 5 goes the other way.

$$\bar d=\frac{1}{n}\sum_{i=1}^{n}d_i=\bar x_A-\bar x_B=20-17.2=+2.8\ \mathrm{s}$$

The median difference is −6 s, and A finishes sooner in four of five pairs.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm">NIST, measures of location</a> | <a href="https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm">NIST: paired observations</a></div>

---

<!-- _class: content research -->

# A median difference preserves pairing only if subtraction comes first.


**Median of the paired differences:**

$$\operatorname{median}(-6,-6,-6,-4,36)=-6\ \mathrm{s}$$

**Difference of the two medians:**

$$\operatorname{median}(A)-\operatorname{median}(B)=12-17=-5\ \mathrm{s}$$

Use −6 s for the middle within-pair change. Subtracting separate medians loses the pairing.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm">NIST, measures of location</a> | <a href="https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm">NIST: paired observations</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# One unusual run can reverse the mean comparison.


| Descriptive sensitivity check | Mean A − B |
|---|---:|
| All five pairs | +2.8 s |
| First four pairs only | −5.5 s |

The sign changes. Inspect the fifth run’s logs and conditions.

Keep a slow download in the analysis. Exclude a measurement failure only under the rule set before the study, and record the reason.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda35h.htm">NIST, outlier detection</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# Which transfers should the answer describe?

| Term | In the download comparison |
|---|---|
| Population | The transfers we want the result to describe |
| Estimand | Their mean completion-time difference (A minus B) |
| Estimate | +2.8 s across the five observed pairs |

Generalizing requires representative pairs. An availability claim also needs the failed attempts.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm">NIST: confidence limits</a></div>

---

<!-- _class: content research -->

# A timeout and a missing timing record mean different things.

| Observation | Record |
|---|---|
| File incomplete at 60 s | Failed to finish by the deadline |
| Timer failed | Completion time unknown |
| Checksum differs | Incorrect file, even if the transfer finished |
| Cache reset failed | Invalid starting state and reason |

Keep the run IDs. Paired times cover cases where both transfers finished. A deadline success rate includes every eligible attempt, including timeouts. Report each denominator.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda35h.htm">NIST: outliers</a></div>

---

<!-- _class: content research -->

# How much do the pairs vary? How precise is their mean?

For $n>1$ paired differences $d_i$ with mean <span class="math-phrase">$\bar d$:</span>

$$s_d=\sqrt{\frac{\sum_{i=1}^{n}(d_i-\bar d)^2}{n-1}}\qquad
\widehat{\mathrm{SE}}(\bar d)=\frac{s_d}{\sqrt n}$$

| Quantity | What it describes | Our five pairs |
|---|---|---:|
| Standard deviation $s_d$ | Spread of individual differences | 18.6 s |
| Standard error $s_d/\sqrt n$ | Estimated uncertainty of the mean | 8.3 s |

Assume independent pairs with equal, finite variance. More pairs improve precision even if individual downloads still vary.

<div class="synthetic-label">Synthetic paired data.</div>

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm">NIST: uncertainty of the mean</a></div>


---

<!-- _class: content research -->

# Confidence describes coverage across repeated studies.

![width:850px](assets/diagrams/research-intervals.svg)

Each line comes from a different sample. The population value stays fixed. Under the assumptions, about 95% of intervals constructed this way cover it.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm">NIST, confidence limits</a></div>

---

<!-- _class: content research -->

# This confidence interval assumes independent pairs.

For each matched run, compute <span class="math-phrase">$d_i=x_{A,i}-x_{B,i}$.</span> Assume the $n$ differences are independent draws from one normal distribution.

$$\bar d \pm t_{0.975,n-1}\frac{s_d}{\sqrt n}$$

The interval centers on the sample mean <span class="math-phrase">$\bar d$.</span> Its margin is the standard error $s_d/\sqrt n$ times Student’s $t$ critical value with $n-1$ degrees of freedom.

One unusually long download makes normality doubtful for these five synthetic pairs.

<div class="sources">Sources: <a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm">NIST, Confidence Limits for the Mean</a>, <a href="https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2106.pdf">NIST TN 2106, paired comparisons</a>. Synthetic download example.</div>

---

<!-- _class: content research -->

# More repetitions cannot remove systematic measurement error.

![width:1040px](assets/diagrams/research-bias.svg)

Suppose the timer stops at the first byte. More runs can estimate that time precisely. They still omit the wait for the rest of the file, the quantity the user cares about.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda35h.htm">NIST, outlier detection</a></div>

---

<!-- _class: content research -->

# A p-value asks how surprising the data are under a null model.

**Null hypothesis:** the population mean paired difference is zero.

Under the null model, the two-sided p-value is the probability of a test statistic at least as extreme as observed in either direction.

Report the difference in seconds as well. That tells an operator how much waiting time is at stake.

<div class="sources"><a href="https://doi.org/10.1080/00031305.2016.1154108">ASA: interpreting p-values</a></div>

---

<!-- _class: content research -->

# A non-significant result does not establish equivalence.

Both intervals below include zero. Suppose a difference of 5 s would matter to users. Which interval still allows an effect that large?

| Illustrative 95% interval, A minus B | Interpretation |
|---|---|
| −30 to +30 s | Either method could be much faster |
| −1 to +1 s | Effects of 5 s or more are outside the interval |

In an equivalence test, specify both margins before seeing the data. Evidence for equivalence must rule out effects beyond either margin. A wide interval leaves that question open.

<div class="sources"><a href="https://doi.org/10.1177/1948550617697177">Lakens (2017), equivalence tests</a></div>

---

<!-- _class: content research -->

# Multiple comparisons create more chances for a false discovery.

Ten independent tests, all null hypotheses true: at a 5% threshold, the chance of at least one false positive is <span class="math-phrase">$1-0.95^{10}$,</span> about 40%.

| Before the study | When reporting |
|---|---|
| Specify the primary comparison | Include contrary results |
| Plan stopping and multiple tests | Explain deviations |

Bonferroni uses 0.05 / 10 per test to keep the overall risk at or below 5%, even for dependent tests.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm">NIST, multiple comparisons</a> | <a href="https://doi.org/10.1080/00031305.2016.1154108">ASA: interpreting p-values</a></div>

---

<!-- _class: content research -->

# Did CPU load or backup traffic delay HTTP?

During a backup, router CPU rises from 20% to 90%. HTTP response time rises from 20 ms to 200 ms.

![width:880px](assets/diagrams/causal-alternatives.svg)

CPU could predict delay in either case. If the backup fills the link as well as loading the CPU, reducing CPU work alone may leave HTTP just as slow.

<div class="synthetic-label">Synthetic example.</div>

<div class="sources"><a href="https://doi.org/10.1214/10-STS330">Shmueli, explanation and prediction</a></div>

---

<!-- _class: content research -->

# Test CPU load and backup traffic separately.

First measure HTTP with no backup or extra CPU load. Replay the same requests in each test.

| Test | What to hold constant |
|---|---|
| Add CPU work without backup traffic | Link load and routing |
| Add backup traffic at a low router CPU load | HTTP request rate and route |
| Run both together | The same CPU and traffic settings |

Record CPU load, link queues and HTTP delay. If you cannot vary CPU load separately, its contribution remains open.

---

<!-- _class: content research -->

# Effect size must be judged against the operational requirement.

Here the **effect size** is the time difference: A took 2.8 s longer than B on average across the five pairs. Does that matter for the service?

| Requirement | What to evaluate |
|---|---|
| Deliver within 30 s | Fraction meeting the deadline, including failed downloads |
| Minimize total waiting time | Mean download time and treatment of timeouts |
| Avoid incorrect files | Compare each delivered file with the reference checksum |

Choose the priority before inspecting which metric favors your method.

<div class="sources"><a href="https://doi.org/10.3389/fpsyg.2013.00863">Lakens (2013), effect sizes</a></div>

---

<!-- _class: content research -->

# An interview analysis compares accounts and keeps their context.

A **code** labels an interview passage, for example “a second operator checks the edit.”

| Read the framework matrix | What to look for |
|---|---|
| Down a code’s column | Which operators describe the same practice? Who reports an exception? |
| Across a participant’s row | What else in this operator’s account explains the decision? |

Each cell summarizes one account and points back to the original passage.

<div class="sources"><a href="https://doi.org/10.1186/1471-2288-13-117">Gale et al., the framework method</a></div>

---

<!-- _class: content research -->

# Results report the evidence and discussion interprets its limits.

| Part of the paper | What belongs there |
|---|---|
| Results | Findings, observations, sample definitions, units and uncertainty |
| Discussion | Interpretation, relation to prior work and competing explanations |
| Limitations | Threats to validity and where the claim stops |

“A finished sooner in four of five pairs” belongs in Results. Whether users would favor A depends on the cost of the long wait. That interpretation belongs in Discussion.

<div class="sources"><a href="https://mitcommlab.mit.edu/eecs/commkit/journal-article-results/">MIT Communication Lab, Results</a></div>

---

<!-- _class: content research -->

# A figure should be readable in one paper column.

Export the plot at its final size. Label the axes with quantities and units, distinguish the series in grayscale and identify the source data in the caption.

<div class="sources"><a href="https://mitcommlab.mit.edu/eecs/commkit/journal-article-results/">MIT Communication Lab, Results</a></div>

---

<!-- _class: content research -->

# What does one project result support?

Choose one figure, table or derivation. Trace it to its inputs and identify the remaining uncertainty.

Exchange it with the next group in the ring. Use their feedback to name one claim and one condition still to test.

The opening schedule gives the group selection deadline.

---

<!-- _class: day research -->
<!-- footer: "AI5049, Hochschule Fulda | Fri 11 Dec | Workshop 4: Evaluation of Project Results" -->

## <span>Workshop 4</span> <span>Fri 11 Dec</span>

# Evaluation of Project Results

Forecasting, Control Loops & Agents<br>Evidence & Limitations<br>Preparation of the Full Draft

<img class="day-art" src="assets/workshop-paper.svg" alt="">

---

<!-- _class: content research -->

# A change in operating conditions tests the limits of a method.

| Test | What changes | Network interpretation |
|---|---|---|
| Sensitivity | Vary a setting | How does forecast error change with the horizon? |
| Ablation | Remove a component | What happens to error without the calendar feature? |
| Transfer | The setting of use | Does a policy work on another network? |

Forecasts, control loops and agents face the same question: what happens when conditions change? Pick one condition that matters to your own result and decide how to test it.

<div class="sources"><a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., experimental evaluation</a></div>

---

<!-- _class: content research -->

# Prediction and the resulting action need separate evaluation.

![width:1040px](assets/diagrams/prediction-action.svg)

The **origin** is the last instant with observed load. The **horizon** is how far ahead you predict. A one-second forecast comes too late for a five-second routing change. Score load error separately from delay and loss.

<div class="sources"><a href="https://otexts.com/fpp3/tscv.html">Hyndman & Athanasopoulos, temporal evaluation</a></div>

---

<!-- _class: content research -->

# Which load pattern does each forecast use?

| Forecast method | What carries forward? |
|---|---|
| Persistence | The last load reading. Useful when little changes over the horizon. |
| Seasonal naïve | The reading from the same time last cycle, such as last Monday at noon. |
| Exponential smoothing | A running level, adjusted by a fraction of each new error. |
| ARIMA | Earlier values and forecast errors, optionally after differencing the series. |

Smoothing models can include trend and seasonality. ARIMA can capture how a spike decays.

<div class="sources"><a href="https://otexts.com/fpp3/tscv.html">Hyndman & Athanasopoulos, temporal evaluation</a> | <a href="https://otexts.com/fpp3/exponential-smoothing.html">Hyndman &amp; Athanasopoulos, exponential smoothing</a> | <a href="https://otexts.com/fpp3/arima.html">ARIMA models</a></div>


---

<!-- _class: content research -->

# Smoothing controls how much a traffic forecast remembers.

Compare today’s load $y_t$ with the previous estimate <span class="math-phrase">$L_{t-1}$.</span> Update the level by a fraction $\alpha$ of the error:

$$L_t=L_{t-1}+\alpha(y_t-L_{t-1}),\qquad 0<\alpha\leq1$$

At $\alpha=1$ the forecast follows every reading. Smaller weights damp brief spikes and take longer to track a lasting shift.

<div class="sources"><a href="https://otexts.com/fpp3/exponential-smoothing.html">Hyndman &amp; Athanasopoulos, exponential smoothing</a></div>

---

<!-- _class: content research -->

# Linear regression fits a line to pairs of readings.

| Link load now (Mbit/s) | 40 | 50 | 60 |
|---|---:|---:|---:|
| One second later (Mbit/s) | 45 | 50 | 61 |

**Fit the line.** Least squares chooses the intercept and slope that minimize the sum of squared errors across the three pairs.

**Use the line.** For these data the forecast is <span class="math-phrase">$12 + 0.8x$.</span> At 50 Mbit/s now, it predicts 52 Mbit/s one second later. The observed value was 50.

<div class="sources"><a href="https://otexts.com/fpp3/regression.html">Hyndman &amp; Athanasopoulos, Time series regression</a></div>

<div class="synthetic-label">Synthetic example.</div>


---

<!-- _class: content research -->

# Ridge regression stabilizes weights when inputs move together.

If two load readings are identical, weights (3, −2) and (½, ½) give the same prediction. Their squared weights add up to 13 and ½ respectively.

$$\underbrace{\sum_t (y_t-\hat y_t)^2}_{\text{training error}} + \lambda\,\underbrace{\sum_j w_j^2}_{\text{weight penalty}}$$

At $\lambda=0$ this is least squares. A positive $\lambda$ favors the smaller weights when the forecasts fit equally well.

Scale inputs using training data. Leave the intercept out of the penalty and choose $\lambda$ on a later validation period.

<div class="sources"><a href="https://scikit-learn.org/stable/modules/linear_model.html#ridge-regression-and-classification">scikit-learn, Ridge regression</a></div>


---

<!-- _class: content research -->

# Boosted trees learn one correction at a time.

Start with the mean of the three targets: **52 Mbit/s**. Subtract that forecast from each target to get the errors a tree should learn.

| Split on current load | Errors (Mbit/s) | Mean correction |
|---|---|---:|
| Up to 55 Mbit/s | 45 − 52, 50 − 52 | −4.5 Mbit/s |
| Above 55 Mbit/s | 61 − 52 | +9 Mbit/s |

At 60 Mbit/s, take the second branch. With learning rate 0.5, predict <span class="math-phrase"><strong>52 + 0.5 × 9 = 56.5 Mbit/s</strong>.</span> Fit the next tree to the remaining errors.

<div class="sources"><a href="https://scikit-learn.org/stable/modules/ensemble.html#gradient-boosting">scikit-learn, Gradient boosting</a></div>

<div class="synthetic-label">Synthetic example.</div>


---

<!-- _class: content research -->

# A neural network can learn a bend in the forecast.

A hidden unit takes the current load <span class="math-phrase">$x$,</span> subtracts a threshold and passes only positive values. This activation is called **ReLU**.

$$h=\max(0,x-50) \qquad \hat y=50+0.8h$$

At 60 Mbit/s the unit passes 10. The output layer predicts **58 Mbit/s** for the next second. More units can learn bends at other loads.

During training, backpropagation computes how each weight affects the error. A gradient step adjusts the weights and biases to reduce squared error.

<div class="sources"><a href="https://www.deeplearningbook.org/contents/mlp.html">Goodfellow, Bengio &amp; Courville, Deep Feedforward Networks</a></div>

<div class="synthetic-label">Synthetic example.</div>


---

<!-- _class: content research -->

# Temporal splits keep later observations out of model fitting.

![width:1040px](assets/diagrams/temporal-split.svg)

Inputs: three past loads and two terms for the synthetic 60 s cycle. Train before 360 s, validate at 360–479 s, then freeze the model for testing. A centered average would use future load.

<div class="sources"><a href="https://otexts.com/fpp3/tscv.html">FPP3: time series cross-validation</a></div>

---

<!-- _class: content research figure -->

# Ridge underpredicts after the load shifts.

![height:375px](assets/diagrams/forecast-comparison.svg)

At 540 s the synthetic load jumps. Across 55 forecasts on each side, Ridge lowers mean absolute error by 1.45 Mbit/s before the jump and raises it by 27.39 Mbit/s afterward, compared with using the last reading.

<div class="sources"><a href="https://otexts.com/fpp3/tscv.html">Hyndman & Athanasopoulos, temporal evaluation</a> | <a href="https://doi.org/10.1080/07350015.1995.10524599">Diebold &amp; Mariano, forecast comparisons</a></div>

---

<!-- _class: content research -->

# Which model misses more overload warnings?


**110 test slots. Warning threshold: 125 Mbit/s.**

| Predictor | Mean absolute error, Mbit/s | False alarms | Missed high-load slots |
|---|---:|---:|---:|
| Last value | 4.74 | 3 | 3 |
| Ridge | 17.71 | 0 | 25 |

Mean absolute error averages the size of all 110 errors. A miss is a slot where only the measured load exceeds the threshold. One overload can span several slots.

<div class="sources"><a href="https://otexts.com/fpp3/tscv.html">Hyndman & Athanasopoulos, temporal evaluation</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# Rolling origins repeat evaluation at successive time cutoffs.

1. Pick a cutoff <span class="math-phrase">$t$.</span> Use only the measurements available then.
2. For the one-second forecast in this example, score against the reading at <span class="math-phrase">$t+1$.</span>
3. Advance the cutoff and repeat for every method.

Match the production retraining schedule. Adjacent errors can be correlated even when the model stays frozen.

<div class="sources"><a href="https://otexts.com/fpp3/tscv.html">FPP3: rolling origins</a> | <a href="https://otexts.com/fpp3/prediction-intervals.html">FPP3: prediction intervals</a></div>

---

<!-- _class: content research -->

# A prediction interval can lose coverage when traffic changes.

A prediction interval gives a range for the next load reading. **Coverage** is the fraction of readings inside it.

| Synthetic one-second forecasts | Before the load shift | After the shift |
|---|---:|---:|
| Readings inside the interval | 51 of 55 | 44 of 55 |
| Observed coverage | 93% | 80% |

Validation errors of the last-value forecast gave a band of ±9.35 Mbit/s for a 90% target. Widening the band raises coverage at the cost of precision.

<div class="sources"><a href="https://otexts.com/fpp3/prediction-intervals.html">Hyndman &amp; Athanasopoulos, prediction intervals</a> | Course data: forecast-baselines.json</div>

---

<!-- _class: content research -->

# Who chooses the routes in intent-based networking?

In intent-based networking (IBN), the operator sets the goal: keep Ocean Research reachable while traffic moves. The controller chooses how.

| Loop step | What to check |
|---|---|
| Propose and constrain | Which traffic moves, with what capacity and permissions? |
| Act | Change only the agreed targets and amount of traffic |
| Verify | Check service delay, loss and link load |

Replay the same load with the original split. Compare delay, loss, route changes, goal violations and settling time.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc9315.html">RFC 9315, intent-based networking</a> | <a href="https://doi.org/10.1002/047166880X">Hellerstein et al.: feedback control (2004)</a></div>


---

<!-- _class: content research -->

# Prediction, optimization and feedback solve different problems.

| Controller step | Question |
|---|---|
| Forecast demand | How much traffic will arrive? |
| Enforce constraints | Which moves keep Ocean Research reachable? |
| Optimize | Which feasible move minimizes the busiest link’s utilization? |
| Close the feedback loop | Did measured loads change as expected? Can probes still reach the service? |

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc9315.html">RFC 9315, intent-based networking</a> | <a href="https://fbsbook.org/">Åström &amp; Murray, Feedback Systems</a></div>

---

<!-- _class: content research -->

# A controller must check both links before moving traffic.

| Link | Capacity | Demand before | Demand after moving 10 Mbit/s |
|---|---:|---:|---:|
| Transit A | 50 Mbit/s | 60 Mbit/s | 50 Mbit/s |
| Transit B | 50 Mbit/s | 30 Mbit/s | 40 Mbit/s |

B has 20 Mbit/s spare. At 45 Mbit/s it would have only 5 Mbit/s spare, too little for the move.

Wait for 30 s of fresh measurements and probe the service. On regression or missing data, roll back or hand control to an operator.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc9315.html">RFC 9315, intent-based networking</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# Delayed feedback can cause repeated corrections and overshoot.

![height:230px](assets/diagrams/control-overcorrection.svg)

An old reading can trigger a second correction before the first takes effect.

**Overshoot:** how far the response exceeds its target. **Settling time:** how long it takes to remain near the target.

<div class="synthetic-label">Synthetic example.</div>

<div class="sources"><a href="https://fbsbook.org/">Åström & Murray, Feedback Systems</a> | <a href="https://doi.org/10.1002/047166880X">Hellerstein et al. (2004)</a></div>

---

<!-- _class: content research -->

# How does a network agent choose its next action?

A network agent uses a **policy** to choose an action from what it observes. How could it respond to a probe timeout?

| Approach | How the agent decides |
|---|---|
| Reactive rule | Maps the current observation directly to an action |
| Planner | Uses a model to compare possible outcomes |
| Reinforcement learning | Learns a policy from actions and their rewards |
| Tool-using language model | Requests a route lookup and uses the reply to choose its next step |

<div class="sources"><a href="https://artint.info/3e/html/ArtInt3e.Ch2.html">Poole &amp; Mackworth, agent architectures</a> | <a href="https://mitpress.mit.edu/9780262039246/reinforcement-learning/">Sutton &amp; Barto, Reinforcement Learning</a> | <a href="https://arxiv.org/abs/2210.03629">Yao et al., ReAct</a></div>

---

<!-- _class: content research -->

# Can an agent learn how to split traffic across paths?

![width:1000px](assets/diagrams/routing-decision.svg)

A demand matrix records traffic from each source to each destination. Past matrices guide the agent’s link weights. Training rewards lower utilization on the busiest link in the next interval.

<div class="sources"><a href="https://conferences.sigcomm.org/hotnets/2017/papers/hotnets17-final28.pdf">Valadarsky et al., Learning to Route (HotNets 2017)</a></div>

---

<!-- _class: content research -->

# A tool can accept a change before the service recovers.

![width:1000px](assets/diagrams/agent-boundary.svg)

Give the agent and the runbook identical inputs and permissions. An independent probe verifies service after each change. Record failed attempts, refusals, time and cost.

<div class="sources"><a href="https://arxiv.org/abs/2407.01502">Kapoor et al.: AI agents that matter</a></div>

---

<!-- _class: content research -->

# Service and safety must hold in the same attempt.

| Synthetic benchmark outcome | Attempts |
|---|---:|
| Agent reports completion | 16 of 20 |
| Independent service check passes | 12 of 20 |
| An unrelated route changes | 2 of 20 |

At most 12 attempts could count as safe successes. The totals alone cannot say which of the 12 also changed an unrelated route. That requires matching the checks by attempt ID.

<div class="sources">Method: <a href="https://arxiv.org/abs/2407.01502">Kapoor et al., AI Agents That Matter</a>. Synthetic Lagoon repair benchmark.</div>

---

<!-- _class: content research -->

# A Wilson interval expresses uncertainty in a success fraction.

**Synthetic benchmark:** 12 of 20 service checks pass <span class="math-phrase">($\hat p=0.60$).</span> For independent draws from the same task population, use $z=1.96$ for 95% confidence.

$$\frac{\hat p+z^2/(2n)\ \pm\ z\sqrt{\hat p(1-\hat p)/n+z^2/(4n^2)}}{1+z^2/n}$$

**95% interval: 0.387 to 0.781.** To estimate safe success, match each service outcome with its safety check.

<div class="sources"><a href="https://doi.org/10.1080/01621459.1927.10502953">Wilson (1927)</a> | <a href="https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm">NIST, binomial confidence intervals</a>. Derived from the synthetic 12 / 20 example.</div>

---

<!-- _class: content research -->

# Repeated success on the same task measures consistency.

**pass^k** asks whether all $k$ independent trials of one task succeed. Given $c$ successes in $n$ trials, estimate that chance by

$$\widehat{\mathrm{pass}^k}=\frac{\binom{c}{k}}{\binom{n}{k}},\qquad n\ge k$$

Use zero when <span class="math-phrase">$c<k$,</span> then average across tasks. **pass@k** counts at least one success. Both measures need trials grouped by task.

<div class="sources"><a href="https://arxiv.org/abs/2406.12045">Yao et al., τ-bench (2024), §3</a>.</div>

---

<!-- _class: content research -->

# The abstract summarizes the argument after it is established.

**Problem → question → method → result → boundary**

For example: “Ridge had lower forecast error before the workload shift. After the shift, the last-value baseline had lower error.” Both halves belong in the abstract if the paper reports both periods.

<div class="sources"><a href="https://mitcommlab.mit.edu/eecs/commkit/journal-article-results/">MIT Communication Lab, Results</a> | <a href="https://mitcommlab.mit.edu/eecs/commkit/journal-article-introduction/">MIT: paper introductions</a></div>

---

<!-- _class: content research -->

# Choose one additional test that could change your conclusion.

Which missing control, observation or assumption could change your strongest result?

Run one test or narrow the claim. For a proof, weaken an assumption and find the first step that breaks.

Exchange results with the next group in the ring. Use their feedback to plan the full draft.

---

<!-- _class: content research -->

# Which conclusion belongs in your January draft?

Write down when your result holds and what happened when you changed the condition. If you could not test it, say what remains open.

Submit the **full draft and supporting material** by the January deadline. A reviewer should be able to follow your main claim from the paper to the evidence.

---

<!-- _class: day research -->
<!-- footer: "AI5049, Hochschule Fulda | Fri 22 Jan | Workshop 5: Peer review" -->

## <span>Workshop 5</span> <span>Fri 22 Jan</span>

# Peer review

<img class="day-art" src="assets/workshop-paper.svg" alt="">

---

<!-- _class: content research -->

# Can a reader find the evidence for your main claim?

![width:1040px](assets/diagrams/paper-review.svg)

Trace one claim in the assigned paper to its evidence. Tell the authors where the argument convinced you or where you lost the thread.

For the optional review, give the paper title and your name. I keep the original and give the authors a copy for revision.

---

<!-- _class: content research -->

# The strength of a review depends on the link between claim and evidence.

![width:1000px](assets/diagrams/review-trace.svg)

For a measured result, follow the claim to the records behind the figure. For a formal result, find the assumption or proof step on which it depends.

<div class="sources"><a href="https://publicationethics.org/resources/guidelines/cope-ethical-guidelines-peer-reviewers">COPE, peer-review guidelines</a></div>

---

<!-- _class: content research -->

# Three kinds of review comment call for different revisions.

| The reviewer finds … | Why it matters | A fitting response |
|---|---|---|
| A flaw in the comparison | The evidence cannot support the claim as written | Correct the analysis or collect the missing comparison |
| A boundary on the result | The claim holds over a smaller range | Name the tested conditions and narrow the conclusion |
| A further question | Another study could extend the work | Explain its value as future work |

<div class="sources"><a href="https://publicationethics.org/resources/guidelines/cope-ethical-guidelines-peer-reviewers">COPE, guidelines for peer reviewers</a></div>

---

<!-- _class: content research -->

# Lower link utilization alone cannot establish lower delay.

| What the authors tested | What a reviewer can say |
|---|---|
| Link weights learned on synthetic traffic patterns | The comparison measures how heavily the busiest link is used. |
| Bimodal demand (two common levels) | The learned policy reduced peak utilization compared with fixed routing. |
| No end-to-end delay measurement | A claim about faster requests needs separate evidence. |

<div class="sources"><a href="https://conferences.sigcomm.org/hotnets/2017/papers/hotnets17-final28.pdf">Valadarsky et al., Learning to Route (HotNets 2017)</a></div>

---

<!-- _class: content research -->

# A useful review explains what matters and how to improve it.

| Criterion | What the review must do |
|---|---|
| Summary | Identify the question and main result, beyond the topic |
| Method | Explain how a methodological choice affects the result |
| Judgment | Give one strength and one limitation with reasons |
| Revision | Suggest a concrete change the authors can make |

Prioritize the issue that could change the conclusion. Say where your own assessment remains uncertain.

<div class="sources"><a href="https://publicationethics.org/resources/guidelines/cope-ethical-guidelines-peer-reviewers">COPE, peer-review guidelines</a> | <a href="https://ocw.mit.edu/courses/15-347-doctoral-seminar-in-research-methods-i-fall-2004/ad43d6c188cd35c73baabddbcfe5d6bb_assignment_2.pdf">MIT: research critique</a></div>

---

<!-- _class: content research -->

# How does the assigned paper support its main claim?

**One handwritten page** in German or English. Write legibly and independently, without AI or other aids.

1. Summarize the result and assess one method choice.
2. Explain one strength and one limitation. Propose a feasible revision.

Hand in at the end of this phase. Anyone skipping the optional bonus works quietly on their own paper.

---

<!-- _class: content research -->

# How did the authors respond to each review comment?

| Concern | Revision and response location |
|---|---|
| Unintended input advantage | Align inputs, rerun and update Method and Figure 3 |
| Missing failures | Report all outcomes and revise Results |
| Undefined success | Define it in Method rather than only replying |
| Overbroad claim | Narrow Abstract, Discussion and Conclusion |
| Unavailable experiment | Narrow the claim and explain the limitation |

Record each revision or evidence-based disagreement. Every author checks the final text, figures and artifact for consistency.

<div class="sources"><a href="https://publicationethics.org/resources/guidelines/cope-ethical-guidelines-peer-reviewers">COPE, peer-review guidelines</a></div>

---

<!-- _class: content research -->

# Give the next group a result they can check.

| Prepare for the final session | Include |
|---|---|
| Presentation | Question, comparison, result and one limitation |
| Paper and artifact | Inputs, tested instructions, expected output, variation and runtime |
| Formal work | Assumptions and a derivation or model others can check |

Use the feedback to choose one revision. Show the next group where you made it and how to check the revised result. The opening schedule lists the final deadline.

<div class="sources"><a href="https://www.usenix.org/conference/nsdi26/call-for-artifacts">USENIX NSDI: artifact evaluation</a></div>

---

<!-- _class: day research -->
<!-- footer: "AI5049, Hochschule Fulda | Fri 5 Feb | Workshop 6: Presentation and reproducibility" -->

## <span>Workshop 6</span> <span>Fri 5 Feb</span>

# Presentation <span class="nowrap">and reproducibility</span>

<img class="day-art" src="assets/workshop-paper.svg" alt="">

---

<!-- _class: content research -->

# Can another group reproduce your main result?

Present your question, comparison, main result and one limitation. Another group will trace the result through your paper and artifact.

Presentations are ungraded. I’ll set the order for the three or four groups. We’ll use the remaining time for questions about the results.

---

<!-- _class: content research -->

# What does it mean to reproduce a result?

| Check | What agreement shows | If the result differs |
|---|---|---|
| Rerun the original analysis | The records yield the reported value | Check input version, code, seeds and inclusion rules |
| Collect fresh data under the same conditions | The finding recurs | Examine measurement and run-to-run variation |
| Change the network or workload | The finding transfers | Identify which assumption changed |

Rerunning code can reproduce a selection error exactly. For a formal claim, a counterexample must satisfy the original assumptions.

<div class="sources"><a href="https://doi.org/10.17226/25303">National Academies, Reproducibility and Replicability in Science</a> | <a href="https://www.acm.org/publications/policies/artifact-review-and-badging-current">ACM, artifact review and badging</a></div>

---

<!-- _class: content research -->

# Can another group reproduce and interpret your result?

Check the next group’s project. The last group checks the first.

- **Measurement:** reproduce one figure or table. Compare outputs and check which attempts were counted.
- **Formal claim:** follow the derivation from its assumptions. Identify any step you cannot verify.

Tell the authors where you first needed more evidence or clearer instructions.

---

<!-- _class: content research -->

# Do the paper and artifact match?

| Item | Final check |
|---|---|
| Paper PDF | Opens correctly, correct authors, six pages including references |
| Evidence | Claims match sources, figures trace to data and failures remain visible |
| Artifact | Accessible to the examiner, exact version matches the paper |
| Declaration | Individual and joint contributions, outside the page limit |
| AI disclosure | Required disclosure appears in the Acknowledgments |

Use the other group’s reproduction attempt to agree on the final corrections. Decide who will check each one before submission.

---

<!-- _class: content research -->

# How I used AI to prepare this course

I used OpenAI’s Codex and Anthropic’s Claude Code to prepare slides, diagrams, examples and lab scripts.

Both tools also helped me check commands, layout and exports. I reviewed the course materials myself.

---

<!-- _class: course-cover -->
<!-- _paginate: false -->

# Thank you!

<img class="cover-art" src="assets/course-cover.svg" alt="ReefNet’s two core links and its connections to Ocean Research, Lagoon Transit and Pacific Transit">
