---
name: dotnet-quality-testing
description: Test and verify .NET changes proportionately, including platform-specific MAUI and Blazor behavior.
---
# Quality, Testing and Delivery

## Test layers
- Unit tests: deterministic business rules and transformations.
- Integration tests: database/provider behavior, HTTP contracts, serialization and DI composition.
- Component/UI tests: rendering, validation, event behavior and state transitions where tooling exists.
- End-to-end/manual tests: platform permissions, native navigation, WebView behavior, device lifecycle and real deployment configuration.

Do not mock every dependency. Prefer testing observable behavior at the appropriate boundary.

## Example: service unit test shape
```csharp
[Fact]
public async Task GetRecordAsync_ReturnsNull_WhenProductDoesNotExist()
{
    var repository = new FakeProductRepository(product: null);
    var service = new ProductService(repository);

    var result = await service.GetRecordAsync(42, CancellationToken.None);

    Assert.Null(result);
}
```

Use the test framework already adopted by the repository. The fake shown here is illustrative; do not create a mocking framework dependency solely for a simple test.

## Verification
- Inspect changed files and diff.
- Run formatting/analyzers if configured.
- Build the narrowest affected project/target.
- Run relevant unit/integration tests.
- For multi-target MAUI, report each target actually built. A Windows build does not verify Android/iOS behavior.
- For Blazor, test the actual render mode and hosting model; a component unit test does not prove authentication or prerender behavior.
- Record commands and exact outcomes. Never say “tested” when only code was inspected.

## Operational readiness
Review configuration binding/validation, health checks where applicable, logs/metrics/traces, timeouts, retries, deployment slots/migrations, rollback and data compatibility. Retries must be bounded and safe for the operation's idempotency.
