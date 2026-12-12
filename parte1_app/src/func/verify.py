SYMBOLS = {2: "01", 8: "01234567", 10: "0123456789", 16: "0123456789ABCDEF"}

class verify:
    @staticmethod
    def invalidSymbol(n: str, base: int):
        # first symbol of n that does not belong to the base (None if all do)
        for symbol in n.strip().upper():
            if symbol not in SYMBOLS[base]:
                return symbol
        return None

    @staticmethod
    def verifyNumType(n: str , base: int) -> bool:
        cleanNum = n.strip()
        return cleanNum != "" and verify.invalidSymbol(cleanNum,base) is None

    @staticmethod
    def verifyNoNegOrDec(n:str) -> bool:
        cleanNum = n.strip()
        if ('-' in cleanNum or '.' in cleanNum):
            return False
        else:
            return True
        




