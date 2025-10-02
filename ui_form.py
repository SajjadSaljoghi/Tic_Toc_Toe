# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_MainWindow.ui'
##
## Created by: Qt User Interface Compiler version 6.5.3
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QGridLayout, QLayout, QPushButton,
    QSizePolicy, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(525, 430)
        self.widget = QWidget(Form)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(10, 10, 506, 411))
        self.gridLayout_1 = QGridLayout(self.widget)
        self.gridLayout_1.setSpacing(0)
        self.gridLayout_1.setObjectName(u"gridLayout_1")
        self.gridLayout_1.setSizeConstraint(QLayout.SetMaximumSize)
        self.gridLayout_1.setContentsMargins(0, 0, 0, 0)
        self.button_0 = QPushButton(self.widget)
        self.button_0.setObjectName(u"button_0")
        sizePolicy = QSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.button_0.sizePolicy().hasHeightForWidth())
        self.button_0.setSizePolicy(sizePolicy)
        font = QFont()
        font.setPointSize(50)
        self.button_0.setFont(font)

        self.gridLayout_1.addWidget(self.button_0, 0, 0, 1, 1)

        self.button_1 = QPushButton(self.widget)
        self.button_1.setObjectName(u"button_1")
        sizePolicy.setHeightForWidth(self.button_1.sizePolicy().hasHeightForWidth())
        self.button_1.setSizePolicy(sizePolicy)
        self.button_1.setFont(font)

        self.gridLayout_1.addWidget(self.button_1, 0, 1, 1, 1)

        self.button_2 = QPushButton(self.widget)
        self.button_2.setObjectName(u"button_2")
        sizePolicy.setHeightForWidth(self.button_2.sizePolicy().hasHeightForWidth())
        self.button_2.setSizePolicy(sizePolicy)
        self.button_2.setFont(font)

        self.gridLayout_1.addWidget(self.button_2, 0, 2, 1, 1)

        self.button_3 = QPushButton(self.widget)
        self.button_3.setObjectName(u"button_3")
        sizePolicy.setHeightForWidth(self.button_3.sizePolicy().hasHeightForWidth())
        self.button_3.setSizePolicy(sizePolicy)
        self.button_3.setFont(font)

        self.gridLayout_1.addWidget(self.button_3, 1, 0, 1, 1)

        self.button_4 = QPushButton(self.widget)
        self.button_4.setObjectName(u"button_4")
        sizePolicy.setHeightForWidth(self.button_4.sizePolicy().hasHeightForWidth())
        self.button_4.setSizePolicy(sizePolicy)
        self.button_4.setFont(font)

        self.gridLayout_1.addWidget(self.button_4, 1, 1, 1, 1)

        self.button_5 = QPushButton(self.widget)
        self.button_5.setObjectName(u"button_5")
        sizePolicy.setHeightForWidth(self.button_5.sizePolicy().hasHeightForWidth())
        self.button_5.setSizePolicy(sizePolicy)
        self.button_5.setFont(font)

        self.gridLayout_1.addWidget(self.button_5, 1, 2, 1, 1)

        self.button_6 = QPushButton(self.widget)
        self.button_6.setObjectName(u"button_6")
        sizePolicy.setHeightForWidth(self.button_6.sizePolicy().hasHeightForWidth())
        self.button_6.setSizePolicy(sizePolicy)
        self.button_6.setFont(font)

        self.gridLayout_1.addWidget(self.button_6, 2, 0, 1, 1)

        self.button_7 = QPushButton(self.widget)
        self.button_7.setObjectName(u"button_7")
        sizePolicy.setHeightForWidth(self.button_7.sizePolicy().hasHeightForWidth())
        self.button_7.setSizePolicy(sizePolicy)
        self.button_7.setFont(font)
        self.button_7.setStyleSheet(u"")
        self.button_7.setIconSize(QSize(16, 16))

        self.gridLayout_1.addWidget(self.button_7, 2, 1, 1, 1)

        self.button_8 = QPushButton(self.widget)
        self.button_8.setObjectName(u"button_8")
        sizePolicy.setHeightForWidth(self.button_8.sizePolicy().hasHeightForWidth())
        self.button_8.setSizePolicy(sizePolicy)
        self.button_8.setFont(font)

        self.gridLayout_1.addWidget(self.button_8, 2, 2, 1, 1)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.button_0.setText("")
        self.button_1.setText("")
        self.button_2.setText("")
        self.button_3.setText("")
        self.button_4.setText("")
        self.button_5.setText("")
        self.button_6.setText("")
        self.button_7.setText("")
        self.button_8.setText("")
    # retranslateUi

