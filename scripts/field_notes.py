"""Render lightweight public travel records inside the existing site layout."""

from hashlib import sha256
from html import escape
import json
from pathlib import Path

from field_notes_data import BALI_REPORT, DRONE_SERIAL, RECORDS, REVIEW_DATE, SOURCES


def render_field_notes(lang, layout, home_url, domain):
    root = Path(__file__).resolve().parents[1]
    locale_index = ("ru", "en").index(lang)

    def t(value):
        return escape(value[locale_index] if isinstance(value, tuple) else value)

    def url(slug="", locale=lang):
        return home_url(locale) + "field-notes/" + (slug + "/" if slug else "")

    stylesheet = root / "field-notes.css"
    style_version = sha256(stylesheet.read_bytes()).hexdigest()[:12]
    javascript = root / "field-notes.js"
    script_version = sha256(javascript.read_bytes()).hexdigest()[:12]
    assets = f'<link rel="stylesheet" href="/field-notes.css?v={style_version}">\n'
    assets += f'<script src="/field-notes.js?v={script_version}" defer></script>'

    def source_links(keys):
        return " ".join(
            f'<a href="{escape(SOURCES[key]["url"], quote=True)}">{t(SOURCES[key]["title"])}</a>'
            for key in keys
        )

    def photo():
        return f'''<figure class="field-photo">
          <img src="/assets/field-ampera.webp" width="1440" height="699" alt="{t(('Ночной мост Ампера над рекой Муси, Палембанг', 'Ampera Bridge over the Musi River at night, Palembang'))}" fetchpriority="high">
          <figcaption>{t(('Архивное фото города, 2011', 'City archive photograph, 2011'))} · <a href="https://commons.wikimedia.org/wiki/File:Ampera_Bridge_at_Night,_Palembang_(cropped).jpg">Yogwi21 / Gunawan Kartapranata</a> · <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a> · {t(('уменьшено', 'resized'))}</figcaption>
        </figure>'''

    def linked_record(record):
        return f'''<a class="field-related" href="{url(record['related'])}">
          <span>{t(('Связанное дело', 'Related record'))}</span>
          <strong>{t(record['related_text'])}</strong>
          <code>{DRONE_SERIAL}</code>
        </a>'''

    visit_asr = json.loads((root / "field-notes/bali-visit-2025-08-06-asr.json").read_text(encoding="utf-8"))
    cards = []
    for record in RECORDS:
        search_parts = record["identifiers"] + [record["title"][locale_index], record["summary"][locale_index]]
        for event in record["timeline"]:
            search_parts.extend([event["title"][locale_index], event["text"][locale_index]])
        if record["slug"] == "bali-drone-2025":
            search_parts.append(visit_asr["transcript"])
        searchable = " ".join(search_parts)
        cards.append(f'''<article class="field-card" data-field-record data-search="{escape(searchable, quote=True)}">
            <p class="field-date"><time datetime="{record['date']}">{record['date']}</time> · {t(record['place'])}</p>
            <h2><a href="{url(record['slug'])}">{t(record['title'])}</a></h2>
            <p class="field-card-deck">{t(record['subtitle'])}</p>
            <p>{t(record['summary'])}</p>
            <p class="field-card-id"><code>{t(record['identifiers'][0])}</code></p>
            <a class="field-read" href="{url(record['slug'])}">{t(('Хронология и материалы', 'Timeline and sources'))}</a>
          </article>''')

    index_body = f'''    <main id="main" tabindex="-1" class="field-notes">
      <header class="field-intro wrap">
        <p class="field-kicker">{t(('Дела в дороге', 'Field notes'))}</p>
        <h1>{t(('Палембанг', 'Palembang'))}<br>{t(('и Бали', 'and Bali'))}</h1>
        <p class="field-deck">{t(('Один DJI Mini 4 Pro, две кражи. Моя поездка по Индонезии, документы и следы, к которым я вернулся спустя месяцы.', 'One DJI Mini 4 Pro, two thefts. My journey through Indonesia, the records and the traces I returned to months later.'))}</p>
        {photo()}
        <div class="field-reach"><strong>2 {t(('млн+', 'million+'))}</strong><p>{t(('просмотров моего TikTok к 2025-04-08 по данным detikOto. Уникальные зрители и география неизвестны.', 'views of my TikTok reported by detikOto on 2025-04-08. Unique viewers and their locations are unknown.'))}<br>{source_links(['detik', 'tiktok'])}</p></div>
      </header>
      <section class="field-records wrap" aria-labelledby="field-records-heading">
        <div class="field-section-head"><h2 id="field-records-heading">{t(('Хроника', 'The records'))}</h2>
          <div class="field-search" data-field-search hidden>
            <label for="field-query">{t(('Номер дела, скутер или серийник', 'Case number, scooter plate or serial'))}</label>
            <input type="search" id="field-query" placeholder="DK-5745-FDQ / 795 / 1581F6" autocomplete="off">
          </div>
        </div>
        <p class="field-search-status" data-field-status role="status" hidden></p>
        <div class="field-card-grid">{''.join(cards)}</div>
      </section>
      <section class="field-method wrap" aria-labelledby="field-method-heading">
        <h2 id="field-method-heading">{t(('Как читать эту историю', 'How to read these records'))}</h2>
        <p>{t(('Рядом с событиями указаны источники. Судебная карточка, мой рассказ, сообщение полиции и журнал устройства отвечают на разные вопросы. Там, где источник расходится с другим или ещё не проверен, это написано рядом.', 'Each event identifies its sources. A court card, my account, a police statement and a device log answer different questions. Conflicting or unverified details are marked beside the claim.'))}</p>
        <p><code>{DRONE_SERIAL}</code> · {t(('серийный номер моего дрона связывает страницы обоих дел.', 'my drone serial links both records.'))}</p>
        <p>{t(('Последняя проверка', 'Last review'))} <time datetime="{REVIEW_DATE}">{REVIEW_DATE}</time>.</p>
      </section>
    </main>'''
    index_routes = {locale: url(locale=locale) for locale in ("ru", "en")}
    pages = {
        index_routes[lang].lstrip("/") + "index.html": layout(
            lang,
            index_routes,
            t(("Дела в дороге | Костя Базров", "Field notes | Kostia Bazrov")),
            t(("Кражи в Палембанге и на Бали. Хронология, документы суда, DJI Mini 4 Pro и источники Кости Базрова.", "The Palembang and Bali thefts. Kostia Bazrov's timeline, court records, DJI Mini 4 Pro and sources.")),
            index_body,
            image="assets/field-ampera.webp",
            extra_head=assets,
        )
    }

    for record in RECORDS:
        rows = []
        for number, event in enumerate(record["timeline"]):
            row_sources = source_links(event["sources"])
            source_markup = f'\n                <p class="field-sources">{row_sources}</p>' if row_sources else ""
            rows.append(f'''<article id="event-{number + 1}" class="field-event">
              <div class="field-event-date"><time datetime="{event['date']}">{t(event['label'])}</time></div>
              <div><p class="field-evidence-type">{t(event['kind'])}</p><h3>{t(event['title'])}</h3><p>{t(event['text'])}</p>{source_markup}
              </div>
            </article>''')

        identifiers = "".join(f"<li><code>{escape(value)}</code></li>" for value in record["identifiers"])
        questions = "".join(
            f"<details><summary>{t(question)}</summary><p>{t(answer)}</p></details>"
            for question, answer in record["questions"]
        )
        audio = ""
        courts = ""
        technical = ""
        document = ""
        if record["slug"] == "bali-drone-2025":
            audio = f'''<section class="field-audio" aria-labelledby="audio-heading">
              <h2 id="audio-heading">{t(('Аудиозаписи', 'Audio recordings'))}</h2>
              <article class="field-audio-record" id="audio-2025-08-06">
                <h3>{t(('2025-08-06: короткая запись визита', '2025-08-06: a short visit recording'))}</h3>
                <p>{t(('Первичный пост опубликован в 20:51:13 WITA. Получен файл длительностью 121,2 секунды. Дата 2025-08-08 в личном экспорте относится к пересылке, а не к публикации оригинала.', 'The original post was published at 20:51:13 WITA. A 121.2-second file has been recovered. The date 2025-08-08 in the personal export refers to forwarding, not original publication.'))}</p>
                <p class="field-sources">{source_links(['bali-visit-audio'])} <a href="/field-notes/bali-visit-2025-08-06-asr.json">{t(('Машинный текст и метаданные JSON', 'Machine transcript and metadata JSON'))}</a></p>
                <details id="visit-asr"><summary>{t(('Машинная расшифровка ID, 48 сегментов, не вычитана', 'Machine transcript in Indonesian, 48 segments, unreviewed'))}</summary>
                  <p class="field-caption">{escape(visit_asr['transcription']['warning'][lang])}</p>
                  <pre class="field-transcript" lang="id">{escape(visit_asr['transcript'])}</pre>
                </details>
              </article>
              <article class="field-audio-record" id="audio-2025-08-21">
                <h3>{t(('2025-08-21: разговор об иммиграции', '2025-08-21: the immigration conversation'))}</h3>
                <p>{t(('Пост в DVACHERS Travel опубликован 2025-08-21. Веб-превью показывает аудиовложение. Для проверки звука открой оригинальный пост в Telegram.', 'The DVACHERS Travel post was published on 2025-08-21. Its web preview shows an audio attachment. Open the original Telegram post to check the recording.'))}</p>
                <p class="field-sources">{source_links(['bali-audio'])}</p>
                <details><summary>{t(('Моё описание разговора от 2025-08-21', 'My account written on 2025-08-21'))}</summary>
                  <blockquote><p>{t(('Я написал, что сотрудник дал мне месяц, чтобы решить вопрос с визой, и сказал о связях в иммиграции. Я воспринял это как попытку остановить мои обращения и публичную активность по краже.', 'I wrote that the officer gave me a month to deal with my visa and said he had connections in immigration. I interpreted it as an attempt to stop my reports and public activity about the theft.'))}</p></blockquote>
                  <p class="field-caption">{t(('Пересказ моего сообщения из архива. Сверка со звуком и полная транскрипция ещё не выполнены.', 'A paraphrase of my archived message. Audio verification and a full transcript are pending.'))}</p>
                </details>
              </article>
            </section>'''
            document = f'''<section class="field-document" aria-labelledby="document-heading">
              <h2 id="document-heading">{t(('Реквизиты заявления', 'Police complaint reference'))}</h2>
              <dl><div><dt>{t(('Номер', 'Reference'))}</dt><dd><code>{BALI_REPORT}</code></dd></div>
                <div><dt>{t(('Регистрация', 'Registration'))}</dt><dd>2025-08-05</dd></div>
                <div><dt>{t(('Обнаружение кражи по тексту', 'Discovery reported in the document'))}</dt><dd>2025-08-04, ~10:00 WITA (UTC+8)</dd></div>
                <div><dt>DJI Mini 4 Pro</dt><dd><code>{DRONE_SERIAL}</code></dd></div>
              </dl>
              <p class="field-caption">{t(('Реквизиты прочитаны с моей фотографии документа. Оригинал датирован 5 августа, а 4 августа внутри текста относится к обнаружению кражи. Эти даты уточнены при проверке 2026-12-14.', 'Transcribed from my photograph of the document. The original is dated August 5. August 4 in its text refers to discovering the theft. The distinction was checked on 2026-12-14.'))}</p>
            </section>'''
        else:
            courts = f'''<section aria-labelledby="decisions-heading" class="field-decisions">
              <h2 id="decisions-heading">{t(('Судебные решения', 'Court decisions'))}</h2>
              <div class="field-table-scroll"><table><thead><tr><th>{t(('Дело и дата', 'Case and date'))}</th><th>{t(('Лицо', 'Defendant'))}</th><th>{t(('Опубликованное решение', 'Published outcome'))}</th></tr></thead><tbody>
                <tr><td><code>572/Pid.B/2025/PN Plg</code><br><time datetime="2025-08-12">2025-08-12</time></td><td>Leo Chandra bin Zakaria</td><td>{t(('Penadahan, 1 год 4 месяца', 'Penadahan, 1 year 4 months'))}</td></tr>
                <tr><td><code>689/Pid.B/2025/PN Plg</code><br><time datetime="2025-10-02">2025-10-02</time></td><td>Gali Ardian Pratama bin Zailani</td><td>{t(('Кража DK-5745-FDQ, 2 года 6 месяцев', 'Theft of DK-5745-FDQ, 2 years 6 months'))}</td></tr>
                <tr><td><code>1211/Pid.B/2025/PN Plg</code><br><time datetime="2026-01-05">2026-01-05</time></td><td>Gali Ardian Pratama bin Zailani</td><td>{t(('Другой эпизод, BG-5158-ADX, 3 года', 'Another incident, BG-5158-ADX, 3 years'))}</td></tr>
              </tbody></table></div>
              <p class="field-sources">{source_links(['sipp'])}</p>
              <p>{t(('Сохранённые карточки сверены 2026-11-17. Место содержания, освобождение и окончательный расчёт исполнения пока не подтверждены. Полученные ответы ведомств будут добавлены с датой.', 'The preserved cards were rechecked on 2026-11-17. Current detention, release and final sentence calculations remain unverified. Agency responses will be added with dates.'))}</p>
            </section>'''
            technical = f'''<section class="field-technical" aria-labelledby="technical-heading">
              <h2 id="technical-heading">{t(('Что осталось в технике', 'What the devices retained'))}</h2>
              <div class="field-measures"><div><strong>14 843</strong><span>{t(('повторно расшифрованных записей DJI', 'DJI entries decoded again'))}</span></div><div><strong>4 191</strong><span>{t(('GPS-строка пульта за день', 'controller GPS rows that day'))}</span></div><div><strong>7</strong><span>{t(('роликов проверены по выборочным кадрам', 'clips reviewed using sampled frames'))}</span></div></div>
              <figure class="field-evidence-photo"><img src="/assets/field-dji-room.webp" width="960" height="540" alt="{t(('Низкая камера в комнате, красный ковёр, кресло и занавески', 'Low camera view of a room, red carpet, chair and curtains'))}" loading="lazy"><figcaption>{t(('Предпросмотр из моего ImageCaches.zip. Имя файла содержит 2025-04-03. Скутера в этом кадре нет.', 'Preview from my ImageCaches.zip. Its filename contains 2025-04-03. No scooter is visible in this frame.'))}</figcaption></figure>
              <details><summary>{t(('Проверка файлов и ограничения', 'File checks and limits'))}</summary><p>{t(('Архив дополнения содержит 11 файлов по манифесту, все SHA-256 совпали. Основной журнал повторно расшифрован без ошибок. Его SHA-256 приведён ниже. Два заголовка FlightRecord показывают 0 м пути, максимальную высоту 0 и 1 м. Детальный поток v14 остаётся зашифрован. Ни владельца помещения, ни оператора устройства по этим данным не установили.', 'The evidence addendum contains 11 manifest files, all with matching SHA-256 values. The main log was decoded again without errors. Its SHA-256 appears below. The two FlightRecord summaries show 0 m distance and maximum heights of 0 and 1 m. The detailed v14 stream remains encrypted. These data do not identify the room owner or the device operator.'))}</p><p class="field-hash"><code>63506f5fe70a88b6638e6438c557fd230ed22375abecb99dcbcff1ff38f88cd1</code></p></details>
              <p class="field-sources">{source_links(['dji-method', 'gopro'])}</p>
            </section>'''

        body = f'''    <main id="main" tabindex="-1" class="field-notes field-article wrap">
          <a class="field-back" href="{url()}">{t(('Все дела в дороге', 'All field notes'))}</a>
          <header class="field-article-header"><p class="field-kicker">{t(record['place'])} · {record['date']}</p><h1>{t(record['title'])}</h1><p class="field-subtitle">{t(record['subtitle'])}</p><p class="field-deck">{t(record['summary'])}</p></header>
          <div class="field-page-nav"><a href="#timeline">{t(('Хронология', 'Timeline'))}</a><a href="#identifiers">{t(('Номера и связь дел', 'Identifiers and related record'))}</a><a href="#source-notes">{t(('Уточнения', 'Source notes'))}</a></div>
          <section id="timeline" aria-labelledby="timeline-heading"><h2 id="timeline-heading">{t(('Хронология', 'Timeline'))}</h2><div class="field-timeline">{''.join(rows)}</div></section>
          {courts}{document}{audio}{technical}
          <section id="identifiers" class="field-identifiers" aria-labelledby="identifiers-heading"><h2 id="identifiers-heading">{t(('Номера и связь дел', 'Identifiers and related record'))}</h2><ul>{identifiers}</ul>{linked_record(record)}</section>
          <section id="source-notes" class="field-source-notes" aria-labelledby="source-notes-heading"><h2 id="source-notes-heading">{t(('Уточнения к материалам', 'Notes on the evidence'))}</h2>{questions}<p class="field-caption">{t(('Последняя проверка материалов', 'Last material review'))} <time datetime="{REVIEW_DATE}">{REVIEW_DATE}</time>. {t(('Автор хроники - Костя Базров. Публикую собственные материалы и ссылки на первоисточники.', 'Record by Kostia Bazrov. I publish my own materials and links to primary sources.'))}</p></section>
        </main>'''
        routes = {locale: url(record['slug'], locale=locale) for locale in ("ru", "en")}
        article_schema = {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": record["title"][locale_index] + " | " + record["subtitle"][locale_index],
            "author": {"@type": "Person", "name": "Kostia Bazrov", "url": domain + "/"},
            "datePublished": REVIEW_DATE,
            "dateModified": REVIEW_DATE,
            "inLanguage": lang,
            "mainEntityOfPage": domain + routes[lang],
        }
        head = assets + '<script type="application/ld+json">' + json.dumps(article_schema, ensure_ascii=False) + "</script>"
        pages[routes[lang].lstrip("/") + "index.html"] = layout(
            lang, routes, t(record["title"]) + t((" | Дела в дороге | Костя Базров", " | Field notes | Kostia Bazrov")),
            t(record["summary"]), body, image="assets/field-ampera.webp", extra_head=head,
        )

    return pages, ["/" + name.removesuffix("index.html") for name in pages]
