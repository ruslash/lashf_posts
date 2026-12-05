"""Собирает program.html: программа ЛэшФая 2027.
Правь список PROGRAM: (время начала, тип, тема, спикер, пометка).
Тип: talk | break | lunch. Длительность считается сама до следующего пункта, последний идёт до END."""
import html

DAYS = {
 '14 января': ('20:05', [
    ('10:00', 'talk', '🎬 Открытие', 'Приветствие ведущего и интерактив с залом.', 'Даниил Вычегжанин', 'ведущий'),
    ('10:05', 'talk', 'Будущее ресничной индустрии', 'Куда движется рынок.', 'Кирилл Белов', ''),
    ('10:30', 'talk', 'От мастера до спикера', 'Как стать востребованным экспертом в lash-индустрии и получать приглашения на крупные конференции.', 'Ксения Лычагина', ''),
    ('11:00', 'talk', 'Твой голос это твой бренд', 'Как лэшмейкеру раскрыть харизму, звучать уверенно на камеру и усиливать личный бренд через речь и сценическое мастерство.', 'Спикер ищем (запасной: Даниил Вычегжанин)', 'найти'),
    ('11:30', 'break', 'Перерыв', '', '', ''),
    ('11:45', 'talk', 'Богатое будущее бьюти-мастера', 'Как создать капитал и обеспечить себе доход на пенсии.', 'Екатерина Санатуллина', ''),
    ('12:05', 'talk', 'Один ученик, 5 продаж', 'Как выстроить линейку живых курсов до и после базы, чтобы ученик возвращался за следующим уровнем обучения.', 'Ирина Андреева', ''),
    ('12:30', 'talk', 'Как преодолеть страх камеры, осуждения и начать снимать Reels и проявляться', 'Практические техники и упражнения для уверенности перед камерой.', 'Алёна Невструева', ''),
    ('13:00', 'talk', 'Как сделать запуск маленького продукта с нуля', 'И на автомате получать 5-10 продаж в день.', 'Дмитрий Голубарь', ''),
    ('13:30', 'lunch', 'Обед', '', '', ''),
    ('14:30', 'talk', 'Базовый минимум мастера в 2027', 'Как не сойти с ума от кучи разных эффектов, но оставаться в тренде.', 'Юлия Калинина', ''),
    ('15:00', 'talk', 'Топ свежих фишек сервиса 2027', 'Которые удивят даже самого искушённого клиента и помогут выделяться среди конкурентов.', 'Алёна Сабанова', ''),
    ('15:30', 'talk', 'Ресницы в кадре: как снимать работы, которые хочется рассматривать', 'Свет, ракурс, макросъёмка и детали, которые помогают показать качество наращивания.', 'Светлана Хайитбаева', ''),
    ('15:45', 'talk', 'Трендовые азиатские эффекты', 'Тонкости и особенности популярных в Азии эффектов, которые скоро дойдут до нас.', 'Екатерина Санатуллина', ''),
    ('16:05', 'talk', 'Какие дополнительные услуги внедрить лэшмейкеру', 'Чтобы увеличить средний чек в 2 раза.', 'Татьяна Сюнякова', ''),
    ('16:20', 'talk', 'Ресницы + перманент: как добавить услугу и выйти на 100 000 ₽ в месяц', 'Как добавить перманент к ресницам или полностью перейти в него, с чего начать и как найти первых клиентов.', 'Наталья Голубарь', ''),
    ('16:35', 'break', 'Перерыв', '', '', ''),
    ('16:50', 'talk', 'Важные документы для любого лэшмейкера', 'Которые спасут от больших штрафов.', 'Роман Логвин', ''),
    ('17:20', 'talk', '60 минут на полный объём', 'Как ускорить работу, даже если ни один курс не помог, не жертвуя качеством.', 'Наталья Жаворонок', ''),
    ('17:50', 'talk', 'Новая эра готовых пучков: читерство или кринж?', 'Ручное формирование против пучков: все плюсы и минусы.', 'Валерия Южанинова', ''),
    ('18:05', 'talk', 'Готовые пучки: искусство создавать эффекты', '', 'Валерия Фатуллаева', ''),
    ('18:35', 'break', 'Перерыв', '', '', ''),
    ('18:50', 'talk', 'Химия идеальной носки', 'Лучшие составы, новые формулы и секреты жёсткой сцепки.', 'Екатерина Химич', ''),
    ('19:20', 'talk', 'LED: мифы', '', 'Елена Борисова', 'уточнить название'),
    ('19:35', 'talk', 'LED: новинки', '', 'Мария Потапчик', 'уточнить название'),
 ]),
 '15 января': ('20:30', [
    ('10:00', 'talk', '🎬 Открытие', 'Приветствие ведущего и интерактив с залом.', 'Даниил Вычегжанин', 'ведущий'),
    ('10:05', 'talk', 'Как придумывать свои эффекты моделирования и прославиться на этом', 'Пошаговая система создания уникальных эффектов, которые выделяют тебя на рынке.', 'Светлана Сариева', ''),
    ('10:30', 'talk', 'Почему премиум-клиенты не выбирают тебя', 'Что на самом деле влияет на их решение.', 'Алёна Сабанова', ''),
    ('11:00', 'talk', 'Как выделяться на фоне других мастеров', '', 'Виктория Минасова', ''),
    ('11:15', 'talk', '10 лучших онлайн-продуктов для запуска продаж обучений лэшмейкеру в 2027 году', 'Какие форматы реально продаются и как их быстро запустить.', 'Дмитрий Голубарь', ''),
    ('11:45', 'break', 'Перерыв', '', '', ''),
    ('12:00', 'talk', 'Продающий Инстаграм мастера', '', 'Александра Бобкова', ''),
    ('12:15', 'talk', 'Как автоматизировать соцсети без потери качества', 'Как вести контент мастеру, не тратя на это кучу времени.', 'Анастасия Четверикова', ''),
    ('12:45', 'talk', 'Как одним Reels привлечь клиентов своего города', '10 идей роликов для локального продвижения.', 'Наталья Голубарь', ''),
    ('13:05', 'talk', '6 лучших воронок и методов рекламы для продажи онлайн-обучений в 2027 году', 'Пошаговые связки, которые приносят заявки.', 'Дмитрий Голубарь', ''),
    ('13:30', 'lunch', 'Обед', '', '', ''),
    ('14:30', 'talk', 'Выступление генерального партнёра', '', 'DIKIDI', 'партнёр'),
    ('15:00', 'talk', 'Секретная методология базового курса', 'Как обучать быстрее, снижать нагрузку на преподавателя и доводить больше учеников до результата.', 'Наталья Голубарь', ''),
    ('15:20', 'talk', 'Тест-драйв как воронка продаж и инструмент рекламы', 'Самый простой способ продажи базового курса: от первого опыта до оплаты.', 'Дарья Антонова', ''),
    ('15:35', 'talk', 'Тема уточняется', '', 'Галушкина', 'уточнить тему и имя'),
    ('15:50', 'talk', 'От бизнес-завтрака и мастер-класса до конференции', 'Как создавать события, которые приводят клиентов и учеников.', 'Наталья Голубарь', ''),
    ('16:20', 'break', 'Перерыв', '', '', ''),
    ('16:35', 'talk', 'Приём оплат', '', 'Продамус', 'партнёр'),
    ('17:05', 'talk', 'Сезонность в бьюти', 'Как выровнять доход и зарабатывать стабильно круглый год.', 'Кристина Кабанова', ''),
    ('17:20', 'talk', 'Первые 30 дней после переезда', 'Как собрать клиентскую базу и заполнить расписание.', 'Вера Хомченко', ''),
    ('17:35', 'talk', 'Слот новой звезды', '', 'Спикер ищем (свободно)', 'продать'),
    ('17:50', 'talk', 'Онлайн-курс своими руками', 'Как красиво снимать уроки и экспертные Reels для запуска, а затем размещать курс на удобной платформе.', 'Светлана Хайитбаева', ''),
    ('18:10', 'talk', 'Онлайн-продукт с нуля за один день', 'Как запуститься без сайта, команды и сложных сервисов.', 'Дмитрий Голубарь', ''),
    ('18:30', 'break', 'Перерыв', '', '', ''),
    ('18:45', 'talk', 'Один клиент, новые записи', 'Секретная система рекомендаций, которая работает даже с премиум-клиентами.', 'Маргарита Гриценок', ''),
    ('19:00', 'talk', 'Слот новой звезды', '', 'Спикер ищем (свободно)', 'продать'),
    ('19:15', 'talk', 'Слот новой звезды', '', 'Спикер ищем (свободно)', 'продать'),
    ('19:30', 'talk', 'Правильная посадка мастера', 'Главное условие сохранения здоровья мастера и скорости работы.', 'Диана Кабардинцева', ''),
    ('19:50', 'talk', 'Авито, DIKIDI, Яндекс Директ, VK Реклама и Ozon', 'Как находить клиентов без ведения блога.', 'Валерия Кузнецова', ''),
    ('20:20', 'talk', '👑 Закрытие ЛэшФая 2027', 'Финальное напутствие и общая эмоция конференции.', 'Дмитрий Голубарь', ''),
 ]),}


