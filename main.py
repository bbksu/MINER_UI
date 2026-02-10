import sys
from random import randint
from PySide6.QtWidgets import *
from PySide6.QtCore import Qt
from PySide6.QtGui import QCursor
from threading import *

class BaseWindow(QMainWindow):
    def __init__(self, window_title, q_geometry=None):    
        super().__init__()
        self.setWindowTitle(f"{window_title}")
        if q_geometry is not None:
            self.setGeometry(q_geometry)
        self.resize(250, 400)    

    def set_window_geometry(self, window_geometry):        
        self.setGeometry(window_geometry)
        
        

    def v_layout_with_buttons(self, *buttons):
        layout = QVBoxLayout()        
        for i in buttons:
            layout.addWidget(i)
        return layout        
   
    def new_button(self, button_class, button_name, *button_functions):
        button = button_class(button_name)
        for button_function in  button_functions:
            if button_functions is not None:
                button.clicked.connect(button_function)
        return button
    
    def toggle_awindow(self, window):
        if window.isVisible():
            window.hide()               
        else:
            window.show()            

    def show_self_hide(self):
        print(f"x: {self.x()}")
        print(f"y: {self.y()}")                
        print(self.geometry())    
        if self.isVisible():
            self.hide()               
        else:
            self.show()            

class MiningSettingsWindow(BaseWindow):
    def __init__(self):
        super().__init__("Settings")

        # self.setWindowTitle("Settings")
        self.resize(250, 125)                

        # Class Objects        
        self.central_widget = QWidget()
        self.gridlayout = QGridLayout(self.central_widget)
        self.simple_grid_layout = QGridLayout()
        self.advanced_grid_layout = QGridLayout()
        self.gridlayout.addLayout(self.simple_grid_layout, 0,0,1, 1)
        self.gridlayout.addLayout(self.advanced_grid_layout, 2,0,2, 1)
        
        

        # Radio button
        self.checkbox = QRadioButton("Simple")    
        self.checkbox.setChecked(True) 
        self.simple_grid_layout.addWidget(self.checkbox, 0, 0)
        self.checkbox.clicked.connect(self.grey_advanced)

        self.advanced_checkbox = QRadioButton("Advanced")    
        self.advanced_checkbox.setChecked(False)
        self.advanced_checkbox.clicked.connect(self.grey_simple)
        self.advanced_grid_layout.addWidget(self.advanced_checkbox)

        # simple labels
        self.mining_speed_label = QLabel("Mining Speed")
        self.simple_grid_layout.addWidget(self.mining_speed_label, 1, 1)
        self.slow_label = QLabel("0")
        self.simple_grid_layout.addWidget(self.slow_label, 2, 0)
        self.fast_label = QLabel()
        self.simple_grid_layout.addWidget(self.fast_label, 2, 3)
        
        # advanced labels        
        self.micro_sleep_label = QLabel("Micro sleep")
        self.long_sleep_label = QLabel("Long sleep")
        self.execution_wait_label = QLabel("Execution wait")

        self.micro_value_label = QLabel("1")
        self.micro_value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.long_value_label = QLabel("25")
        self.long_value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)        

        self.execution_value_label = QLabel("20")
        self.execution_value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        

        self.advanced_grid_layout.addWidget(self.micro_value_label, 3, 0,1,1)
        self.advanced_grid_layout.addWidget(self.long_value_label, 3, 1,1,1)
        self.advanced_grid_layout.addWidget(self.execution_value_label, 3, 2,1,1)
        

        self.advanced_grid_layout.addWidget(self.micro_sleep_label, 1, 0, 1, 1)
        self.advanced_grid_layout.addWidget(self.long_sleep_label, 1, 1, 1, 1)
        self.advanced_grid_layout.addWidget(self.execution_wait_label, 1, 2,1,1)
        
        
        
        # Sliders
        self.speed_slider = QSlider(self)
        self.speed_slider.setPageStep(1)
        self.speed_slider.setMouseTracking(True)
        self.speed_slider.setOrientation(Qt.Orientation.Horizontal)
        self.speed_slider.setMinimum(10)
        self.speed_slider.setMaximum(30)

        self.micro_slider = QSlider(self)
        self.micro_slider.setPageStep(1)
        self.micro_slider.setOrientation(Qt.Orientation.Horizontal)
        self.micro_slider.setMinimum(1)
        self.micro_slider.setMaximum(5)
        

        self.long_slider = QSlider(self)
        self.long_slider.setOrientation(Qt.Orientation.Horizontal)
        self.long_slider.setPageStep(1)
        self.long_slider.setMinimum(20)
        self.long_slider.setMaximum(50)

        self.execution_slider = QSlider(self)
        self.execution_slider.setOrientation(Qt.Orientation.Horizontal)
        self.execution_slider.setPageStep(1)
        self.execution_slider.setMinimum(20)
        self.execution_slider.setMaximum(45)

        self.micro_slider.setEnabled(False)
        self.long_slider.setEnabled(False)
        self.execution_slider.setEnabled(False)        


        self.simple_grid_layout.addWidget(self.speed_slider, 2, 1)

        # Slider settings
        
        # self.speed_slider.valueChanged.connect(self.slider_value_changed)
        self.speed_slider.sliderMoved.connect(self.slider_position_changed)          

        self.long_slider.sliderMoved.connect(self.long_sleep_change)
        self.micro_slider.sliderMoved.connect(self.micro_sleep_change)
        self.execution_slider.sliderMoved.connect(self.execution_slide_change)

        self.advanced_grid_layout.addWidget(self.micro_slider, 2,0,1,1)
        self.advanced_grid_layout.addWidget(self.long_slider, 2,1,1,1)
        self.advanced_grid_layout.addWidget(self.execution_slider, 2,2,1,1)
        

        self.central_widget.setLayout(self.gridlayout)        
        
        self.setCentralWidget(self.central_widget)

    
    def long_sleep_change(self):
        self.long_value_label.setText(f"{self.long_slider.sliderPosition()}")
        

    def micro_sleep_change(self):
        self.micro_value_label.setText(f"{self.micro_slider.sliderPosition()}")
        

    def execution_slide_change(self):        
        self.execution_value_label.setText(f"{self.execution_slider.sliderPosition()}")
        
    
    def grey_simple(self):
        self.checkbox.setChecked(False) 
        self.speed_slider.setEnabled(False)
        self.micro_slider.setEnabled(True)
        self.long_slider.setEnabled(True)
        self.execution_slider.setEnabled(True)        
        

    def grey_advanced(self):
        # self.advanced_checkbox.setChecked(False) 
        self.speed_slider.setEnabled(True)
        self.micro_slider.setEnabled(False)
        self.long_slider.setEnabled(False)
        self.execution_slider.setEnabled(False)       

    

    def slider_position_changed(self):     
        print(self.speed_slider.sliderPosition())        
        self.fast_label.setText(f"{self.speed_slider.sliderPosition()}")                
        

    # def new_button(self, button_name, button_function):
    #     button = QPushButton(button_name)
    #     button.clicked.connect(button_function)
    #     return button

