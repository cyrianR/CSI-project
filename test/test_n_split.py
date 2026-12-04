from pathlib import Path

import pytest

from mesh_stream.progressive_mesh.model import ProgressiveMesh
from mesh_stream.progressive_mesh.priority import RandomPriority


def test_write_can_limit_number_of_vsplits(tmp_path):
    mesh = ProgressiveMesh()
    mesh.parse_file("example/suzanne.obj")
    mesh.collapse(20, RandomPriority())

    assert len(mesh.vsplits) == 20

    out = tmp_path / "limited.obja"
    mesh.write(out, n_split=10)

    lines = out.read_text().splitlines()
    assert sum(1 for line in lines if line.startswith("s ")) == 11


def test_write_rejects_n_split_above_computed_vsplits(tmp_path):
    mesh = ProgressiveMesh()
    mesh.parse_file("example/suzanne.obj")
    mesh.collapse(5, RandomPriority())

    with pytest.raises(ValueError, match="n_split"):
        mesh.write(tmp_path / "bad.obja", n_split=6)
