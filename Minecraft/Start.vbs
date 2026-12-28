
' Create a new Shell Object
Set Shell = WScript.CreateObject("WScript.Shell")

' CD to the script directory
Set fso = CreateObject("Scripting.FileSystemObject")
Shell.CurrentDirectory = fso.GetParentFolderName(WScript.ScriptFullName)

CMD = "Run.bat"

' Build the arguments string
For Each arg In WScript.Arguments
    CMD = CMD & " " & Chr(34) & arg & Chr(34)
Next

' Run the command
Shell.run CMD, 0, 0