import os
PHOTO = {'Ирина Андреева':'Андреева','Екатерина Химич':'Химич','Ксения Лычагина':'Лычагина','Кирилл Белов':'Белов',
 'Мария Потапчик':'Потапчик','Дмитрий Голубарь':'Голубарь Д','Алёна Сабанова':'Сабанова','Анастасия Четверикова':'Четверикова',
 'Наталья Голубарь':'Голубарь Н','Алёна Невструева':'Невструева','Валерия Фатуллаева':'Фатуллаева','Юлия Калинина':'Калинина',
 'Роман Логвин':'Логвин','Светлана Хайитбаева':'Хайитбаева','Валерия Кузнецова':'Кузнецова','Екатерина Санатуллина':'Санатуллина',
 'Наталья Жаворонок':'Жаворонок','Диана Кабардинцева':'Кабардинцева','Светлана Сариева':'Сариева','Татьяна Науменко':'Науменко'}
GIFT = ('🎁 Подарок всем участницам (запись)', 'Как собирать полные группы учеников через Avito', 'Татьяна Науменко')


def ava(spk):
    f = PHOTO.get(spk)
    if f and os.path.exists(f'spk/{f}.jpg'):
        return f'<img class="ava" src="spk/{f}.jpg" alt="">'
    ini = ''.join(w[0] for w in spk.split()[:2]) if 'ищем' not in spk else '?'
    if spk in ('DIKIDI', 'Продамус'): ini = spk[0]
    return f'<div class="ava ini">{ini}</div>'


