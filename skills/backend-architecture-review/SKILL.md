---
name: backend-architecture-review
description: Backend architecture analysis covering data models, access boundaries, migrations, caching and queues.
---

# Backend Architecture Review

## Design questions

1. **What data does this produce?**
   List every field written to DB, cache, queue, or external service. If uncertain, name the candidate tables/stores.

2. **Where does data come from and where does it go?**
   Trace the full path: caller → this service → downstream. Name each hop.

3. **Who can access this data?**
   Which roles/users are allowed to read and write. What happens if an unauthenticated or low-privilege request arrives.

4. **Can concurrent requests conflict?**
   Two users hitting the endpoint simultaneously — do they race on the same row, queue message, or cache key? If yes, what's the isolation strategy (DB transaction, lock, queue dedup).

5. **What's the failure mode and cleanup?**
   If this operation fails halfway through, what state is left behind? Is it safe to retry? Will anything be orphaned?

## Architecture choices

- **DB schema**: new table / new column / existing table. Migration risk?
- **Caching**: what is cached, TTL, invalidation trigger.
- **Queue/async**: is this sync or async? If async, who reads the result and when?
- **Permission model**: row-level, role-level, or resource ownership check — state which.
