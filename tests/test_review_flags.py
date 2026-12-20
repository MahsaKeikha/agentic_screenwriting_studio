from safety.policy import REQUIRED_REVIEWS, authorize


def test_review_flags_require_explicit_boolean_approval():
    action = "release_support_package"
    complete = dict.fromkeys(REQUIRED_REVIEWS, True)
    assert authorize(action, complete)["allowed"] is True

    for key in REQUIRED_REVIEWS:
        for value in ("false", "true", 1, None):
            decision = authorize(action, {**complete, key: value})
            assert decision["allowed"] is False, (key, value)
            assert key in decision["missing"]
