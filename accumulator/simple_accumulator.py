from typing import List
from .event import Event
from .common import H, HASH_LEN, NIL, highest_divisor_power_of_2 as d, is_power_of_2, zeros, pred
from .factory import AbstractAccumulatorFactory, AbstractAccumulatorManager, AbstractProver, AbstractVerifier

# This module implements the simplest variant of the accumulator.
# Each new accumulator value R_k is defined as:
#   R_k = H(x_k || R_(k - 1) || R_(pred(k)))

# Cost of update: O(1)
# Proof size: O((log n)^2)


class SimpleAccumulator(AbstractAccumulatorManager):
    def __init__(self):
        self.k = 0
        self.S = [NIL]
        self.element_added = Event()

    def __len__(self):
        """Returns `k`, the total number of elements in this accumulator."""
        return self.k

    def increase_counter(self):
        """Increases the counter before adding a new element, and adds a new slot to S if necessary.
        S is extended when the new k is a power of 2 greater than 1."""
        self.k += 1
        if self.k > 1 and is_power_of_2(self.k):
            self.S.append(None)

    def get_state(self, i: int) -> bytes:
        """Return the accumulator's value R_i, as long as `i` is the largest number divisible by d(i)
        and not greater than k.
        Return NIL if i == 0.
        """
        return NIL if i == 0 else self.S[zeros(i)]

    def get_root(self) -> bytes:
        """Return the current value of the accumulator."""
        return self.get_state(self.k)

    def add(self, x: bytes) -> bytes:
        """Insert the new element `x` into the accumulator."""
        assert len(x) == HASH_LEN
        self.increase_counter()

        prev_state = self.get_state(self.k - 1)
        other_state = self.get_state(self.k - d(self.k))

        data = x + prev_state + other_state
        result = H(data)

        self.S[zeros(self.k)] = result

        self.element_added.notify(self.k, x, result)
        return result


class SimpleProver(AbstractProver):
    """
    Listens to updates from a `SimpleAccumulator`, and stores the necessary information to create
    witnesses for any element added to the accumulator after this instance is created.
    """
    def __init__(self, accumulator: SimpleAccumulator):
        self.elements = dict([(0, NIL)])
        self.R = dict([(0, NIL)])
        self.accumulator = accumulator
        accumulator.element_added += self.element_added

    def element_added(self, k: int, x: bytes, r: bytes):
        """Listener for events from the accumulator.
        Records each added element, and the corresponding accumulator value."""
        self.elements[k] = x
        self.R[k] = r

    def prove(self, j: int) -> List[bytes]:
        """Produce a witness for the j-th element added to the accumulator"""
        return self.prove_from(len(self.accumulator), j)

    def prove_from(self, i: int, j: int) -> List[bytes]:
        """Produce a witness for the j-th element of the accumulator, starting from the root when
        the i-th element was added."""
        assert j <= i
        assert i in self.elements and i - 1 in self.R and pred(i) in self.R

        w = [self.elements[i], self.R[i - 1], self.R[pred(i)]]
        if i > j:
            if pred(i) >= j:
                w += self.prove_from(pred(i), j)
            else:
                w += self.prove_from(i - 1, j)

        return w


class SimpleVerifier(AbstractVerifier):
    def verify(self, Ri: bytes, i: int, j: int, w: List[bytes], x: bytes) -> bool:
        """
        Verify that `w` is a valid proof that the `j`-th element added to the accumulator is `x`,
        given that the value of the accumulator after the `i`-th element was added is `Ri`.
        """
        if j <= 0 or j > i:
            return False
        if len(w) < 3:
            return False

        x_i, R_prev, R_pred = w[0:3]
        if len(x_i) != HASH_LEN or len(R_prev) != HASH_LEN or len(R_pred) != HASH_LEN:
            return False

        # verify that H(x_i||R_prev||R_pred) == Ri
        if H(x_i + R_prev + R_pred) != Ri:
            return False

        if i == j:
            return x_i == x and len(w) == 3
        else:  # i > j
            if pred(i) >= j:
                return self.verify(R_pred, pred(i), j, w[3:], x)
            else:
                return self.verify(R_prev, i - 1, j, w[3:], x)


class SimpleAccumulatorFactory(AbstractAccumulatorFactory):
    def create_accumulator(self):
        accumulator_manager = SimpleAccumulator()
        prover = SimpleProver(accumulator_manager)
        verifier = SimpleVerifier()
        return accumulator_manager, prover, verifier
