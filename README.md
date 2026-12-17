# Professor Assistant 1.0

A small Python program that helps a professor create exams from a question bank.
It picks random question-answer pairs and saves them to a new exam file.

**Author:** Ghimire Sachin

## Features

- Reads a question bank text file
- Randomly picks the number of questions you ask for, using `random.randint`
- Never repeats a question in the same exam
- Checks every input (Yes/No, file path, number of questions, save path)
- Will not overwrite your question bank by accident
- Lets you create as many exams as you want in one run

## Project structure

```
professor-assistant/
├── assistant.py            # the program
├── data/
│   └── question_bank.txt   # question bank (about 100 questions)
├── examples/
│   └── midterm.txt         # example of an exam the program created
├── .gitignore
└── README.md
```

## Question bank format

Each question is on one line and its answer is on the next line.
Blank lines are ignored.

```
IBM stands for__?
International Business Machines
The first web browser is__?
Mosaic
```

## How to run

You need Python 3.6 or newer. No extra libraries are needed.

```bash
python assistant.py
```

Then follow the prompts:

1. Enter your name
2. Type `Yes` to create an exam
3. Enter the path to the question bank, for example `data/question_bank.txt`
4. Enter how many question-answer pairs you want
5. Enter where to save the exam, for example `my_exam.txt`

## Example run

```
Welcome to professor assistant version 1.0.
Please Enter Your Name: Sachin
Hello Professor. Sachin, I am here to help you create exams from a question bank.
Do you want me to help you create an exam (Yes to proceed | No to quit the program)? Yes
Please Enter the Path to the Question Bank. data/question_bank.txt
Yes, indeed the path you provided includes questions and answers.
How many question-answer pairs do you want to include in your exam? 20
Where do you want to save your exam? my_exam.txt
Congratulations Professor Sachin. Your exam is created and saved in my_exam.txt.
```

## How it works

| Function | What it does |
|---|---|
| `read_question_bank` | Reads the file and groups lines into (question, answer) pairs |
| `select_questions` | Picks random pairs with `random.randint` and removes each one after it is chosen |
| `save_exam` | Writes the chosen pairs to the exam file |
| `ask_yes_no`, `ask_question_bank`, `ask_number_of_questions` | Keep asking until the input is valid |
| `create_exam` | Runs one full exam from start to finish |
| `main` | Welcome message and the loop for creating more exams |

## IPO charts

The IPO (Input, Processing, Output) charts below describe each module of the program.

### IPO charts: main flow

| Module | Input | Processing | Output |
|---|---|---|---|
| `main()` | name, Yes/No answer | Welcome and greet; repeat `create_exam()` while Yes | Messages on screen |
| `ask_yes_no()` | prompt, typed reply | Lowercase the reply; ask again until yes or no | True or False |
| `create_exam()` | professor name | Get bank and count, select, check output path, save | Exam file, confirmation |
| `ask_question_bank()` | bank path | Read the file; ask again if unreadable or empty | path, pairs |

### IPO charts: helper functions

| Module | Input | Processing | Output |
|---|---|---|---|
| `read_question_bank()` | path | Open file, skip blank lines, pair lines | list of pairs |
| `ask_number_of_questions()` | maximum, typed reply | Convert to int; check 1 to maximum | count |
| `select_questions()` | pairs, count | Copy list; pick with randint and pop, count times | selected pairs |
| `save_exam()` | path, selected | Write each question and answer on its own line | exam file |
