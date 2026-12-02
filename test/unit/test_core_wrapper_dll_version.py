import logging
import shutil
from pathlib import Path

from sir3stoolkit.core import wrapper

LIB = Path(wrapper.__file__).resolve().parents[1] / "lib"


def test_file_version_of_versioned_and_unversioned_dll():
    assert wrapper.Get_Toolkit_Dll_File_Version(str(LIB / "90-15-26" / "Sir3S_Toolkit.dll")) == "90.15.10.0"
    assert wrapper.Get_Toolkit_Dll_File_Version(str(LIB / "90-15-25")) == "1.0.0.0"  # directory, DLL before 90.15.26


def test_file_version_missing_dll_returns_none(tmp_path):
    assert wrapper.Get_Toolkit_Dll_File_Version(str(tmp_path)) is None


def test_file_version_defaults_to_sirgraf_dir(monkeypatch):
    monkeypatch.setattr(wrapper, "SIR3S_SIRGRAF_DIR", str(LIB / "90-15-26"))
    assert wrapper.Get_Toolkit_Dll_File_Version() == "90.15.10.0"


def test_bundled_dll_is_newest_lib_folder():
    folders = sorted((p.parent.name for p in LIB.glob("*/Sir3S_Toolkit.dll")),
                     key=lambda name: tuple(int(x) for x in name.split("-")))
    assert Path(wrapper._bundled_toolkit_dll_path()).parent.name == folders[-1]


def _sirgraf_dir(tmp_path, lib_folder):
    sirgraf = tmp_path / "sirgraf"
    sirgraf.mkdir()
    shutil.copy2(LIB / lib_folder / "Sir3S_Toolkit.dll", sirgraf / "Sir3S_Toolkit.dll")
    return str(sirgraf)


def test_check_warns_for_older_dll(monkeypatch, tmp_path, caplog):
    monkeypatch.setattr(wrapper, "_bundled_toolkit_dll_path", lambda: str(LIB / "90-15-26" / "Sir3S_Toolkit.dll"))
    with caplog.at_level(logging.INFO):
        wrapper._check_toolkit_dll_version(_sirgraf_dir(tmp_path, "90-15-25"))
    warnings = [r.getMessage() for r in caplog.records if r.levelno == logging.WARNING]
    assert len(warnings) == 1 and "1.0.0.0" in warnings[0] and "needs 90.15.10.0" in warnings[0]


def test_check_warns_for_newer_dll(monkeypatch, tmp_path, caplog):
    monkeypatch.setattr(wrapper, "_bundled_toolkit_dll_path", lambda: str(LIB / "90-15-25" / "Sir3S_Toolkit.dll"))
    with caplog.at_level(logging.INFO):
        wrapper._check_toolkit_dll_version(_sirgraf_dir(tmp_path, "90-15-26"))
    assert "newer than 1.0.0.0" in caplog.text


def test_check_logs_match_and_skips_missing_dll(monkeypatch, tmp_path, caplog):
    monkeypatch.setattr(wrapper, "_bundled_toolkit_dll_path", lambda: str(LIB / "90-15-26" / "Sir3S_Toolkit.dll"))
    with caplog.at_level(logging.INFO):
        wrapper._check_toolkit_dll_version(_sirgraf_dir(tmp_path, "90-15-26"))
        wrapper._check_toolkit_dll_version(str(tmp_path / "no_sirgraf"))  # no DLL: nothing logged, no error
    assert [r.levelno for r in caplog.records] == [logging.INFO]
    assert "90.15.10.0 (matches" in caplog.text


# --- Update_Toolkit_Dll() ----------------------------------------------------------------------------

import pytest  # noqa: E402


@pytest.fixture
def update_env(monkeypatch):
    """Outside SirGraf, toolkit not initialized, shipped DLL = the one of lib/90-15-26 (file version 90.15.10.0)."""
    monkeypatch.setattr(wrapper, "is_host_process", lambda: False)
    monkeypatch.setattr(wrapper, "SIR3S_SIRGRAF_DIR", None)
    monkeypatch.setattr(wrapper, "_bundled_toolkit_dll_path", lambda: str(LIB / "90-15-26" / "Sir3S_Toolkit.dll"))


def _stored_sirgraf_dir(monkeypatch, tmp_path, lib_folder):
    """A SirGraf directory with the DLL of lib/<lib_folder>, as the stored one (Read_SirGraf_Config_Path())."""
    sirgraf = _sirgraf_dir(tmp_path, lib_folder)
    monkeypatch.setattr(wrapper, "_resolve_base_path", lambda _: sirgraf)
    return sirgraf


