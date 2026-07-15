# Password Strength Checker (Multithreaded)

Small Python script that runs strength checks on several passwords at once instead of one by one, using the `threading` module. Every password gets scored on 5 basic checks — length, uppercase, lowercase, digits, and special characters — and then gets labeled Strong, Medium, or Weak.

## What it does

- Spins up a separate thread for each password so all of them get checked in parallel
- Grades each one out of 5 points based on these checks:
  - length >= 8
  - has an uppercase letter
  - has a lowercase letter
  - has a digit
  - has a special/non-alphanumeric character
- Prints the result for each password as soon as its thread finishes

## Scoring

| Score | Rating |
|-------|--------|
| 5/5   | Strong |
| 3-4   | Medium |
| 0-2   | Weak   |

## Example run

```
admin -> Weak
Admin123 -> Medium
Admin@123 -> Strong
123456 -> Weak
Hello@12 -> Strong
```

## Notes

Since threads run independently, the print order in your terminal might not exactly match the order of the password list — that's expected with threading.
