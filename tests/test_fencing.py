import pytest
import game.fencing as mod

CASES = [
    ("fencing_tip_sweep", (1,)),
    ("fencing_clock_align", (1,)),
    ("fencing_blade_commit_gate", (1,)),
    ("fencing_weapon_mask_rebuild", (1,)),
    ("fencing_inertia_reset", (1,)),
    ("fencing_bout_replay_deterministic", (1,)),
    ("load_fencing", (1,)),
    ("simulate_bout", (1,)),
    ("resolve_touch", (1,)),
    ("present_fencing", (1,)),
    ("validate_fencing", (1,)),
    ("metrics_fencing", (1,)),
    ("audit_fencing", (1,)),
    ("fallback_fencing", (1,)),
    ("determinism_fencing", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
