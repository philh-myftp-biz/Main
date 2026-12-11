
' Create a new Shell Object
Set Shell = WScript.CreateObject("WScript.Shell")

' CD to the script directory
Set fso = CreateObject("Scripting.FileSystemObject")
Shell.CurrentDirectory = fso.GetParentFolderName(WScript.ScriptFullName)

CMD = "Run.bat"

' Append all arguments to the command string
For i = 0 To WScript.Arguments.Count - 1
    
    CMD = CMD & " """ & WScript.Arguments.Item(i) & """"

Next

' Run the command
Shell.run CMD, 0, 0