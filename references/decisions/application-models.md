# Choose the correct .NET UI application model

| Concern | Blazor Web App | Native .NET MAUI | MAUI Blazor Hybrid |
|---|---|---|---|
| Runtime | Server and/or browser client depending on render mode | Native .NET app | Native .NET app hosting Razor in WebView |
| UI | Razor components | XAML/native controls | Razor components in `BlazorWebView` |
| Device APIs | Browser APIs or server APIs | Platform APIs via MAUI | Platform APIs via MAUI services/interop |
| Hosting | Web server/static assets/browser | Installed app | Installed app |
| Offline | Depends on client mode/PWA design | App-defined | App-defined |
| Security boundary | Browser is untrusted; server enforces | Client is untrusted; backend enforces | Client/WebView is untrusted; backend enforces |
| Navigation | Router/browser URL | Shell/native navigation | Razor router plus native app navigation boundaries |

## Selection guide
- Choose **Blazor Web App** for browser-first experiences, URL navigation, web deployment and server/client render-mode flexibility.
- Choose **MAUI** for native platform UX and direct native controls/device integration.
- Choose **MAUI Blazor Hybrid** when a native app is required but shared Razor UI is valuable and WebView trade-offs are acceptable.
- Choose a shared backend/API when web and mobile clients need the same trusted business operations.

Do not choose Hybrid solely to avoid learning XAML, or Blazor WebAssembly solely because it is called Blazor. Evaluate platform integration, offline behavior, accessibility, performance, team skills and release channels.
