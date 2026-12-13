"""مولّد تلقائياً — مكتبة happybase لـ APL.

مكتبة happybase للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية happybase، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HAPPYBASE_FUNCS = {
    "هابيباس_باتش_باتش": "happybase.batch.Batch",
    "هابيباس_باتش_باتش_احذف": "happybase.batch.Batch.delete",
    "هابيباس_باتش_باتش_بوت": "happybase.batch.Batch.put",
    "هابيباس_باتش_باتش_سيند": "happybase.batch.Batch.send",
    "هابيباس_بول_كونيكتيون_بول": "happybase.pool.ConnectionPool",
    "هابيباس_بول_كونيكتيون_بول_كونيكتيون": "happybase.pool.ConnectionPool.connection",
    "هابيباس_بول_نو_كونيكتيونس_افيلابل": "happybase.pool.NoConnectionsAvailable",
    "هابيباس_تابل_تابل": "happybase.table.Table",
    "هابيباس_تابل_تابل_احذف": "happybase.table.Table.delete",
    "هابيباس_تابل_تابل_باتش": "happybase.table.Table.batch",
    "هابيباس_تابل_تابل_بوت": "happybase.table.Table.put",
    "هابيباس_تابل_تابل_رو": "happybase.table.Table.row",
    "هابيباس_تابل_تابل_روس": "happybase.table.Table.rows",
    "هابيباس_تابل_تابل_ريجيونس": "happybase.table.Table.regions",
    "هابيباس_تابل_تابل_سكان": "happybase.table.Table.scan",
    "هابيباس_تابل_تابل_سيلس": "happybase.table.Table.cells",
    "هابيباس_تابل_تابل_فاميليس": "happybase.table.Table.families",
    "هابيباس_تابل_تابل_كاونتير_جلب": "happybase.table.Table.counter_get",
    "هابيباس_تابل_تابل_كاونتير_ديك": "happybase.table.Table.counter_dec",
    "هابيباس_تابل_تابل_كاونتير_ضبط": "happybase.table.Table.counter_set",
    "هابيباس_تابل_تابل_كاونتير_ينك": "happybase.table.Table.counter_inc",
    "هابيباس_تابل_ماك_رو": "happybase.table.make_row",
    "هابيباس_تابل_ماك_ورديريد_رو": "happybase.table.make_ordered_row",
    "هابيباس_كونيكتيون_كونيكتيون": "happybase.connection.Connection",
    "هابيباس_كونيكتيون_كونيكتيون_أغلق": "happybase.connection.Connection.close",
    "هابيباس_كونيكتيون_كونيكتيون_إنشاء_تابل": "happybase.connection.Connection.create_table",
    "هابيباس_كونيكتيون_كونيكتيون_احذف_تابل": "happybase.connection.Connection.delete_table",
    "هابيباس_كونيكتيون_كونيكتيون_افتح": "happybase.connection.Connection.open",
    "هابيباس_كونيكتيون_كونيكتيون_تابل": "happybase.connection.Connection.table",
    "هابيباس_كونيكتيون_كونيكتيون_تابليس": "happybase.connection.Connection.tables",
    "هابيباس_كونيكتيون_كونيكتيون_ديسابل_تابل": "happybase.connection.Connection.disable_table",
    "هابيباس_كونيكتيون_كونيكتيون_كومباكت_تابل": "happybase.connection.Connection.compact_table",
    "هابيباس_كونيكتيون_كونيكتيون_هل_تابل_ينابليد": "happybase.connection.Connection.is_table_enabled",
    "هابيباس_كونيكتيون_كونيكتيون_ينابل_تابل": "happybase.connection.Connection.enable_table",
    "هابيباس_وتيل_بايتات_ينكريمينت": "happybase.util.bytes_increment",
    "هابيباس_وتيل_بيب_8_إلى_كاميل_كاس": "happybase.util.pep8_to_camel_case",
    "هابيباس_وتيل_ثريفت_اترس": "happybase.util.thrift_attrs",
    "هابيباس_وتيل_ثريفت_نوع_إلى_قاموس": "happybase.util.thrift_type_to_dict",
    "هابيباس_وتيل_كاميل_كاس_إلى_بيب_8": "happybase.util.camel_case_to_pep8",
    "هابيباس_وتيل_ينسور_بايتات": "happybase.util.ensure_bytes",
}

HAPPYBASE_CONSTS = {
    "هابيباس_افتراضي_HOST": "happybase.DEFAULT_HOST",
    "هابيباس_افتراضي_PORT": "happybase.DEFAULT_PORT",
    "هابيباس_كونيكتيون_افتراضي_HOST": "happybase.connection.DEFAULT_HOST",
    "هابيباس_كونيكتيون_افتراضي_PORT": "happybase.connection.DEFAULT_PORT",
    "هابيباس_كونيكتيون_افتراضي_بروتوكول": "happybase.connection.DEFAULT_PROTOCOL",
    "هابيباس_كونيكتيون_افتراضي_ترانسبورت": "happybase.connection.DEFAULT_TRANSPORT",
    "هابيباس_كونيكتيون_افتراضي_كومبات": "happybase.connection.DEFAULT_COMPAT",
}

IMPORT_MODULES = ['happybase', 'happybase.batch', 'happybase.connection', 'happybase.pool', 'happybase.table', 'happybase.util']
IMPORT_CHECK = r"(?<![\w.])(?:happybase)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HAPPYBASE_HELP = [
    "# happybase - مكتبة happybase للغة APL",
]

_HAPPYBASE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _happybase_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HAPPYBASE_CONSTS:
        return HAPPYBASE_CONSTS[word]
    if word in HAPPYBASE_FUNCS:
        return HAPPYBASE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HAPPYBASE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HAPPYBASE_TOKEN.sub(_happybase_replace, text)
