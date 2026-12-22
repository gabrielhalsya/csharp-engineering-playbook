---
name: dotnet-architecture-design
description: Design maintainable .NET boundaries and apply SOLID and patterns only when they solve a real problem.
---
# Architecture and Design

## Choose boundaries from change and ownership
Separate code when responsibilities change for different reasons, dependencies have different lifetimes, side effects need isolation, or independent testing is valuable. A small application may use feature folders and a few services without formal Clean Architecture projects.

## Practical dependency direction
- UI depends on application-facing contracts, not database implementations.
- Controllers/endpoints translate HTTP to application calls; they do not own business rules.
- Application services coordinate use cases and enforce business policy.
- Infrastructure implements persistence, messaging and external integrations.
- Domain model owns meaningful invariants when the domain warrants it.

Do not create a domain layer full of anemic pass-through classes for simple CRUD.

## SOLID in practice
- SRP: one reason to change, not one method per class.
- OCP: use extension points when variation is expected; do not build plugin systems for hypothetical futures.
- LSP: implementations must preserve the behavioral contract, including failure and cancellation semantics.
- ISP: clients should depend on focused capabilities, not giant service interfaces.
- DIP: high-level policy should not depend directly on unstable infrastructure details.

## Example: application contract + infrastructure implementation
```csharp
public interface IProductRepository
{
    Task<Product?> GetByIdAsync(int id, CancellationToken cancellationToken);
}

public sealed class GetProductHandler(IProductRepository repository)
{
    public async Task<ProductDto?> HandleAsync(
        int id, CancellationToken cancellationToken)
    {
        var product = await repository.GetByIdAsync(id, cancellationToken);
        return product is null
            ? null
            : new ProductDto(product.Id, product.Name);
    }
}
```

This is a useful boundary if the use case has policy or multiple consumers. For a tiny app, a single application service may be simpler. Do not add a handler framework just to host this method.

## Pattern selection
- Strategy: real interchangeable algorithms.
- Adapter: isolate an external or legacy interface.
- Decorator: add cross-cutting behavior around a stable contract.
- Factory: construction depends on meaningful runtime choices.
- Unit of Work: use EF Core's `DbContext` transaction/change tracking capabilities unless a separate abstraction solves a real issue.
- Repository: use for domain-oriented persistence or a meaningful query boundary; do not blindly wrap every EF `DbSet` with generic CRUD.

## Red flags
Circular dependencies, pass-through layers, giant interfaces, static service locators, business rules in controllers/components, and abstractions that merely rename a dependency.
