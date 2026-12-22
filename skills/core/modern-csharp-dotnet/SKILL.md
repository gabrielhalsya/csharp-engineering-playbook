---
name: modern-csharp-dotnet
description: Write idiomatic C# against the repository's actual SDK, target framework, language version and runtime constraints.
---
# Modern C# and .NET

## Inspect first
Read `global.json`, target frameworks, SDK, `LangVersion`, nullable settings, package references and analyzers. A multi-target project may need conditional code. Do not silently upgrade the target or use APIs unavailable to it.

## Practices
- Enable and respect nullable reference types where the project supports them. Model optional values accurately; avoid null-forgiving operators as a routine escape hatch.
- Prefer `record` for value-like immutable data contracts when semantics fit; use classes for identity and mutable lifecycle where appropriate.
- Use pattern matching and modern syntax only when supported and clearer than conventional code.
- Use `ArgumentNullException.ThrowIfNull` and newer BCL helpers only after checking target compatibility.
- Dispose owned `IDisposable`/`IAsyncDisposable` resources. Do not dispose injected dependencies unless ownership is explicit.
- Use `ConfigureAwait(false)` according to application/library context and project convention; do not apply mechanically to UI code.
- Avoid `.Result`, `.Wait()` and sync-over-async.
- Use `TimeProvider` for testable time-dependent logic when available on the target or through a compatible abstraction.
- Prefer `System.Text.Json` with explicit serialization contracts and safe options; inspect polymorphism/versioning requirements.

## Example: result contract without exception-driven validation
```csharp
public sealed record ValidationIssue(string Code, string Message);

public sealed record OperationResult<T>(
    bool Succeeded,
    T? Value,
    IReadOnlyList<ValidationIssue> Errors)
{
    public static OperationResult<T> Success(T value) =>
        new(true, value, Array.Empty<ValidationIssue>());

    public static OperationResult<T> Failure(params ValidationIssue[] errors) =>
        new(false, default, errors);
}
```

Use a result type for expected business outcomes. Do not convert infrastructure faults (database unavailable, unexpected bugs) into ordinary validation results.

## Async example
```csharp
public async Task<ProductDto?> GetRecordAsync(
    int id, CancellationToken cancellationToken)
{
    if (id <= 0) return null;

    return await _repository.GetRecordAsync(id, cancellationToken);
}
```

The example assumes a missing/invalid ID is represented as not found; adapt the contract if the application distinguishes invalid input from absence.

## Avoid
- `async void` except framework-required event handlers.
- Broad use of `dynamic` or reflection where static types suffice.
- `DateTime.Now` in domain logic when time-zone or testability matters; use UTC/explicit time source.
- Unbounded `Task.WhenAll` over user-controlled collections.
- Premature use of `Span<T>`, pooling or unsafe code without measured need.
