# EF Core read query example

Context: relational EF Core project; `Product` entity and `ProductDto` exist; read-only query.

```csharp
public async Task<ProductDto?> GetRecordAsync(
    int id,
    CancellationToken cancellationToken)
{
    return await _dbContext.Products
        .AsNoTracking()
        .Where(product => product.Id == id)
        .Select(product => new ProductDto(
            product.Id,
            product.Name,
            product.IsActive))
        .SingleOrDefaultAsync(cancellationToken);
}
```

Why: projection avoids loading unused columns/entities; no-tracking avoids change-tracker overhead for this read-only path. Confirm generated SQL and indexes for performance-sensitive queries.
