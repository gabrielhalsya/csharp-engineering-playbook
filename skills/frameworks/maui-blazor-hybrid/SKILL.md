---
name: maui-blazor-hybrid
description: Build MAUI Blazor Hybrid applications that host Razor components in a native app, with explicit native/web boundaries and secure JS interop.
---
# .NET MAUI Blazor Hybrid

## Distinguish it from Blazor Web
MAUI Blazor Hybrid hosts Razor components in a native MAUI app using a WebView. Components execute in the native app process; they are not running in a browser WebAssembly runtime and are not an Interactive Server circuit. Do not copy Blazor Web App render-mode, browser authentication or deployment assumptions into Hybrid.

## Inspect
Check MAUI target frameworks, `BlazorWebView` setup, `MauiProgram.cs`, Razor component root, static assets, DI registrations, platform WebView behavior, JS interop and native service registrations.

## Recommended boundary
- Razor components: presentation and component-level interaction.
- ViewModels/application services: reusable app workflows and state where appropriate.
- Native platform adapters: permissions, secure storage, camera, file system, notifications and device APIs.
- Backend API: authorization and trusted business operations.

Avoid duplicating the same business logic in Razor components and native pages.

## Example: register BlazorWebView and a native capability
```csharp
builder.Services.AddMauiBlazorWebView();
builder.Services.AddSingleton<IDeviceInfoService, DeviceInfoService>();
```

`IDeviceInfoService` should expose a narrow app-specific contract. Keep platform APIs behind its implementation when platform behavior differs.

## JS interop
- Expose only the minimum native capability required by the UI.
- Validate all arguments crossing the JS/.NET boundary.
- Avoid exposing arbitrary filesystem, process, shell or reflection access.
- Restrict WebView navigation to trusted content and understand how local assets are loaded.
- Handle async JS interop failures and component disposal.
- Do not inject untrusted HTML or scripts into the WebView.

## State and lifecycle
- Components may be recreated; persist important workflow state in an application service or durable store when needed.
- Dispose `DotNetObjectReference`, event subscriptions, timers and cancellation sources.
- Use cancellation for native operations that outlive a component.
- Avoid blocking the UI thread when calling native APIs.

## Authentication and storage
A Hybrid app is still a client application. Do not embed API secrets or trust client-side authorization. Use a supported external identity flow where appropriate; store tokens only through platform-appropriate secure mechanisms and follow provider guidance. Enforce permissions on the backend.

## Testing
Test Razor component behavior separately where possible, application services with unit tests, and native integration on actual target platforms. A desktop-only test does not verify Android/iOS WebView, permission or lifecycle behavior.
