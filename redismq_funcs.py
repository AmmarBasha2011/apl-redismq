"""مولّد تلقائياً — مكتبة redismq لـ APL.

مكتبة redismq للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية redismq، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REDISMQ_FUNCS = {
    "ريديسمق_برودوسير_برودوسير": "redismq.producer.Producer",
    "ريديسمق_برودوسير_برودوسير_أضف_كونفيرميد_ميساج": "redismq.producer.Producer.addConfirmedMessage",
    "ريديسمق_برودوسير_برودوسير_أضف_ونكونفيرميد_ميساج": "redismq.producer.Producer.addUnconfirmedMessage",
    "ريديسمق_برودوسير_برودوسير_جلب_هاندلير": "redismq.producer.Producer.get_handler",
    "ريديسمق_برودوسير_برودوسير_ديستروي": "redismq.producer.Producer.destroy",
    "ريديسمق_برودوسير_كلينت": "redismq.producer.Client",
    "ريديسمق_ديبوجينج_إنشاء_سجل_هاندلير": "redismq.debugging.create_log_handler",
    "ريديسمق_ديبوجينج_تسجيل": "redismq.debugging.Logging",
    "ريديسمق_ديبوجينج_تسجيل_ميتاكلاس": "redismq.debugging.LoggingMetaclass",
    "ريديسمق_ديبوجينج_ديبوجينج": "redismq.debugging.debugging",
    "ريديسمق_كلينت_كلينت": "redismq.client.Client",
    "ريديسمق_كلينت_كلينت_أغلق": "redismq.client.Client.close",
    "ريديسمق_كلينت_كلينت_برودوسير": "redismq.client.Client.producer",
    "ريديسمق_كلينت_كلينت_ديسبوس_برودوسير": "redismq.client.Client.dispose_producer",
    "ريديسمق_كلينت_كلينت_كونسومير": "redismq.client.Client.consumer",
    "ريديسمق_كلينت_كلينت_كونيكت": "redismq.client.Client.connect",
    "ريديسمق_كونسومير_بيلود": "redismq.consumer.Payload",
    "ريديسمق_كونسومير_بيلود_اك": "redismq.consumer.Payload.ack",
    "ريديسمق_كونسومير_كلينت": "redismq.consumer.Client",
    "ريديسمق_كونسومير_كونسومير": "redismq.consumer.Consumer",
    "ريديسمق_كونسومير_كونسومير_اقرأ": "redismq.consumer.Consumer.read",
    "ريديسمق_كونسومير_كونسومير_جلب_ميساج": "redismq.consumer.Consumer.get_message",
}

REDISMQ_CONSTS = {
    "ريديسمق_برودوسير_TYPE_تشيكينج": "redismq.producer.TYPE_CHECKING",
    "ريديسمق_برودوسير_ماكسلين": "redismq.producer.MAXLEN",
    "ريديسمق_برودوسير_مهلة": "redismq.producer.TIMEOUT",
    "ريديسمق_كلينت_ماكسلين": "redismq.client.MAXLEN",
    "ريديسمق_كلينت_مهلة": "redismq.client.TIMEOUT",
    "ريديسمق_كونسومير_TYPE_تشيكينج": "redismq.consumer.TYPE_CHECKING",
}

IMPORT_MODULES = ['redismq', 'redismq.client', 'redismq.consumer', 'redismq.debugging', 'redismq.producer']
IMPORT_CHECK = r"(?<![\w.])(?:redismq)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REDISMQ_HELP = [
    "# redismq - مكتبة redismq للغة APL",
]

_REDISMQ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _redismq_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REDISMQ_CONSTS:
        return REDISMQ_CONSTS[word]
    if word in REDISMQ_FUNCS:
        return REDISMQ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REDISMQ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REDISMQ_TOKEN.sub(_redismq_replace, text)
