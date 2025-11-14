from aiogram.fsm.state import State, StatesGroup

class RegistrationForm(StatesGroup):
    name = State()
    email = State()
    event_date = State()
    participation_type = State()
    contact_method = State()
    contacts = State()