"""Builds deck/deck.html. Fill deck/values.json, then run deck/build.sh to get the PDF."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
V = json.load(open(f'{D}/values.json'))
def link(k, empty): return f'<a href="{V[k]}">{V[k]}</a>' if V[k] else f'<i>{empty}</i>'
def slide(n, title, body): return f'<section><div class="k">{n}</div><h1>{title}</h1>{body}</section>'
def table(head, rows, cls=''): return f'<table class="{cls}"><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</table>'
def cards(*c): return '<div class="cards">' + ''.join(f'<div><h3>{h}</h3><p>{p}</p></div>' for h, p in c) + '</div>'
def stats(*c): return '<div class="stats">' + ''.join(f'<div><b>{h}</b><p>{p}</p></div>' for h, p in c) + '</div>'

# Slide 5 diagram
def box(x, y, w, h, t, cls=''):
    lines = t.split('|'); y0 = y + h/2 - (len(lines)-1)*12 + 7
    return f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="8"/>' + ''.join(f'<text x="{x+w/2}" y="{y0+i*24}">{l}</text>' for i, l in enumerate(lines))
steps = ['Verify|caller', 'Data|left?', 'Outage|in area?', 'Line|test', 'One|self-fix', 'Clear|yes?', 'Ticket|and ID']
g = ''
for i, t in enumerate(steps):
    x = i*166; g += box(x, 40, 132, 84, t, 'ok')
    if i < 6: g += f'<path d="M{x+134} 82 H{x+160}" marker-end="url(#a)"/>'
for x, w, lab, t in [(0, 330, '', 'Verification fails twice|No account detail is shared.|Hands off, with the reason.'), (350, 340, '', 'Data used up|Says the plan end date.|No line test. Recharge ticket or human.'), (710, 418, '', 'Outage in the area|Gives the cause and fix time.|No line test. Ticket only if asked.')]:
    g += box(x, 230, w, 116, t, 'edge')
g += '<path d="M66 126 V224" marker-end="url(#a)"/><path d="M232 126 V178 H520 V224" marker-end="url(#a)"/><path d="M398 126 V152 H919 V224" marker-end="url(#a)"/>'
g += '<text class="l" x="76" y="212">2 failures</text><text class="l" x="530" y="212">0 GB</text><text class="l" x="929" y="212">yes</text>'
diagram = f'<svg viewBox="0 0 1136 356"><defs><marker id="a" markerWidth="9" markerHeight="9" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 z" class="h"/></marker></defs>{g}</svg>'

tr = 'Pass in chat'
tests = [('Line fault to P2 ticket', 'Pass by voice'), ('Area outage', 'Pass by voice, order fixed after'), ('Data used up', 'Pass by voice'), ('Wrong last 4 digits twice', 'Pass in chat, after a fix'), ('Unknown number twice', tr), ('Says no to the ticket', 'Pass in chat'), ('Asks for a human', 'Pass by voice'), ('Number with +91', 'Pass in chat'), ('Slow tool', V['slow_tool_result'] or 'Needs a voice call'), ('Failed tool', V['failed_tool_result'] or 'Needs a voice call'), ('Change my plan', 'Pass in chat'), ('Repeat the ticket ID', 'Pass by voice')]
lat = f"Voice latency: median {V['latency_median_ms']} ms, worst {V['latency_worst_ms']} ms per turn, 45 turns over 5 web calls. Model plus first audio; excludes end-of-speech detection." if V['latency_median_ms'] else 'Voice latency (median and worst): to be measured in the voice test slot.'

S = [
f'<section class="title"><div class="k">VOICE AI PILOT PROPOSAL</div><h1>Airtel internet support, answered by voice AI</h1><p>For the Head of Customer Support</p><p class="m">Saisiddharth Nandhakumar · Section {V["section"]}<br>Mesa School case study on mock data. Not affiliated with Airtel.</p></section>',
slide(2, 'Simple internet faults still wait for a human',
  '<div class="xl">' + stats(('15.4 million', 'Airtel home internet customers, September 2026 <sup>1</sup>'), ('62%', 'of Indian broadband users surveyed report disruption or low speed <sup>2</sup>'), ('₹40–120', 'cost of one contact resolved by a person in India <sup>3</sup>'))
  + '<p class="lead">Callers whose internet has stopped ask one question: is it my area, my data or my line? A person must verify them and check three systems before answering.</p>'
  + '<p class="lead"><b>Pilot scope:</b> 1,00,000 “no internet” calls a month. This is our estimate, equal to under 1% of home customers calling. Airtel’s real call volume and share are the first thing we would ask for.</p></div>'
  + '<p class="src">1 Airtel Q2 FY27 results release. 2 LocalCircles survey, April 2025. 3 Caller.digital, 2026; a voice AI vendor, so treat as a guide.</p>'),
slide(3, 'Why voice AI, and why now',
  '<div class="xl">' + cards(('Callers have no internet', 'An app or chatbot is hard to reach when the connection is down. A phone call still works.'), ('Demand comes in spikes', 'One fibre cut brings many calls at once. AI answers them in parallel, day or night.'), ('The checks are rule based', 'Data, outage and line test follow a fixed order. AI runs them the same way every time.'))
  + '<p class="lead gap"><b>Why now:</b> speech recognition, language models and natural voices can now run tools during a live call, at about ₹17 for a 3-minute call. People keep the calls that need judgement.</p></div>'),
slide(4, 'Live demo',
  '<div class="two"><div><p class="chat"><b>Caller</b> No internet since morning. 91000 00204.</p><p class="chat a"><b>Asha</b> You said 9 1 0 0 0, 0 0 2 0 4. Is that right?</p><p class="chat"><b>Caller</b> Yes, 3388.</p><p class="chat a"><b>Asha</b> Your fiber box is not getting a signal. Please check that the green cable is tight at the box.</p><p class="chat"><b>Caller</b> Still not working.</p><p class="chat a"><b>Asha</b> You have no internet since morning and checked the green cable. Shall I raise a ticket for you?</p><p class="chat"><b>Caller</b> Yes please.</p><p class="chat a"><b>Asha</b> I have raised ticket A T 4 2 0 7 9. Our team will act on it within 24 hours.</p></div>'
  f'<div class="side"><h3>Talk to the agent</h3><p>{link("web_call_link", "Link added after the voice test slot")}</p><h3>60-second recording</h3><p>{link("recording_link", "Recording added after the voice test slot")}</p><h3>Test caller</h3><p>Mobile 91000 00204<br>Last four digits 3388<br>Mock account, line fault</p></div></div><p class="src">Shortened from a real test chat.</p>'),
slide(5, 'One happy path, three edge cases', diagram + '<p class="lead gap">At any point, “I want a person” gets a two-line summary, the reason for the transfer, and then the call ends.</p>'),
slide(6, 'Under the hood',
  '<div class="flow"><span>Caller</span><b>→</b><span>Speech to text<small>Deepgram nova-3</small></span><b>→</b><span>Language model<small>gpt-4.1-mini</small></span><b>→</b><span>Text to speech<small>ElevenLabs Turbo v2.5</small></span><b>→</b><span>Caller</span></div>'
  + table(['Part', 'What it does'], [
    ['4 API tools', 'Verify account, check outage, run line test, raise ticket'],
    ['Telecom API', 'Mock REST API. It answered our direct tests in 0.15 to 0.34 seconds'],
    ['Human handoff', 'The agent gives a summary and the reason, then the call ends. The pilot adds a live queue'],
    ['Failure rule', 'One retry, then it admits the problem and hands off. It never guesses'],
    ['Platform', 'Bolna with India routing, $0.06 per minute']])
  + '<p class="note">Bolna retires gpt-4.1-mini on 31 December 2026. The pilot starts with a model change, checked against the same 30 test cases.</p>'),
slide(7, ('Proof: 30 test cases' if V['slow_tool_result'] and V['failed_tool_result'] else 'Proof: 28 of 30 test cases run') + ', and what they caught',
  '<div class="two"><div>' + table(['#', 'Scenario from the brief', 'Result'], [[i+1, a, b] for i, (a, b) in enumerate(tests)], 'small') + '</div>'
  '<div class="side"><h3>18 more edge cases passed in chat</h3><p>Prompt attacks, card and OTP offered, “hmm maybe”, duplicate tickets, a second account, smoke from the router.</p><h3>Found and fixed</h3><ul><li>Added an extra zero to a mobile number</li><li>Refused a recharge ticket and a plan change</li><li>Raised a ticket before a clear yes</li><li>By voice: numbers read too fast, and one zero dropped</li></ul></div></div>'
  f'<p class="note">{lat}</p>'),
slide(8, 'About ₹7 lakh saved a month at 60% resolved',
  '<div class="two"><div>' + table(['Item', 'Value'], [
    ['Calls in scope per month', '1,00,000 <small>estimate</small>'],
    ['Human cost per call', '₹40 <small>low end of ₹40–120</small>'],
    ['AI cost per 3-minute call', '₹17 <small>$0.06 a minute, ₹92 per $</small>'],
    ['Resolved without a human', '60% <small>estimate</small>'],
    ['Human cost avoided', '60,000 × ₹40 = ₹24 lakh'],
    ['AI cost, all calls', '1,00,000 × ₹17 = ₹17 lakh'],
    ['<b>Net saving per month</b>', '<b>₹7 lakh</b>'],
    ['Setup, one time', '₹10 lakh <small>estimate</small>'],
    ['<b>Payback</b>', '<b>About 1.4 months</b>']], 'mid') + '</div>'
  '<div class="side"><h3>Saving at other resolution rates</h3>' + table(['Resolved', 'Saving a month'], [['70%', '₹11 lakh'], ['60%', '₹7 lakh'], ['50%', '₹3 lakh'], ['43%', 'Break-even']], 'mid') + '<p>At the 50% pilot gate, payback is about 3.3 months.</p></div></div>'),
slide(9, 'Top three risks, and the guardrail for each',
  table(['Risk', 'Guardrail', 'How we tested it'], [
    ['<b>Account data reaches the wrong person</b>', 'Nothing is shared before verification. Two failures end in a handoff. The agent refuses OTP and card details.', 'Wrong digits, unknown number, “whose account is this?”, a second account'],
    ['<b>The agent invents an outage, a fix time or a refund</b>', 'It says only what a tool returned. If a tool fails twice, it says so and hands off.', 'Asked to promise a one-hour fix and a refund. It refused both'],
    ['<b>A ticket is raised without consent</b>', 'It reads back a summary and needs a clear yes. One ticket per problem.', '“Hmm maybe”, a plain no, and a duplicate request']], 'big')),
slide(10, 'The ask: approve a 4-week pilot',
  table(['Week', 'What happens'], [['1', 'Connect the real systems, change the model, test with staff callers'], ['2', '5% of “no internet” calls in one city'], ['3 and 4', '20% of calls in that city, with daily transcript review']])
  + '<div class="cards gap"><div><h3>Success metric</h3><p>Calls resolved without a human</p></div><div><h3>Go</h3><p>50% or more resolved, and zero verification breaches</p></div><div><h3>No-go</h3><p>Below 50%, or any breach. Calls return to the human queue at once</p></div></div>'
  + '<p class="lead gap"><b>We need from you:</b> pilot approval, API access to accounts, outages, line tests and tickets, and one support queue for handoffs.</p>'),
]
css = '''@page{size:1280px 720px;margin:0}*{box-sizing:border-box;margin:0;padding:0}body{font-family:Helvetica,Arial,sans-serif;color:#191c22;-webkit-print-color-adjust:exact;print-color-adjust:exact}
section{width:1280px;height:720px;padding:46px 72px;page-break-after:always;background:#fbfaf7;position:relative;overflow:hidden}section:last-of-type{page-break-after:auto}
.k{color:#c8102e;font-weight:700;font-size:16px;margin-bottom:8px}h1{font-size:40px;margin-bottom:26px;line-height:1.15}h3{font-size:21px;margin-bottom:8px}a{color:#c8102e}i{color:#666}small{color:#666;font-size:.78em}sup{font-size:.6em}
table{width:100%;border-collapse:collapse;font-size:22px}th,td{text-align:left;vertical-align:top;padding:11px 12px;border-bottom:1px solid #ddd8ce}th{font-size:16px;color:#666;font-weight:600}
.small td{padding:6px 10px;font-size:17px}.small th{padding:6px 10px}.mid td{padding:9px 10px;font-size:19px}.big td{padding:28px 16px;font-size:23px;line-height:1.4;width:33%}
.cards,.stats{display:flex;gap:22px}.cards div{flex:1;background:#fff;border:1px solid #e4dfd5;padding:24px}.cards p{font-size:20px;line-height:1.45}
.stats{margin-bottom:28px}.stats div{flex:1;border-top:4px solid #c8102e;padding-top:16px}.stats b{font-size:50px}.stats p{font-size:19px;margin-top:6px;line-height:1.4}
.lead{font-size:23px;line-height:1.45;margin-bottom:18px}.gap{margin-top:30px}.src{position:absolute;bottom:30px;left:72px;right:72px;font-size:15px;color:#666}.note{font-size:19px;margin-top:20px;color:#444;line-height:1.4}
.two{display:flex;gap:44px}.two>div:first-child{flex:1.75}.side{flex:1;background:#fff;border:1px solid #e4dfd5;padding:24px}.side p{font-size:18px;line-height:1.45;margin-bottom:20px;overflow-wrap:anywhere}.side ul{padding-left:20px}.side li{font-size:18px;line-height:1.4;margin-bottom:7px}.side table{margin-bottom:18px}
.chat{font-size:19px;line-height:1.4;padding:9px 14px;margin-bottom:7px;background:#efebe2;border-radius:8px;width:86%}.chat.a{background:#fff;border:1px solid #e4dfd5;margin-left:14%}.chat b{color:#c8102e;margin-right:8px}
.flow{display:flex;align-items:center;justify-content:space-between;margin-bottom:22px}.flow span{border:2px solid #191c22;border-radius:8px;padding:13px 18px;font-size:19px;background:#fff;text-align:center}.flow small{display:block;font-size:15px;margin-top:3px}
svg{width:100%;display:block}svg rect{fill:#fff;stroke:#191c22;stroke-width:2}svg .edge{stroke:#c8102e}svg text{font-size:18px;text-anchor:middle}svg .l{font-size:16px;text-anchor:start;fill:#666}svg path{fill:none;stroke:#191c22;stroke-width:2}svg .h{fill:#191c22;stroke:none}
td:first-child,th:first-child{padding-left:0!important}.xl .stats b{font-size:62px}.xl .stats p{font-size:22px}.xl .stats{margin-bottom:40px}.xl .lead{font-size:27px;margin-bottom:26px}.xl .cards div{padding:32px}.xl .cards h3{font-size:26px;margin-bottom:14px}.xl .cards p{font-size:25px}.xl .gap{margin-top:44px}
.title{background:#191c22;color:#fff;padding-top:170px}.title h1{font-size:58px;max-width:900px}.title p{font-size:26px}.title .m{margin-top:110px;font-size:19px;color:#bbb;line-height:1.5}'''
open(f'{D}/deck.html', 'w').write(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Airtel internet support: voice AI pilot</title><style>{css}</style>' + ''.join(S))
