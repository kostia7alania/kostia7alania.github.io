"""The portfolio case uses screenshots of the same counter before and after a live edit."""
from html import escape

from vuetweak import REPO


def render_vuetweak_case(case, lang):
    def t(ru, en):
        return escape(ru if lang == 'ru' else en)

    landing = case["landing"][lang]
    shots = [
        ("before", t("Поле", "Inspect"),
         t("Я выбрал Counter внутри второго iframe. Справа у него поле setup.count со значением 2. Нажми Правка, чтобы увидеть редактор.",
           "I selected Counter in the second iframe. Its setup.count field on the right reads 2. Choose Edit to see the inline editor.")),
        ("edit", t("Правка", "Edit"),
         t("Ввёл 7 прямо в строке. До сохранения в закреплённом поле и на странице остаётся 2.",
           "I typed 7 in the row. The pinned field and the page still show 2 until I save.")),
        ("saved", t("Запись", "Save"),
         t("Сохранил. Счётчик на странице и закреплённое поле показали 7 без перезагрузки.",
           "I saved the edit. The counter on the page and the pinned value both changed to 7 without a reload.")),
        ("undo", t("Отмена", "Undo"),
         t("Отменил правку. Счётчик вернулся к 2, выбранный компонент и закреплённое поле остались на месте.",
           "I clicked Undo. The counter returned to 2, with the same component selected and the field still pinned.")),
    ]
    gallery = []
    for key, label, caption in shots:
        src = f"/assets/vuetweak/{lang}-{key}.png"
        checked = " checked" if key == "before" else ""
        priority = 'fetchpriority="high"' if checked else 'fetchpriority="low"'
        gallery.append(f'''              <input type="radio" id="shot-{key}" name="shot" aria-describedby="caption-{key}"{checked}>
              <label for="shot-{key}">{label}</label>
              <figure>
                <a href="{src}" aria-label="{t('Открыть снимок в полном размере', 'View full-size screenshot')}">
                  <img src="{src}" width="1580" height="1170" alt="VueTweak · Counter · {label}" {priority}>
                </a>
                <figcaption id="caption-{key}">{caption}</figcaption>
              </figure>''')
    screens = "\n".join(gallery)
    icons = "\n".join(
        f'              <figure><img src="/assets/vuetweak/{n}.png" alt="" width="{n}" height="{n}"><figcaption>{n} px</figcaption></figure>'
        for n in (16, 32, 48, 128)
    )
    return f'''        <div class="vt-intro">
          <header>
            <p class="case-category">{t(*case["category"])} · Vue 2 &amp; 3</p>
            <h1><img src="/tools/vuetweak/mark.svg" alt="" width="96" height="96">VueTweak</h1>
            <p class="case-summary">{t("На портале работало приложение на Vue. Инспектор InstaVue показывал", "I had a Vue app open on a production portal. The InstaVue inspector said")} <samp>No Vue apps detected</samp>.</p>
            <p>{t("Мне нужно было проверить, как изменится интерфейс, если поменять одно поле внутри iframe. Пересобирать приложение в проде ради этого не хотелось. Я написал расширение для Chrome. На этом портале оно нашло 91 компонент.", "I needed to see how the UI would react if I changed one field inside an iframe, without rebuilding the production app. I wrote a Chrome extension. It found 91 components on that same portal.")}</p>
            <div class="hero-actions">
              <a class="button button-primary" href="{landing}">{t('Сайт VueTweak и демо', 'Website and live demo')} <span aria-hidden="true">→</span></a>
              <a class="button button-secondary" href="{REPO}">GitHub <span aria-hidden="true">↗</span></a>
            </div>
          </header>
          <div class="vt-tour" role="group" aria-label="{t('Снимки инспектора по шагам', 'Step-by-step inspector screenshots')}">
            <p class="vt-label">{t('Тестовая страница. Как я поменял счётчик с 2 на 7', 'Test page walkthrough. Changing a counter from 2 to 7')}</p>
{screens}
          </div>
        </div>
        <dl class="case-facts">
          <div><dt>{t('Моя работа', 'My work')}</dt><dd>{t(*case["role"])}</dd></div>
          <div><dt>{t('Стек', 'Stack')}</dt><dd>{escape(case["stack"])}</dd></div>
          <div><dt>{t('Что проверил', 'What I tested')}</dt><dd>{t('Правка и отмена в production без перезагрузки страницы', 'Editing and undoing changes in production without a page reload')}</dd></div>
        </dl>
        <section class="vt-section">
          <div class="vt-copy">
            <h2>{t('Как найти Vue внутри iframe', 'Finding Vue inside an iframe')}</h2>
            <p>{t('У каждого iframe свой документ и свой JavaScript. Я получаю список фреймов у Chrome и запускаю поиск отдельно в каждом, куда браузер дал доступ. Внутри одного может жить Vue 2, а ещё на уровень глубже уже Vue 3.', 'Each iframe has its own document and JavaScript environment. I ask Chrome for the frame list, then run the search in each frame the browser allows. A Vue 2 app can contain another frame running Vue 3.')}</p>
            <p>{t('По ссылкам на работающие экземпляры Vue я собираю дерево компонентов. В Vue 2 читаю props и data, а в Vue 3 ещё и состояние из setup. Вычисляемые свойства доступны только для чтения. Это работает в DEV и PROD без пересборки. Если сборка убрала все такие ссылки, восстановить дерево не получится.', 'I build the tree by following references to live Vue instances. I read props and data in Vue 2 and also expose setup state in Vue 3. Computed properties are read-only. This works in dev and production without a rebuild. If the build removes all those references, there is no tree to inspect.')}</p>
            <a class="text-link" href="{REPO}/blob/main/docs/architecture.md">{t('Как устроен поиск', 'Read the architecture notes')} ↗</a>
          </div>
          <figure class="vt-tree">
            <div class="vt-frame">
              <div><span>iframe 1</span><strong>Vue 2.7.16</strong></div>
              <code>AppTwo → DemoCard</code>
              <div class="vt-frame">
                <div><span>iframe 2</span><strong>Vue 3.5.47</strong></div>
                <code>AppThree → Counter</code>
                <code>setup.count <strong>2 → 7 → 2</strong></code>
              </div>
            </div>
            <figcaption>{t('На скриншотах выше тестовая страница. Сама страница без Vue, внутри неё два вложенных iframe. В каждом по два компонента. Поэтому в панели 4 компонента и 2 из 3 фреймов с Vue. На стенде обе сборки production, вызовы API Chrome имитируются.', 'The screenshots show a test page with no Vue in the outer document. Two nested iframes each contain two components. That makes four components across two of the three frames. Both apps run production builds. The fixture simulates Chrome extension APIs.')}</figcaption>
          </figure>
        </section>
        <section class="vt-section vt-work">
          <div class="vt-copy">
            <h2>{t('Как не потерять нужное поле', 'Keeping one field in sight')}</h2>
            <p>{t('Нажми / и начни вводить имя компонента или адрес iframe. Наведи курсор на строку дерева, и расширение подсветит элемент на странице. В панели состояния можно переключить флаг одним кликом или отредактировать JSON прямо в строке.', 'Press / to search by component name or frame URL. Hover over a tree row to highlight its element on the page. In the state panel you can toggle a flag in one click or edit JSON right in the row.')}</p>
            <p>{t('Поле можно найти по имени, пути или значению и закрепить над списком. После перезагрузки VueTweak сверяет адреса фреймов и путь в дереве компонентов. Если совпадение однозначное, закреплённая строка возвращается со свежим значением. Старую правку расширение повторно не применяет.', 'Search by key, path or value, then pin a field above the list. After a reload VueTweak matches the frame URLs and component path. A unique match brings back the pin with the current value. VueTweak never replays an earlier edit.')}</p>
            <p>{t('Для сложных случаев можно скопировать путь или передать выбранный компонент в консоль этого фрейма под именем', 'For a closer look, copy the path or expose the selected component in that frame’s console as')} <code>window.$vs0</code>.</p>
          </div>
          <figure>
            <a class="vt-zoom" href="{landing}inspector.png"><img src="{landing}inspector.png" width="1580" height="1170" loading="lazy" alt="{t('Панель DemoCard с закреплённым полем data.count и раскрытыми настройками', 'DemoCard inspector with data.count pinned above the expanded settings')}"></a>
            <figcaption>{t('Vue 2. Пока я смотрю вложенные настройки, data.count остаётся перед глазами.', 'Vue 2. I can explore nested settings while keeping data.count in sight.')}</figcaption>
          </figure>
        </section>
        <section class="vt-section">
          <div class="vt-copy">
            <h2>{t('Когда отмена опаснее правки', 'When Undo could overwrite a newer value')}</h2>
            <p>{t('Допустим, я поменял 2 на 7. Пока я смотрел на страницу, приложение само обновило счётчик до 9. Если сейчас вернуть 2, я затру свежие данные.', 'Suppose I change 2 to 7. While I’m looking at the page, the app updates the counter to 9. Blindly restoring 2 would overwrite that newer value.')}</p>
            <p>{t('Поэтому перед записью и отменой расширение сверяет documentId и метку документа, затем проверяет компонент и значение поля. Если оно уже изменилось, расширение оставляет его в покое. Отмена правки не отзывает запросы, которые успело отправить приложение.', 'Before a write or undo, VueTweak checks Chrome’s documentId and the page’s own token, then the component instance and the current value. If the value has changed, VueTweak leaves it alone. Undo cannot retract a request the app already sent.')}</p>
            <a class="text-link" href="{REPO}/blob/main/VALIDATION.md">{t('Что проверено на стенде', 'See the browser test results')} ↗</a>
          </div>
          <table class="vt-table">
            <caption>{t('Два сценария для', 'Two examples for')} <code>setup.count</code></caption>
            <thead><tr><th scope="col">{t('Действие','Action')}</th><th scope="col">{t('Обычная правка','My edit')}</th><th scope="col">{t('Пришло обновление','App update')}</th></tr></thead>
            <tbody>
              <tr><th scope="row">{t('Было','Initial value')}</th><td>2</td><td>2</td></tr>
              <tr><th scope="row">{t('Сохранил','Saved')}</th><td>7</td><td>7</td></tr>
              <tr><th scope="row">{t('Перед отменой','Before Undo')}</th><td>7</td><td>9</td></tr>
              <tr><th scope="row">{t('После отмены','After Undo')}</th><td>2</td><td>9</td></tr>
            </tbody>
          </table>
        </section>
        <section class="vt-section vt-brand">
          <div class="vt-copy">
            <h2>{t('Что помещается в 16 пикселей', 'A logo in 16 pixels')}</h2>
            <p>{t('Tweak значит слегка подправить. В моём случае часто достаточно поменять одно поле. Зелёная V отсылает к Vue, а её правая сторона служит дорожкой для фиолетового ползунка.', 'VueTweak takes its name from the small adjustment you make to see what changes on the page. The right stroke of the green V doubles as a slider track. The violet dot is its thumb.')}</p>
            <p>{t('На панели Chrome у иконки всего 16 пикселей. Для неё я убрал белую точку в центре регулятора и отдал знаку всю ширину. На больших размерах вернул точку и поля.', 'The Chrome toolbar gives the icon 16 pixels. I removed the white centre of the thumb and used the full width. The larger icons bring the centre and margins back.')}</p>
          </div>
          <div class="vt-identity">
            <div class="vt-icons">
{icons}
            </div>
            <p lang="en">Inspect. Tweak. See it live.</p>
            <span>{t('Vue 2 и 3 в DEV и PROD. Даже во вложенных iframe.', 'Vue 2 & 3 in DEV and PROD. Even in nested iframes.')}</span>
          </div>
        </section>
        <div class="vt-end">
          <div>
            <h2>{t('Попробуй на корзине', 'Try it on a shopping cart')}</h2>
            <p>{t('Корзина с клавишами работает на Vue 3 внутри двух iframe. Смени цвет, включи подсветку или добавь третью клавишу. Если расширение уже установлено, найди CartItem и поменяй setup.quantity прямо из панели.', 'The Vue 3 cart runs inside two nested iframes. Pick a color, toggle the backlight or add a third key. With VueTweak installed, find CartItem and edit setup.quantity in the extension.')}</p>
          </div>
          <a class="button button-primary" href="{landing}#demo">{t('Попробовать демо', 'Try the live demo')} <span aria-hidden="true">→</span></a>
        </div>'''
