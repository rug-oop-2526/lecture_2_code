class Date:
    '''
    A class represents a date in time.
    Identified by day, month, and year.
    Day, month, year can be modified after
    initialization.
    Setting of these properties triggers
    automatic validation.
    '''
    def __init__(
            self,
            day:int,
            month:int,
            year:int
        ) -> None:
        self._day = day
        self._month = month
        self._year = year

class Contact:
    def __init__(
            self,
            date_of_birth:Date,
        ) -> None:
        self.date_of_birth = date_of_birth
    @property
    def date_of_birth(self)  -> Date:
        return self._date_of_birth
    
    @date_of_birth.setter
    def date_of_birth(self, date:Date) -> None:
        self._date_of_birth = date
