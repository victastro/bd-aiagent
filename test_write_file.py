from functions.write_file import write_file


tests = [
{
    "filename" : "lorem.txt",
    "content" : "wait, this isn't lorem ipsum"
},
{
    "filename" : "pkg/morelorem.txt",
    "content" : "lorem ipsum dolor sit amet"
},
{
    "filename" : "/tmp/temp.txt",
    "content" : "this should not be allowed"
}
]

for test in tests:
    result = write_file("calculator", test["filename"], test["content"])
    print(f"Result for write to {test['filename']}:")
    print(result)
