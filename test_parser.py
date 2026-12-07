from antlr4 import InputStream, CommonTokenStream
from MicroLangLexer import MicroLangLexer
from syntax_analyzer import analyze

accepted_tests = [
    "o c t s e",
    "o c t s o c s e",
    "t s e",
    "t t s e",
    "o t c s e",
    "o t t c s e",
    "t o c s e",
    "t s o c s o c s e",
    "t s o c o c s e",
    "t x",
    "t s x",
    "t s o x",
    "t s o c x",
    "x",
    "o x",
    "o t x",
]

rejected_tests = [
    "s t e",
    "o c t s",
    "o c t s e o",
    "t s s e",
    "o c s e",
    "o t s e",
    "t s t e",
    "t e",
    "e",
    "t s o e",
    "t s o c e",
    "t s o s e",
    "c t s e",
    "o o c t s e",
    "t o c c e",
    "t s x e",
    "t s o c t s",
    "",
]


def is_accepted(text):
    lexer = MicroLangLexer(InputStream(text))
    tokens = CommonTokenStream(lexer)
    tokens.fill()
    tree, parser, errors = analyze(tokens)
    return len(errors) == 0, errors


passed = 0
total = len(accepted_tests) + len(rejected_tests)

for i, text in enumerate(accepted_tests, start=1):
    ok, errors = is_accepted(text)
    if ok:
        passed += 1
    print("A" + str(i), text, "->", "PASS" if ok else "FAIL")

for i, text in enumerate(rejected_tests, start=1):
    ok, errors = is_accepted(text)
    if not ok:
        passed += 1
        print("R" + str(i), text if text else "(empty)", "-> PASS:", errors[0])
    else:
        print("R" + str(i), text if text else "(empty)", "-> FAIL")

print()
print(passed, "/", total, "tests passed")
