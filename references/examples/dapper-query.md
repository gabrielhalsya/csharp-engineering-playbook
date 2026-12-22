# Dapper parameterized query example

Context: Dapper and a provider-compatible `DbConnection` are already configured and owned by the caller/factory.

```csharp
const string sql = """
    SELECT Id, Name, IsActive
    FROM dbo.Product
    WHERE Id = @Id;
    """;

var command = new CommandDefinition(
    sql,
    new { Id = id },
    commandTimeout: options.CommandTimeoutSeconds,
    cancellationToken: cancellationToken);

var result = await connection.QuerySingleOrDefaultAsync<ProductDto>(command);
```

Use parameters for values. If a sort column is dynamic, map a validated enum to a hard-coded SQL fragment; SQL parameters cannot parameterize identifiers.
