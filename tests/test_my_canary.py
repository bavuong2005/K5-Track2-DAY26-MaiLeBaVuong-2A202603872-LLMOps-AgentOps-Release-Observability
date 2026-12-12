from lab.canary import StickyRouter


def test_ramp_preserves_existing_sessions():
    router = StickyRouter()
    router.set_percent(5)
    before = {str(i): router.assign(str(i)) for i in range(1000)}
    assert set(before.values()) == {"stable", "canary"}
    for percent in (25, 50, 100, 0):
        router.set_percent(percent)
        assert {sid: router.assign(sid) for sid in before} == before


def test_abort_drains_without_switching_open_sessions():
    router = StickyRouter()
    router.set_percent(100)
    for sid in ("z", "a"):
        assert router.assign(sid) == "canary"
    assert router.abort() == ["a", "z"]
    assert router.assign("new") == "stable"
    assert router.assign("a") == "canary"
    router.end_session("a")
    assert router.assign("a") == "stable"
    assert router.abort() == ["z"]
