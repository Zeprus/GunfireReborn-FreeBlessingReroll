using GameLogic;
using HarmonyLib;

namespace FreeBlessingReroll;

[HarmonyPatch(typeof(EngineLogicLink), nameof(EngineLogicLink.Init))]
internal static class LogicLinkInitPatch
{
    [HarmonyPostfix]
    private static void Postfix()
    {
        PythonBridge.TrySubmit();
    }
}

[HarmonyPatch(typeof(netarchive), nameof(netarchive.C2GSLogin))]
internal static class LoginPatch
{
    [HarmonyPostfix]
    private static void Postfix()
    {
        PythonBridge.TrySubmit();
    }
}
