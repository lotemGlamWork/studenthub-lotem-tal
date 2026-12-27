from copy import deepcopy


class ShoppingService:

    def __init__(self, course_service):
        self.course_service = course_service
        self._cart = {}

    def add_to_cart(self, course_id):
        if course_id in self._cart:
            return False

        course = self.course_service.get_course_by_id(course_id)

        if course is None:
            raise ValueError(f"Course '{course_id}' not found.")

        self._cart[course_id] = course
        return True

    def get_cart(self):
        return deepcopy(list(self._cart.values()))

    def calculate_total(self, strategy_for_department):
        total = 0.0

        for course in self._cart.values():
            strategy = strategy_for_department(course["department"])

            total += self.course_service.calculate_price(
                strategy, course["price"]
            )

        return total