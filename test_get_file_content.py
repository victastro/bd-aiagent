from functions.get_file_content import get_file_content


tests = [
    {
        "filename" : "main.py"
    },
    {
        "filename" : "pkg/calculator.py"
    },
    {
        "filename" : "/bin/cat"
    },
    {
        "filename" : "pkg/does_not_exist.py"
    }
]

# ,
# {
#     "dirval" : "pkg",
#     "dirname" : "'pkg'"
# },
# {
#     "dirval" : "/bin",
#     "dirname" : "'/bin'"
# },
# {
#     "dirval" : "../",
#     "dirname" : "'../'"
# }
# ]

for test in tests:
    result = get_file_content("calculator", test["filename"])
    print(f"Result for {test['filename']} directory:")
    #print(f"Lenght: {len(result)}, expected {test['len']}")
    print(result)
