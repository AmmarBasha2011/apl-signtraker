Last updated: 2026-12-17

# مكتبة signtraker للغة APL

مكتبة signtraker للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `signtraker`.

## التثبيت

```
عمار مكتبة تحميل signtraker
```

أو من داخل مشروعك:

```apl
استورد signtraker
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `signtraker`، فلازم تكون متسطبة:

```
pip install signtraker
```

## الكلمات اللي بتضيفها

**97 عنصراً عربياً** (الدوال: 69، الثوابت: 28).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيجنتراكير_أساس_كلينت_أساس_كلينت` | `signtraker.base_client.BaseClient` | دالة |
| `سيجنتراكير_أساس_كلينت_أساس_كلينت_احذف` | `signtraker.base_client.BaseClient.delete` | دالة |
| `سيجنتراكير_أساس_كلينت_أساس_كلينت_باتش` | `signtraker.base_client.BaseClient.patch` | دالة |
| `سيجنتراكير_أساس_كلينت_أساس_كلينت_بوت` | `signtraker.base_client.BaseClient.put` | دالة |
| `سيجنتراكير_أساس_كلينت_أساس_كلينت_بوست` | `signtraker.base_client.BaseClient.post` | دالة |
| `سيجنتراكير_أساس_كلينت_أساس_كلينت_جلب` | `signtraker.base_client.BaseClient.get` | دالة |
| `سيجنتراكير_اجينتس_اجينتس_كلينت` | `signtraker.agents.AgentsClient` | دالة |
| `سيجنتراكير_اجينتس_اجينتس_كلينت_إنشاء_اجينت` | `signtraker.agents.AgentsClient.create_agent` | دالة |
| `سيجنتراكير_اجينتس_اجينتس_كلينت_جلب_اجينت` | `signtraker.agents.AgentsClient.get_agent` | دالة |
| `سيجنتراكير_اجينتس_اجينتس_كلينت_حدّث_اجينت` | `signtraker.agents.AgentsClient.update_agent` | دالة |
| `سيجنتراكير_اجينتس_اجينتس_كلينت_عطّل_اجينت` | `signtraker.agents.AgentsClient.deactivate_agent` | دالة |
| `سيجنتراكير_اجينتس_اجينتس_كلينت_فعّل_اجينت` | `signtraker.agents.AgentsClient.activate_agent` | دالة |
| `سيجنتراكير_اجينتس_اجينتس_كلينت_قائمة_اجينتس` | `signtraker.agents.AgentsClient.list_agents` | دالة |
| `سيجنتراكير_تشانج_ورديرس_تشانج_ورديرس_كلينت` | `signtraker.change_orders.ChangeOrdersClient` | دالة |
| `سيجنتراكير_تشانج_ورديرس_تشانج_ورديرس_كلينت_إنشاء_تشانج_وردير` | `signtraker.change_orders.ChangeOrdersClient.create_change_order` | دالة |
| `سيجنتراكير_تشانج_ورديرس_تشانج_ورديرس_كلينت_جلب_تشانج_وردير` | `signtraker.change_orders.ChangeOrdersClient.get_change_order` | دالة |
| `سيجنتراكير_تشانج_ورديرس_تشانج_ورديرس_كلينت_قائمة_تشانج_ورديرس` | `signtraker.change_orders.ChangeOrdersClient.list_change_orders` | دالة |
| `سيجنتراكير_سيرفيسيس_سيرفيسيس_كلينت` | `signtraker.services.ServicesClient` | دالة |
| `سيجنتراكير_سيرفيسيس_سيرفيسيس_كلينت_إنشاء_سيرفيك` | `signtraker.services.ServicesClient.create_service` | دالة |
| `سيجنتراكير_سيرفيسيس_سيرفيسيس_كلينت_جلب_سيرفيك` | `signtraker.services.ServicesClient.get_service` | دالة |
| `سيجنتراكير_سيرفيسيس_سيرفيسيس_كلينت_قائمة_سيرفيسيس` | `signtraker.services.ServicesClient.list_services` | دالة |
| `سيجنتراكير_كريديتس_كريديتس_كلينت` | `signtraker.credits.CreditsClient` | دالة |
| `سيجنتراكير_كريديتس_كريديتس_كلينت_إنشاء_اوارد` | `signtraker.credits.CreditsClient.create_award` | دالة |
| `سيجنتراكير_كريديتس_كريديتس_كلينت_قائمة_اواردس` | `signtraker.credits.CreditsClient.list_awards` | دالة |
| `سيجنتراكير_كلينت_سيجن_تراكير_كلينت` | `signtraker.client.SignTrakerClient` | دالة |
| `سيجنتراكير_موديلس_إنشاء_وردير_ريكويست` | `signtraker.models.CreateOrderRequest` | دالة |
| `سيجنتراكير_موديلس_إنشاء_وردير_نتيجة` | `signtraker.models.CreateOrderResult` | دالة |
| `سيجنتراكير_موديلس_اجينت` | `signtraker.models.Agent` | دالة |
| `سيجنتراكير_موديلس_اجينت_ادريس` | `signtraker.models.AgentAddress` | دالة |
| `سيجنتراكير_موديلس_اوارد` | `signtraker.models.Award` | دالة |
| `سيجنتراكير_موديلس_تشانج_وردير` | `signtraker.models.ChangeOrder` | دالة |
| `سيجنتراكير_موديلس_تشانج_وردير_إنشاء_ريكويست` | `signtraker.models.ChangeOrderCreateRequest` | دالة |
| `سيجنتراكير_موديلس_جوب_سيت` | `signtraker.models.JobSite` | دالة |
| `سيجنتراكير_موديلس_ريكويست_ريموفال_ريكويست` | `signtraker.models.RequestRemovalRequest` | دالة |
| `سيجنتراكير_موديلس_ريكويست_ريموفال_نتيجة` | `signtraker.models.RequestRemovalResult` | دالة |
| `سيجنتراكير_موديلس_ساليس_وردير_ريف` | `signtraker.models.SalesOrderRef` | دالة |
| `سيجنتراكير_موديلس_سيجن_تراكير_موديل` | `signtraker.models.SignTrakerModel` | دالة |
| `سيجنتراكير_موديلس_سيجناج_وردير` | `signtraker.models.SignageOrder` | دالة |
| `سيجنتراكير_موديلس_سيرفيك_وردير` | `signtraker.models.ServiceOrder` | دالة |
| `سيجنتراكير_موديلس_سيرفيك_وردير_إنشاء_ريكويست` | `signtraker.models.ServiceOrderCreateRequest` | دالة |
| `سيجنتراكير_موديلس_ماناجير_بيانات` | `signtraker.models.ManagerData` | دالة |
| `سيجنتراكير_موديلس_ناميد_ريف` | `signtraker.models.NamedRef` | دالة |
| `سيجنتراكير_موديلس_وردير_بريسيت` | `signtraker.models.OrderPreset` | دالة |
| `سيجنتراكير_موديلس_وفيك` | `signtraker.models.Office` | دالة |
| `سيجنتراكير_موديلس_ينتيربريس` | `signtraker.models.Enterprise` | دالة |
| `سيجنتراكير_وردير_بريسيتس_وردير_بريسيتس_كلينت` | `signtraker.order_presets.OrderPresetsClient` | دالة |
| `سيجنتراكير_وردير_بريسيتس_وردير_بريسيتس_كلينت_قائمة_وردير_بريسيتس` | `signtraker.order_presets.OrderPresetsClient.list_order_presets` | دالة |
| `سيجنتراكير_ورديرس_ورديرس_كلينت` | `signtraker.orders.OrdersClient` | دالة |
| `سيجنتراكير_ورديرس_ورديرس_كلينت_إنشاء_وردير` | `signtraker.orders.OrdersClient.create_order` | دالة |
| `سيجنتراكير_ورديرس_ورديرس_كلينت_جلب_وردير` | `signtraker.orders.OrdersClient.get_order` | دالة |
| `سيجنتراكير_ورديرس_ورديرس_كلينت_ريكويست_ريموفال` | `signtraker.orders.OrdersClient.request_removal` | دالة |
| `سيجنتراكير_ورديرس_ورديرس_كلينت_قائمة_ورديرس` | `signtraker.orders.OrdersClient.list_orders` | دالة |
| `سيجنتراكير_وفيسيس_وفيسيس_كلينت` | `signtraker.offices.OfficesClient` | دالة |
| `سيجنتراكير_وفيسيس_وفيسيس_كلينت_قائمة_وفيسيس` | `signtraker.offices.OfficesClient.list_offices` | دالة |
| `سيجنتراكير_يكسيبتيونس_اوثينتيكاتيون_خطأ` | `signtraker.exceptions.AuthenticationError` | دالة |
| `سيجنتراكير_يكسيبتيونس_سيجن_تراكير_إعداد_خطأ` | `signtraker.exceptions.SignTrakerConfigError` | دالة |
| `سيجنتراكير_يكسيبتيونس_سيجن_تراكير_خطأ` | `signtraker.exceptions.SignTrakerError` | دالة |
| `سيجنتراكير_يكسيبتيونس_سيرفير_خطأ` | `signtraker.exceptions.ServerError` | دالة |
| `سيجنتراكير_يكسيبتيونس_فاليداتيون_خطأ` | `signtraker.exceptions.ValidationError` | دالة |
| `سيجنتراكير_يكسيبتيونس_معدل_حد_خطأ` | `signtraker.exceptions.RateLimitError` | دالة |
| `سيجنتراكير_يكسيبتيونس_نوت_فاوند_خطأ` | `signtraker.exceptions.NotFoundError` | دالة |
| `سيجنتراكير_يكسيبتيونس_نيتورك_خطأ` | `signtraker.exceptions.NetworkError` | دالة |
| `سيجنتراكير_ينتيربريسيس_ينتيربريسيس_كلينت` | `signtraker.enterprises.EnterprisesClient` | دالة |
| `سيجنتراكير_ينتيربريسيس_ينتيربريسيس_كلينت_قائمة_ينتيربريسيس` | `signtraker.enterprises.EnterprisesClient.list_enterprises` | دالة |
| `سيجنتراكير_ينومس_اوارد_ريستريكتيون` | `signtraker.enums.AwardRestriction` | دالة |
| `سيجنتراكير_ينومس_بيمينت_نمط` | `signtraker.enums.PaymentMode` | دالة |
| `سيجنتراكير_ينومس_ديسكاونت_ليفيل` | `signtraker.enums.DiscountLevel` | دالة |
| `سيجنتراكير_ينومس_رتّب_ديريكتيون` | `signtraker.enums.SortDirection` | دالة |
| `سيجنتراكير_ينومس_كاونتري_كود` | `signtraker.enums.CountryCode` | دالة |
| `سيجنتراكير_أساس_كلينت_ENV_API_KEY` | `signtraker.base_client.ENV_API_KEY` | ثابت |
| `سيجنتراكير_أساس_كلينت_ENV_API_KEY_ALT` | `signtraker.base_client.ENV_API_KEY_ALT` | ثابت |
| `سيجنتراكير_أساس_كلينت_ENV_BASE_URL` | `signtraker.base_client.ENV_BASE_URL` | ثابت |
| `سيجنتراكير_أساس_كلينت_ENV_BASE_URL_ALT` | `signtraker.base_client.ENV_BASE_URL_ALT` | ثابت |
| `سيجنتراكير_أساس_كلينت_ENV_MAX_ريتريس` | `signtraker.base_client.ENV_MAX_RETRIES` | ثابت |
| `سيجنتراكير_أساس_كلينت_ENV_RETRY_باكوف_ثوانٍ` | `signtraker.base_client.ENV_RETRY_BACKOFF_SECONDS` | ثابت |
| `سيجنتراكير_أساس_كلينت_ENV_سوبدومين` | `signtraker.base_client.ENV_SUBDOMAIN` | ثابت |
| `سيجنتراكير_أساس_كلينت_ENV_سوبدومين_ALT` | `signtraker.base_client.ENV_SUBDOMAIN_ALT` | ثابت |
| `سيجنتراكير_أساس_كلينت_ENV_مهلة_ثوانٍ` | `signtraker.base_client.ENV_TIMEOUT_SECONDS` | ثابت |
| `سيجنتراكير_أساس_كلينت_افتراضي_MAX_ريتريس` | `signtraker.base_client.DEFAULT_MAX_RETRIES` | ثابت |
| `سيجنتراكير_أساس_كلينت_افتراضي_RETRY_باكوف_ثوانٍ` | `signtraker.base_client.DEFAULT_RETRY_BACKOFF_SECONDS` | ثابت |
| `سيجنتراكير_أساس_كلينت_افتراضي_دومين` | `signtraker.base_client.DEFAULT_DOMAIN` | ثابت |
| `سيجنتراكير_أساس_كلينت_افتراضي_مهلة_ثوانٍ` | `signtraker.base_client.DEFAULT_TIMEOUT_SECONDS` | ثابت |
| `سيجنتراكير_ينومس_اوارد_ريستريكتيون_برينتينج` | `signtraker.enums.AwardRestriction.PRINTING` | ثابت |
| `سيجنتراكير_ينومس_بيمينت_نمط_ACH` | `signtraker.enums.PaymentMode.ACH` | ثابت |
| `سيجنتراكير_ينومس_بيمينت_نمط_TERMS` | `signtraker.enums.PaymentMode.TERMS` | ثابت |
| `سيجنتراكير_ينومس_بيمينت_نمط_بريبي` | `signtraker.enums.PaymentMode.PREPAY` | ثابت |
| `سيجنتراكير_ينومس_بيمينت_نمط_ترانسفير` | `signtraker.enums.PaymentMode.TRANSFER` | ثابت |
| `سيجنتراكير_ينومس_بيمينت_نمط_مونثلي_CC` | `signtraker.enums.PaymentMode.MONTHLY_CC` | ثابت |
| `سيجنتراكير_ينومس_ديسكاونت_ليفيل_GOLD` | `signtraker.enums.DiscountLevel.GOLD` | ثابت |
| `سيجنتراكير_ينومس_ديسكاونت_ليفيل_برونز` | `signtraker.enums.DiscountLevel.BRONZE` | ثابت |
| `سيجنتراكير_ينومس_ديسكاونت_ليفيل_ستاندارد` | `signtraker.enums.DiscountLevel.STANDARD` | ثابت |
| `سيجنتراكير_ينومس_ديسكاونت_ليفيل_سيلفير` | `signtraker.enums.DiscountLevel.SILVER` | ثابت |
| `سيجنتراكير_ينومس_رتّب_ديريكتيون_ASC` | `signtraker.enums.SortDirection.ASC` | ثابت |
| `سيجنتراكير_ينومس_رتّب_ديريكتيون_DESC` | `signtraker.enums.SortDirection.DESC` | ثابت |
| `سيجنتراكير_ينومس_كاونتري_كود_AU` | `signtraker.enums.CountryCode.AU` | ثابت |
| `سيجنتراكير_ينومس_كاونتري_كود_CA` | `signtraker.enums.CountryCode.CA` | ثابت |
| `سيجنتراكير_ينومس_كاونتري_كود_US` | `signtraker.enums.CountryCode.US` | ثابت |
