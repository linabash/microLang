# Generated from MicroLang.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,8,68,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,6,
        2,7,7,7,1,0,1,0,1,0,1,1,1,1,1,1,1,1,1,1,3,1,25,8,1,1,2,1,2,1,2,1,
        2,1,2,3,2,32,8,2,1,3,1,3,1,3,1,3,1,3,1,3,1,3,3,3,41,8,3,1,4,1,4,
        1,4,1,4,1,4,3,4,48,8,4,1,5,1,5,1,5,1,5,3,5,54,8,5,1,6,1,6,1,6,3,
        6,59,8,6,1,7,1,7,1,7,1,7,1,7,3,7,66,8,7,1,7,0,0,8,0,2,4,6,8,10,12,
        14,0,0,73,0,16,1,0,0,0,2,24,1,0,0,0,4,31,1,0,0,0,6,40,1,0,0,0,8,
        47,1,0,0,0,10,53,1,0,0,0,12,58,1,0,0,0,14,65,1,0,0,0,16,17,3,2,1,
        0,17,18,5,0,0,1,18,1,1,0,0,0,19,20,5,1,0,0,20,25,3,4,2,0,21,22,5,
        3,0,0,22,25,3,6,3,0,23,25,5,5,0,0,24,19,1,0,0,0,24,21,1,0,0,0,24,
        23,1,0,0,0,25,3,1,0,0,0,26,27,5,2,0,0,27,32,3,2,1,0,28,29,5,3,0,
        0,29,32,3,8,4,0,30,32,5,5,0,0,31,26,1,0,0,0,31,28,1,0,0,0,31,30,
        1,0,0,0,32,5,1,0,0,0,33,34,5,1,0,0,34,41,3,8,4,0,35,36,5,3,0,0,36,
        41,3,6,3,0,37,38,5,4,0,0,38,41,3,10,5,0,39,41,5,5,0,0,40,33,1,0,
        0,0,40,35,1,0,0,0,40,37,1,0,0,0,40,39,1,0,0,0,41,7,1,0,0,0,42,43,
        5,2,0,0,43,48,3,6,3,0,44,45,5,3,0,0,45,48,3,8,4,0,46,48,5,5,0,0,
        47,42,1,0,0,0,47,44,1,0,0,0,47,46,1,0,0,0,48,9,1,0,0,0,49,50,5,1,
        0,0,50,54,3,12,6,0,51,54,5,6,0,0,52,54,5,5,0,0,53,49,1,0,0,0,53,
        51,1,0,0,0,53,52,1,0,0,0,54,11,1,0,0,0,55,56,5,2,0,0,56,59,3,14,
        7,0,57,59,5,5,0,0,58,55,1,0,0,0,58,57,1,0,0,0,59,13,1,0,0,0,60,61,
        5,1,0,0,61,66,3,12,6,0,62,63,5,4,0,0,63,66,3,10,5,0,64,66,5,5,0,
        0,65,60,1,0,0,0,65,62,1,0,0,0,65,64,1,0,0,0,66,15,1,0,0,0,7,24,31,
        40,47,53,58,65
    ]

