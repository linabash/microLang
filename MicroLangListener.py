# Generated from MicroLang.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .MicroLangParser import MicroLangParser
else:
    from MicroLangParser import MicroLangParser

# This class defines a complete listener for a parse tree produced by MicroLangParser.
class MicroLangListener(ParseTreeListener):

    # Enter a parse tree produced by MicroLangParser#session.
    def enterSession(self, ctx:MicroLangParser.SessionContext):
        pass

    # Exit a parse tree produced by MicroLangParser#session.
    def exitSession(self, ctx:MicroLangParser.SessionContext):
        pass


    # Enter a parse tree produced by MicroLangParser#idle.
    def enterIdle(self, ctx:MicroLangParser.IdleContext):
        pass

    # Exit a parse tree produced by MicroLangParser#idle.
    def exitIdle(self, ctx:MicroLangParser.IdleContext):
        pass


    # Enter a parse tree produced by MicroLangParser#idleOpen.
    def enterIdleOpen(self, ctx:MicroLangParser.IdleOpenContext):
        pass

    # Exit a parse tree produced by MicroLangParser#idleOpen.
    def exitIdleOpen(self, ctx:MicroLangParser.IdleOpenContext):
        pass


    # Enter a parse tree produced by MicroLangParser#ready.
    def enterReady(self, ctx:MicroLangParser.ReadyContext):
        pass

    # Exit a parse tree produced by MicroLangParser#ready.
    def exitReady(self, ctx:MicroLangParser.ReadyContext):
        pass


    # Enter a parse tree produced by MicroLangParser#readyOpen.
    def enterReadyOpen(self, ctx:MicroLangParser.ReadyOpenContext):
        pass

    # Exit a parse tree produced by MicroLangParser#readyOpen.
    def exitReadyOpen(self, ctx:MicroLangParser.ReadyOpenContext):
        pass


    # Enter a parse tree produced by MicroLangParser#cooking.
    def enterCooking(self, ctx:MicroLangParser.CookingContext):
        pass

    # Exit a parse tree produced by MicroLangParser#cooking.
    def exitCooking(self, ctx:MicroLangParser.CookingContext):
        pass


    # Enter a parse tree produced by MicroLangParser#pausedOpen.
    def enterPausedOpen(self, ctx:MicroLangParser.PausedOpenContext):
        pass

    # Exit a parse tree produced by MicroLangParser#pausedOpen.
    def exitPausedOpen(self, ctx:MicroLangParser.PausedOpenContext):
        pass


    # Enter a parse tree produced by MicroLangParser#pausedClosed.
    def enterPausedClosed(self, ctx:MicroLangParser.PausedClosedContext):
        pass

    # Exit a parse tree produced by MicroLangParser#pausedClosed.
    def exitPausedClosed(self, ctx:MicroLangParser.PausedClosedContext):
        pass



del MicroLangParser