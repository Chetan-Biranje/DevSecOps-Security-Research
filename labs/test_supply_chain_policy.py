"""Synthetic supply-chain release policy, not a real dependency scanner."""
import unittest


def release_ready(inventory):
    if not isinstance(inventory, list) or not inventory:
        return False
    seen = set()
    for item in inventory:
        if not isinstance(item, dict):
            return False
        key = (item.get("name"), item.get("version"))
        if not all(isinstance(v, str) and v for v in key) or key in seen:
            return False
        seen.add(key)
        if item.get("license_reviewed") is not True or item.get("advisory_reviewed") is not True:
            return False
        if item.get("blocking_advisory") is not False:
            return False
    return True

class SupplyChainTests(unittest.TestCase):
    def setUp(self):
        self.component = {"name": "demo", "version": "1.0", "license_reviewed": True, "advisory_reviewed": True, "blocking_advisory": False}
    def test_reviewed(self):
        self.assertTrue(release_ready([self.component]))
    def test_unknown_advisory(self):
        self.component.pop("blocking_advisory")
        self.assertFalse(release_ready([self.component]))
    def test_duplicate(self):
        self.assertFalse(release_ready([self.component, self.component.copy()]))
    def test_empty(self):
        self.assertFalse(release_ready([]))
