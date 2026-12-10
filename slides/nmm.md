---
marp: true
theme: default
paginate: true
footer: "Mon 12 Oct | Course introduction"
size: 16:9
lang: en
title: Network Management and Monitoring (AI5049)
description: Course slides for AI5049, winter semester 2026/27, Hochschule Fulda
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

<!-- _class: course-cover -->
<!-- _paginate: false -->
<!-- _footer: "Mon 12 Oct | Course introduction" -->

<img class="band" src="assets/band-cover.svg" alt="">

# <span>Network Management</span> <span>and Monitoring</span>

<p class="cover-sub"><span>AI5049, winter semester 2026/27</span></p>

<img class="logo" src="theme/hs-fulda-logo.svg" alt="Hochschule Fulda">

<p class="cover-author">Lucas Immanuel Nickel<br>Department of Applied Computer Science</p>

---

<!-- _class: content core -->

# About me

Lucas Immanuel Nickel

- Network Operations Engineer at DE-CIX
- Research Associate at Fulda University of Applied Sciences
- M.Sc. Applied Computer Science, research stay at the University of Toronto

---

<!-- _class: content core -->

# From which networks is the service reachable?

Picture the Day 2 lab: a user at Lagoon reports that the Ocean Research web service is unreachable.

| Question | How we test it |
|---|---|
| Does the host reply? | Ping its IPv4 and IPv6 addresses from Lagoon and Pacific. |
| Does the web service respond? | Repeat the comparison with HTTP. |
| Does the affected upstream have a route to the service? | Compare the prefix ReefNet advertises with the route the upstream installs. |

ReefNet is the Internet service provider (ISP) between the probes and Ocean Research.

---

<!-- _class: content core -->

# Who is who in ReefNet?

![width:1040px](assets/diagrams/reefnet-overview.svg)

- ReefNet (AS 65000): the provider we operate.
- Customer Ocean Research (AS 65010) runs `data.oceanresearch.test`.
- Transit: Lagoon (AS 65100) and Pacific (AS 65200).
- One probe per provider tests from outside. BOB1 = this lab site.

---

<!-- _class: content core -->

# Network management keeps a network doing what its operators intend.

Network management covers the operation, administration, maintenance and provisioning of networks.

| Activity | Question | In this course |
|---|---|---|
| Provision | Which configuration should the network run? | Day 2: inventory and change |
| Operate | Does it run as intended? | Day 1: follow a request. Day 3: monitoring |
| Maintain | How do we repair and change it safely? | Day 2: repair, commit and rollback |
| Administer | Who may change what, and how is it recorded? | Day 2: access and audit |

Monitoring observes the running state. Management also decides and acts on it.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc6632.html">RFC 6632, overview of IETF network management standards</a></div>

---

<!-- _class: content calendar -->

# Three lab days on ReefNet

Winter semester 2026/27

| Date | Time | Topic |
|---|---|---|
| Mon 12 Oct | 13:45–17:00 | Networking 101 |
| Tue 13 Oct | 08:45–15:15 | Operations, automation and incidents |
| Wed 14 Oct | 08:45–15:15 | Monitoring and observability |

One story runs through the three days: on Day 1 a request reaches Ocean Research, on Day 2 it fails and you repair it, on Day 3 you learn to notice the next failure first.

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
| Fri 11 Dec | Robustness and automation |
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

Each team of 3–4 answers one question and explains what it compares and why.

| Submit | Requirement |
|---|---|
| Paper | English, IEEE two-column, six pages including references |
| Artifact | Reproducible evidence |
| Declaration | Contributions, outside the page limit |

Group selection: **Mon 12 Oct, 13:45 → Fri 27 Nov, 23:59**. Nominate one contact person.

<div class="sources"><a href="https://conferences.ieeeauthorcenter.ieee.org/write-your-paper/authoring-tools-and-templates/">IEEE paper templates</a></div>

---

<!-- _class: content core -->

# Six workshops take one question to a checked result.

| Workshop | Step of your project | You leave with |
|---|---|---|
| 1 Questions and sources | Turn a topic into a question | A question and the work it builds on |
| 2 Experimental design | Plan how to answer it | A design and a pilot |
| 3 Analysis | Turn data into a claim | A result with its uncertainty |
| 4 Robustness | Test which conditions break the claim | A full draft |
| 5 Peer review | Let others check the argument | Reviews and a revision plan |
| 6 Reproducibility | Let others check the evidence | The final paper and artifact |

The slides follow one ReefNet study through all six steps: does probing detect every outage of 5 s or longer?

---

<!-- _class: content core -->

# Projects require an original investigation within the course scope.

Study network operation, automation or monitoring with **original empirical, technical or formal work**.

A literature review alone is not enough.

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

Report results that contradict your hypothesis in the paper.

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

In class, no make-up date.

One qualifying review improves the individual grade by one step, e.g. 2.3 → 2.0. Best possible grade: 1.0. Failing grades remain unchanged.

One page, legibly handwritten, German or English. Work independently. **No AI or other aids.**

For recognized accommodations, contact the lecturer early.

---

<!-- _class: day core -->
<!-- footer: "Mon 12 Oct | Day 1: Networking" -->

## <span>Day 1</span> <span>Mon 12 Oct</span>

# <span>Networking</span>

<img class="band" src="assets/band-session.svg" alt="">

---

<!-- _class: content core bridge -->

# Today you follow one request from Lagoon to Ocean Research and back.

By tonight you can check each step a request needs.

1. Name to address
2. First hop at Lagoon
3. Route across providers
4. Connection and return path

---

<!-- _class: content core -->

# What must happen before Lagoon sees the page?

![width:1040px](assets/diagrams/request-network.svg)

The probe at Lagoon requests `data.oceanresearch.test`. We follow this one request.

Five steps: address for the name · first hop · route through every network · connection · route back

Lab addresses and values come from ReefNet unless marked otherwise.

---

<!-- _class: content core -->

# Five layers split the work of delivering a request.

| Layer | Job | Unit | Identifier | In our request |
|---|---|---|---|---|
| Application | Exchange meaning | Message | Name, URL | DNS, HTTP |
| Transport | Connect two programs | Segment, datagram | Port | TCP, UDP |
| Network | Deliver across networks | Packet | IP address | IPv4, IPv6 |
| Link | Deliver across one link | Frame | MAC address | Ethernet |
| Physical | Move bits | Signal | Port, cable | Copper, fiber |

Each layer relies on the one below and ignores the details above. Test bottom-up: a broken link also breaks every layer above it.

---

<!-- _class: content core -->

# Each layer carries the data of the layer above it.

![width:1040px](assets/diagrams/dns-encapsulation.svg)

A DNS (Domain Name System) query is wrapped in UDP or TCP, then IP, then Ethernet.

Ethernet crosses one link; the destination unwraps the layers.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc768.html">RFC 768, UDP</a> | <a href="https://www.rfc-editor.org/rfc/rfc9293.html">RFC 9293, TCP</a></div>

---

<!-- _class: content core -->

# Which address belongs to data.oceanresearch.test?

Step 1 of 5: an address for the name.

![width:940px](assets/diagrams/dns-resolution.svg)

- A recursive resolver follows DNS referrals.
- TTL: how long an answer may be reused.
- A = IPv4, AAAA = IPv6. Our probe asks Ocean Research directly.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc1034.html">DNS: RFC 1034</a> | <a href="https://www.rfc-editor.org/rfc/rfc3596.html">AAAA: RFC 3596</a></div>

---

<!-- _class: content core -->

# IP addresses name interfaces, prefixes name networks.

| | IPv4 | IPv6 |
|---|---|---|
| Length | 32 bits | 128 bits |
| Written as | `198.51.100.10` | `2001:db8:100::10` |
| Network prefix | `198.51.100.0/24` | `2001:db8:100::/48` |
| Next-hop MAC lookup | ARP | Neighbor Discovery |

The number after the slash counts the bits that name the network. The remaining bits number the hosts inside it. ReefNet runs both families side by side.

---

<!-- _class: content core -->

# Is the service in Lagoon's own network?

Step 2 of 5: a first hop.

![width:1040px](assets/diagrams/local-remote.svg)

- /25: seven host bits, 128 addresses. Lagoon’s prefix spans 203.0.113.0 to .127.
- For .42 the probe looks up the destination’s MAC address.
- For 198.51.100.10 it looks up the gateway’s MAC address.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc1812.html">RFC 1812, IPv4 routing</a></div>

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

- Learn: source MAC on the ingress port.
- Known destination: forward to the learned port.
- Unknown destination: flood to eligible ports in the broadcast domain.

<div class="sources"><a href="https://1.ieee802.org/maintenance/802-1q-2022-rev/">IEEE 802.1Q, Bridges and Bridged Networks</a></div>

---

<!-- _class: content core -->

# Which next hop does the router choose?


Destination: **198.51.100.200**. Example Forwarding Information Base (FIB):

| Prefix | Next hop |
|---|---|
| `0.0.0.0/0` | `10.0.0.1` |
| `198.51.100.0/24` | `10.0.0.2` |
| **`198.51.100.128/25`** | **`10.0.0.3`** |

All three prefixes match .200. The /25 fixes the most address bits, so the router forwards this packet to 10.0.0.3.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc1812.html">RFC 1812, IPv4 routing</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content core -->

# Routers change link headers while forwarding the IP packet.

![width:1040px](assets/diagrams/router-forwarding.svg)

The destination IP identifies the Ocean Research host. The router finds the next hop and writes its Ethernet address (MAC address) into a new frame for that link.

<div class="sources"><a href="https://standards.ieee.org/ieee/802.3/10422/">IEEE 802.3-2022, Ethernet</a> | <a href="https://www.rfc-editor.org/rfc/rfc1812.html">RFC 1812, IPv4 routing</a> | <a href="https://www.rfc-editor.org/rfc/rfc8200.html">IPv6: RFC 8200</a> | <a href="https://www.rfc-editor.org/rfc/rfc791.html">IPv4: RFC 791</a></div>

---

<!-- _class: content core -->

# Where do these routes come from?

Step 3 of 5: a route through every network.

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



---

<!-- _class: content core -->

# An autonomous system presents an external routing policy.

![width:1040px](assets/diagrams/as-domains.svg)

- AS: one administrative routing domain with an external routing policy.
- Inside it, an Interior Gateway Protocol (IGP) finds routes.
- Each network in the figure can contain many routers.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4271.html">RFC 4271, BGP</a></div>

---

<!-- _class: content core -->

# Inside ReefNet OSPF picks the cheapest path; between networks BGP picks by policy.

| Protocol | Scope | Routers share | In ReefNet |
|---|---|---|---|
| RIP | Inside one AS | Distances to destinations (distance vector) | Not used |
| OSPF, <span class="nowrap">IS-IS</span> | Inside one AS | Descriptions of every link (link state) | OSPF between the edge routers |
| BGP | Between ASes, and inside with iBGP | Prefixes with AS paths and policy (path vector) | To the customer and both providers |

