from aiogram.fsm.state import State, StatesGroup


# Хранит основные состояния для процесса поиска и выбора элемента.
class Form(StatesGroup):
    amount = State()
    photo = State()


class Interval(StatesGroup):
    wait_interval = State()
