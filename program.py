"""Собирает program.html: программа ЛэшФая 2027.
Правь список PROGRAM: (время начала, тип, тема, спикер, пометка).
Тип: talk | break | lunch. Длительность считается сама до следующего пункта, последний идёт до END."""
import html

END = '20:05'
PROGRAM = [
    ('10:05', 'talk', 'Будущее Lash-индустрии', 'Кирилл Белов', ''),
    ('10:35', 'talk', 'Богатое будущее бьюти-мастера: как создать капитал и обеспечить себе доход на пенсии', 'Екатерина Санатуллина', ''),
    ('10:50', 'talk', 'От мастера до спикера: как стать востребованным экспертом в Lash-индустрии и получать приглашения на крупные конференции', 'Ксения Лычагина', ''),
    ('11:05', 'talk', 'Твой голос это твой бренд: как лэшмейкеру раскрыть харизму, звучать уверенно на камеру и усиливать личный бренд через речь и сценическое мастерство', 'Спикер ищем', 'найти'),
    ('11:30', 'break', 'Перерыв', '', ''),
    ('11:45', 'talk', 'Один ученик, 5 продаж: как выстроить линейку живых курсов до и после базы, чтобы ученик возвращался за следующим уровнем', 'Ирина Андреева', ''),
    ('12:10', 'talk', '10 лучших онлайн-продуктов для запуска продаж обучений лэшмейкеру в 2027 году', 'Дмитрий Голубарь', ''),
    ('12:40', 'talk', 'Как сделать запуск маленького продукта с нуля и на автомате получать 5-10 продаж в день', 'Дмитрий Голубарь', ''),
    ('13:00', 'talk', 'Синдром самозванца', 'Алёна Невструева', ''),
    ('13:30', 'lunch', 'Обед', '', ''),
    ('14:30', 'talk', 'Базовый минимум', 'Юлия Калинина', ''),
    ('15:00', 'talk', 'Сервис', 'Алёна Сабанова', ''),
    ('15:30', 'talk', 'Съёмка', 'Светлана Хайитбаева', ''),
    ('15:45', 'talk', 'Азиатские эффекты', 'Екатерина Санатуллина', ''),
    ('16:05', 'talk', 'Дополнительные услуги', 'Татьяна Сюнякова', ''),
    ('16:20', 'talk', 'Перманент', 'Наталья', 'уточнить фамилию'),
    ('16:35', 'break', 'Перерыв', '', ''),
    ('16:50', 'talk', 'Юридические вопросы', 'Роман Логвин', ''),
    ('17:20', 'talk', 'Скорость наращивания', 'Наталья Жаворонок', ''),
    ('17:50', 'talk', 'Готовые пучки', 'Валерия Южанинова', ''),
    ('18:05', 'talk', 'Готовые пучки', 'Валерия Фатуллаева', ''),
    ('18:35', 'break', 'Перерыв', '', ''),
    ('18:50', 'talk', 'Носка', 'Екатерина Химич', ''),
    ('19:20', 'talk', 'LED: мифы', 'Елена Борисова', ''),
    ('19:35', 'talk', 'LED: новинки', 'Мария Потапчик', ''),
]


def m(t):
    h, mm = t.split(':')
    return int(h) * 60 + int(mm)


def dur(n):
    return f'{n // 60} ч {n % 60:02d} мин' if n >= 60 and n % 60 else (f'{n // 60} ч' if n >= 60 else f'{n} мин')


rows, talks, talk_min, speakers = [], 0, 0, set()
for i, (t, kind, title, spk, note) in enumerate(PROGRAM):
    nxt = PROGRAM[i + 1][0] if i + 1 < len(PROGRAM) else END
    d = m(nxt) - m(t)
    if kind == 'talk':
        talks += 1; talk_min += d
        if 'ищем' not in spk:
            speakers.add(spk)
        tag = f'<span class="note">{html.escape(note)}</span>' if note else ''
        rows.append(f'<div class="row"><div class="tm">{t}<small>{nxt}</small></div>'
                    f'<div class="body"><div class="ttl">{html.escape(title)}</div>'
                    f'<div class="spk">{html.escape(spk)}{tag}</div></div><div class="d">{dur(d)}</div></div>')
    else:
        cls = 'lunch' if kind == 'lunch' else 'brk'
        icon = '🍽' if kind == 'lunch' else '☕'
        rows.append(f'<div class="row {cls}"><div class="tm">{t}<small>{nxt}</small></div>'
                    f'<div class="body"><div class="ttl">{icon} {title}</div></div><div class="d">{dur(d)}</div></div>')
    if kind == 'lunch':
        rows.append('<div class="part">После обеда</div>')

