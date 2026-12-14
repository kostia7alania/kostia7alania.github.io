"""Public, source-linked personal travel records. Private source archives stay elsewhere."""

REVIEW_DATE = "2026-12-14"
DRONE_SERIAL = "1581F6Z9C239E0037UP4"
SCOOTER_PLATE = "DK-5745-FDQ"
BALI_REPORT = "STPL/795/VIII/2025/Polsek Kuta Utara"

SOURCES = {
    "detik": {
        "title": ("detikOto, 2025-04-08", "detikOto, 2025-04-08"),
        "url": "https://oto.detik.com/catatan-pengendara-motor/d-7858749/viral-bule-rusia-kemalingan-honda-beat-di-palembang-lagi-touring-bali-danau-toba",
    },
    "suara": {
        "title": ("Suara, 2025-04-07", "Suara, 2025-04-07"),
        "url": "https://www.suara.com/lifestyle/2025/04/07/163942/palembang-kembali-jadi-sorotan-viral-motor-wna-dicuri-netizen-serbu-kolom-komentar?page=2",
    },
    "antara": {
        "title": ("ANTARA Sumsel, 2025-04-09", "ANTARA Sumsel, 2025-04-09"),
        "url": "https://sumsel.antaranews.com/berita/780737/polisi-palembang-tahan-pelaku-pencurian-motor-milik-wisatawan-rusia",
    },
    "return": {
        "title": ("Sumselupdate, возвращение имущества", "Sumselupdate, return of the property"),
        "url": "https://sumselupdate.com/motornya-dapat-kembali-turis-wna-asal-rusia-sebut-kinerja-polisi-indonesia-powerful/",
    },
    "sipp": {
        "title": ("SIPP PN Palembang, поиск по номеру дела", "SIPP PN Palembang, search by case number"),
        "url": "https://sipp.pn-palembang.go.id/",
    },
    "kompastv": {
        "title": ("KompasTV Palembang, 2025-04-17", "KompasTV Palembang, 2025-04-17"),
        "url": "https://www.youtube.com/watch?v=giEUNScth6c",
    },
    "tiktok": {
        "title": ("Мой исходный TikTok", "My original TikTok"),
        "url": "https://www.tiktok.com/@kostia7alania/video/7490176604665105682",
    },
    "bali-visit-audio": {
        "title": ("Моя короткая аудиозапись в DVACHERS Travel, 2025-08-06", "My short audio post in DVACHERS Travel, 2025-08-06"),
        "url": "https://t.me/dvachers_travel_chat/4701",
    },
    "bali-audio": {
        "title": ("Моя аудиозапись в DVACHERS Travel, 2025-08-21", "My audio post in DVACHERS Travel, 2025-08-21"),
        "url": "https://t.me/dvachers_travel_chat/4793",
    },
    "dji-method": {
        "title": ("Метод разбора журналов DJI RC", "DJI RC log analysis method"),
        "url": "https://www.mdpi.com/1424-8220/23/21/8934",
    },
    "gopro": {
        "title": ("Документация GoPro GPMF", "GoPro GPMF documentation"),
        "url": "https://github.com/gopro/gpmf-parser",
    },
    "baliforum": {
        "title": ("Моё интервью Балифоруму, 2025-04-22", "My BaliForum interview, 2025-04-22"),
        "url": "https://baliforum.ru/p/u-motoputeshestvennika-na-sumatre-ugnali-arendovannyy-bayk-istoriya-so-schastlivym-kontsom",
    },
    "archive-notes": {
        "title": ("Реестр опубликованных источников", "Published source register"),
        "url": "/field-notes/sources.json",
    },
}