def test_update_replaces_an_older_dll_in_the_stored_sirgraf_dir_without_backup(update_env, monkeypatch, tmp_path):
    sirgraf = _stored_sirgraf_dir(monkeypatch, tmp_path, "90-15-25")
    assert wrapper.Update_Toolkit_Dll() is True
    assert wrapper.Get_Toolkit_Dll_File_Version(sirgraf) == "90.15.10.0"
    assert sorted(p.name for p in Path(sirgraf).iterdir()) == ["Sir3S_Toolkit.dll"]  # no backup or other files


def test_update_does_nothing_if_the_dll_is_current(update_env, monkeypatch, tmp_path):
    sirgraf = _stored_sirgraf_dir(monkeypatch, tmp_path, "90-15-26")
    assert wrapper.Update_Toolkit_Dll() is False
    assert sorted(p.name for p in Path(sirgraf).iterdir()) == ["Sir3S_Toolkit.dll"]


def test_update_keeps_a_newer_dll(update_env, monkeypatch, tmp_path, caplog):
    monkeypatch.setattr(wrapper, "_bundled_toolkit_dll_path", lambda: str(LIB / "90-15-25" / "Sir3S_Toolkit.dll"))
    sirgraf = _stored_sirgraf_dir(monkeypatch, tmp_path, "90-15-26")
    with caplog.at_level(logging.WARNING):
        assert wrapper.Update_Toolkit_Dll() is False
    assert wrapper.Get_Toolkit_Dll_File_Version(sirgraf) == "90.15.10.0"
    assert sorted(p.name for p in Path(sirgraf).iterdir()) == ["Sir3S_Toolkit.dll"]
    assert "update sir3stoolkit instead" in caplog.text


def test_update_without_stored_sirgraf_dir_explains_how_to_store_it(update_env, monkeypatch):
    monkeypatch.setattr(wrapper, "_resolve_base_path", lambda _: None)
    with pytest.raises(wrapper.SIR3S_ToolkitError, match="Write_SirGraf_Config_Path"):
        wrapper.Update_Toolkit_Dll()


def test_update_refuses_a_dll_loaded_in_this_process(update_env, monkeypatch, tmp_path):
    sirgraf = _stored_sirgraf_dir(monkeypatch, tmp_path, "90-15-25")
    monkeypatch.setattr(wrapper, "SIR3S_SIRGRAF_DIR", sirgraf)  # Initialize_Toolkit() was called
    with pytest.raises(wrapper.SIR3S_ToolkitError, match="before Initialize_Toolkit"):
        wrapper.Update_Toolkit_Dll()
    assert wrapper.Get_Toolkit_Dll_File_Version(sirgraf) == "1.0.0.0"


def test_update_refuses_inside_sirgraf(update_env, monkeypatch, tmp_path):
    _stored_sirgraf_dir(monkeypatch, tmp_path, "90-15-25")
    monkeypatch.setattr(wrapper, "is_host_process", lambda: True)
    monkeypatch.setattr(wrapper, "_should_raise", lambda: True)
    with pytest.raises(wrapper.SIR3S_ToolkitError, match="close SirGraf"):
        wrapper.Update_Toolkit_Dll()


def test_update_explains_when_the_dll_cannot_be_written(update_env, monkeypatch, tmp_path):
    _stored_sirgraf_dir(monkeypatch, tmp_path, "90-15-25")

    def locked(*args, **kwargs):
        raise PermissionError(13, "Access is denied")
    monkeypatch.setattr(wrapper.shutil, "copy2", locked)
    with pytest.raises(wrapper.SIR3S_ToolkitError, match="run Python as administrator"):
        wrapper.Update_Toolkit_Dll()


def test_version_warning_names_update_toolkit_dll(monkeypatch, tmp_path, caplog):
    monkeypatch.setattr(wrapper, "_bundled_toolkit_dll_path", lambda: str(LIB / "90-15-26" / "Sir3S_Toolkit.dll"))
    with caplog.at_level(logging.WARNING):
        wrapper._check_toolkit_dll_version(_sirgraf_dir(tmp_path, "90-15-25"))
    assert "wrapper.Update_Toolkit_Dll()" in caplog.text and "new Python process" in caplog.text
