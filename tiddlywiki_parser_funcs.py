"""مولّد تلقائياً — مكتبة tiddlywiki_parser لـ APL.

مكتبة tiddlywiki_parser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tiddlywiki_parser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TIDDLYWIKI_PARSER_FUNCS = {
    "تيدليويكي_بارسير_تيدلير_تيدلير": "tiddlywiki_parser.tiddler.Tiddler",
    "تيدليويكي_بارسير_تيدلير_تيدلير_بارس_تاجس": "tiddlywiki_parser.tiddler.Tiddler.parse_tags",
    "تيدليويكي_بارسير_تيدلير_تيدلير_ماك_تاجس": "tiddlywiki_parser.tiddler.Tiddler.make_tags",
    "تيدليويكي_بارسير_تيدلير_تيدلير_ماك_قاموس": "tiddlywiki_parser.tiddler.Tiddler.make_dict",
    "تيدليويكي_بارسير_تيدلير_تيدلير_هل_سيستيم": "tiddlywiki_parser.tiddler.Tiddler.is_system",
    "تيدليويكي_بارسير_تيدلير_تيدلير_يملك_تاج": "tiddlywiki_parser.tiddler.Tiddler.has_tag",
    "تيدليويكي_بارسير_تيدلير_تيدلير_ينكود_لت": "tiddlywiki_parser.tiddler.Tiddler.encode_lt",
    "تيدليويكي_بارسير_تيدلير_ديف_تيدلير": "tiddlywiki_parser.tiddler.DivTiddler",
    "تيدليويكي_بارسير_تيدلير_ديف_تيدلير_ونوراب": "tiddlywiki_parser.tiddler.DivTiddler.unwrap",
    "تيدليويكي_بارسير_تيدليويكي_تيدلي_ويكي": "tiddlywiki_parser.tiddlywiki.TiddlyWiki",
    "تيدليويكي_بارسير_تيدليويكي_تيدلي_ويكي_بارس": "tiddlywiki_parser.tiddlywiki.TiddlyWiki.parse",
    "تيدليويكي_بارسير_تيدليويكي_تيدلي_ويكي_بارس_ملف": "tiddlywiki_parser.tiddlywiki.TiddlyWiki.parse_file",
    "تيدليويكي_بارسير_تيدليويكي_تيدلي_ويكي_ريماك": "tiddlywiki_parser.tiddlywiki.TiddlyWiki.remake",
    "تيدليويكي_بارسير_تيدليويكي_تيدلي_ويكي_يكسبورت_قائمة": "tiddlywiki_parser.tiddlywiki.TiddlyWiki.export_list",
    "تيدليويكي_بارسير_تيست": "tiddlywiki_parser.test",
    "تيدليويكي_بارسير_ريديرس_اقرأ": "tiddlywiki_parser.readers.read",
    "تيدليويكي_بارسير_ريديرس_اقرأ_ملف": "tiddlywiki_parser.readers.read_file",
    "تيدليويكي_بارسير_ريديرس_جلب_كونتينت": "tiddlywiki_parser.readers.get_content",
    "تيدليويكي_بارسير_مين": "tiddlywiki_parser.main",
    "تيدليويكي_بارسير_وريتيرس_اكتب_تيدليرس": "tiddlywiki_parser.writiers.write_tiddlers",
    "تيدليويكي_بارسير_وريتيرس_يكسبورت": "tiddlywiki_parser.writiers.export",
}

TIDDLYWIKI_PARSER_CONSTS = {
    "تيدليويكي_بارسير_تيدلير_سيستيم_بريفيكس": "tiddlywiki_parser.tiddler.SYSTEM_PREFIX",
}

IMPORT_MODULES = ['tiddlywiki_parser', 'tiddlywiki_parser.readers', 'tiddlywiki_parser.tiddler', 'tiddlywiki_parser.tiddlywiki', 'tiddlywiki_parser.writiers']
IMPORT_CHECK = r"(?<![\w.])(?:tiddlywiki_parser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TIDDLYWIKI_PARSER_HELP = [
    "# tiddlywiki_parser - مكتبة tiddlywiki_parser للغة APL",
]

_TIDDLYWIKI_PARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tiddlywiki_parser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TIDDLYWIKI_PARSER_CONSTS:
        return TIDDLYWIKI_PARSER_CONSTS[word]
    if word in TIDDLYWIKI_PARSER_FUNCS:
        return TIDDLYWIKI_PARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TIDDLYWIKI_PARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TIDDLYWIKI_PARSER_TOKEN.sub(_tiddlywiki_parser_replace, text)
