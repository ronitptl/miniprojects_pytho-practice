import FreeSimpleGUI as fg
name1 = fg.Text("select file to compress :")
file1 = fg.InputText("")
browse1 = fg.FileBrowse("Browse")
name2 = fg.Text("Select the destination location :")
file2 = fg.InputText("")
browse2 = fg.FileBrowse("Browse")
compress = fg.Button("Compress")


window = fg.Window("file compressor" , layout = [[name1 , file1 , browse1] , [name2 , file2 , browse2] , [compress]])
window.read()
print("")
window.close()
