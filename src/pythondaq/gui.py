# import sys

# from PySide6 import QtWidgets
# from PySide6.QtCore import Slot
# from PySide6.QtWidgets import QDoubleSpinBox, QHBoxLayout, QLabel, QWidget, QComboBox

# from pythondaq.diode_experiment import DiodeExperiment, list_resources


# class UserInterface(QtWidgets.QMainWindow):
#     pass


# class UserInterface(QtWidgets.QMainWindow):
#     def __init__(self):
#         # initialise the parent class
#         super().__init__()

#         # create central widget
#         # set central widget
#         central_widget = QtWidgets.QWidget()
#         self.setCentralWidget(central_widget)

#         # create vertical layout
#         # set layout of central widget as vertical layout
#         vbox = QtWidgets.QVBoxLayout()
#         central_widget.setLayout(vbox)

#         # create textbox
#         # add textbox to vertical layout
#         self.textedit = QtWidgets.QTextEdit()
#         vbox.addWidget(self.textedit)

#         # create horizontal layout
#         # add horizontal layout to vertical layout
#         hbox = QtWidgets.QHBoxLayout()
#         vbox.addLayout(hbox)

#         ## LINE 1: start 
#         layout_line_1 = QtWidgets.QHBoxLayout()
#         vbox.addLayout(layout_line_1)

#         label_1= QLabel("Start waarde (V)")
#         self.start_spinbox = QtWidgets.QDoubleSpinBox()
#         self.start_spinbox.setRange(0.0, 3.31)
#         self.start_spinbox.setSingleStep(0.01)
#         self.start_spinbox.setValue(0.00)

#         layout_line_1.addWidget(label_1)
#         layout_line_1.addWidget(self.start_spinbox)

#         ## LINE 2: stop
#         layout_line_2 = QtWidgets.QHBoxLayout()
#         vbox.addLayout(layout_line_2)

#         label_2= QLabel("Stop waarde (V)")
#         self.stop_spinbox = QtWidgets.QDoubleSpinBox()
#         self.stop_spinbox.setRange(0.0, 3.31)
#         self.stop_spinbox.setSingleStep(0.01)
#         self.stop_spinbox.setValue(3.31)

#         layout_line_2.addWidget(label_2)
#         layout_line_2.addWidget(self.stop_spinbox)

#         ## LINE 3: stap
#         layout_line_3 = QtWidgets.QHBoxLayout()
#         vbox.addLayout(layout_line_3)

#         label_3= QLabel("Stapgrootte (V)")
#         self.step_spinbox = QtWidgets.QDoubleSpinBox()
#         self.step_spinbox.setRange(0.0, 1.0)
#         self.step_spinbox.setSingleStep(0.01)
#         self.step_spinbox.setValue(0.01)

#         layout_line_3.addWidget(label_3)
#         layout_line_3.addWidget(self.step_spinbox)

#         ## LINE 4: repeat
#         layout_line_4 = QtWidgets.QHBoxLayout()
#         vbox.addLayout(layout_line_4)

#         label_4= QLabel("Herhaalmetingen")
#         self.repeats_spinbox = QtWidgets.QSpinBox()
#         self.repeats_spinbox.setRange(0, 100)
#         self.repeats_spinbox.setValue(5)

#         layout_line_4.addWidget(label_4)
#         layout_line_4.addWidget(self.repeats_spinbox)

    


# def main():
#     app = QtWidgets.QApplication(sys.argv)
#     ui = UserInterface()
#     ui.show()
#     sys.exit(app.exec())


# if __name__ == "__main__":
#     main()





"""Graphical user interface for the diode experiment.

Provides widgets for selecting an Arduino, setting measurement
parameters, plotting results and saving measurement data.
"""

import sys
import csv
from pathlib import Path

import numpy as np
import pyqtgraph as pg

from PySide6 import QtWidgets
from PySide6.QtCore import Slot
from PySide6.QtWidgets import QLabel, QComboBox

