from functions.run_python_file import run_python_file


tests = [
{
    "filename" : "main.py",
    "args" : None
},
{
    "filename" : "main.py",
    "args" : ["3 + 5"]
},
{
    "filename" : "tests.py",
    "args" : None
},
{
    "filename" : "../main.py",
    "args" : None
},
{
    "filename" : "nonexistent.py",
    "args" : None
},
{
    "filename" : "lorem.txt",
    "args" : None
}
]

for test in tests:
    result = run_python_file("calculator", test["filename"], test["args"])
    print(f"Result for attempting to run {test['filename']}:")
    print(result)
