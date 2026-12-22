---
name: dotnet-maui
description: Build native .NET MAUI applications with MVVM, dependency injection, platform-aware services, secure storage and lifecycle-safe UI.
---
# .NET MAUI

## Inspect platform and target constraints
Inspect `TargetFrameworks`, workload/SDK, `MauiProgram.cs`, `App.xaml`, Shell/navigation setup, platform folders, package versions, linker/AOT settings and CI agents. Confirm which targets are required (Android, iOS, Mac Catalyst, Windows). Do not assume every target can be built on the current host.

## App structure
Use a practical separation:
- Views: XAML/page layout and user interaction.
- ViewModels: bindable state and commands; no direct platform or database implementation.
- Application services: use cases and orchestration.
- Infrastructure: HTTP, persistence, secure storage and platform adapters.
- Domain: meaningful business rules when complexity warrants it.

Use CommunityToolkit.Mvvm if already adopted or approved. Do not introduce it without checking package compatibility and project conventions.

## Example: ViewModel with CommunityToolkit.Mvvm
```csharp
public partial class ProductsViewModel(IProductService products) : ObservableObject
{
    [ObservableProperty]
    private bool isBusy;

    [ObservableProperty]
    private string? errorMessage;

    [ObservableProperty]
    private IReadOnlyList<ProductDto> items = Array.Empty<ProductDto>();

    [RelayCommand]
    private async Task LoadAsync(CancellationToken cancellationToken)
    {
        if (IsBusy) return;

        try
        {
            IsBusy = true;
            ErrorMessage = null;
            Items = await products.GetListAsync(cancellationToken);
        }
        catch (OperationCanceledException) when (cancellationToken.IsCancellationRequested)
        {
            // Navigation or caller cancelled the operation.
        }
        catch (HttpRequestException)
        {
            ErrorMessage = "Unable to connect. Check your connection and try again.";
        }
        finally
        {
            IsBusy = false;
        }
    }
}
```

The example assumes a toolkit version supporting these source generators and a service that returns a bounded list. Verify package and target compatibility. A production implementation should log unexpected exceptions through an injected logger and distinguish offline, unauthorized and server validation outcomes.

## DI registration example
```csharp
public static class MauiProgram
{
    public static MauiApp CreateMauiApp()
    {
        var builder = MauiApp.CreateBuilder();
        builder.UseMauiApp<App>();

        builder.Services.AddTransient<ProductsPage>();
        builder.Services.AddTransient<ProductsViewModel>();
        builder.Services.AddHttpClient<IProductService, ProductService>(client =>
        {
            client.BaseAddress = new Uri("https://api.example.invalid/");
            client.Timeout = TimeSpan.FromSeconds(30);
        });

        return builder.Build();
    }
}
```

The hostname is a placeholder, not a real endpoint. Do not hardcode environment-specific endpoints or secrets in production. Confirm the chosen HTTP registration extension/package is available in the target project.

## Binding and commands
- Bind controls to ViewModel properties and commands; avoid code-behind business logic.
- Keep UI thread affinity in mind. Use `MainThread`/dispatcher only when updating UI-bound state from a background callback.
- Prevent duplicate commands and expose busy/validation state.
- Do not block the UI thread with synchronous I/O or `.Wait()`.

## Navigation and lifecycle
- Use the app's established Shell/navigation model consistently.
- Pass minimal typed navigation data; avoid passing large mutable object graphs.
- Handle page appearing/disappearing and cancellation deliberately.
- Do not assume a page is destroyed when it disappears; manage subscriptions and long-running work.

## Platform services
Wrap platform-specific behavior behind interfaces when multiple platforms differ (permissions, biometrics, file picking, notifications, device features). Keep platform implementations under platform folders and register them explicitly. Avoid `#if` spread across business logic.

## Persistence and offline
Choose storage based on data sensitivity and offline requirements. Use SQLite or an established persistence layer for structured offline data; use SecureStorage for small secrets/credentials only. Design sync with stable IDs, versioning, conflict policy, idempotency and retry rules. Do not treat local data as trusted authorization evidence.

## UX and accessibility
Support safe areas, keyboard behavior, screen sizes, orientation where relevant, semantic labels, touch targets, localization, offline/error/empty states and platform conventions. Request permissions just in time and explain why.
