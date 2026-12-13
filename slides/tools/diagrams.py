"""Native SVG teaching diagrams; no raster screenshots or external assets.

All numerical teaching examples are synthetic; case diagrams are qualitative.
"""
from pathlib import Path
from html import escape
import csv
R=Path(__file__).resolve().parents[1]/'assets/diagrams'
R.mkdir(parents=True,exist_ok=True)
with (R.parent/'data/outage-pairs.csv').open() as f:
 DOWNLOAD_PAIRS=[(float(row['a_detection_s']),float(row['b_detection_s'])) for row in csv.DictReader(f)]
G='#72bf44'; K='#303030'; M='#626262'; L='#e9e9e9'
DATA_ACCENTS={'paired-runs.svg','local-preference.svg','route-leak.svg','prefix-bits.svg','lpm-bits.svg','policy-inheritance.svg','gnmi-reconnect-gap.svg'}
PRIMARY_SERIES={'dns-check-latencies.svg','sampling-phase.svg'}

def text(x,y,s,size=25,anchor='middle',color=K,weight=400):
 return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}" font-weight="{weight}">{escape(str(s))}</text>'
def line(x,y,xx,yy,arrow=True,dash=False,color=None):
 if color is None: color='#777' if arrow else '#999'
 if arrow:
  from math import hypot
  length=hypot(xx-x,yy-y)
  if length>45:
   dx,dy=(xx-x)/length*5,(yy-y)/length*5
   x,y,xx,yy=x+dx,y+dy,xx-dx,yy-dy
 marker='arrow' if color==G else 'arrow-grey'
 return f'<path d="M{x},{y} L{xx},{yy}" fill="none" stroke="{color}" stroke-width="2"'+(f' marker-end="url(#{marker})"' if arrow else '')+(' stroke-dasharray="8 6"' if dash else '')+'/>'
def box(x,y,w,h,label,sub=None,green=False):
 a=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#f6f6f6" stroke="#c9c9c9" stroke-width="1.5"/>'
 # Center the complete label group, including subtitles, within its box.
 ls=label.split('|'); count=len(ls)+(1 if sub else 0)
 base=y+h/2-(count-1)*16
 for n,l in enumerate(ls):
  a+=text(x+w/2,base+32*n,l,25,weight=700).replace('<text ', '<text dominant-baseline="central" ')
 if sub:
  a+=text(x+w/2,base+32*len(ls),sub,22,color=M).replace('<text ', '<text dominant-baseline="central" ')
 return a
def save(name,body,h=290,desc='Explanatory course diagram'):
 if name in PRIMARY_SERIES: body=body.replace(G,K)
 elif name not in DATA_ACCENTS: body=body.replace(G,'#777')
 # Pad the marker viewport and end the shaft inside the triangle, before its tip.
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="{h}" viewBox="0 0 1100 {h}" role="img" aria-label="{escape(desc,quote=True)}"><title>{escape(desc)}</title><defs><marker id="arrow" viewBox="-1 -1 10 10" markerUnits="userSpaceOnUse" markerWidth="10" markerHeight="10" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#777"/></marker><marker id="arrow-grey" viewBox="-1 -1 10 10" markerUnits="userSpaceOnUse" markerWidth="10" markerHeight="10" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#777"/></marker></defs><g font-family="Arial, Liberation Sans, sans-serif">{body}</g></svg>'
 (R/name).write_text(svg)
def flow(name,labels,subs=None,caption='',height=235):
 n=len(labels); gap=36 if n>4 else 44; w=(1060-gap*(n-1))/n; a=''
 for i,l in enumerate(labels):
  x=20+i*(w+gap); a+=box(x,38,w,104,l,subs[i] if subs else None,green=False)
  if i<n-1:a+=line(x+w+8,90,x+w+gap-8,90)
 if caption:a+=text(550,200,caption,24)
 save(name,a,height,caption or ' → '.join(labels))

flow('address-hierarchy.svg',['IANA','RIR','Network'],['Global pool','Regional registry','More-specific prefix'],caption='Administrative delegation, not a forwarding path')
flow('incident-loop.svg',['Reproduce','Locate + explain','Repair','Verify'],caption='Find the cause before changing. Check recovery before closing.')
flow('prometheus-data-path.svg',['Exporter','Prometheus','Query','Grafana'],['Source freshness','Scrape + store','Select series','Interpret'],caption='A successful scrape can still return stale source data.')
flow('alert-path.svg',['Observation','Rule','Routing','Notification'],['Value + age','Pending / firing','Group / inhibit','Delivery result'],height=175)
flow('maintenance-gates.svg',['Precheck','Canary','Service check','Continue'],caption='At each step: know when to stop and who handles recovery.')
flow('evidence-chain.svg',['Question','Method','Evidence','Claim'],caption='The method determines which conclusions the evidence can support.')
flow('literature-argument.svg',['Find','Assess','Connect','Refine'],['Relevant studies','Claims + evidence','Agreement + limits','Research question'],height=175)
flow('experiment-run-cycle.svg',['Reset','Baseline','Inject','Observe','Restore'],caption='Run ID, seed, versions and raw results travel with the experiment.')
flow('research-record.svg',['Figure','Analysis','Run records','Raw evidence'],['Result + units','Versioned code','Setup + run ID','Data + versions'],caption='Follow one reported number all the way back.')

