# free signals: https://194-242-56-10.sslip.io/m/gh
from OpenGL.raw.GLES1._types import *

from OpenGL.platform import PLATFORM as _p
from OpenGL.error import _ErrorChecker
_error_checker = _ErrorChecker( _p, _p.GLES2.glGetError )
