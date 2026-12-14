class User:
    """Represent a user with an ID, username, and email address."""

    def __init__(self, id: int, username: str, email: str):
        """Initialize a User instance.

        Args:
            id (int): The unique identifier of the user.
            username (str): The user's username.
            email (str): The user's email address.
        """
        self.id = id
        self.username = username
        self.email = email

    def get_id(self) -> int:
        """Return the user's unique ID.

        Returns:
            int: The user's ID.
        """
        return self.id

    def get_username(self) -> str:
        """Return the user's username.

        Returns:
            str: The user's username.
        """
        return self.username

    def get_email(self) -> str:
        """Return the user's email address.

        Returns:
            str: The user's email address.
        """
        return self.email


# Create a User instance with sample user information.
user = User(1, "johndoe", "johndoe@example.com")

# Retrieve the user's ID using the get_id() method.
user_id = user.get_id()

# Display the user's ID.
print(f"User ID: {user_id}")
