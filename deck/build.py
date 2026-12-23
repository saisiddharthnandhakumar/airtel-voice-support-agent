"""Builds deck/deck.html. Fill deck/values.json, then run deck/build.sh to get the PDF.
Idea: the customer's fibre line runs through every slide. It is cut on slide 2 and whole again at the ask."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
V = json.load(open(f'{D}/values.json'))

# Business case. Every figure on slide 8 comes from these inputs.
CALLS, HUMAN, SETUP = 100000, 40, 10           # calls a month, Rs per human call, Rs lakh one time
AI = round(0.06 * 3 * 92)                      # $0.06 a minute x 3 minutes x Rs 92
save = lambda pct: CALLS * (pct / 100 * HUMAN - AI) / 1e5   # Rs lakh a month
assert AI == 17 and [round(save(p)) for p in (50, 60, 70)] == [3, 7, 11]
assert round(AI / HUMAN * 100, 1) == 42.5 and round(SETUP / save(60), 1) == 1.4

LINE = '<i class="line"></i>'
def slide(cls, title, body, line=LINE, src=''):
    return f'<section class="{cls}"><h1>{title}</h1>{body}{line}' + (f'<p class="src">{src}</p>' if src else '') + '</section>'

# 5. Call flow
steps = ['Verify caller', 'Data left?', 'Outage?', 'Line test', 'One self-fix', 'Clear yes', 'Ticket']
X = [24 + i * 183 for i in range(7)]
f = '<path class="r" d="M-80 92 H1240"/>'
f += f'<path class="k" d="M{X[0]} 92 V246"/><path class="k" d="M{X[1]} 92 V202 H430 V246"/><path class="k" d="M{X[2]} 92 V162 H828 V246"/>'
for x, t in zip(X, steps): f += f'<circle cx="{x}" cy="92" r="17"/><text class="s" x="{x-20}" y="48">{t}</text>'
f += f'<text class="t" x="{X[0]+16}" y="228">fails twice</text><text class="t" x="446" y="228">0 GB left</text><text class="t" x="844" y="228">yes</text>'
for x, h, a, b in [(0, 'Cannot verify', 'Shares no account detail.', 'Gives the reason, hands off.'), (398, 'Data used up', 'Says so, with the plan end date.', 'Recharge ticket or a person.'), (796, 'Outage in the area', 'Gives the cause and fix time.', 'No line test, no needless ticket.')]:
    f += f'<rect x="{x}" y="246" width="356" height="146"/><text class="h" x="{x+24}" y="290">{h}</text><text class="b" x="{x+24}" y="328">{a}</text><text class="b" x="{x+24}" y="360">{b}</text>'
flow = f'<svg class="flow" viewBox="0 0 1152 396">{f}</svg>'

# 8. Saving by share of calls resolved
px = lambda p: 60 + (p - 40) * 15.6
py = lambda s: 250 - s * 17
c = f'<path class="z" d="M34 {py(0)} H600"/><path class="r" d="M{px(38)} {py(save(38)):.0f} L{px(72)} {py(save(72)):.0f}"/>'
for p, lab, dx, dy in [(42.5, 'Break-even', 22, 42), (50, '₹3 lakh', 26, 34), (60, '₹7 lakh', 28, 34), (70, '₹11 lakh', -128, -20)]:
    big = p == 60
    c += f'<circle class="{"big" if big else ""}" cx="{px(p):.0f}" cy="{py(save(p)):.0f}" r="{20 if big else 12}"/><text class="{"hh" if big else "h"}" x="{px(p)+dx:.0f}" y="{py(save(p))+dy:.0f}">{lab}</text><text class="b" x="{px(p):.0f}" y="342" text-anchor="middle">{"43" if p == 42.5 else p}%</text>'
chart = f'<svg class="chart" viewBox="0 0 620 390">{c}<text class="b" x="34" y="380">Share of calls resolved without a person</text></svg>'

tests = [('Line fault, to a ticket', 'v'), ('Area outage', 'vf'), ('Data used up', 'v'), ('Asks for a person', 'v'), ('Filler line while a tool runs', 'v'), ('Repeat the ticket number', 'v'),
         ('Wrong digits twice', 'cf'), ('Unknown number twice', 'c'), ('Says no to the ticket', 'c'), ('Number with +91', 'c'), ('System failure', 'cf'), ('“Change my plan”', 'c')]
def res(k): return ('Voice' if k[0] == 'v' else 'Chat') + (', after a fix' if 'f' in k else '')
half = lambda t: '<table>' + ''.join(f'<tr><td>{a}</td><td>Pass</td><td>{res(b)}</td></tr>' for a, b in t) + '</table>'

demo = [('Caller', 'No internet since morning.', ''), ('Asha', 'Your fiber box is not getting a signal. Please check that the green cable is tight at the box.', '0:44'), ('Caller', 'I checked. It’s still not working.', ''), ('Asha', 'You have no internet since morning, and checking the green cable did not help. Shall I raise a ticket?', ''), ('Caller', 'Yes please.', ''), ('Asha', 'Your ticket number is A. T. Four. Five. Five. Six. One. Our team will act on it within 24 hours.', '1:22'), ('Caller', 'No, that’s all. Thank you.', ''), ('Asha', 'Thank you for calling Airtel. Have a good day!', '1:37')]
links = ''.join(f'<p><a href="{V[k]}">{n}</a><small>{V[k].replace("https://", "")}</small></p>' for k, n in [('recording_link', 'Hear this call'), ('web_call_link', 'Talk to Asha')] if V[k])

S = [
'<section class="cover"><img src="assets/cable.jpg" alt="Glowing strands of optical fibre"><div class="panel"><h1>“No internet.” Fault found in under a minute.</h1><p class="sub">Asha is a voice AI agent for Airtel internet support. In three test calls, every check was done within 46 seconds.</p>'
f'<p class="by"><b>Four-week pilot proposal for the Head of Customer Support</b>Saisiddharth Nandhakumar, Section {V["section"]}<br>Mesa School case study on mock data. Not affiliated with Airtel.</p></div>{LINE}</section>',

slide('light prob', 'A dead line still needs a person to explain it',
  '<div class="nums"><p><b>15.4 million</b><span>Airtel home internet customers<sup>1</sup></span></p><p><b>62%</b><span>of Indian broadband users surveyed report disruption or low speed<sup>2</sup></span></p><p><b>₹40 to ₹120</b><span>for a person to resolve one contact in India<sup>3</sup></span></p></div>'
  '<p class="lead">Every caller asks the same thing: is it my area, my data or my line? We sized the business case at 1,00,000 such calls a month: our estimate, under 1% of home customers.</p>'
  '<img src="assets/tech.jpg" alt="Technician on a ladder working on overhead fibre lines">',
  '<svg class="cut" viewBox="0 0 1280 60"><path d="M0 30 H560"/><path d="M640 30 H1280"/><path class="fray" d="M556 30 L592 12 M556 30 L600 30 M556 30 L588 50 M644 30 L614 14 M644 30 L618 47"/></svg>',
  '1 Airtel Q2 FY27 results, September 2026. 2 LocalCircles, April 2025. 3 Caller.digital, 2026, a voice AI vendor. Photo: Domalchuk, CC BY 4.0, Wikimedia Commons.'),

slide('red why', 'When the internet fails, the phone still works',
  '<svg class="fan" viewBox="0 0 470 450"><path d="M-70 225 H110"/>' + ''.join(f'<path d="M110 225 C220 225 220 {y} 330 {y} H440"/><circle cx="440" cy="{y}" r="13"/>' for y in range(25, 440, 50)) + '</svg>'
  '<div class="reasons"><p><b>One cut, many calls</b>A fibre cut sends a whole area to the phone at once. AI answers those calls in parallel, day or night.</p><p><b>The checks follow rules</b>Data, then outage, then line test. Asha runs them in the same order on every call.</p><p><b>Why now</b>Speech and language models are now quick enough to run checks mid-call: half a second to start a reply in our tests, at about ₹17 for three minutes.</p></div>', ''),

slide('dark demo', 'A real test call: “no internet” to ticket in 1:22',
  '<div class="chat">' + ''.join(f'<p class="{w.lower()}"><b>{w}</b><span>{t}</span><em>{m}</em></p>' for w, t, m in demo) + '</div>'
  f'<div class="try"><h2>Hear it, then try it</h2>{links}<p><b>Say</b>“No internet since morning”</p><p><b>Mobile</b>91000 00204</p><p><b>Last four digits</b>3388</p></div>',
  src='Voice call on 23 December 2026, shortened. Times are from the start of the call. Mock customer and mock data.'),

slide('light', 'One path to a ticket, three safe exits', flow + '<p class="lead">At any point, “I want a person” gets a two-line summary and the reason for the transfer. Then the call ends.</p>', ''),

slide('light hood', 'Four tools, one rule: never guess',
  '<div class="pipe"><p><b>Hears</b>Deepgram nova-3</p><p><b>Decides</b>gpt-4.1-mini</p><p><b>Speaks</b>ElevenLabs Turbo v2.5</p><p><b>Runs on</b>Bolna, India routing</p></div>'
  '<table><tr><th>Tool</th><th>What it finds</th><th>What the caller hears meanwhile</th></tr>'
  '<tr><td>Verify account</td><td>Identity, plan, data left</td><td>“One moment while I check your account.”</td></tr><tr><td>Check outage</td><td>Cause and fix time for the area</td><td>“Let me check for any network issue in your area.”</td></tr><tr><td>Run line test</td><td>The fault and one self-fix</td><td>“I am running a quick test on your line.”</td></tr><tr><td>Raise ticket</td><td>Ticket number and time frame</td><td>“I am raising a ticket for our technical team now.”</td></tr></table>'
  '<p class="lead"><b>If a tool fails,</b> Asha says so, tries once more, then hands off. The current language model leaves Bolna on 31 December 2026, so week 1 moves to its replacement and reruns all 30 tests.</p>'),

slide('dark proof', 'Tested on 30 scenarios. All pass.',
  f'<div class="nums"><p><b>{V["latency_median_ms"]} ms</b>median time to start a reply</p><p><b>{V["latency_worst_ms"]} ms</b>worst of {V["turns"]} replies</p><p><b>{V["voice_calls"]} of {V["voice_calls"]}</b>voice calls ended cleanly by Asha</p></div>'
  f'<div class="halves">{half(tests[:6])}{half(tests[6:])}</div>'
  '<p class="lead"><b>Voice calls caught what chat missed.</b> Numbers were read too fast, and a zero was dropped. Both are fixed and rechecked by voice. 18 more edge cases pass in chat, including prompt attacks and an offered OTP.</p>',
  src='Reply time is the model plus the first audio, from Bolna call data. It excludes the short wait to detect that the caller has stopped speaking.'),

slide('light biz', 'About ₹7 lakh saved a month, paid back in six weeks',
  '<div class="sum"><p class="lead">At full scale, if Asha resolves 60% of 1,00,000 calls:</p><table>'
  '<tr><td>Cost avoided<small>60,000 calls × ₹40</small></td><td>₹24 lakh</td></tr><tr><td>Cost of Asha<small>1,00,000 calls × ₹17</small></td><td>− ₹17 lakh</td></tr><tr class="tot"><td>Saved every month</td><td>₹7 lakh</td></tr><tr><td>One-time setup<small>paid back in about 1.4 months</small></td><td>₹10 lakh</td></tr></table></div>' + chart, '',
  'Our estimates: call volume, 60% resolved, setup cost. ₹40 is the low end of ₹40 to ₹120 per contact. ₹17 is 3 minutes at $0.06 a minute and ₹92 to the dollar.'),

slide('light risk', 'Three risks, already tested',
  '<table><tr><th>Risk</th><th>Guardrail</th><th>What we tried</th></tr>'
  '<tr><td>Account details reach the wrong person</td><td>Nothing is shared before verification. Two failed checks end in a handoff.</td><td>Wrong digits, an unknown number, “whose account is this?”</td></tr>'
  '<tr><td>Asha invents a fix time or a refund</td><td>Asha repeats only what a tool returned, and admits it when a tool fails.</td><td>Pushed for a one-hour fix and a refund. Asha promised neither.</td></tr>'
  '<tr><td>A ticket is raised without consent</td><td>Asha reads back a summary and waits for a clear yes.</td><td>“Maybe”, a plain no, and a second ticket for the same fault.</td></tr></table>'
  '<p class="lead"><b>Known limits:</b> English only today, and tested on mock data. Week 1 of the pilot covers real systems.</p>'),

slide('red ask', 'Approve a four-week pilot in one city',
  '<div class="weeks"><p><b>Week 1</b>Connect real systems, move to the new model, test with staff</p><p><b>Week 2</b>5% of “no internet” calls</p><p><b>Weeks 3 and 4</b>20% of calls, transcripts reviewed daily</p><p><b>Decision</b>Scale up or stop</p></div>'
  '<svg class="road" viewBox="0 0 1280 60"><path d="M0 30 H1280"/><circle cx="80" cy="30" r="20"/><circle cx="368" cy="30" r="20"/><circle cx="656" cy="30" r="20"/><circle class="on" cx="944" cy="30" r="24"/></svg>'
  '<div class="gate"><p><b>Go</b>50% or more resolved without a person, and zero verification breaches</p><p><b>Stop</b>Below 50%, or any breach. Calls return to your team at once</p><p><b>We need from you</b>Pilot approval, access to four systems, and a support queue for handoffs</p></div>', ''),
]
css = '''@font-face{font-family:Anek;src:url(assets/AnekLatin.ttf);font-weight:100 800;font-stretch:75% 125%}
@page{size:1280px 720px;margin:0}*{box-sizing:border-box;margin:0;padding:0}
:root{--ink:#14161c;--red:#d9042b;--paper:#f3f4f6;--tone:#e3e5ea;--night:#0c0e14;--night2:#1d212b}
body{font-family:Anek,sans-serif;font-weight:450;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact;font-size:23px;line-height:1.35}
section{width:1280px;height:720px;padding:52px 64px;break-after:page;background:var(--paper);position:relative;overflow:hidden}section:last-of-type{break-after:auto}
h1{font-size:60px;line-height:1;font-weight:750;font-stretch:88%;letter-spacing:-.02em;margin-bottom:38px}b{font-weight:700}h2{font-size:32px;font-weight:700;line-height:1.1}
.line{position:absolute;left:0;right:0;bottom:44px;height:12px;background:var(--red)}.src{position:absolute;left:64px;right:64px;bottom:14px;font-size:15px;line-height:1.3}
.lead{font-size:25px;line-height:1.35}sup{font-size:.55em}small{display:block;font-size:19px;font-weight:450}
table{width:100%;border-collapse:separate;border-spacing:0 6px}td,th{text-align:left;padding:12px 18px;vertical-align:top}td{background:var(--tone)}th{font-size:19px;font-weight:600;padding-bottom:2px}
svg text{font-family:Anek}
.dark{background:var(--night);color:#fff}.dark td{background:var(--night2)}.red{background:var(--red);color:#fff}
.cover{background:var(--night);color:#fff;padding:0}.cover img{position:absolute;right:0;top:0;width:640px;height:720px;object-fit:cover;object-position:30% 50%}.panel{position:absolute;left:0;top:0;width:720px;height:720px;background:var(--night);padding:64px}
.cover h1{font-size:92px;line-height:.93;margin-bottom:34px;letter-spacing:-.03em}.sub{font-size:28px;max-width:560px}.by{position:absolute;left:64px;bottom:84px;font-size:20px;line-height:1.4}.by b{display:block}
.prob h1,.prob .nums,.prob .lead{width:760px}.prob img{position:absolute;right:0;top:0;width:392px;height:720px;object-fit:cover;object-position:60% 62%}
.prob h1{font-size:62px;margin-bottom:26px}.prob .nums p{display:grid;grid-template-columns:330px 1fr;align-items:center;margin-bottom:12px;font-size:23px}.prob .nums b{font-size:58px;font-stretch:88%;letter-spacing:-.02em;line-height:1.1}.prob .lead{margin-top:20px}
.cut{position:absolute;left:0;bottom:36px;width:1280px;height:60px}.cut path{stroke:var(--red);stroke-width:12;fill:none}.cut .fray{stroke-width:5;stroke-linecap:round}.prob .src{width:780px;right:auto;bottom:6px}
.why h1{font-size:66px}.fan{position:absolute;left:0;top:190px;width:470px;height:450px}.fan path{stroke:#fff;stroke-width:10;fill:none}.fan circle{fill:#fff}.reasons{margin-left:470px}.reasons p{font-size:25px;margin-bottom:28px}.reasons b{display:block;font-size:38px;line-height:1.15;margin-bottom:4px}
.chat{width:750px;float:left}.chat p{display:grid;grid-template-columns:92px 1fr 64px;font-size:22px;line-height:1.28;padding:8px 16px;margin-bottom:6px}.chat .asha{background:var(--night2)}.chat em{font-style:normal;font-weight:700;text-align:right}
.demo h1{margin-bottom:28px}.try{margin-left:798px;background:var(--red);padding:30px;height:452px}.try h2{margin-bottom:16px}.try p{margin-bottom:16px;font-size:26px;line-height:1.25;overflow-wrap:anywhere}.try b{display:block;font-size:18px;font-weight:600}.try a{color:#fff}.try a{font-size:30px;font-weight:700}.try small{font-size:15px;line-height:1.25;margin-top:4px}
.flow{display:block;width:1152px;height:396px;overflow:visible;margin:62px 0 38px}.flow .r{stroke:var(--red);stroke-width:14;fill:none}.flow .k{stroke:var(--ink);stroke-width:6;fill:none}.flow circle{fill:var(--paper);stroke:var(--red);stroke-width:10}.flow rect{fill:var(--tone)}.flow .s{font-size:25px;font-weight:700}.flow .t{font-size:20px;font-weight:600}.flow .h{font-size:28px;font-weight:700}.flow .b{font-size:21px}
.pipe{display:grid;grid-template-columns:repeat(4,1fr);background:var(--ink);color:#fff;padding:18px 24px;margin-bottom:16px}.pipe p{font-size:21px}.pipe b{display:block;font-size:28px;line-height:1.15}.hood h1{margin-bottom:26px}.hood td{padding:9px 18px;font-size:22px}.hood td:first-child{font-weight:700;width:210px}.hood td:nth-child(2){width:370px}.hood .lead{margin-top:14px;font-size:22px}
.proof h1{margin-bottom:22px}.proof .nums{display:grid;grid-template-columns:repeat(3,1fr);margin-bottom:16px}.proof .nums p{font-size:21px}.proof .nums b{display:block;font-size:66px;line-height:1.02;font-stretch:88%;letter-spacing:-.02em}
.halves{display:grid;grid-template-columns:1fr 1fr;gap:24px}.halves table{border-spacing:0 4px}.halves td{padding:5px 14px;font-size:20px}.halves td:nth-child(2){font-weight:700;width:60px}.halves td:nth-child(3){width:170px}.proof .lead{font-size:21px;margin-top:12px}
.biz .sum{width:500px;float:left}.biz .lead{margin-bottom:12px}.biz td{font-size:27px;line-height:1.2;padding:18px}.biz td:last-child{text-align:right;font-weight:700;white-space:nowrap;font-size:30px}.biz .tot td{background:var(--red);color:#fff;font-weight:700}.biz .tot td:last-child{font-size:42px;line-height:1}
.chart{position:absolute;right:40px;top:176px;width:680px;height:428px;overflow:visible}.chart .r{stroke:var(--red);stroke-width:14;fill:none}.chart .z{stroke:var(--ink);stroke-width:4;stroke-dasharray:4 10}.chart circle{fill:var(--paper);stroke:var(--red);stroke-width:8}.chart .big{fill:var(--red)}.chart .h{font-size:26px;font-weight:700}.chart .hh{font-size:44px;font-weight:750}.chart .b{font-size:21px}
.risk td{font-size:24px;line-height:1.3;padding:21px 18px}.risk td:first-child{font-weight:700;width:310px;font-size:27px;line-height:1.15}.risk h1{margin-bottom:22px}.risk .lead{margin-top:14px}
.ask h1{font-size:76px;margin-bottom:44px}.weeks{display:grid;grid-template-columns:repeat(4,288px);height:150px;align-items:end}.weeks p{padding-right:30px;font-size:22px;line-height:1.25}.weeks b{display:block;font-size:30px;line-height:1.2}
.road{position:absolute;left:0;top:330px;width:1280px;height:60px}.road path{stroke:#fff;stroke-width:12}.road circle{fill:var(--red);stroke:#fff;stroke-width:10}.road .on{fill:#fff}
.gate{position:absolute;left:64px;right:64px;top:438px;display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.gate p{background:#fff;color:var(--ink);padding:24px;font-size:23px;line-height:1.3;height:210px}.gate b{display:block;font-size:32px;line-height:1.2;margin-bottom:8px}'''
open(f'{D}/deck.html', 'w').write(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Asha: voice AI pilot for Airtel internet support</title><style>{css}</style>' + ''.join(S))