def m(t):
    h, mm = t.split(':')
    return int(h) * 60 + int(mm)


def dur(n):
    return f'{n // 60} ч {n % 60:02d} мин' if n >= 60 and n % 60 else (f'{n // 60} ч' if n >= 60 else f'{n} мин')


def day_html(END, PROGRAM):
    rows, talks, talk_min, speakers = [], 0, 0, set()
    if not PROGRAM:
        return '<div class="row"><div></div><div class="body"><div class="ttl">Программа второго дня скоро появится</div></div><div></div></div>'
    for i, (t, kind, title, desc, spk, note) in enumerate(PROGRAM):
        nxt = PROGRAM[i + 1][0] if i + 1 < len(PROGRAM) else END
        d = m(nxt) - m(t)
        if kind == 'talk':
            talks += 1; talk_min += d
            if 'ищем' not in spk:
                speakers.add(spk)
            tag = f'<span class="note">{html.escape(note)}</span>' if note else ''
            ds = f'<div class="desc">{html.escape(desc)}</div>' if desc else ''
            rows.append(f'<div class="row"><div class="tm">{t}<small>{nxt}</small></div>'
                        f'<div class="body"><div class="ttl">{html.escape(title)}</div>{ds}'
                        f'<div class="spk">{ava(spk)}<span>{html.escape(spk)}</span>{tag}</div></div><div class="d">{dur(d)}</div></div>')
        else:
            cls = 'lunch' if kind == 'lunch' else 'brk'
            icon = '🍽' if kind == 'lunch' else '☕'
            rows.append(f'<div class="row {cls}"><div class="tm">{t}<small>{nxt}</small></div>'
                        f'<div class="body"><div class="ttl">{icon} {title}</div></div><div class="d">{dur(d)}</div></div>')
        if kind == 'lunch':
            rows.append('<div class="part">После обеда</div>')
    total = m(END) - m(PROGRAM[0][0])
    stats = (f'<div class="stats"><div class="st"><b>{talks}</b><span>выступлений</span></div>'
             f'<div class="st"><b>{len(speakers)}</b><span>спикеров</span></div>'
             f'<div class="st"><b>{dur(talk_min)}</b><span>выступлений по времени</span></div>'
             f'<div class="st"><b>{dur(total)}</b><span>весь день, {PROGRAM[0][0]}-{END}</span></div></div>')
    gift = ''
    if END == '20:30':
        gift = f'<div class="part">{GIFT[0]}</div><div class="row lunch"><div class="tm">🎁</div><div class="body"><div class="ttl">{GIFT[1]}</div><div class="spk">{ava(GIFT[2])}<span>{GIFT[2]}</span></div></div><div></div></div>'
    return stats + '<div class="part">До обеда</div>' + ''.join(rows) + f'<div class="row brk"><div class="tm">{END}</div><div class="body"><div class="ttl">🏁 Окончание дня</div></div><div></div></div>' + gift