class MiningWindow(BaseWindow):
    def __init__(self):
        super().__init__("Mining")
        self.settings_window = None

        self.settings_button = self.new_button(QPushButton, "Settings", self.show_settings_windows)        
        layout = self.v_layout_with_buttons(self.settings_button)
        central_widget = QWidget()
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)   

    def show_settings_windows(self):
        if self.settings_window is None:                        
            # self.exit_button.setEnabled(True)
            self.settings_window = MiningSettingsWindow()
        self.toggle_awindow(self.settings_window)
        

class UtilitiesWindow(BaseWindow):
    def __init__(self):
        super().__init__("Utilities")      

        self.mining_window = None
        self.button_mining = self.new_button(QPushButton, "Mining", print)
        self.button_salvage = self.new_button(QPushButton,"Salvage", print)
        self.button_settings = self.new_button(QPushButton,"Settings", print)
        self.button_back = self.new_button(QPushButton,"Back", self.show_self_hide)
        self.button_mining_stop = self.new_button(QPushButton, "Stop", print)
        self.button_salvage_stop = self.new_button(QPushButton, "Stop", print)
 
        central_widget = QWidget()
        grid_layout = QGridLayout(central_widget)
        grid_layout.addWidget(self.button_mining, 0,0, 1, 2)
        grid_layout.addWidget(self.button_mining_stop, 0,2, 1, 1)
        grid_layout.addWidget(self.button_salvage, 1,0, 1, 2)
        grid_layout.addWidget(self.button_salvage_stop, 1,2, 1, 1)
        grid_layout.addWidget(self.button_settings,2,0, 1, 3)
        grid_layout.addWidget(self.button_back, 3,0, 1, 3)        


        # grid_layout.addWidget(self.button_back, 2,0)
        central_widget.setLayout(grid_layout)

        # button_v_layout = self.v_layout_with_buttons(self.button_mining, self.button_salvage, self.button_settings, self.button_back)        

        # central_widget.setLayout(button_v_layout)
        self.setCentralWidget(central_widget)
    
    def show_mining_window(self):
        if self.mining_window is None:            
            self.mining_window = MiningWindow()
        self.toggle_awindow(self.mining_window)

    

