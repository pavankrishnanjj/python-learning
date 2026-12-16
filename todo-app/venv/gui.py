from todo_functions import functions
import FreeSimpleGUI as sg

label = sg.Text("Type in a to-do")
input_box = sg.InputText(tooltip="Enter todo")
add_button = sg.Button("Add")

window = sg.Window('My To-Do App', layout=[[label], [input_box, add_button]])
#in the above line inside the Layout, there are 2 square brackets, the inner sqaure bracket puts the label and the input_box in the same row
window.read() #shows the window and waits for the user to click a button or close it.
window.close() #closes the window after read() finishes.