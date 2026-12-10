using System;
using System.IO;
using System.Reflection;
using GameLogic;

namespace FreeBlessingReroll;

internal static class PythonBridge
{
    private const string EntryPoint = "cl_interface.UpdateLogicScriptByteCode";
    private const string ResourceName = "FreeBlessingRerollPayload.bin";

    private static string? callArg;

    internal static bool TrySubmit()
    {
        try
        {
            if (!IsReady())
                return false;
            EngineLogicLink.CallPyFunc(EntryPoint, GetCallArg());
            Plugin.Log.LogDebug("blessing reroll payload submitted to logic vm");
            return true;
        }
        catch (Exception e)
        {
            Plugin.Log.LogWarning($"blessing reroll payload submit failed: {e.Message}");
            return false;
        }
    }

    private static bool IsReady()
    {
        try
        {
            var iface = EngineLogicLink.Interface;
            var link = EngineLogicLink.LogicLink;
            return iface != null && iface.Pointer != IntPtr.Zero
                && link != null && link.Pointer != IntPtr.Zero;
        }
        catch
        {
            return false;
        }
    }

    private static string GetCallArg()
    {
        if (callArg is null)
        {
            using var stream = Assembly.GetExecutingAssembly().GetManifestResourceStream(ResourceName)
                ?? throw new FileNotFoundException("embedded blessing reroll payload missing");
            using var memory = new MemoryStream();
            stream.CopyTo(memory);
            callArg = "[\"" + Convert.ToBase64String(memory.ToArray()) + "\"]";
        }
        return callArg;
    }
}
