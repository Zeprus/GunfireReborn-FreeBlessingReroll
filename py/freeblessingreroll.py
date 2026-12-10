import sys


def _patch_module(module,
                  _costflag="_freeblessingreroll_cost_installed",
                  _countflag="_freeblessingreroll_count_installed"):
    try:
        cls = getattr(module, "CBenedictionNPC", None)
        if cls is None:
            return False

        if not getattr(cls, _costflag, False):
            def _zero_refresh_cost(self, oHero):
                return 0

            cls.GetRefreshCost = _zero_refresh_cost
            setattr(cls, _costflag, True)

        if not getattr(cls, _countflag, False):
            original_query = cls.Query

            def _uncounted_refresh_query(self, key, default,
                                         _original=original_query):
                if key == "HeroRefreshTimes":
                    return {}
                return _original(self, key, default)

            cls.Query = _uncounted_refresh_query
            setattr(cls, _countflag, True)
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
