import multiprocessing
import sys
from random import randint
from PySide6.QtWidgets import QMainWindow, QWidget, QPushButton, QVBoxLayout, QGridLayout, QRadioButton, QCheckBox, QLabel, QSlider, QApplication, QSpinBox
from PySide6.QtCore import Qt
from PySide6.QtGui import QCursor
from threading import Thread
from qt_material import apply_stylesheet


class UtilitiesWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Utilities")
        

        # Objects:
        central_widget = QWidget()
        # gridlayout = QGridLayout(central_widget)        
        # Buttons
        self.wrecks = self.new_button("wrecks", self.click_wrecks)
        self.travel = self.new_button("Travel", self.click_travel)
        
        layout = self.layout_with_buttons(
            self.wrecks, self.travel
        )
        central_widget = QWidget()
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

    def click_travel(self):
        self.travel.setEnabled(False)     
        mainreader = Reader(
            lang_list=["en"],
            model_storage_directory="",
            
            
        )   
        self.main_thread = multiprocessing.Process(
            target=travel_to_set_destination, daemon=False, args=(mainreader,)
        )
        self.main_thread.start()
        self.travel.setEnabled(True)

    def click_wrecks(self):
        self.wrecks.setEnabled(False)     
        mainreader = Reader(
                    lang_list=["en"],
                    model_storage_directory="",
                    
                    
                )   
        self.main_thread = multiprocessing.Process(
                    target=get_all_wrecks, daemon=False, args=(mainreader,)
                )
        self.main_thread.start()
        self.wrecks.setEnabled(True)
        

    def new_button(self, button_name, button_function):
        button = QPushButton(button_name)
        button.clicked.connect(button_function)
        return button
    
    def layout_with_buttons(self, *buttons):
        layout = QVBoxLayout()
        for i in buttons:
            layout.addWidget(i)
        return layout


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
        gridlayout.addLayout(self.simple_grid_layout, 0, 0, 1, 1)
        gridlayout.addLayout(self.advanced_grid_layout, 2, 0, 2, 1)

        # Radio button
        self.checkbox = QRadioButton("Simple")
        self.checkbox.setChecked(True)
        self.simple_grid_layout.addWidget(self.checkbox, 0, 0)
        self.checkbox.clicked.connect(self.grey_advanced)

        self.advanced_checkbox = QRadioButton("Advanced")
        self.advanced_checkbox.setChecked(False)
        self.advanced_checkbox.clicked.connect(self.grey_simple)
        self.advanced_grid_layout.addWidget(self.advanced_checkbox)

        # Check box
        self.safe_system = QCheckBox("Safe?")
        self.safe_system.setChecked(False)

        self.safe_system.clicked.connect(self.safety_check)

        # simple labels
        self.mining_speed_label = QLabel("Mining Speed")
        self.simple_grid_layout.addWidget(self.mining_speed_label, 1, 1)
        self.slow_label = QLabel("0")
        self.simple_grid_layout.addWidget(self.slow_label, 2, 0)
        self.fast_label = QLabel()
        self.simple_grid_layout.addWidget(self.fast_label, 2, 3)

        # advanced
        # labels
        self.micro_sleep_label = QLabel("Micro sleep")
        self.long_sleep_label = QLabel("Long sleep")
        self.execution_wait_label = QLabel("Execution wait")
        self.Security_label = QLabel("Station")
        self.Speed_label = QLabel("Ship Speed")

        self.micro_value_label = QLabel("1")
        self.micro_value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.long_value_label = QLabel("25")
        self.long_value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.execution_value_label = QLabel("20")
        self.execution_value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.advanced_grid_layout.addWidget(self.micro_value_label, 3, 0, 1, 1)
        self.advanced_grid_layout.addWidget(self.long_value_label, 3, 1, 1, 1)
        self.advanced_grid_layout.addWidget(self.execution_value_label, 3, 2, 1, 1)
        self.advanced_grid_layout.addWidget(self.Security_label, 4, 0, 1, 1)
        self.advanced_grid_layout.addWidget(self.Speed_label, 5, 0, 1, 1)

        self.advanced_grid_layout.addWidget(self.safe_system, 6, 0, 1, 1)

        self.advanced_grid_layout.addWidget(self.micro_sleep_label, 1, 0, 1, 1)
        self.advanced_grid_layout.addWidget(self.long_sleep_label, 1, 1, 1, 1)
        self.advanced_grid_layout.addWidget(self.execution_wait_label, 1, 2, 1, 1)

        ### Spin boxes
        self.station_number = QSpinBox()
        self.station_number.setMinimum(1)
        self.station_number.setMaximum(13)
        self.station_number.valueChanged.connect(self.station_changed)
        self.advanced_grid_layout.addWidget(self.station_number, 4, 1)

        self.speed_spin_box = QSpinBox()
        self.speed_spin_box.setMinimum(1)
        self.speed_spin_box.setMaximum(300)
        self.speed_spin_box.valueChanged.connect(
            self.speed_value_changed
        )  # change speed
        self.advanced_grid_layout.addWidget(self.speed_spin_box, 5, 1)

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
        self.execution_slider.setMinimum(5)
        self.execution_slider.setMaximum(120)

        self.micro_slider.setEnabled(False)
        self.long_slider.setEnabled(False)
        self.execution_slider.setEnabled(False)

        self.simple_grid_layout.addWidget(self.speed_slider, 2, 1)

        # Slider settings

        # self.speed_slider.valueChanged.connect(self.slider_value_changed)
        # self.speed_slider.sliderMoved.connect(self.slider_position_changed)

        self.long_slider.sliderMoved.connect(self.long_sleep_change)
        self.micro_slider.sliderMoved.connect(self.micro_sleep_change)
        self.execution_slider.sliderMoved.connect(self.execution_slide_change)

        self.advanced_grid_layout.addWidget(self.micro_slider, 2, 0, 1, 1)
        self.advanced_grid_layout.addWidget(self.long_slider, 2, 1, 1, 1)
        self.advanced_grid_layout.addWidget(self.execution_slider, 2, 2, 1, 1)

        central_widget.setLayout(gridlayout)

        self.setCentralWidget(central_widget)
        self.grey_advanced()

           

    def safety_check(self):
        if self.safe_system.isChecked():
            change_key(True)
        else:
            change_key(False)

    def long_sleep_change(self):
        self.long_value_label.setText(f"{self.long_slider.sliderPosition()}")
        write_slider("long_sleep", self.long_slider.sliderPosition())

    def micro_sleep_change(self):
        self.micro_value_label.setText(f"{self.micro_slider.sliderPosition()}")
        write_slider("micro_sleep", self.micro_slider.sliderPosition())

    def execution_slide_change(self):
        # print(self.execution_slider.sliderPosition())
        self.execution_value_label.setText(f"{self.execution_slider.sliderPosition()}")
        write_slider("execution_sleep", self.execution_slider.sliderPosition())

    def grey_simple(self):
        self.checkbox.setChecked(False)
        self.speed_slider.setEnabled(False)
        self.micro_slider.setEnabled(True)
        self.long_slider.setEnabled(True)
        self.execution_slider.setEnabled(True)
        self.speed_spin_box.setEnabled(True)
        self.station_number.setEnabled(True)
        self.safe_system.setEnabled(True)

    def grey_advanced(self):
        # self.advanced_checkbox.setChecked(False)
        self.speed_slider.setEnabled(True)
        self.micro_slider.setEnabled(False)
        self.long_slider.setEnabled(False)
        self.execution_slider.setEnabled(False)
        self.speed_spin_box.setEnabled(False)
        self.station_number.setEnabled(False)
        self.safe_system.setEnabled(False)

    def speed_value_changed(self):
        change_ship_speed(self.speed_spin_box.value())

    def station_changed(self):
        docking_station_number(self.station_number.value())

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

    def safe_true(self):
        change_key(True)

    def safe_false(self):
        change_key(False)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.awindow = None
        self.utilities_window = None
        version = 0.4
        self.setWindowTitle(f"Rock finder {version}")
        self.resize(250, 400)
        ## Buttons:
        self.start_button = self.new_button("Start", self.thread_start)
        self.pause_button = self.new_button("Pause", self.press_pause)
        self.utilities = self.new_button("Utilities", self.show_utilities_window)
        self.settings_button = self.new_button("Settings", self.show_settings_windows)
        self.exit_button = self.new_button("Exit", self.exit_ui)

        self.exit_button.setEnabled(False)

        
        ## Layout
        layout = self.layout_with_buttons(
            self.start_button, self.pause_button, self.utilities, self.settings_button, self.exit_button
        )
        central_widget = QWidget()
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

    def thread_start(self):
        self.reader = reader = Reader(
            lang_list=["en"],
            model_storage_directory="",           
            
        )
        self.start_button.setEnabled(False)        
        self.exit_button.setEnabled(True)        
        self.main_thread = multiprocessing.Process(
            target=main_loop, daemon=True, args=(self.reader,)
        )
        self.main_thread.start()
        self.connection_thread = Thread(
            target=connection_status, daemon=True, args=(self.reader, self.main_thread)
        )
        self.connection_thread.start()
        self.start_button.setText("Started")

    def exit_ui(self):
        # self.connection_thread.terminate()
        sys.exit()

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
        self.toggle_awindow(self.awindow)

    def show_utilities_window(self):
        if self.utilities_window is None:
            self.utilities_window = UtilitiesWindow()
        self.toggle_awindow(self.utilities_window)

    def toggle_awindow(self, window):
        if window.isVisible():
            window.hide()
            # self.start_button.setEnabled(True)
        else:
            window.show()
            # self.start_button.setEnabled(False)
        
    def press_pause(self):
        if read_json_value("pause"):
            change_key(False, "pause")                 
            self.pause_button.setText("Pause")            
            date_message("Resuming")
        else:
            change_key(True, "pause")
            self.pause_button.setText("Resume")
            date_message("Pausing")
            
            


if __name__ == "__main__":    
    app = QApplication()
    window = MainWindow()
    apply_stylesheet(app, theme="dark_blue.xml")
    window.show()
    app.exec()



