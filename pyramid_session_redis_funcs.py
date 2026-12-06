"""مولّد تلقائياً — مكتبة pyramid_session_redis لـ APL.

مكتبة pyramid_session_redis للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyramid_session_redis، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYRAMID_SESSION_REDIS_FUNCS = {
    "بيراميد_سيسيون_ريديس_تشيك_ريسبونس_الو_كوكيس": "pyramid_session_redis.check_response_allow_cookies",
    "بيراميد_سيسيون_ريديس_ريديس_سيسيون_فاكتوري": "pyramid_session_redis.RedisSessionFactory",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون": "pyramid_session_redis.session.RedisSession",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_إلى_ريديس": "pyramid_session_redis.session.RedisSession.to_redis",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_ادجوست_سيسيون_مهلة": "pyramid_session_redis.session.RedisSession.adjust_session_timeout",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_ادجوست_سيسيون_ينتهي": "pyramid_session_redis.session.RedisSession.adjust_session_expires",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_ادجوست_كوكي_أقصى_اج": "pyramid_session_redis.session.RedisSession.adjust_cookie_max_age",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_ادجوست_كوكي_ينتهي": "pyramid_session_redis.session.RedisSession.adjust_cookie_expires",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_ادجوست_مهلة_فور_سيسيون": "pyramid_session_redis.session.RedisSession.adjust_timeout_for_session",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_ادجوست_ينتهي_فور_سيسيون": "pyramid_session_redis.session.RedisSession.adjust_expires_for_session",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_اسحب": "pyramid_session_redis.session.RedisSession.pop",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_اسحب_عنصراً": "pyramid_session_redis.session.RedisSession.popitem",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_اسحب_فلاش": "pyramid_session_redis.session.RedisSession.pop_flash",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_اطّلع_فلاش": "pyramid_session_redis.session.RedisSession.peek_flash",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_امسح": "pyramid_session_redis.session.RedisSession.clear",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_بليس_ريكوكي": "pyramid_session_redis.session.RedisSession.please_recookie",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_تشانجيد": "pyramid_session_redis.session.RedisSession.changed",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_تيميستامب": "pyramid_session_redis.session.RedisSession.timestamp",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_جديد_بيلود": "pyramid_session_redis.session.RedisSession.new_payload",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_جديد_سيسيون": "pyramid_session_redis.session.RedisSession.new_session",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_جديد_كسرف_توكين": "pyramid_session_redis.session.RedisSession.new_csrf_token",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_جلب": "pyramid_session_redis.session.RedisSession.get",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_جلب_كسرف_توكين": "pyramid_session_redis.session.RedisSession.get_csrf_token",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_حدّث": "pyramid_session_redis.session.RedisSession.update",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_دو_بيرسيست": "pyramid_session_redis.session.RedisSession.do_persist",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_دو_ريفريش": "pyramid_session_redis.session.RedisSession.do_refresh",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_ديسيرياليز": "pyramid_session_redis.session.RedisSession.deserialize",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_ديكود_سيسيون_بيلود": "pyramid_session_redis.session.RedisSession.decode_session_payload",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_سيرياليز": "pyramid_session_redis.session.RedisSession.serialize",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_ضبط_افتراضي": "pyramid_session_redis.session.RedisSession.setdefault",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_عناصر": "pyramid_session_redis.session.RedisSession.items",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_فروم_ريديس": "pyramid_session_redis.session.RedisSession.from_redis",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_فلاش": "pyramid_session_redis.session.RedisSession.flash",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_قيم": "pyramid_session_redis.session.RedisSession.values",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_مفاتيح": "pyramid_session_redis.session.RedisSession.keys",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_يتيرفالويس": "pyramid_session_redis.session.RedisSession.itervalues",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_يتيركيس": "pyramid_session_redis.session.RedisSession.iterkeys",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_يتيريتيمس": "pyramid_session_redis.session.RedisSession.iteritems",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_يملك_مفتاح": "pyramid_session_redis.session.RedisSession.has_key",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_ينسور_يد": "pyramid_session_redis.session.RedisSession.ensure_id",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_ينفاليدات": "pyramid_session_redis.session.RedisSession.invalidate",
    "بيراميد_سيسيون_ريديس_سيسيون_ريديس_سيسيون_ينكود_سيسيون_بيلود": "pyramid_session_redis.session.RedisSession.encode_session_payload",
    "بيراميد_سيسيون_ريديس_سيسيون_فاكتوري_فروم_سيتينجس": "pyramid_session_redis.session_factory_from_settings",
    "بيراميد_سيسيون_ريديس_سيسيون_هاشيد_قيمة": "pyramid_session_redis.session.hashed_value",
    "بيراميد_سيسيون_ريديس_كونيكتيون_جلب_افتراضي_كونيكتيون": "pyramid_session_redis.connection.get_default_connection",
    "بيراميد_سيسيون_ريديس_وتيل_إلى_بيناري": "pyramid_session_redis.util.to_binary",
    "بيراميد_سيسيون_ريديس_وتيل_إنشاء_فريد_سيسيون_يد": "pyramid_session_redis.util.create_unique_session_id",
    "بيراميد_سيسيون_ريديس_وتيل_بريفيكسيد_يد": "pyramid_session_redis.util.prefixed_id",
    "بيراميد_سيسيون_ريديس_وتيل_بيرسيست": "pyramid_session_redis.util.persist",
    "بيراميد_سيسيون_ريديس_وتيل_ديكود_سيسيون_بيلود": "pyramid_session_redis.util.decode_session_payload",
    "بيراميد_سيسيون_ريديس_وتيل_ريفريش": "pyramid_session_redis.util.refresh",
    "بيراميد_سيسيون_ريديس_وتيل_ريكوكي": "pyramid_session_redis.util.recookie",
    "بيراميد_سيسيون_ريديس_وتيل_سيجنيد_سيرياليزير_ينتيرفاك": "pyramid_session_redis.util.SignedSerializerInterface",
    "بيراميد_سيسيون_ريديس_وتيل_سيجنيد_سيرياليزير_ينتيرفاك_دومبس": "pyramid_session_redis.util.SignedSerializerInterface.dumps",
    "بيراميد_سيسيون_ريديس_وتيل_سيجنيد_سيرياليزير_ينتيرفاك_لودس": "pyramid_session_redis.util.SignedSerializerInterface.loads",
    "بيراميد_سيسيون_ريديس_وتيل_سيسيون_بيلود": "pyramid_session_redis.util.SessionPayload",
    "بيراميد_سيسيون_ريديس_وتيل_صحيح_وقت": "pyramid_session_redis.util.int_time",
    "بيراميد_سيسيون_ريديس_وتيل_كسول_إنشاء_سيسيون": "pyramid_session_redis.util.LazyCreateSession",
    "بيراميد_سيسيون_ريديس_وتيل_نوت_سبيسيفيد": "pyramid_session_redis.util.NotSpecified",
    "بيراميد_سيسيون_ريديس_وتيل_هل_ينتيجير": "pyramid_session_redis.util.is_integer",
    "بيراميد_سيسيون_ريديس_وتيل_وارن_فوتور": "pyramid_session_redis.util.warn_future",
    "بيراميد_سيسيون_ريديس_وتيل_يمبتي_سيسيون_بيلود": "pyramid_session_redis.util.empty_session_payload",
    "بيراميد_سيسيون_ريديس_وتيل_ينكود_سيسيون_بيلود": "pyramid_session_redis.util.encode_session_payload",
    "بيراميد_سيسيون_ريديس_يكسيبتيونس_راو_ديسيرياليزاتيون_خطأ": "pyramid_session_redis.exceptions.RawDeserializationError",
    "بيراميد_سيسيون_ريديس_يكسيبتيونس_سيسيون_كونفليكت": "pyramid_session_redis.exceptions.SessionConflict",
    "بيراميد_سيسيون_ريديس_يكسيبتيونس_ينفاليد_سيسيون": "pyramid_session_redis.exceptions.InvalidSession",
    "بيراميد_سيسيون_ريديس_يكسيبتيونس_ينفاليد_سيسيون_بيلود_ليجاسي": "pyramid_session_redis.exceptions.InvalidSession_PayloadLegacy",
    "بيراميد_سيسيون_ريديس_يكسيبتيونس_ينفاليد_سيسيون_بيلود_مهلة": "pyramid_session_redis.exceptions.InvalidSession_PayloadTimeout",
    "بيراميد_سيسيون_ريديس_يكسيبتيونس_ينفاليد_سيسيون_ديسيرياليزاتيون_خطأ": "pyramid_session_redis.exceptions.InvalidSession_DeserializationError",
    "بيراميد_سيسيون_ريديس_يكسيبتيونس_ينفاليد_سيسيون_لازيكريت": "pyramid_session_redis.exceptions.InvalidSession_Lazycreate",
    "بيراميد_سيسيون_ريديس_يكسيبتيونس_ينفاليد_سيسيون_نو_سيسيون_كوكي": "pyramid_session_redis.exceptions.InvalidSession_NoSessionCookie",
    "بيراميد_سيسيون_ريديس_يكسيبتيونس_ينفاليد_سيسيون_نوت_ين_باكيند": "pyramid_session_redis.exceptions.InvalidSession_NotInBackend",
    "بيراميد_سيسيون_ريديس_يكسيبتيونس_ينفاليد_سيسيون_يد_ديسيرياليزاتيون": "pyramid_session_redis.exceptions.InvalidSessionId_Deserialization",
    "بيراميد_سيسيون_ريديس_يكسيبتيونس_ينفاليد_سيسيون_يد_سيرياليزاتيون": "pyramid_session_redis.exceptions.InvalidSessionId_Serialization",
    "بيراميد_سيسيون_ريديس_ينكلوديم": "pyramid_session_redis.includeme",
}

PYRAMID_SESSION_REDIS_CONSTS = {
    "بيراميد_سيسيون_ريديس_TYPE_تشيكينج": "pyramid_session_redis.TYPE_CHECKING",
    "بيراميد_سيسيون_ريديس_سيسيون_TYPE_تشيكينج": "pyramid_session_redis.session.TYPE_CHECKING",
    "بيراميد_سيسيون_ريديس_سيسيون_سيسيون_API_فيرسيون": "pyramid_session_redis.session.SESSION_API_VERSION",
    "بيراميد_سيسيون_ريديس_كونيكتيون_TYPE_تشيكينج": "pyramid_session_redis.connection.TYPE_CHECKING",
    "بيراميد_سيسيون_ريديس_وتيل_TYPE_تشيكينج": "pyramid_session_redis.util.TYPE_CHECKING",
    "بيراميد_سيسيون_ريديس_وتيل_سيسيون_API_فيرسيون": "pyramid_session_redis.util.SESSION_API_VERSION",
    "بيراميد_سيسيون_ريديس_ينفاليدات_EMPTY_سيسيون": "pyramid_session_redis.INVALIDATE_EMPTY_SESSION",
}

IMPORT_MODULES = ['pyramid_session_redis', 'pyramid_session_redis.connection', 'pyramid_session_redis.exceptions', 'pyramid_session_redis.session', 'pyramid_session_redis.util']
IMPORT_CHECK = r"(?<![\w.])(?:pyramid_session_redis)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYRAMID_SESSION_REDIS_HELP = [
    "# pyramid_session_redis - مكتبة pyramid_session_redis للغة APL",
]

_PYRAMID_SESSION_REDIS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyramid_session_redis_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYRAMID_SESSION_REDIS_CONSTS:
        return PYRAMID_SESSION_REDIS_CONSTS[word]
    if word in PYRAMID_SESSION_REDIS_FUNCS:
        return PYRAMID_SESSION_REDIS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYRAMID_SESSION_REDIS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYRAMID_SESSION_REDIS_TOKEN.sub(_pyramid_session_redis_replace, text)