# Eight stages, with a readable row transition and no crossing connector.
a=''
for i,label in enumerate(['Intent','Observe','Compare','Plan','Validate','Change','Verify','Record']):
 x=30+(i%4)*275; y=20+(i//4)*155
 a+=text(x+10,y+28,f'{i+1:02}',22,'start',G,700)
 a+=text(x+110,y+65,label,29,weight=700)
 a+=line(x+10,y+85,x+210,y+85,False,color='#ccc')
 if i%4<3:a+=line(x+218,y+59,x+263,y+59)
a+=f'<path d="M1080,79 V145 H15 V214 H27" fill="none" stroke="#777" stroke-width="2" marker-end="url(#arrow-grey)"/>'
a+=text(550,319,'Failed verification: record actual state, back out, verify again.',24)
save('change-loop.svg',a,345)

# Progressive topology. core-a/core-b are links, never invented devices.
a=box(20,50,205,78,'Lagoon Transit','AS65100')+box(340,50,180,78,'ReefNet E1','AS65000',True)+box(650,50,180,78,'ReefNet E2','AS65000',True)+box(880,50,205,78,'Pacific Transit','AS65200')
a+=line(230,88,333,88,False)+line(835,88,875,88,False)
a+=line(526,76,644,76,False)+line(526,106,644,106,False)
a+=text(585,35,'core-a / core-b',22)
a+=box(300,210,260,70,'Ocean Research','AS65010')+line(430,131,430,204,False)+box(700,210,380,70,'data.oceanresearch.test')+line(565,245,695,245,False)
save('reefnet-overview.svg',a,310,'BOB1: two ReefNet routers, two core links, two upstreams, one customer')

# Request and response: separate routing decisions.
a=box(20,85,220,80,'Client')+box(440,85,220,80,'Network')+box(860,85,220,80,'Service')
a+=line(245,105,432,105)+line(666,105,854,105)+text(550,55,'Request →',25,weight=700)
a+=line(854,150,666,150)+line(432,150,245,150)+text(550,223,'← Response: independent route lookup',25)
save('response-path.svg',a,255)

# Sequence diagram, distinct from pipeline diagrams.
def sequence(name,events,caption):
 a=text(240,27,'Client',26,weight=700)+text(860,27,'Target',26,weight=700)
 a+=line(240,45,240,245,False,color='#999')+line(860,45,860,245,False,color='#999')
 for i,(label,direction) in enumerate(events):
  y=75+i*62; x,xx=(248,852) if direction=='>' else (852,248)
  a+=line(x,y,xx,y,dash=direction=='x')+text(550,y-12,label,23)
 a+=text(550,283,caption,23)
 save(name,a,305)
sequence('tcp-handshake.svg',[('SYN','>'),('SYN + ACK','<'),('ACK','>')],'TCP setup precedes the application response.')
a=text(120,25,'Writer A',24,weight=700)+text(600,25,'State owner',24,weight=700)+text(995,25,'Writer B',24,weight=700)
for x in [120,600,995]:a+=line(x,45,x,245,False,color='#999')
a+=line(592,78,128,78)+text(350,65,'Read: version 7',22)
a+=line(987,135,608,135)+text(810,123,'Update → version 8',22)
a+=line(128,195,592,195)+text(350,180,'Write if version = 7',22)+text(790,210,'Rejected: stale version',22)
a+=text(550,282,'Check and write must be atomic at the state owner.',24)
save('lost-update-sequence.svg',a,305)

# Branches: retained state and independent verification.
def branch(name,root,left,right,caption):
 a=box(380,15,340,70,root,green=True)+box(80,160,380,76,left)+box(640,160,380,76,right)
 a+=line(460,90,270,152)+line(640,90,830,152)+text(550,281,caption,23)
 save(name,a,307)
branch('confirmed-commit-branches.svg','Confirmed commit','Confirm before deadline','No confirmation: revert','Verify service before confirming. Requires target support.')

a=box(25,75,230,85,'OOB access')+box(420,75,245,85,'Console server')+box(835,75,235,85,'Router console')
a+=line(260,115,413,115)+line(670,115,828,115)+text(335,88,'IP',22)+text(750,88,'serial',22)
a+=text(550,220,'Power, emergency authentication and reachable credentials still matter.',24)
save('oob-console-path.svg',a,250)
a=box(60,60,300,85,'Backbone routing')+box(735,60,300,85,'DNS / tools')
a+=line(365,80,728,80)+text(550,59,'reachability',23)+line(728,125,365,125)+text(550,169,'recovery depends on names',23)
a+=text(550,245,'Break the loop before the outage.',27,weight=700)
save('facebook-dns-dependencies.svg',a,275)

# Timelines and measurement semantics.
flow('telemetry-timestamps.svg',['Device event','Collector','Storage','Rule'],['t_event','t_receive','t_ingest','t_evaluate'],caption='Clock offset and transport delay are different quantities.')
a=''
for y,label,times in [(80,'Schedule A',[0,10,20]),(185,'Schedule B',[5,15,25])]:
 a+=text(20,y+7,label,25,'start')+line(225,y,980,y,False,color='#999')
 a+=f'<rect x="312" y="{y-24}" width="144" height="48" fill="#eeeeee"/>'
 for t in times:a+=f'<circle cx="{240+t*24}" cy="{y}" r="8" fill="{G}"/>'
 a+=text(1060,y+8,'miss' if label.endswith('A') else 'hit',22,'end')
a+=text(520,29,'Lagoon IPv4 outage: 3–9 s',22)
for t in [0,10,20,30]:a+=text(240+t*24,225,f'{t} s',22)
a+=text(550,269,'Same 10 s interval. Different onset phase.',25)
save('sampling-phase.svg',a,285,'Synthetic six-second outage missed or detected depending on sample phase')
a=line(75,125,1030,125,False,color='#777')
for x,l,sub in [(100,'Fault','t0'),(350,'Detected','t1'),(590,'Acknowledged','t2'),(980,'Service restored','t3')]:
 a+=line(x,95,x,150,False)+text(x,73,l,23)+text(x,187,sub,24,weight=700)
a+=text(310,242,'Detection: t1 − t0',24)+text(800,242,'Recovery: t3 − t0',24)
save('incident-intervals.svg',a,275)
# Reconnect gap on a time axis: the interface flaps while the collector is disconnected.
a=f'<rect x="430" y="35" width="290" height="160" fill="{L}"/>'+text(575,25,'Connection gap',23)
a+=text(160,78,'Interface',23,anchor='end')+text(160,168,'Collector',23,anchor='end')
a+=f'<polyline points="180,55 520,55 520,95 600,95 600,55 1030,55" fill="none" stroke="{K}" stroke-width="2.5"/>'
a+=text(1040,62,'up',22,anchor='start')+text(560,120,'down',22)
for x in range(180,1031,60):
 if not 430<=x<=720:a+=f'<circle cx="{x}" cy="160" r="6" fill="{M}"/>'
a+=f'<circle cx="740" cy="160" r="10" fill="{G}"/>'+text(728,272,'Snapshot after reconnect: up',23,anchor='start')
a+=text(575,232,'The flap is never received',23)
save('gnmi-reconnect-gap.svg',a,290,'The interface goes down and up again while the collector is disconnected. The snapshot after reconnect reports up, so the flap is never received.')

# Synthetic quantitative visuals with explicit axes and denominators.
# Individual checks in sequence. The x-axis is check index, not elapsed time.
a=text(115,25,'DNS response time (ms)',23,'start')
for value in [0,250,500]:
 y=260-value*.38
 a+=line(115,y,1040,y,False,color='#ddd')+text(98,y+7,value,21,'end')
a+=line(115,260,1040,260,False)+line(115,260,115,50,False)
for value in [1,25,50,75,100]:
 x=130+(value-1)*9
 a+=line(x,260,x,267,False)+text(x,291,value,21)
mean_y=260-44*.38
a+=line(115,mean_y,1040,mean_y,False,dash=True,color='#777')
for index in range(1,101):
 value=500 if index in {12,37,56,78,94} else 20
 x=130+(index-1)*9;y=260-value*.38
 a+=f'<circle cx="{x}" cy="{y}" r="{5 if value==500 else 3}" fill="{K}"/>'
a+=text(555,111,'5 checks: 500 ms',25)
a+=text(555,145,'95 checks: 20 ms',25)
a+=text(570,215,'Mean: 44 ms',24)
a+=line(570,223,570,mean_y-4,False,color='#777')
a+=text(1040,333,'DNS check number',23,'end')
save('dns-check-latencies.svg',a,350,'Synthetic sequence of 100 DNS checks: 95 at 20 ms and 5 at 500 ms. Check number on the horizontal axis, response time in milliseconds on the vertical axis, mean 44 ms.')
# Paired observations: use actual symbols in the legend, not shape names.
a=f'<circle cx="335" cy="24" r="8" fill="{G}"/>'+text(358,32,'Method A',24,'start')
a+=f'<rect x="613" y="16" width="16" height="16" fill="{K}"/>'+text(645,32,'Method B',24,'start')
for v in [0,20,40,60]:
 x=150+v*14;a+=line(x,60,x,260,False,color='#e5e5e5')+text(x,291,v,22)
for i,(aa,bb) in enumerate(DOWNLOAD_PAIRS):
 y=78+i*41;a+=text(15,y+8,f'Pair {i+1}',24,'start')+line(150+aa*14,y,150+bb*14,y,False,color='#999')
 a+=f'<circle cx="{150+aa*14}" cy="{y}" r="8" fill="{G}"/>'
 a+=f'<rect x="{150+bb*14-7}" y="{y-7}" width="14" height="14" fill="{K}"/>'
a+=text(1020,328,'Download time (s)',24,'end')
save('paired-runs.svg',a,345,'Five synthetic paired runs: A is faster four times; its slow fifth run reverses the mean')
a=box(35,35,470,100,'Method A: 18 of 20 detected','Median among detections: 1.0 s',True)+box(595,35,470,100,'Method B: 4 of 20 detected','Median among detections: 0.5 s')
a+=text(550,180,'Synthetic example',22)
save('detection-coverage-delay.svg',a,205)

a=box(10,20,225,75,'SR Linux|counters')+box(335,20,225,75,'gNMIc')
a+=box(10,125,225,75,'Linux queues|diagnostics')+box(335,125,225,75,'Queue exporter')
a+=box(10,230,225,75,'Probes|Lagoon / Pacific')+box(335,230,225,75,'Probe exporter')
a+=box(660,20,225,285,'Prometheus')
a+=box(10,345,225,75,'SR Linux logs')+box(335,345,225,75,'Alloy')
a+=box(660,345,225,75,'Loki')+box(930,215,160,75,'Grafana',green=True)
for y in (57,162,267,382):
 a+=line(240,y,328,y)+line(565,y,653,y)
a+=line(890,162,1005,208)+line(890,382,1005,297)
a+=text(280,37,'gNMI',19)+text(280,142,'tc',19)+text(280,247,'probes',19)+text(280,362,'syslog',19)
save('reefnet-telemetry.svg',a,440)
flow('prefix-experiment.svg',['Fault injector','Fault','External probe'],['Known start and end','Affects one path','Independent outcome'],caption='Unaffected paths and address families serve as controls.')
flow('temporal-split.svg',['Train','Validate','Test'],['Fit parameters','Select settings','Evaluate once'],caption='Train on past data. Test on later data.')
a=box(10,65,290,85,'Observe old state')+box(405,65,290,85,'Move traffic')+box(800,65,290,85,'Observe old state')
a+=line(305,105,400,105)+line(700,105,795,105)+text(550,225,'Wait for updated measurements before moving traffic again.',28)
save('control-overcorrection.svg',a,265)

# Local preference decides before the AS path is compared (illustrative).
a=box(20,20,330,100,'Customer route','Longer path, LOCAL_PREF 200')+box(20,150,330,100,'Provider route','Shorter path, LOCAL_PREF 100')
a+=box(440,75,190,100,'1 Policy','Both allowed')+box(670,75,220,100,'2 LOCAL_PREF','200 wins')+box(930,75,150,100,'3 AS_PATH')
a+=f'<rect x="670" y="75" width="220" height="100" rx="8" fill="none" stroke="{G}" stroke-width="3"/>'
a+=f'<rect x="930" y="75" width="150" height="100" rx="8" fill="#ffffff" fill-opacity="0.6" stroke="none"/>'+text(1005,205,'Not reached',22,color=M)
a+=line(355,70,435,110)+line(355,200,435,140)+line(635,125,665,125)+line(885,125,925,125,dash=True)
save('local-preference.svg',a,265,'Two routes enter the BGP decision: policy allows both, the higher local preference 200 of the customer route decides, the AS path is not compared')

# Route leak: a provider route passed to another provider (AS relationships of ReefNet).
a=box(40,20,300,80,'Lagoon','AS 65100, provider')+box(760,20,300,80,'Pacific','AS 65200, provider')
a+=box(400,150,300,80,'ReefNet','AS 65000')+box(400,290,300,80,'Ocean Research','AS 65010, customer')
a+=line(550,285,550,235)+line(450,145,330,105)+line(650,145,770,105)
a+=line(830,105,690,175,color=G,dash=True)+line(405,185,230,105,color=G,dash=True)
a+=line(40,412,100,412)+text(115,420,'198.51.100.0/24 from the customer: to everyone',22,anchor='start')
a+=line(40,452,100,452,color=G,dash=True)+text(115,460,'203.0.113.128/25 from Pacific: customers only, leaked to Lagoon',22,anchor='start')
save('route-leak.svg',a,480,'ReefNet passes the customer prefix to both providers and also leaks the Pacific prefix 203.0.113.128/25 to Lagoon')
# Address bits: one cell per bit, octets apart, network bits grey, host bits or the longest match green.
def bits(addr,x0,y,cell=25,gap=10,green=lambda i:False):
 out='';bs=''.join(f'{int(o):08b}' for o in addr.split('.'))
 for i,b in enumerate(bs):
  x=x0+i*cell+(i//8)*gap;g=green(i)
  out+=f'<rect x="{x}" y="{y}" width="{cell-3}" height="36" rx="3" fill="{G if g else L}"/>'+text(x+(cell-3)/2,y+26,b,20,color='#ffffff' if g else K)
 for o,v in enumerate(addr.split('.')):out+=text(x0+o*(8*cell+gap)+4*cell,y-12,v,23)
 return out
BX=lambda i,x0,cell=25,gap=10:x0+i*cell+(i//8)*gap
a=bits('203.0.113.0',70,40,cell=28,gap=12,green=lambda i:i>=25)
a+=line(70,100,BX(25,70,28,12)-6,100,False)+text((70+BX(25,70,28,12))/2,130,'25 network bits: 203.0.113.0/25',23)
a+=line(BX(25,70,28,12),100,BX(32,70,28,12)-15,100,False,color=G)+text(BX(32,70,28,12)-15,165,'7 host bits: 128 addresses, .0 to .127',23,anchor='end')
save('prefix-bits.svg',a,180,'The 32 bits of 203.0.113.0/25: the first 25 name the network, the last 7 number 128 addresses')
a=text(210,32,'Destination',22,anchor='end')+bits('198.51.100.200',230,40)
for r,(pre,n,hop) in enumerate([('0.0.0.0/0',0,'10.0.0.1'),('198.51.100.0/24',24,'10.0.0.2'),('198.51.100.128/25',25,'10.0.0.3')]):
 y=110+r*50;g=n==25;end=BX(n,230)-(3 if n else 0)
 a+=text(210,y+24,pre,22,anchor='end')
 if n:a+=f'<rect x="230" y="{y}" width="{end-230}" height="32" rx="3" fill="{G if g else "#bdbdbd"}"/>'
 a+=text(end+14,y+24,'→ '+hop,22,anchor='start',weight=700 if g else 400)
save('lpm-bits.svg',a,270,'Destination 198.51.100.200 in bits. 0.0.0.0/0 matches no bits, 198.51.100.0/24 matches 24, 198.51.100.128/25 matches 25 and wins with next hop 10.0.0.3')
# Policy inheritance of the BGP groups on edge01, before and after deleting the lagoon-v4 override.
a=''
for k,(x,title,after) in enumerate([(0,'Before the delete',False),(570,'After the delete',True)]):
 a+=text(x+265,28,title,24,weight=700)+box(x+110,45,310,80,'BGP instance','EXPORT-BGP')
 a+=box(x+5,200,255,80,'lagoon-v4','EXPORT-BGP' if after else 'BLOCK-CUSTOMER-V4',green=after)+box(x+285,200,235,80,'lagoon-v6','EXPORT-BGP')
 a+=line(x+340,130,x+400,195,dash=True)
 if after:a+=line(x+190,130,x+130,195,dash=True,color=G)+f'<rect x="{x+5}" y="200" width="255" height="80" rx="8" fill="none" stroke="{G}" stroke-width="3"/>'
a+=line(40,320,100,320,False,dash=True)+text(115,328,'inherits the instance policy',22,anchor='start')
save('policy-inheritance.svg',a,345,'Before the delete lagoon-v4 has its own export policy BLOCK-CUSTOMER-V4 and lagoon-v6 inherits EXPORT-BGP. After the delete both groups inherit EXPORT-BGP.')
# MAPE-K (Kephart and Chess 2003): four steps around shared knowledge, closed through the network.
a='';w=230;gap=46
for i,(l,sub) in enumerate([('Monitor','Day 3'),('Analyze','Day 2'),('Plan','Day 2'),('Execute','Day 2')]):
 x=20+i*(w+gap);a+=box(x,20,w,96,l,sub)
 if i<3:a+=line(x+w+8,68,x+w+gap-8,68)
 a+=line(x+w/2,124,x+w/2,160,arrow=False,dash=True)
a+=box(130,160,840,66,'Knowledge','Intent, inventory, documentation')
a+=box(20,270,1060,66,'ReefNet routers and services')
a+=line(75,264,75,124)+line(1025,124,1025,264)
save('mape-k.svg',a,350,'MAPE-K loop: monitor, analyze, plan and execute around shared knowledge')
flow('react-loop.svg',['Reason','Act','Observe'],['Choose the next step','Call a tool','Read the result'],caption='Repeat until the goal is reached or a limit stops the loop.')
# Reinforcement learning: the policy acts, the environment answers with state and reward.
a=box(60,80,330,110,'Agent','policy')+box(710,80,330,110,'Environment','the network')
a+=line(395,105,703,105)+text(550,90,'action',24)
a+=line(703,165,395,165)+text(550,200,'new state + reward',24)
a+=text(550,265,'Goal: the highest total reward over time.',24)
save('rl-loop.svg',a,285,'Reinforcement learning loop: the agent sends an action to the environment and receives a new state and a reward')
# Decision tree: each split asks one question, each leaf holds a prediction.
a=box(400,15,300,70,'Hour 8 to 18?')
a+=box(150,145,300,70,'Weekday?')+box(700,145,300,70,'Low','40 Mbit/s')
a+=box(20,275,280,70,'High','120 Mbit/s')+box(330,275,280,70,'Medium','80 Mbit/s')
a+=line(500,90,330,140)+line(600,90,820,140)+text(390,118,'yes',22)+text(730,118,'no',22)
a+=line(250,220,170,270)+line(350,220,450,270)+text(190,250,'yes',22)+text(430,250,'no',22)
a+=text(830,300,'Leaves hold the prediction.',23)+text(830,333,'Training chooses the questions.',23)
save('decision-tree.svg',a,360,'Illustrative decision tree predicting link load from hour and weekday')

# Overfitting: training error keeps falling, test error turns up again.
a=line(110,270,1000,270,False,color='#777')+line(110,270,110,30,False,color='#777')
a+=text(555,302,'Model complexity →',23)+text(120,25,'Error',23,'start')
a+=f'<path d="M130,80 C330,190 600,235 980,252" fill="none" stroke="#999" stroke-width="3" stroke-dasharray="8 6"/>'
a+=f'<path d="M130,60 C330,170 470,190 560,185 C700,175 850,115 980,65" fill="none" stroke="{K}" stroke-width="3"/>'
a+=text(985,232,'Training error',22,'end')+text(985,52,'Test error',22,'end')
a+=line(545,195,545,270,False,dash=True)
a+=text(200,335,'Underfit',22)+text(545,335,'Best on held-out data',22)+text(900,335,'Overfit',22)
save('overfitting.svg',a,350,'Training error falls with model complexity while test error first falls and then rises')
# The empirical cycle: two rows, the second row returns to the first.
a=''
for i,label in enumerate(['Observe','Question','Hypothesis','Prediction','Experiment','Analysis','Claim','Review']):
 x=30+(i%4)*275; y=20+(i//4)*155
 a+=text(x+10,y+28,f'{i+1:02}',22,'start',G,700)
 a+=text(x+110,y+65,label,29,weight=700)
 a+=line(x+10,y+85,x+210,y+85,False,color='#ccc')
 if i%4<3:a+=line(x+218,y+59,x+263,y+59)
a+=f'<path d="M1080,79 V145 H15 V214 H27" fill="none" stroke="#777" stroke-width="2" marker-end="url(#arrow-grey)"/>'
a+=text(550,319,'Review leads to new observations. A failed prediction is a result too.',24)
save('empirical-cycle.svg',a,345,'Empirical cycle: observe, question, hypothesis, prediction, experiment, analysis, claim, review')
flow('flow-prediction-pipeline.svg',['Capture','Anonymize','Enrich','Label','Train + test'],['Data center flows','Hide addresses','Add context','3 classes','On the stream'],caption='In a data-driven paper, the pipeline is part of the contribution.')
flow('agent-boundary.svg',['Planner','Enforced tool','Network','Verifier'],['Proposes action','Scope + permission','Actual state','Independent probe'],caption='Authorization stays outside the planner.')

# Research workshops: each output becomes the input to the next meeting.
a=''
for i,(date,label,output) in enumerate([
 ('30 Oct','Topic','Project proposal'),('13 Nov','Design','Study protocol'),
 ('27 Nov','Argument','Evidence + limits'),('11 Dec','Evaluate','Evidence + draft'),
 ('22 Jan','Review','Revised paper'),('5 Feb','Reproduce','Repeat one result')]):
 x=25+(i%3)*365; y=10+(i//3)*155
 a+=text(x+155,y+25,date,22,color=M)
 a+=box(x,y+42,310,82,label,output)
 if i%3<2:a+=line(x+320,y+83,x+350,y+83)
a+='<path d="M1075,93 V150 H10 V248 H23" fill="none" stroke="#777" stroke-width="2" marker-end="url(#arrow-grey)"/>'
save('research-journey.svg',a,295,'Six workshops develop one project from research question to reproducible result')

# An explicit example of narrowing, with room to read each question.
a=''
for i,(label,content) in enumerate([
 ('Interest','Service monitoring'),('Problem','A short outage can fall between HTTP checks'),
 ('Question','How often does each probe schedule miss an outage?'),
 ('Scope','Lagoon HTTP path, outage duration, requests sent')]):
 y=20+i*72
 a+=text(25,y+27,label,24,'start',weight=700)
 a+=text(225,y+27,content,24,'start')
 if i<3:a+=line(190,y+39,190,y+69)
save('question-funnel.svg',a,310,'Narrow an interest through a problem and question to an explicit study scope')

flow('review-selection.svg',['Identify','Deduplicate','Screen','Include'],
 ['Search records','Link versions','Apply criteria','Chart or extract'],
 caption='Report how many papers you excluded and why.')
flow('design-logic.svg',['Question','Construct','Measure','Inference'],
 ['What is unknown?','What does it mean?','What is measurable?','What follows?'],
 caption='State assumptions and alternative explanations at every step.')

# Synthetic factorial means: the treatment effect changes with workload.
a=line(150,250,790,250,False)+line(150,250,150,30,False)
a+=text(150,20,'Completion time (ms), lower is better',23,'start')
for value,y in [(0,250),(50,150),(100,50)]:
 a+=text(125,y+8,value,22,'end')+line(150,y,790,y,False,color='#ddd')
a+=line(230,150,690,50,False,color=K)+line(230,210,690,30,False,dash=True,color=M)
for x,y in [(230,150),(690,50)]:a+=f'<circle cx="{x}" cy="{y}" r="6" fill="{K}"/>'
for x,y in [(230,210),(690,30)]:a+=f'<rect x="{x-5}" y="{y-5}" width="10" height="10" fill="{M}"/>'
a+=text(230,285,'Light workload',24)+text(690,285,'Heavy workload',24)
a+=text(820,68,'Without A: 50 → 100',22,'start')+text(820,108,'With A: 20 → 110',22,'start')
a+=text(820,174,'Effect of A:',24,'start',weight=700)+text(820,211,'−30 ms → +10 ms',24,'start')
save('factor-interaction.svg',a,310,'Synthetic factorial example: component A reduces completion time under light load but increases it under heavy load')


# IPv6 path MTU: the router reports, only the sender adapts.
a=''
for x,l,sub in [(150,'Sender',''),(550,'Router','next link: MTU 1,400'),(950,'Receiver','')]:
 a+=text(x,27,l,26,weight=700)+line(x,45,x,250,False,color='#999')
 if sub:a+=text(x,272,sub,21,color=M)
a+=line(158,85,542,85)+text(350,72,'1,500-byte packet',23)+text(575,92,'✕',26,'start',weight=700)
a+=line(542,150,158,150)+text(350,137,'Packet Too Big: MTU 1,400',23)
a+=line(158,215,942,215)+text(550,202,'1,400-byte packets',23)
a+=text(550,315,'The router drops and reports. Only the sender makes packets smaller.',23)
save('pmtud-sequence.svg',a,335,'IPv6 path MTU discovery: router drops a 1500-byte packet, returns ICMPv6 Packet Too Big, sender resends with 1400 bytes')
flow('flow-export.svg',['Packets','Flow cache','Exporter','Collector'],['Read headers','One entry per flow','Template + records','Decode + store'],caption='An entry leaves the cache when the flow ends or a timeout expires.')

# Probe loop and scrape run on separate clocks.
X=lambda t:180+t*170
a=text(20,87,'Probe results',24,'start')+text(20,192,'Scrapes',24,'start')
a+=f'<rect x="{X(3.3)}" y="66" width="{X(4.3)-X(3.3)}" height="28" fill="#eeeeee"/>'
a+=line(180,80,1040,80,False,color='#999')+line(180,185,1040,185,False,color='#999')
for r,s in [(.1,.5),(1.2,1.5),(2.3,2.5),(2.3,3.5),(4.3,4.5)]:
 a+=line(X(s),177,X(r),88,False,dash=True,color='#999')
for r in [.1,1.2,2.3]:a+=f'<circle cx="{X(r)}" cy="80" r="9" fill="{K}"/>'
a+=f'<circle cx="{X(4.3)}" cy="80" r="9" fill="#fff" stroke="{K}" stroke-width="3"/>'+text(X(4.3),55,'timeout',21)
for s in [.5,1.5,2.5,3.5,4.5]:a+=f'<rect x="{X(s)-8}" y="177" width="16" height="16" fill="{K}"/>'
for t in range(6):a+=text(X(t),232,f'{t} s',21)
a+=text(550,280,'Each scrape copies the newest result. Two scrapes can return the same one.',23)
save('scrape-clocks.svg',a,300,'Probe results and Prometheus scrapes on separate clocks; the scrapes at 2.5 s and 3.5 s return the same result')


# Search arrows show where the reader goes, not the direction of a citation.
a=box(390,20,320,80,'Relevant starting paper','From the keyword search')
a+=box(20,20,280,80,'Backward search','Read its references')
a+=box(800,20,280,80,'Forward search','Cited by: papers citing it')
a+=line(385,60,305,60)+line(715,60,795,60)
a+=box(350,200,400,80,'Screen new papers','Keep relevant, unseen studies')
a+=line(160,105,160,240,False)+line(160,240,345,240)
a+=line(940,105,940,240,False)+line(940,240,755,240)
a+=line(550,195,550,105)+text(570,150,'Repeat for each new match',22,'start')
save('snowballing.svg',a,300,'Snowballing: search the references and citing papers of a relevant starting paper, screen new records, and repeat both searches for each eligible new paper')


# Workshop sequence and the download comparison.
flow('workshop-thread.svg', ['Study design', 'Data analysis', 'Evaluation'],
     ['Plan the comparison', 'Interpret the evidence', 'Test the boundaries'], height=175)
a=''
for i,(label,sub) in enumerate([('Reset + check','Same initial state'),('Method A or B','Randomized first'),('Reset + check','Same initial state'),('Other method','Independent checks')]):
 x=15+i*275
 a+=box(x,35,245,110,label,sub)
 if i<3:a+=line(x+248,90,x+270,90)
save('download-pair.svg',a,180,'A matched pair: reset and verify, run the first randomized method, reset and verify again, run the other method')
a=''
for i,label in enumerate(['Run 1','Run 2','Run 3']):
 x=35+i*365
 a+=box(x,20,300,70,label,'Fresh reset')
 a+=line(x+150,95,x+150,130)
 for j in range(8):a+=f'<circle cx="{x+30+j*34}" cy="155" r="5" fill="{K}"/>'
 a+=text(x+150,205,'Probe results',23)
a+=text(550,265,'Each reset starts a new run.',25,weight=700)
save('research-units.svg',a,295,'Three injected outages each contain many probe results. Each outage is one experimental unit.')
# Interaction as an explicitly illustrative result, measured in seconds.
a=text(40,30,'Mean detection delay (s)',23,'start')
for v in [0,10,20,30]:
 y=255-v*6;a+=line(150,y,790,y,False,color='#ddd')+text(120,y+8,v,22)
a+=text(210,295,'Low load',24)+text(720,295,'High load',24)
for vals,color,lab,yy in [([4,24],K,'A: 1 s probes',80),([10,14],M,'B: 5 s probes',120)]:
 a+=line(210,255-vals[0]*6,720,255-vals[1]*6,False,color=color)
 for x,v in zip([210,720],vals):
  a+=f'<circle cx="{x}" cy="{255-v*6}" r="7" fill="{color}"/>'+text(x-16 if x<500 else x+16,255-v*6+8,v,23,'end' if x<500 else 'start')
 a+=line(850,yy-8,895,yy-8,False,color=color)+text(910,yy,lab,22,'start')
a+=text(900,210,'Illustrative values',21)
save('download-interaction.svg',a,320,'Illustrative interaction: rule A alerts after 4 seconds at low load and 24 at high load, rule B after 10 and 14 seconds. The earlier rule changes with load.')
# Paired dot plot: one row per outage, A filled, B open, joined per pair.
X=lambda v:200+v*15
a=text(170,30,'Outage',24,'end',weight=700)
a+=f'<circle cx="760" cy="22" r="8" fill="{K}"/>'+text(778,30,'Rule A',24,'start')
a+=f'<circle cx="890" cy="22" r="8" fill="#fff" stroke="{K}" stroke-width="2.5"/>'+text(908,30,'Rule B',24,'start')
for i,(va,vb) in enumerate(DOWNLOAD_PAIRS):
 y=75+i*40;a+=text(170,y+8,i+1,24,'end')+line(X(va),y,X(vb),y,False,color='#999')
 a+=f'<circle cx="{X(va)}" cy="{y}" r="8" fill="{K}"/><circle cx="{X(vb)}" cy="{y}" r="8" fill="#fff" stroke="{K}" stroke-width="2.5"/>'
a+=line(200,262,960,262,False)
for v in [0,10,20,30,40,50]:a+=text(X(v),295,v,24)
a+=text(960,335,'Detection delay (s)',24,'end')
save('download-distribution.svg',a,350,'Detection delay of rules A and B for five paired outages. A alerts after 3 to 4 seconds in four outages and after 46 seconds in one. B alerts after 8 to 10 seconds each time. A line joins the two values of each outage.')
a=text(550,30,'Same study design, different independent samples',25,weight=700)
a+=line(550,55,550,255,False,dash=True,color=K)
for i,(lo,hi,mid) in enumerate([(330,630,480),(460,770,615),(300,590,445),(600,910,755),(400,710,555)]):
 y=75+i*40;a+=text(85,y+7,f'Study {i+1}',22,'start')+line(lo,y,hi,y,False)
 a+=f'<circle cx="{mid}" cy="{y}" r="6" fill="{K}"/>'
a+=text(550,290,'Fixed population mean',23)+text(550,330,'Schematic intervals, not results from our five outages',22)
save('research-intervals.svg',a,355,'Schematic repeated-study confidence intervals around estimates. The fixed population mean is a vertical line. Some intervals miss it. Five drawn intervals do not represent an empirical 95 percent coverage rate.')
a=text(550,30,'Target: time from fault to alert',25,weight=700)
a+=line(700,55,700,245,False,dash=True,color=K)
for i,(lab,lo,hi,mid) in enumerate([('Few runs',220,650,435),('Many runs',360,510,435)]):
 y=105+i*95;a+=text(30,y+8,lab,24,'start')+line(lo,y,hi,y,False)
 a+=f'<circle cx="{mid}" cy="{y}" r="7" fill="{K}"/>'
a+=text(435,270,'From first failed probe',23)+text(825,220,'From the fault',23)
a+=text(550,325,'A wrong endpoint stays wrong when measured more precisely.',24)
save('research-bias.svg',a,350,'Conceptual bias diagram: more outages narrow uncertainty around a delay measured from the first failed probe, which comes after the fault.')
flow('prediction-action.svg',['Predict load','Choose action','Apply change','Verify benefit'],
     ['Forecast error','Constraints + cost','Delay + dynamics','Service + side effects'],height=175)
flow('review-trace.svg',['Claim','Comparison','Run records','Procedure'],
     ['What is the claim?', 'What supports it?', 'What was included?', 'How was it obtained?'],height=175)

print(f'{len(list(R.glob("*.svg")))} SVG diagrams written.')

# Short workshop process diagrams. These describe methods, not measurements.
for filename, labels, description in [
 ('forecast-evaluation.svg', ['Past observations','Fit and tune','Forecast','Later test'], 'Fit using past observations and evaluate forecasts against later observations.'),
 ('intent-assurance.svg', ['Intent','Translate','Configure','Observe','Assure'], 'Translate an intent into configuration and observe whether the intended outcome holds.'),
 ('agent-verification.svg', ['Observe','Choose action','Execute','Verify'], 'An agent selects and executes an allowed action, then verifies its effects.'),
]:
 width=1000/len(labels)-25
 a=''
 for i,label in enumerate(labels):
  x=50+i*(width+25)
  a+=box(x,45,width,90,label)
  if i<len(labels)-1:
   a+=line(x+width+2,90,x+width+23,90)
 save(filename,a,180,description)
