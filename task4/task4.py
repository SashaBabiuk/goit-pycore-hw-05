from difflib import get_close_matches
from functools import wraps

from phone_utils import prepare_phone


def input_error(func):
    @wraps(func)
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Enter the argument for the command"
        except KeyError:
            return "Enter user name."
        except IndexError:
            return "Enter the argument for the command"

    return inner


def parse_input(user_input: str) -> tuple[str, list[str]]:
    command, *args = user_input.split()
    return command.lower(), args


@input_error
def greeting(command: str) -> str:
    return "How can I help you?"


@input_error
def close_bot(command: str) -> str:
    return "Good bye!"


@input_error
def add_contact(
    args: list[str],
    contacts: dict[str, str],
) -> str:
    name, phone = args

    if name in contacts:
        return (
            "Contact already exists. "
            "Use 'change' command to update the phone number."
        )

    phone = prepare_phone(phone)

    if phone is None:
        return "Invalid phone number."

    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(
    args: list[str],
    contacts: dict[str, str],
) -> str:
    name, phone = args

    if name not in contacts:
        return "Contact not found."

    phone = prepare_phone(phone)

    if phone is None:
        return "Invalid phone number."

    contacts[name] = phone
    return "Contact updated."


@input_error
def show_phone(
    args: list[str],
    contacts: dict[str, str],
) -> str:
    name = args[0]

    try:
        return contacts[name]
    except KeyError:
        similar_names = get_close_matches(
            name,
            contacts.keys(),
            n=1,
            cutoff=0.6,
        )

        if similar_names:
            return (
                "Contact not found. "
                f"Did you mean '{similar_names[0]}'?"
            )

        raise


@input_error
def show_all(contacts: dict[str, str]) -> str:
    if not contacts:
        return "No contacts found."

    return "\n".join(
        f"{name}: {phone}"
        for name, phone in contacts.items()
    )


def main():
    contacts = {}

    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ").strip()

        if not user_input:
            continue

        command, args = parse_input(user_input)

        match command:
            case "close" | "exit":
                print(close_bot(command))
                break

            case "hello":
                print(greeting(command))

            case "add":
                print(add_contact(args, contacts))

            case "change":
                print(change_contact(args, contacts))

            case "phone":
                print(show_phone(args, contacts))

            case "all":
                print(show_all(contacts))

            case _:
                print("Invalid command.")


if __name__ == "__main__":
    main()