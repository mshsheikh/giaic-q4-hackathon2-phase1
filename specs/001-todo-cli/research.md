# Research: Todo CLI App

## Technical Decisions and Rationale

### Decision: File-based Persistence vs. Pure In-Memory
**Rationale**: While the constitution specifies "in-memory storage" and "no persistent storage in Phase I", the implementation requires file persistence to maintain functionality between separate CLI command executions. Without file persistence, a user couldn't add a task with `todo add "task"` and then view it with `todo view` in a separate command execution.

**Alternatives considered**:
1. Pure in-memory (data lost between commands) - Rejected because it would make the CLI application non-functional for real usage
2. Database storage - Rejected because it violates the constraint of using only standard library
3. File-based persistence (JSON) - Chosen because it provides necessary functionality while using only standard library modules

### Decision: CLI Framework
**Rationale**: Use Python's built-in `argparse` module as specified in the constitution.

**Alternatives considered**:
1. argparse (standard library) - Chosen as required by constitution
2. click library - Rejected because constitution requires standard library only
3. sys.argv directly - Rejected because argparse provides better argument parsing and help generation

### Decision: Data Storage Format
**Rationale**: Use JSON format for file-based persistence because it's human-readable, easily parsed by Python's standard library, and provides a clean structure for the task data.

**Alternatives considered**:
1. JSON format - Chosen for readability and standard library support
2. CSV format - Rejected because JSON better handles complex data structures
3. Plain text - Rejected because it's harder to parse and maintain structured data

### Decision: Application Architecture
**Rationale**: Implement a class-based architecture with separate methods for each feature to maintain modularity and separation of concerns as specified in the constitution.

**Alternatives considered**:
1. Class-based with methods per feature - Chosen for modularity as required
2. Procedural approach - Rejected because it would not meet modularity requirements
3. Function-based modules - Rejected because class approach provides better encapsulation of state