from PyQt6.QtWidgets import *
from PyQt6.QtGui import QPixmap
from gui import *

class Logic(QMainWindow, Ui_MainWindow):
    """
    A class handling the application's interactions with the GUI
    """
    def __init__(self) -> None:
        """
        A method to initialize the application's interface and create the television object
        """
        super().__init__()
        self.setupUi(self)
        self.tv_object = Television()
        self.button_power.clicked.connect(lambda : self.power_use())
        self.button_chUp.clicked.connect(lambda : self.channel_up_use())
        self.button_chDown.clicked.connect(lambda : self.channel_down_use())
        self.button_1.clicked.connect(lambda : self.channel_buttons_use(0))
        self.button_2.clicked.connect(lambda : self.channel_buttons_use(1))
        self.button_3.clicked.connect(lambda : self.channel_buttons_use(2))
        self.button_4.clicked.connect(lambda : self.channel_buttons_use(3))
        self.button_5.clicked.connect(lambda : self.channel_buttons_use(4))
        self.button_6.clicked.connect(lambda : self.channel_buttons_use(5))
        self.button_7.clicked.connect(lambda : self.channel_buttons_use(6))
        self.button_8.clicked.connect(lambda : self.channel_buttons_use(7))
        self.button_9.clicked.connect(lambda : self.channel_buttons_use(8))
        self.button_volUp.clicked.connect(lambda : self.volume_up_use())
        self.button_volDown.clicked.connect(lambda : self.volume_down_use())
        self.button_mute.clicked.connect(lambda : self.mute_use())

    def power_use(self) -> None:
        """
        A method to control the power status of the television
        """
        self.tv_object.power()
        self.switch_channel_img()

    def channel_up_use(self) -> None:
        """
        A method to increment the television's current channel
        """
        self.tv_object.channel_up()
        self.switch_channel_img()

    def channel_down_use(self) -> None:
        """
        A method to decrement the television's current channel
        """
        self.tv_object.channel_down()
        self.switch_channel_img()

    def channel_buttons_use(self, num: int) -> None:
        """
        A method to handle setting the television's current channel
        """
        self.tv_object.channel_set(num)
        self.switch_channel_img()

    def volume_up_use(self) -> None:
        """
        A method to increment the television's current volume
        """
        self.tv_object.volume_up()
        self.bar_vol.setProperty("value", self.tv_object.get_status()[2])

    def volume_down_use(self) -> None:
        """
        A method to decrement the television's current channel
        """
        self.tv_object.volume_down()
        self.bar_vol.setProperty("value", self.tv_object.get_status()[2])

    def mute_use(self) -> None:
        """
        A method to control the mute status of the television
        """
        self.tv_object.mute()
        self.bar_vol.setProperty("value", self.tv_object.get_status()[2])

    def switch_channel_img(self) -> None:
        """
        A method used to control the current image displayed on the television
        """
        if (self.tv_object.get_status())[0] == True:
            if (self.tv_object.get_status())[1] == 0:
                self.label_image.setPixmap(QPixmap('History_(2021).png'))
            elif (self.tv_object.get_status())[1] == 1:
                self.label_image.setPixmap(QPixmap('Hallmark_Channel_2022_logo.png'))
            elif (self.tv_object.get_status())[1] == 2:
                self.label_image.setPixmap(QPixmap('KMTV3.png'))
            elif (self.tv_object.get_status())[1] == 3:
                self.label_image.setPixmap(QPixmap('KPTM_Fox_42_legal.png'))
            elif (self.tv_object.get_status())[1] == 4:
                self.label_image.setPixmap(QPixmap('TLC_Logo.png'))
            elif (self.tv_object.get_status())[1] == 5:
                self.label_image.setPixmap(QPixmap('WOWT_First_Alert_6_Logo_2024.png'))
            elif (self.tv_object.get_status())[1] == 6:
                self.label_image.setPixmap(QPixmap('KETV_logo.png'))
            elif (self.tv_object.get_status())[1] == 7:
                self.label_image.setPixmap(QPixmap('TNT_Logo_2016.png'))
            elif (self.tv_object.get_status())[1] == 8:
                self.label_image.setPixmap(QPixmap('AMC_logo_2019.png'))
        else:
            self.label_image.setPixmap(QPixmap(''))

        self.label_chIndicator.setText(f"CURRENT CHANNEL: {(self.tv_object.get_status())[1] + 1}")


class Television:
    """
    A class representing details for a television object.
    """
    MIN_VOLUME = 0
    MAX_VOLUME = 100
    MIN_CHANNEL = 0
    MAX_CHANNEL = 8

    def __init__(self) -> None:
        """
        A method to set default values of a television object.
        """
        self.__status = False
        self.__muted = False
        self.__volume = 50
        self.__channel = self.MIN_CHANNEL

    def power(self) -> None:
        """
        A method to toggle whether a television object is powered on.
        """
        if self.__status:
            self.__status = False
        else:
            self.__status = True

    def mute(self) -> None:
        """
        A method to toggle whether a television object is muted.
        """
        if self.__status:
            if self.__muted:
                self.__muted = False
            else:
                self.__muted = True

    def channel_up(self) -> None:
        """
        A method to increase the channel value of a television object.
        """
        if self.__status:
            if self.__channel == self.MAX_CHANNEL:
                self.__channel = self.MIN_CHANNEL
            else:
                self.__channel += 1

    def channel_down(self) -> None:
        """
        A method to decrease the channel value of a television object.
        """
        if self.__status:
            if self.__channel == self.MIN_CHANNEL:
                self.__channel = self.MAX_CHANNEL
            else:
                self.__channel -= 1

    def channel_set(self, num: int) -> None:
            """
            A method to set the channel value of a television object.
            :param num: Channel number the television is to be set to.
            """
            if self.__status:
                self.__channel = num

    def volume_up(self) -> None:
        """
        A method to increase the volume value of a television object.
        """
        if self.__status:
            self.__muted = False
            if self.__volume < self.MAX_VOLUME:
                self.__volume += 5

    def volume_down(self) -> None:
        """
        A method to decrease the volume value of a television object.
        """
        if self.__status:
            self.__muted = False
            if self.__volume > self.MIN_VOLUME:
                self.__volume -= 5

    def get_status(self) -> list:
        """
        A method to relay the television object's state
        :return: A list comprised of the object's current power status, channel and volume.
        """
        return [self.__status, self.__channel, 0 if self.__muted == True else self.__volume]

    def __str__(self) -> str:
        """
        Method to access television object information.
        NOTE: Will likely not be used under normal circumstances.
        :return: Object's information.
        """
        return (f"Power = {self.__status}, Channel = {self.__channel}, Volume = {0 if self.__muted == True else self.__volume}")