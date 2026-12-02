# Advent of Code 2026

Solutions for [Advent of Code 2026](https://adventofcode.com/2026) challenges implemented in Python.

## Project Structure

```
AOC2026/
├── main.py           # Main entry point to run solutions
├── README.md         # This file
├── .gitignore        # Git ignore rules
├── days/             # Solution files for each day
│   ├── __init__.py
│   ├── day1.py       # Day 1 solutions (part1 and part2)
│   └── ...          # Additional days will be added here
└── input/            # Input files for each challenge
    ├── __init__.py
    ├── inputD1.txt   # Input for Day 1
    ├── test.txt      # Test input
    └── ...          # Additional input files
```

## Getting Started

### Prerequisites

- Python 3.8+
- pip (Python package manager)

### Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/AOC2026.git
   cd AOC2026
   ```

2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies (if any):
   ```bash
   pip install -r requirements.txt  # If a requirements.txt exists
   ```

## Usage

### Running Solutions

To run the solution for a specific day, modify the `main.py` file to import and call the desired day's functions:

```python
# Example: Run Day 1 Part 2
from days import day1
print(day1.part2())
```

Then execute:
```bash
python main.py
```

### Adding New Days

1. Create a new file in the `days/` directory following the pattern `dayN.py` (e.g., `day2.py`)
2. Implement `part1()` and `part2()` functions
3. Add the corresponding input file in the `input/` directory
4. Update `main.py` to import and test your new day

### Template for New Days

```python
# days/dayN.py

def part1():
    """Solution for Part 1 of Day N"""
    # Your implementation here
    pass

def part2():
    """Solution for Part 2 of Day N"""
    # Your implementation here
    pass
```

## Current Progress

- [x] Day 1: Part 1 ✅
- [x] Day 1: Part 2 ✅
- [ ] Day 2: Part 1
- [ ] Day 2: Part 2
- [ ] Day 3: Part 1
- [ ] Day 3: Part 2
- [ ] ...

## Day 1 Solution

The Day 1 solution (`days/day1.py`) implements:
- **Part 1**: Calculates the product of the top 3 most common inventory values
- **Part 2**: Calculates the product of the bottom 3 most common inventory values

Both parts use the same input file (`input/inputD1.txt`) and demonstrate:
- File reading using `pkg_resources.resource_stream`
- Data processing with list comprehensions
- Frequency counting with `collections.Counter`
- Reduction with `functools.reduce`

## Input Files

Input files are stored in the `input/` directory. Each day should have its own input file named according to the pattern `inputD{N}.txt` where N is the day number.

**Important**: Never commit actual Advent of Code input files to public repositories, as they are unique to each user. The `.gitignore` is configured to allow input files, but consider using placeholder or test data for public sharing.

## Testing

Test inputs can be added to `input/test.txt` and referenced in the solution files by uncommenting the test file lines.

## Best Practices

1. **Code Organization**: Keep each day's solution self-contained in its own file
2. **Documentation**: Add comments explaining your approach and any optimizations
3. **Testing**: Test with both example inputs and actual inputs
4. **Performance**: Optimize solutions for larger inputs when needed
5. **Readability**: Write clean, readable code with meaningful variable names

## Resources

- [Advent of Code Official Website](https://adventofcode.com/2026)
- [Advent of Code Subreddit](https://www.reddit.com/r/adventofcode/)
- [Python Documentation](https://docs.python.org/3/)

## License

This project is private and intended for personal use in solving Advent of Code challenges.

## Contributing

This is a personal project, but contributions in the form of suggestions or improvements are welcome. Please open an issue or pull request with your proposed changes.

---

*Happy Coding! 🎄*

---

*Note: This README was AI-generated.* 
