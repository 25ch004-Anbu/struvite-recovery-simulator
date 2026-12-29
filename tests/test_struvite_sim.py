from struvite_sim.struvite import struvite_si


def test_si_peaks_in_alkaline_window():
    assert struvite_si(8.8) > struvite_si(6.0)
    assert struvite_si(8.8) > 0.0