Inside an AS, the shortest path usually wins. Between ASes, business policy decides first.

---

<!-- _class: content core -->

# OSPF calculates least-cost paths from a shared topology.

<div class="figure-explanation">
<img src="assets/diagrams/igp-costs.svg" alt="Example: A reaches D through B at cost 2 rather than through C at cost 7.">
<div>
<p>Dijkstra minimizes the summed link cost.<br>Via B: <strong>1 + 1 = 2</strong>. Via C: 5 + 2 = 7.</p>
<p>ReefNet: OSPFv2 for IPv4, OSPFv3 for IPv6 loopbacks.</p>
<p>Per version: two full adjacencies to one neighbor over two core links.</p>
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

BGP (Border Gateway Protocol) is a **path-vector protocol**: each advertised prefix carries attributes such as the AS path.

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

- **AFI** (Address Family Identifier): e.g. IPv4 or IPv6.
- **SAFI** (Subsequent Address Family Identifier): e.g. unicast.

| In ReefNet | Routes to destinations such as |
|---|---|
| `ipv4-unicast` | `198.51.100.0/24` |
| `ipv6-unicast` | `2001:db8:100::/48` |

Read the peer address and the AFI/SAFI column separately. The peer address identifies the session endpoint. AFI/SAFI identifies the routes it can carry.

Each family is switched on and filtered separately.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4760.html">Multiprotocol BGP: RFC 4760</a></div>

---

<!-- _class: content core -->

# Local policy can favor a longer BGP path.

For comparable routes:

1. Apply local policy.
2. Prefer higher local preference, a value the operator assigns inside its own AS.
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

# Transit reaches the whole Internet; peering reaches only the peer and its customers.

| | Transit | Peering |
|---|---|---|
| Reachability | Provider carries customer traffic to other networks | Peers exchange routes for their own networks and their customers |
| Agreement | Customer pays provider | Often settlement-free |

An **Internet exchange point (IXP)** connects networks for peering. Two peers can reach each other’s customers there. Reaching a third network requires a route to it.

Lagoon and Pacific are ReefNet's transit providers.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc7908.html">RFC 7908, route leaks</a></div>

---

<!-- _class: content core -->

# Registries allocate address space to networks.

Who decides that Ocean Research may use `198.51.100.0/24`?

![width:1040px](assets/diagrams/address-hierarchy.svg)

- IANA → regional Internet registries (RIRs) → networks
- Registries decide who may use a prefix; routing decides where packets go.
- ReefNet uses documentation prefixes.

<div class="sources"><a href="https://www.iana.org/numbers">IANA, Number Resources</a></div>

---

<!-- _class: content core -->

# Which transport carries the request?

Step 4 of 5: a connection.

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

# A reply needs its own route back to the client.

Step 5 of 5: a route back.

![width:1040px](assets/diagrams/response-path.svg)

The service performs its own route lookup for the reply. Its path may differ from the request path, so check both directions when only one probe fails.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc1812.html">RFC 1812, IPv4 routing</a></div>

---

<!-- _class: content core -->

# What does the network report when delivery fails?

| Message | Meaning |
|---|---|
| Echo Request / Reply | Ping |
| Destination Unreachable | Cannot deliver |
| Time Exceeded | TTL / Hop Limit expired |
| Packet Too Big (IPv6) | Exceeds link MTU |

- ICMP (Internet Control Message Protocol) carries these messages.
- MTU (maximum transmission unit): the largest packet a link carries.
- TTL here counts remaining hops; unrelated to the DNS TTL.
- A ping reply shows the host is reachable; test HTTP separately.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc4443.html">ICMPv6: RFC 4443</a> | <a href="https://www.rfc-editor.org/rfc/rfc792.html">ICMP: RFC 792</a></div>

---

<!-- _class: content core -->

# Traceroute reveals responding hops by expiring packet lifetimes.

![width:1040px](assets/diagrams/traceroute-ttl.svg)

- Probes with increasing TTL (IPv4) or Hop Limit (IPv6)
- Where the value expires, a router can return ICMP Time Exceeded.
- A missing reply alone does not identify a forwarding failure.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc1812.html">RFC 1812, IPv4 routing</a></div>

---

<!-- _class: content core -->

# Why can a handshake succeed and a download hang?

![width:900px](assets/diagrams/pmtud-sequence.svg)

IPv6 routers cannot fragment a packet. Links must carry at least 1,280 bytes.

If Packet Too Big is blocked, a handshake may succeed and a larger transfer hang. Limiting TCP segment size helps TCP alone. UDP and QUIC still need path-MTU discovery.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc8200.html">IPv6: RFC 8200</a> | <a href="https://www.rfc-editor.org/rfc/rfc4890.html">ICMPv6 filtering: RFC 4890</a> | <a href="https://www.rfc-editor.org/rfc/rfc8201.html">PMTUD: RFC 8201</a></div>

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

Start at the Lagoon probe; target `data.oceanresearch.test`. **60 minutes**, in WSL:
```bash
cd ~;
git clone https://github.com/Stinktopf/network-management-and-monitoring.git;
cd network-management-and-monitoring;
make setup;
make networking;
make task;
```

- `make setup` ends with READY FOR CLASS.
- Check DNS and HTTP, sketch the packet path. Compare with Pacific, repeat over IPv6.

