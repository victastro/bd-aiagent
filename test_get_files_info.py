from functions.get_files_info import get_files_info


tests = [
{
    "dirval" : ".",
    "dirname" : "current"
},
{
    "dirval" : "pkg",
    "dirname" : "'pkg'"
},
{
    "dirval" : "/bin",
    "dirname" : "'/bin'"
},
{
    "dirval" : "../",
    "dirname" : "'../'"
}
]

for test in tests:
    result = get_files_info("calculator", test["dirval"])
    print(f"Result for {test['dirname']} directory:")
    print(result)
