"""مولّد تلقائياً — مكتبة anaconda_cli_base لـ APL.

مكتبة anaconda_cli_base للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية anaconda_cli_base، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANACONDA_CLI_BASE_FUNCS = {
    "اناكوندا_كلي_أساس_إعداد_اناكوندا_أساس_سيتينجس": "anaconda_cli_base.config.AnacondaBaseSettings",
    "اناكوندا_كلي_أساس_إعداد_اناكوندا_أساس_سيتينجس_اكتب_إعداد": "anaconda_cli_base.config.AnacondaBaseSettings.write_config",
    "اناكوندا_كلي_أساس_إعداد_اناكوندا_أساس_سيتينجس_سيتينجس_كوستوميس_ساورسيس": "anaconda_cli_base.config.AnacondaBaseSettings.settings_customise_sources",
    "اناكوندا_كلي_أساس_إعداد_اناكوندا_إعداد_تومل_سيتينجس_ساورك": "anaconda_cli_base.config.AnacondaConfigTomlSettingsSource",
    "اناكوندا_كلي_أساس_إعداد_اناكوندا_إعداد_مسار": "anaconda_cli_base.config.anaconda_config_path",
    "اناكوندا_كلي_أساس_إعداد_اناكوندا_سيكريتس_دير": "anaconda_cli_base.config.anaconda_secrets_dir",
    "اناكوندا_كلي_أساس_بلوجينس_حمّل_ريجيستيريد_سوبكوماندس": "anaconda_cli_base.plugins.load_registered_subcommands",
    "اناكوندا_كلي_أساس_تيليميتري_إعداد_تيليميتري_إعداد": "anaconda_cli_base.telemetry_config.TelemetryConfig",
    "اناكوندا_كلي_أساس_تيليميتري_تراسيد": "anaconda_cli_base.telemetry.traced",
    "اناكوندا_كلي_أساس_تيليميتري_جلب_وتيل_هاندلير": "anaconda_cli_base.telemetry.get_otel_handler",
    "اناكوندا_كلي_أساس_تيليميتري_سجل_يفينت": "anaconda_cli_base.telemetry.log_event",
    "اناكوندا_كلي_أساس_تيليميتري_سوبريس_هتب_سبانس": "anaconda_cli_base.telemetry.suppress_http_spans",
    "اناكوندا_كلي_أساس_تيليميتري_شوتدون_تيليميتري": "anaconda_cli_base.telemetry.shutdown_telemetry",
    "اناكوندا_كلي_أساس_تيليميتري_عدد": "anaconda_cli_base.telemetry.count",
    "اناكوندا_كلي_أساس_تيليميتري_هل_تيليميتري_ينابليد": "anaconda_cli_base.telemetry.is_telemetry_enabled",
    "اناكوندا_كلي_أساس_تيليميتري_هل_هتب_سوبريسيد": "anaconda_cli_base.telemetry.is_http_suppressed",
    "اناكوندا_كلي_أساس_تيليميتري_هيستوجرام": "anaconda_cli_base.telemetry.histogram",
    "اناكوندا_كلي_أساس_ديبريكاتيونس_ديبريكاتيد_خطأ": "anaconda_cli_base.deprecations.DeprecatedError",
    "اناكوندا_كلي_أساس_ديبريكاتيونس_ديبريكاتيون_هاندلير": "anaconda_cli_base.deprecations.DeprecationHandler",
    "اناكوندا_كلي_أساس_ديبريكاتيونس_ديبريكاتيون_هاندلير_ارجومينت": "anaconda_cli_base.deprecations.DeprecationHandler.argument",
    "اناكوندا_كلي_أساس_ديبريكاتيونس_ديبريكاتيون_هاندلير_اكتيون": "anaconda_cli_base.deprecations.DeprecationHandler.action",
    "اناكوندا_كلي_أساس_ديبريكاتيونس_ديبريكاتيون_هاندلير_توبيك": "anaconda_cli_base.deprecations.DeprecationHandler.topic",
    "اناكوندا_كلي_أساس_ديبريكاتيونس_ديبريكاتيون_هاندلير_كونستانت": "anaconda_cli_base.deprecations.DeprecationHandler.constant",
    "اناكوندا_كلي_أساس_ديبريكاتيونس_ديبريكاتيون_هاندلير_مودول": "anaconda_cli_base.deprecations.DeprecationHandler.module",
    "اناكوندا_كلي_أساس_كلي_خطأ_هاندليد_جمّع": "anaconda_cli_base.cli.ErrorHandledGroup",
    "اناكوندا_كلي_أساس_كلي_خطأ_هاندليد_جمّع_قائمة_كوماندس": "anaconda_cli_base.cli.ErrorHandledGroup.list_commands",
    "اناكوندا_كلي_أساس_كلي_خطأ_هاندليد_جمّع_مين": "anaconda_cli_base.cli.ErrorHandledGroup.main",
    "اناكوندا_كلي_أساس_كلي_فيرسيونس": "anaconda_cli_base.cli.versions",
    "اناكوندا_كلي_أساس_كلي_كونتيكست_يكستراس": "anaconda_cli_base.cli.ContextExtras",
    "اناكوندا_كلي_أساس_كلي_مين": "anaconda_cli_base.cli.main",
    "اناكوندا_كلي_أساس_ليفيسيكل_تريجير_شوتدون": "anaconda_cli_base.lifecycle.trigger_shutdown",
    "اناكوندا_كلي_أساس_ليفيسيكل_ريجيستير_شوتدون_هوك": "anaconda_cli_base.lifecycle.register_shutdown_hook",
    "اناكوندا_كلي_أساس_ليفيسيكل_لونج_رونينج": "anaconda_cli_base.lifecycle.long_running",
    "اناكوندا_كلي_أساس_يكسيبتيونس_اناكوندا_إعداد_تومل_سينتاكس_خطأ": "anaconda_cli_base.exceptions.AnacondaConfigTomlSyntaxError",
    "اناكوندا_كلي_أساس_يكسيبتيونس_اناكوندا_إعداد_فاليداتيون_خطأ": "anaconda_cli_base.exceptions.AnacondaConfigValidationError",
    "اناكوندا_كلي_أساس_يكسيبتيونس_ريجيستير_خطأ_هاندلير": "anaconda_cli_base.exceptions.register_error_handler",
    "اناكوندا_كلي_أساس_يكسيبتيونس_كاتش_كل": "anaconda_cli_base.exceptions.catch_all",
}

ANACONDA_CLI_BASE_CONSTS = {
    "اناكوندا_كلي_أساس_بلوجينس_بلوجين_GROUP_NAME": "anaconda_cli_base.plugins.PLUGIN_GROUP_NAME",
    "اناكوندا_كلي_أساس_تيليميتري_إعداد_اوثينتيكاتيد_يندبوينت": "anaconda_cli_base.telemetry_config.AUTHENTICATED_ENDPOINT",
    "اناكوندا_كلي_أساس_تيليميتري_إعداد_بوبليك_يندبوينت": "anaconda_cli_base.telemetry_config.PUBLIC_ENDPOINT",
    "اناكوندا_كلي_أساس_تيليميتري_اوثينتيكاتيد_يندبوينت": "anaconda_cli_base.telemetry.AUTHENTICATED_ENDPOINT",
    "اناكوندا_كلي_أساس_تيليميتري_بوبليك_يندبوينت": "anaconda_cli_base.telemetry.PUBLIC_ENDPOINT",
    "اناكوندا_كلي_أساس_ديبريكاتيونس_TYPE_تشيكينج": "anaconda_cli_base.deprecations.TYPE_CHECKING",
    "اناكوندا_كلي_أساس_ليفيسيكل_واتشدوج_موعد_نهائي_SECS": "anaconda_cli_base.lifecycle.WATCHDOG_DEADLINE_SECS",
}

IMPORT_MODULES = ['anaconda_cli_base', 'anaconda_cli_base.cli', 'anaconda_cli_base.config', 'anaconda_cli_base.console', 'anaconda_cli_base.deprecations', 'anaconda_cli_base.exceptions', 'anaconda_cli_base.lifecycle', 'anaconda_cli_base.plugins', 'anaconda_cli_base.telemetry', 'anaconda_cli_base.telemetry_config']
IMPORT_CHECK = r"(?<![\w.])(?:anaconda_cli_base)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANACONDA_CLI_BASE_HELP = [
    "# anaconda_cli_base - مكتبة anaconda_cli_base للغة APL",
]

_ANACONDA_CLI_BASE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _anaconda_cli_base_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANACONDA_CLI_BASE_CONSTS:
        return ANACONDA_CLI_BASE_CONSTS[word]
    if word in ANACONDA_CLI_BASE_FUNCS:
        return ANACONDA_CLI_BASE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANACONDA_CLI_BASE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANACONDA_CLI_BASE_TOKEN.sub(_anaconda_cli_base_replace, text)
