import FreeSimpleGUI as sg
name = sg.Text("enter the task :")
inp = sg.InputText(tooltip="enter the task")
add = sg.Button("add")

window = sg.Window( "To Do App" , layout = [[name] , [inp] , [add] ])
window.read()
print("hello")
window.close()