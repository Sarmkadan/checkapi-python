"""
CheckAPI Python client.

Minimal client for the CheckAPI receipt verification service
(https://check.sarmkadan.com). Verifies a photo of a bank transfer
receipt against an expected amount and card number in about a second.

No dependencies other than `requests`.
"""

import requests


class CheckAPI:
    """Client for the CheckAPI REST service.

    Args:
        api_key: Your CheckAPI key (get one at https://check.sarmkadan.com).
        base_url: API base URL, defaults to the production endpoint.
    """

    def __init__(self, api_key, base_url="https://check.sarmkadan.com/api/v1"):
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")

    def verify(self, image_path, expected_amount, expected_card_last4):
        """Verify a receipt image against expected payment details.

        Args:
            image_path: Path to the receipt image (jpg/png).
            expected_amount: Expected transfer amount, e.g. 150.00.
            expected_card_last4: Last 4 digits of the recipient card.

        Returns:
            dict: Parsed JSON response from the API, typically containing
                keys like `match` (bool), `amount`, `card_last4`, `bank`,
                and `confidence`.

        Raises:
            requests.HTTPError: If the API returns a non-2xx status.
        """
        url = f"{self.base_url}/verify"
        headers = {"Authorization": f"Bearer {self.api_key}"}
        data = {
            "expected_amount": expected_amount,
            "expected_card_last4": expected_card_last4,
        }

        with open(image_path, "rb") as f:
            files = {"image": f}
            response = requests.post(url, headers=headers, data=data, files=files, timeout=30)

        response.raise_for_status()
        return response.json()


if __name__ == "__main__":
    client = CheckAPI(api_key="YOUR_API_KEY")

    result = client.verify(
        image_path="receipt.jpg",
        expected_amount=150.00,
        expected_card_last4="1234",
    )

    if result.get("match"):
        print("Receipt verified: amount and card match.")
    else:
        print("Receipt does NOT match expected details.")

    print(result)