total = m(END) - m(PROGRAM[0][0])
page = f'''<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Программа ЛэшФая 2027</title>
<style>
:root{{--bg:#140a0c;--card:#22131a;--ink:#f6ece4;--mute:#bfa89a;--gold:#d9b273;--line:#3a2229;--brk:#1b2a22}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font-family:-apple-system,system-ui,sans-serif;font-size:16px;line-height:1.4}}
.wrap{{max-width:720px;margin:0 auto;padding:16px 16px 60px}}
.nav{{display:flex;gap:8px;margin:0 0 16px;flex-wrap:wrap}}
.nav a{{color:var(--ink);text-decoration:none;border:1px solid var(--line);border-radius:20px;padding:7px 14px;font-size:14px;background:var(--card)}}
.nav a.on{{border-color:var(--gold);color:var(--gold)}}
h1{{color:var(--gold);font-size:28px;margin:8px 0 4px}}
.sub{{color:var(--mute);margin:0 0 18px}}
.stats{{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:0 0 22px}}
.st{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px;text-align:center}}
.st b{{display:block;color:var(--gold);font-size:22px}}
.st span{{font-size:12px;color:var(--mute)}}
.part{{color:var(--gold);font-size:13px;text-transform:uppercase;letter-spacing:.14em;margin:22px 0 10px}}
.row{{display:grid;grid-template-columns:62px 1fr auto;gap:12px;align-items:start;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px;margin:0 0 8px}}
.tm{{font-weight:700;font-variant-numeric:tabular-nums;color:var(--gold);font-size:17px}}
.tm small{{display:block;font-weight:400;color:var(--mute);font-size:12px}}
.ttl{{font-weight:600}}
.spk{{color:var(--mute);font-size:14px;margin-top:4px}}
.d{{font-size:12px;color:var(--ink);background:#3a2229;border-radius:10px;padding:3px 8px;white-space:nowrap}}
.note{{display:inline-block;margin-left:6px;background:#8b2b2b;color:#fff;border-radius:8px;padding:1px 7px;font-size:11px}}
.brk{{background:var(--brk);border-color:#2c4436}}
.lunch{{background:#2a2414;border-color:#4a3d1c}}
.brk .tm,.lunch .tm{{color:var(--ink)}}
@media(max-width:420px){{.stats{{grid-template-columns:repeat(2,1fr)}}.row{{grid-template-columns:52px 1fr;}}.d{{grid-column:2;justify-self:start}}}}
</style></head><body><div class="wrap">
<div class="nav"><a href="index.html">📝 Посты</a><a class="on" href="program.html">🗓 Программа</a><a href="todo.html">✅ Задачи</a></div>
<h1>Программа ЛэшФая 2027</h1>
<p class="sub">Москва, Технопарк «Калибр» · {PROGRAM[0][0]}-{END}</p>
<div class="stats">
<div class="st"><b>{talks}</b><span>выступлений</span></div>
<div class="st"><b>{len(speakers)}</b><span>спикеров</span></div>
<div class="st"><b>{dur(talk_min)}</b><span>выступлений по времени</span></div>
<div class="st"><b>{dur(total)}</b><span>весь день</span></div>
</div>
<div class="part">До обеда</div>
{"".join(rows)}
<div class="row brk"><div class="tm">{END}</div><div class="body"><div class="ttl">🏁 Окончание</div></div><div></div></div>
</div></body></html>
'''
open('program.html', 'w', encoding='utf-8').write(page)
print(talks, 'talks', talk_min, 'min', len(speakers), 'speakers')
