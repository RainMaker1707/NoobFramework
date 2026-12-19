# NoobFramework

NoobFramework is a framework intended to teach how to manage UI from code with simple logic and basics OOP.
Each project must declare, at least, one app to have a functional layout.
It uses unheritance through Widgets to make each Panel a simple local Widget render instead of a complexe bloated renderer.


Minimal code to open an app:
```py
from src import Application

app = Application(width=500, height=500)
app.run()
```

## Window
## Panel
## WidgetGroup
## Widget