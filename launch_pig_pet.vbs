Set shell = CreateObject("WScript.Shell")
quote = Chr(34)
shell.CurrentDirectory = "C:\Users\wenxiaoting\Documents\New project"
command = quote & "C:\Python314\pythonw.exe" & quote & " " & quote & "C:\Users\wenxiaoting\Documents\New project\run_pig_pet.py" & quote
shell.Run command, 0, False
