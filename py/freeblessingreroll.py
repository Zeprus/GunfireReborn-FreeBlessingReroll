import sys


def _patch_module(module,
                  _costflag="_freeblessingreroll_cost_installed",
                  _limitflag="_freeblessingreroll_limit_installed",
                  _limit=999999):
    try:
        cls = getattr(module, "CBenedictionNPC", None)
        if cls is None:
            return False

        if not getattr(cls, _costflag, False):
            def _zero_refresh_cost(self, oHero):
                return 0

            cls.GetRefreshCost = _zero_refresh_cost
            setattr(cls, _costflag, True)

        if not getattr(cls, _limitflag, False):
            original_set_refresh_times = cls.SetRefreshTimes

            def _huge_refresh_times(self, iTimes,
                                    _original=original_set_refresh_times,
                                    _limit=_limit):
                if iTimes > 0:
                    iTimes = _limit
                return _original(self, iTimes)

            cls.SetRefreshTimes = _huge_refresh_times
            setattr(cls, _limitflag, True)
        return True
    except Exception:
        return False


def _install_import_hook(_patch=_patch_module,
                         _target="cl_npc.benedictionnpc",
                         _hookflag="_freeblessingreroll_import_hook",
                         _sys=sys):
    try:
        import builtins
        if getattr(builtins, _hookflag, None):
            return
        original_import = builtins.__import__

        def _import_hook(name, globals=None, locals=None, fromlist=(), level=0,
                         _original=original_import, _builtins=builtins,
                         _patch=_patch, _target=_target, _hookflag=_hookflag,
                         _sys=_sys):
            result = _original(name, globals, locals, fromlist, level)
            try:
                module = _sys.modules.get(_target)
                if module is not None and _patch(module):
                    marker = getattr(_builtins, _hookflag, None)
                    if getattr(_builtins, "__import__", None) is marker:
                        _builtins.__import__ = _original
                        setattr(_builtins, _hookflag, False)
            except Exception:
                pass
            return result

        builtins.__import__ = _import_hook
        setattr(builtins, _hookflag, _import_hook)
    except Exception:
        pass


if not _patch_module(sys.modules.get("cl_npc.benedictionnpc")):
    _install_import_hook()
