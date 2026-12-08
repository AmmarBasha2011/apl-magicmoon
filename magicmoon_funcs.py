"""مولّد تلقائياً — مكتبة magicmoon لـ APL.

مكتبة moon للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية moon، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MAGICMOON_FUNCS = {
    "مون_ستشيماس_توكينس_توكين": "moon.schemas.tokens.Token",
    "مون_ستشيماس_توكينس_توكين_نوع": "moon.schemas.tokens.TokenType",
    "مون_ستشيماس_نوديس_AST_نود": "moon.schemas.nodes.ASTNode",
    "مون_ستشيماس_نوديس_تاج_نود": "moon.schemas.nodes.TagNode",
    "مون_ستشيماس_نوديس_سكالار_نود": "moon.schemas.nodes.ScalarNode",
    "مون_ستشيماس_نوديس_نود_نوع": "moon.schemas.nodes.NodeType",
    "مون_ستشيماس_يرورس_AST_خطأ": "moon.schemas.errors.ASTError",
    "مون_ستشيماس_يرورس_ارجومينتس_خطأ": "moon.schemas.errors.ArgumentsError",
    "مون_ستشيماس_يرورس_اقرأ_خطأ": "moon.schemas.errors.ReadError",
    "مون_ستشيماس_يرورس_اكتب_خطأ": "moon.schemas.errors.WriteError",
    "مون_ستشيماس_يرورس_بارسير_خطأ": "moon.schemas.errors.ParserError",
    "مون_ستشيماس_يرورس_توكينيزير_خطأ": "moon.schemas.errors.TokenizerError",
    "مون_ستشيماس_يرورس_دوبليكات_يدينتيفير_نود": "moon.schemas.errors.DuplicateIdentifierNode",
    "مون_ستشيماس_يرورس_ريبريسينتير_خطأ": "moon.schemas.errors.RepresenterError",
    "مون_ستشيماس_يرورس_سيرياليزاتيون_خطأ": "moon.schemas.errors.SerializationError",
    "مون_ستشيماس_يرورس_كونستروكتور_خطأ": "moon.schemas.errors.ConstructorError",
    "مون_ستشيماس_يرورس_ليفيل_يندينتاتيون_خطأ": "moon.schemas.errors.LevelIndentationError",
    "مون_ستشيماس_يرورس_ونكنون_نود": "moon.schemas.errors.UnknownNode",
    "مون_ستشيماس_يرورس_ونكنون_يفينت": "moon.schemas.errors.UnknownEvent",
    "مون_ستشيماس_يرورس_ونيكسبيكتيد_EOF": "moon.schemas.errors.UnexpectedEOF",
    "مون_ستشيماس_يرورس_ونيكسبيكتيد_توكين": "moon.schemas.errors.UnexpectedToken",
    "مون_ستشيماس_يرورس_ونيكسبيكتيد_نود": "moon.schemas.errors.UnexpectedNode",
    "مون_ستشيماس_يرورس_ونيكسبيكتيد_يفينت": "moon.schemas.errors.UnexpectedEvent",
    "مون_ستشيماس_يرورس_يميتير_خطأ": "moon.schemas.errors.EmitterError",
    "مون_ستشيماس_يرورس_ينفاليد_وبجيكت_خطأ": "moon.schemas.errors.InvalidObjectError",
    "مون_ستشيماس_يفينتس_يفينت": "moon.schemas.events.Event",
    "مون_ستشيماس_يفينتس_يفينت_نوع": "moon.schemas.events.EventType",
    "مون_كور_أساس_ستاتيفول_ستريمير": "moon.core.base.StatefulStreamer",
    "مون_كور_أساس_ستاتيفول_ستريمير_اطّلع": "moon.core.base.StatefulStreamer.peek",
    "مون_كور_أساس_ستاتيفول_ستريمير_اقرأ": "moon.core.base.StatefulStreamer.read",
    "مون_كور_أساس_ستاتيفول_ستريمير_التالي": "moon.core.base.StatefulStreamer.next",
    "مون_كور_بارسير_يفينت_بارسير": "moon.core.parser.EventParser",
    "مون_كور_توكينيزير_توكينيزير": "moon.core.tokenizer.Tokenizer",
    "مون_كور_ريبريسينتير_ريبريسينت": "moon.core.representer.represent",
    "مون_كور_سيرياليزير_سيرياليز": "moon.core.serializer.serialize",
    "مون_كور_فيليو_اقرأ": "moon.core.fileio.read",
    "مون_كور_فيليو_اكتب": "moon.core.fileio.write",
    "مون_كور_كومبوسير_AST_كومبوسير": "moon.core.composer.ASTComposer",
    "مون_كور_كونستروكتور_كونستروكت": "moon.core.constructor.construct",
    "مون_كور_يميتير_يفينت_يميتير": "moon.core.emitter.EventEmitter",
    "مون_هوكس_أنواع_هوك_ريبريسينت_نوع": "moon.hooks.types.hook.represent_type",
    "مون_هوكس_أنواع_هوك_ريسولف_نوع": "moon.hooks.types.hook.resolve_type",
    "مون_هوكس_أنواع_هوك_نوع_هوك": "moon.hooks.types.hook.TypeHook",
    "مون_هوكس_أنواع_هوك_نوع_هوك_ريبريسينت": "moon.hooks.types.hook.TypeHook.represent",
    "مون_هوكس_أنواع_هوك_نوع_هوك_ريسولف": "moon.hooks.types.hook.TypeHook.resolve",
    "مون_هوكس_تاجس_هوك_تاج_هوك": "moon.hooks.tags.hook.TagHook",
    "مون_هوكس_تاجس_هوك_تاج_هوك_بارس": "moon.hooks.tags.hook.TagHook.parse",
    "مون_هوكس_تاجس_هوك_تاج_هوك_ريبريسينت": "moon.hooks.tags.hook.TagHook.represent",
    "مون_هوكس_تاجس_هوك_تاج_هوك_سيرياليز": "moon.hooks.tags.hook.TagHook.serialize",
    "مون_هوكس_تاجس_هوك_تاج_هوك_كومبوس": "moon.hooks.tags.hook.TagHook.compose",
    "مون_هوكس_تاجس_هوك_تاج_هوك_كونستروكت": "moon.hooks.tags.hook.TagHook.construct",
    "مون_هوكس_تاجس_هوك_تاج_هوك_يميت": "moon.hooks.tags.hook.TagHook.emit",
    "مون_هوكس_تاجس_هوك_ريسولف_تاج": "moon.hooks.tags.hook.resolve_tag",
    "مون_هوكس_تاجس_هوك_ريسولف_ريبريسينتير": "moon.hooks.tags.hook.resolve_representer",
    "مون_هوكس_تاجس_وبجيكت_مفتاح_قيمة_نود": "moon.hooks.tags.object.KeyValueNode",
    "مون_هوكس_تاجس_وبجيكت_نيستيد_وبجيكت_نود": "moon.hooks.tags.object.NestedObjectNode",
    "مون_هوكس_تاجس_وبجيكت_وبجيكت_نود": "moon.hooks.tags.object.ObjectNode",
    "مون_هوكس_تاجس_وبجيكت_وبجيكت_هوك": "moon.hooks.tags.object.ObjectHook",
    "مون_هوكس_تاجس_وبجيكت_وبجيكت_هوك_بارس": "moon.hooks.tags.object.ObjectHook.parse",
    "مون_هوكس_تاجس_وبجيكت_وبجيكت_هوك_ريبريسينت": "moon.hooks.tags.object.ObjectHook.represent",
    "مون_هوكس_تاجس_وبجيكت_وبجيكت_هوك_سيرياليز": "moon.hooks.tags.object.ObjectHook.serialize",
    "مون_هوكس_تاجس_وبجيكت_وبجيكت_هوك_كومبوس": "moon.hooks.tags.object.ObjectHook.compose",
    "مون_هوكس_تاجس_وبجيكت_وبجيكت_هوك_كونستروكت": "moon.hooks.tags.object.ObjectHook.construct",
    "مون_هوكس_تاجس_وبجيكت_وبجيكت_هوك_يميت": "moon.hooks.tags.object.ObjectHook.emit",
}

MAGICMOON_CONSTS = {
    "مون_هوكس_تاجس_وبجيكت_يندينتاتيون": "moon.hooks.tags.object.INDENTATION",
}

IMPORT_MODULES = ['moon', 'moon.core.base', 'moon.core.composer', 'moon.core.constructor', 'moon.core.emitter', 'moon.core.fileio', 'moon.core.parser', 'moon.core.representer', 'moon.core.serializer', 'moon.core.tokenizer', 'moon.hooks.tags.hook', 'moon.hooks.tags.object', 'moon.hooks.types.hook', 'moon.schemas.errors', 'moon.schemas.events', 'moon.schemas.nodes', 'moon.schemas.tokens']
IMPORT_CHECK = r"(?<![\w.])(?:moon)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MAGICMOON_HELP = [
    "# magicmoon - مكتبة moon للغة APL",
]

_MAGICMOON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _magicmoon_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MAGICMOON_CONSTS:
        return MAGICMOON_CONSTS[word]
    if word in MAGICMOON_FUNCS:
        return MAGICMOON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MAGICMOON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MAGICMOON_TOKEN.sub(_magicmoon_replace, text)
