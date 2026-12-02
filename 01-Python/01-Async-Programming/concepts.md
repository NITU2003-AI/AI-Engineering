# Asynchronous Programming

## 1. What is Asynchronous Programming?

Asynchronous programming allows a program to handle multiple operations efficiently without blocking execution while waiting for operations such as API requests, database queries, or network communication.

### Why is it important in AI Engineering?

- Handling multiple LLM API requests.
- Communicating with external APIs.
- Managing database operations.
- Supporting multiple chatbot users.
- Building efficient AI agents.

## 2. Synchronous vs Asynchronous Programming

### Synchronous Programming
- Executes tasks sequentially.
- Each task waits for the previous task to finish.
- Can cause unnecessary waiting during I/O operations.

### Asynchronous Programming
- Allows multiple tasks to make progress concurrently.
- Suspends tasks while waiting for asynchronous operations.
- Improves efficiency for I/O-bound workloads.

## 3. Event Loop

The event loop manages and schedules asynchronous tasks.

Its responsibilities include:
- Scheduling coroutines.
- Managing task execution.
- Switching between tasks when they are waiting.
- Resuming tasks when awaited operations are ready.

## 4. Coroutines

A coroutine is an asynchronous function defined using `async def`.

It can suspend execution using `await` and resume later.

## 5. Important Python Keywords

| Keyword | Purpose |
|---|---|
| async | Defines an asynchronous function |
| await | Suspends the current coroutine until an awaitable completes |
| asyncio | Python asynchronous programming library |
| gather() | Runs multiple awaitables concurrently |

## 6. Real-world Applications

- LLM API communication.
- AI chatbot applications.
- Concurrent data retrieval.
- AI agent workflows.

## Learning Progress

- [x] Asynchronous programming fundamentals
- [x] Synchronous vs asynchronous
- [x] Event loop fundamentals
- [x] Coroutine fundamentals
- [ ] Practical implementation
- [ ] Exercises
- [ ] Mini-project