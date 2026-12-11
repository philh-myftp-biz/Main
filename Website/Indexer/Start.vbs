
' Create a new Shell Object
Set Shell = WScript.CreateObject("WScript.Shell")

Set fso = CreateObject("Scripting.FileSystemObject")
Shell.CurrentDirectory = fso.GetParentFolderName(WScript.ScriptFullName)

' Run the command
Shell.run "Run.bat", 0, 0

