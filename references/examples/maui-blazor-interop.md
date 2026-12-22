# MAUI Blazor Hybrid interop boundary

Prefer a typed .NET service injected into Razor components over broad JavaScript access to native capabilities.

```csharp
public interface IDeviceInfoService
{
    string GetModel();
}

public sealed class DeviceInfoService : IDeviceInfoService
{
    public string GetModel() => DeviceInfo.Model;
}
```

Register in `MauiProgram`:

```csharp
builder.Services.AddSingleton<IDeviceInfoService, DeviceInfoService>();
```

Inject into a Razor component:

```razor
@inject IDeviceInfoService DeviceInfo
<p>Device: @DeviceInfo.GetModel()</p>
```

For sensitive capabilities, do not return secrets or unrestricted handles. Add permission checks and platform-specific implementations where necessary. The sample only reads a non-sensitive device model.