from pythondaq.diode_experiment import DiodeExperiment
from pythondaq.arduino_device import ArduinoVISADevice, list_resources


class UserInterface(QtWidgets.QMainWindow):

    def __init__(self) -> None:

        # initialise the parent class
        super().__init__()

        self.setWindowTitle("PythonDAQ - Diode Experiment")
        self.resize(1000, 500)

        # create and set central widget
        central_widget = QtWidgets.QWidget()
        self.setCentralWidget(central_widget)

        # main horizontal layout
        main_layout = QtWidgets.QHBoxLayout()
        central_widget.setLayout(main_layout)

        # left and right vertical layouts
        left_layout = QtWidgets.QVBoxLayout()
        right_layout = QtWidgets.QVBoxLayout()

        main_layout.addLayout(left_layout, stretch=3)
        main_layout.addLayout(right_layout, stretch=2)

        # Arduino selection
        right_layout.addWidget(QLabel("Arduino"))

        arduino_layout = QtWidgets.QHBoxLayout()
        right_layout.addLayout(arduino_layout)

        self.combo = QComboBox()
        self.refresh_button = QtWidgets.QPushButton("Refresh")

        arduino_layout.addWidget(self.combo, stretch=1)
        arduino_layout.addWidget(self.refresh_button)

        # start voltage
        layout_line_1 = QtWidgets.QHBoxLayout()
        right_layout.addLayout(layout_line_1)

        label_1 = QLabel("Start waarde (V)")

        self.start_spinbox = QtWidgets.QDoubleSpinBox()
        self.start_spinbox.setRange(0.0, 3.3)
        self.start_spinbox.setSingleStep(0.01)
        self.start_spinbox.setValue(0.0)

        layout_line_1.addWidget(label_1)
        layout_line_1.addWidget(self.start_spinbox)

        # stop voltage
        layout_line_2 = QtWidgets.QHBoxLayout()
        right_layout.addLayout(layout_line_2)

        label_2 = QLabel("Stop waarde (V)")

        self.stop_spinbox = QtWidgets.QDoubleSpinBox()
        self.stop_spinbox.setRange(0.0, 3.3)
        self.stop_spinbox.setSingleStep(0.01)
        self.stop_spinbox.setValue(3.3)

        layout_line_2.addWidget(label_2)
        layout_line_2.addWidget(self.stop_spinbox)

        # stepsize
        layout_line_3 = QtWidgets.QHBoxLayout()
        right_layout.addLayout(layout_line_3)

        label_3 = QLabel("Stapgrootte (V)")

        self.step_spinbox = QtWidgets.QDoubleSpinBox()
        self.step_spinbox.setRange(0.01, 1.0)
        self.step_spinbox.setSingleStep(0.01)
        self.step_spinbox.setValue(0.01)

        layout_line_3.addWidget(label_3)
        layout_line_3.addWidget(self.step_spinbox)

        # repeated measurements
        layout_line_4 = QtWidgets.QHBoxLayout()
        right_layout.addLayout(layout_line_4)

        label_4 = QLabel("Herhaalmetingen")

        self.repeats_spinbox = QtWidgets.QSpinBox()
        self.repeats_spinbox.setRange(1, 100)
        self.repeats_spinbox.setValue(5)

        layout_line_4.addWidget(label_4)
        layout_line_4.addWidget(self.repeats_spinbox)

        # scan button
        self.scan_button = QtWidgets.QPushButton("Scan")
        self.scan_button.setEnabled(False)

        right_layout.addWidget(self.scan_button)
        right_layout.addStretch()

        # graph
        self.graph = pg.PlotWidget()

        self.graph.setTitle("I-V characteristic")
        self.graph.setLabel("left", "Current", units="mA")
        self.graph.setLabel("bottom", "Voltage", units="V")
        self.graph.showGrid(x=True, y=True)

        left_layout.addWidget(self.graph)

        # ID string and save button
        bottom_layout = QtWidgets.QHBoxLayout()
        left_layout.addLayout(bottom_layout)

        self.id_label = QLabel("Arduino ID: Not connected")

        self.save_button = QtWidgets.QPushButton("Save")
        self.save_button.setEnabled(False)

        bottom_layout.addWidget(self.id_label)
        bottom_layout.addStretch()
        bottom_layout.addWidget(self.save_button)

        # signals and slots
        self.refresh_button.clicked.connect(self.refresh_ports)
        self.combo.textActivated.connect(self.update_id)
        self.scan_button.clicked.connect(self.start_scan)
        self.save_button.clicked.connect(self.save_data)

        # initialise
        self.refresh_ports()


    @Slot()
    def refresh_ports(self) -> None:
        """Refresh the list of available Arduino ports."""

        self.combo.clear()
        self.combo.addItems(list_resources())
        self.combo.setCurrentIndex(-1)
        self.combo.setPlaceholderText("Select Arduino")
        self.id_label.setText("Arduino ID: Not connected")


    @Slot(str)
    def update_id(self, port: str) -> None:
        """Display the identification string of the selected Arduino."""

        if not port:
            return print("Selecteer Arduino")

        try:
            device = ArduinoVISADevice(port)
            identification = device.get_identification()
            device.close()

            self.id_label.setText(identification)

        except Exception as error:
            self.id_label.setText("Arduino ID: Connection failed")
            print(error)


    @Slot()
    def start_scan(self) -> None:
        """Perform an LED voltage scan using the selected settings."""

        port = self.combo.currentText()
        start, stop = self.start_spinbox.value(), self.stop_spinbox.value()
        repeats, stepsize = self.repeats_spinbox.value(), self.step_spinbox.value()

        if not port:
            return print("Selecteer Arduino")

        if start >= stop:
            return print("Start voltage must be smaller than stop voltage.")

        try:
            device = DiodeExperiment(port)

            self.u_avg, self.u_err, self.I_avg, self.I_err = device.scan(
                start, stop, repeats, stepsize
            )

            device.close()

        except Exception as error:
            return print(error)

        self.plot_data()
        self.save_button.setEnabled(True)


    def plot_data(self) -> None:
        """Plot LED current against voltage with error bars."""

        self.graph.clear()

        u_avg, u_err = np.array(self.u_avg), np.array(self.u_err)
        I_avg, I_err = np.array(self.I_avg), np.array(self.I_err)

        self.graph.plot(
            u_avg, I_avg,
            pen=None,
            symbol="o",
            symbolSize=5
        )

        error_bars = pg.ErrorBarItem(
            x=u_avg,
            y=I_avg,
            width=2 * u_err,
            height=2 * I_err,
            beam=0.01
        )

        self.graph.addItem(error_bars)


    @Slot()
    def save_data(self) -> None:
        """Save the measurement results to a CSV file."""

        folder, n = Path(__file__).resolve().parents[2] / "data-files", 1
        folder.mkdir(parents=True, exist_ok=True)

        # find an unused filename
        while (folder / f"data-{n}.csv").exists():
            n += 1

        filename, _ = QtWidgets.QFileDialog.getSaveFileName(
            self,
            "Save measurement",
            str(folder / f"data-{n}.csv"),
            "CSV files (*.csv)"
        )

        if not filename:
            return

        if not filename.lower().endswith(".csv"):
            filename += ".csv"

        try:

            with open(filename, "w", newline="") as datafile:

                writer = csv.writer(datafile)

                writer.writerow([
                    "u_avg (V)", "u_err (V)",
                    "I_avg (mA)", "I_err (mA)"
                ])

                writer.writerows(zip(
                    self.u_avg, self.u_err,
                    self.I_avg, self.I_err
                ))

            print(f"Measurement saved to {filename}")

        except OSError as error:
            print(f"Could not save measurement: {error}")


def main() -> None:

    app = QtWidgets.QApplication(sys.argv)
    ui = UserInterface()
    ui.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
