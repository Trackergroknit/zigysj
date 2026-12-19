# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from OpenGL.platform import PLATFORM as _p
from OpenGL.error import _ErrorChecker
if _ErrorChecker:
    _error_checker = _ErrorChecker( _p, getattr(_p.GLES3,'glGetError',None) )
else:
    _error_checker = None

