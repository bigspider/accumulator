from typing import Tuple
from accumulator.common import H, NIL
from accumulator.factory import AbstractAccumulatorManager, AbstractProver, AbstractVerifier


# pylint: disable=no-member

plain_elements = ["some", "small", "list", "of", "distinct", "elements"]
elements = [H(el) for el in plain_elements]


class BaseAccumulatorTestSuite:
    """Contains the tests that are common for all the accumulators"""

    def get_instances(self) -> Tuple[AbstractAccumulatorManager, AbstractProver, AbstractVerifier]:
        raise NotImplementedError

    def assertAccumulatorEqual(self, acc1, acc2):
        """
        Implementations must have this method, which must verify if two instances of accumulator are structurally
        identical; in other words, the state of the accumulator manager should be deterministic and not depend on its
        history. Tests using this method help verify that.
        """
        raise NotImplementedError

    def test_size(self):
        acc, _, __ = self.get_instances()
        self.assertEqual(len(acc), 0)
        for i in range(len(elements)):
            acc.add(elements[i])
            self.assertEqual(len(acc), i + 1)

    def test_prove_verify_trivial(self):
        # Test with a proof for the latest element
        acc, prover, verifier = self.get_instances()

        for i in range(len(elements)):
            acc.add(elements[i])

        w = prover.prove(len(elements))
        result = verifier.verify(acc.get_root(), len(acc), len(elements), w, elements[-1])
        self.assertTrue(result)

    def test_prove_from_verify_trivial(self):
        # Test with a proof for a past elements, but starting from its own root
        acc, prover, verifier = self.get_instances()

        acc.add(elements[0])
        acc.add(elements[1])
        acc.add(elements[2])
        acc.add(elements[3])
        root_4 = acc.get_root()

        acc.add(elements[4])
        acc.add(elements[5])

        w = prover.prove_from(4, 4)
        result = verifier.verify(root_4, 4, 4, w, elements[4-1])
        self.assertTrue(result)

    def test_prove_verify_all(self):
        acc, prover, verifier = self.get_instances()
        R = [NIL]
        for el in elements:
            acc.add(el)
            R.append(acc.get_root())

        for j in range(1, len(elements) + 1):
            w = prover.prove(j)

            result = verifier.verify(acc.get_root(), len(acc), j, w, elements[j-1])
            self.assertTrue(result)

    def test_verify_rejects_wrong_element_and_index(self):
        acc, prover, verifier = self.get_instances()
        for el in elements:
            acc.add(el)

        root = acc.get_root()
        n = len(acc)
        w = prover.prove(2)

        # Wrong element
        self.assertFalse(verifier.verify(root, n, 2, w, elements[0]))
        self.assertFalse(verifier.verify(root, n, 2, w, H("not in accumulator")))
        # Invalid indices
        self.assertFalse(verifier.verify(root, n, 0, w, elements[0]))
        self.assertFalse(verifier.verify(root, n, -1, w, elements[0]))
        self.assertFalse(verifier.verify(root, n, n + 1, w, elements[0]))
        # Wrong root
        self.assertFalse(verifier.verify(H("wrong root"), n, 2, w, elements[1]))

    def test_verify_rejects_truncated_and_trailing_witness(self):
        acc, prover, verifier = self.get_instances()
        for el in elements:
            acc.add(el)

        root = acc.get_root()
        n = len(acc)
        for j in (1, n):
            w = prover.prove(j)
            # Every truncated prefix must cleanly return False (never raise IndexError)
            for cut in range(len(w)):
                self.assertFalse(verifier.verify(root, n, j, w[:cut], elements[j - 1]))
            # Trailing garbage must be rejected
            self.assertFalse(verifier.verify(root, n, j, w + [H("extra")], elements[j - 1]))

    def test_verify_rejects_concatenation_split_forgery(self):
        acc, prover, verifier = self.get_instances()
        for el in elements:
            acc.add(el)

        root = acc.get_root()
        n = len(acc)
        w = prover.prove(n)
        # Shift 1 byte from w[0] (x_n) into w[1] so w[0] + w[1] (+ ...) hashes identically
        forged_x = w[0][:-1]
        forged_w = [forged_x, w[0][-1:] + w[1]] + w[2:]
        self.assertFalse(verifier.verify(root, n, n, forged_w, forged_x))