tabs = ''.join(f'<button class="tab{" on" if i == 0 else ""}" onclick="sw({i})">День {i + 1} · {k}</button>' for i, k in enumerate(DAYS))
panes = ''.join(f'<div class="pane" id="d{i}"{"" if i == 0 else " hidden"}>{day_html(*v)}</div>' for i, v in enumerate(DAYS.values()))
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
.desc{{color:#e3cfbd;font-size:14px;margin-top:3px}}
.spk{{color:var(--gold);font-size:14px;margin-top:8px;display:flex;align-items:center;gap:8px;flex-wrap:wrap}}
.ava{{width:36px;height:36px;border-radius:50%;object-fit:cover;object-position:center 20%;border:1px solid var(--gold);flex:none}}
.ini{{display:flex;align-items:center;justify-content:center;background:#3a2229;color:var(--gold);font-size:13px;font-weight:700}}
.tabs{{display:flex;gap:8px;margin:0 0 16px}}
.tab{{flex:1;padding:12px;border-radius:12px;border:1px solid var(--line);background:var(--card);color:var(--ink);font-size:15px;font-weight:600}}
.tab.on{{border-color:var(--gold);color:var(--gold)}}
.d{{font-size:12px;color:var(--ink);background:#3a2229;border-radius:10px;padding:3px 8px;white-space:nowrap}}
.note{{display:inline-block;margin-left:6px;background:#8b2b2b;color:#fff;border-radius:8px;padding:1px 7px;font-size:11px}}
.brk{{background:var(--brk);border-color:#2c4436}}
.lunch{{background:#2a2414;border-color:#4a3d1c}}
.brk .tm,.lunch .tm{{color:var(--ink)}}
@media(max-width:420px){{.stats{{grid-template-columns:repeat(2,1fr)}}.row{{grid-template-columns:52px 1fr;}}.d{{grid-column:2;justify-self:start}}}}
</style></head><body><div class="wrap">
<div class="nav"><a href="index.html">📝 Посты</a><a class="on" href="program.html">🗓 Программа</a><a href="todo.html">✅ Задачи</a><a href="finance.html">💰 Финансы</a></div>
<h1>Программа ЛэшФая 2027</h1>
<p class="sub">Москва, Технопарк «Калибр»</p>
<div class="tabs">{tabs}</div>
{panes}
</div>
<script>function sw(i){{document.querySelectorAll('.pane').forEach(function(p,j){{p.hidden=j!==i}});document.querySelectorAll('.tab').forEach(function(t,j){{t.classList.toggle('on',j===i)}})}}</script>
</body></html>
'''
open('program.html', 'w', encoding='utf-8').write(page)
print('ok')
