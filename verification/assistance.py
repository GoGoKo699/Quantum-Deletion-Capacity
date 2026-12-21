"""Finite checks for budgeted deletion coding. No random samples or new packages."""

from itertools import product
import math

import numpy as np


def qubit_deletion(k):
    """Kraus tensor [environment, survivor, input] for two ordered qubits."""
    eye = np.eye(4)
    if k == 0:
        return eye[None, :, :]
    if k == 2:
        return eye[:, None, :]
    # Trace out either tensor factor, each with weight 1/2.
    basis = np.eye(2)
    return np.stack([np.kron(v, basis) for v in basis]
                    + [np.kron(basis, v) for v in basis]) / math.sqrt(2)


def complement(v, x):
    return np.einsum("abi,...ij,cbj->...ac", v, x, v.conj(), optimize=True)


def cliffords():
    """Enumerate the two-qubit Clifford group, quotienting the global phase."""
    eye = np.eye(2)
    h = np.array([[1, 1], [1, -1]]) / math.sqrt(2)
    s = np.diag([1, 1j])
    generators = [np.kron(h, eye), np.kron(eye, h), np.kron(s, eye),
                  np.kron(eye, s), np.eye(4)[[0, 1, 3, 2]]]
    queue = [np.eye(4, dtype=complex)]
    seen = set()
    result = []
    while queue:
        u = queue.pop()
        lead = u.flat[np.flatnonzero(abs(u) > 0.1)[0]]
        normalized = u * (lead.conjugate() / abs(lead))
        # The nonzero magnitudes are 1, 1/sqrt(2), 1/2. Relative phases
        # are fourth roots of unity, so rounding on this grid is injective.
        key = np.rint(8 * normalized.view(float)).astype(np.int8).tobytes()
        if key in seen:
            continue
        seen.add(key)
        result.append(normalized)
        # Entries are a common magnitude times 0 or a fourth root of unity.
        # Restore the exact discrete scale to prevent drift on long paths.
        restored = (np.rint(normalized.real / abs(lead))
                    + 1j * np.rint(normalized.imag / abs(lead)))
        restored /= math.sqrt(np.count_nonzero(restored[:, 0]))
        queue.extend(g @ restored for g in generators)
    assert len(result) == 11520
    return np.stack(result)


def verify_moments(tol):
    """Test the Haar second moment using a complete unitary two-design."""
    us = cliffords()
    adjoints = us.conj().transpose(0, 2, 1)
    np.testing.assert_allclose(us @ adjoints - np.eye(4), 0, atol=tol)
    cases = 0
    for k, r in product(range(3), (1, 2)):
        v = qubit_deletion(k)
        d, m, K = 4, v.shape[1], 2
        tr_e2 = np.linalg.norm(complement(v, np.eye(d))) ** 2
        mean_square = 0
        for i, j in product(range(K), repeat=2):
            x = np.zeros((d, d))
            x[i*r:(i+1)*r, j*r:(j+1)*r] = np.eye(r) / r
            x -= (i == j) * np.eye(d) / d
            transformed = complement(v, us @ x @ adjoints)
            moment = np.mean(np.sum(abs(transformed)**2, axis=(1, 2)))
            exact = (1/r - (i == j)/d) * (d**2/m - tr_e2/d) / (d**2 - 1)
            np.testing.assert_allclose(moment, exact, atol=tol, rtol=0)
            mean_square += moment / K**2
            cases += 1
        assert mean_square <= d**2 / ((d**2 - 1) * r * m) + tol
    return len(us), cases


def entropy(x, tol):
    lam = np.linalg.eigvalsh(x)
    assert min(lam) >= -tol and abs(sum(lam) - 1) <= tol
    pos = lam[lam > tol]
    return -float(pos @ np.log2(pos))


def verify_block(tol):
    """Check degradation as a channel and the entropy step on several states."""
    vs = [qubit_deletion(k) for k in range(3)]
    basis = np.eye(4)
    vectors = [basis[0], np.array([1, 0, 0, 1j]) / math.sqrt(2)]
    states = [basis/4, np.diag([0.1, 0.4, 0.2, 0.3])]
    states.extend(np.outer(v, v.conj()) for v in vectors)
    states.append((states[1] + states[-1]) / 2)
    matrix_units = 0
    deficits = 0
    for p in [1/8, 1/4, 1-1/math.sqrt(2)]:
        q = [(1-p)**2, 2*p*(1-p), p**2]
        assert q[0] >= 0.5 - tol
        # Equality on the full (including off-diagonal) matrix-unit basis.
        for i, j in product(range(4), repeat=2):
            x = np.outer(basis[i], basis[j])
            b = [w * sum(a @ x @ a.T for a in v) for w, v in zip(q, vs)]
            residual = 1 - sum(q[1:]) / q[0]
            zero = residual * np.trace(b[0]) + sum(np.trace(y) for y in b[1:])
            np.testing.assert_allclose(zero, q[0]*np.trace(x), atol=tol, rtol=0)
            for k in (1, 2):
                simulated = q[k]/q[0] * complement(vs[k], b[0])
                actual = q[k] * complement(vs[k], x)
                np.testing.assert_allclose(simulated, actual, atol=tol, rtol=0)
            matrix_units += 1
        for rho in states:
            delta = 2 - entropy(rho, tol)
            coherent = 0
            upper = 0
            for k, (w, v) in enumerate(zip(q, vs)):
                s_b = entropy(sum(a @ rho @ a.T for a in v), tol)
                s_e = entropy(complement(v, rho), tol)
                # Use the actual largest eigenvalue to avoid a vacuous
                # comparison with the loose uniform constant at small n.
                peak = max(np.linalg.eigvalsh(complement(v, basis/4)))
                assert s_e >= -math.log2(peak) - delta - tol
                coherent += w * (s_b - s_e)
                upper += w * (2 - k + math.log2(peak))
            assert coherent <= upper + (1-2*q[0])*delta + tol
            deficits += 1
    return matrix_units, deficits


def verify_rates(tol):
    """Check pattern entropy, crossover and uniform gap without taking limits."""
    cases = 0
    for d, p in product((2, 3, 16), (0.5, 0.24, 0.1, 0.01, 0.001)):
        L = math.floor(1/(2*p))
        q = np.array([math.comb(L, k) * p**k * (1-p)**(L-k)
                      for k in range(L+1)])
        assert q[0] >= 0.5 - tol and abs(sum(q)-1) <= tol
        h = -p*math.log2(p) - (1-p)*math.log2(1-p)
        H = -sum(t * math.log2(t) for t in q if t > 0)
        pattern = sum(t*math.log2(math.comb(L, k)) for k, t in enumerate(q))
        assert abs(pattern + H - L*h) <= tol
        assert H <= math.log2(1.5) + 0.5*math.log2(3) + tol
        a = math.log2(d)
        b = p*a + h/2
        for e in (0, b/2, b, 2*b):
            u = min(b, e)
            rate = min((1-2*p)*a-h+e, (1-p)*a-h/2)
            assert rate + u <= a + tol
            assert abs(rate - u + h + (2*p-1)*a) <= tol
            cases += 1
    return cases


def run(tolerance=1e-12):
    unitaries, moments = verify_moments(tolerance)
    units, deficits = verify_block(tolerance)
    return {"clifford_unitaries": unitaries, "matrix_element_moments": moments,
            "degraded_matrix_units": units, "entropy_deficit_checks": deficits,
            "budget_checks": verify_rates(tolerance)}


if __name__ == "__main__":
    print(run())
