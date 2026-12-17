"""مولّد تلقائياً — مكتبة signtraker لـ APL.

مكتبة signtraker للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية signtraker، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIGNTRAKER_FUNCS = {
    "سيجنتراكير_أساس_كلينت_أساس_كلينت": "signtraker.base_client.BaseClient",
    "سيجنتراكير_أساس_كلينت_أساس_كلينت_احذف": "signtraker.base_client.BaseClient.delete",
    "سيجنتراكير_أساس_كلينت_أساس_كلينت_باتش": "signtraker.base_client.BaseClient.patch",
    "سيجنتراكير_أساس_كلينت_أساس_كلينت_بوت": "signtraker.base_client.BaseClient.put",
    "سيجنتراكير_أساس_كلينت_أساس_كلينت_بوست": "signtraker.base_client.BaseClient.post",
    "سيجنتراكير_أساس_كلينت_أساس_كلينت_جلب": "signtraker.base_client.BaseClient.get",
    "سيجنتراكير_اجينتس_اجينتس_كلينت": "signtraker.agents.AgentsClient",
    "سيجنتراكير_اجينتس_اجينتس_كلينت_إنشاء_اجينت": "signtraker.agents.AgentsClient.create_agent",
    "سيجنتراكير_اجينتس_اجينتس_كلينت_جلب_اجينت": "signtraker.agents.AgentsClient.get_agent",
    "سيجنتراكير_اجينتس_اجينتس_كلينت_حدّث_اجينت": "signtraker.agents.AgentsClient.update_agent",
    "سيجنتراكير_اجينتس_اجينتس_كلينت_عطّل_اجينت": "signtraker.agents.AgentsClient.deactivate_agent",
    "سيجنتراكير_اجينتس_اجينتس_كلينت_فعّل_اجينت": "signtraker.agents.AgentsClient.activate_agent",
    "سيجنتراكير_اجينتس_اجينتس_كلينت_قائمة_اجينتس": "signtraker.agents.AgentsClient.list_agents",
    "سيجنتراكير_تشانج_ورديرس_تشانج_ورديرس_كلينت": "signtraker.change_orders.ChangeOrdersClient",
    "سيجنتراكير_تشانج_ورديرس_تشانج_ورديرس_كلينت_إنشاء_تشانج_وردير": "signtraker.change_orders.ChangeOrdersClient.create_change_order",
    "سيجنتراكير_تشانج_ورديرس_تشانج_ورديرس_كلينت_جلب_تشانج_وردير": "signtraker.change_orders.ChangeOrdersClient.get_change_order",
    "سيجنتراكير_تشانج_ورديرس_تشانج_ورديرس_كلينت_قائمة_تشانج_ورديرس": "signtraker.change_orders.ChangeOrdersClient.list_change_orders",
    "سيجنتراكير_سيرفيسيس_سيرفيسيس_كلينت": "signtraker.services.ServicesClient",
    "سيجنتراكير_سيرفيسيس_سيرفيسيس_كلينت_إنشاء_سيرفيك": "signtraker.services.ServicesClient.create_service",
    "سيجنتراكير_سيرفيسيس_سيرفيسيس_كلينت_جلب_سيرفيك": "signtraker.services.ServicesClient.get_service",
    "سيجنتراكير_سيرفيسيس_سيرفيسيس_كلينت_قائمة_سيرفيسيس": "signtraker.services.ServicesClient.list_services",
    "سيجنتراكير_كريديتس_كريديتس_كلينت": "signtraker.credits.CreditsClient",
    "سيجنتراكير_كريديتس_كريديتس_كلينت_إنشاء_اوارد": "signtraker.credits.CreditsClient.create_award",
    "سيجنتراكير_كريديتس_كريديتس_كلينت_قائمة_اواردس": "signtraker.credits.CreditsClient.list_awards",
    "سيجنتراكير_كلينت_سيجن_تراكير_كلينت": "signtraker.client.SignTrakerClient",
    "سيجنتراكير_موديلس_إنشاء_وردير_ريكويست": "signtraker.models.CreateOrderRequest",
    "سيجنتراكير_موديلس_إنشاء_وردير_نتيجة": "signtraker.models.CreateOrderResult",
    "سيجنتراكير_موديلس_اجينت": "signtraker.models.Agent",
    "سيجنتراكير_موديلس_اجينت_ادريس": "signtraker.models.AgentAddress",
    "سيجنتراكير_موديلس_اوارد": "signtraker.models.Award",
    "سيجنتراكير_موديلس_تشانج_وردير": "signtraker.models.ChangeOrder",
    "سيجنتراكير_موديلس_تشانج_وردير_إنشاء_ريكويست": "signtraker.models.ChangeOrderCreateRequest",
    "سيجنتراكير_موديلس_جوب_سيت": "signtraker.models.JobSite",
    "سيجنتراكير_موديلس_ريكويست_ريموفال_ريكويست": "signtraker.models.RequestRemovalRequest",
    "سيجنتراكير_موديلس_ريكويست_ريموفال_نتيجة": "signtraker.models.RequestRemovalResult",
    "سيجنتراكير_موديلس_ساليس_وردير_ريف": "signtraker.models.SalesOrderRef",
    "سيجنتراكير_موديلس_سيجن_تراكير_موديل": "signtraker.models.SignTrakerModel",
    "سيجنتراكير_موديلس_سيجناج_وردير": "signtraker.models.SignageOrder",
    "سيجنتراكير_موديلس_سيرفيك_وردير": "signtraker.models.ServiceOrder",
    "سيجنتراكير_موديلس_سيرفيك_وردير_إنشاء_ريكويست": "signtraker.models.ServiceOrderCreateRequest",
    "سيجنتراكير_موديلس_ماناجير_بيانات": "signtraker.models.ManagerData",
    "سيجنتراكير_موديلس_ناميد_ريف": "signtraker.models.NamedRef",
    "سيجنتراكير_موديلس_وردير_بريسيت": "signtraker.models.OrderPreset",
    "سيجنتراكير_موديلس_وفيك": "signtraker.models.Office",
    "سيجنتراكير_موديلس_ينتيربريس": "signtraker.models.Enterprise",
    "سيجنتراكير_وردير_بريسيتس_وردير_بريسيتس_كلينت": "signtraker.order_presets.OrderPresetsClient",
    "سيجنتراكير_وردير_بريسيتس_وردير_بريسيتس_كلينت_قائمة_وردير_بريسيتس": "signtraker.order_presets.OrderPresetsClient.list_order_presets",
    "سيجنتراكير_ورديرس_ورديرس_كلينت": "signtraker.orders.OrdersClient",
    "سيجنتراكير_ورديرس_ورديرس_كلينت_إنشاء_وردير": "signtraker.orders.OrdersClient.create_order",
    "سيجنتراكير_ورديرس_ورديرس_كلينت_جلب_وردير": "signtraker.orders.OrdersClient.get_order",
    "سيجنتراكير_ورديرس_ورديرس_كلينت_ريكويست_ريموفال": "signtraker.orders.OrdersClient.request_removal",
    "سيجنتراكير_ورديرس_ورديرس_كلينت_قائمة_ورديرس": "signtraker.orders.OrdersClient.list_orders",
    "سيجنتراكير_وفيسيس_وفيسيس_كلينت": "signtraker.offices.OfficesClient",
    "سيجنتراكير_وفيسيس_وفيسيس_كلينت_قائمة_وفيسيس": "signtraker.offices.OfficesClient.list_offices",
    "سيجنتراكير_يكسيبتيونس_اوثينتيكاتيون_خطأ": "signtraker.exceptions.AuthenticationError",
    "سيجنتراكير_يكسيبتيونس_سيجن_تراكير_إعداد_خطأ": "signtraker.exceptions.SignTrakerConfigError",
    "سيجنتراكير_يكسيبتيونس_سيجن_تراكير_خطأ": "signtraker.exceptions.SignTrakerError",
    "سيجنتراكير_يكسيبتيونس_سيرفير_خطأ": "signtraker.exceptions.ServerError",
    "سيجنتراكير_يكسيبتيونس_فاليداتيون_خطأ": "signtraker.exceptions.ValidationError",
    "سيجنتراكير_يكسيبتيونس_معدل_حد_خطأ": "signtraker.exceptions.RateLimitError",
    "سيجنتراكير_يكسيبتيونس_نوت_فاوند_خطأ": "signtraker.exceptions.NotFoundError",
    "سيجنتراكير_يكسيبتيونس_نيتورك_خطأ": "signtraker.exceptions.NetworkError",
    "سيجنتراكير_ينتيربريسيس_ينتيربريسيس_كلينت": "signtraker.enterprises.EnterprisesClient",
    "سيجنتراكير_ينتيربريسيس_ينتيربريسيس_كلينت_قائمة_ينتيربريسيس": "signtraker.enterprises.EnterprisesClient.list_enterprises",
    "سيجنتراكير_ينومس_اوارد_ريستريكتيون": "signtraker.enums.AwardRestriction",
    "سيجنتراكير_ينومس_بيمينت_نمط": "signtraker.enums.PaymentMode",
    "سيجنتراكير_ينومس_ديسكاونت_ليفيل": "signtraker.enums.DiscountLevel",
    "سيجنتراكير_ينومس_رتّب_ديريكتيون": "signtraker.enums.SortDirection",
    "سيجنتراكير_ينومس_كاونتري_كود": "signtraker.enums.CountryCode",
}

SIGNTRAKER_CONSTS = {
    "سيجنتراكير_أساس_كلينت_ENV_API_KEY": "signtraker.base_client.ENV_API_KEY",
    "سيجنتراكير_أساس_كلينت_ENV_API_KEY_ALT": "signtraker.base_client.ENV_API_KEY_ALT",
    "سيجنتراكير_أساس_كلينت_ENV_BASE_URL": "signtraker.base_client.ENV_BASE_URL",
    "سيجنتراكير_أساس_كلينت_ENV_BASE_URL_ALT": "signtraker.base_client.ENV_BASE_URL_ALT",
    "سيجنتراكير_أساس_كلينت_ENV_MAX_ريتريس": "signtraker.base_client.ENV_MAX_RETRIES",
    "سيجنتراكير_أساس_كلينت_ENV_RETRY_باكوف_ثوانٍ": "signtraker.base_client.ENV_RETRY_BACKOFF_SECONDS",
    "سيجنتراكير_أساس_كلينت_ENV_سوبدومين": "signtraker.base_client.ENV_SUBDOMAIN",
    "سيجنتراكير_أساس_كلينت_ENV_سوبدومين_ALT": "signtraker.base_client.ENV_SUBDOMAIN_ALT",
    "سيجنتراكير_أساس_كلينت_ENV_مهلة_ثوانٍ": "signtraker.base_client.ENV_TIMEOUT_SECONDS",
    "سيجنتراكير_أساس_كلينت_افتراضي_MAX_ريتريس": "signtraker.base_client.DEFAULT_MAX_RETRIES",
    "سيجنتراكير_أساس_كلينت_افتراضي_RETRY_باكوف_ثوانٍ": "signtraker.base_client.DEFAULT_RETRY_BACKOFF_SECONDS",
    "سيجنتراكير_أساس_كلينت_افتراضي_دومين": "signtraker.base_client.DEFAULT_DOMAIN",
    "سيجنتراكير_أساس_كلينت_افتراضي_مهلة_ثوانٍ": "signtraker.base_client.DEFAULT_TIMEOUT_SECONDS",
    "سيجنتراكير_ينومس_اوارد_ريستريكتيون_برينتينج": "signtraker.enums.AwardRestriction.PRINTING",
    "سيجنتراكير_ينومس_بيمينت_نمط_ACH": "signtraker.enums.PaymentMode.ACH",
    "سيجنتراكير_ينومس_بيمينت_نمط_TERMS": "signtraker.enums.PaymentMode.TERMS",
    "سيجنتراكير_ينومس_بيمينت_نمط_بريبي": "signtraker.enums.PaymentMode.PREPAY",
    "سيجنتراكير_ينومس_بيمينت_نمط_ترانسفير": "signtraker.enums.PaymentMode.TRANSFER",
    "سيجنتراكير_ينومس_بيمينت_نمط_مونثلي_CC": "signtraker.enums.PaymentMode.MONTHLY_CC",
    "سيجنتراكير_ينومس_ديسكاونت_ليفيل_GOLD": "signtraker.enums.DiscountLevel.GOLD",
    "سيجنتراكير_ينومس_ديسكاونت_ليفيل_برونز": "signtraker.enums.DiscountLevel.BRONZE",
    "سيجنتراكير_ينومس_ديسكاونت_ليفيل_ستاندارد": "signtraker.enums.DiscountLevel.STANDARD",
    "سيجنتراكير_ينومس_ديسكاونت_ليفيل_سيلفير": "signtraker.enums.DiscountLevel.SILVER",
    "سيجنتراكير_ينومس_رتّب_ديريكتيون_ASC": "signtraker.enums.SortDirection.ASC",
    "سيجنتراكير_ينومس_رتّب_ديريكتيون_DESC": "signtraker.enums.SortDirection.DESC",
    "سيجنتراكير_ينومس_كاونتري_كود_AU": "signtraker.enums.CountryCode.AU",
    "سيجنتراكير_ينومس_كاونتري_كود_CA": "signtraker.enums.CountryCode.CA",
    "سيجنتراكير_ينومس_كاونتري_كود_US": "signtraker.enums.CountryCode.US",
}

IMPORT_MODULES = ['signtraker', 'signtraker.agents', 'signtraker.base_client', 'signtraker.change_orders', 'signtraker.client', 'signtraker.credits', 'signtraker.enterprises', 'signtraker.enums', 'signtraker.exceptions', 'signtraker.models', 'signtraker.offices', 'signtraker.order_presets', 'signtraker.orders', 'signtraker.services']
IMPORT_CHECK = r"(?<![\w.])(?:signtraker)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIGNTRAKER_HELP = [
    "# signtraker - مكتبة signtraker للغة APL",
]

_SIGNTRAKER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _signtraker_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIGNTRAKER_CONSTS:
        return SIGNTRAKER_CONSTS[word]
    if word in SIGNTRAKER_FUNCS:
        return SIGNTRAKER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIGNTRAKER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIGNTRAKER_TOKEN.sub(_signtraker_replace, text)