[Exercise overview](https://github.com/Stinktopf/network-management-and-monitoring#exercises)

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

You can now check each step a request depends on. Tomorrow something breaks.

---

<!-- _class: day core -->
<!-- footer: "Tue 13 Oct | Day 2: Operations and automation" -->

## <span>Day 2</span> <span>Tue 13 Oct</span>

# <span>Operations</span> <span>and automation</span>

<img class="band" src="assets/band-session.svg" alt="">

---

<!-- _class: content core bridge -->

# Today you find and repair a fault, first by hand, then through an API.

Yesterday every check passed. Today one fails, and you find out why.

1. Narrow down the fault
2. Repair it by hand
3. Repeat it through an API
4. Make changes safe

---

<!-- _class: content core -->

# Where do you start when a user at Lagoon reports that the Ocean Research site is down?

1. Compare both probes and address families. Follow the customer prefix until you find where it disappears.
2. Repair the fault in the CLI. Recreate it for the repair through gNMI, the router's management API. Test the service after each repair.
3. In the operator cases, look for how engineers reached routers during a backbone outage.

Lab addresses and values come from ReefNet unless marked otherwise.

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

# The failure affects one path and one address family.

![width:1040px](assets/diagrams/incident-scope.svg)

Only Lagoon IPv4 fails to reach Ocean Research. Lagoon IPv6 and both Pacific checks work. Follow the missing IPv4 route toward Lagoon.

---

<!-- _class: content core -->

# A route can be configured, selected by BGP and still missing from forwarding.

Before you search: which part of the router could drop the route?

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

Compare the IPv4 prefix in BGP and the route table. Its active next hop is 192.0.2.0 on <code class="nowrap">ethernet-1/1.0</code>. The IPv6 BGP entry is a separate control.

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
| Lagoon IPv4 fails, the other three checks work | The failure is specific to one path and family |
| Sessions are up and Edge 01 has the prefix | Receipt and adjacency are working |
| Edge 01 omits the prefix toward Lagoon | Investigate export selection at that boundary |

Which export policy applies to the Lagoon group? Find it before you change anything.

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

# ReefNet also exports a provider route to another provider.

While checking the exports, we found a second problem that the probes did not show.

edge01 advertises to Lagoon Transit (`192.0.2.2`):

| Prefix | AS path | Learned from | Usual commercial export policy |
|---|---|---|---|
| `198.51.100.0/24` | 65000 65010 | customer Ocean Research | send to everyone |
| `203.0.113.128/25` | 65000 65200 | provider Pacific Transit | **customers only** |

During the fault, Lagoon received only the Pacific route. ReefNet’s `match protocol bgp` accepts it for export. Lagoon can therefore send Pacific-bound traffic through ReefNet.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc7908.html">Route leaks: RFC 7908</a></div>

---

<!-- _class: content core bridge -->

# What if the fault you fixed by hand sits on fifty routers?

To repeat a fix safely, we need three things.

1. <span class="was">One router, by hand</span>
2. Inventory: which router?
3. API: change it
4. Check: did it work?

---

<!-- _class: content core -->

# A network has a documented state and a running state.

| View | What it tells us about Lagoon |
|---|---|
| Inventory database (NetBox) | Which handoff should connect the two networks |
| Router | Which next hop this router selects for the prefix |
| Measurement dashboards (Grafana) | When the interface last changed state |
| External probe | Whether a request actually completed from Lagoon |

The cable can be documented and the port up while the customer route is missing. The probe can test reachability from Lagoon.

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

# CLI scripts parse text; NETCONF and gNMI return typed data.

| Layer | Mechanism | ReefNet support |
|---|---|---|
| CLI | Netmiko over SSH | SR Linux CLI |
| Model | Native YANG and OpenConfig | `srl_nokia-*` and OpenConfig |
| Protocol | NETCONF, RESTCONF, gNMI | NETCONF 830, gNMI 57400, no RESTCONF |

- CLI tools parse the device's text output.
- Model-driven clients exchange typed data via NETCONF or gNMI (gRPC Network Management Interface).
- YANG: a language for typed configuration and state.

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

<!-- _class: content core bridge -->

# What breaks when a software update changes the text the Netmiko check reads?

The text check fails silently. YANG gives every value a typed path; in the lab we use it through gNMI.

1. <span class="was">Netmiko reads text</span>
2. YANG describes the data
3. NETCONF commits changes
4. gNMI reads and writes paths

---

<!-- _class: content core -->

# YANG defines the structure and types of management data.

![width:1040px](assets/diagrams/yang-tree.svg)

- YANG organizes data as a tree; the interface name selects a list entry.
- Typed leaves: boolean for enabled, unsigned integer for MTU.
- The client can reject invalid values locally.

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

Most networks run routers from several vendors. Can one script read them all?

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

- Where supported, the change applies with a confirmation deadline.
- No confirmation in time: the device reverts the change.
- Verify service before confirming. Test the fallback before maintenance.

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

- A Method of Procedure (MOP) names steps, checks and the recovery owner.
- Test one router first.
- Continue only after a service check, with a stop condition and a working rollback.

<div class="sources"><a href="https://sre.google/workbook/canarying-releases/">Google SRE Workbook, Canarying Releases</a></div>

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

<!-- _class: content core bridge -->

# What makes a repair that worked on one router safe on many?

You must be able to stop, repeat, undo and trace it.

1. Stop: staged rollout
2. Repeat: idempotent change
3. Undo: approved baseline
4. Trace: audit trail

---

<!-- _class: content core -->

# A staged rollout limits the reach of a failed change.

![width:1000px](assets/diagrams/fleet-progress.svg)

Check live state. Change one representative router (the **canary**) and verify service before expanding the rollout. Set a stop time and keep rollback reachable if a later device fails.

<div class="sources"><a href="https://sre.google/workbook/canarying-releases/">Google SRE Workbook, Canarying Releases</a></div>

---

<!-- _class: content core -->

# A telemetry collector needs read access.<br>A change service also needs scoped writes.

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

A rollout to five routers, r1 to r5, runs into a timeout. For each router, distinguish a confirmed result from a missing reply. What could go wrong if you retried the whole batch?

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

<div class="sources"><a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">gNMI specification, Set transactions</a>.</div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content core -->

# Restore the approved baseline; use a backup only to recover the exact captured state.

“Restore last Tuesday” does not say which of the two you mean.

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

- Imperative script: sends an edit once.
- GitOps reconciler: keeps comparing with Git; undoes manual edits.
- A probe checks the effect on service.

<div class="sources"><a href="https://opengitops.dev/">OpenGitOps principles</a></div>

---

<!-- _class: content core bridge -->

# Every repair today assumed that you could still reach the router.

Inventory, gNMI and GitOps all use the network you are repairing. In October 2021 Facebook's backbone failed and took remote access with it.

1. Facebook, October 2021
2. Out-of-band access
3. Emergency login
4. Escalation and remote hands

---

<!-- _class: content core -->

# Facebook lost DNS reachability when its backbone failed.

**Facebook, 4 October 2021**

![height:230px](assets/diagrams/facebook-dns-dependencies.svg)

- A faulty audit check let a command disconnect the backbone.
- DNS sites then withdrew their routes.
- No remote access: engineers restored connectivity onsite, services came back gradually.

<div class="sources"><a href="https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/">Meta outage report (2021)</a> | <a href="https://www.rfc-editor.org/rfc/rfc1958.html#section-3.11">RFC 1958 §3.11</a> | <a href="https://blog.cloudflare.com/october-2021-facebook-outage/">Observed impact</a></div>

---

<!-- _class: content core -->

# Recovery access must survive a production-network failure.

![width:800px](assets/diagrams/oob-console-path.svg)

- **In-band management** uses the production network.
- **Out-of-band management** provides separate device or console access.

Check shared power, fiber, DNS and authentication dependencies. Test login and repair while the production path is unavailable.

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

NOC: network operations centre, staffed around the clock. SLA: service level agreement with the customer (Day 3).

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

<!-- _class: content core bridge -->

# Two more failures that no check of a single router would have caught.

The cause sat outside the router you would check first: a maintenance job, a cable below IP.

1. A maintenance job cuts redundancy
2. A cable fault below IP
3. FCAPS: five management tasks

---

<!-- _class: content core -->

# One maintenance job removed redundant paths.

**Google Cloud, 1 September 2026, us-central1**

![height:200px](assets/diagrams/shared-maintenance.svg)

- Incompatible optics, no per-router checks: all affected paths offline within 13 minutes.
- Parts of us-central1-b and us-central1-f lost connectivity.
- Recovery: divert traffic, restore the optics, check each link.

<div class="sources"><a href="https://status.cloud.google.com/incidents/J5ia5t9p3g9Q5Wi7r8Ev">Google Cloud report (Sep 2026)</a></div>

---

<!-- _class: content core -->

# Cable failures can alter delay below the IP layer.

**Baltic Sea cable cuts, 17–18 November 2024**

![height:200px](assets/diagrams/hidden-underlay.svg)

- 2,141 Germany–Finland probe pairs; 21.5% kept the same IP path.
- Of those, 5.2% slowed by at least 3 ms; loss did not increase.
- A change below IP could explain the delay.

<div class="sources"><a href="https://labs.ripe.net/author/emileaben/a-deep-dive-into-the-baltic-sea-cable-cuts/">RIPE Labs: Baltic Sea (2024)</a></div>

---

<!-- _class: content core -->

# FCAPS separates five management responsibilities.

- **Fault**: detect, isolate and recover
- **Configuration**: control intended state
- **Accounting**: attribute resource use
- **Performance**: measure service and capacity
- **Security**: control access and change

Today: a Fault (customer IPv4 service unreachable from Lagoon) caused by a Configuration change (group override).

Tomorrow we ask how ReefNet could have noticed the fault before a user reported it.

<div class="sources"><a href="https://www.itu.int/rec/T-REC-X.700-199209-I/en">ITU-T X.700, management framework</a></div>

---

<!-- _class: day core -->
<!-- footer: "Wed 14 Oct | Day 3: Monitoring and observability" -->

## <span>Day 3</span> <span>Wed 14 Oct</span>

# <span>Monitoring</span> <span>and observability</span>

<img class="band" src="assets/band-session.svg" alt="">

---

<!-- _class: content core -->

# Today ReefNet detects the Lagoon outage before a user reports it.

Start with what a user would notice: does the customer page load before the request times out?

1. Compare HTTP from Lagoon and Pacific over IPv4 and IPv6.
2. Read routing state and interface discards on the affected path.
3. Use a sample alert rule to estimate how long a failure must last to be detected.

Lab values come from ReefNet unless marked otherwise.

---

<!-- _class: content core -->

# Every monitoring signal passes through the same chain.

| Stage | Question | Today |
|---|---|---|
| Measure | What is observed? | Probes, counters, logs and flows |
| Collect | How does it reach the collector? | SNMP, gNMI, syslog and IPFIX |
| Store | Where does the time series live? | Prometheus |
| Query | What does it show? | PromQL and dashboards |
| Alert | Who needs to know? | Rules and alert routing |
| Respond | What do we do? | Incident record and RFO |

A failure at any stage looks like silence. That is why stale data needs its own alert.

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

# Monitoring requirements must be measurable.


ReefNet's requirements for Ocean Research's service, seen from Lagoon:

| Requirement | Reason |
|---|---|
| Detect every outage of **5 s** or longer | Short link and BGP faults hurt the customer |
| At most **20 HTTP requests/s** | The probe must not become the load |
| Stale data **unknown within 10 s** | A silent collector must not look healthy |

---

<!-- _class: content core -->

# Delay measurements depend on their endpoints and reply paths.

![width:1000px](assets/diagrams/traceroute-rtt.svg)

- Round-trip time (RTT) covers both paths and endpoint processing.
- Traceroute replies may take other paths or priorities.
- One slow reply from a router says little about forwarding delay.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc2681.html">RFC 2681, round-trip delay</a> | <a href="https://paris-traceroute.net/">Paris Traceroute paper</a></div>

---

<!-- _class: content core -->

# What does a green probe prove?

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

<!-- _class: content core bridge -->

# A probe shows that Lagoon fails; the router's counters and logs show why.

Probes test from outside. Counters, logs and flows come from inside.

1. SNMP: counters
2. Syslog: events
3. sFlow: traffic
4. gNMI: streams

---

<!-- _class: content core -->

# SNMP separates polling from event notifications.

| Direction | Messages | Port |
|---|---|---|
| Manager to agent | Get, GetNext, GetBulk, Set | UDP 161 |
| Agent to manager | Trap, Inform | UDP 162 |

Simple Network Management Protocol (SNMP):

- GetBulk reads several objects at once.
- Trap: no acknowledgment. Inform: acknowledgment and retries.
- SNMPv2c: clear-text community string. SNMPv3: authentication and encryption.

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

<div class="sources">Sources: <a href="https://www.rfc-editor.org/rfc/rfc3416.html#section-4.2.2">RFC 3416, §§4.2.2–4.2.3</a>, <a href="https://www.rfc-editor.org/rfc/rfc2863.html">RFC 2863, IF-MIB</a>.</div>

<div class="synthetic-label">Synthetic example.</div>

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

# When did the OSPF adjacency on edge01 go down?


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

# Syslog over UDP can lose the event you need.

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

# Which traffic fills the Lagoon link?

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

---

<!-- _class: content core -->

# BOB1 streams gNMI every 1–2 s instead of polling SNMP.

| | SNMP | gNMI |
|---|---|---|
| Data model | MIB, numeric OIDs | YANG, named paths |
| Interface key | `ifIndex`, may change on reload | Interface name |
| Delivery | Polling and notifications | Get and Subscribe |
| Events | Trap, Inform | ON_CHANGE subscription |
| BOB1 | Not provisioned | gNMIc, every 1–2 s |

SNMP polling and streaming telemetry can coexist.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc3416.html">RFC 3416, SNMP operations</a> | <a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">gNMI specification</a></div>

---

<!-- _class: content core -->

# A new telemetry snapshot cannot recover missed history.

![width:1000px](assets/diagrams/gnmi-reconnect-gap.svg)

- Each update names target, path, time and change.
- Reconnecting restores current state; events during the gap may be lost.
- ReefNet samples interfaces every second, BGP/OSPF every two seconds.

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

# Treat a missing sample as unknown, never as zero.

![width:1040px](assets/diagrams/zero-missing-deleted.svg)

Zero is a measured value. A missing sample leaves the state unknown. A deletion removes the object. Substituting zero would make a failed collector look like an idle port.

<div class="sources"><a href="https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md">OpenConfig, gNMI specification</a></div>

---

<!-- _class: content core bridge -->

# Where does the data live, and how do we ask it questions?

Prometheus stores the readings; PromQL and dashboards query them.

1. Prometheus stores series
2. PromQL computes rates
3. Dashboards answer questions
4. Percentiles show long waits

---

<!-- _class: content core -->

# ReefNet collects metrics and logs through separate paths.

![width:1000px](assets/diagrams/reefnet-telemetry.svg)

Prometheus collects and stores metrics, while Loki stores logs and Grafana displays both. Use PromQL at `http://localhost:9090` to inspect the data behind a panel.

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

# A fresh scrape can return an old measurement.

![height:180px](assets/diagrams/telemetry-timestamps.svg)

The ReefNet probe exporter timestamps the start of each check round. This query gives the age of that round in seconds:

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

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a></div>

---

<!-- _class: content core -->

# Counters accumulate events while gauges describe current values.

![width:1040px](assets/diagrams/counter-gauge.svg)

- Counter: accumulates events or bytes, may reset. Rates come from counter differences.
- Gauge: rises or falls, e.g. DNS-check duration. Read it at its observation time.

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

Cardinality is the number of distinct time series. What happens to it if we add this `request_id` label? Where should the identifier go instead?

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

![height:230px](assets/diagrams/counter-reset.svg)

$$\frac{8 \times 31.25\ \mathrm{MB}}{10\ \mathrm{s}}=\frac{8 \times 37.5\ \mathrm{MB}}{12\ \mathrm{s}}=25\ \mathrm{Mbit/s} \qquad \text{across the reset: } \frac{8 \times (0.02-32.25)\ \mathrm{MB}}{10\ \mathrm{s}}=-25.8\ \mathrm{Mbit/s}$$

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
| p99 | The 99th ordered check is 500 ms: the long waits appear |
| Histogram | Two groups, including the five long waits |

ReefNet's `quantile_over_time()` summarizes scraped gauge values, so repeated scrapes of one result can overweight slow probe rounds.

<div class="sources"><a href="https://prometheus.io/docs/concepts/data_model/">Prometheus, data model</a> | <a href="https://prometheus.io/docs/prometheus/latest/querying/functions/#aggregation_over_time">Prometheus: range aggregations</a></div>

---

<!-- _class: content core -->

# A short outage can fall between successive samples.

![width:1000px](assets/diagrams/sampling-phase.svg)

- A 6&nbsp;s outage fits between samples taken every 10&nbsp;s.
- Shift the outage across the diagram: only a check inside it fails.
- Shorter sampling gaps improve detection.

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

Lagoon link: 50&nbsp;Mbit/s, at most 10,000 packets/s. Predict, then measure:

- Which limit comes first at 60&nbsp;Mbit/s?
- And at 75&nbsp;Mbit/s with 1,200-byte datagrams?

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

<!-- _class: content core bridge -->

# Wake someone only when the service has failed for 5&nbsp;s or longer.

Unusual values that leave the service working belong on a dashboard.

1. Page on failed checks
2. Route the alert
3. Measure detection delay
4. Spend the error budget

---

<!-- _class: content core -->

# Page on failed HTTP checks; keep anomaly scores for diagnosis.

| Detector | What makes it fire? |
|---|---|
| Fixed threshold | A value crosses a service or capacity limit |
| Statistical control chart | A running estimate leaves the limits of normal variation |
| Learned anomaly score | A feature combination is unusual compared with training data |

- A scheduled backup can look unusual while HTTP stays healthy.
- A failed HTTP probe can reveal an outage on a quiet link.
- BGP events and discards help explain the page.

<div class="sources"><a href="https://sre.google/sre-book/monitoring-distributed-systems/">SRE book: monitoring</a> | <a href="https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc324.htm">NIST, EWMA control charts</a> | <a href="https://scikit-learn.org/stable/modules/outlier_detection.html">Novelty and outlier detection</a></div>

---

<!-- _class: content core -->

# Alert routing turns related signals into an actionable notification.

![width:1000px](assets/diagrams/alert-path.svg)

- **Grouping** combines related alerts.
- **Inhibition** suppresses alerts explained by another alert.
- A **silence** mutes a planned event.

ReefNet has no Alertmanager to send notifications.

<div class="sources"><a href="https://prometheus.io/docs/alerting/latest/overview/">Prometheus, Alertmanager</a> | <a href="https://prometheus.io/docs/alerting/latest/alertmanager/">Alertmanager</a></div>

---

<!-- _class: content core -->

# A rule that waits 30 s misses every shorter outage.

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

- The rule tests ICMP; `for: 30s` holds the alert until the failure has lasted 30 s.
- A five-second loss of ping replies ends before it fires.
- To monitor the web service, select the HTTP probe.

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

<div class="sources"><a href="https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/">Prometheus: alerting rules</a>. Timing derived from the ReefNet lab settings.</div>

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

# How many failed checks can the service afford in a month?

A **service level indicator (SLI)** measures service. A **service level objective (SLO)** sets its target and time window.

$$SLI=\frac{\text{successful eligible requests}}{\text{all eligible requests}}$$

For 10,000 completed Lagoon IPv4 checks at a 99.9% SLO:

$$10000(1-0.999)=10\text{ allowed failures}$$

Six failures leave four. Report missing checks separately. ReefNet’s `avg_over_time(reefnet_probe_success[1h])` averages scraped probe results.

<div class="sources"><a href="https://sre.google/sre-book/service-level-objectives/">Google SRE, Service Level Objectives</a> | <a href="https://sre.google/workbook/implementing-slos/">Google SRE: implementing SLOs</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content core -->

# An SLA attaches consequences to a service commitment.

**Service Level Agreement (SLA):** promise to a customer, with consequences. An internal SLO can leave margin before the contractual threshold.

| | Ocean Research, example |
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


Burn rate = observed failure fraction / allowed failure fraction. For a 99.9% SLO over 30 days, the allowed fraction is 0.1%. Assumes steady request volume.

<div class="figure-explanation">

![Error budget used over 30 days for burn rates 1, 6 and 14.4](assets/diagrams/burn-rate-budget.svg)

<div>

$$\text{budget used}=\text{burn rate}\times\frac{\text{window}}{30\ \text{d}}$$

| Window | Burn | Used | Action |
|---|---:|---:|---|
| 1 h | 14.4 | 2% | Page |
| 6 h | 6 | 5% | Page |
| 3 d | 1 | 10% | Ticket |

Confirm over a shorter window before acting.

</div>
</div>

<div class="sources"><a href="https://sre.google/workbook/alerting-on-slos/">SRE workbook: alerting on SLOs</a></div>

---

<!-- _class: content core bridge -->

# What happens after the alert fires?

Someone takes over, restores the service and records when the fault was detected and when service returned.

1. Time to detect
2. Time to recover
3. Report: the RFO

---

<!-- _class: content core -->

# Record time to detect and time to recover separately.

![width:1040px](assets/diagrams/incident-intervals.svg)

- Both clocks start at fault onset.
- Detection ends at the first signal, recovery when service returns.
- Acknowledgment: someone takes ownership.

<div class="sources"><a href="https://sre.google/sre-book/service-level-objectives/">Google SRE, Service Level Objectives</a></div>

---

<!-- _class: content core -->

# Each monitoring requirement needs a separate test.

| Requirement | Test |
|---|---|
| Detect every outage of 5 s or longer | Start the HTTP outage at different points between probes |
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
<!-- footer: "Fri 30 Oct | Workshop 1: Questions and sources" -->

## <span>Workshop 1</span> <span>Fri 30 Oct</span>

# <span>Questions</span> <span>and sources</span>

<img class="band" src="assets/band-session.svg" alt="">

---

<!-- _class: content research bridge -->

# The lab days left a question that a dashboard cannot answer.

On Day 3 a 6&nbsp;s outage fell between two samples taken 10&nbsp;s apart. Does probing every second catch every outage of 5&nbsp;s or longer?

1. Explore a network
2. State the question
3. Predict with a hypothesis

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

# A prefix can be visible in RIS and still unreachable from Atlas probes.

![width:1000px](assets/diagrams/public-vantage-points.svg)

RIPE Atlas probes send requests from real networks. RIPE RIS collectors record BGP announcements. A prefix can appear in RIS even when an Atlas probe gets no reply.

<div class="sources"><a href="https://www.ripe.net/analyse/internet-measurements/ripe-atlas/how-ripe-atlas-works/">RIPE NCC, How RIPE Atlas works</a> | <a href="https://ris.ripe.net/">RIPE NCC, Routing Information Service</a></div>

---

<!-- _class: content research -->

# A router configuration can be studied before it goes live.

Like the Day 2 export fault, a policy error can be found before it goes live.

**Question:** Can the proposed configuration isolate a destination?

- Fogel et al. computed where the configured routers would forward packets.
- Operators at two universities confirmed and corrected the errors it exposed.
- A physical fault, such as a broken cable, still needs a live measurement.

<div class="sources"><a href="https://www.usenix.org/conference/nsdi15/technical-sessions/presentation/fogel">Fogel et al., NSDI 2015</a></div>

---

<!-- _class: content research -->

# The question tells you what to collect.

| Purpose | Network question | Evidence |
|---|---|---|
| Describe | How often do sessions fail? | Transitions per router-day |
| Explain | Why do operators silence alerts? | Accounts of recent decisions and exceptions |
| Estimate an effect | Does probing every second detect more outages? | The same faults observed with one-second and five-second probes |
| Predict | How busy will a link be next minute? | Predictions saved before the next load reading |

<div class="sources"><a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., Experimentation in Software Engineering</a></div>

---

<!-- _class: content research -->

# Exploration develops explanations that confirmation can test.

![width:1000px](assets/diagrams/empirical-cycle.svg)

- Exploration: observations suggest an explanation.
- Confirmation: what else should be true if it holds?
- Testing that on fresh observations gives the explanation a chance to fail.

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

Day 3: a 6&nbsp;s outage fit between two samples 10&nbsp;s apart. ReefNet must detect every outage of 5&nbsp;s or longer.

If sampling decides what we miss:

- probing every second should catch every such outage
- probing every five seconds should miss some
- whether an outage is missed should depend on its length

If one-second probing still misses such outages, the explanation is wrong.

<div class="sources"><a href="https://doi.org/10.1214/10-STS330">Shmueli, To Explain or to Predict?</a></div>

---

<!-- _class: content research bridge -->

# Before we design a study: who has measured this already?

If someone has answered our question, we build on it. If not, we say why it is still open.

1. Search the literature
2. Judge the source
3. Read in passes
4. Cite accurately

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

# Search broadly in Google Scholar, then confirm the published version in a library database.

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

# Networking research appears at these venues.

| Venue | Typical contribution |
|---|---|
| [IEEE/IFIP NOMS](https://www.comsoc.org/conferences-events/ieeeifip-network-operations-and-management-symposium-2026) | operating, managing and automating networks |
| [CNSM](https://www.cnsm-conf.org/2026/about.html) | management systems, telemetry and orchestration |
| [ACM IMC](https://conferences.sigcomm.org/imc/2026/cfp/) | measuring and understanding Internet behavior |
| [IEEE TNSM](https://www.comsoc.org/publications/journals/ieee-transactions-network-and-service-management) | journal research on network and service management |
| [ACM SIGCOMM](https://www.sigcomm.org/events/sigcomm-conference) | Network architectures, mechanisms and systems |
| [USENIX NSDI](https://www.usenix.org/conferences/byname/178) | Design and practical evaluation of networked systems |
| [IEEE INFOCOM](https://www.comsoc.org/conferences-events/ieee-international-conference-computer-communications-2026) | Networking protocols, algorithms and performance |
| [ACM CoNEXT](https://www.sigcomm.org/events/conext-conference) | Emerging networking technologies and systems |
| [IEEE Transactions on Networking](https://www.comsoc.org/publications/journals/ieee-tnet) | Journal research across networking |
---

<!-- _class: content research -->

# RFCs say what protocols must do; operator meetings show what broke in practice.

| Community | What you find there |
|---|---|
| [IETF](https://www.ietf.org/about/introduction/) | Working Groups developing interoperable protocols and standards |
| [IRTF](https://www.irtf.org/) | Research Groups studying long-term Internet questions |
| [RIPE Meetings](https://www.ripe.net/community/) | Routing, addressing, measurement and coordination |
| [DENOG](https://www.denog.de/) and [NANOG](https://nanog.org/) | Backbone operations, peering and incident experience |
| [NAF and AutoCon](https://networkautomation.forum/) | Network automation, orchestration and tooling |

Check the evidence behind each claim you find there.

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

Your sources will become the related work section of your paper.

<div class="sources"><a href="https://mitcommlab.mit.edu/eecs/commkit/thesis-proposal/">MIT: research proposals</a></div>

---

<!-- _class: day research -->
<!-- footer: "Fri 13 Nov | Workshop 2: Experimental design" -->

## <span>Workshop 2</span> <span>Fri 13 Nov</span>

# <span>Experimental design</span>

<img class="band" src="assets/band-session.svg" alt="">

---

<!-- _class: content research bridge -->

# How would you convince a sceptical operator that one alert rule catches every outage of 5&nbsp;s or longer?

Today you design a fair comparison of two rules and pilot it.

1. State the claim
2. Choose the design
3. Pilot the study

---

<!-- _class: content research -->

# The claim determines how a study should be designed.

![width:1000px](assets/diagrams/design-logic.svg)

- A trace records what happened under one routing policy.
- What would change under another policy? That needs a comparison.
- Reachability for every allowed failure? That needs a model of those failures.

Today: choose a design and what its first pilot must establish.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section1/pri1.htm">NIST, experimental design</a></div>

---

<!-- _class: content research -->

# Pick the design from the claim: experiment for cause, observation for frequency, case study for context.

| Design | Useful for | Main challenge |
|---|---|---|
| Controlled&nbsp;experiment | Effects of a deliberate change | Isolation and transfer |
| Observational&nbsp;study | Behavior in existing conditions | Selection and confounding |
| Case study | Study one case using several sources | Case selection and context |

A backup schedule can drive both link load and delay. Test a prediction on later observations. To establish a cause, vary load while holding the schedule fixed.

<div class="sources"><a href="https://doi.org/10.1214/10-STS330">Shmueli, explanation and prediction</a> | <a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., Experimentation in Software Engineering</a></div>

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

Benson and colleagues tested routing-complexity measures on seven networks. Interviews with their operators checked whether the measures reflected the problems they faced.

1. Ask about a specific decision. Follow up on what shaped it.
2. Label recurring themes and look for accounts that challenge them.
3. Report who took part so readers know whose experience is represented.

<div class="sources"><a href="https://www.usenix.org/legacy/event/nsdi09/tech/full_papers/benson/benson.pdf">Benson, Akella &amp; Maltz, NSDI 2009</a> | <a href="https://doi.org/10.1136/fmch-2018-000057">DeJonckheere &amp; Vaughn, semi-structured interviews</a></div>

---

<!-- _class: content research bridge -->

# Our study is a controlled experiment: we inject outages and time both rules.

Today we build it step by step. Your project may use another design.

1. Rule A against rule B
2. Ground truth
3. A fair comparison
4. Enough independent outages

---

<!-- _class: content research -->

# Rule A and rule B differ only in how often the probe checks the service.

Both rules watch the HTTP check from the Lagoon probe to `data.oceanresearch.test` over IPv4.

| | Rule A | Rule B |
|---|---|---|
| Check interval | 1&nbsp;s | 5&nbsp;s |
| A check fails when | no reply within 1&nbsp;s | no reply within 1&nbsp;s |
| Alert fires when | 2 checks in a row fail | 2 checks in a row fail |
| Always detected | Outages of 2&nbsp;s or longer | Outages of 10&nbsp;s or longer |

- A 6&nbsp;s outage contains two rule B checks only if it starts in the last second before a check: 1 in 5.
- Per outage we record the detection delay, or a miss if no alert comes within 60&nbsp;s.

---

<!-- _class: content research -->

# Ground truth anchors the measurement of detection delay.


| Evidence | Event | Time |
|---|---|---:|
| Fault injector log | Fault requested | 12.000 s |
| Independent reference | First lost reference packet | 12.050 s |
| Rule A | Alarm reported | 15.300 s |

Measured delay: 15.300 − 12.050 = 3.25 s.

- Start the clock at the first observed loss.
- Reference packets 100 ms apart: the outage may have begun up to 100 ms earlier.
- Align both clocks.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section1/pri1.htm">NIST, experimental design</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# An experiment changes a factor while preserving a fair comparison.

| Design term | In the alert experiment |
|---|---|
| Factor | Probe interval of the alert rule |
| Levels | 1 s (rule A) and 5 s (rule B) |
| Treatment | One rule watching one outage |
| Experimental unit | One injected outage from a healthy start |

Both rules can watch the same outage, so each outage gives a pair.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm">NIST, blocking and randomization</a></div>

---

<!-- _class: content research -->

# Fix length and load within a block, and randomize when each fault starts.


| Block | Held fixed | Randomized |
|---|---|---|
| 1 | 6 s outages, low load | Start of each fault |
| 2 | 6 s outages, high load | Start of each fault |
| 3 | 20 s outages, low load | Start of each fault |

- Both rules watch every outage.
- 6&nbsp;s outages test the requirement; at 20&nbsp;s both rules alert, so delays can be compared.
- A random start keeps faults from always landing just after a check.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm">NIST: blocking and randomization</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# Confounding leaves competing explanations entangled.

| Design | What can we learn? |
|---|---|
| Rule A tested on quiet days, rule B on busy days | Rule and load vary together. Either could explain a delay. |
| Both rules at each load | Compare A with B under the same load. |

If the earlier rule depends on load, the two factors interact.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm">NIST, blocking and randomization</a></div>

---

<!-- _class: content research -->

# A thousand probe results can come from a single outage.

![height:200px](assets/diagrams/research-units.svg)

- Results of one outage share its fault, load and collector state.
- Variation between outages requires new outages.
- Variation between links requires more than one link.

<div class="sources"><a href="https://doi.org/10.2307/1942661">Hurlbert (1984), pseudoreplication</a> | <a href="https://kar.kent.ac.uk/33611/">Kalibera & Jones: rigorous benchmarking</a></div>

---

<!-- _class: content research -->

# An interaction makes the rule difference depend on load.

![height:230px](assets/diagrams/download-interaction.svg)

- Low load: A − B = 4 − 10 = −6 s. High load: 24 − 14 = +10 s.
- Under load, one-second probe results queue at the collector.
- The **interaction** is +10 − (−6) = 16 s.
- A factorial design tests both rules at both loads, each outage from a healthy start.

<div class="synthetic-label">Synthetic example.</div>

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm">NIST, blocking and randomization</a> | <a href="https://www.itl.nist.gov/div898/handbook/pri/section2/pri212.htm">NIST: interactions</a></div>

---

<!-- _class: content research -->

# An ablation tests what one component contributes.

| Change to the alerting | Question answered |
|---|---|
| Toggle the retry before alerting in the same rule | What does the retry contribute? |
| Replace the rule with a new monitoring stack | What do all its design changes contribute together? |

For the retry ablation, replay the same faults and load in both runs.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm">NIST, blocking and randomization</a></div>

---

<!-- _class: content research -->

# Define failure categories before comparing rules.

| Outcome | Record |
|---|---|
| Alert for the injected path | Detection delay and alert text |
| No alert within 60 s | Missed outage and observation deadline |
| Alert for the wrong path | Wrong diagnosis |
| Injector log or reset failed | Missing measurement or invalid start |

Count a missed outage as a miss and a broken injector log as missing data. Keep both in the run log.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section1/pri1.htm">NIST, experimental design</a></div>

---

<!-- _class: content research -->

# A pilot checks whether the study procedure can measure its outcome.

| Check | Finding and next step |
|---|---|
| Smoke test | Run one case end to end before collecting results |
| Calibration | Inject a fault at a logged time and check the injector clock |
| Observer effect | Compare CPU logging on and off |
| Outcome and reset | Check that the alert names the injected path and restore a healthy lab |
| Feasibility | Narrow the study if runs exceed the available runtime |

Once checks and reset work, freeze the procedure. Use the main study to compare rules.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/pri/section1/pri1.htm">NIST, experimental design</a></div>

---

<!-- _class: content research -->

# How many independent outages can answer the question?

| Planning decision | Basis |
|---|---|
| Smallest useful difference | Operational need, specified before results |
| Expected variation | Pilot or relevant prior measurements |
| Independent repetitions | Desired precision and available runtime |
| Stopping rule | A number of outages fixed in advance |

Probing more often during one outage still gives only one detection delay.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm">NIST, confidence limits</a> | <a href="https://www.itl.nist.gov/div898/handbook/ppc/section3/ppc333.htm">NIST: sample size</a></div>

---

<!-- _class: content research -->

# More precise estimates require more independent pairs.


Pilot standard deviation of paired differences (their typical distance from the mean): **4 s**. Target margin for a 95% interval: **±2 s**.

$$n \approx (1.96 \times 4 / 2)^2 = 3.92^2 \approx 15.4 \rightarrow 16\text{ independent pairs}$$

16 pairs × 4 minutes ≈ 64 minutes, plus setup and failures.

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

# A precise result can still measure the wrong thing, confound causes or fail to transfer.

| Type | Question | Example threat |
|---|---|---|
| Construct | Does the measure fit the concept? | DNS used as HTTP health |
| Internal | Does it isolate causation? | Only rule A is tested under load |
| External | Does it generalize to other settings? | One topology stands for all networks |
| Statistical | Is the inference supported? | Dependent samples treated as independent |

Check all four for your own study.

<div class="sources"><a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., Experimentation in Software Engineering</a></div>

---

<!-- _class: content research -->

# Can your study produce the evidence you need?

Run one complete trial of your design today and record what failed. Identify what could explain the result besides your proposed mechanism.

Pass the design to the next group, with the last group reviewing the first. Use their strongest objection to revise the design or explain your choice.

---

<!-- _class: content research -->

# What did your pilot tell you about the design?

For the analysis workshop, keep the data from your first comparison or the steps in your derivation. If you got stuck, bring the first step that failed and what you tried.

Which part of your method would you now keep or change? This preparation carries no additional grade.

You will describe this design in the Methods section of your paper.


---

<!-- _class: day research -->
<!-- footer: "Fri 27 Nov | Workshop 3: Analysis and scientific argument" -->

## <span>Workshop 3</span> <span>Fri 27 Nov</span>

# <span>Analysis</span> <span>and scientific argument</span>

<img class="band" src="assets/band-session.svg" alt="">

---

<!-- _class: content research -->

# Four faster alerts can still mean a later average.

![height:170px](assets/diagrams/download-distribution.svg)

Five paired outages from Workshop 2. Each dot: detection delay for one Lagoon outage.

Rule A is faster in four of five. In the fifth, its collector stalls: alert after 46 s.

Which rule would you deploy? Which claim does your evidence support, and when?

---

<!-- _class: content research -->

# Each column is one outage seen by both rules.

- Detection delay in seconds, same 20&nbsp;s outage for both rules
- A probes every 1&nbsp;s, B every 5&nbsp;s; both alert after two failed checks in a row

| Outage | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| A | 3 | 4 | 3 | 4 | 46 |
| B | 9 | 10 | 9 | 8 | 10 |

Down a column: difference between the rules. Across: variation between outages.

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# Four questions lead through the analysis.

| Question about the five outages | Tool |
|---|---|
| Which delay is typical for each rule? | Mean and median |
| How do the rules differ on the same outage? | Paired differences |
| How precise is that difference? | Standard error and confidence interval |
| Could chance alone produce it? | p-value |

A fifth question comes from the requirement: did each rule detect every outage of 5&nbsp;s or longer?

---

<!-- _class: content research -->

# One stalled collector lifts rule A's mean to 12 s.


For $n$ detection delays <span class="math-phrase">$x_1,\ldots,x_n$,</span> the sample mean is

$$\bar{x}=\frac{1}{n}\sum_{i=1}^{n}x_i$$

**Rule A:**

$$\bar{x}_A=\frac{3+4+3+4+46}{5}=12\ \mathrm{s}$$

One extra second for any outage raises this mean by 0.2 s.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm">NIST: mean and median</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# The median is the middle of the ordered observations.


Write the sorted times as <span class="math-phrase">$x_{(1)}\le\cdots\le x_{(n)}$.</span>

$$\widetilde{x}=\begin{cases}x_{((n+1)/2)}, & n\text{ odd}\\[4pt]\dfrac{x_{(n/2)}+x_{(n/2+1)}}{2}, & n\text{ even}\end{cases}$$

**Five outages:** 3, 3, **4**, 4, 46 s. **First four:** 3, 3, 4, 4 s → (3 + 4) / 2 = **3.5 s**.

Changing 46 to 460 s leaves the median at 4 s. The mean rises to 94.8 s.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm">NIST: mean and median</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# Paired differences compare the rules on the same outage.

![height:225px](assets/diagrams/paired-differences.svg)

$$d_i=x_{A,i}-x_{B,i} \qquad \bar d=\frac{1}{n}\sum_{i=1}^{n}d_i=\bar x_A-\bar x_B=12-9.2=+2.8\ \mathrm{s}$$

Match by outage before subtracting: $d_1=3-9=-6$&nbsp;s. Four differences lie left of zero, so the median is −6 s. Outage 5 pulls the mean above zero.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm">NIST, measures of location</a> | <a href="https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm">NIST: paired observations</a></div>

---

<!-- _class: content research -->

# A median difference preserves pairing only if subtraction comes first.


**Median of the paired differences:**

$$\operatorname{median}(-6,-6,-6,-4,36)=-6\ \mathrm{s}$$

**Difference of the two medians:**

$$\operatorname{median}(A)-\operatorname{median}(B)=4-9=-5\ \mathrm{s}$$

Use −6 s for the middle within-pair change. Subtracting separate medians loses the pairing.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm">NIST, measures of location</a> | <a href="https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm">NIST: paired observations</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# One unusual outage can reverse the mean comparison.


| Descriptive sensitivity check | Mean A − B |
|---|---:|
| All five pairs | +2.8 s |
| First four outages only | −5.5 s |

The sign changes. Inspect the collector logs for the fifth outage.

Keep a late alert in the analysis. Exclude a measurement failure only under the rule set before the study, and record the reason.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda35h.htm">NIST, outlier detection</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# Which outages should the answer describe?

| Term | In the alert comparison |
|---|---|
| Population | The outages we want the result to describe |
| Estimand | Their mean detection-delay difference (A minus B) |
| Estimate | +2.8 s across the five injected outages |

Generalizing requires representative outages. A detection claim also needs the outages no rule caught.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm">NIST: confidence limits</a></div>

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

Assume independent pairs with equal, finite variance. More outages improve precision even if single delays still vary.

<div class="synthetic-label">Synthetic example.</div>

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

For each outage <span class="math-phrase">$d_i=x_{A,i}-x_{B,i}$.</span> Assume $n$ independent draws from one normal distribution.

$$\bar d \pm t_{0.975,n-1}\frac{s_d}{\sqrt n}$$

Center: sample mean <span class="math-phrase">$\bar d$.</span> Margin: standard error $s_d/\sqrt n$ times Student’s $t$ with $n-1$ degrees of freedom.

Our five pairs: 2.8 ± 2.776 × 8.31 = 2.8 ± 23.1, so **−20.3 s to +25.9 s**.

Workshop 2 planned 16 pairs. The stalled collector makes normality doubtful.

<div class="sources">Sources: <a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm">NIST, Confidence Limits for the Mean</a>, <a href="https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2106.pdf">NIST TN 2106, paired comparisons</a>.</div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# More repetitions cannot remove systematic measurement error.

![width:1040px](assets/diagrams/research-bias.svg)

Suppose the clock starts at the first failed probe. More outages can estimate that delay precisely. They still omit the time from the fault to that probe, which the customer also waits through.

<div class="sources"><a href="https://www.itl.nist.gov/div898/handbook/eda/section3/eda35h.htm">NIST, outlier detection</a></div>

---

<!-- _class: content research -->

# A p-value asks how surprising the data are under a null model.

![height:200px](assets/diagrams/p-value-null.svg)

$$t=\frac{\bar d}{s_d/\sqrt{n}}=\frac{2.8}{8.31}=0.34 \qquad p=P(|T_4|\ge 0.34)\approx 0.75$$

**Null hypothesis:** the mean paired difference is zero. The two-sided p-value is the chance of a result at least this extreme if it holds. Also report the seconds.

<div class="sources"><a href="https://doi.org/10.1080/00031305.2016.1154108">ASA: interpreting p-values</a></div>

---

<!-- _class: content research -->

# A non-significant result does not establish equivalence.

Our interval from −20.3 to +25.9 s includes zero. Suppose a 5 s difference would change which rule operators deploy. Which interval rules out an effect that large?

![height:230px](assets/diagrams/equivalence-intervals.svg)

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

# In the synthetic study, only rule A detected every outage of 5&nbsp;s or longer.

The **effect size**, A 2.8&nbsp;s later on average, does not answer the study question. The requirement does.

| Requirement | Rule A | Rule B |
|---|---:|---:|
| Detect every outage ≥ 5&nbsp;s (20 injected 6&nbsp;s outages) | 20 of 20 | 4 of 20 |
| Median delay (five 20&nbsp;s outages) | 4&nbsp;s | 9&nbsp;s |

B caught 4 of 20, as designed: one 6&nbsp;s outage in five.

20 of 20 is no proof: the 95% interval for A’s detection rate runs from 84% to 100%.

<div class="sources"><a href="https://doi.org/10.3389/fpsyg.2013.00863">Lakens (2013), effect sizes</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research bridge -->

# Not every project compares two rules on the same outages.

Two short examples show other designs.

1. <span class="was">Controlled experiment</span>
2. Two causes at once
3. Interviews with operators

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

# What does one project result support?

Choose one figure, table or derivation. Trace it to its inputs and identify the remaining uncertainty.

Exchange it with the next group in the ring. Use their feedback to name one claim and one condition still to test.

These results go into the Results section of your paper. Workshop 4 puts all sections together.



---

<!-- _class: day research -->
<!-- footer: "Fri 11 Dec | Workshop 4: Robustness and automation" -->

## <span>Workshop 4</span> <span>Fri 11 Dec</span>

# <span>Robustness</span> <span>and automation</span>


<img class="band" src="assets/band-session.svg" alt="">

---

<!-- _class: content research bridge -->

# Today you test your result under new conditions and plan your draft.

Four steps lead from your result to your draft.

1. Test rule A under load
2. Forecast an overload
3. Intent and agents
4. Plan your draft

---

<!-- _class: content research -->

# Does your result still hold when conditions change?

In Workshop 3, rule A caught every 6&nbsp;s outage and alerted sooner on four of five 20&nbsp;s outages. On the fifth, its collector stalled and the alert came only after 46&nbsp;s.

| Test | What changes | Network interpretation |
|---|---|---|
| Sensitivity | Vary a setting | Does A still catch every outage under high collector load? |
| Ablation | Remove a component | How many false alarms does A raise without the second check? |
| Transfer | The setting of use | Does the result hold on the Pacific link or over IPv6? |

Pick one condition your own result depends on and decide how to test it.

<div class="sources"><a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., experimental evaluation</a></div>

---

<!-- _class: content research -->

# Can ReefNet see an overload coming before it becomes an outage?

On Day 3 the Lagoon link dropped packets above 50&nbsp;Mbit/s. Even the faster alert rule fires only after the outage has begun.

| Step | Question | Today |
|---|---|---|
| Observe | What is the state now? | Day 3: probes, metrics and alerts |
| Predict | What will the load be? | Forecasting |
| Decide and act | Which change keeps the service within its goal? | Controllers and <span class="nowrap">intent-based</span> networking |
| Choose the action | Which step comes next, without a fixed rule? | Agents |

---

<!-- _class: content research -->

# Score the forecast and the routing change separately.

![height:200px](assets/diagrams/origin-horizon.svg)

- **Origin:** the last instant with observed load. The forecast uses nothing after it.
- **Horizon:** how far ahead of the origin the forecast reaches.

A one-second forecast comes too late for a five-second routing change. Score the forecast apart from the delay and loss after the action.

<div class="sources"><a href="https://otexts.com/fpp3/tscv.html">Hyndman & Athanasopoulos, temporal evaluation</a></div>

---

<!-- _class: content research -->

# All forecasts share four steps and differ in how they fit the rule.

1. **Choose the inputs:** recent loads, the position in the daily or weekly cycle, known events.
2. **Fit a rule on past data:** which later value followed such inputs?
3. **Apply the rule at the origin** to predict the load at the horizon.
4. **Compare** with the reading that arrives later.

The methods differ mainly in step 2: how flexible the rule is and how much data it needs.

<div class="sources"><a href="https://otexts.com/fpp3/">Hyndman &amp; Athanasopoulos, Forecasting: Principles and Practice</a></div>

---

<!-- _class: content research -->

# Forecast methods range from copying a reading to learning a function.

| Family | How it predicts | Needs | Fails when |
|---|---|---|---|
| Baselines: persistence, seasonal naïve | Copies an earlier reading | Nothing to fit | The pattern changes within the horizon |
| Time-series models: exponential smoothing, ARIMA | Tracks level, trend and cycle of one series | History of that series | It lags behind a sudden shift |
| Regression: linear, ridge | Weighted sum of chosen inputs | Inputs and training data | The true relation bends |
| Machine learning: boosted trees, neural networks | Learns a flexible function of many inputs | Much training data | Conditions leave the training range |

Start with a baseline. A more complex model must beat it on later data.

<div class="sources"><a href="https://otexts.com/fpp3/">Hyndman &amp; Athanasopoulos, Forecasting: Principles and Practice</a></div>

---

<!-- _class: content research -->

# Smoothing controls how much a traffic forecast remembers.

Each reading $y_t$ moves the level $L_t$ (the forecast) by a fraction $\alpha$ of the error:

$$L_t=L_{t-1}+\alpha(y_t-L_{t-1}),\qquad 0<\alpha\leq1$$

![height:215px](assets/diagrams/smoothing-alpha.svg)

At $\alpha=1$ the forecast follows every reading. A small $\alpha$ damps the spike but lags the shift.

<div class="sources"><a href="https://otexts.com/fpp3/exponential-smoothing.html">Hyndman &amp; Athanasopoulos, exponential smoothing</a></div>

---

<!-- _class: content research -->

# Linear regression fits a line to pairs of readings.

<div class="figure-explanation">

![Three load pairs and the fitted line](assets/diagrams/regression-least-squares.svg)

<div>

$$\hat y=b_0+b_1x$$

The line predicts the load one second later from the load now.

Least squares: $b_0$ and $b_1$ minimize the summed squared vertical distances.

Here $\hat y=8+0.8x$: at 35&nbsp;Mbit/s the forecast is **36&nbsp;Mbit/s**.

</div>
</div>

<div class="sources"><a href="https://otexts.com/fpp3/regression.html">Hyndman &amp; Athanasopoulos, Time series regression</a></div>

<div class="synthetic-label">Synthetic example.</div>


---

<!-- _class: content research -->

# Each input is a ReefNet reading with its own weight.

Lagoon link, one second ahead: $\hat y=b_0+w_1x_1+w_2x_2+w_3x_3$ with intercept $b_0=3$. A weight says how strongly its reading moves the forecast.

| Input | Reading | Weight | Contribution |
|---|---:|---:|---:|
| $x_1$: Lagoon link load now | 35&nbsp;Mbit/s | 0.6 | 21.0 |
| $x_2$: Lagoon link load 1&nbsp;s ago | 33&nbsp;Mbit/s | 0.3 | 9.9 |
| $x_3$: Pacific link load now | 20&nbsp;Mbit/s | 0.1 | 2.0 |
| Forecast $\hat y$: 3 + 21 + 9.9 + 2 | | | 35.9&nbsp;Mbit/s |

Training sets the weights and $b_0$ from past readings; the readings themselves never change.

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# Ridge regression penalizes large weights, not large errors.

<div class="figure-explanation">

![Weight space: the line w1 + w2 = 1 and two penalty circles](assets/diagrams/ridge-weight-space.svg)

<div>

$$\underbrace{\sum_t (y_t-\hat y_t)^2}_{\text{training error}} + \lambda\,\underbrace{\sum_j w_j^2}_{\text{weight penalty}}$$

Error term as in least squares. The penalty grows only with the weights.

For identical readings, (3, −2) and (½, ½) fit equally well.

The penalty picks (½, ½).

</div>
</div>

Training trades a slightly larger error for smaller weights; $\lambda=0$ gives least squares.

<div class="sources"><a href="https://scikit-learn.org/stable/modules/linear_model.html#ridge-regression-and-classification">scikit-learn, Ridge regression</a></div>


---

<!-- _class: content research -->

# How does the model find its weights?

<div class="figure-explanation">

![Cost of the weight w with steps downhill to the minimum at 0.8](assets/diagrams/gradient-descent.svg)

<div>

$$w \leftarrow w-\eta\,\frac{\partial C}{\partial w}$$

Start at $w=0$. The slope of the cost curve shows which way is downhill.

Each step moves against the slope: 0 → 0.46 → 0.66 → 0.74 → 0.8.

</div>
</div>

This is **gradient descent**. Ridge adds $\lambda\sum_j w_j^2$ to $C$; $\lambda$ is chosen on validation data.

<div class="sources"><a href="https://www.deeplearningbook.org/contents/numerical.html">Goodfellow, Bengio &amp; Courville, gradient-based optimization</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# Boosting adds correction layers instead of adjusting fixed weights.

<div class="figure-explanation">

![One boosting step on the three load pairs](assets/diagrams/boosting-step.svg)

<div>

$$F_1(x)=F_0+\eta\,h_1(x)$$

Start: $F_0=32$&nbsp;Mbit/s, the mean.

At 40&nbsp;Mbit/s, the next load was 41: residual <span class="nowrap">41 − 32 = 9</span>.

Tree $h_1$: +9 above 35&nbsp;Mbit/s, −4.5 below.

Learning rate $\eta=0.5$: <span class="math-phrase"><strong>32 + 0.5 × 9 = 36.5 Mbit/s</strong>.</span>

</div>
</div>

Earlier trees stay fixed; the next tree learns the remaining 4.5&nbsp;Mbit/s.

<div class="sources"><a href="https://scikit-learn.org/stable/modules/ensemble.html#gradient-boosting">scikit-learn, Gradient boosting</a></div>

<div class="synthetic-label">Synthetic example.</div>


---

<!-- _class: content research -->

# A neural network connects many weighted sums.

<div class="figure-explanation">

![Three readings, two hidden neurons, one forecast](assets/diagrams/neural-network.svg)

<div>

**Neuron:** weighted sum of its inputs, then an activation.

**Layers:** inputs feed the hidden layer, the hidden layer feeds the output.

**Training:** gradient descent; backpropagation computes the derivatives.

</div>
</div>

<div class="sources"><a href="https://www.deeplearningbook.org/contents/mlp.html">Goodfellow, Bengio &amp; Courville, Deep Feedforward Networks</a></div>

---

<!-- _class: content research -->

# The activation lets the network bend the forecast.

<div class="figure-explanation">

![A ReLU unit: flat up to 30 Mbit/s, then slope 0.8](assets/diagrams/relu-bend.svg)

<div>

$$h=\max(0,x-30) \qquad \hat y=30+0.8\,h$$

**ReLU** passes only load above 30&nbsp;Mbit/s. At 40&nbsp;Mbit/s: **38&nbsp;Mbit/s**.

Sigmoid and tanh bend smoothly.

Without activation, all layers stay one straight line.

</div>
</div>

<div class="sources"><a href="https://www.deeplearningbook.org/contents/mlp.html">Goodfellow, Bengio &amp; Courville, Deep Feedforward Networks</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# Temporal splits keep later observations out of model fitting.

![width:1040px](assets/diagrams/temporal-split.svg)

- Inputs: three past Lagoon loads, two for the position in the 60&nbsp;s cycle
- Train before 360 s, validate 360–479 s, then test without refitting
- A centered average uses later loads: no real forecast has them

<div class="sources"><a href="https://otexts.com/fpp3/tscv.html">FPP3: time series cross-validation</a></div>

---

<!-- _class: content research figure -->

# Ridge underpredicts after the load shifts.

![height:375px](assets/diagrams/forecast-comparison.svg)

Load jumps at 540 s. Ridge’s mean absolute error (MAE) vs. last reading: 0.46&nbsp;Mbit/s lower before, 8.76&nbsp;Mbit/s higher after (55 forecasts each).

<div class="sources"><a href="https://otexts.com/fpp3/tscv.html">Hyndman & Athanasopoulos, temporal evaluation</a> | <a href="https://doi.org/10.1080/07350015.1995.10524599">Diebold &amp; Mariano, forecast comparisons</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# Which model misses more overload warnings?


110 test slots. Warning threshold: 40 Mbit/s, 80% of the Lagoon handoff.

| Predictor | Mean absolute error, Mbit/s | False alarms | Missed high-load slots |
|---|---:|---:|---:|
| Last value | 1.52 | 3 | 3 |
| Ridge | 5.67 | 0 | 25 |

- Mean absolute error: average size of all 110 errors
- Miss: only the measured load exceeds the threshold
- One overload can span several slots

<div class="sources"><a href="https://otexts.com/fpp3/tscv.html">Hyndman & Athanasopoulos, temporal evaluation</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# A prediction interval can lose coverage when traffic changes.

A prediction interval gives a range for the next reading. **Coverage** is the fraction of readings inside it.

![height:210px](assets/diagrams/interval-coverage.svg)

90% of the validation errors were at most 2.99&nbsp;Mbit/s, which sets the band. A wider band raises coverage but loses precision.

<div class="sources"><a href="https://otexts.com/fpp3/prediction-intervals.html">Hyndman &amp; Athanasopoulos, prediction intervals</a> | Course data: forecast-baselines.json</div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# A control loop measures, compares with a target and corrects.

A forecast helps only if ReefNet acts on it in time.

| Part | Job | ReefNet example |
|---|---|---|
| Target | What the loop keeps | Busiest link below 80% |
| Sensor | Measures the state | gNMI counters and probes |
| Controller | Decides the correction | Move traffic between providers |
| Actuator | Applies it | Routing change through gNMI |
| Feedback | Measures the effect | The next counter reading |

An open loop never checks the result; a closed loop can overcorrect on late feedback.

---

<!-- _class: content research bridge -->

# On Day 2 you told the router exactly what to change.

You chose the change yourself: an imperative change. With **intent**, the operator states only the goal; the system finds and checks the change.

1. <span class="was">Day 2: you state the change</span>
2. Intent: you state the goal
3. The controller checks and acts

---

<!-- _class: content research -->

# Who chooses the routes when the operator only states the goal?

In intent-based networking (IBN), the operator sets the goal: keep every link below 80% while Ocean Research stays reachable. The controller chooses how.

| Loop step | What to check |
|---|---|
| Propose and constrain | Which traffic moves, with what capacity and permissions? |
| Act | Change only the agreed targets and amount of traffic |
| Verify | Check service delay, loss and link load |

Replay the same load with the original split. Compare delay, loss, route changes, goal violations and settling time.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc9315.html">RFC 9315, intent-based networking</a> | <a href="https://doi.org/10.1002/047166880X">Hellerstein et al.: feedback control (2004)</a></div>


---

<!-- _class: content research -->

# A controller must check both links before moving traffic.

| Link | Capacity | Demand before | Demand after moving 10 Mbit/s |
|---|---:|---:|---:|
| Transit A | 50 Mbit/s | 60 Mbit/s | 50 Mbit/s |
| Transit B | 50 Mbit/s | 30 Mbit/s | 40 Mbit/s |

Moving 10 Mbit/s from A to B ends the overload on A and leaves B 10 Mbit/s spare. Had B already carried 45 Mbit/s, the same move would overload B.

Wait for 30 s of fresh measurements and probe the service. On regression or missing data, roll back or hand control to an operator.

<div class="sources"><a href="https://www.rfc-editor.org/rfc/rfc9315.html">RFC 9315, intent-based networking</a></div>

<div class="synthetic-label">Synthetic example.</div>

---

<!-- _class: content research -->

# Delayed feedback can cause repeated corrections and overshoot.

![height:205px](assets/diagrams/control-overcorrection.svg)

An old reading can trigger a second correction before the first takes effect.

- **Overshoot:** how far the response exceeds its target.
- **Settling time:** how long it takes to remain near the target.

<div class="sources"><a href="https://fbsbook.org/">Åström & Murray, Feedback Systems</a> | <a href="https://doi.org/10.1002/047166880X">Hellerstein et al. (2004)</a></div>

---

<!-- _class: content research bridge -->

# What if nobody can write the controller's rule in advance?

For many faults no fixed rule exists. An **agent** chooses its next step from what it observes. Did the service recover?

1. <span class="was">Controller: a fixed rule</span>
2. Agent: chooses the next step
3. Check: did the service recover?
4. Measure: how often it works

---

<!-- _class: content research -->

# How does a network agent choose its next action?

A network agent uses a **policy**, here a decision rule rather than a BGP export policy, to choose an action from what it observes. How could it respond to a probe timeout?

| Approach | How the agent decides |
|---|---|
| Reactive rule | Maps the current observation directly to an action |
| Planner | Uses a model to compare possible outcomes |
| Reinforcement learning | Learns a policy from actions and their rewards |
| Tool-using language model | Requests a route lookup and uses the reply to choose its next step |

<div class="sources"><a href="https://artint.info/3e/html/ArtInt3e.Ch2.html">Poole &amp; Mackworth, agent architectures</a> | <a href="https://mitpress.mit.edu/9780262039246/reinforcement-learning/">Sutton &amp; Barto, Reinforcement Learning</a> | <a href="https://arxiv.org/abs/2210.03629">Yao et al., ReAct</a></div>

---

<!-- _class: content research -->

# Reinforcement learning improves a policy from rewards.

| Term | Meaning | Traffic split example |
|---|---|---|
| State | What the agent observes | Recent demand and link loads |
| Action | What it changes | Link weights |
| Reward | A number that scores the result | Lower load on the busiest link |
| Policy | The rule from state to action | The learned weight choice |

The agent favors actions that earned more reward, but must also explore untried ones.

Exploring live is risky: train in a simulator or on recorded traffic.

<div class="sources"><a href="https://mitpress.mit.edu/9780262039246/reinforcement-learning/">Sutton &amp; Barto, Reinforcement Learning</a></div>

---

<!-- _class: content research -->

# Can an agent learn how to split traffic across paths?

![width:1000px](assets/diagrams/routing-decision.svg)

Input: past demand matrices (traffic per source and destination). Output: link weights. Reward: lower load on the busiest link in the next interval.

<div class="sources"><a href="https://conferences.sigcomm.org/hotnets/2017/papers/hotnets17-final28.pdf">Valadarsky et al., Learning to Route (HotNets 2017)</a></div>

---

<!-- _class: content research -->

# A tool can accept a change before the service recovers.

![width:1000px](assets/diagrams/agent-boundary.svg)

Agent and runbook: same inputs, same permissions. An independent probe checks the service after each change. Record failures, refusals, time, cost.

<div class="sources"><a href="https://arxiv.org/abs/2407.01502">Kapoor et al.: AI agents that matter</a></div>

---

<!-- _class: content research -->

# Service and safety must hold in the same attempt.

| Synthetic benchmark outcome | Attempts |
|---|---:|
| Agent reports completion | 16 of 20 |
| Independent service check passes | 12 of 20 |
| An unrelated route changes | 2 of 20 |

Safe successes: between 12 − 2 = 10 and 12.

Which of the 12 also changed the unrelated route? Only matching checks by attempt ID tells.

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

One agent passed 12 of 20 attempts. Would it pass the same repair three times in a row?

**pass^k** asks whether all $k$ independent trials of one task succeed. Given $c$ successes in $n$ trials, estimate that chance by

$$\widehat{\mathrm{pass}^k}=\frac{\binom{c}{k}}{\binom{n}{k}},\qquad n\ge k$$

$\binom{c}{k}$ counts the ways to pick $k$ of $c$ trials. If all 20 attempts were the same repair: $220/1140\approx0.19$, against 0.60 for a single attempt.

Use zero when <span class="math-phrase">$c<k$,</span> then average across tasks. **pass@k** counts at least one success. Both measures need trials grouped by task.

<div class="sources"><a href="https://arxiv.org/abs/2406.12045">Yao et al., τ-bench (2024), §3</a>.</div>

---

<!-- _class: content research bridge -->

# Where does each result go in the draft due on 11 January?

A paper puts question, design, result and limits in a fixed order.

1. Methods
2. Results
3. Discussion
4. Abstract

---

<!-- _class: content research -->

# A research paper answers its questions in a fixed order.

| Section | Question it answers |
|---|---|
| Abstract | What did you find, under which conditions? |
| Introduction | Which problem do you address, and what do you contribute? |
| Related work | What is known, and why is your question still open? |
| Method | How could someone else repeat your study? |
| Results | What did you observe, with units and uncertainty? |
| Discussion and limitations | What does it mean, and which conditions did you not test? |
| Conclusion | What follows, and what remains open? |

Reviewers look for each answer in its place. Write the method and results first, the introduction and abstract last.

<div class="sources"><a href="https://cs.stanford.edu/people/widom/paper-writing.html">Widom, tips for writing technical papers</a></div>

---

<!-- _class: content research -->

# The Methods section lists the details someone needs to repeat your study.

| Study | Details that determine the answer |
|---|---|
| Experiment | Treatment, baseline, unit, reset, outcome and stopping rule |
| Measurement | Vantage points, observation period, coverage and missing records |
| Interviews | Participant selection, prompts, coding and contradictory accounts |
| Formal analysis | Model, property, assumptions and excluded behaviors |

<div class="sources"><a href="https://doi.org/10.1007/978-3-642-29044-2">Wohlin et al., Experimentation in Software Engineering</a> | <a href="https://ocw.mit.edu/courses/15-347-doctoral-seminar-in-research-methods-i-fall-2004/ad43d6c188cd35c73baabddbcfe5d6bb_assignment_2.pdf">MIT: research critique</a></div>

---

<!-- _class: content research -->

# Put the finding in Results and its interpretation in Discussion.

| Part of the paper | What belongs there |
|---|---|
| Results | Findings, observations, sample definitions, units and uncertainty |
| Discussion | Interpretation, relation to prior work and competing explanations |
| Limitations | Threats to validity and conditions not tested |

“A alerted sooner for four of five outages” belongs in Results. Whether operators would deploy A depends on the cost of one late alert. That interpretation belongs in Discussion.

<div class="sources"><a href="https://mitcommlab.mit.edu/eecs/commkit/journal-article-results/">MIT Communication Lab, Results</a></div>

---

<!-- _class: content research -->

# A figure should be readable in one paper column.

![width:640px](assets/diagrams/download-distribution.svg)


Export the plot at its final size. Label the axes with quantities and units, distinguish the series in grayscale and identify the source data in the caption.

Example caption: *Detection delay per injected outage for rules A and B. Five synthetic outages, data in `outage-pairs.csv`.*

<div class="sources"><a href="https://mitcommlab.mit.edu/eecs/commkit/journal-article-results/">MIT Communication Lab, Results</a></div>

---

<!-- _class: content research -->

# The abstract summarizes the argument after it is established.

**Problem → question → method → result → boundary**

Example: “Ridge had lower forecast error before the workload shift. After the shift, the last-value baseline had lower error.”

If the paper reports both periods, both halves belong in the abstract.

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

Submit the full draft and supporting material by Mon 11 January, 23:59. A reviewer should be able to follow your main claim from the paper to the evidence.

---

<!-- _class: day research -->
<!-- footer: "Fri 22 Jan | Workshop 5: Peer review" -->

## <span>Workshop 5</span> <span>Fri 22 Jan</span>

# <span>Peer review</span>

<img class="band" src="assets/band-session.svg" alt="">

---

<!-- _class: content research -->

# Can a reader find the evidence in your draft?

![width:1040px](assets/diagrams/paper-review.svg)

Trace one claim in the assigned paper to its evidence. Tell the authors where the argument convinced you or where you lost the thread.

For the optional review, give the paper title and your name. I keep the original and give the authors a copy for revision.

---

<!-- _class: content research -->

# Peer review decides what a field accepts as evidence.

| Stage | What happens |
|---|---|
| Submission | Authors send the paper to a conference or journal |
| Review | Several experts judge it, often without knowing the authors |
| Response | Authors answer the reviews and revise |
| Decision | Accept, revise or reject |
| Final version | Authors make the promised changes before publication |

Today you take both roles: you review one paper and answer the reviews of your own.

---

<!-- _class: content research -->

# Fix a flawed comparison, narrow a bounded claim and list further questions as future work.

| The reviewer finds … | Consequence for the claim | A fitting response |
|---|---|---|
| A flaw in the comparison | The evidence cannot support the claim as written | Correct the analysis or collect the missing comparison |
| A boundary on the result | The claim holds over a smaller range | Name the tested conditions and narrow the conclusion |
| A further question | Another study could extend the work | Explain its value as future work |

<div class="sources"><a href="https://publicationethics.org/resources/guidelines/cope-ethical-guidelines-peer-reviewers">COPE, guidelines for peer reviewers</a></div>

---

<!-- _class: content research -->

# Lower link utilization alone cannot establish lower delay.

Example: the Learning to Route paper from Workshop 4, read as a reviewer.

| What the authors tested | What a reviewer can say |
|---|---|
| Link weights learned on synthetic traffic patterns | The comparison measures how heavily the busiest link is used. |
| Bimodal demand (two common levels) | The learned policy reduced peak utilization compared with fixed routing. |
| No end-to-end delay measurement | A claim about faster requests needs separate evidence. |

<div class="sources"><a href="https://conferences.sigcomm.org/hotnets/2017/papers/hotnets17-final28.pdf">Valadarsky et al., Learning to Route (HotNets 2017)</a></div>

---

<!-- _class: content research -->

# A useful review names the flaw that could change the conclusion and a way to fix it.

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
<!-- footer: "Fri 5 Feb | Workshop 6: Presentation and reproducibility" -->

## <span>Workshop 6</span> <span>Fri 5 Feb</span>

# <span>Presentation</span> <span>and reproducibility</span>

<img class="band" src="assets/band-session.svg" alt="">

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

# Can another group reproduce your main result?

Present your question, comparison, main result and one limitation. Another group will trace the result through your paper and artifact.

Presentations are ungraded. I’ll set the order for the three or four groups. We’ll use the remaining time for questions about the results.

Check the next group’s project. The last group checks the first.

- **Measurement:** reproduce one figure or table. Compare outputs and check which attempts were counted.
- **Formal claim:** follow the derivation from its assumptions. Identify any step you cannot verify.

Tell the authors where you first needed more evidence or clearer instructions.


---

<!-- _class: content research -->

# A short talk carries one claim to its evidence.

| Part | What the audience needs |
|---|---|
| Problem | What goes wrong in a network without an answer |
| Question | The one thing you set out to answer |
| Method | Just enough to trust the result |
| Result | One figure, explained in one sentence |
| Limitation | Conditions you did not test |

Put one message on each slide and state it in the title. Make the figure readable from the back of the room.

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

# What can you answer now that you could not in October?

| Part | You can now |
|---|---|
| Day 1 | Follow a request through naming, forwarding, routing and transport |
| Day 2 | Find a configuration fault, change it safely and record the incident |
| Day 3 | Notice a failure before a user reports it, and say how quickly |
| Workshops | Turn a question into evidence that others can check |

The study: 1&nbsp;s probing caught all 20 six-second outages, 5&nbsp;s probing caught 4. Only rule A meets the requirement, as long as its collector keeps up.

You can now answer the first day's question with probe data, and name the failure that would change the answer.

---

<!-- _class: content research -->

# How I used AI to prepare this course

I used OpenAI’s Codex and Anthropic’s Claude Code to prepare slides, diagrams, examples and lab scripts.

Both tools also helped me check commands, layout and exports. I reviewed the course materials myself.

---

<!-- _class: course-cover -->
<!-- _paginate: false -->

<img class="band" src="assets/band-cover.svg" alt="">

# <span>Thank you!</span>

<img class="logo" src="theme/hs-fulda-logo.svg" alt="Hochschule Fulda">
