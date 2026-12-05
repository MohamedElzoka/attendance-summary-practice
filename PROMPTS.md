# Prompts used

These are the actual prompts given to the AI coding assistant while building
this module, in order. The assistant used was an LLM chat assistant (see the
critique for why this does not say "GitHub Copilot").

1. > Here is a specification for a small Python module: it reads a CSV file of
   > attendance records (student_id, date, status) and prints a per-student
   > summary with sessions attended, attendance rate, and a below-75% warning
   > flag. Statuses are present/absent/late/excused; present and late count as
   > attended. Write the module.

2. > Do it with the Python standard library only, no pandas.

3. > Split the parsing/summarizing logic into a function separate from the
   > command-line entry point so I can test it.

4. > The status values in my CSV are not consistently capitalized ("Present",
   > "LATE"). Your comparison misses those. Fix it.

5. > My CSV export sometimes contains the same student+date row twice. Count
   > each session once.

6. > Handle an empty CSV (header only) gracefully instead of crashing.

Notes: prompts 1-3 produced the first working version; prompts 4-6 are the
fixes driven by testing, described in the critique.
