---
name: blazor-web
description: Build modern Blazor Web Apps and components, selecting render modes, state, forms and security based on the actual hosting model.
---
# Modern Blazor Web Apps

## Identify the hosting model first
Inspect project SDK, package references, `Program.cs`, `App.razor`, `Routes.razor`, render mode declarations and deployment topology. Determine whether this is a Blazor Web App using static SSR, Interactive Server, Interactive WebAssembly or Interactive Auto, or a legacy Blazor Server/WASM project. Do not mix setup instructions across models.

## Render-mode decisions
- Static SSR: content-first pages and forms that do not require ongoing client interactivity.
- Interactive Server: interactive UI with server-managed execution; account for SignalR connection, server memory, latency and scale-out.
- Interactive WebAssembly: client-side execution and API-based data access; treat all client code/configuration as public and enforce security on the server.
- Interactive Auto: use only when the app is designed and configured for both server and client execution; understand that state and services differ across environments.

Render modes affect dependency injection, prerendering, authentication, state persistence and where code executes. Never assume a service registered on the server is available in WebAssembly.

## Component design
- Keep components focused on presentation and interaction orchestration.
- Move business rules and reusable use cases into services.
- Use typed parameters and `EventCallback<T>` for parent-child communication.
- Avoid mutable shared component state unless ownership and synchronization are clear.
- Use cascading values only for genuinely cross-cutting contextual state.
- Dispose subscriptions and cancellation sources; avoid fire-and-forget tasks without observed failures.

## Example: typed component contract
```razor
<!-- ProductRow.razor -->
<div class="product-row">
    <span>@Product.Name</span>
    <button type="button" @onclick="() => OnSelect.InvokeAsync(Product.Id)">
        Select
    </button>
</div>

@code {
    [Parameter, EditorRequired]
    public ProductDto Product { get; set; } = default!;

    [Parameter]
    public EventCallback<int> OnSelect { get; set; }
}
```

The parent owns the selected product state. The child emits an intent; it should not reach into parent state or persistence.

## Forms and validation
Use `EditForm`, a typed input model, `DataAnnotationsValidator` or the project's chosen validation approach, `ValidationSummary` and field messages. Server-side validation remains mandatory. Preserve form values after recoverable errors.

## Async lifecycle and stale requests
- Use `OnParametersSetAsync` when work depends on parameters; avoid repeating loads unnecessarily.
- Use cancellation/request identity when parameter changes can overlap.
- Handle loading, empty, error and loaded states explicitly.
- Do not call `StateHasChanged` unnecessarily; framework event/lifecycle handling already triggers rendering in common cases.
- Dispose timers, subscriptions and cancellation sources.

## Authentication and security
The render mode determines where code runs, but it does not replace server authorization. Never put secrets or privileged business logic in WebAssembly. Use server-side authorization for every protected operation. Review prerendering and persisted state for accidental disclosure.

## Performance
Avoid huge component trees, excessive cascading state, repeated expensive work during rendering and unbounded result sets. Use virtualization only when it solves a measured/known rendering problem. Do not make components static solely to chase micro-optimizations.