RECORDS = [
    {
        "slug": "palembang-scooter-2025",
        "title": ("Палембанг", "Palembang"),
        "subtitle": ("Скутер, который вернули", "The scooter that came back"),
        "date": "2025-04-03",
        "place": ("Южная Суматра, Индонезия", "South Sumatra, Indonesia"),
        "summary": (
            "У меня угнали арендованный Honda BeAT с DJI и GoPro. Пока шло расследование, я продолжил поездку к озеру Тоба. Потом скутер вернули, а историю пришлось восстанавливать по документам, переписке и журналам пульта.",
            "My rented Honda BeAT was stolen with a DJI drone and GoPro. I continued towards Lake Toba while the investigation went on. The scooter came back. Later I pieced the story together from records, messages and controller logs.",
        ),
        "identifiers": [SCOOTER_PLATE, DRONE_SERIAL, "689/Pid.B/2025/PN Plg", "572/Pid.B/2025/PN Plg", "1211/Pid.B/2025/PN Plg"],
        "related": "bali-drone-2025",
        "related_text": ("Тот же DJI снова украли на Бали", "The same DJI was stolen again in Bali"),
        "timeline": [
            {
                "date": "2025-04-03",
                "label": ("Около 05:30 WIB", "Around 05:30 WIB"),
                "title": ("Кража скутера", "The scooter is stolen"),
                "text": ("В обвинении по делу 689 указаны парковка у Pecel Lele Mamat в Палембанге, мой арендованный Honda BeAT DK-5745-FDQ и время около 05:30. Это время из фабулы обвинения. О происшествии я узнал утром.", "The indictment in case 689 places the theft of my rented Honda BeAT DK-5745-FDQ at the parking area beside Pecel Lele Mamat in Palembang, around 05:30. That time comes from the indictment. I discovered the theft that morning."),
                "sources": ["sipp", "detik"],
                "kind": ("Обвинение и мой рассказ", "Indictment and my account"),
            },
            {
                "date": "2025-04-03",
                "label": ("06:28:55 WIB, первое найденное обращение", "06:28:55 WIB, earliest located appeal"),
                "title": ("Кто не спит?", "Who is awake?"),
                "text": ("В моём Telegram-архиве сохранился пересланный пост с просьбой помочь связаться с прокатом Pakegoo и проверить, есть ли трекер. В раннем тексте я ошибочно написал про Самосир. Место кражи в заявлении и судебной карточке - Палембанг. Время этого сообщения получено из сохранённого Unix timestamp.", "My Telegram archive retains a forwarded appeal asking for help reaching Pakegoo rental and checking for a tracker. I mistakenly mentioned Samosir in that early message. The complaint and court card place the theft in Palembang. This message time comes from its preserved Unix timestamp."),
                "sources": ["archive-notes"],
                "kind": ("Мой пост в архиве Telegram", "My post preserved in the Telegram export"),
            },
            {
                "date": "2025-04-03",
                "label": ("Первые дни, часы Direct не установлены", "The first days, Direct timezone unresolved"),
                "title": ("Полиция, Gojek и рабочий созвон", "Police, Gojek and a work call"),
                "text": ("В Direct я написал, что был в полиции. В следующем найденном сообщении - что еду на Gojek в отель и одновременно нахожусь на рабочем созвоне. Это датированные сообщения из моего архива. Отождествление водителя с поздним контактом Gojek ещё требует сверки.", "In Direct I wrote that I had been to the police station. The next located message says I was riding a Gojek to the hotel while on a work call. These are dated messages from my archive. Matching that rider to a later Gojek contact still requires verification."),
                "sources": ["archive-notes"],
                "kind": ("Мои сообщения Instagram Direct", "My Instagram Direct messages"),
            },
            {
                "date": "2025-04-03",
                "label": ("12:58 - 14:29 WIB", "12:58 - 14:29 WIB"),
                "title": ("Техника оставила следы", "The equipment leaves a trace"),
                "text": ("В восстановленном журнале есть сигнал связи с камерой около 12:58. С 13:42 появляются четыре видеокэша, а около 14:28 созданы две короткие записи FlightRecord. Связь раннего сигнала с конкретным дроном остаётся выводом по соседним событиям. GPS относится к пульту.", "The recovered logs show a camera connection event around 12:58. Four cached videos follow from 13:42, and two short FlightRecords begin around 14:28. Linking the early connection to this particular drone relies on nearby events. The GPS data belongs to the controller."),
                "sources": ["dji-method"],
                "kind": ("Мой архив DJI, повторный анализ", "My DJI archive, reproduced analysis"),
            },
            {
                "date": "2025-04-06",
                "label": ("2025-04-06 - 2025-04-11", "2025-04-06 - 2025-04-11"),
                "title": ("Продолжил путь в Медан и на Тоба", "I continued to Medan and Toba"),
                "text": ("В переписке написал, что прибыл в Медан автобусом. В сторис сохранились Медан, Тоба и Самосир. Бронирования тех дней дают дополнительные даты, а после обнаружения скутера я планировал возвращение в Палембанг. Балифорум позже опубликовал моё интервью об этой части поездки.", "I wrote that I had arrived in Medan by bus. My stories retain Medan, Toba and Samosir. Bookings from those days provide additional dates. After the scooter was found, I planned my return to Palembang. BaliForum later published my interview about this part of the trip."),
                "sources": ["archive-notes", "baliforum"],
                "kind": ("Моя переписка, сторис и интервью", "My messages, stories and interview"),
            },
            {
                "date": "2025-04-07",
                "label": ("2025-04-07 - 2025-04-08", "2025-04-07 - 2025-04-08"),
                "title": ("Обращение разошлось по СМИ", "The appeal reaches the news"),
                "text": ("Suara сохранило вставку моего исходного TikTok. 2025-04-08 detikOto сообщило, что ролик набрал более 2 млн просмотров. Количество уникальных зрителей и их география неизвестны.", "Suara preserved an embed of my original TikTok. On 2025-04-08 detikOto reported more than 2 million views. Unique viewers and their locations are unknown."),
                "sources": ["suara", "detik", "tiktok"],
                "kind": ("СМИ, исторический счётчик", "News coverage, historical view count"),
            },
            {
                "date": "2025-04-08",
                "label": ("2025-04-08 - 2025-04-09", "2025-04-08 - 2025-04-09"),
                "title": ("Скутер нашли", "The scooter is found"),
                "text": ("ANTARA 2025-04-09 передало слова полиции о задержании и обнаружении похищенных вещей. Карточки суда связывают скупку скутера с 2025-04-08, но расходятся во времени передачи: около 16:00 и около 17:30.", "On 2025-04-09 ANTARA reported the police account of an arrest and recovered property. The court cards place receipt of the scooter on 2025-04-08, with conflicting times of around 16:00 and 17:30."),
                "sources": ["antara", "sipp"],
                "kind": ("Сообщение полиции через СМИ и судебные карточки", "Police account in the news and court records"),
            },
            {
                "date": "2025-04-16",
                "label": ("2025-04-16", "2025-04-16"),
                "title": ("Возвращение и пресс-конференция", "Return and press conference"),
                "text": ("В Polrestabes Palembang прошла пресс-конференция. Сохранились репортажи и короткий клип из моего Instagram Direct. Сюжет KompasTV опубликован на следующий день. Судебная роль Лео уточняется ниже.", "Polrestabes Palembang held a press conference. News reports and a short clip from my Instagram Direct survive. KompasTV published its segment the following day. Leo's legal role is clarified below."),
                "sources": ["return", "kompastv"],
                "kind": ("Репортажи и личный архив", "News reports and personal archive"),
            },
            {
                "date": "2025-08-12",
                "label": ("2025-08-12 - 2026-01-05", "2025-08-12 - 2026-01-05"),
                "title": ("Судебные решения", "Court decisions"),
                "text": ("За скупку похищенного по делу 572 Лео назначили 1 год 4 месяца. По делу 689 о краже моего арендованного скутера Гали назначили 2 года 6 месяцев. Его дело 1211 и срок 3 года относятся к другому скутеру. Где они сейчас и как исполнены решения, пока не установлено.", "Leo received 1 year 4 months for handling stolen property in case 572. Gali received 2 years 6 months in case 689 concerning my rented scooter. His 3-year sentence in case 1211 concerns another scooter. Their current custody and the execution of these decisions remain unverified."),
                "sources": ["sipp"],
                "kind": ("Резолютивные части SIPP", "Operative parts published in SIPP"),
            },
        ],
        "questions": [
            (("Прокат, риск и страховка", "Rental, risk and insurance"), ("В раннем посте я просил помочь связаться с Pakegoo и узнать о трекере. По моему воспоминанию, я принял риск, а владелец просил подождать и обещал попробовать ещё один вариант. Переписка с этой репликой пока не найдена. Что он имел в виду, не установлено. В интервью Балифоруму упомянуты условия простоя и доставки, но подтверждённого платежа в этом наборе нет.", "My early post asked for help reaching Pakegoo and asking about a tracker. I remember accepting the risk while the owner asked me to wait and try one more option. The message with that exchange has not yet been located. His intention is unverified. The BaliForum interview mentions downtime and transport terms, but this collection contains no verified payment record.")),
            (("Что именно установил суд?", "What did the court establish?"), ("В опубликованной резолютивной части 572 квалификация - penadahan, приобретение/оборот похищенного. В 689 - кража при отягчающих обстоятельствах. Текст обвинения, решение и текущий статус исполнения имеют разные даты. Полных мотивированных актов в сохранённом наборе нет.", "The published operative part of 572 says penadahan, handling stolen property. Case 689 concerns aggravated theft. The indictment, decision and current enforcement status refer to different stages. The preserved collection does not contain the full reasoned judgments.")),
            (("Где расходятся источники?", "Where do the sources disagree?"), ("В 689 назван Noval, в 572 Kelvin и один раз Kevin. Их тождество не установлено. Дата передачи скутера совпадает, время различается на 1 час 30 минут. В 572 есть противоречивая шаблонная фраза о июне 2024 года. Эти расхождения сохранены для проверки по полным актам.", "Case 689 names Noval, while 572 names Kelvin and once Kevin. Their identity has not been established. The transfer date agrees, but the times differ by 90 minutes. Case 572 also has an inconsistent boilerplate reference to June 2024. The discrepancies are retained for checking against the full judgments.")),
            (("Что показывает GPS?", "What does the GPS show?"), ("4 191 строка GPS за 2025-04-03 относится к DJI RC 2. Медианная заявленная точность 49 строк вокруг запуска - 2,6 м. Скриншот расстояния 224,03 м показывает замер между выбранными точками. Сам скутер в этой точке по этим данным не установлен. Координаты GoPro от 8 апреля имеют невалидный GPS fix.", "The 4,191 GPS rows for 2025-04-03 belong to the DJI RC 2. The median reported accuracy of 49 rows around the start events is 2.6 m. A 224.03 m screenshot measures selected points. These data do not establish the scooter's position there. The GoPro coordinates dated April 8 have an invalid GPS fix.")),
        ],
    },
    {
        "slug": "bali-drone-2025",
        "title": ("Бали", "Bali"),
        "subtitle": ("Тот же дрон. Другая кража.", "The same drone. A second theft."),
        "date": "2025-08-04",
        "place": ("Кута-Утара, Бадунг, Индонезия", "Kuta Utara, Badung, Indonesia"),
        "summary": ("В августе мой DJI Mini 4 Pro украли снова. Я писал в полицию и DJI. После одного из разговоров записал, что сотрудник ссылался на связи в иммиграционной службе. Здесь собираю датированную переписку и запись разговора.", "In August my DJI Mini 4 Pro was stolen again. I contacted the police and DJI. After one conversation I wrote that an officer had referred to connections in immigration. Here I collect the dated correspondence and the recording."),
        "identifiers": [DRONE_SERIAL, BALI_REPORT],
        "related": "palembang-scooter-2025",
        "related_text": ("Этот DJI вернули после кражи в Палембанге", "This DJI was recovered after the Palembang theft"),
        "timeline": [
            {
                "date": "2025-08-04", "label": ("Ночь 2025-08-03 - 2025-08-04", "Night of 2025-08-03 - 2025-08-04"),
                "title": ("Повторная кража", "A second theft"),
                "text": ("Я сообщил DJI о повторной краже 2025-08-04 в прежней палембангской ветке поддержки. В тот же день описал кражу DJI Mini 4 Pro в личной переписке. Дату обращения можно сверить по письму и заявлению.", "On 2025-08-04 I reported another theft to DJI in the earlier Palembang support thread. I also described the theft of the DJI Mini 4 Pro in messages that day. The report date can be checked against the email and police paperwork."),
                "sources": [], "kind": ("Мои письма и личный архив", "My emails and personal archive"),
            },
            {
                "date": "2025-08-05", "label": ("2025-08-04 - 2025-08-05", "2025-08-04 - 2025-08-05"),
                "title": ("Заявление в Кута-Утара", "Report to Kuta Utara police"),
                "text": ("Заявление STPL/795/VIII/2025/Polsek Kuta Utara зарегистрировано 5 августа. В тексте сказано, что кража обнаружена 4 августа около 10:00 WITA. Сопроводительный документ Polres Badung тоже датирован 5 августа. Результат расследования по этим бумагам не установлен.", "Police complaint STPL/795/VIII/2025/Polsek Kuta Utara was registered on August 5. Its text says the theft was discovered on August 4 around 10:00 WITA. The Polres Badung cover document is also dated August 5. These papers do not establish the investigation's outcome."),
                "sources": [], "kind": ("Фото полицейских документов в моём архиве", "Photos of police paperwork in my archive"),
            },
            {
                "date": "2025-08-06", "label": ("2025-08-06, 20:51:13 WITA", "2025-08-06, 20:51:13 WITA"),
                "title": ("Короткая запись визита", "A short visit recording"),
                "text": ("Мой исходный аудиопост №4701 опубликован 6 августа. Получена запись длительностью 121,2 секунды и машинная расшифровка на индонезийском с временными метками. Она не вычитана по звуку; личности голосов не установлены. Дата 8 августа в личном экспорте относится к пересылке этого поста.", "My original audio post 4701 was published on August 6. A 121.2-second recording and timestamped machine transcription in Indonesian have been recovered. The transcript has not been checked against the audio, and speakers have not been identified. August 8 in the personal export is the forwarding date."),
                "sources": ["bali-visit-audio"], "kind": ("Первичный аудиопост; машинная ASR не вычитана", "Original audio post; machine ASR unreviewed"),
            },
            {
                "date": "2025-08-21", "label": ("2025-08-21", "2025-08-21"),
                "title": ("Разговор об иммиграции", "The immigration conversation"),
                "text": ("После встречи я написал, что сотрудник дал мне месяц на визовый вопрос и сослался на связи в иммиграшке. Я воспринял это как давление после моих обращений по краже. В тот же день выложил аудио в DVACHERS Travel. Слова на аудио ещё предстоит сверить.", "After the meeting I wrote that an officer had given me a month to deal with my visa and referred to connections in immigration. I experienced this as pressure following my theft reports. I posted audio in DVACHERS Travel that day. The spoken words still need to be checked."),
                "sources": ["bali-audio"], "kind": ("Моё датированное свидетельство", "My dated first-person account"),
            },
            {
                "date": "2025-08-25", "label": ("2025-08-25", "2025-08-25"),
                "title": ("Серийник связывает оба дела", "A serial number connects the cases"),
                "text": ("Полный серийный номер DJI из моего письма от 25 августа встречается пять раз в исходном журнале пульта за 3 апреля. Поэтому связь двух эпизодов можно проверить по устройству. В сентябрьском письме номер набран иначе, этот вариант не найден в апрельском логе.", "The complete DJI serial in my August 25 email appears five times in the April 3 controller log. This connects the two incidents through the device. A different spelling in a September email does not appear in the April log."),
                "sources": [], "kind": ("Моё письмо и точное совпадение в журнале", "My email and an exact log match"),
            },
            {
                "date": "2025-09-07", "label": ("2025-09-07 - 2025-09-09", "2025-09-07 - 2025-09-09"),
                "title": ("Документы переданы в переписку DJI", "Police paperwork joins the DJI correspondence"),
                "text": ("7 сентября я отправил в переписку три фотографии документов. У части адресатов были ошибки доставки. 9 сентября DJI предложило полиции связаться с поддержкой. Возврат дрона или его новое местонахождение этот ответ не подтверждает.", "On September 7 I sent three photos of documents in the correspondence. Some recipients generated delivery failures. On September 9 DJI asked the police to contact support. That reply does not confirm recovery or a new location for the drone."),
                "sources": [], "kind": ("Переписка и уведомления доставки", "Correspondence and delivery notices"),
            },
        ],
        "questions": [
            (("Запись 2025-08-21: файл ещё ожидается", "2025-08-21 recording: file still pending"), ("Открытый пост DVACHERS Travel №4793 датирован 2025-08-21 22:26:27 WITA. В превью есть аудиовложение. Сам файл ещё не получен для проверки и транскрибации. Текст описания разговора выше взят из моего сообщения, записанного тогда.", "Public DVACHERS Travel post 4793 is dated 2025-08-21 at 22:26:27 WITA. Its preview shows an audio attachment. The actual file has not yet been obtained for verification and transcription. The account above comes from my message written at the time.")),
            (("Документы и номера", "Documents and identifiers"), ("STPL/795/VIII/2025/Polsek Kuta Utara - номер обращения в полицию. Это отдельный эпизод после Палембанга. Тикеты DJI 9023665, 9306814 и 9347077 помогают найти переписку в архиве. При добавлении проверенной расшифровки здесь появятся временные метки и ссылка на оригинал.", "STPL/795/VIII/2025/Polsek Kuta Utara is a police complaint reference for a separate incident after Palembang. DJI support tickets 9023665, 9306814 and 9347077 locate the correspondence in my archive. A verified transcript will include timestamps and a link to the original.")),
        ],
    },
]
