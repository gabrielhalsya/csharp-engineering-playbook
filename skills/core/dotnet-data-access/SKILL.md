---
name: dotnet-data-access
description: Implement safe, performant data access and consistent CRUD using EF Core and Dapper.
---
# Data Access: EF Core and Dapper

## Selection
- EF Core: aggregate-oriented writes, change tracking, relationships, migrations and standard LINQ queries.
- Dapper: explicit SQL, read-heavy projections, complex/reporting queries and carefully tuned paths.
- Do not introduce direct ADO.NET as the default application-level pattern. Do not use both tools for the same operation without a reason.
- Inspect provider, DB version, schema, indexes, transaction boundaries and package compatibility first.

## CRUD convention
- `GetRecordAsync`: one record.
- `GetListAsync`: filters + deterministic sort + pagination + bounded page size.
- `ProcessAsync`: Insert/Edit/Delete with an enum.
- Always scope queries by tenant/owner where applicable and enforce authorization outside client-controlled filters.

## EF Core example
```csharp
public async Task<ProductDto?> GetRecordAsync(
    int id, CancellationToken cancellationToken)
{
    return await _db.Products
        .AsNoTracking()
        .Where(x => x.Id == id)
        .Select(x => new ProductDto(x.Id, x.Name, x.IsActive))
        .SingleOrDefaultAsync(cancellationToken);
}
```

Project directly to DTO for read-only endpoints; avoid loading full entity graphs unnecessarily. `AsNoTracking` is appropriate for read-only queries, not a universal rule for tracked updates.

## Dapper example
```csharp
const string sql = """
    SELECT Id, Name, IsActive
    FROM dbo.Product
    WHERE Id = @Id;
    """;

var command = new CommandDefinition(
    sql,
    new { Id = id },
    commandTimeout: _options.CommandTimeoutSeconds,
    cancellationToken: cancellationToken);

var product = await connection.QuerySingleOrDefaultAsync<ProductDto>(command);
```

Use parameters, explicit projection, bounded timeouts and cancellation. Never concatenate user input into SQL identifiers or predicates. Dynamic sort columns require an allowlist.

## Process mode example
```csharp
public enum ProcessMode { Insert, Edit, Delete }

public async Task ProcessAsync(
    ProcessProductRequest request,
    CancellationToken cancellationToken)
{
    switch (request.Mode)
    {
        case ProcessMode.Insert:
            // Validate insert fields; create entity.
            break;
        case ProcessMode.Edit:
            // Require identity; load tracked entity; validate state.
            break;
        case ProcessMode.Delete:
            // Require identity; enforce delete policy.
            break;
        default:
            throw new ArgumentOutOfRangeException(nameof(request.Mode));
    }

    await _db.SaveChangesAsync(cancellationToken);
}
```

The body is intentionally abbreviated: complete implementation must include authorization, field validation, concurrency handling and entity rules.

## Transactions and concurrency
- Use one transaction for a logical multi-write unit that must commit atomically.
- EF Core `SaveChanges` is transactional for supported relational providers when it performs multiple changes; understand provider behavior.
- Use optimistic concurrency tokens where simultaneous edits are possible; translate conflicts into a clear user outcome.
- Avoid holding transactions open across network calls or user interaction.
- Never retry non-idempotent writes blindly.

## List query requirements
- Stable ordering with a unique tie-breaker.
- Maximum page size and validated page index/size.
- Filter allowlists and parameterization.
- Avoid returning unbounded collections.
- Consider keyset pagination for large/changing datasets.

## Diagnostics
Inspect generated SQL/query plans for performance issues. Watch N+1 queries, cartesian explosion, over-fetching, missing indexes, connection lifetime and pool exhaustion. Do not optimize based only on intuition.
