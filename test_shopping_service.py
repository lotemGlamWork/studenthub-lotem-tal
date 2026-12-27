import pytest

from data import COURSES_DB
from services import CourseService
from shopping_service import ShoppingService
from student import Student
from main import choose_pricing_strategy


@pytest.fixture
def shopping_service():
    course_service = CourseService(db=COURSES_DB)
    return ShoppingService(course_service)


# AC1 - Adding an existing course
def test_add_existing_course(shopping_service):
    assert shopping_service.add_to_cart("101") is True

    cart = shopping_service.get_cart()

    assert len(cart) == 1
    assert cart[0]["id"] == "101"


# AC2 - Preventing duplicate courses
def test_add_duplicate_course(shopping_service):
    shopping_service.add_to_cart("101")

    assert shopping_service.add_to_cart("101") is False
    assert len(shopping_service.get_cart()) == 1


# AC3 - Adding a non-existing course
def test_add_invalid_course(shopping_service):
    shopping_service.add_to_cart("101")
    original_cart = shopping_service.get_cart()

    with pytest.raises(ValueError):
        shopping_service.add_to_cart("999")

    assert shopping_service.get_cart() == original_cart


# AC4 - Calculating the total with discounts
@pytest.mark.parametrize(
    "student, expected_total",
    [
        (Student("1", "Dana", "cs"), 210.0),
        (Student("2", "Yossi", "math"), 200.0),
        (Student("3", "Noa", "cs", is_excellent=True), 165.0),
    ]
)
def test_calculate_total(shopping_service, student, expected_total):
    shopping_service.add_to_cart("101")
    shopping_service.add_to_cart("901")

    total = shopping_service.calculate_total(
        lambda dept: choose_pricing_strategy(student, dept)
    )

    assert total == pytest.approx(expected_total)


# Edge case - Empty cart
def test_empty_cart_total(shopping_service):
    student = Student("1", "Dana", "cs")

    total = shopping_service.calculate_total(
        lambda dept: choose_pricing_strategy(student, dept)
    )

    assert total == 0