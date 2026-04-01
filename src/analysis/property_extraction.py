def get_pash(vBMD):
    pAsh = 0.000953 * vBMD + 0.0475
    return pAsh

def get_pwet(pAsh):
    pWet = (pAsh + 0.00478) / 0.551
    return pWet

def get_compMod(pWet):
    cMod = 2580 * pWet ** 1.34
    return cMod

def get_ultiCompStr(vBMD):
    uCompStr = vBMD * 1000 * 0.019 - 0.9
    return uCompStr

def get_compYieldSTR(vBMD):
    cYieldStr = (vBMD) ** 1.39 * 37.4
    return cYieldStr

def get_tensYieldStr(pwet):
    tYieldStr = 10 * pwet ** 1.04
    return tYieldStr

def get_yieldStrain(vBMD):
    yieldStrain = 0.73 + 0.45 * vBMD
    return yieldStrain