class MicroLangParser ( Parser ):

    grammarFileName = "MicroLang.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'o'", "'c'", "'t'", "'s'", "'x'", "'e'" ]

    symbolicNames = [ "<INVALID>", "OPEN", "CLOSE", "TIME", "START", "CANCEL", 
                      "END", "WS", "UNKNOWN" ]

    RULE_session = 0
    RULE_idle = 1
    RULE_idleOpen = 2
    RULE_ready = 3
    RULE_readyOpen = 4
    RULE_cooking = 5
    RULE_pausedOpen = 6
    RULE_pausedClosed = 7

    ruleNames =  [ "session", "idle", "idleOpen", "ready", "readyOpen", 
                   "cooking", "pausedOpen", "pausedClosed" ]

    EOF = Token.EOF
    OPEN=1
    CLOSE=2
    TIME=3
    START=4
    CANCEL=5
    END=6
    WS=7
    UNKNOWN=8

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class SessionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def idle(self):
            return self.getTypedRuleContext(MicroLangParser.IdleContext,0)


        def EOF(self):
            return self.getToken(MicroLangParser.EOF, 0)

        def getRuleIndex(self):
            return MicroLangParser.RULE_session

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSession" ):
                listener.enterSession(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSession" ):
                listener.exitSession(self)




    def session(self):

        localctx = MicroLangParser.SessionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_session)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 16
            self.idle()
            self.state = 17
            self.match(MicroLangParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IdleContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def OPEN(self):
            return self.getToken(MicroLangParser.OPEN, 0)

        def idleOpen(self):
            return self.getTypedRuleContext(MicroLangParser.IdleOpenContext,0)


        def TIME(self):
            return self.getToken(MicroLangParser.TIME, 0)

        def ready(self):
            return self.getTypedRuleContext(MicroLangParser.ReadyContext,0)


        def CANCEL(self):
            return self.getToken(MicroLangParser.CANCEL, 0)

        def getRuleIndex(self):
            return MicroLangParser.RULE_idle

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIdle" ):
                listener.enterIdle(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIdle" ):
                listener.exitIdle(self)




    def idle(self):

        localctx = MicroLangParser.IdleContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_idle)
        try:
            self.state = 24
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1]:
                self.enterOuterAlt(localctx, 1)
                self.state = 19
                self.match(MicroLangParser.OPEN)
                self.state = 20
                self.idleOpen()
                pass
            elif token in [3]:
                self.enterOuterAlt(localctx, 2)
                self.state = 21
                self.match(MicroLangParser.TIME)
                self.state = 22
                self.ready()
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 3)
                self.state = 23
                self.match(MicroLangParser.CANCEL)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IdleOpenContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CLOSE(self):
            return self.getToken(MicroLangParser.CLOSE, 0)

        def idle(self):
            return self.getTypedRuleContext(MicroLangParser.IdleContext,0)


        def TIME(self):
            return self.getToken(MicroLangParser.TIME, 0)

        def readyOpen(self):
            return self.getTypedRuleContext(MicroLangParser.ReadyOpenContext,0)


        def CANCEL(self):
            return self.getToken(MicroLangParser.CANCEL, 0)

        def getRuleIndex(self):
            return MicroLangParser.RULE_idleOpen

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIdleOpen" ):
                listener.enterIdleOpen(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIdleOpen" ):
                listener.exitIdleOpen(self)




    def idleOpen(self):

        localctx = MicroLangParser.IdleOpenContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_idleOpen)
        try:
            self.state = 31
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [2]:
                self.enterOuterAlt(localctx, 1)
                self.state = 26
                self.match(MicroLangParser.CLOSE)
                self.state = 27
                self.idle()
                pass
            elif token in [3]:
                self.enterOuterAlt(localctx, 2)
                self.state = 28
                self.match(MicroLangParser.TIME)
                self.state = 29
                self.readyOpen()
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 3)
                self.state = 30
                self.match(MicroLangParser.CANCEL)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ReadyContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def OPEN(self):
            return self.getToken(MicroLangParser.OPEN, 0)

        def readyOpen(self):
            return self.getTypedRuleContext(MicroLangParser.ReadyOpenContext,0)


        def TIME(self):
            return self.getToken(MicroLangParser.TIME, 0)

        def ready(self):
            return self.getTypedRuleContext(MicroLangParser.ReadyContext,0)


        def START(self):
            return self.getToken(MicroLangParser.START, 0)

        def cooking(self):
            return self.getTypedRuleContext(MicroLangParser.CookingContext,0)


        def CANCEL(self):
            return self.getToken(MicroLangParser.CANCEL, 0)

        def getRuleIndex(self):
            return MicroLangParser.RULE_ready

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterReady" ):
                listener.enterReady(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitReady" ):
                listener.exitReady(self)




    def ready(self):

        localctx = MicroLangParser.ReadyContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_ready)
        try:
            self.state = 40
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1]:
                self.enterOuterAlt(localctx, 1)
                self.state = 33
                self.match(MicroLangParser.OPEN)
                self.state = 34
                self.readyOpen()
                pass
            elif token in [3]:
                self.enterOuterAlt(localctx, 2)
                self.state = 35
                self.match(MicroLangParser.TIME)
                self.state = 36
                self.ready()
                pass
            elif token in [4]:
                self.enterOuterAlt(localctx, 3)
                self.state = 37
                self.match(MicroLangParser.START)
                self.state = 38
                self.cooking()
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 4)
                self.state = 39
                self.match(MicroLangParser.CANCEL)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ReadyOpenContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CLOSE(self):
            return self.getToken(MicroLangParser.CLOSE, 0)

        def ready(self):
            return self.getTypedRuleContext(MicroLangParser.ReadyContext,0)


        def TIME(self):
            return self.getToken(MicroLangParser.TIME, 0)

        def readyOpen(self):
            return self.getTypedRuleContext(MicroLangParser.ReadyOpenContext,0)


        def CANCEL(self):
            return self.getToken(MicroLangParser.CANCEL, 0)

        def getRuleIndex(self):
            return MicroLangParser.RULE_readyOpen

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterReadyOpen" ):
                listener.enterReadyOpen(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitReadyOpen" ):
                listener.exitReadyOpen(self)




    def readyOpen(self):

        localctx = MicroLangParser.ReadyOpenContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_readyOpen)
        try:
            self.state = 47
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [2]:
                self.enterOuterAlt(localctx, 1)
                self.state = 42
                self.match(MicroLangParser.CLOSE)
                self.state = 43
                self.ready()
                pass
            elif token in [3]:
                self.enterOuterAlt(localctx, 2)
                self.state = 44
                self.match(MicroLangParser.TIME)
                self.state = 45
                self.readyOpen()
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 3)
                self.state = 46
                self.match(MicroLangParser.CANCEL)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CookingContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def OPEN(self):
            return self.getToken(MicroLangParser.OPEN, 0)

        def pausedOpen(self):
            return self.getTypedRuleContext(MicroLangParser.PausedOpenContext,0)


        def END(self):
            return self.getToken(MicroLangParser.END, 0)

        def CANCEL(self):
            return self.getToken(MicroLangParser.CANCEL, 0)

        def getRuleIndex(self):
            return MicroLangParser.RULE_cooking

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCooking" ):
                listener.enterCooking(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCooking" ):
                listener.exitCooking(self)




    def cooking(self):

        localctx = MicroLangParser.CookingContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_cooking)
        try:
            self.state = 53
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1]:
                self.enterOuterAlt(localctx, 1)
                self.state = 49
                self.match(MicroLangParser.OPEN)
                self.state = 50
                self.pausedOpen()
                pass
            elif token in [6]:
                self.enterOuterAlt(localctx, 2)
                self.state = 51
                self.match(MicroLangParser.END)
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 3)
                self.state = 52
                self.match(MicroLangParser.CANCEL)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PausedOpenContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CLOSE(self):
            return self.getToken(MicroLangParser.CLOSE, 0)

        def pausedClosed(self):
            return self.getTypedRuleContext(MicroLangParser.PausedClosedContext,0)


        def CANCEL(self):
            return self.getToken(MicroLangParser.CANCEL, 0)

        def getRuleIndex(self):
            return MicroLangParser.RULE_pausedOpen

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPausedOpen" ):
                listener.enterPausedOpen(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPausedOpen" ):
                listener.exitPausedOpen(self)




    def pausedOpen(self):

        localctx = MicroLangParser.PausedOpenContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_pausedOpen)
        try:
            self.state = 58
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [2]:
                self.enterOuterAlt(localctx, 1)
                self.state = 55
                self.match(MicroLangParser.CLOSE)
                self.state = 56
                self.pausedClosed()
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 2)
                self.state = 57
                self.match(MicroLangParser.CANCEL)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PausedClosedContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def OPEN(self):
            return self.getToken(MicroLangParser.OPEN, 0)

        def pausedOpen(self):
            return self.getTypedRuleContext(MicroLangParser.PausedOpenContext,0)


        def START(self):
            return self.getToken(MicroLangParser.START, 0)

        def cooking(self):
            return self.getTypedRuleContext(MicroLangParser.CookingContext,0)


        def CANCEL(self):
            return self.getToken(MicroLangParser.CANCEL, 0)

        def getRuleIndex(self):
            return MicroLangParser.RULE_pausedClosed

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPausedClosed" ):
                listener.enterPausedClosed(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPausedClosed" ):
                listener.exitPausedClosed(self)




    def pausedClosed(self):

        localctx = MicroLangParser.PausedClosedContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_pausedClosed)
        try:
            self.state = 65
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1]:
                self.enterOuterAlt(localctx, 1)
                self.state = 60
                self.match(MicroLangParser.OPEN)
                self.state = 61
                self.pausedOpen()
                pass
            elif token in [4]:
                self.enterOuterAlt(localctx, 2)
                self.state = 62
                self.match(MicroLangParser.START)
                self.state = 63
                self.cooking()
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 3)
                self.state = 64
                self.match(MicroLangParser.CANCEL)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





