---
name: aspnet-core
description: Implement ASP.NET Core APIs and backend services with explicit contracts, validation, authorization, reliability and observability.
---
# ASP.NET Core

## Inspect
Check target framework, hosting model, endpoint style, authentication, middleware order, serialization settings, OpenAPI setup, DI registrations, database provider and deployment environment.

## Endpoint responsibilities
Translate HTTP to application use cases. Keep business rules out of controllers/minimal API handlers. Use request/response DTOs, explicit status codes, consistent error contracts and server-side authorization.

## Example: minimal API endpoint
```csharp
app.MapGet("/api/products/{id:int}", async (
    int id,
    IProductService products,
    CancellationToken cancellationToken) =>
{
    var product = await products.GetRecordAsync(id, cancellationToken);
    return product is null ? Results.NotFound() : Results.Ok(product);
})
.RequireAuthorization();
```

This assumes authorization is required and the service contract exists. Add route-level policy, response metadata and validation conventions used by the project.

## Reliability
- Propagate cancellation from `HttpContext.RequestAborted` via endpoint binding.
- Set explicit outbound HTTP timeouts and use `IHttpClientFactory` for managed clients.
- Use bounded retries only for transient failures and idempotent operations; avoid retrying arbitrary POST requests.
- Validate configuration at startup where possible.
- Use Problem Details or the repository's established error envelope consistently.
- Avoid exposing exception details, SQL, stack traces or internal hostnames to clients.
- Use structured logs with correlation/trace context.

## Security
Apply authorization on server-side operations, validate ownership, rate-limit sensitive endpoints, protect uploads, and review CORS narrowly. CORS is not authentication.
