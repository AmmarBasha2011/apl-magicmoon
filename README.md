Last updated: 2026-12-08

# مكتبة magicmoon للغة APL

مكتبة moon للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `moon`.

## التثبيت

```
عمار مكتبة تحميل magicmoon
```

أو من داخل مشروعك:

```apl
استورد moon
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `moon`، فلازم تكون متسطبة:

```
pip install magicmoon
```

## الكلمات اللي بتضيفها

**65 عنصراً عربياً** (الدوال: 64، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مون_ستشيماس_توكينس_توكين` | `moon.schemas.tokens.Token` | دالة |
| `مون_ستشيماس_توكينس_توكين_نوع` | `moon.schemas.tokens.TokenType` | دالة |
| `مون_ستشيماس_نوديس_AST_نود` | `moon.schemas.nodes.ASTNode` | دالة |
| `مون_ستشيماس_نوديس_تاج_نود` | `moon.schemas.nodes.TagNode` | دالة |
| `مون_ستشيماس_نوديس_سكالار_نود` | `moon.schemas.nodes.ScalarNode` | دالة |
| `مون_ستشيماس_نوديس_نود_نوع` | `moon.schemas.nodes.NodeType` | دالة |
| `مون_ستشيماس_يرورس_AST_خطأ` | `moon.schemas.errors.ASTError` | دالة |
| `مون_ستشيماس_يرورس_ارجومينتس_خطأ` | `moon.schemas.errors.ArgumentsError` | دالة |
| `مون_ستشيماس_يرورس_اقرأ_خطأ` | `moon.schemas.errors.ReadError` | دالة |
| `مون_ستشيماس_يرورس_اكتب_خطأ` | `moon.schemas.errors.WriteError` | دالة |
| `مون_ستشيماس_يرورس_بارسير_خطأ` | `moon.schemas.errors.ParserError` | دالة |
| `مون_ستشيماس_يرورس_توكينيزير_خطأ` | `moon.schemas.errors.TokenizerError` | دالة |
| `مون_ستشيماس_يرورس_دوبليكات_يدينتيفير_نود` | `moon.schemas.errors.DuplicateIdentifierNode` | دالة |
| `مون_ستشيماس_يرورس_ريبريسينتير_خطأ` | `moon.schemas.errors.RepresenterError` | دالة |
| `مون_ستشيماس_يرورس_سيرياليزاتيون_خطأ` | `moon.schemas.errors.SerializationError` | دالة |
| `مون_ستشيماس_يرورس_كونستروكتور_خطأ` | `moon.schemas.errors.ConstructorError` | دالة |
| `مون_ستشيماس_يرورس_ليفيل_يندينتاتيون_خطأ` | `moon.schemas.errors.LevelIndentationError` | دالة |
| `مون_ستشيماس_يرورس_ونكنون_نود` | `moon.schemas.errors.UnknownNode` | دالة |
| `مون_ستشيماس_يرورس_ونكنون_يفينت` | `moon.schemas.errors.UnknownEvent` | دالة |
| `مون_ستشيماس_يرورس_ونيكسبيكتيد_EOF` | `moon.schemas.errors.UnexpectedEOF` | دالة |
| `مون_ستشيماس_يرورس_ونيكسبيكتيد_توكين` | `moon.schemas.errors.UnexpectedToken` | دالة |
| `مون_ستشيماس_يرورس_ونيكسبيكتيد_نود` | `moon.schemas.errors.UnexpectedNode` | دالة |
| `مون_ستشيماس_يرورس_ونيكسبيكتيد_يفينت` | `moon.schemas.errors.UnexpectedEvent` | دالة |
| `مون_ستشيماس_يرورس_يميتير_خطأ` | `moon.schemas.errors.EmitterError` | دالة |
| `مون_ستشيماس_يرورس_ينفاليد_وبجيكت_خطأ` | `moon.schemas.errors.InvalidObjectError` | دالة |
| `مون_ستشيماس_يفينتس_يفينت` | `moon.schemas.events.Event` | دالة |
| `مون_ستشيماس_يفينتس_يفينت_نوع` | `moon.schemas.events.EventType` | دالة |
| `مون_كور_أساس_ستاتيفول_ستريمير` | `moon.core.base.StatefulStreamer` | دالة |
| `مون_كور_أساس_ستاتيفول_ستريمير_اطّلع` | `moon.core.base.StatefulStreamer.peek` | دالة |
| `مون_كور_أساس_ستاتيفول_ستريمير_اقرأ` | `moon.core.base.StatefulStreamer.read` | دالة |
| `مون_كور_أساس_ستاتيفول_ستريمير_التالي` | `moon.core.base.StatefulStreamer.next` | دالة |
| `مون_كور_بارسير_يفينت_بارسير` | `moon.core.parser.EventParser` | دالة |
| `مون_كور_توكينيزير_توكينيزير` | `moon.core.tokenizer.Tokenizer` | دالة |
| `مون_كور_ريبريسينتير_ريبريسينت` | `moon.core.representer.represent` | دالة |
| `مون_كور_سيرياليزير_سيرياليز` | `moon.core.serializer.serialize` | دالة |
| `مون_كور_فيليو_اقرأ` | `moon.core.fileio.read` | دالة |
| `مون_كور_فيليو_اكتب` | `moon.core.fileio.write` | دالة |
| `مون_كور_كومبوسير_AST_كومبوسير` | `moon.core.composer.ASTComposer` | دالة |
| `مون_كور_كونستروكتور_كونستروكت` | `moon.core.constructor.construct` | دالة |
| `مون_كور_يميتير_يفينت_يميتير` | `moon.core.emitter.EventEmitter` | دالة |
| `مون_هوكس_أنواع_هوك_ريبريسينت_نوع` | `moon.hooks.types.hook.represent_type` | دالة |
| `مون_هوكس_أنواع_هوك_ريسولف_نوع` | `moon.hooks.types.hook.resolve_type` | دالة |
| `مون_هوكس_أنواع_هوك_نوع_هوك` | `moon.hooks.types.hook.TypeHook` | دالة |
| `مون_هوكس_أنواع_هوك_نوع_هوك_ريبريسينت` | `moon.hooks.types.hook.TypeHook.represent` | دالة |
| `مون_هوكس_أنواع_هوك_نوع_هوك_ريسولف` | `moon.hooks.types.hook.TypeHook.resolve` | دالة |
| `مون_هوكس_تاجس_هوك_تاج_هوك` | `moon.hooks.tags.hook.TagHook` | دالة |
| `مون_هوكس_تاجس_هوك_تاج_هوك_بارس` | `moon.hooks.tags.hook.TagHook.parse` | دالة |
| `مون_هوكس_تاجس_هوك_تاج_هوك_ريبريسينت` | `moon.hooks.tags.hook.TagHook.represent` | دالة |
| `مون_هوكس_تاجس_هوك_تاج_هوك_سيرياليز` | `moon.hooks.tags.hook.TagHook.serialize` | دالة |
| `مون_هوكس_تاجس_هوك_تاج_هوك_كومبوس` | `moon.hooks.tags.hook.TagHook.compose` | دالة |
| `مون_هوكس_تاجس_هوك_تاج_هوك_كونستروكت` | `moon.hooks.tags.hook.TagHook.construct` | دالة |
| `مون_هوكس_تاجس_هوك_تاج_هوك_يميت` | `moon.hooks.tags.hook.TagHook.emit` | دالة |
| `مون_هوكس_تاجس_هوك_ريسولف_تاج` | `moon.hooks.tags.hook.resolve_tag` | دالة |
| `مون_هوكس_تاجس_هوك_ريسولف_ريبريسينتير` | `moon.hooks.tags.hook.resolve_representer` | دالة |
| `مون_هوكس_تاجس_وبجيكت_مفتاح_قيمة_نود` | `moon.hooks.tags.object.KeyValueNode` | دالة |
| `مون_هوكس_تاجس_وبجيكت_نيستيد_وبجيكت_نود` | `moon.hooks.tags.object.NestedObjectNode` | دالة |
| `مون_هوكس_تاجس_وبجيكت_وبجيكت_نود` | `moon.hooks.tags.object.ObjectNode` | دالة |
| `مون_هوكس_تاجس_وبجيكت_وبجيكت_هوك` | `moon.hooks.tags.object.ObjectHook` | دالة |
| `مون_هوكس_تاجس_وبجيكت_وبجيكت_هوك_بارس` | `moon.hooks.tags.object.ObjectHook.parse` | دالة |
| `مون_هوكس_تاجس_وبجيكت_وبجيكت_هوك_ريبريسينت` | `moon.hooks.tags.object.ObjectHook.represent` | دالة |
| `مون_هوكس_تاجس_وبجيكت_وبجيكت_هوك_سيرياليز` | `moon.hooks.tags.object.ObjectHook.serialize` | دالة |
| `مون_هوكس_تاجس_وبجيكت_وبجيكت_هوك_كومبوس` | `moon.hooks.tags.object.ObjectHook.compose` | دالة |
| `مون_هوكس_تاجس_وبجيكت_وبجيكت_هوك_كونستروكت` | `moon.hooks.tags.object.ObjectHook.construct` | دالة |
| `مون_هوكس_تاجس_وبجيكت_وبجيكت_هوك_يميت` | `moon.hooks.tags.object.ObjectHook.emit` | دالة |
| `مون_هوكس_تاجس_وبجيكت_يندينتاتيون` | `moon.hooks.tags.object.INDENTATION` | ثابت |
