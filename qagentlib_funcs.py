"""مولّد تلقائياً — مكتبة qagentlib لـ APL.

مكتبة QAgentLib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية QAgentLib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QAGENTLIB_FUNCS = {
    "Q_اجينت_ليب_اجينت_Q_ليرنينج_اجينت": "QAgentLib.agent.QLearningAgent",
    "Q_اجينت_ليب_اجينت_Q_ليرنينج_اجينت_تشوس_اكتيون": "QAgentLib.agent.QLearningAgent.choose_action",
    "Q_اجينت_ليب_اجينت_Q_ليرنينج_اجينت_ديكي_يكسبلوراتيون": "QAgentLib.agent.QLearningAgent.decay_exploration",
    "Q_اجينت_ليب_اجينت_Q_ليرنينج_اجينت_ليرن": "QAgentLib.agent.QLearningAgent.learn",
    "Q_اجينت_ليب_اجينت_تارجيتيد_Q_ليرنينج_اجينت": "QAgentLib.agent.TargetedQLearningAgent",
    "Q_اجينت_ليب_اجينت_تارجيتيد_Q_ليرنينج_اجينت_أضف_يكسبيرينك": "QAgentLib.agent.TargetedQLearningAgent.add_experience",
    "Q_اجينت_ليب_اجينت_تارجيتيد_Q_ليرنينج_اجينت_ادابتيف_ليرنينج_معدل": "QAgentLib.agent.TargetedQLearningAgent.adaptive_learning_rate",
    "Q_اجينت_ليب_اجينت_تارجيتيد_Q_ليرنينج_اجينت_تراك_حالة": "QAgentLib.agent.TargetedQLearningAgent.track_state",
    "Q_اجينت_ليب_اجينت_تارجيتيد_Q_ليرنينج_اجينت_تشوس_اكتيون": "QAgentLib.agent.TargetedQLearningAgent.choose_action",
    "Q_اجينت_ليب_اجينت_تارجيتيد_Q_ليرنينج_اجينت_جلب_بيرفورمانك_ميتريكس": "QAgentLib.agent.TargetedQLearningAgent.get_performance_metrics",
    "Q_اجينت_ليب_اجينت_تارجيتيد_Q_ليرنينج_اجينت_ريبلي_يكسبيرينك": "QAgentLib.agent.TargetedQLearningAgent.replay_experience",
    "Q_اجينت_ليب_اجينت_تارجيتيد_Q_ليرنينج_اجينت_ليرن": "QAgentLib.agent.TargetedQLearningAgent.learn",
    "Q_اجينت_ليب_ينفيرونمينت_جريد_ورلد_ينف": "QAgentLib.environment.GridWorldEnv",
    "Q_اجينت_ليب_ينفيرونمينت_جريد_ورلد_ينف_ريسيت": "QAgentLib.environment.GridWorldEnv.reset",
    "Q_اجينت_ليب_ينفيرونمينت_جريد_ورلد_ينف_ريندير": "QAgentLib.environment.GridWorldEnv.render",
    "Q_اجينت_ليب_ينفيرونمينت_جريد_ورلد_ينف_ستيب": "QAgentLib.environment.GridWorldEnv.step",
    "Q_اجينت_ليب_ينفيرونمينت_سيمبل_ينف": "QAgentLib.environment.SimpleEnv",
    "Q_اجينت_ليب_ينفيرونمينت_سيمبل_ينف_ريسيت": "QAgentLib.environment.SimpleEnv.reset",
    "Q_اجينت_ليب_ينفيرونمينت_سيمبل_ينف_ستيب": "QAgentLib.environment.SimpleEnv.step",
    "Q_اجينت_ليب_ينفيرونمينت_مولتي_وبجيكتيف_ينف": "QAgentLib.environment.MultiObjectiveEnv",
    "Q_اجينت_ليب_ينفيرونمينت_مولتي_وبجيكتيف_ينف_ريسيت": "QAgentLib.environment.MultiObjectiveEnv.reset",
    "Q_اجينت_ليب_ينفيرونمينت_مولتي_وبجيكتيف_ينف_ستيب": "QAgentLib.environment.MultiObjectiveEnv.step",
}

QAGENTLIB_CONSTS = {
}

IMPORT_MODULES = ['QAgentLib', 'QAgentLib.agent', 'QAgentLib.environment']
IMPORT_CHECK = r"(?<![\w.])(?:QAgentLib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QAGENTLIB_HELP = [
    "# qagentlib - مكتبة QAgentLib للغة APL",
]

_QAGENTLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qagentlib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QAGENTLIB_CONSTS:
        return QAGENTLIB_CONSTS[word]
    if word in QAGENTLIB_FUNCS:
        return QAGENTLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QAGENTLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QAGENTLIB_TOKEN.sub(_qagentlib_replace, text)
