"""Bilingual, portable landing page. All runtime assets live next to the English page."""
from html import escape

REPO = 'https://github.com/kostia7alania/vuetweak'
HOME = 'https://kostia7alania.ru/tools/vuetweak/'


def render_vuetweak(lang, files):
    ru = lang == 'ru'
    def t(russian, english):
        return escape(russian if ru else english)

    prefix = '../' if ru else './'
    alternate = '../' if ru else 'ru/'
    other = 'en' if ru else 'ru'
    canonical = HOME + ('ru/' if ru else '')
    title = t('VueTweak | Vue 2 и 3 в DEV и PROD, даже во вложенных iframe', 'VueTweak | Debug Vue 2 and 3 in dev and production inside nested iframes')
    description = t(
        'Меняй состояние Vue 2 и 3 в DEV и PROD, даже во вложенных iframe. Расширение Chrome с поиском компонентов и отменой правок.',
        'Inspect and edit Vue 2 and 3 in dev and production, even in nested iframes. Undo state changes without reloading the page.',
    )
    download = f'{REPO}/releases/latest/download/VueTweak-Chrome.zip'
    download_icon = '<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4"/></svg>'
    return f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="color-scheme" content="dark">
  <meta name="theme-color" content="#0b1014">
  <style>html {{ background: #0b1014; color: #eff5f3 }}</style>
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{canonical}">
  <link rel="alternate" hreflang="en" href="{HOME}">
  <link rel="alternate" hreflang="ru" href="{HOME}ru/">
  <link rel="alternate" hreflang="x-default" href="{HOME}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{HOME}cover.png">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{prefix}mark.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{prefix}{files['tokens.css']}">
  <link rel="stylesheet" href="{prefix}{files['landing.css']}">
  <link rel="license" href="{prefix}licenses.txt">
  <script defer src="{prefix}{files['motion.js']}"></script>
</head>
<body id="top">
  <header class="mast">
    <div class="wrap">
      <a class="brand" href="#top"><img src="{prefix}mark.svg" width="46" height="46" alt="">VueTweak</a>
      <nav aria-label="{t('Навигация','Navigation')}">
        <a href="#demo">{t('Демо','Demo')}</a>
        <a href="#inspector">{t('Инспектор','Inspector')}</a>
        <a href="#install">{t('Установка','Install')}</a>
      </nav>
      <div class="utilities">
        <a href="{REPO}">GitHub <span aria-hidden="true">↗</span></a>
        <a class="language" href="{alternate}" hreflang="{other}" lang="{other}" aria-label="{t('English','Русский')}">{other.upper()}</a>
      </div>
    </div>
  </header>
  <main>
    <section class="hero wrap">
      <div class="intro">
        <h1 lang="en">Inspect. <span>Tweak.</span> <em>See it live.</em></h1>
        <p class="support">{t('Vue 2 и 3 в DEV и PROD.', 'Vue 2 & 3 in DEV and PROD.')}<br>{t('Даже во вложенных iframe.', 'Even in nested iframes.')}</p>
        <p class="summary">{t('Меняй состояние компонентов Vue прямо в Chrome. Результат виден сразу, без пересборки.', 'Edit Vue component state right in Chrome. Watch the page respond without a rebuild.')}</p>
        <div class="actions">
          <a class="download" href="{download}">{download_icon}{t('Скачать для Chrome', 'Download for Chrome')}</a>
          <a class="quiet" href="#install">{t('Как установить', 'Install guide')} <span aria-hidden="true">↓</span></a>
        </div>
        <small>{t('ZIP для ручной установки в Chrome 116 и новее', 'ZIP for manual installation in Chrome 116 or later')}</small>
      </div>
      <figure class="lab" id="demo">
        <iframe title="{t('Интерактивная корзина VueTweak', 'Interactive VueTweak cart')}" src="checkout.html" width="620" height="550"></iframe>
        <figcaption>{t('Демо в двух iframe. Нажми +, смени цвет или коснись клавиш.', 'Live demo inside two iframes. Press +, switch colors or tap the keys.')}</figcaption>
      </figure>
    </section>
    <section id="inspector">
      <div class="wrap detail">
        <div class="description">
          <h2>{t('Что внутри iframe?', 'What’s inside the iframe?')}</h2>
          <p>{t('На рабочем портале привычные инструменты пропустили Vue внутри iframe. Я написал VueTweak, чтобы добраться до компонента прямо в проде.', 'My usual tools missed the Vue app inside an iframe on a production portal. I built VueTweak to inspect it on the spot.')}</p>
          <div class="steps" role="group" aria-label="{t('Обзор панели', 'Inspector tour')}">
            <button type="button" data-step="tree" aria-pressed="true">
              <strong>{t('Найди компонент', 'Find the component')}</strong>
              <span>{t('Нажми / и введи имя компонента или адрес фрейма. Наведи на строку, чтобы увидеть элемент на странице.', 'Press / and type a component name or frame URL. Hover over a row to highlight its element on the page.')}</span>
            </button>
            <button type="button" data-step="pin" aria-pressed="false">
              <strong>{t('Закрепи поле', 'Pin a field')}</strong>
              <span>{t('Нажми на булавку у data.count. Значение останется над списком, пока ты изучаешь другие поля.', 'Pin data.count to keep its current value above the list while you explore the rest of the component.')}</span>
            </button>
            <button type="button" data-step="undo" aria-pressed="false">
              <strong>{t('Проверь правку и отмени её', 'Try an edit and undo it')}</strong>
              <span>{t('Впиши 7 в count и сохрани. Страница сразу обновится. Кнопка отмены покажет путь к полю, которое можно вернуть.', 'Set count to 7 and save. Watch the page update. The Undo button names the exact field you can restore.')}</span>
            </button>
          </div>
          <a class="case-link" href="https://kostia7alania.ru/{'' if ru else 'en/'}cases/vuetweak/">{t('Как устроен VueTweak','How I built VueTweak')} <span aria-hidden="true">↗</span></a>
        </div>
        <figure>
          <a class="screenshot" href="./inspector.png" data-view="tree" aria-label="{t('Увеличить снимок панели','Enlarge the inspector screenshot')}">
            <img loading="lazy" src="./inspector.png" width="1580" height="1170" alt="{t('Панель VueTweak с DemoCard и закреплённым полем data.count', 'VueTweak inspecting DemoCard with data.count pinned')}">
            <span class="target" aria-hidden="true"></span>
            <span class="zoom" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M9 4H4v5m0 6v5h5m6 0h5v-5m0-6V4h-5"/></svg></span>
          </a>
          <figcaption>{t('На снимке тестовая страница без Vue. В ней два вложенных iframe, в каждом по два компонента. Всего четыре.', 'The test page itself has no Vue. Its two nested iframes each contain two components, four in total.')}</figcaption>
        </figure>
      </div>
    </section>
    <dialog id="zoom" aria-label="{t('Снимок инспектора','Inspector screenshot')}">
      <button type="button" autofocus aria-label="{t('Закрыть', 'Close')}">×</button>
    </dialog>
    <section class="wrap setup" id="install">
      <div>
        <h2>{t('Установка в Chrome','Install in Chrome')}</h2>
        <a class="download" href="{download}">{download_icon}{t('Скачать ZIP','Download ZIP')}</a>
      </div>
      <div>
        <ol>
          <li>{t('Распакуй архив в папку, которую оставишь на компьютере.', 'Extract the ZIP to a folder you’ll keep on your computer.')}</li>
          <li>{t('Открой', 'Open')} <button type="button" class="copy" aria-label="{t('Скопировать chrome://extensions', 'Copy chrome://extensions')}"><code>chrome://extensions</code><svg aria-hidden="true" viewBox="0 0 24 24"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15H3V3h12v2"/></svg></button> {t('и включи режим разработчика.', 'and turn on Developer mode.')}<span class="copied" role="status"></span></li>
          <li>{t('Нажми', 'Click')} <strong>{t('Загрузить распакованное расширение','Load unpacked')}</strong> {t('и выбери папку с', 'and choose the folder containing')} <code>manifest.json</code>.</li>
          <li>{t('Открой VueTweak на этой странице. Нажми /, найди CartItem в', 'Open VueTweak on this page. Press / and find CartItem in the')} <a href="#demo">{t('демо','demo')}</a>. {t('Поставь', 'Set')} <code>setup.quantity</code> {t('равным 3. Появится третья клавиша. Чтобы вернуть две, нажми Отменить в расширении.', 'to 3. A third key will appear. Click Undo in the extension to go back to two.')}</li>
        </ol>
        <details>
          <summary>{t('Как открыть iframe с другого сайта?', 'How do I inspect an iframe from another site?')}</summary>
          <p>{t('Включи Показать все фреймы. Раскрой строку с нужным адресом и нажми Разрешить. Подтверди доступ в Chrome и обнови список компонентов.', 'Turn on Show all frames. Expand the row for the site you need and choose Allow. Confirm access in Chrome and refresh the component list.')}</p>
        </details>
        <details>
          <summary>{t('Что происходит с данными?', 'Where does the data go?')}</summary>
          <p>{t('VueTweak работает в браузере без телеметрии. Chrome хранит пути закреплённых полей и идентификаторы компонентов без их значений. При перезапуске Chrome, перезагрузке или обновлении расширения закрепления сбрасываются. Правка может запустить запросы приложения. Отмена вернёт значение поля, но не отзовёт запрос. Переданная в Console ссылка доступна странице, пока ты её не освободишь или не перезагрузишь страницу.', 'VueTweak runs in the browser without telemetry. Chrome keeps pinned paths and component identifiers until you restart Chrome, reload the extension or update it. It doesn’t store the field values. An edit can trigger application requests. Undo restores the field but can’t retract a request. If you expose a component to the Console, the page can access it until you release it or reload.')}</p>
        </details>
      </div>
    </section>
  </main>
  <footer class="wrap">
    <a class="brand" href="#top"><img src="{prefix}mark.svg" width="42" height="42" alt="">VueTweak</a>
    <a href="{REPO}/releases">{t('Версии','Releases')}</a>
    <a href="{REPO}/issues">{t('Сообщить об ошибке','Report a bug')}</a>
    <a href="#top">{t('Наверх','Back to top')} ↑</a>
  </footer>
</body>
</html>
'''


def render_demo(lang, files, frame):
    ru = lang == 'ru'
    prefix = '../' if ru else './'
    title = 'Корзина VueTweak' if ru else 'VueTweak cart'
    if frame == 'checkout':
        head = '<style>body { margin:0 } iframe { display:block; border:0; width:100%; height:100dvh }</style>'
        body = f'<iframe title="{title} · CartItem" src="cart.html"></iframe>'
    else:
        head = f'''<link rel="stylesheet" href="{prefix}{files['tokens.css']}">
  <link rel="stylesheet" href="{prefix}{files['landing.css']}">
  <link rel="stylesheet" href="{prefix}{files['play.css']}">
  <script defer src="{prefix}{files['play.js']}"></script>'''
        fallback = 'Включи JavaScript для демо.' if ru else 'Enable JavaScript to run the demo.'
        body = f'<div id="playground"><noscript><img src="./inspector.png" alt="VueTweak"><p>{fallback}</p></noscript></div>'
    return f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="robots" content="noindex">
  <meta name="color-scheme" content="dark">
  <style>html {{ background:#0b1014; color:#eff5f3 }}</style>
  <title>{title}</title>
  {head}
</head>
<body>{body}</body>
</html>
'''
