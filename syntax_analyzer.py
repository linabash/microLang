from antlr4 import Token
from antlr4.error.ErrorListener import ErrorListener
from antlr4.tree.Tree import TerminalNode
from MicroLangParser import MicroLangParser

STATES = {
    "idle": "q0",
    "idleOpen": "q1",
    "ready": "q2",
    "readyOpen": "q3",
    "cooking": "q4",
    "pausedOpen": "q5",
    "pausedClosed": "q6",
}

SYMBOLS = {
    MicroLangParser.OPEN: "o",
    MicroLangParser.CLOSE: "c",
    MicroLangParser.TIME: "t",
    MicroLangParser.START: "s",
    MicroLangParser.CANCEL: "x",
    MicroLangParser.END: "e",
    Token.EOF: "end of input",
}


class MicroLangErrorListener(ErrorListener):

    def __init__(self):
        super().__init__()
        self.errors = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        if len(self.errors) > 0:
            return
        allowed = []
        for token_type in recognizer.getExpectedTokens():
            if token_type in SYMBOLS:
                allowed.append(SYMBOLS[token_type])
        position = offendingSymbol.tokenIndex + 1
        if offendingSymbol.type == Token.EOF:
            message = "the input ended before the session ended with e or x"
        elif allowed == ["end of input"]:
            message = "symbol " + str(position) + " '" + offendingSymbol.text + "' comes after the session already ended"
        else:
            message = "symbol " + str(position) + " '" + offendingSymbol.text + "' is not allowed here"
        message += " (allowed: " + ", ".join(allowed) + ")"
        self.errors.append(message)


def get_dfa_path(node):
    path = []
    while node is not None:
        rule_name = MicroLangParser.ruleNames[node.getRuleIndex()]
        if rule_name in STATES:
            path.append(STATES[rule_name])
        next_node = None
        for child in node.getChildren():
            if not isinstance(child, TerminalNode):
                next_node = child
        node = next_node
    path.append("q7")
    return " -> ".join(path)


def print_tree(node, level=0):
    if isinstance(node, TerminalNode):
        token = node.getSymbol()
        if token.type == Token.EOF:
            label = "<EOF>"
        else:
            label = MicroLangParser.symbolicNames[token.type] + " '" + token.text + "'"
    else:
        label = MicroLangParser.ruleNames[node.getRuleIndex()]
    print("    " * level + label)
    if not isinstance(node, TerminalNode):
        for child in node.getChildren():
            print_tree(child, level + 1)


def analyze(tokens):
    tokens.seek(0)
    parser = MicroLangParser(tokens)
    parser.removeErrorListeners()
    listener = MicroLangErrorListener()
    parser.addErrorListener(listener)
    tree = parser.session()
    return tree, parser, listener.errors


def run_parser(tokens):
    tree, parser, errors = analyze(tokens)
    print()
    if len(errors) > 0:
        print("Result: REJECTED")
        print("Reason:", errors[0])
        return False
    print("Result: ACCEPTED")
    print("DFA path:", get_dfa_path(tree))
    print()
    print("Parse tree:")
    print_tree(tree)
    print()
    print("Parse tree (ANTLR format):")
    print(tree.toStringTree(recog=parser))
    return True
