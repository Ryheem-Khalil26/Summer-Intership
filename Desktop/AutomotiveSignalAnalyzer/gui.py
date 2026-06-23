from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout

app = QApplication([])

window = QWidget()
window.setWindowTitle("Automotive Signal Analyzer")
window.resize(500, 300)

title = QLabel("Automotive Signal Analyzer")

btn_signals = QPushButton("Load Signals")
btn_trace = QPushButton("Load Trace")
btn_decode = QPushButton("Decode")

layout = QVBoxLayout()

layout.addWidget(title)
layout.addWidget(btn_signals)
layout.addWidget(btn_trace)
layout.addWidget(btn_decode)

window.setLayout(layout)

window.show()

app.exec_()