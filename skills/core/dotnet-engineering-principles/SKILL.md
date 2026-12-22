---
name: dotnet-engineering-principles
description: Apply pragmatic engineering judgment to C#/.NET implementation, review, and refactoring.
---
# Engineering Principles

## Apply when
Any implementation, code review, bug fix, refactor or design decision.

## Required approach
- Read existing code before changing it. Follow a consistent, sound local convention unless it is unsafe or materially defective.
- State the actual requirement and observable behavior before selecting a pattern.
- Prefer a small vertical slice over broad speculative refactoring.
- Separate policy from mechanism; keep domain rules out of UI components and transport controllers.
- Keep methods cohesive. Extract methods when they name a meaningful operation or isolate complexity, not merely to reduce line count.
- Make invalid states difficult to represent; validate at trust boundaries.
- Use dependency injection for replaceable infrastructure and test seams, not as a goal in itself.
- Avoid hidden global state, service locator usage, mutable static state and ambient dependencies.
- Use `IOptions<T>`/validated options for grouped configuration when appropriate; avoid scattering string-key lookups.
- Prefer structured logging with stable event context; do not interpolate messages when structured properties are useful.

## Example: explicit operation mode
```csharp
public enum ProcessMode { Insert, Edit, Delete }

public sealed record ProcessProductRequest(
    ProcessMode Mode,
    int? ProductId,
    string Name);
```

Validate mode-specific identity and fields before persistence. Do not accept arbitrary values such as `"I"`, `"E"`, `"D"` throughout the application. A legacy boundary may translate those values once into the enum.

## Example: cancellation-aware service contract
```csharp
public interface IProductService
{
    Task<ProductDto?> GetRecordAsync(int id, CancellationToken cancellationToken);
    Task<IReadOnlyList<ProductDto>> GetListAsync(ProductFilter filter, CancellationToken cancellationToken);
}
```

Avoid optional default cancellation tokens on every internal method when they hide whether cancellation is supported. Follow established public API conventions.

## Anti-patterns
- Abstraction for every class or every table.
- Catch-all exception handlers that return empty objects or success-shaped defaults.
- `Task.Run` around database/network/file I/O.
- Premature caching, pooling, microservices or distributed messaging.
- Huge service classes that combine authorization, business rules, SQL, mapping and email.

## Review checklist
Can a maintainer identify the source of truth, side effects, failure behavior, ownership, and test seam without tracing a maze of wrappers? If not, simplify or clarify.
