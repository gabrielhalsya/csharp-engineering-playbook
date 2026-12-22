# Blazor form pattern

```razor
@page "/products/new"
@inject IProductService ProductService
@inject NavigationManager Navigation

<EditForm Model="_model" OnValidSubmit="SaveAsync">
    <DataAnnotationsValidator />
    <ValidationSummary />

    <label for="product-name">Name</label>
    <InputText id="product-name" @bind-Value="_model.Name" />
    <ValidationMessage For="() => _model.Name" />

    <button type="submit" disabled="_saving">@(_saving ? "Saving…" : "Save")</button>
</EditForm>

@if (_error is not null)
{
    <p role="alert">@_error</p>
}

@code {
    private readonly CreateProductRequest _model = new();
    private bool _saving;
    private string? _error;

    private async Task SaveAsync()
    {
        if (_saving) return;
        _saving = true;
        _error = null;
        try
        {
            await ProductService.CreateAsync(_model, CancellationToken.None);
            Navigation.NavigateTo("/products");
        }
        catch (ValidationException ex)
        {
            _error = ex.Message;
        }
        catch (HttpRequestException)
        {
            _error = "The service is unavailable. Try again.";
        }
        finally
        {
            _saving = false;
        }
    }
}
```

Adapt exception contracts to the service. Do not expose raw exception messages from untrusted infrastructure to end users. The DTO should have server-side validation too. Add antiforgery/authentication according to the actual hosting and endpoint model.
