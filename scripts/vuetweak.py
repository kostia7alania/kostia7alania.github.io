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
    title = t('VueTweak | Отладка Vue 2 и 3 внутри iframe', 'VueTweak | Inspect Vue 2 and Vue 3 inside iframes')
    description = t(
        'Расширение Chrome для поиска и правки состояния Vue 2 и Vue 3 во вложенных iframe и совместимых production-сборках без пересборки.',
        'Inspect and edit Vue 2 and Vue 3 components inside nested iframes in Chrome, even in compatible production builds. No rebuild needed.',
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
        <h1>{t('Отладка Vue', 'Debug Vue')}<br>{t('внутри iframe', 'inside iframes')}</h1>
        <p>{t('VueTweak показывает компоненты Vue 2 и 3 во вложенных iframe. Меняй состояние прямо на странице.', 'Inspect Vue 2 and Vue 3 components across nested iframes. Edit live state without reloading the page.')}</p>
        <p>{t('В production пересборка не нужна, если сохранились ссылки на компоненты.', 'No rebuild needed in production if the app retains references to component instances.')}</p>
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
        <figcaption id="demo-caption">{t('Демо корзины. Измени количество кнопками + и −.', 'Cart demo. Try the + and − buttons to change the subtotal.')}</figcaption>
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
            <dd>{t('Ищи по ключу, пути или значению. Закрепи поле сверху и скопируй его путь или значение. Если нужно больше деталей, передай компонент в Console этого фрейма через', 'Filter by key, path or value. Pin a field at the top and copy its path or value. You can also access the instance in the frame’s Console as')} <code>window.$vs0</code>.</dd>
            <dt>{t('Проверь правку', 'Try a change')}</dt>
            <dd>{t('Измени props, data или setup и проверь результат. Можно вернуть прежнее значение, пока приложение само не изменило его.', 'Edit props, data or setup and see what the app accepted. Undo restores the previous value if the app hasn’t changed it since.')}</dd>
          </dl>
        </div>
        <figure>
          <a class="screenshot" href="{prefix}inspector.png" aria-label="{t('Открыть снимок панели в полном размере','Open full-size screenshot')}"><img loading="lazy" src="{prefix}inspector.png" width="1580" height="1170" alt="{t('Окно VueTweak с двумя iframe и закреплённым полем data.count', 'VueTweak with two iframes and a pinned data.count field')}"></a>
          <figcaption>{t('Панель VueTweak на тестовой странице с Vue 2 и Vue 3.', 'VueTweak on a test page running Vue 2 and Vue 3.')}</figcaption>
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
          <summary>{t('Что делать, если iframe не виден?', 'What if an iframe is missing?')}</summary>
          <p>{t('Включи Показать все фреймы, раскрой строку фрейма и проверь доступ. Для другого сайта Chrome может запросить разрешение. Если сборка не оставила ссылок на экземпляры Vue, найти компоненты не получится.', 'Enable Show all frames, expand the frame and check its access. Chrome may ask for permission for another site. Components cannot be discovered if the build removed the required Vue instance references.')}</p>
        </details>
        <details>
          <summary>{t('Что происходит с данными?', 'Where does the data go?')}</summary>
          <p>{t('VueTweak работает в браузере без телеметрии. Правка может запустить запросы приложения. Отмена вернёт значение поля, но не отзовёт запрос. Переданная в Console ссылка доступна странице, пока ты её не освободишь или не перезагрузишь страницу.', 'VueTweak runs in the browser without telemetry. An edit can trigger application requests. Undo restores the field but can’t retract a request. If you expose a component to the Console, the page can access it until you release it or reload.')}</p>
        </details>
      </div>
    </section>
  </main>
  <footer class="wrap">
    <a href="https://kostia7alania.ru/{'' if ru else 'en/'}cases/vuetweak/">{t('Костя Базров','Kostia Bazrov')}</a>
    <a href="{REPO}/releases">{t('Версии','Releases')}</a>
    <a href="{REPO}/issues">{t('Сообщить об ошибке','Report a bug')}</a>
  </footer>
</body>
</html>
'''
