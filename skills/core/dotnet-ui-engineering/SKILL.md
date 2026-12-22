---
name: dotnet-ui-engineering
description: Build predictable, accessible, resilient UI state and form workflows across Blazor and MAUI.
---
# UI Engineering

## Model explicit states
Most data-driven screens need Loading, Loaded, Empty, Error and Submitting states. Do not use a single `isLoading` flag to represent unrelated operations. Define transitions and prevent invalid transitions.

## Example: prevent duplicate submit
```csharp
private bool _isSubmitting;

private async Task SaveAsync()
{
    if (_isSubmitting) return;

    try
    {
        _isSubmitting = true;
        await SaveCoreAsync();
    }
    finally
    {
        _isSubmitting = false;
    }
}
```

In real UI code, also expose the state to the UI, handle validation and expected failures, and ensure component/page lifetime cancellation is respected.

## Forms
- Bind to an input model, not directly to a persistence entity.
- Validate client-side for feedback and server-side for enforcement.
- Show field-level errors and a form-level summary when useful.
- Preserve user input after recoverable failures.
- Disable or guard duplicate submission without making the form inaccessible.
- Confirm destructive actions and communicate irreversible effects.

## UX and accessibility
- Every interactive control needs a meaningful label/name and keyboard/screen-reader behavior.
- Do not communicate status by color alone.
- Provide loading feedback, empty-state guidance, retry actions and useful error messages.
- Preserve focus sensibly after dialogs, navigation and validation.
- Handle small screens, scaling, long text and localization.

## Async UI race conditions
Cancel work when a view is disposed or its input changes where appropriate. Use request identity/version checks when older responses could overwrite newer results. Do not update disposed components.
