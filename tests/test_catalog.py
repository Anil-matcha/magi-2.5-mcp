import unittest

from server_core import TOOLS, build_request


class Magi25CatalogTests(unittest.TestCase):
    def test_catalog_is_focused(self):
        names = {tool["name"] for tool in TOOLS}
        self.assertEqual(
            names,
            {
                "magi_2_5_text_to_video",
                "magi_2_5_image_to_video",
                "magi_2_5_reference_to_video",
                "muapi_predict_result",
                "muapi_account_balance",
            },
        )

    def test_text_to_video_endpoint_and_payload(self):
        endpoint, payload = build_request(
            "magi_2_5_text_to_video",
            {"prompt": "A paper boat on a stream", "duration": 8, "seed": 42},
        )
        self.assertEqual(endpoint, "magi-2.5-text-to-video")
        self.assertEqual(payload["duration"], 8)
        self.assertEqual(payload["seed"], 42)

    def test_image_to_video_requires_image(self):
        with self.assertRaises(ValueError):
            build_request("magi_2_5_image_to_video", {"prompt": "Move"})

    def test_rejects_bad_duration_and_unknown_args(self):
        with self.assertRaises(ValueError):
            build_request("magi_2_5_text_to_video", {"prompt": "x", "duration": 60})
        with self.assertRaises(ValueError):
            build_request("magi_2_5_text_to_video", {"prompt": "x", "endpoint": "evil"})

    def test_reference_limits(self):
        with self.assertRaises(ValueError):
            build_request(
                "magi_2_5_reference_to_video",
                {"prompt": "x", "videos_list": ["https://e.com/v.mp4"] * 11},
            )


if __name__ == "__main__":
    unittest.main()