class SettingsTabWindow(BaseWindow):
    def __init__(self):        
        super().__init__("Settings")
        

        self.tab = QTabWidget()

        # mining settings
        self.mining_settings = MiningSettingsWindow()        
        self.tab.addTab(self.mining_settings.central_widget, "Mining")

        self.setCentralWidget(self.tab)        
        
    
class MainWindow(BaseWindow):    
    def __init__(self):
        version = 0.2
        super().__init__(f"Eve miner {version}")
        self.awindow = None
        self.start_window = None
        pos = QCursor.pos()        
        # self.setWindowTitle()
        self.resize(250, 400)        
        self.setGeometry(pos.x(), pos.y(), self.width(), self.height())
        ## Buttons:
        self.start_button = self.new_button(QPushButton,"Start", self.show_self_hide)        
        self.exit_button = self.new_button(QPushButton,"Exit", sys.exit)
        self.exit_button.setEnabled(False)        
        
        ## Layout
        layout = self.v_layout_with_buttons(self.start_button, self.exit_button)
        self.central_widget = QWidget()
        self.central_widget.setLayout(layout)
        self.setCentralWidget(self.central_widget)       

        print(f"window is visible: {self.isVisible()}")   
        

    def thread_start(self):
        self.start_button.setEnabled(False)
        self.exit_button.setEnabled(True)        
        thread_main = Thread(target=print)
        thread_main.daemon = True
        thread_main.start()
        print("Started")
         

    def show_start_window(self):            
        # print(f"window is visible: {self.isVisible()}")
        # self.exit_button.setEnabled(True)        
        # if self.start_window is None:
        #     self.start_window = UtilitiesWindow()                    
        # self.toggle_awindow(self.start_window)
        pass

    def sample_function(self):
        print("Sample function")
        print("Sample function 2nd line")

class TopLevelA():
    def __init__(self):
        self.app = QApplication()
        self.window_main = MainWindow() 
        self.window_settings = SettingsTabWindow()       
        # self.mining_window = MiningWindow()

        # self.main_window.setCentralWidget()

        ## Utilities
        self.window_utilities = UtilitiesWindow()
        self.window_main.start_button.clicked.connect(self.start_utilities_window)
        self.window_utilities.button_back.clicked.connect(self.previous_geometry)
        self.window_utilities.button_back.clicked.connect(self.window_main.show)

        self.window_utilities.button_settings.clicked.connect(self.window_settings.show)
        # self.utilities_window.mining_button.clicked.connect(self.show_mining_window)
        
        ## Settings
        

        self.window_main.show()
        self.app.exec()
    
    def start_utilities_window(self):
        self.window_utilities.set_window_geometry(self.window_main.geometry())
        self.window_utilities.show()
        
        
    def previous_geometry(self):        
        self.window_main.setGeometry(self.window_utilities.geometry())

    def show_mining_window(self):
        if self.mining_window is None:            
            self.mining_window = MiningWindow()
            
        # self.toggle_awindow(self.mining_window)

if __name__ == '__main__':     
    app = TopLevelA()    
