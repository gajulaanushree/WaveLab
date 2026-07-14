import sys

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
)


class WaveLab(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("🌊 WaveLab v1.1")
        self.resize(900, 500)

        # ==========================
        # Main Layout
        # ==========================
        main_layout = QHBoxLayout()

        # Left Side (Controls)
        left_panel = QVBoxLayout()

        # Right Side (Graph)
        right_panel = QVBoxLayout()

        # ==========================
        # Title
        # ==========================
        title = QLabel("🌊 WaveLab - Signal Generator")
        left_panel.addWidget(title)

        # ==========================
        # Amplitude
        # ==========================
        left_panel.addWidget(QLabel("Amplitude"))
        self.amplitude = QLineEdit("1")
        left_panel.addWidget(self.amplitude)

        # ==========================
        # Frequency
        # ==========================
        left_panel.addWidget(QLabel("Frequency"))
        self.frequency = QLineEdit("5")
        left_panel.addWidget(self.frequency)

        # ==========================
        # Phase
        # ==========================
        left_panel.addWidget(QLabel("Phase"))
        self.phase = QLineEdit("0")
        left_panel.addWidget(self.phase)

        # ==========================
        # Duration
        # ==========================
        left_panel.addWidget(QLabel("Duration"))
        self.duration = QLineEdit("2")
        left_panel.addWidget(self.duration)

        # ==========================
        # Sampling Rate
        # ==========================
        left_panel.addWidget(QLabel("Sampling Rate"))
        self.sampling = QLineEdit("1000")
        left_panel.addWidget(self.sampling)

        # ==========================
        # Generate Button
        # ==========================
        self.button = QPushButton("🚀 Generate Signal")
        self.button.clicked.connect(self.generate_signal)
        left_panel.addWidget(self.button)

        left_panel.addStretch()

        # ==========================
        # Graph Placeholder
        # ==========================
        graph_title = QLabel("📈 Signal Graph")
        graph_title.setStyleSheet("font-size:18px;")

        graph_placeholder = QLabel(
            "\n\n\n\nGraph will appear here\n\n(Next Lesson 😎)"
        )
        graph_placeholder.setStyleSheet(
            """
            border:2px dashed gray;
            font-size:18px;
            color:gray;
            """
        )
        graph_placeholder.setMinimumSize(600, 400)
        graph_placeholder.setAlignment(
            __import__("PyQt6.QtCore").QtCore.Qt.AlignmentFlag.AlignCenter
        )

        right_panel.addWidget(graph_title)
        right_panel.addWidget(graph_placeholder)

        # ==========================
        # Combine Panels
        # ==========================
        main_layout.addLayout(left_panel, 1)
        main_layout.addLayout(right_panel, 3)

        self.setLayout(main_layout)

    def generate_signal(self):

        print("\n===============================")
        print("Generate Button Clicked")

        print("Amplitude :", self.amplitude.text())
        print("Frequency :", self.frequency.text())
        print("Phase     :", self.phase.text())
        print("Duration  :", self.duration.text())
        print("Sampling  :", self.sampling.text())


app = QApplication(sys.argv)

window = WaveLab()
window.show()

sys.exit(app.exec())