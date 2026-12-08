"""مولّد تلقائياً — مكتبة sciencestack لـ APL.

مكتبة sciencestack للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sciencestack، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCIENCESTACK_FUNCS = {
    "سينسيستاك_فورماتيرس_فورمات_بارس": "sciencestack.formatters.format_parse",
    "سينسيستاك_فورماتيرس_فورمات_جسون": "sciencestack.formatters.format_json",
    "سينسيستاك_فورماتيرس_فورمات_جوب_ستاتوس": "sciencestack.formatters.format_job_status",
    "سينسيستاك_فورماتيرس_فورمات_ريفيرينسيس": "sciencestack.formatters.format_references",
    "سينسيستاك_فورماتيرس_فورمات_سيتاتيونس": "sciencestack.formatters.format_citations",
    "سينسيستاك_فورماتيرس_فورمات_سيرتش": "sciencestack.formatters.format_search",
    "سينسيستاك_فورماتيرس_فورمات_نوديس": "sciencestack.formatters.format_nodes",
    "سينسيستاك_فورماتيرس_فورمات_وبلود": "sciencestack.formatters.format_upload",
    "سينسيستاك_فورماتيرس_فورمات_وفيرفيو": "sciencestack.formatters.format_overview",
    "سينسيستاك_كلينت_سينك_ستاك_خطأ": "sciencestack.client.ScienceStackError",
    "سينسيستاك_كلينت_سينك_ستاك_كلينت": "sciencestack.client.ScienceStackClient",
    "سينسيستاك_كلينت_سينك_ستاك_كلينت_أغلق": "sciencestack.client.ScienceStackClient.close",
    "سينسيستاك_كلينت_سينك_ستاك_كلينت_ارتيفاكت": "sciencestack.client.ScienceStackClient.artifact",
    "سينسيستاك_كلينت_سينك_ستاك_كلينت_ارتيفاكتس": "sciencestack.client.ScienceStackClient.artifacts",
    "سينسيستاك_كلينت_سينك_ستاك_كلينت_اوثور_بابيرس": "sciencestack.client.ScienceStackClient.author_papers",
    "سينسيستاك_كلينت_سينك_ستاك_كلينت_باتش_وفيرفيو": "sciencestack.client.ScienceStackClient.batch_overview",
    "سينسيستاك_كلينت_سينك_ستاك_كلينت_بارس": "sciencestack.client.ScienceStackClient.parse",
    "سينسيستاك_كلينت_سينك_ستاك_كلينت_جوب_ستاتوس": "sciencestack.client.ScienceStackClient.job_status",
    "سينسيستاك_كلينت_سينك_ستاك_كلينت_ريفيرينسيس": "sciencestack.client.ScienceStackClient.references",
    "سينسيستاك_كلينت_سينك_ستاك_كلينت_سيتاتيونس": "sciencestack.client.ScienceStackClient.citations",
    "سينسيستاك_كلينت_سينك_ستاك_كلينت_سيرتش": "sciencestack.client.ScienceStackClient.search",
    "سينسيستاك_كلينت_سينك_ستاك_كلينت_كونتينت": "sciencestack.client.ScienceStackClient.content",
    "سينسيستاك_كلينت_سينك_ستاك_كلينت_نوديس": "sciencestack.client.ScienceStackClient.nodes",
    "سينسيستاك_كلينت_سينك_ستاك_كلينت_وبلود": "sciencestack.client.ScienceStackClient.upload",
    "سينسيستاك_كلينت_سينك_ستاك_كلينت_وفيرفيو": "sciencestack.client.ScienceStackClient.overview",
}

SCIENCESTACK_CONSTS = {
}

IMPORT_MODULES = ['sciencestack', 'sciencestack.client', 'sciencestack.formatters']
IMPORT_CHECK = r"(?<![\w.])(?:sciencestack)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCIENCESTACK_HELP = [
    "# sciencestack - مكتبة sciencestack للغة APL",
]

_SCIENCESTACK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sciencestack_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCIENCESTACK_CONSTS:
        return SCIENCESTACK_CONSTS[word]
    if word in SCIENCESTACK_FUNCS:
        return SCIENCESTACK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCIENCESTACK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCIENCESTACK_TOKEN.sub(_sciencestack_replace, text)
