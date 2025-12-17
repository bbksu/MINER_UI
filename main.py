import sys
from random import randint
from PySide6.QtWidgets import *
from PySide6.QtCore import Qt

class SettingsWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Settings")
        self.resize(250, 125)        

        # Objects
        central_widget = QWidget()
        grid_layout = QGridLayout()

        # Radio button
        self.checkbox = QRadioButton("Simple")    
        self.checkbox.setChecked(True) 
        grid_layout.addWidget(self.checkbox, 0, 0)

        # labels
        self.mining_speed_label = QLabel("Mining Speed")
        grid_layout.addWidget(self.mining_speed_label, 1, 1)
        self.slow_label = QLabel("Slow")
        grid_layout.addWidget(self.slow_label, 2, 0)
        self.fast_label = QLabel("Fast")
        grid_layout.addWidget(self.fast_label, 2, 3)
        
        
        # Sliders
        self.speed_slider = QSlider()
        self.speed_slider.setOrientation(Qt.Orientation.Horizontal)
        grid_layout.addWidget(self.speed_slider, 2, 1)

        # Slider settings
        self.speed_slider.setMinimum(0)
        self.speed_slider.setMaximum(100)
        # self.speed_slider.valueChanged.connect(self.slider_value_changed)
        # self.speed_slider.sliderMoved.connect(self.slider_value_changed)


        

        central_widget.setLayout(grid_layout)
        self.setCentralWidget(central_widget)


    def slider_value_changed(self):             
        print(self.speed_slider.value())

    def slider_position_changed(self):     
        print(self.speed_slider.sliderPosition())
        
        
        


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
        self.start_button = self.new_button("Start", print)        
        self.settings_button = self.new_button("Settings", self.show_settings_windows)
        self.exit_button = self.new_button("Exit", sys.exit)

        self.exit_button.setEnabled(False)        
        
        ## Layout
        layout = self.layout_with_buttons(self.start_button, self.settings_button, self.exit_button)
        central_widget = QWidget()
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)        
        
    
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
            self.start_button.setEnabled(False)
            self.exit_button.setEnabled(True)
            self.awindow = SettingsWindow()
        self.toggle_awindow()


    def toggle_awindow(self):
        if self.awindow.isVisible():
            self.awindow.hide()
        else:
            self.awindow.show()        

if __name__ == '__main__': 
    app = QApplication()
    window = MainWindow()
    window.show()
    app.exec()
    pass
