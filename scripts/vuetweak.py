"""Bilingual, portable landing page. All runtime assets live next to the English page."""
from html import escape

REPO = 'https://github.com/kostia7alania/vuetweak'
HOME = 'https://kostia7alania.ru/tools/vuetweak/'


def render_vuetweak(lang, stylesheet):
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
  <meta name="theme-color" content="#0c1218">
  <style>html {{ background: #0c1218; color: #edf4f2 }}</style>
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
  <link rel="stylesheet" href="{prefix}{stylesheet}">
  <script defer src="{prefix}cart.js"></script>
</head>
<body>
  <header class="wrap">
    <a class="brand" href="./"><img src="{prefix}mark.svg" width="48" height="48" alt="">VueTweak</a>
    <nav aria-label="{t('Навигация','Navigation')}">
      <a class="tour" href="#inspector">{t('Инспектор','Inspector')}</a>
      <a href="#install">{t('Установка','Install')}</a>
      <a href="{REPO}">GitHub</a>
      <a class="language" href="{alternate}" hreflang="{other}" lang="{other}" aria-label="{t('English','Русский')}">{other.upper()}</a>
    </nav>
  </header>
  <main>
    <section class="hero wrap">
      <div class="intro">
        <h1 lang="en">Inspect. Tweak.<br>See it live.</h1>
        <p class="support">{t('Vue 2 и 3 в DEV и PROD.', 'Vue 2 & 3 in DEV and PROD.')}<br>{t('Даже во вложенных iframe.', 'Even in nested iframes.')}</p>
        <p>{t('Расширение для Chrome. Меняй состояние компонентов Vue прямо на странице без пересборки и перезагрузки.', 'A Chrome extension to inspect and edit Vue component state on the page. No rebuild or reload needed.')}</p>
        <div class="actions">
          <a class="download" href="{download}">{download_icon}{t('Скачать для Chrome', 'Download for Chrome')}</a>
          <a class="quiet" href="#install">{t('Как установить', 'Install guide')}</a>
        </div>
        <small>{t('ZIP для ручной установки в Chrome 116 и новее', 'ZIP for manual installation in Chrome 116 or later')}</small>
      </div>
      <figure class="lab" id="demo" aria-labelledby="demo-caption">
        <div class="sample">
          <div class="bar"><span class="dots" aria-hidden="true"></span><span>Checkout.vue</span><b>Vue 2</b></div>
          <div class="cart">
            <div class="frame"><span>iframe</span><span>CartItem.vue</span><b>Vue 3</b></div>
            <div class="product">
              <img src="{prefix}keycap.svg" width="110" height="105" alt="">
              <div><strong>{t('Клавиша V', 'V keycap')}</strong><span><output id="units">2</output> × $12</span></div>
              <output id="total" aria-label="{t('Сумма','Subtotal')}">$24</output>
            </div>
          </div>
        </div>
        <div class="editor">
          <div class="bar">
            <img src="{prefix}mark.svg" width="33" height="33" alt="">
            <strong>VueTweak</strong><span class="path">/ CartItem</span>
            <button id="undo" type="button" disabled><svg aria-hidden="true" viewBox="0 0 24 24"><path d="M9 5 3 11l6 6M4 11h10a7 7 0 0 1 7 7"/></svg>{t('Отменить','Undo')}</button>
          </div>
          <div class="row">
            <code>setup.<b>quantity</b></code>
            <div class="stepper">
              <button type="button" id="subtract" aria-label="{t('Уменьшить количество','Decrease quantity')}">−</button>
              <output id="quantity" aria-label="quantity">2</output>
              <button type="button" id="add" aria-label="{t('Увеличить количество','Increase quantity')}">+</button>
            </div>
          </div>
        </div>
        <figcaption id="demo-caption">{t('Демо корзины. Нажми +, чтобы добавить клавишу за $12. Затем отмени правку.', 'Cart demo. Press + to add a $12 keycap, then try Undo.')}</figcaption>
      </figure>
    </section>
    <section id="inspector">
      <div class="wrap detail">
        <div class="description">
          <h2>{t('Как найти нужный компонент', 'Find the right component')}</h2>
          <p>{t('Я сделал VueTweak, когда на рабочем портале привычные инструменты не увидели приложение внутри iframe. Мне нужно было посмотреть состояние в production без пересборки.', 'I built VueTweak when my usual tools missed the app inside an iframe on a production portal. I needed to inspect it without a rebuild.')}</p>
          <dl>
            <dt>{t('Выбери фрейм на странице', 'Pick a frame on the page')}</dt>
            <dd>{t('В боковой панели нажми Выбрать фрейм и кликни внутри него. Наведи курсор на компонент в дереве, и расширение подсветит его на странице.', 'Choose Pick frame in the side panel and click inside the iframe. Hover over a component in the tree to highlight it on the page.')}</dd>
            <dt>{t('Закрепи поле', 'Keep a field in view')}</dt>
            <dd>{t('Ищи по ключу, пути или значению. Закрепи поле и закрой окно. Когда снова откроешь тот же компонент, увидишь текущее значение. Можно скопировать его или путь, а сам компонент передать в консоль фрейма через', 'Search by key, path or value. Pin a field and reopen the popup on the same component to see its current value. Copy its path or value, or access the instance in the frame’s Console as')} <code>window.$vs0</code>.</dd>
            <dt>{t('Проверь правку', 'Try a change')}</dt>
            <dd>{t('Измени props, data или setup и проверь результат. Можно вернуть прежнее значение, пока приложение само не изменило его.', 'Edit props, data or setup and see what the app accepted. Undo restores the previous value if the app hasn’t changed it since.')}</dd>
          </dl>
        </div>
        <figure>
          <a class="screenshot" href="./inspector.png" aria-label="{t('Открыть снимок панели в полном размере','Open full-size screenshot')}"><img loading="lazy" src="./inspector.png" width="1580" height="1170" alt="{t('Окно VueTweak с двумя iframe и закреплённым полем data.count', 'VueTweak with two iframes and a pinned data.count field')}"></a>
          <figcaption>{t('Тестовая страница без Vue содержит два вложенных iframe. В каждом по два компонента. Отсюда в панели 4 компонента и 2 из 3 фреймов с Vue.', 'The test page has no Vue of its own. Each nested iframe contains two components, so the inspector reports four components and Vue in two of three frames.')}</figcaption>
        </figure>
      </div>
    </section>
    <section class="wrap setup" id="install">
      <div>
        <h2>{t('Установка в Chrome','Install in Chrome')}</h2>
        <a class="download" href="{download}">{download_icon}{t('Скачать ZIP','Download ZIP')}</a>
      </div>
      <div>
        <ol>
          <li>{t('Распакуй архив в папку, которую оставишь на компьютере.', 'Extract the ZIP to a folder you’ll keep on your computer.')}</li>
          <li>{t('Открой', 'Open')} <code>chrome://extensions</code> {t('и включи режим разработчика.', 'and turn on Developer mode.')}</li>
          <li>{t('Нажми', 'Click')} <strong>{t('Загрузить распакованное расширение','Load unpacked')}</strong> {t('и выбери папку с', 'and choose the folder containing')} <code>manifest.json</code>.</li>
        </ol>
        <details>
          <summary>{t('Как открыть iframe с другого сайта?', 'How do I inspect an iframe from another site?')}</summary>
          <p>{t('Включи Показать все фреймы. Раскрой строку с нужным адресом и нажми Разрешить. Подтверди доступ в Chrome и обнови список компонентов.', 'Turn on Show all frames. Expand the row for the site you need and choose Allow. Confirm access in Chrome and refresh the component list.')}</p>
        </details>
        <details>
          <summary>{t('Что происходит с данными?', 'Where does the data go?')}</summary>
          <p>{t('VueTweak работает в браузере без телеметрии. До перезапуска Chrome или перезагрузки расширения хранятся пути закреплённых полей и идентификаторы компонентов, без значений. Правка может запустить запросы приложения. Отмена вернёт значение поля, но не отзовёт запрос. Переданная в Console ссылка доступна странице, пока ты её не освободишь или не перезагрузишь страницу.', 'VueTweak runs in the browser without telemetry. Chrome keeps pinned paths and component identifiers until you restart Chrome or reload the extension. It doesn’t store the field values. An edit can trigger application requests. Undo restores the field but can’t retract a request. If you expose a component to the Console, the page can access it until you release it or reload.')}</p>
        </details>
      </div>
    </section>
  </main>
  <footer class="wrap">
    <a href="https://kostia7alania.ru/{'' if ru else 'en/'}cases/vuetweak/">{t('Как я сделал VueTweak','How I built VueTweak')}</a>
    <a href="{REPO}/releases">{t('Версии','Releases')}</a>
    <a href="{REPO}/issues">{t('Сообщить об ошибке','Report a bug')}</a>
  </footer>
</body>
</html>
'''
