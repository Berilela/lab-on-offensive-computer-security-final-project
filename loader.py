import os
import importlib
import inspect
import importlib.util
import tkinter as tk

class Loader:
    tools = []
    toolInstances = []
    toolNames = []
    tkRoot = None

    def __init__(self, moduleDir, tkRoot):
        self.tkRoot = tkRoot
        fileList = os.listdir(moduleDir)
        for file in fileList:
            if(os.path.basename(file).split(".").pop() == "py" ):
                self.loadTool(os.path.join(moduleDir,file))
        self.initFrames()
        return

    def loadTool(self, toolPath):
        moduleName = os.path.basename(toolPath).removesuffix(".py")
        spec = importlib.util.spec_from_file_location(moduleName, toolPath)
        if(spec is None or spec.loader is None):
           raise ImportError()
        
        tool = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(tool)

        defClasses = [(name,class_) for name, class_ in inspect.getmembers(tool, inspect.isclass)
                      if class_.__module__ == tool.__name__]
        if(len(defClasses) == 0):
            raise RuntimeError("Tool file missing classes!")
        elif(len(defClasses) > 1):
            raise RuntimeError("Tool defines more than one class!")
        else:
            self.tools.append(defClasses[0][1])
            self.toolNames.append(defClasses[0][0])
        return 0

    def initFrames(self):
        for tool in self.tools:
            frame = tool(parent=self.tkRoot)
            self.toolInstances.append(frame)