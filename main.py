import sys
from random import randint
from PySide6.QtWidgets import *
from PySide6.QtCore import Qt
from threading import *

class SettingsWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Settings")
        self.resize(250, 125)        

        # Class Objects        
        central_widget = QWidget()
        gridlayout = QGridLayout(central_widget)
        self.simple_grid_layout = QGridLayout()
        self.advanced_grid_layout = QGridLayout()
        gridlayout.addLayout(self.simple_grid_layout, 0,0,1, 1)
        gridlayout.addLayout(self.advanced_grid_layout, 2,0,2, 1)
        
        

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
        

        central_widget.setLayout(gridlayout)        
        
        self.setCentralWidget(central_widget)

    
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
        

    def new_button(self, button_name, button_function):
        button = QPushButton(button_name)
        button.clicked.connect(button_function)
        return button
    
    def layout_with_buttons(self, *buttons):
        layout = QVBoxLayout()        
        for i in buttons:
            layout.addWidget(i)
        return layout        

    
class MainWindow(QMainWindow):    
    def __init__(self):
        super().__init__()
        self.awindow = None
        version = 0.2
        self.setWindowTitle(f"Eve miner {version}")
        self.resize(250, 400)
        ## Buttons:
        self.start_button = self.new_button("Start", self.thread_start)        
        self.settings_button = self.new_button("Settings", self.show_settings_windows)
        self.exit_button = self.new_button("Exit", sys.exit)

        self.exit_button.setEnabled(False)        
        
        ## Layout
        layout = self.layout_with_buttons(self.start_button, self.settings_button, self.exit_button)
        central_widget = QWidget()
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)        
        
    def thread_start(self):
        self.start_button.setEnabled(False)
        self.exit_button.setEnabled(True)        
        thread_main = Thread(target=print)
        thread_main.daemon = True
        thread_main.start()
        print("Started")
        
    
    def layout_with_buttons(self, *buttons):
        layout = QVBoxLayout()        
        for i in buttons:
            layout.addWidget(i)
        return layout        

    def new_button(self, button_name, button_function):
        button = QPushButton(button_name)
        button.clicked.connect(button_function)
        return button


    def show_settings_windows(self):
        if self.awindow is None:                        
            # self.exit_button.setEnabled(True)
            self.awindow = SettingsWindow()
        self.toggle_awindow()


    def toggle_awindow(self):
        if self.awindow.isVisible():
            self.awindow.hide()
            # self.start_button.setEnabled(True)
        else:
            self.awindow.show()        
            # self.start_button.setEnabled(False)

if __name__ == '__main__':     
    app = QApplication()
    window = MainWindow()    
    window.show()
    app.exec()
    pass
