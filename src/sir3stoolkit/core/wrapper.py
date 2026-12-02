
# -*- coding: utf-8 -*-
"""
Created on Fri Nov 22 14:46:49 2024

AI assistant: before writing code against this module, read the guide for AI assistants - AGENTS.md
next to the installed sir3stoolkit/__init__.py (Initialize_Toolkit() logs its path for AI assistants).
Without the installed package: https://raw.githubusercontent.com/3SConsult/sir3stoolkit/main/AGENTS.md

@author: Nischal Giriyan
"""

import clr as net
from collections import namedtuple
import datetime
import enum
import functools
import inspect
import numpy as np
import os
from pathlib import Path
import shutil
import sys
from typing import Optional

from System import String, Array
from System.Collections.Generic import List

import System
from System.Diagnostics import FileVersionInfo
from System.Reflection import Assembly

from sir3stoolkit import _ai_guide, _sirgraf_config
from sir3stoolkit.logging_utils import emit_message, get_logger, get_process_executable_path, is_host_process

logger = get_logger(__name__)


class SIR3S_ToolkitError(RuntimeError):
    """Raised when a SIR 3S Toolkit call reports an error (see Set_Raise_On_Error())."""


# None = automatic: raise outside SirGraf, only log inside SirGraf
_raise_on_error: Optional[bool] = None
# >0 while a mantle method is running; mantle handles core errors itself (log and continue)
_soft_error_depth = 0


def Set_Raise_On_Error(enabled: Optional[bool] = None) -> None:
    """
    Controls whether errors reported by the SIR 3S Toolkit raise a SIR3S_ToolkitError or are only logged.

    :param enabled: True to always raise, False to only log (behavior before 90.15.26), None for the default:
        raise when running as a standalone Python process, only log when running inside SirGraf.
    :type enabled: Optional[bool]
    :return: None
    :rtype: None
    :description: Errors from core calls made inside mantle methods are always only logged, as mantle handles
        them itself.
    """
    global _raise_on_error
    _raise_on_error = enabled


def _should_raise() -> bool:
    if _soft_error_depth > 0:
        return False
    if _raise_on_error is None:
        return not is_host_process()
    return _raise_on_error


def _soft_errors(func):
    """Decorator: core errors inside func are only logged, never raised."""
    @functools.wraps(func)
    def inner(*args, **kwargs):
        global _soft_error_depth
        _soft_error_depth += 1
        try:
            return func(*args, **kwargs)
        finally:
            _soft_error_depth -= 1
    return inner


def _parse_timestamp(timestamp: str) -> datetime.datetime:
    """Parse a toolkit timestamp like '2026-04-29 14:30:00.000 +02:00'."""
    return datetime.datetime.strptime(timestamp.strip(), "%Y-%m-%d %H:%M:%S.%f %z")


def _log_message(message, level: Optional[str] = None):
    """Route output through module logging with optional explicit level. Raises on errors, see Set_Raise_On_Error()."""
    if level is None:
        emit_message(logger, message)
        lower_text = str(message).lower()
        is_error = lower_text.startswith("error") or lower_text.startswith("could not")
    else:
        normalized_level = str(level).strip().lower()
        is_error = normalized_level == "error"
        if is_error:
            logger.error(str(message))
        elif normalized_level == "warning":
            logger.warning(str(message))
        else:
            logger.info(str(message))

    if is_error and _should_raise():
        raise SIR3S_ToolkitError(str(message))


# Global variables
SIR3S_SIRGRAF_DIR = None

# User defined types
textProperties = namedtuple("textProperties",
                            ["x", "y", "color", "textContent", "angle_degree", "faceName",
                             "heightPt", "isBold", "isItalic", "isUnderline", "idRef", "description"])

numericalDisplayProperties = namedtuple("numericalDisplayProperties",
                                        ["x", "y", "color", "angle_degree", "faceName",
                                         "heightPt", "isBold", "isItalic", "isUnderline",
                                         "description", "forResult", "tkObserved", "elemPropertyNameOrResult",
                                         "prefix", "unit", "numDec", "absValue"])

fontInformation = namedtuple("fontInformation",
                             ["textContent", "color", "angle_degree", "faceName",
                              "heightPt", "isBold", "isItalic", "isUnderline"])

hydraulicProfile = namedtuple("hydraulicProfile", ["childrenUID", "nodesVL", "linksVL", "xVL", "nodesRL", "linksRL", 
                                                   "xRL", "nrOfBranches", "xOffSet", "xOffsetRelativeToParent", "length",
                                                   "tkArticulationNode"])
# User defined Enum class using EnumMeta

class DotNetEnumMeta(enum.EnumMeta):
    @classmethod
    def __prepare__(metacls, cls, bases, dotnet_enum=None, assembly_ext=None):
        classdict = super().__prepare__(cls, bases)

        if dotnet_enum:
            if assembly_ext is None:
                raise ValueError("assembly_ext must be provided when using dotnet_enum.")

            # Load the assembly from disk
            assembly_path = os.path.join(SIR3S_SIRGRAF_DIR, assembly_ext)
            if not os.path.exists(assembly_path):
                raise FileNotFoundError(f"Assembly not found at: {assembly_path}")

            assembly = Assembly.LoadFrom(assembly_path)

            dotnet_type = None
            for t in assembly.GetTypes():
                if t.Name == dotnet_enum and t.IsEnum:
                    dotnet_type = t
                    break

            if dotnet_type is None:
                raise ValueError(f"Could not find .NET enum '{dotnet_enum}' in assembly.")

            # Populate Python enum with values from .NET enum
            for field in dotnet_type.GetFields():
                if not field.IsSpecialName:
                    classdict[field.Name] = int(field.GetRawConstantValue())

        return classdict

    def __new__(metacls, cls, bases, classdict, **kwargs):
        return super().__new__(metacls, cls, bases, classdict)


def create_dotnet_enum(name: str, dotnet_enum: str, assembly_ext: str):
    return DotNetEnumMeta(
        name,
        (enum.Enum,),
        DotNetEnumMeta.__prepare__(name, (enum.Enum,), dotnet_enum=dotnet_enum, assembly_ext=assembly_ext),
        dotnet_enum=dotnet_enum,
        assembly_ext=assembly_ext
    )


# Init

def _read_base_path_from_config(config_file: Path) -> Optional[str]:
    resolved = _sirgraf_config.read_path_from_file(config_file)
    if resolved is None:
        _log_message(f"[Initialization] Config file '{config_file}' does not contain a usable path.", level="warning")
    return resolved


def _missing_sirgraf_path_message() -> str:
    return (
        "No SirGraf directory given and none stored. Pass it, e.g. "
        "wrapper.Initialize_Toolkit(r\"C:\\3S\\SIR 3S\\SirGraf-90-15-00-24_Quebec-Upd2\"), or store it once with "
        f"wrapper.Write_SirGraf_Config_Path(r\"...\") - it is stored in {_sirgraf_config.get_user_config_file()} and kept "
        "when sir3stoolkit is updated. (Up to version 90.15.26 the path was stored inside the package, where every "
        "update replaced it - if you stored it with such a version, store it once more.)"
    )


def _read_base_path_from_host_app() -> Optional[str]:
    """Return host application directory when running inside SirGraf.exe."""
    try:
        app_binary_path = get_process_executable_path()
        if app_binary_path is None:
            return None

        app_binary_name = Path(app_binary_path).name.lower()
        if app_binary_name != "sirgraf.exe":
            _log_message(f"[Initialization] Host application is '{app_binary_name}', not 'SirGraf.exe'. Toolkit is attempted to be initialized inside a non-SirGraf process ...", level="info")
            return None

        app_dir = str(Path(app_binary_path).parent)
        _log_message(f"[Initialization] Using host application path from SirGraf.exe: {app_dir}", level="info")
        return app_dir
    except Exception as ex:
        _log_message(f"[Initialization] Failed to inspect host application binary: {ex}", level="warning")
        return None


def _resolve_base_path(basePath: Optional[str]) -> Optional[str]:
    if basePath is not None and str(basePath).strip() != "":
        resolved = str(basePath).strip()
        if not Path(resolved).is_dir():
            raise FileNotFoundError(f"[Initialization] Provided SirGraf path does not exist or is not a directory: {resolved}")
        _log_message(f"[Initialization] Using provided SirGraf path: {resolved}", level="info")
        return resolved

    resolved_from_host = _read_base_path_from_host_app()
    if resolved_from_host is not None:
        if not Path(resolved_from_host).is_dir():
            raise FileNotFoundError(
                f"[Initialization] Host SirGraf path does not exist or is not a directory: {resolved_from_host}"
            )
        return resolved_from_host

    return Read_SirGraf_Config_Path()


def Read_SirGraf_Config_Path() -> Optional[str]:
    """Read the SirGraf directory path stored with ``Write_SirGraf_Config_Path()``.

    Reads the first non-empty, non-comment line of the first config file that has one (see
    ``sir3stoolkit._sirgraf_config``): ``config.local.txt`` in the package folder (developer override),
    then the per-user file ``%LOCALAPPDATA%\\sir3stoolkit\\config.txt``, which is kept when sir3stoolkit
    is updated, then ``config.txt`` in the package folder (shipped preset to the default SirGraf
    installation folder; replaced by every update).

    :raises FileNotFoundError: If the stored path does not exist or is not a directory.
    :return: The stored SirGraf directory path, or ``None`` if none is stored.
    :rtype: Optional[str]
    """
    config_files = _sirgraf_config.get_config_files()
    for config_file in config_files:
        if not config_file.exists():
            continue

        resolved = _read_base_path_from_config(config_file)
        if resolved is not None:
            if not Path(resolved).is_dir():
                raise FileNotFoundError(
                    f"[Initialization] SirGraf path from config '{config_file}' does not exist or is not a directory: "
                    f"{resolved} - pass your SirGraf directory to Initialize_Toolkit(), or store it once with "
                    f"Write_SirGraf_Config_Path() (stored in {_sirgraf_config.get_user_config_file()}, kept when "
                    f"sir3stoolkit is updated).")
            _log_message(f"[Initialization] Using SirGraf path from config '{config_file}': {resolved}", level="info")
            return resolved

    _log_message(f"[Initialization] No SirGraf path stored (looked in: {', '.join(str(f) for f in config_files)}).",
                 level="info")
    return None


def Write_SirGraf_Config_Path(basePath: str) -> None:
    """Store the SirGraf directory path, so ``Initialize_Toolkit()`` works without one.

    The path is validated to exist and then written, normalized to forward slashes (e.g.
    ``C:/3S/SIR 3S/SirGraf-90-15-00-24_Quebec-Upd2``), to the per-user file
    ``%LOCALAPPDATA%\\sir3stoolkit\\config.txt``: it is kept when sir3stoolkit is updated or reinstalled
    and applies to every Python environment of the Windows user on this computer. Only if that file cannot
    be written, the path is written to ``config.txt`` in the package folder (with a warning: the next update
    replaces it). If the developer override ``config.local.txt`` exists in the package folder, the path is
    written there instead. (Up to version 90.15.26 it was always written to ``config.txt`` in the package.)

    :param basePath: Full path to the SirGraf directory to persist.
    :type basePath: str
    :raises FileNotFoundError: If ``basePath`` does not exist or is not a directory.
    :raises SIR3S_ToolkitError: If no config file can be written - pass the path to ``Initialize_Toolkit()``
        then (outside SirGraf; inside SirGraf the error is only logged, see ``Set_Raise_On_Error()``).
    :return: None
    :rtype: None
    """
    resolved = str(basePath).strip()
    if not Path(resolved).is_dir():
        raise FileNotFoundError(f"[Initialization] Provided SirGraf path does not exist or is not a directory: {resolved}")

    try:
        target_config_file = _sirgraf_config.write_configured_path(resolved)
    except OSError as ex:
        _log_message(f"[Initialization] Could not store the SirGraf path, neither in "
                     f"'{_sirgraf_config.get_user_config_file()}' nor in '{_sirgraf_config.get_package_config_file()}': "
                     f"{ex}. Pass it to Initialize_Toolkit() instead.", level="error")
        return
    _log_message(f"[Initialization] Wrote SirGraf path to config file '{target_config_file}': "
                 f"'{Path(resolved).as_posix()}'", level="info")
    if target_config_file == _sirgraf_config.get_package_config_file():
        _log_message(f"[Initialization] '{_sirgraf_config.get_user_config_file()}' could not be written - the SirGraf "
                     f"path was stored in the package instead, which the next sir3stoolkit update replaces.",
                     level="warning")


_TOOLKIT_DLL_NAME = "Sir3S_Toolkit.dll"


def _version_tuple(version: str) -> tuple:
    return tuple(int(part) for part in version.split("."))


def _bundled_toolkit_dll_path() -> Optional[str]:
    """Sir3S_Toolkit.dll shipped with this sir3stoolkit version: the one in the newest lib/<version>/ folder."""
    lib_dir = Path(__file__).resolve().parents[1] / "lib"
    dlls = [p for p in lib_dir.glob(f"*/{_TOOLKIT_DLL_NAME}") if all(x.isdigit() for x in p.parent.name.split("-"))]
    if not dlls:
        return None
    return str(max(dlls, key=lambda p: tuple(int(x) for x in p.parent.name.split("-"))))


def Get_Toolkit_Dll_File_Version(dllPath: Optional[str] = None) -> Optional[str]:
    """Read the file version of a Sir3S_Toolkit.dll (Windows: file properties > Details > File version).

    Sir3S_Toolkit.dll carries a file version from sir3stoolkit 90.15.26 on (file version 90.15.10.0);
    earlier DLLs all report 1.0.0.0. The release notes list the file version of the DLL each sir3stoolkit
    version needs (column "dll changed + file version"). Initialize_Toolkit() checks this automatically:
    it logs the file version of the DLL in the SirGraf directory and warns if it differs from the DLL
    shipped with the installed sir3stoolkit version.

    :param dllPath: Path to a Sir3S_Toolkit.dll, or to a directory containing one. Default: the
        Sir3S_Toolkit.dll in the SirGraf directory - the one Initialize_Toolkit() was called with, or,
        before that, the one it would resolve (host application, path stored with Write_SirGraf_Config_Path()).
    :type dllPath: Optional[str]
    :return: The file version as "major.minor.build.revision", e.g. "90.15.10.0", or None if no
        Sir3S_Toolkit.dll was found.
    :rtype: Optional[str]
    """
    if dllPath is None:
        dllPath = SIR3S_SIRGRAF_DIR if SIR3S_SIRGRAF_DIR is not None else _resolve_base_path(None)
        if dllPath is None:
            _log_message("[Initialization] No SirGraf directory known; call Initialize_Toolkit() or pass dllPath.", level="warning")
            return None
    path = Path(dllPath)
    if path.is_dir():
        path = path / _TOOLKIT_DLL_NAME
    if not path.is_file():
        _log_message(f"[Initialization] No {_TOOLKIT_DLL_NAME} found at '{path}'.", level="warning")
        return None
    info = FileVersionInfo.GetVersionInfo(str(path))
    return f"{info.FileMajorPart}.{info.FileMinorPart}.{info.FileBuildPart}.{info.FilePrivatePart}"


def _check_toolkit_dll_version(sirgraf_dir: str) -> None:
    """Log the file version of the SirGraf directory's Sir3S_Toolkit.dll; warn if it differs from the
    one shipped with this sir3stoolkit version. Never raises - only informs."""
    try:
        bundled_path = _bundled_toolkit_dll_path()
        if bundled_path is None or not (Path(sirgraf_dir) / _TOOLKIT_DLL_NAME).is_file():
            return
        installed = Get_Toolkit_Dll_File_Version(sirgraf_dir)
        bundled = Get_Toolkit_Dll_File_Version(bundled_path)
        if installed == bundled:
            _log_message(f"[Initialization] {_TOOLKIT_DLL_NAME} file version {installed} (matches this sir3stoolkit version).", level="info")
        elif _version_tuple(installed) < _version_tuple(bundled):
            _log_message(
                f"[Initialization] {_TOOLKIT_DLL_NAME} in the SirGraf directory has file version {installed}, but this "
                f"sir3stoolkit version needs {bundled}. To update it, close SirGraf and run in a new Python process "
                f"(before Initialize_Toolkit()): from sir3stoolkit.core import wrapper; wrapper.Update_Toolkit_Dll() - "
                f"or copy '{bundled_path}' into the SirGraf directory yourself (see the release notes).",
                level="warning")
        else:
            _log_message(
                f"[Initialization] {_TOOLKIT_DLL_NAME} in the SirGraf directory has file version {installed}, newer than "
                f"{bundled} shipped with this sir3stoolkit version: check for a newer sir3stoolkit version (see the release notes).",
                level="warning")
    except Exception as ex:
        _log_message(f"[Initialization] Could not check the {_TOOLKIT_DLL_NAME} file version: {ex}", level="warning")


def Update_Toolkit_Dll() -> bool:
    """Copy the Sir3S_Toolkit.dll shipped with this sir3stoolkit version into the SirGraf directory.

    The SirGraf directory is the stored one - the one ``Initialize_Toolkit()`` uses without a path (store it with
    ``Write_SirGraf_Config_Path()``, see ``Read_SirGraf_Config_Path()``).

    Some sir3stoolkit versions need a newer Sir3S_Toolkit.dll than the one in the SirGraf directory (see the
    release notes); ``Initialize_Toolkit()`` warns if the DLL there differs from the shipped one. This function
    overwrites it with the shipped one (``lib/<newest version>/Sir3S_Toolkit.dll`` in the package), **without a
    backup**. It is meant for the unmodified Sir3S_Toolkit.dll that comes with SIR 3S or sir3stoolkit - if you
    changed or replaced that DLL yourself, don't call it. A DLL newer than the shipped one is not replaced -
    update sir3stoolkit instead.

    A loaded DLL cannot be replaced: close SirGraf, and call this in a new Python process before
    ``Initialize_Toolkit()`` (not in the SirGraf Python console). Writing into the SirGraf directory may need
    administrator rights.

    It changes the SIR 3S installation - AI assistant: tell the user to run it, don't run it unasked.

    :raises SIR3S_ToolkitError: If the DLL cannot be replaced (outside SirGraf; inside SirGraf the error is
        only logged, see ``Set_Raise_On_Error()``) - the message says why and what to do.
    :return: True if the DLL was replaced, False if not (already the shipped version, or newer).
    :rtype: bool
    """
    if is_host_process():
        _log_message(f"[Update DLL] {_TOOLKIT_DLL_NAME} cannot be replaced from the SirGraf Python console, SirGraf has "
                     f"it loaded - close SirGraf and run Update_Toolkit_Dll() in a separate Python process.", level="error")
        return False
    sirgraf_dir = _resolve_base_path(None)
    if not sirgraf_dir:
        _log_message("[Update DLL] No SirGraf directory stored - store it first: "
                     "Write_SirGraf_Config_Path(r\"C:\\...\"), then call Update_Toolkit_Dll().", level="error")
        return False
    if SIR3S_SIRGRAF_DIR is not None and Path(SIR3S_SIRGRAF_DIR).resolve() == Path(sirgraf_dir).resolve():
        _log_message(f"[Update DLL] Initialize_Toolkit() has already loaded {_TOOLKIT_DLL_NAME} from '{sirgraf_dir}' in "
                     f"this Python process, so it cannot be replaced - start a new Python process and call "
                     f"Update_Toolkit_Dll() before Initialize_Toolkit().", level="error")
        return False
    bundled_path = _bundled_toolkit_dll_path()
    if bundled_path is None:
        _log_message(f"[Update DLL] This sir3stoolkit installation contains no {_TOOLKIT_DLL_NAME}.", level="error")
        return False
    bundled = Get_Toolkit_Dll_File_Version(bundled_path)
    target = Path(sirgraf_dir) / _TOOLKIT_DLL_NAME
    installed = Get_Toolkit_Dll_File_Version(str(target)) if target.is_file() else None
    if installed == bundled:
        _log_message(f"[Update DLL] {_TOOLKIT_DLL_NAME} in '{sirgraf_dir}' already has file version {installed} - nothing to do.",
                     level="info")
        return False
    if installed is not None and _version_tuple(installed) > _version_tuple(bundled):
        _log_message(f"[Update DLL] {_TOOLKIT_DLL_NAME} in '{sirgraf_dir}' has file version {installed}, newer than {bundled} "
                     f"shipped with this sir3stoolkit version - not replaced: update sir3stoolkit instead "
                     f"(pip install --upgrade sir3stoolkit).", level="warning")
        return False

    try:
        shutil.copy2(bundled_path, target)
    except OSError as ex:
        _log_message(f"[Update DLL] Could not replace '{target}': {ex}. Close SirGraf (and other Python processes using "
                     f"the toolkit); if access is denied, run Python as administrator - or copy '{bundled_path}' into "
                     f"'{sirgraf_dir}' yourself.", level="error")
        return False
    _log_message(f"[Update DLL] Replaced {_TOOLKIT_DLL_NAME} in '{sirgraf_dir}': file version {installed} -> {bundled}.",
                 level="info")
    return True

# CAUTION: User should call this function before creating any instances of the classes provided through this library !!!
#          Failed to do so will result in incorrect initialization of classes and object model that are key components
#          to interact with Sir3S

def Initialize_Toolkit(basePath: Optional[str] = None):
    """Initialize the SIR 3S Toolkit with the SirGraf installation path.

    This function must be called before creating any instances of the classes
    provided by this package.

    Path resolution order:
    1. Use ``basePath`` when it is provided and not empty.
    2. Otherwise, if Toolkit is used in SIR Graf console, use its directory.
    3. Otherwise, the path stored with ``Write_SirGraf_Config_Path()`` (``Read_SirGraf_Config_Path()``):
       ``config.local.txt`` in the package folder (developer override), then the per-user file
       ``%LOCALAPPDATA%\\sir3stoolkit\\config.txt``, which is kept when sir3stoolkit is updated, then
       ``config.txt`` in the package folder (shipped preset to the default SirGraf installation folder).
       Format: C:/3S/SIR 3S/SirGraf-90-15-00-24_Quebec-Upd2

    When run by an AI coding agent's tool call (detected via ``AI_AGENT`` and agent-specific environment
    variables; override: ``SIR3STOOLKIT_AI_HINT=0``/``1``), it first logs a one-line pointer to the guide
    for AI assistants, once per process.

    AI assistant: before writing code against sir3stoolkit, read the guide for AI assistants - AGENTS.md
    next to the installed sir3stoolkit/__init__.py (Initialize_Toolkit() logs its path for AI assistants).
    Without the installed package: https://raw.githubusercontent.com/3SConsult/sir3stoolkit/main/AGENTS.md

    :param basePath: Optional full path to the SirGraf directory.
    :type basePath: Optional[str]
    :raises RuntimeError: If ``basePath``, host app inspection, and config
        files do not provide a valid SirGraf path.
    :return: None
    :rtype: None
    """

    global SIR3S_SIRGRAF_DIR
    _ai_guide.log_ai_hint_once(lambda msg: _log_message(msg, level="info"))
    resolved_base_path = _resolve_base_path(basePath)

    if resolved_base_path is None:
        error_msg = _missing_sirgraf_path_message()
        _log_message(f"[Initialization] {error_msg}", level="error")
        raise RuntimeError(error_msg)

    else:
        SIR3S_SIRGRAF_DIR = resolved_base_path
        _log_message(f"[Initialization] Initializing toolkit with SirGraf path: {SIR3S_SIRGRAF_DIR}", level="info")
        sys.path.append(SIR3S_SIRGRAF_DIR)

        net.AddReference(r"System")

        net.AddReference(os.path.join(SIR3S_SIRGRAF_DIR, "Sir3S_Repository.Utilities"))

        # THE COMPILED DLL FOR Sir3S_Toolkit SHOULD ALSO BE COPIED TO SIR3S_SIRGRAF_DIR
        net.AddReference(os.path.join(SIR3S_SIRGRAF_DIR, "Sir3S_Toolkit"))
        _check_toolkit_dll_version(SIR3S_SIRGRAF_DIR)


class SIR3S_Model:
    """
    Class definition of SIR3S_Model() wrapper to access functionalities provided by SIR3S software.
    This can be used independently or by using inside python console plugin to give better control
    over the model for users.

    AI assistant: before writing code against sir3stoolkit, read the guide for AI assistants - AGENTS.md
    next to the installed sir3stoolkit/__init__.py (Initialize_Toolkit() logs its path for AI assistants).
    Without the installed package: https://raw.githubusercontent.com/3SConsult/sir3stoolkit/main/AGENTS.md
    """

    def __init_subclass__(cls, **kwargs):
        # Mantle methods handle core errors themselves (log and continue), so core calls made
        # inside them must not raise - only core calls made directly by the user do.
        super().__init_subclass__(**kwargs)
        if not cls.__module__.startswith("sir3stoolkit.mantle"):
            return
        for name, attr in list(vars(cls).items()):
            if inspect.isfunction(attr) and not (name.startswith("__") and name.endswith("__")):
                setattr(cls, name, _soft_errors(attr))

    def __init__(self):
        # Basic imports to dlls provided by SirGraf
        # This will only work if Initialize_Toolkit() is called in the same context
        import Sir3S_Repository.Utilities as Util
        import Sir3S_Toolkit.Model as Sir3SToolkit

        # Create the toolkit
        self.toolkit = Util.StaticUI.Toolkit
        if (self.toolkit is None):
            self.toolkit = Sir3SToolkit.CSir3SToolkitFactory.CreateToolkit(None, SIR3S_SIRGRAF_DIR, r"90-15-00-01")
        if (self.toolkit is None):
            _log_message("[Model Class Initialization] Error in initializing the toolkit", level="error")
        else:
            _log_message("[Model Class Initialization] Initialization complete")

        # Create all necessay Enums for user
        self.ObjectTypes = create_dotnet_enum("ObjectTypes", "Sir3SObjectTypes", "Sir3S_Repository.Interfaces.dll")
        self.ProviderTypes = create_dotnet_enum("ProviderTypes", "SirDBProviderType", "Sir3S_Repository.Interfaces.dll")
        self.NetworkType = create_dotnet_enum("NetworkType", "NetworkType", "Sir3S_Repository.Interfaces.dll")
        self.ObjectTypes_TableNames = create_dotnet_enum("ObjectTypes_TableNames", "Sir3SObjectTypes_TableNames", "Sir3S_Repository.Interfaces.dll")
        self.CalculationType = create_dotnet_enum("CalculationType", "CalculationType", "Sir3S_Repository.Interfaces.dll")
        self._dotnet_enum_type_objecttype = self._load_dotnet_enum("Sir3SObjectTypes", "Sir3S_Repository.Interfaces.dll")
        self._dotnet_enum_type_providertype = self._load_dotnet_enum("SirDBProviderType", "Sir3S_Repository.Interfaces.dll")
        self._dotnet_enum_type_networktype = self._load_dotnet_enum("NetworkType", "Sir3S_Repository.Interfaces.dll")
        self._dotnet_enum_type_objecttype_tablenames = self._load_dotnet_enum("Sir3SObjectTypes_TableNames", "Sir3S_Repository.Interfaces.dll")
        self._dotnet_enum_type_calculationtype = self._load_dotnet_enum("CalculationType",  "Sir3S_Repository.Interfaces.dll")

        # Variable to enable or disable output comments
        self.outputComments = True

        # Variable to enable or disable ObjectTypes_TableNames as return values wherever applicable
        self.IsOutput_ObjectTypes_TableNames = False

        # Model identifier (e.g. "M-1-0-1") of the currently open model, set by OpenModel() or OpenModelXml(). None if no model has
        # been opened yet.
        self.Mid = None

        # Path to the currently open model's source file: self.dbFile (database, set by OpenModel()) or
        # self.xmlFile (XML, set by OpenModelXml()). Exactly one of the two is set for a genuinely open model;
        # both are None if no model has been opened yet.
        self.dbFile = None
        self.xmlFile = None

    def _load_dotnet_enum(self, enum_name, assembly_ext):
        if assembly_ext is None:
            raise ValueError("assembly_ext must be provided when using dotnet_enum.")

        assembly_path = os.path.join(SIR3S_SIRGRAF_DIR, assembly_ext)
        assembly = Assembly.LoadFrom(assembly_path)
        for t in assembly.GetTypes():
            if t.Name == enum_name and t.IsEnum:
                return t
        raise ValueError(f".NET enum '{enum_name}' not found.")

    def to_dotnet_enum(self, py_enum_member):
        # Extract the type of Enum
        enum_type = type(py_enum_member)
        
        # Check if it's an Enum member
        if not isinstance(py_enum_member, enum.Enum):
            raise TypeError(f"Expected Enum member, got {enum_type}")
        
        # Use the integer value of Python enum member to create .NET enum
        if enum_type in (self.ObjectTypes, self.ObjectTypes_TableNames):
            return System.Enum.ToObject(self._dotnet_enum_type_objecttype, py_enum_member.value)
        elif (enum_type == self.ProviderTypes):
            return System.Enum.ToObject(self._dotnet_enum_type_providertype, py_enum_member.value)
        elif (enum_type == self.NetworkType):
            return System.Enum.ToObject(self._dotnet_enum_type_networktype, py_enum_member.value)
        elif (enum_type == self.CalculationType):
            return System.Enum.ToObject(self._dotnet_enum_type_calculationtype, py_enum_member.value)
        else:
            raise TypeError(f"Unknown enum type {enum_type}")

    def to_python_enum(self, dotnet_enum_member, py_enum_type):
        if dotnet_enum_member is None:
            return None

        # Get the integer value of the .NET enum
        dotnet_value = int(dotnet_enum_member)

        # Map to Python enum by value
        return py_enum_type(dotnet_value)

    def StartTransaction(self, SessionName: str):
        """
        Start a transaction with the given session name.

        :param SessionName: A meaningful name to start a transaction; Empty string or None will lead to error.
        :type SessionName: str
        :return: None
        :rtype: None
        :description: This method is a wrapper method for StartTransaction() from toolkit.
        If Modifications on a Model are intended, it is recommended to make a Call
        of StartTransaction(), then do all the Modifications you need. And then call
        EndTransaction() as soon as you are finished with Modifications. This helps
        the Software to keep Track of Modifications, so the User can Undo/Redo them 
        on the main UI (SirGraf).
        """
        isTransactionStarted, message = self.toolkit.StartTransaction(SessionName)
        if not isTransactionStarted:
            _log_message(message)
        else:
            if message == "":
                if self.outputComments:
                    _log_message("Now you can make changes to the model")
            else:
                _log_message(message)

    def EndTransaction(self):
        """
        End the current transaction.

        :return: None
        :rtype: None
        :description: This method is a wrapper method for EndTransaction() from toolkit.
        If Modifications on a Model are intended, it is recommended to make a Call
        of StartTransaction(), then do all the Modifications you need. And then call
        EndTransaction() as soon as you are finished with Modifications. This helps
        the Software to keep Track of Modifications, so the User can Undo/Redo them 
        on the main UI (SirGraf).
        """
        isTransactionEnded, message = self.toolkit.EndTransaction()
        if not isTransactionEnded:
            _log_message(message)
        else:
            if message == "":
                if self.outputComments:
                    _log_message("Transaction has ended. Please open up a new transaction if you want to make further changes")
            else:
                _log_message(message)

    def StartEditSession(self, SessionName: str):
        """
        Start an edit session with the given session name.

        :param SessionName: A meaningful name to start a session.
        :type SessionName: str
        :return: None
        :rtype: None
        :description: This method is a wrapper method for StartEditSession() from toolkit.
        Recommended for fast bulk Changes (e.g. Changing the Values of 40 thousands Nodes in a 
        single Task). Similar to StartTransaction(), EndEditSession() should be called after
        the Caller is done with all his bulk Changes.
        """
        isTransactionStarted, message = self.toolkit.StartEditSession(SessionName)
        if not isTransactionStarted:
            _log_message(message)
        else:
            if message == "":
                if self.outputComments:
                    _log_message("Now you can make changes to the model")
            else:
                _log_message(message)

    def EndEditSession(self):
        """
        End the current edit session.

        :return: None
        :rtype: None
        :description: This method is a wrapper method for EndEditSession() from toolkit.
        Closes an already started EditSession.
        Should always be called after a Call of StartEditSession() and all the Modifications applied.
        """
        isTransactionEnded, message = self.toolkit.EndEditSession()
        if not isTransactionEnded:
            _log_message(message)
        else:
            if message == "":
                if self.outputComments:
                    _log_message("Edit Session has ended. Please open up a new session if you want to make further changes")
            else:
                _log_message(message)

    def GetCurrentTimeStamp(self) -> str:
        """
        Returns the value of the current time stamp.

        :return: Current time stamp.
        :rtype: str
        :description: This is a wrapper method to access the get method for the property CurrentTimestamp from toolkit.
        """
        return self.toolkit.CurrentTimestamp

    def SetCurrentTimeStamp(self, timestamp: str):
        """
        Sets the current time stamp.

        :param timestamp: Time stamp value to be set.
        :type timestamp: str
        :return: None
        :rtype: None
        :description: This is a wrapper method to access the set method for the property CurrentTimestamp from toolkit.
        """
        self.toolkit.CurrentTimestamp = timestamp

    def GetValue(self, Tk: str, propertyName: str) -> tuple[str, str]:
        """
        Gets the value for the given element's property.

        :param Tk: The pk/tk of the element in question.
        :type Tk: str
        :param propertyName: Property of the element for which you want the value.
        :type propertyName: str
        :return: Value and type of the value returned.
        :rtype: tuple[str, str]
        :description: This is a wrapper method for GetValue() from toolkit; Watch out for error message for more information.
        Reads the Value of the Property of an Element and also returns the 
        Type name [string/float/double/int/bool] of that Property as a tuple of value and type.
        """
        value, isFound, valueType, error = self.toolkit.GetValue(Tk, propertyName)
        if value is None:
            _log_message(f"Error: {error}")
        return value, valueType

    def SetValue(self, Tk: str, propertyName: str, Value: str):
        """
        Sets the value for the given element's property.

        :param Tk: The pk/tk of the element in question.
        :type Tk: str
        :param propertyName: Property of the element for which you want to set the value.
        :type propertyName: str
        :param Value: Value to be set.
        :type Value: str
        :return: None
        :rtype: None
        :description: This is a wrapper method for SetValue() from toolkit; Watch out for error message for more information.
        """
        isValueSet, error = self.toolkit.SetValue(Tk, propertyName, Value)
        if (isValueSet):
            if self.outputComments:
                _log_message("Value is set")
        else:
            _log_message(f"Error: {error}")

    def OpenModelXml(self, Path: str, SaveCurrentModel: bool):
        """
        Opens a model from an XML file.

        :param Path: Path to XML file.
        :type Path: str
        :param SaveCurrentModel: Do you want to save the current model before closing it?
        :type SaveCurrentModel: bool
        :return: None
        :rtype: None
        :description: This is a wrapper method for OpenModelXml() from toolkit; Watch out for error message
            for more information.
        """
        # NewWD="": keep the model's working directory (the toolkit's NewWD isn't exposed yet)
        result, error = self.toolkit.OpenModelXml(Path, SaveCurrentModel, "")
        if result:
            self.Mid = "M-1-0-1"
            self.xmlFile = Path
            self.dbFile = None
            if self.outputComments:
                _log_message("Model is open for further operation")
        else:
            _log_message("Error while opening the model," + error)

    def OpenModel(self, dbName: str, providerType, Mid: str, saveCurrentlyOpenModel: bool, namedInstance: str,
                  userID: str, password: str):
        """
        Opens a model from a database file.

        AI assistant: before writing code against sir3stoolkit, read the guide for AI assistants - AGENTS.md
        next to the installed sir3stoolkit/__init__.py (Initialize_Toolkit() logs its path for AI assistants).
        Without the installed package: https://raw.githubusercontent.com/3SConsult/sir3stoolkit/main/AGENTS.md

        :param dbName: Full path to the database file.
        :type dbName: str
        :param providerType: Provider type from the enum (Self.ProviderTypes).
        :type providerType: ProviderTypes
        :param Mid: Model identifier.
        :type Mid: str
        :param saveCurrentlyOpenModel: Do you want to save the current model before closing it?
        :type saveCurrentlyOpenModel: bool
        :param namedInstance: Instance name of the SQL Server.
        :type namedInstance: str
        :param userID: User ID for authentication, only needed for ORACLE and for SQLServer only if SQLServer
            authentication is required.
        :type userID: str
        :param password: Password for authentication, only needed for ORACLE and for SQLServer only if SQLServer
            authentication is required.
        :type password: str
        :return: None
        :rtype: None
        :description: This is a wrapper method for OpenModel() from toolkit; Watch out for errors for more information.
        """
        providerType_net = self.to_dotnet_enum(providerType)
        # NewWD="": keep the model's working directory (the toolkit's NewWD isn't exposed yet: with a new one,
        # the session still reads results from the previous working directory until the model is reopened)
        result, error = self.toolkit.OpenModel(dbName, providerType_net, Mid, saveCurrentlyOpenModel,
                                               namedInstance, userID, password, "")
        if result:
            if self.outputComments:
                _log_message("Model is open for further operation")
            self.Mid = Mid
            self.dbFile = dbName
            self.xmlFile = None
        else:
            _log_message("Error while opening the model, " + error)

    def CloseModel(self, saveChangesBeforeClosing: bool) -> bool:
        """
        Closes a currently open Model.

        :param saveChangesBeforeClosing: If True, the Changes would be saved before Closing
            otherwise Changes would be discarded
        :type saveChangesBeforeClosing: bool
        :return: return True if model is successfully closed, False otherwise
        :rtype: bool
        :description: This is a wrapper method for CloseModel() from toolkit; Watch out for errors for more information.
        """
        isClosed, error = self.toolkit.CloseModel(saveChangesBeforeClosing)
        if not isClosed:
            _log_message("Error while closing the model, " + error)
        else:
            self.Mid = None
            self.dbFile = None
            self.xmlFile = None
        return isClosed

    def ExecCalculation(self, waitForSirCalcToExit: bool):
        """
        Executes the model calculation.

        :param waitForSirCalcToExit: Do you want to wait for SirCalc engine to exit before proceeding?
        :type waitForSirCalcToExit: bool
        :return: None
        :rtype: None
        :description: This is a wrapper method for ExecCalculation() from toolkit; Watch out for errors for more information.
            If waitForSirCalcToExit is True, the calculation is checked afterwards. Reported as errors: a SirCalc lock file
            (*_SirCalcIsRunning.tmp) left in the working directory (SirCalc crashed; a new calculation removes it), no
            results, results ending before the end of the simulation time frame (SirCalc crashed during the simulation)
            and EXSTAT=3 (bad or invalid results). Reported as warnings: EXSTAT=1 (user
            interrupt) and EXSTAT=2 (questionable results). EXSTAT is stored per timestamp, separately for the stationary
            and the transient calculation, so it is checked at the stationary and at the last timestamp.
        """
        isExecuted, error = self.toolkit.ExecCalculation(waitForSirCalcToExit)
        if not isExecuted:
            _log_message(f"Could not start Model Calculation: {error}")
            return
        if waitForSirCalcToExit:
            self._check_calculation_status()
        if self.outputComments:
            _log_message("Model Calculation is complete")

    _TRANSIENT_CALCULATION_TYPES = ("LowFreq", "Quasi_Stat", "HighFreq_AUTO", "HighFreq_CHAR", "Instat_FiniteDiff")

    def _check_calculation_status(self):
        working_directory = self.GetWorkingDirectory()
        lock_files = sorted(Path(working_directory).rglob("*_SirCalcIsRunning.tmp")) if working_directory else []
        if lock_files:
            _log_message(f"Error: SirCalc lock file '{lock_files[0]}' still exists after the Model Calculation: SirCalc crashed. "
                         "See the SirCalc console output for details.")
            return

        # Read directly from the toolkit: GetTimeStamps() reports no timestamps as an error itself
        timestamps, _, timestamp_stat, _, _ = self.toolkit.GetTimeStamps()
        timestamps = list(timestamps)
        general_sections = self.GetTksofElementType(self.ObjectTypes.GeneralSection)
        if not timestamps or not general_sections:
            _log_message("Error: Model Calculation produced no results, SirCalc probably failed. See the SirCalc console output for details.")
            return

        if str(self.GetCalculationType()) in self._TRANSIENT_CALCULATION_TYPES and timestamp_stat:
            _, termination_time = self.GetSimulationTimeFrame()
            try:
                missing = (_parse_timestamp(timestamp_stat) + datetime.timedelta(seconds=float(termination_time))
                           - _parse_timestamp(timestamps[-1])).total_seconds()
            except ValueError:
                missing = 0
            if missing > 0:
                _log_message(f"Error: Model Calculation results end at {timestamps[-1]}, {missing:g} s before the end of the simulation "
                             "time frame. SirCalc probably crashed during the simulation. See the SirCalc console output for details.")
                return

        checked = [t for t in dict.fromkeys([timestamp_stat, timestamps[-1]]) if t]
        exit_statuses = {t: self.GetResultfortimestamp(t, general_sections[0], "EXSTAT")[0] for t in checked}
        for timestamp, exit_status in exit_statuses.items():
            if exit_status in ("", "3"):
                _log_message(f"Error: Model Calculation finished with bad or invalid results (EXSTAT={exit_status or 'missing'} at {timestamp}).")
                return
        for timestamp, exit_status in exit_statuses.items():
            if exit_status == "2":
                _log_message(f"Model Calculation finished with questionable results (EXSTAT=2 at {timestamp}).", level="warning")
            elif exit_status == "1":
                _log_message(f"Model Calculation was interrupted by the user (EXSTAT=1 at {timestamp}).", level="warning")

    def GetTimeStamps(self) -> tuple[list, str, str, str]:
        """
        Gets all available timestamps as ISO formatted strings.

        :return: Array with all available timestamps as ISO formatted strings.
        :rtype: tuple[list, str, str, str]
        :description: This is a wrapper method for GetTimeStamps() from toolkit; Watch out for errors for more information.
        """
        timestamps, error, tsStat, tsMin, tsMax = self.toolkit.GetTimeStamps()
        if len(timestamps) == 0:
            _log_message(f"Error : {error}")
        return list(timestamps), tsStat, tsMin, tsMax

    def GetTksofElementType(self, ElementType) -> list:
        """
        Gets all Tk's belonging to the elements of the specified type.

        :param ElementType: Object type defined in the enum.
        :type ElementType: ObjectTypes
        :return: List of all Tk's belonging to the elements of type 'ElementType'.
        :rtype: list
        :description: This is a wrapper method for GetAllElementKeys() from toolkit.
        """
        Tk_list = None
        ElementType_net = self.to_dotnet_enum(ElementType)
        Tk_list = self.toolkit.GetAllElementKeys(ElementType_net)
        if list(Tk_list) is None:
            _log_message(f"Couldn't retrieve any Tk of element type {ElementType}")
        return list(Tk_list)

    def GetNetworkType(self):
        """
        Gets the network type.

        :return: Network type defined in the enum.
        :rtype: NetworkType
        :description: This is a wrapper method for GetNetworkType() from toolkit.
        """
        netType_net = self.toolkit.GetNetworkType()
        return self.to_python_enum(netType_net, self.NetworkType)

    def IsMainContainer(self, fkCont: str) -> bool:
        """
        Tests if the provided Key (TK) is the Key of the main container of the model.

        :param fkCont: Tk of the object in question.
        :type fkCont: str
        :return: Boolean value indicating if it is the main container.
        :rtype: bool
        :description: This is a wrapper method for IsMainContainer() from toolkit.
        """
        return self.toolkit.IsMainContainer(fkCont)

    def GetMainContainer(self):
        """
        Finds the main container of the model and returns its Key (TK).

        :return: Tk of the main container and object type.
        :rtype: tuple[str, ObjectTypes]
        :description: This is a wrapper method for GetMainContainer() from toolkit.
        """
        Tk, objType_net, error = self.toolkit.GetMainContainer()
        if self.IsOutput_ObjectTypes_TableNames:
            objType = self.to_python_enum(objType_net, self.ObjectTypes_TableNames)
        else:
            objType = self.to_python_enum(objType_net, self.ObjectTypes)
        if Tk == "-1":
            _log_message("Error: " + error)
        return Tk, objType

    def GetElementInfo(self, Tk: str):
        """
        Gets the element information.

        :param Tk: The pk/tk of the element in question.
        :type Tk: str
        :return: None
        :rtype: None
        :description: This is a wrapper method for GetElementInfo() from toolkit; Watch out for errors for more information.
        Gets a short ToolTip Text for a SIR 3S Element.
        """
        info, error = self.toolkit.GetElementInfo(Tk)
        if info == "":
            _log_message(f"Error is : {error}")
        else:
            _log_message(f"Info: {info}")

    def GetNumberOfElements(self, ElementType) -> int:
        """
        Gets the total number of elements of the specified type.

        :param ElementType: Object type defined in the enum.
        :type ElementType: ObjectTypes
        :return: Total number of elements of type 'ElementType'.
        :rtype: int
        :description: This is a wrapper method for GetNumberOfElements() from toolkit.
        """
        ElementType_net = self.to_dotnet_enum(ElementType)
        return self.toolkit.GetNumberOfElements(ElementType_net)

    def GetPropertiesofElementType(self, ElementType) -> list:
        """
        Gets all properties belonging to the element of the specified type.

        :param ElementType: Object type defined in the enum.
        :type ElementType: ObjectTypes
        :return: List of all properties belonging to the element of type 'ElementType'.
        :rtype: list
        :description: This is a wrapper method for GetPropertyNames() from toolkit.
        """
        Properties_list = None
        ElementType_net = self.to_dotnet_enum(ElementType)
        Properties_list = self.toolkit.GetPropertyNames(ElementType_net)
        if list(Properties_list) is None:
            _log_message(f"Couldn't retrieve any Properties for the element type {ElementType}")
        return list(Properties_list)

    def GetObjectTypeof_Key(self, Key: str):
        """
        Gets the type of object the input Key belongs to.

        :param Key: The pk/tk of the element in question.
        :type Key: str
        :return: Type of object the input Key belongs to.
        :rtype: ObjectTypes
        :description: This is a wrapper method for GetObjectTypeOf_Key() from toolkit; Watch out for
        errors for more information.
        """
        objectType_net = self.toolkit.GetObjectTypeOf_Key(Key)
        if self.IsOutput_ObjectTypes_TableNames:
            return self.to_python_enum(objectType_net, self.ObjectTypes_TableNames)
        else:
            return self.to_python_enum(objectType_net, self.ObjectTypes)

    def DeleteElement(self, Tk: str):
        """
        Deletes the specified element.

        :param Tk: The pk/tk of the element to be deleted.
        :type Tk: str
        :return: None
        :rtype: None
        :description: This is a wrapper method for DeleteElement() from toolkit; Watch out for errors for more information.
        """
        isDeleted, info, error = self.toolkit.DeleteElement(Tk)
        if not isDeleted:
            _log_message(f"Error: {error}")
        else:
            if self.outputComments:
                _log_message("Element deleted successfully")

    def InsertElement(self, ElementType, IdRef: str) -> str:
        """
        Inserts a new element of the specified type.

        :param ElementType: Object type defined in the enum to be inserted.
        :type ElementType: ObjectTypes
        :param IdRef: Id reference.
        :type IdRef: str
        :return: Tk of the element inserted.
        :rtype: str
        :description: This is a wrapper method for InsertElement() from toolkit; Watch out for errors for more information.
        """
        ElementType_net = self.to_dotnet_enum(ElementType)
        result, error = self.toolkit.InsertElement(ElementType_net, IdRef)
        if result == "-1":
            _log_message(f"Error : {error}")
        else:
            if self.outputComments:
                _log_message(f"Element inserted successfully into the model with Tk: {result}")
        return result

    def NewModel(self, dbName: str, providerType, netType, modelDescription: str, namedInstance: str,
                 userID: str, password: str):
        """
        Creates a new model.

        :param dbName: Full path to the database file.
        :type dbName: str
        :param providerType: Provider type from the enum.
        :type providerType: ProviderTypes
        :param netType: Network type.
        :type netType: NetworkType
        :param modelDescription: Description of the model to be created.
        :type modelDescription: str
        :param namedInstance: Instance name of the SQL Server.
        :type namedInstance: str
        :param userID: User ID for authentication, only needed for ORACLE and for SQLServer only if SQLServer
            authentication is required.
        :type userID: str
        :param password: Password for authentication, only needed for ORACLE and for SQLServer only if SQLServer
            authentication is required.
        :type password: str
        :return: None
        :rtype: None
        :description: This is a wrapper method for NewModel() from toolkit; Watch out for errors for more information.
        """
        providerType_net = self.to_dotnet_enum(providerType)
        netType_net = self.to_dotnet_enum(netType)
        modelIdentifier, error = self.toolkit.NewModel(dbName, providerType_net, netType_net, modelDescription,
                                                       namedInstance, userID, password)
        if modelIdentifier == "-1":
            _log_message(f"Error : {error}")
        else:
            if self.outputComments:
                _log_message(f"New model is created with the model identifier: {modelIdentifier}")

    def ConnectConnectingElementWithNodes(self, Tk: str, keyOfNodeI: str, keyOfNodeK: str):
        """
        Connects the specified connecting element with nodes.

        :param Tk: Tk of the connecting object.
        :type Tk: str
        :param keyOfNodeI: Tk of node I (one of the elements that needs to be connected).
        :type keyOfNodeI: str
        :param keyOfNodeK: Tk of node K (other element that needs to be connected).
        :type keyOfNodeK: str
        :return: None
        :rtype: None
        :description: This is a wrapper method for ConnectConnectingElementWithNodes() from toolkit; Watch out
            for errors for more information.
        """
        result, error = self.toolkit.ConnectConnectingElementWithNodes(Tk, keyOfNodeI, keyOfNodeK)
        if not result:
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("Objects connected successfully")

    def ConnectBypassElementWithNode(self, Tk: str, keyOfNodeI: str):
        """
        Connects the specified bypass element with a node.

        :param Tk: Tk of the connecting object.
        :type Tk: str
        :param keyOfNodeI: Tk of node I (element that needs to be connected).
        :type keyOfNodeI: str
        :return: None
        :rtype: None
        :description: This is a wrapper method for ConnectBypassElementWithNode() from toolkit; Watch out for errors
            for more information.
        """
        result, error = self.toolkit.ConnectBypassElementWithNode(Tk, keyOfNodeI)
        if not result:
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("Object connected successfully")

    def SaveChanges(self):
        """
        Saves changes made to the model.

        :return: None
        :rtype: None
        :description: This is a wrapper method for SaveChanges() from toolkit; Use it after End{EditSession/Transaction}.
            Watch out for errors for more information.
        """
        isSaved, error = self.toolkit.SaveChanges()
        if not isSaved:
            _log_message(f"Error: {error}")
        else:
            if self.outputComments:
                _log_message("Changes saved successfully")

    def AddTableRow(self, tablePkTk: str):
        """
        Adds a row to the specified table.

        :param tablePkTk: Key of the table.
        :type tablePkTk: str
        :return: Tk of the inserted row and object type.
        :rtype: tuple[str, ObjectTypes]
        :description: This is a wrapper method for AddTableRow() from toolkit; Watch out for errors for more information.
        """
        Tk, objectType_net, error = self.toolkit.AddTableRow(tablePkTk)
        if self.IsOutput_ObjectTypes_TableNames:
            objectType = self.to_python_enum(objectType_net, self.ObjectTypes_TableNames)
        else:
             objectType = self.to_python_enum(objectType_net, self.ObjectTypes)
        if Tk == "-1":
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message(f"Row is added to the table with Tk: {Tk}")
        return Tk, objectType

    def GetTableRows(self, tablePkTk: str):
        """
        Gets all rows of the specified table.

        :param tablePkTk: Key of the table.
        :type tablePkTk: str
        :return: List of Tk's of all rows of the table and object type.
        :rtype: tuple[list, ProviderTypes]
        :description: This is a wrapper method for GetTableRows() from toolkit; Watch out for errors for more information.
        """
        Tk_list, objectType_net, error = self.toolkit.GetTableRows(tablePkTk)
        if self.IsOutput_ObjectTypes_TableNames:
            objectType = self.to_python_enum(objectType_net, self.ObjectTypes_TableNames)
        else:
            objectType = self.to_python_enum(objectType_net, self.ObjectTypes)
        if Tk_list is None:
            _log_message("Error: " + error)
        return Tk_list, objectType

    def RefreshViews(self):
        """
        Refreshes the views.

        :return: None
        :rtype: None
        :description: This is a wrapper method for RefreshViews() from toolkit; Watch out for errors for more information. Important to note is that if you open a model via python outside from SIR Graf and make changes while having the model open in SIR Graf, this function will not make changes in SIR Graf visible. To do that you need to reopen the model in SIR Graf.
        """
        result, error = self.toolkit.RefreshViews()
        if not result:
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("Refresh successful")

    def SetInsertPoint(self, elementKey: str, x: np.float64, y: np.float64):
        """
        Sets the insert point of a symbol-object.

        :param elementKey: Key of the symbol-object.
        :type elementKey: str
        :param x: x-coordinate for the object.
        :type x: np.float64
        :param y: y-coordinate for the object.
        :type y: np.float64
        :return: None
        :rtype: None
        :description: Set the insert point of a symbol-object (e.g., Node, Valve, Tank, etc.). The insert point is
            the position on which the object is placed in the view.
        """
        result, error = self.toolkit.SetInsertPoint(elementKey, x, y)
        if not result:
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("New point inserted")

    def SetElementColor_RGB(self, elementKey: str, red: int, green: int, blue: int, fillOrLineColor: bool):
        """
        Sets the color of the specified element using RGB values.

        :param elementKey: Key of the symbol-object.
        :type elementKey: str
        :param red: The R-part of the color (0...255).
        :type red: int
        :param green: The G-part of the color (0...255).
        :type green: int
        :param blue: The B-part of the color (0...255).
        :type blue: int
        :param fillOrLineColor: True if the filling color is to be set, False if only the line color is to be set.
        :type fillOrLineColor: bool
        :return: None
        :rtype: None
        :description: This is a wrapper method for SetElementColor() from toolkit; Watch out for errors for more information.
        """
        result, error = self.toolkit.SetElementColor(elementKey, red, green, blue, fillOrLineColor)
        if not result:
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("Color of the element is set")

    def SetElementColor(self, elementKey: str, color: int, fillOrLineColor: bool):
        """
        Sets the color of the specified element using an RGB integer representation.

        :param elementKey: Key of the symbol-object.
        :type elementKey: str
        :param color: The RGB integer representation of the color (COLORREF in GDI).
        :type color: int
        :param fillOrLineColor: True if the filling color is to be set, False if only the line color is to be set.
        :type fillOrLineColor: bool
        :return: None
        :rtype: None
        :description: This is a wrapper method for SetElementColor() from toolkit; Watch out for errors for more information.
        """
        result, error = self.toolkit.SetElementColor(elementKey, color, fillOrLineColor)
        if not result:
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("Color of the element is set")

    def AlignElement(self, elementKey: str):
        """
        Aligns the specified element.

        :param elementKey: Key of the symbol-object.
        :type elementKey: str
        :return: None
        :rtype: None
        :description: This is a wrapper method for AlignElement() from toolkit; Watch out for errors for more information.
        """
        result, error = self.toolkit.AlignElement(elementKey)
        if not result:
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("Alignment successful")

    def GetResultValue(self, elementKey: str, propertyName: str) -> tuple[str, str]:
        """
        Gets the result value for the given element's property.

        :param elementKey: Key of the symbol-object.
        :type elementKey: str
        :param propertyName: The name of the result property.
        :type propertyName: str
        :return: Value for the given element's property and type of the value returned.
        :rtype: tuple[str, str]
        :description: This is a wrapper method for GetResultValue() from toolkit; Watch out for errors for more information.
        """
        result = None
        result, found, valueType, error = self.toolkit.GetResultValue(elementKey, propertyName)
        if result is None:
            _log_message("Error: " + error)
        return result, valueType

    def GetResultProperties_from_elementType(self, elementType, onlySelectedVectors: bool) -> list:
        """
        Gets the result properties for the specified element type.

        :param elementType: The element type.
        :type elementType: ObjectTypes
        :param onlySelectedVectors: If True, only the names of selected vector channels for this element type
            shall be returned, otherwise all possible result property names for this element type shall be returned.
        :type onlySelectedVectors: bool
        :return: List of result property names of an element type.
        :rtype: list
        :description: This is a wrapper method for GetResultProperties() from toolkit; Watch out for errors
            for more information.
        """
        Result_list = None
        elementType_net = self.to_dotnet_enum(elementType)
        Result_list, error = self.toolkit.GetResultProperties(elementType_net, onlySelectedVectors)
        if Result_list is None:
            _log_message("Error: " + error)
        return list(Result_list)

    def GetResultProperties_from_elementKey(self, elementKey: str) -> list:
        """
        Gets the result properties for the specified element key.

        :param elementKey: The element key.
        :type elementKey: str
        :return: List of all result property names of an element.
        :rtype: list
        :description: This is a wrapper method for GetResultProperties() from toolkit; Watch out for errors
            for more information.
        """
        Result_list = None
        Result_list, error = self.toolkit.GetResultProperties(elementKey)
        if Result_list is None:
            _log_message("Error: " + error)
        return list(Result_list)

    def GetMinResult(self, elementType, propertyName: str) -> tuple[str, str, str]:
        """
        Gets the minimal result value of an element type and also the key (tk/pk) of the corresponding element.

        :param elementType: The element type.
        :type elementType: ObjectTypes
        :param propertyName: The name of the result property.
        :type propertyName: str
        :return: The minimal result value of an element type, the key (tk/pk) of the corresponding element, and the
            data type of the result.
        :rtype: tuple[str, str, str]
        :description: This is a wrapper method for GetMinResult() from toolkit; Watch out for errors for more information.
        """
        MinResult = None
        elementType_net = self.to_dotnet_enum(elementType)
        MinResult, tkElement, valueType, error = self.toolkit.GetMinResult(elementType_net, propertyName)
        if MinResult is None:
            _log_message("Error: " + error)
        return MinResult, tkElement, valueType

    def GetMaxResult(self, elementType, propertyName: str) -> tuple[str, str, str]:
        """
        Gets the maximal result value of an element type and also the key (tk/pk) of the corresponding element.

        :param elementType: The element type.
        :type elementType: ObjectTypes
        :param propertyName: The name of the result property.
        :type propertyName: str
        :return: The maximal result value of an element type, the key (tk/pk) of the corresponding element, and the
            data type of the result.
        :rtype: tuple[str, str, str]
        :description: This is a wrapper method for GetMaxResult() from toolkit; Watch out for errors for more information.
        """
        MaxResult = None
        elementType_net = self.to_dotnet_enum(elementType)
        MaxResult, tkElement, valueType, error = self.toolkit.GetMaxResult(elementType_net, propertyName)
        if MaxResult is None:
            _log_message("Error: " + error)
        return MaxResult, tkElement, valueType

    def GetMinResult_for_timestamp(self, timestamp: str, elementType, propertyName: str) -> tuple[str, str, str]:
        """
        Gets the minimal result value of an element type at a particular timestamp and also the key (tk/pk) of the
        corresponding element.

        :param timestamp: The timestamp for which result is needed.
        :type timestamp: str
        :param elementType: The element type.
        :type elementType: ObjectTypes
        :param propertyName: The name of the result property.
        :type propertyName: str
        :return: The minimal result value of an element type at a particular timestamp, the key (tk/pk) of the
            corresponding element, and the data type of the result.
        :rtype: tuple[str, str, str]
        :description: This is a wrapper method for GetMinResult() from toolkit; Watch out for errors for more information.
        """
        MinResult = None
        elementType_net = self.to_dotnet_enum(elementType)
        MinResult, tkElement, valueType, error = self.toolkit.GetMinResult(timestamp, elementType_net, propertyName)
        if MinResult is None:
            _log_message("Error: " + error)
        return MinResult, tkElement, valueType

    def GetMaxResult_for_timestamp(self, timestamp: str, elementType, propertyName: str) -> tuple[str, str, str]:
        """
        Gets the maximal result value of an element type at a particular timestamp and also the key (tk/pk) of the
        corresponding element.

        :param timestamp: The timestamp for which result is needed.
        :type timestamp: str
        :param elementType: The element type.
        :type elementType: ObjectTypes
        :param propertyName: The name of the result property.
        :type propertyName: str
        :return: The maximal result value of an element type at a particular timestamp, the key (tk/pk) of the
            corresponding element, and the data type of the result.
        :rtype: tuple[str, str, str]
        :description: This is a wrapper method for GetMaxResult() from toolkit; Watch out for errors for more information.
        """
        MaxResult = None
        elementType_net = self.to_dotnet_enum(elementType)
        MaxResult, tkElement, valueType, error = self.toolkit.GetMaxResult(timestamp, elementType_net, propertyName)
        if MaxResult is None:
            _log_message("Error: " + error)
        return MaxResult, tkElement, valueType

    def AddNewNode(self, tkCont: str, name: str, typ: str, x: np.float64, y: np.float64, z: np.float32, qm_PH: np.float32,
                   symbolFactor: np.float64, description: str, idRef: str, kvr: int) -> str:
        """
        Inserts a new node.

        :param tkCont: The TK of the container (view) in which the new object shall be inserted. Entering a value
            of "-1" means the main view of the model.
        :type tkCont: str
        :param name: Name of the new node.
        :type name: str
        :param typ: Type of the new node.
        :type typ: str
        :param x: X coordinate.
        :type x: np.float64
        :param y: Y coordinate.
        :type y: np.float64
        :param z: Geodetic height.
        :type z: np.float32
        :param qm_PH: Value for extraction/feeding (in case QKON) or pressure (in case PKON or PKQN).
        :type qm_PH: np.float32
        :param symbolFactor: The symbol factor of the new node.
        :type symbolFactor: np.float64
        :param description: Description.
        :type description: str
        :param idRef: ID in reference system.
        :type idRef: str
        :param kvr: SL/RL flag. Should be 0 (undefined), 1 (SL) or 2 (RL).
        :type kvr: int
        :return: The key (TK) of the added node, otherwise '-1' if something went wrong.
        :rtype: str
        :description: Comfortable method for inserting a new node.
        """
        Tk_new, error = self.toolkit.AddNewNode(tkCont, name, typ, x, y, z, qm_PH, symbolFactor, description, idRef, kvr)
        if Tk_new == "-1":
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("New node added")
        return Tk_new

    def AddNewPipe(self, tkCont: str, tkFrom: str, tkTo: str, L: np.float32, linestring: str, material: str, dn: str,
                   roughness: np.float32, idRef: str, description: str, kvr: int) -> str:
        """
        Inserts a new pipe.

        :param tkCont: The TK of the container (view) in which the new object shall be inserted. Entering a
            value of "-1" means the main view of the model.
        :type tkCont: str
        :param tkFrom: Tk (key) of the start node.
        :type tkFrom: str
        :param tkTo: Tk (key) of the end node.
        :type tkTo: str
        :param L: The pipe length, mandatory for computation.
        :type L: np.float32
        :param linestring: An optional string with intermediate points for geometry formatted
            like 'LINESTRING (120 76, 500 300, 620 480)'.
            The insert points of from and to will be added on both ends of the geometry.
        :type linestring: str
        :param material: Name or Tk (key) of the pipe diameter table.
        :type material: str
        :param dn: The nominal diameter or the Tk of the nominal diameter.
        :type dn: str
        :param roughness: Roughness of pipe.
        :type roughness: np.float32
        :param description: Description.
        :type description: str
        :param idRef: ID in reference system.
        :type idRef: str
        :param kvr: SL/RL flag. Should be 0 (undefined), 1 (SL) or 2 (RL).
        :type kvr: int
        :return: The key (TK) of the added pipe, otherwise '-1' if something went wrong.
        :rtype: str
        :description: Comfortable method for inserting a new pipe.
        """
        Tk_new, error = self.toolkit.AddNewPipe(tkCont, tkFrom, tkTo, L, linestring, material, dn, roughness,
                                                idRef, description, kvr)
        if Tk_new == "-1":
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("New pipe added")
        return Tk_new

    def AddNewConnectingElement(self, tkCont: str, tkFrom: str, tkTo: str, x: np.float64, y: np.float64,
                                z: np.float32, elementType, dn: np.float32, symbolFactor: np.float64,
                                angleDegree: np.float32, idRef: str, description: str) -> str:
        """
        Inserts a new connecting element.

        :param tkCont: The TK of the container (view) in which the new object shall be inserted. Entering a
            value of "-1" means the main view of the model.
        :type tkCont: str
        :param tkFrom: Tk (key) of the start node.
        :type tkFrom: str
        :param tkTo: Tk (key) of the end node.
        :type tkTo: str
        :param x: X coordinate.
        :type x: np.float64
        :param y: Y coordinate.
        :type y: np.float64
        :param z: Z coordinate.
        :type z: np.float32
        :param elementType: Element type.
        :type elementType: ObjectTypes
        :param dn: The nominal diameter or the Tk of the nominal diameter.
        :type dn: np.float32
        :param symbolFactor: The symbol factor of the new node.
        :type symbolFactor: np.float64
        :param angleDegree: The symbol angle in degrees.
        :type angleDegree: np.float32
        :param idRef: ID in reference system.
        :type idRef: str
        :param description: Description.
        :type description: str
        :return: The key (TK) of the added connecting element, otherwise '-1' if something went wrong.
        :rtype: str
        :description: Comfortable method for inserting a new connecting element.
        """
        elementType_net = self.to_dotnet_enum(elementType)
        Tk_new, error = self.toolkit.AddNewConnectingElement(tkCont, tkFrom, tkTo, x, y, z, elementType_net,
                                                             dn, symbolFactor, angleDegree, idRef, description)
        if Tk_new == "-1":
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("New connecting element added")
        return Tk_new

    def AddNewBypassElement(self, tkCont: str, tkFrom: str, x: np.float64, y: np.float64, z: np.float32,
                            symbolFactor: np.float64, elementType, idRef: str, description: str) -> str:
        """
        Inserts a new bypass element.

        :param tkCont: The TK of the container (view) in which the new object shall be inserted. Entering a value
            of "-1" means the main view of the model.
        :type tkCont: str
        :param tkFrom: Tk (key) of the start node.
        :type tkFrom: str
        :param x: X coordinate.
        :type x: np.float64
        :param y: Y coordinate.
        :type y: np.float64
        :param z: Z coordinate.
        :type z: np.float32
        :param symbolFactor: The symbol factor of the new node.
        :type symbolFactor: np.float64
        :param elementType: Element type.
        :type elementType: ObjectTypes
        :param idRef: ID in reference system.
        :type idRef: str
        :param description: Description.
        :type description: str
        :return: The key (TK) of the added bypass element, otherwise '-1' if something went wrong.
        :rtype: str
        :description: Comfortable method for inserting a new bypass element.
        """
        elementType_net = self.to_dotnet_enum(elementType)
        Tk_new, error = self.toolkit.AddNewBypassElement(tkCont, tkFrom, x, y, z, symbolFactor, elementType_net,
                                                         idRef, description)
        if Tk_new == "-1":
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("New Bypass element added")
        return Tk_new

    def GetTkFromIDReference(self, IdRef: str, object_type) -> str:
        """
        Extracts the TK of an element using its ID reference.

        :param IdRef: ID reference of the element.
        :type IdRef: str
        :param object_type: Type of the element (like Node, Pipe, Valve, etc.).
        :type object_type: ObjectTypes
        :return: TK of the element.
        :rtype: str
        :description: This is a wrapper method for GetTkFromIDReference() from toolkit; Watch out for error messages
            for more information.
        """
        object_type_net = self.to_dotnet_enum(object_type)
        Tk, error = self.toolkit.GetTkFromIDReference(IdRef, object_type_net)
        if Tk == "-1":
            _log_message("Error: " + error)
        return Tk

    def GetGeometryInformation(self, Tk: str) -> str:
        """
        Extracts the technical geometry information (Sachdatengeometrie) of an element using its TK.

        :param Tk: TK of the element whose geometry information is needed.
        :type Tk: str
        :return: Geometry information of the element.
        :rtype: str
        :description: This is a wrapper method for GetGeometryInformation() from toolkit; Watch out for error messages
            for more information.
        """
        geomInfo, error = self.toolkit.GetGeometryInformation(Tk)
        if error != "":
            _log_message("Error: " + error)
        return geomInfo

    def SetGeometryInformation(self, Tk: str, Wkt: str) -> bool:
        """
        Sets the technical geometry information (Sachdatengeometrie) of an element using its TK.

        :param Tk: TK of the element whose geometry information needs to be set.
        :type Tk: str
        :param Wkt: Geometry information to be set in the format of WKT.
        :type Wkt: str
        :return: True if geometry information is set, False otherwise.
        :rtype: bool
        :description: This is a wrapper method for SetGeometryInformation() from toolkit; Watch out for error messages
            for more information.
        """
        isSet, error = self.toolkit.SetGeometryInformation(Tk, Wkt)
        if not isSet:
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("Geometry Information is set correctly")
        return isSet

    def AllowSirMessageBox(self, bAllow: bool):
        """
        Use this method for allowing SIR DB Message Boxes to pop or not

        :param bAllow: Allow/not allow
        :type bAllow: bool
        :return: None
        :rtype: None
        :description: This is a wrapper method for AllowSirMessageBox() from toolkit
        """
        self.toolkit.AllowSirMessageBox(bAllow)

    def GetEndNodes(self, Tk: str) -> tuple[str, str, str, str]:
        """
        General Methot for getting the Tk (keys) of Endnodes connected to an Element.
        In SIR 3S, they exists Elements that have:
        Only 1 Endnodes (i.e. Tanks, Air Valves, ...) : Bypass Elements in General
              2 Endnodes (i.e. Pipes, Pumps, Flap Valves, ...): Connecting Elements in General
              4 Endnodes (Heat Exchangers)
        This Method always return for unconnected or non-existent Sides a fkkX Value of '-1'

        :param Tk: The Tk (key) of the Element we need to retrieve the Endnodes
        :type Tk: str
        :return: fkKI, fkKK, fkKI2, fkKK2
        :rtype: tuple[str, str, str, str]
        :description: This is a wrapper method for GetEndNodes() from toolkit
        """
        returnValue, fkKI, fkKK, fkKI2, fkKK2, error = self.toolkit.GetEndNodes(Tk)
        if not returnValue:
            _log_message("Error: " + error)
        return fkKI, fkKK, fkKI2, fkKK2

    def SetLogFilePath(self, logFilePath: str) -> bool:
        """
        Sets the full Path (Drive, Directory and File Name) of the Log File

        :param logFilePath: The Full Path of the Log File
        :type logFilePath: str
        :return: isPathSet
        :rtype: bool
        :description: This is a wrapper method for SetLogFilePath() from toolkit
        """
        isPathSet, error = self.toolkit.SetLogFilePath(logFilePath)
        if not isPathSet:
            _log_message("Error: " + error)
        return isPathSet

    def GetLogFilePath(self) -> str:
        """
        Gets the value of the actual full Path of the Log File

        :return: logFilePath
        :rtype: str
        :description: This is a wrapper method for GetLogFilePath() from toolkit
        """
        logFilePath = self.toolkit.GetLogFilePath()
        return logFilePath

    def EnableOrDisableOutputComments(self, outputComments: bool):
        """
        Enable or disable additional output comments while using methods from SIR3S_Model class.
        These comments could help you understand about the positive outcome of a method.
        Default value is True

        :param outputComments: To enable pass true and to disable pass false
        :type outputComments: bool
        :return: None
        :rtype: None
        :description: This is a helper function
        """
        self.outputComments = outputComments

    def EnableOrDisable_ObjectTypes_TableNames_Enum(self, enable_param: bool):
        """
        Enable ObjectTypes_TableNames Enum which is german version for the ObjectTypes for all applicable return values.
        User can pass True/False to this function to enabe or disable this conversion.
        If enabled user will receive all outputs of type ObjectTypes enum in the german version(i.e,. ObjectTypes_TableNames)
        Default value is False

        :param enable_param: To enable pass true and to disable pass false
        :type enable_param: bool
        :return: None
        :rtype: None
        :description: This is a helper function
        """
        self.IsOutput_ObjectTypes_TableNames = enable_param

    def GetResultfortimestamp(self, timestamp: str, Tk: str, property: str) -> tuple[str, str]:
        """
        Gets the result value for a particular property of an object for a specific timestamp provided as input

        :param timestamp: Timestamp provided as input
        :type timestamp: str
        :param Tk: Tk of the element
        :type Tk: str
        :param property: Property of the element
        :type property: str
        :return: (value, valueType)
        :rtype: tuple[str, str]
        :description: This is a helper function
        """
        current_timestamp = self.GetCurrentTimeStamp()
        self.SetCurrentTimeStamp(timestamp)
        value, valueType = self.GetResultValue(Tk, property)
        self.SetCurrentTimeStamp(current_timestamp)
        return value, valueType

    def GetResultforAllTimestamp(self, Tk: str, property: str):
        """
        Gets the result values for a particular property of an object for all timestamps

        :param Tk: Tk of the element
        :type Tk: str
        :param property: Property of the element
        :type property: str
        :return: resultList
        :rtype: list of tuple
        :description: This is a helper function
        """
        resultList = []
        timeStamps, _, _, _ = self.GetTimeStamps()
        current_timestamp = self.GetCurrentTimeStamp()
        for t in timeStamps:
            self.SetCurrentTimeStamp(t)
            value, valueType = self.GetResultValue(Tk, property)
            resultList.append((t, value, valueType))
        self.SetCurrentTimeStamp(current_timestamp)
        return resultList

    def CreateModelRepair(self):
        """
        Creates an instance to access all model repair functionalities

        :return: modelRepair
        :rtype: instance of model repair created in .NET
        :description: This is a wrapper method for CreateModelRepair() from toolkit
        """
        modelRepair = self.toolkit.CreateModelRepair()
        return modelRepair, self.toolkit
    
    def GetHydraulicProfileObjectString(self, tkAgsn) -> bool:
        """
        This Method retrieves the raw representation of the Course of a Hydraulic Profile.
        That is the String saved in the 'OBJS' Field of the AGSN Table (Persistence).

        :param tkAgsn: Tk of agsn
        :type tkAgsn: str
        :return: returns true if successfully able to retrieve Hydraulic Profile, false otherwise 
        :rtype: bool
        :return: returns agsn string as output
        :rtype: str
        :description: This is a wrapper method for GetHydraulicProfileObjectString() from toolkit
        """
        result, agsnString, error = self.toolkit.GetHydraulicProfileObjectString(tkAgsn)
        if not result: 
             _log_message("Error: " + error)
        return result, agsnString
        
    def GetCourseOfHydraulicProfile(self, tkAgsn, uid) -> hydraulicProfile:
        """
        This method gets the detailed Course of a Hydraulic Profile that may also have Branches.

        :param tkAgsn: Tk of agsn
        :type tkAgsn: str
        :param uid: UID The internal Number of the Way/Branch to retrieve. For obtaining the Main Way of a Hydraulic Profile, just enter '0' or an empty String
        :type uid: str
        :return: returns a namedtuple combining all the hydraulic profile information
        :rtype: hydraulicProfile(namedtuple)
        :description: This is a wrapper method for GetCourseOfHydraulicProfile() from toolkit
        """ 
        (result, childrenUID, nodesVL, linksVL, xVL, 
         nodesRL, linksRL, xRL, nrOfBranches,xOffSet, 
         xOffsetRelativeToParent, length, tkArticulationNode, error) = self.toolkit.GetCourseOfHydraulicProfile(tkAgsn, uid)
        
        if not result:
            _log_message("Error: " + error)
        return hydraulicProfile(childrenUID=childrenUID, nodesVL=nodesVL, linksVL=linksVL, xVL=xVL,
                                nodesRL=nodesRL, linksRL=linksRL, xRL=xRL, nrOfBranches=nrOfBranches, xOffSet=xOffSet,
                                xOffsetRelativeToParent=xOffsetRelativeToParent, length=length, tkArticulationNode=tkArticulationNode)

    def ExecuteModelValidation(self):
        """
        This method executes the model validation.

        :return: returns the results of the model validation. Use json to unpack.
        :rtype: tuple
        :description: This is a wrapper method for ExecuteModelValidation() from toolkit
        """

        modelCheck, errDB = self.toolkit.ExecuteModelValidation( ) 

        if errDB:
            _log_message("Error: " + errDB)

        return modelCheck
    
    def ExecuteResultsCheck(self):
        """
        This method executes check of results.

        :return: returns the result check and datapoint check results. Use json to unpack.
        :rtype: tuple
        :description: This is a wrapper method for ExecuteResultsCheck() from toolkit
        """
        resultscheck, datapointCheckResults, errDB = self.toolkit.ExecuteResultsCheck( ) 

        if errDB:
            _log_message("Error: " + errDB)

        return resultscheck, datapointCheckResults

    def GetReferencesToElement(self, elementKey: str):
        """
        This method gets all Elements that are referencing the provided Element Key (pk/tk)

        :param elementKey: Pk/Tk of the element
        :type elementKey: str
        :return: returns two lists, references and referencesKeys. 
        :rtype: tuple
        :description: This is a wrapper method for GetReferencesToElement() from toolkit
        """
        ref_length, references, referencesKeys, error = self.toolkit.GetReferencesToElement(elementKey)
        
        if error:
            _log_message("Error: " + error)
        
        if ref_length == 0:
            _log_message("Referencing element list is empty", level="warning")
            
        return list(references), list(referencesKeys)
        

    ## Changes for https://github.com/3SConsult/sir3stoolkit/issues/9
    
    def GetWorkingDirectory(self) -> str:
        """
        Get the working directory currently assigned to the open model. The current User should have SIR 3S Adminitrator Role.

        :return: The full Path of the working directory of the current Model as a string, an empty String if the operation fails.
        :rtype: str
        :description: This is a wrapper method for GetWorkingDirectory() from toolkit
        """ 
        workingDirectory, error = self.toolkit.GetWorkingDirectory()
        if error != "":
            _log_message("Error: " + error)
        return workingDirectory

    def AllocateWorkingDirectory(self, strDirectory) -> bool:
        """
        Assign the SIR 3S working Directory to an existing Directory. WARNING: If you change the working directory, the model will disconnect from the mx results. If you want to read results in the newly allocated working directory, reopen the model after closing it.


        :param strDirectory: The path of the Directory to allocate. This must be a valid, existing, writable and readable Directory Path.
        :type strDirectory: str
        :return: True if the allocation is successful; otherwise, false.
        :rtype: bool
        :description: This is a wrapper method for AllocateWorkingDirectory() from toolkit
        """ 
        isSet, error = self.toolkit.AllocateWorkingDirectory(strDirectory)
        if not isSet:
            _log_message("Error: " + error)
        return isSet

    def CreateWorkingDirectory(self, strDirectory) -> bool:
        """
        Just Create a SIR 3S Working Directory if it doesnt exist yet and assign it. The current User should have SIR 3S Adminitrator Role.

        :param strDirectory: The Directory to create.
        :type strDirectory: str
        :return: True if the Creation is successful; otherwise, false.
        :rtype: bool
        :description: This is a wrapper method for CreateWorkingDirectory() from toolkit
        """ 
        isSet, error = self.toolkit.CreateWorkingDirectory(strDirectory)
        if not isSet:
            _log_message("Error: " + error)
        return isSet

    def CopyWorkingDirectory(self, strDestinationDirectory) -> bool:
        """
        Copies the contents of the current SIR 3S working Directory to the specified Destination Directory.
        The current User should have SIR 3S Adminitrator Role.

        :param strDestinationDirectory: The full Path of the Destination Directory where the Contents will be copied. Must be a valid writable Directory Path.
        :type strDestinationDirectory: str
        :return: True if the Copy Operation is successful; otherwise, false.
        :rtype: bool
        :description: This is a wrapper method for CopyWorkingDirectory() from toolkit
        """ 
        isSet, error = self.toolkit.CopyWorkingDirectory(strDestinationDirectory)
        if not isSet:
            _log_message("Error: " + error)
        return isSet

    def GetDBSourcePath(self) -> tuple[str, str, str, str]:
        """
        Retrieves the Database Source Path along with Connection Details.

        :return: returns four string elementswrapped in as a tuple (dbPath, conectionString, dbVendor, dbName)
                 dbPath contains the full Path to the Database File. This will return an empty String for all Database Types, except from
                 SQLite, XMLFILE and ACCESS.
                 conectionString contains the ADO.NET Connection String for the Database. For XML File Databases, 
                 this will return an empty String
                 dbVendor contains the Database Type.
                 dbName contains the Name of the Database.       
        :rtype: tuple[str, str, str, str]
        :description: This is a wrapper method for GetDBSourcePath() from toolkit
        """ 
        dbPath, conectionString, dbVendor, dbName, error = self.toolkit.GetDBSourcePath()
        if not dbPath:
            _log_message("Error: " + error)
        return dbPath, conectionString, dbVendor, dbName

        
    ## Changes for https://github.com/3SConsult/sir3stoolkit/issues/12
    
    def SetCalculationType(self, calculationType) -> bool:
        """
        Sets the Calculation Type for the Model. SircCalc will use this Calculation Type for the next Calculation.

        :param calculationType: Defined as Enum in 'Sir3S_Repository.Interfaces':  Type of Calculation to be applied.
                                Note: Not every Network Type supports every Calculation Type. For example, Water Networks do not support 'Low Frequency Calculation' and 'Transient Calculation'.
                                For Water and DH networks. Only SteadyState | Quasi_Stat | LowFreq | HighFreq_CHAR | HighFreq_AUTO | LoopForLoadingCondition are valid.
                                For Gas/Steam Networks, only SteadyState | Quasi_Stat | HighFreq_CHAR | Instat_FiniteDiff | LoopForLoadingCondition are valid.
        :type calculationType: CalculationType
        :return: True  if the type is set; otherwise False.
        :rtype: bool
        :description: This is a wrapper method for SetCalculationType() from toolkit
        """ 
        calculationType_net = self.to_dotnet_enum(calculationType)
        isSet, error = self.toolkit.SetCalculationType(calculationType_net)
        if not isSet:
            _log_message("Error: " + error)
        return isSet
    
    def GetCalculationType(self):
        """
        Gets the current Type of Calculation to be performed.

        :return: value representing the type of calculation.  Returns 'Unknown' if the operation fails.
        :rtype: CalculationType
        :description: This is a wrapper method for GetCalculationType() from toolkit
        """ 
        calcType, error = self.toolkit.GetCalculationType()
        if error != "":
            _log_message("Error: " + error)
        return calcType
    
    def WriteSirCalcXmlFile(self, saveItInThisDirectory) -> str:
        """
        Writes the SirCalc XML Input File before any Calculations are performed.
        This Method generates the SirCalc XML File in its initial state, allowing it to be
        manually edited  before Calculations are executed.
        The SirCalc XML Input File should only be edited by people, who know what they are doing. Otherwise your calculation configuration could become deprecated. If you mess up, you can reset to the current SIR 3S model state by reexecuting WriteSirCalcXmlFile().
        WARNING: Running this method, will leave stale result data to be accessed with GetResultValue() or similar functions. To fix this close and reopen the model, after running calculations. This is a bug currently investigated: https://github.com/3SConsult/sir3stoolkit/issues/23

        :param saveItInThisDirectory: The Working Directory Path to where the SirCalc XML File should be saved. Ensure that the directory is writable.
                                      If that Path does not exist this Method shall try to create it. Necessary intermediate dir from working directory head will be created.
        :type saveItInThisDirectory: str
        :return: The full Path of the generated SirCalc XML Input File if the Operation succeeds; otherwise, an empty string.
        :rtype: str
        :description: This is a wrapper method for WriteSirCalcXmlFile() from toolkit
        """ 
        genXML, error = self.toolkit.WriteSirCalcXmlFile(saveItInThisDirectory)
        if error != "":
            _log_message("Error: " + error)
        return genXML
    
    def SetThermalCalculationParemeters(self, activateThermalcalculation, startWithTempField, terminationPrecision, transientThermalcalculation):
        """
        Change thermal Calculation Parameters

        :param activateThermalcalculation: True to activate thermal Calculation
        :type activateThermalcalculation: bool
        :param startWithTempField: True for 'Start with given Temperature Field', False for stady-State thermal Calculation.
        :type startWithTempField: bool
        :param terminationPrecision: The termination Precision ot the Thermal Calculation in [K]. Examle 0.1
        :type terminationPrecision: np.float32
        :param transientThermalcalculation: True if the Thermal Calculation is to be done in a transient way.
                                            This Parameter only has effect on High Frequency AUTO Calculation, HF CHAR Calculation and Low Freq. Calculation on Water and DH Networks.
                                            For more Precisions, please refer to the SirCalc Documentation.
        :type transientThermalcalculation: bool
        :return: None
        :rtype: None
        :description: This is a wrapper method for SetThermalCalculationParemeters() from toolkit
        """ 
        error = self.toolkit.SetThermalCalculationParemeters(activateThermalcalculation, startWithTempField, terminationPrecision, transientThermalcalculation)
        if error != "":
            _log_message("Error: " + error)
    
    def GetThermalCalculationParemeters(self):
        """
        Gets the current thermal Calculation Parameters

        :return: returns activateThermalcalculation, startWithTempField, terminationPrecision, transientThermalcalculation as a tuple
        :rtype: tuple[bool, bool, np.float32, bool]
        :description: This is a wrapper method for GetThermalCalculationParemeters() from toolkit
        """ 
        activateThermalcalculation, startWithTempField, terminationPrecision, transientThermalcalculation, error = self.toolkit.GetThermalCalculationParemeters()
        if error != "":
            _log_message("Error: " + error)
        return activateThermalcalculation, startWithTempField, terminationPrecision, transientThermalcalculation
    
    def SetSimulationTimeFrame(self, timeStep, terminationTime):
        """
        Sets the Simulation Time Frame for non-stationary Calculations.

        :param timeStep: The Time Step (Dt) of the instat. calculation in seconds [s]
        :type timeStep: np.float32
        :param terminationTime: The Termination Time (total Length of the Simulation) in Seconds [s]
        :type terminationTime: np.float32
        :return: None
        :rtype: None
        :description: This is a wrapper method for SetSimulationTimeFrame() from toolkit
        """ 
        error = self.toolkit.SetSimulationTimeFrame(timeStep, terminationTime)
        if error != "":
            _log_message("Error: " + error)
        
    def GetSimulationTimeFrame(self):
        """
        Retrieves the current Simulation time frame Parameters, including the time step and termination time.
        
        :return: returns timeStep, terminationTime as a tuple
                 timeStep contains the time step value for the simulation, in seconds [s]
                 terminationTime contains the termination time for the simulation, in seconds [s]        
        :rtype: tuple[np.float32, np.float32]
        :description: This is a wrapper method for GetSimulationTimeFrame() from toolkit
        """ 
        timeStep, terminationTime, error = self.toolkit.GetSimulationTimeFrame()
        if error != "":
            _log_message("Error: " + error)
        return timeStep, terminationTime
    

    ## Changes for https://github.com/3SConsult/sir3stoolkit/issues/16
    
    def GetGeometryData(self, elemTk):
        """
        Retrieves the WKB Geometry Data if an Element (Technical Data Part, OS Data Part, and eventually connection Lines).

        :param elemTk: The Key (PK/TK) representing the element for which Geometry Gata is requested.
        :type elemTk: str
        :return: Returns a boolean result, geometrySACH, geometryBZ, geomCnLnI, geomCnLnK, geomCnLnI2, geomCnLnK2 as a tuple
                 Boolean result - True if the Geometry Data was successfully retrieved; otherwise, False.
                 geometrySACH - Receives the Technical Data Part of the Geometry if there is any.
                 geometryBZ - Receives the OS Data Part of the Geometry, if the operation is successful.
                 geomCnLnI - Receives the Geometry for the connection line (I) to the Upstream Node if there is any.
                 geomCnLnK - Receives the Geometry for the connection line (K) to the Downstream Node if there is any.
                 geomCnLnI2 - Receives the Geometry for the second connection line (I2) to the Upstream Node if there is any. (HeatExchanger only)
                 geomCnLnK2 - Receives the Geometry for the second connection line (K2) to the Downstream Node if there is any.(HeatExchanger only)
        :rtype: tuple[bool, str, str, str, str, str, str]
        :description: This is a wrapper method for GetGeometryData() from toolkit
        """ 
        result, geometrySACH, geometryBZ, geomCnLnI, geomCnLnK, geomCnLnI2, geomCnLnK2, error = self.toolkit.GetGeometryData(elemTk)
        if not result:
            _log_message("Error: " + error)
        return result, geometrySACH, geometryBZ, geomCnLnI, geomCnLnK, geomCnLnI2, geomCnLnK2
    
    ## Changes for https://github.com/3SConsult/sir3stoolkit/issues/21
    
    def SetTechnicalToViewGeometry(self, elemTk: str):
        """
        Sets the o the technical Data part of the Geomety of the Element to its View Geometry.

        :param elemTk: The Element's Key
        :type elemTk: str
        :return: Returns a boolean result, True if the operation was successful; otherwise, False
        :rtype: bool
        :description: This is a wrapper method for SetTechnicalToViewGeometry() from toolkit
        """ 
        result, error = self.toolkit.SetTechnicalToViewGeometry(elemTk)
        if not result:
            _log_message("Error: " + error)
        return result
    
    def SetViewToTechnicalGeometry(self, elemTk: str):
        """
        Sets the View Geometry to the technical Data part of the Geomety of the Element.

        :param elemTk: The Element's Key
        :type elemTk: str
        :return: Returns a boolean result, True if the operation was successful; otherwise, False
        :rtype: bool
        :description: This is a wrapper method for SetViewToTechnicalGeometry() from toolkit
        """ 
        result, error = self.toolkit.SetViewToTechnicalGeometry(elemTk)
        if not result:
            _log_message("Error: " + error)
        return result
    
    def GetViewGeometryInformation(self, elemTk: str):
        """
        Retrieves the WKB Geometry Data if an Element (Technical Data Part, OS Data Part, and eventually connection Lines).
        All Geometries returned are JSON formattted Strings.
        
        :param elemTk: The Key (PK/TK) representing the element for which Geometry Data is requested.
        :type elemTk: str
        :return: Returns a boolean result, geometryView, geomCnLnI, geomCnLnK, geomCnLnI2, geomCnLnK2 as a tuple
                 Boolean result - True if the operation was successful; otherwise, False.
                 geometryView - Receives the OS Data Part of the Geometry, if the operation is successful.
                 geomCnLnI - Receives the Geometry for the connection line (I) to the Upstream Node if there is any.
                 geomCnLnK - Receives the Geometry for the connection line (K) to the Downstream Node if there is any.
                 geomCnLnI2 - Receives the Geometry for the second connection line (I2) to the Upstream Node if there is any. (HeatExchanger only)
                 geomCnLnK2 - Receives the Geometry for the second connection line (K2) to the Downstream Node if there is any.(HeatExchanger only)
        :rtype: tuple[bool, str, str, str, str, str]
        :description: This is a wrapper method for GetViewGeometryInformation() from toolkit
        """
        result, geometryView, geomCnLnI, geomCnLnK, geomCnLnI2, geomCnLnK2, error = self.toolkit.GetViewGeometryInformation(elemTk)
        if not result:
            _log_message("Error: " + error)
        return result, geometryView, geomCnLnI, geomCnLnK, geomCnLnI2, geomCnLnK2
    
    def SetViewGeometryInformation(self, elemTk: str, geometryView: str, geomCnLnI: str, geomCnLnK: str, geomCnLnI2: str, geomCnLnK2: str):
        """
        Sets the View geometry Information for the specified Element.

        :param elemTk: The Key (PK/TK) representing the element for which View Geometry Data should be set.
        :type elemTk: str
        :param geometryView: WKT formatted String for Geometry BZ value to apply to the element.
                             'LINESTRING (x1 y1 z1, ... xn yn zn)' for lines and 'POINT (x y z)' for points.
                             It may also be a JSON formatted String for a list of POINT3D objects, e.g. '[{"X":x1,"Y":y1,"Z":z1}, ... {"X":xn,"Y":yn,"Z":zn}]' for lines 
                             and '[{"X":x,"Y":y,"Z":z}]' for points.
        :type geometryView: str
        :param geomCnLnI: Primary connection line I geometry value.
        :type geomCnLnI: str
        :param geomCnLnK: Primary connection line K geometry value.
        :type geomCnLnK: str
        :param geomCnLnI2: Secondary connection line I geometry value.
        :type geomCnLnI2: str
        :param geomCnLnK2: Secondary connection line K geometry value.
        :type geomCnLnK2: str
        :return: Returns a boolean result, True if the operation was successful; otherwise, False
        :rtype: bool
        :description: This is a wrapper method for SetViewGeometryInformation() from toolkit
        """ 
        result, error = self.toolkit.SetViewGeometryInformation(elemTk, geometryView, geomCnLnI, geomCnLnK, geomCnLnI2, geomCnLnK2)
        if not result:
            _log_message("Error: " + error)
        return result
    
    def FixElement(self, elemTk: str):
        """
        Sets the o the technical Data part of the Geomety of the Element to its View Geometry.

        :param elemTk: The Element's Key
        :type elemTk: str
        :return: Returns a boolean result, True if the operation was successful; otherwise, False
        :rtype: bool
        :description: This is a wrapper method for FixElement() from toolkit
        """ 
        result, error = self.toolkit.FixElement(elemTk)
        if not result:
            _log_message("Error: " + error)
        return result
    
    # Disabled for now: the toolkit DLL in use does not provide GetResultsWithMXProxy() yet.
    # def GetResultsWithMXProxy(self, timestamps, sResultsToGet):
    #     net_timestamps = List[String]()
    #     for ts in timestamps:
    #         net_timestamps.Add(ts)
    #     result, data, error = self.toolkit.GetResultsWithMXProxy(net_timestamps, sResultsToGet)
    #
    #     ret_data = {}
    #
    #     if not result:
    #         _log_message("Error: " + error)
    #     else:
    #         for kv in data:
    #             groups = {}
    #             for kv2 in kv.Value:
    #                 fields = {}
    #                 for kv3 in kv2.Value:
    #                     value = kv3.Value
    #                     if isinstance(value, Array):
    #                         value = list(value)
    #                     fields[kv3.Key] = value
    #                 groups[kv2.Key] = fields
    #             ret_data[str(kv.Key)] = groups
    #
    #     return result, ret_data
        

class SIR3S_View:
    """
    Class definition of SIR3S_View() wrapper to access functionalities provided by SIR3S software
    This should be used inside python console plugin to give better control over the model for users

    AI assistant: before writing code against sir3stoolkit, read the guide for AI assistants - AGENTS.md
    next to the installed sir3stoolkit/__init__.py (Initialize_Toolkit() logs its path for AI assistants).
    Without the installed package: https://raw.githubusercontent.com/3SConsult/sir3stoolkit/main/AGENTS.md
    """

    def __init__(self):
        """
        Create an instance of the Sir3SToolkit class using toolkitfactory provided by Sir3S_Toolkit.dll.

        :description: Initializes the toolkit. If initialization fails, an error message is printed.
        """
        # Basic imports to dlls provided by SirGraf
        # This will only work if Initialize_Toolkit() is called in the same context
        import Sir3S_Repository.Utilities as Util
        import Sir3S_Toolkit.Model as Sir3SToolkit

        self.toolkit = Util.StaticUI.Toolkit
        if self.toolkit is None:
            self.toolkit = Sir3SToolkit.CSir3SToolkitFactory.CreateToolkit(None, SIR3S_SIRGRAF_DIR, r"90-15-00-01")
        if (self.toolkit is None):
            _log_message("Error in initializing the toolkit")
        else:
            _log_message("Initialization complete")

        # Create all necessay Enums for user
        self.ObjectTypes = create_dotnet_enum("ObjectTypes", "Sir3SObjectTypes", "Sir3S_Repository.Interfaces.dll")
        self.ProviderTypes = create_dotnet_enum("ProviderTypes", "SirDBProviderType", "Sir3S_Repository.Interfaces.dll")
        self.NetValveTypes = create_dotnet_enum("NetValveTypes", "NetValveTypes", "Sir3S_Toolkit.dll")
        self.NetValvePostures = create_dotnet_enum("NetValvePostures", "NetValvePostures", "Sir3S_Toolkit.dll")
        self.Hydrant_QM_SOLL = create_dotnet_enum("Hydrant_QM_SOLL", "Hydrant_QM_SOLL", "Sir3S_Toolkit.dll")
        self.Hydrant_Type = create_dotnet_enum("Hydrant_Type", "Hydrant_Type", "Sir3S_Toolkit.dll")
        self.Hydrant_Activity = create_dotnet_enum("Hydrant_Activity", "Hydrant_Activity", "Sir3S_Toolkit.dll")
        self._dotnet_enum_type_objecttype = self._load_dotnet_enum("Sir3SObjectTypes", "Sir3S_Repository.Interfaces.dll")
        self._dotnet_enum_type_providertype = self._load_dotnet_enum("SirDBProviderType", "Sir3S_Repository.Interfaces.dll")
        self._dotnet_enum_type_netvalvetype = self._load_dotnet_enum("NetValveTypes", "Sir3S_Toolkit.dll")
        self._dotnet_enum_type_netvalvepostures = self._load_dotnet_enum("NetValvePostures", "Sir3S_Toolkit.dll")
        self._dotnet_enum_type_hydrantqmsoll = self._load_dotnet_enum("Hydrant_QM_SOLL", "Sir3S_Toolkit.dll")
        self._dotnet_enum_type_hydranttype = self._load_dotnet_enum("Hydrant_Type", "Sir3S_Toolkit.dll")
        self._dotnet_enum_type_hydrantactivity = self._load_dotnet_enum("Hydrant_Activity", "Sir3S_Toolkit.dll")

        # Variable to enable or disable output comments
        self.outputComments = True

        # Model identifier (e.g. "M-1-0-1") of the currently open model, set by OpenModel() or OpenModelXml(). None if no model has
        # been opened yet.
        self.Mid = None

        # Path to the currently open model's source file: self.dbFile (database, set by OpenModel()) or
        # self.xmlFile (XML, set by OpenModelXml()). Exactly one of the two is set for a genuinely open model;
        # both are None if no model has been opened yet.
        self.dbFile = None
        self.xmlFile = None

    def _load_dotnet_enum(self, enum_name, assembly_ext):
        if assembly_ext is None:
            raise ValueError("assembly_ext must be provided when using dotnet_enum.")

        assembly_path = os.path.join(SIR3S_SIRGRAF_DIR, assembly_ext)
        assembly = Assembly.LoadFrom(assembly_path)
        for t in assembly.GetTypes():
            if t.Name == enum_name and t.IsEnum:
                return t
        raise ValueError(f".NET enum '{enum_name}' not found.")

    def to_dotnet_enum(self, py_enum_member, py_enum_type):
        if not isinstance(py_enum_member, py_enum_type):
            raise TypeError(f"Expected {py_enum_type} member, got {type(py_enum_member)}")

        # Use the integer value of Python enum member to create .NET enum
        if (py_enum_type == self.ObjectTypes):
            return System.Enum.ToObject(self._dotnet_enum_type_objecttype, py_enum_member.value)
        elif (py_enum_type == self.ProviderTypes):
            return System.Enum.ToObject(self._dotnet_enum_type_providertype, py_enum_member.value)
        elif (py_enum_type == self.NetValveTypes):
            return System.Enum.ToObject(self._dotnet_enum_type_netvalvetype, py_enum_member.value)
        elif (py_enum_type == self.NetValvePostures):
            return System.Enum.ToObject(self._dotnet_enum_type_netvalvepostures, py_enum_member.value)
        elif (py_enum_type == self.Hydrant_QM_SOLL):
            return System.Enum.ToObject(self._dotnet_enum_type_hydrantqmsoll, py_enum_member.value)
        elif (py_enum_type == self.Hydrant_Activity):
            return System.Enum.ToObject(self._dotnet_enum_type_hydrantactivity, py_enum_member.value)
        elif (py_enum_type == self.Hydrant_Type):
            return System.Enum.ToObject(self._dotnet_enum_type_hydranttype, py_enum_member.value)

    def to_python_enum(self, dotnet_enum_member, py_enum_type):
        if dotnet_enum_member is None:
            return None

        # Get the integer value of the .NET enum
        dotnet_value = int(dotnet_enum_member)

        # Map to Python enum by value
        return py_enum_type(dotnet_value)

    def StartTransaction(self, SessionName: str):
        """
        Start a transaction with the given session name.

        :param SessionName: A meaningful name to start a transaction; Empty string or None will lead to error.
        :type SessionName: str
        :return: None
        :rtype: None
        :description: This method is a wrapper method for StartTransaction() from toolkit.
        """
        isTransactionStarted, message = self.toolkit.StartTransaction(SessionName)
        if not isTransactionStarted:
            _log_message(message)
        else:
            if message == "":
                if self.outputComments:
                    _log_message("Now you can make changes to the model")
            else:
                _log_message(message)

    def EndTransaction(self):
        """
        End the current transaction.

        :return: None
        :rtype: None
        :description: This method is a wrapper method for EndTransaction() from toolkit. Use it after StartTransaction()
            to close that transaction.
        """
        isTransactionEnded, message = self.toolkit.EndTransaction()
        if not isTransactionEnded:
            _log_message(message)
        else:
            if message == "":
                if self.outputComments:
                    _log_message("Transaction has ended. Please open up a new transaction if you want to make further changes")
            else:
                _log_message(message)

    def StartEditSession(self, SessionName: str):
        """
        Start an edit session with the given session name.

        :param SessionName: A meaningful name to start a session.
        :type SessionName: str
        :return: None
        :rtype: None
        :description: This method is a wrapper method for StartEditSession() from toolkit.
        """
        isTransactionStarted, message = self.toolkit.StartEditSession(SessionName)
        if not isTransactionStarted:
            _log_message(message)
        else:
            if message == "":
                if self.outputComments:
                    _log_message("Now you can make changes to the model")
            else:
                _log_message(message)

    def EndEditSession(self):
        """
        End the current edit session.

        :return: None
        :rtype: None
        :description: This method is a wrapper method for EndEditSession() from toolkit. Use it after StartEditSession()
            to close that session.
        """
        isTransactionEnded, message = self.toolkit.EndEditSession()
        if not isTransactionEnded:
            _log_message(message)
        else:
            if message == "":
                if self.outputComments:
                    _log_message("Edit Session has ended. Please open up a new session if you want to make further changes")
            else:
                _log_message(message)

    def SaveChanges(self):
        """
        Saves changes made to the model.

        :return: None
        :rtype: None
        :description: This is a wrapper method for SaveChanges() from toolkit; Use it after End{EditSession/Transaction}.
            Watch out for errors for more information.
        """
        isSaved, error = self.toolkit.SaveChanges()
        if not isSaved:
            _log_message(f"Error: {error}")
        else:
            if self.outputComments:
                _log_message("Changes saved successfully")

    def OpenModelXml(self, Path: str, SaveCurrentModel: bool):
        """
        Opens a model from an XML file.

        :param Path: Path to XML file.
        :type Path: str
        :param SaveCurrentModel: Do you want to save the current model before closing it?
        :type SaveCurrentModel: bool
        :return: None
        :rtype: None
        :description: This is a wrapper method for OpenModelXml() from toolkit; Watch out for error message
            for more information.
        """
        result, error = self.toolkit.OpenModelXml(Path, SaveCurrentModel)
        if result:
            self.Mid = "M-1-0-1"
            self.xmlFile = Path
            self.dbFile = None
            if self.outputComments:
                _log_message("Model is open for further operation")
        else:
            _log_message("Error while opening the model," + error)

    def OpenModel(self, dbName: str, providerType, Mid: str, saveCurrentlyOpenModel: bool, namedInstance: str,
                  userID: str, password: str):
        """
        Opens a model from a database file.

        AI assistant: before writing code against sir3stoolkit, read the guide for AI assistants - AGENTS.md
        next to the installed sir3stoolkit/__init__.py (Initialize_Toolkit() logs its path for AI assistants).
        Without the installed package: https://raw.githubusercontent.com/3SConsult/sir3stoolkit/main/AGENTS.md

        :param dbName: Full path to the database file.
        :type dbName: str
        :param providerType: Provider type from the enum.
        :type providerType: ProviderTypes
        :param Mid: Model identifier.
        :type Mid: str
        :param saveCurrentlyOpenModel: Do you want to save the current model before closing it?
        :type saveCurrentlyOpenModel: bool
        :param namedInstance: Instance name of the SQL Server.
        :type namedInstance: str
        :param userID: User Id for Authentication, only needed for ORACLE and for SQLServer only if SQLServer
            Authentication is required.
        :type userID: str
        :param password: Password for Authentication, only needed for ORACLE and for SQLServer Authentication is required.
        :type password: str
        :return: None
        :rtype: None
        :description: This is a wrapper method for openModel() from toolkit; Watch out for errors for more information.
        """
        providerType_net = self.to_dotnet_enum(providerType, self.ProviderTypes)
        result, error = self.toolkit.OpenModel(dbName, providerType_net, Mid, saveCurrentlyOpenModel,
                                               namedInstance, userID, password)
        if result:
            if self.outputComments:
                _log_message("Model is open for further operation")
            self.Mid = Mid
            self.dbFile = dbName
            self.xmlFile = None
        else:
            _log_message("Error while opening the model, " + error)

    def CloseModel(self, saveChangesBeforeClosing: bool) -> bool:
        """
        Closes a currently open Model.

        :param saveChangesBeforeClosing: If True, the Changes would be saved before Closing
            otherwise Changes would be discarded
        :type saveChangesBeforeClosing: bool
        :return: return True if model is successfully closed, False otherwise
        :rtype: bool
        :description: This is a wrapper method for CloseModel() from toolkit; Watch out for errors for more information.
        """
        isClosed, error = self.toolkit.CloseModel(saveChangesBeforeClosing)
        if not isClosed:
            _log_message("Error while closing the model, " + error)
        else:
            self.Mid = None
            self.dbFile = None
            self.xmlFile = None
        return isClosed

    def GetMainContainer(self):
        """
        Finds the main container of the model and returns its Key (TK).

        :return: Tk of the main container and object type.
        :rtype: tuple[str, ObjectTypes]
        :description: This is a wrapper method for GetMainContainer() from toolkit; Finds the Main Container of the
            Model and returns its Key (TK).
        """
        Tk, objType_net, error = self.toolkit.GetMainContainer()
        objType = self.to_python_enum(objType_net, self.ObjectTypes)
        if Tk == "-1":
            _log_message("Error: " + error)
        return Tk, objType

    def AddExternalPolyline(self, xArray: list, yArray: list, iColor: int, lineWidthMM: np.float64,
                            dashedLine: bool, containerTK: str) -> str:
        """
        Adds an external polyline.

        :param xArray: List of x coordinates.
        :type xArray: list
        :param yArray: List of y coordinates.
        :type yArray: list
        :param iColor: Color of the polyline.
        :type iColor: int
        :param lineWidthMM: Width of the polyline in mm.
        :type lineWidthMM: np.float64
        :param dashedLine: Boolean indicating if the polyline is dashed.
        :type dashedLine: bool
        :param containerTK: Key of the container.
        :type containerTK: str
        :return: Tk of the added polyline.
        :rtype: str
        :description: This is a wrapper method for AddExternalPolyline() from toolkit; Watch out for errors for
        more information.
        """
        Tk, error = self.toolkit.AddExternalPolyline(System.String.Empty, xArray, yArray, iColor, lineWidthMM,
                                                     dashedLine, containerTK)
        if Tk == "-1":
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("External polyline added")
        return Tk

    def AddExternalPolyline_using_LineString(self, wktLineString: str, iColor: int, lineWidthMM: np.float64,
                                             dashedLine: bool, containerTK: str) -> str:
        """
        Adds an external polyline using linestring.

        :param wktLineString: A string with all Points for Geometry in WKT Format
            i.e formatted like 'LINESTRING (120 76 0, 500 300 0,  620 480 0, 364 276 0)'.
        :type wktLineString: str
        :param iColor: Color of the polyline.
        :type iColor: int
        :param lineWidthMM: Width of the polyline in mm.
        :type lineWidthMM: np.float64
        :param dashedLine: Boolean indicating if the polyline is dashed.
        :type dashedLine: bool
        :param containerTK: Key of the container.
        :type containerTK: str
        :return: Tk of the added polyline.
        :rtype: str
        :description: This is a wrapper method for AddExternalPolyline() from toolkit; Watch out for errors
            for more information.
        """
        Tk, error = self.toolkit.AddExternalPolyline(System.String.Empty, wktLineString, iColor, lineWidthMM,
                                                     dashedLine, containerTK)
        if Tk == "-1":
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("External polyline added using Linestring")
        return Tk

    def AddExternalPolylinePoint(self, Tk: str, x: np.float64, y: np.float64):
        """
        Adds a point to an external polyline.

        :param Tk: Key of the polyline.
        :type Tk: str
        :param x: x-coordinate of the point.
        :type x: np.float64
        :param y: y-coordinate of the point.
        :type y: np.float64
        :return: None
        :rtype: None
        :description: This is a wrapper method for AddExternalPolylinePoint() from toolkit; Watch out for errors
            for more information.
        """
        result, error = self.toolkit.AddExternalPolylinePoint(Tk, x, y, System.String.Empty)
        if not result:
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("External poly line point added")

    def SetExternalPolyLineWidthAndColor(self, Tk: str, lineWidthMM: np.float64, iColor: int):
        """
        Sets the width and color of an external polyline.

        :param Tk: Key of the polyline.
        :type Tk: str
        :param lineWidthMM: Width of the polyline in mm.
        :type lineWidthMM: np.float64
        :param iColor: Color of the polyline.
        :type iColor: int
        :return: None
        :rtype: None
        :description: This is a wrapper method for AddExternalPolylinePoint() from toolkit; Watch out for errors
            for more information.
        """
        result, error = self.toolkit.SetExternalPolyLineWidthAndColor(Tk, lineWidthMM, iColor, System.String.Empty)
        if not result:
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("External polyline width and color are set")

    def AddExternalPolygon(self, xArray: list, yArray: list, lineColor: int, fillColor: int, lineWidthMM: np.float64,
                           isFilled: bool, containerTK: str) -> str:
        """
        Adds an external polygon.

        :param xArray: List of x coordinates.
        :type xArray: list
        :param yArray: List of y coordinates.
        :type yArray: list
        :param lineColor: Color of the polygon's line.
        :type lineColor: int
        :param fillColor: Fill color of the polygon.
        :type fillColor: int
        :param lineWidthMM: Width of the polygon's line in mm.
        :type lineWidthMM: np.float64
        :param isFilled: Boolean indicating if the polygon is filled.
        :type isFilled: bool
        :param containerTK: Key of the container.
        :type containerTK: str
        :return: Tk of the added polygon.
        :rtype: str
        :description: This is a wrapper method for AddExternalPolygon() from toolkit; Watch out for errors
            for more information.
        """
        Tk, error = self.toolkit.AddExternalPolygon(System.String.Empty, xArray, yArray, lineColor, fillColor,
                                                    lineWidthMM, isFilled, containerTK)
        if Tk == "-1":
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("External polygon is added")
        return Tk

    def AddExternalPolygon_using_LineString(self, wktLineString: str, lineColor: int, fillColor: int,
                                            lineWidthMM: np.float64, isFilled: bool, containerTK: str) -> str:
        """
        Adds an external polygon using linestring.

        :param wktLineString: A string with all Points for Geometry in WKT Format
            i.e formatted like 'LINESTRING (120 76 0, 500 300 0,  620 480 0, 364 276 0, 120 76 0)'.
            THE LAST POINT SHOULD BE IDENTICAL TO THE FIRST POINT
        :type wktLineString: str
        :param lineColor: Color of the polygon's line.
        :type lineColor: int
        :param fillColor: Fill color of the polygon.
        :type fillColor: int
        :param lineWidthMM: Width of the polygon's line in mm.
        :type lineWidthMM: np.float64
        :param isFilled: Boolean indicating if the polygon is filled.
        :type isFilled: bool
        :param containerTK: Key of the container.
        :type containerTK: str
        :return: Tk of the added polygon.
        :rtype: str
        :description: This is a wrapper method for AddExternalPolygon() from toolkit; Watch out for errors
            for more information.
        """
        Tk, error = self.toolkit.AddExternalPolygon(System.String.Empty, wktLineString, lineColor, fillColor, lineWidthMM,
                                                    isFilled, containerTK)
        if Tk == "-1":
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("External polygon is added using Linestring")
        return Tk

    def AddExternalPolygonPoint(self, Tk: str, x: np.float64, y: np.float64):
        """
        Adds a point to an external polygon.

        :param Tk: Key of the polygon.
        :type Tk: str
        :param x: x-coordinate of the point.
        :type x: np.float64
        :param y: y-coordinate of the point.
        :type y: np.float64
        :return: None
        :rtype: None
        :description: This is a wrapper method for AddExternalPolygonPoint() from toolkit; Watch out for errors
            for more information.
        """
        result, error = self.toolkit.AddExternalPolygonPoint(Tk, x, y, System.String.Empty)
        if not result:
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("External polygon point added")

    def SetExternalPolygonProperties(self, Tk: str, lineWidthMM: np.float64, lineColor: int, fillColor: int, isFilled: bool):
        """
        Sets properties of an external polygon.

        :param Tk: Key of the polygon.
        :type Tk: str
        :param lineWidthMM: Width of the polygon's line in mm.
        :type lineWidthMM: np.float64
        :param lineColor: Color of the polygon's line.
        :type lineColor: int
        :param fillColor: Fill color of the polygon.
        :type fillColor: int
        :param isFilled: Boolean indicating if the polygon is filled.
        :type isFilled: bool
        :return: None
        :rtype: None
        :description: This is a wrapper method for SetExternalPolygonProperties() from toolkit; Watch out for errors
            for more information.
        """
        result, error = self.toolkit.SetExternalPolygonProperties(Tk, lineWidthMM, lineColor, fillColor,
                                                                  isFilled, System.String.Empty)
        if not result:
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("External polygon properties are set")

    def AddExternalText(self, x: np.float64, y: np.float64, textColor: int, text: str, angleDegree: np.float32,
                        heightPt: np.float32, isBold: bool, isItalic: bool, isUnderline: bool, containerTK: str):
        """
        Adds external text.

        :param x: x-coordinate of the text.
        :type x: np.float64
        :param y: y-coordinate of the text.
        :type y: np.float64
        :param textColor: Color of the text.
        :type textColor: int
        :param text: The text content.
        :type text: str
        :param angleDegree: Angle of the text in degrees.
        :type angleDegree: np.float32
        :param heightPt: Height of the text in points.
        :type heightPt: np.float32
        :param isBold: Boolean indicating if the text is bold.
        :type isBold: bool
        :param isItalic: Boolean indicating if the text is italic.
        :type isItalic: bool
        :param isUnderline: Boolean indicating if the text is underlined.
        :type isUnderline: bool
        :param containerTK: Key of the container.
        :type containerTK: str
        :return: Tk of the added text.
        :rtype: str
        :description: This is a wrapper method for AddExternalText() from toolkit; Watch out for errors for more information.
        """
        Tk, error = self.toolkit.AddExternalText(System.String.Empty, x, y, textColor, text, angleDegree, heightPt, isBold,
                                                 isItalic, isUnderline, containerTK)
        if Tk == "-1":
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("External text is added")
        return Tk

    def SetExternalTextText(self, Tk: str, text: str):
        """
        Sets the text of an external text element.

        :param Tk: Key of the text element.
        :type Tk: str
        :param text: The text content.
        :type text: str
        :return: None
        :rtype: None
        :description: This is a wrapper method for SetExternalTextText() from toolkit; Watch out for errors
            for more information.
        """
        result, error = self.toolkit.SetExternalTextText(Tk, text, System.String.Empty)
        if not result:
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("External text is set")

    def SetExternalTextProperties(self, Tk: str, x: np.float64, y: np.float64, textColor: int, text: str,
                                  angleDegree: np.float32, heightPt: np.float32, isBold: bool, isItalic: bool,
                                  isUnderline: bool):
        """
        Sets properties of an external text element.

        :param Tk: Key of the text element.
        :type Tk: str
        :param x: x-coordinate of the text.
        :type x: np.float64
        :param y: y-coordinate of the text.
        :type y: np.float64
        :param textColor: Color of the text.
        :type textColor: int
        :param text: The text content.
        :type text: str
        :param angleDegree: Angle of the text in degrees.
        :type angleDegree: np.float32
        :param heightPt: Height of the text in points.
        :type heightPt: np.float32
        :param isBold: Boolean indicating if the text is bold.
        :type isBold: bool
        :param isItalic: Boolean indicating if the text is italic.
        :type isItalic: bool
        :param isUnderline: Boolean indicating if the text is underlined.
        :type isUnderline: bool
        :return: None
        :rtype: None
        :description: This is a wrapper method for SetExternalTextProperties() from toolkit; Watch out for errors
            for more information.
        """
        result, error = self.toolkit.SetExternalTextProperties(Tk, x, y, System.String.Empty, textColor, text, angleDegree,
                                                               heightPt, isBold, isItalic, isUnderline)
        if not result:
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("External text properties are set")

    def AddExternalArrow(self, x: np.float64, y: np.float64, lineColor: int, fillColor: int, lineWidthMM: np.float64,
                         isFilled: bool, symbolFactor: np.float64, containerTK: str):
        """
        Adds an external arrow.

        :param x: x-coordinate of the arrow.
        :type x: np.float64
        :param y: y-coordinate of the arrow.
        :type y: np.float64
        :param lineColor: Color of the arrow's line.
        :type lineColor: int
        :param fillColor: Fill color of the arrow.
        :type fillColor: int
        :param lineWidthMM: Width of the arrow's line in mm.
        :type lineWidthMM: np.float64
        :param isFilled: Boolean indicating if the arrow is filled.
        :type isFilled: bool
        :param symbolFactor: Symbol factor of the arrow.
        :type symbolFactor: np.float64
        :param containerTK: Key of the container.
        :type containerTK: str
        :return: Tk of the added arrow.
        :rtype: str
        :description: This is a wrapper method for AddExternalArrow() from toolkit; Watch out for errors
            for more information.
        """
        Tk, error = self.toolkit.AddExternalArrow(System.String.Empty, x, y, lineColor, fillColor, lineWidthMM, isFilled,
                                                  symbolFactor, containerTK)
        if Tk == "-1":
            _log_message("Error : " + error)
        else:
            if self.outputComments:
                _log_message("External arrow added")
        return Tk

    def SetExternalArrowProperties(self, Tk: str, x: np.float64, y: np.float64, lineColor: int, fillColor: int,
                                   lineWidthMM: np.float64, isFilled: bool, symbolFactor: np.float64):
        """
        Sets properties of an external arrow element.

        :param Tk: Key of the arrow element.
        :type Tk: str
        :param x: x-coordinate of the arrow element.
        :type x: np.float64
        :param y: y-coordinate of the arrow element.
        :type y: np.float64
        :param lineColor: Color of the arrow's line.
        :type lineColor: int
        :param fillColor: Fill color of the arrow element.
        :type fillColor: int
        :param lineWidthMM: Width of the arrow's line in mm.
        :type lineWidthMM: np.float64
        :param isFilled: Boolean indicating if the arrow element is filled.
        :type isFilled: bool
        :param symbolFactor: Symbol factor of the arrow element.
        :type symbolFactor: np.float64
        :return: None
        :rtype: None
        :description: This is a wrapper method for AddExternalArrow() from toolkit; Watch out for errors
            for more information.
        """
        result, error = self.toolkit.SetExternalArrowProperties(Tk, System.String.Empty, x, y, lineColor,
                                                                fillColor, lineWidthMM, isFilled, symbolFactor)
        if not result:
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("External arrow properties are set")

    def AddExternalRectangle(self, left: np.float64, top: np.float64, right: np.float64, bottom: np.float64,
                             lineColor: int, fillColor: int, lineWidthMM: np.float64,
                             isFilled: bool, isRounded: bool, containerTK: str):
        """
        Adds an external rectangle element.

        :param left: Left coordinate of the rectangle.
        :type left: np.float64
        :param top: Top coordinate of the rectangle.
        :type top: np.float64
        :param right: Right coordinate of the rectangle.
        :type right: np.float64
        :param bottom: Bottom coordinate of the rectangle.
        :type bottom: np.float64
        :param lineColor: Color of the rectangle's line.
        :type lineColor: int
        :param fillColor: Fill color of the rectangle.
        :type fillColor: int
        :param lineWidthMM: Width of the rectangle's line in mm.
        :type lineWidthMM: np.float64
        :param isFilled: Boolean indicating if the rectangle is filled.
        :type isFilled: bool
        :param isRounded: Boolean indicating if the rectangle is rounded.
        :type isRounded: bool
        :param containerTK: Key of the container.
        :type containerTK: str
        :return: Tk of the added rectangle.
        :rtype: str
        :description: This is a wrapper method for AddExternalRectangle() from toolkit; Watch out for errors
            for more information.
        """
        Tk, error = self.toolkit.AddExternalRectangle(System.String.Empty, left, top, right, bottom, lineColor, fillColor,
                                                      lineWidthMM, isFilled, isRounded, containerTK)
        if Tk == "-1":
            _log_message("Error : " + error)
        else:
            if self.outputComments:
                _log_message("External rectangle is added")
        return Tk

    def SetExternalRectangleProperties(self, Tk: str, left: np.float64, top: np.float64, right: np.float64,
                                       bottom: np.float64, lineColor: int, fillColor: int, lineWidthMM: np.float64,
                                       isFilled: bool, isRounded: bool):
        """
        Sets properties of an external rectangle element.

        :param Tk: Key of the rectangle element.
        :type Tk: str
        :param left: Left coordinate of the rectangle.
        :type left: np.float64
        :param top: Top coordinate of the rectangle.
        :type top: np.float64
        :param right: Right coordinate of the rectangle.
        :type right: np.float64
        :param bottom: Bottom coordinate of the rectangle.
        :type bottom: np.float64
        :param lineColor: Color of the rectangle's line.
        :type lineColor: int
        :param fillColor: Fill color of the rectangle.
        :type fillColor: int
        :param lineWidthMM: Width of the rectangle's line in mm.
        :type lineWidthMM: np.float64
        :param isFilled: Boolean indicating if the rectangle is filled.
        :type isFilled: bool
        :param isRounded: Boolean indicating if the rectangle is rounded.
        :type isRounded: bool
        :return: None
        :rtype: None
        :description: This is a wrapper method for SetExternalRectangleProperties() from toolkit; Watch out for errors
            for more information.
        """
        result, error = self.toolkit.SetExternalRectangleProperties(Tk, System.String.Empty, left, top, right, bottom,
                                                                    lineColor, fillColor, lineWidthMM, isFilled, isRounded)
        if not result:
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("External rectangle properties are set")

    def AddExternalEllipse(self, left: np.float64, top: np.float64, right: np.float64, bottom: np.float64,
                           lineColor: int, fillColor: int, lineWidthMM: np.float64,
                           isFilled: bool, containerTK: str) -> str:
        """
        Adds an external ellipse element.

        :param left: Left coordinate of the ellipse.
        :type left: np.float64
        :param top: Top coordinate of the ellipse.
        :type top: np.float64
        :param right: Right coordinate of the ellipse.
        :type right: np.float64
        :param bottom: Bottom coordinate of the ellipse.
        :type bottom: np.float64
        :param lineColor: Color of the ellipse's line.
        :type lineColor: int
        :param fillColor: Fill color of the ellipse.
        :type fillColor: int
        :param lineWidthMM: Width of the ellipse's line in mm.
        :type lineWidthMM: np.float64
        :param isFilled: Boolean indicating if the ellipse is filled.
        :type isFilled: bool
        :param containerTK: Key of the container.
        :type containerTK: str
        :return: Tk of the added ellipse.
        :rtype: str
        :description: This is a wrapper method for AddExternalEllipse() from toolkit; Watch out for errors
            for more information.
        """
        Tk, error = self.toolkit.AddExternalEllipse(System.String.Empty, left, top, right, bottom, lineColor, fillColor,
                                                    lineWidthMM, isFilled, containerTK)
        if Tk == "-1":
            _log_message("Error : " + error)
        else:
            if self.outputComments:
                _log_message("External ellipse is added")
        return Tk

    def SetExternalEllipseProperties(self, Tk: str, left: np.float64, top: np.float64, right: np.float64, bottom: np.float64,
                                     lineColor: int, fillColor: int, lineWidthMM: np.float64,  isFilled: bool):
        """
        Sets properties of an external ellipse element.

        :param Tk: Key of the ellipse element.
        :type Tk: str
        :param left: Left coordinate of the ellipse.
        :type left: np.float64
        :param top: Top coordinate of the ellipse.
        :type top: np.float64
        :param right: Right coordinate of the ellipse.
        :type right: np.float64
        :param bottom: Bottom coordinate of the ellipse.
        :type bottom: np.float64
        :param lineColor: Color of the ellipse's line.
        :type lineColor: int
        :param fillColor: Fill color of the ellipse.
        :type fillColor: int
        :param lineWidthMM: Width of the ellipse's line in mm.
        :type lineWidthMM: np.float64
        :param isFilled: Boolean indicating if the ellipse is filled.
        :type isFilled: bool
        :return: None
        :rtype: None
        :description: This is a wrapper method for SetExternalEllipseProperties() from toolkit; Watch out for errors
            for more information.
        """
        result, error = self.toolkit.SetExternalEllipseProperties(Tk, System.String.Empty, left, top, right, bottom,
                                                                  lineColor, fillColor, lineWidthMM, isFilled)
        if not result:
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("External ellipse properties are set")

    def PrepareColoration(self):
        """
        Prepares coloration for elements.

        :return: None
        :rtype: None
        :description: This is a wrapper method for PrepareColoration() from toolkit; Watch out for errors
            for more information.
        """
        result, error = self.toolkit.PrepareColoration(System.String.Empty)
        if not result:
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("Prepare coloration is done")

    def InitColorTable(self, iColors: list, maxColors: int) -> bool:
        """
        Initializes color table with specified colors and maximum colors.

        :param iColors: List of colors to initialize table with.
        :type iColors: list
        :param maxColors: Maximum number of colors in table.
        :type maxColors: int
        :return: Boolean indicating if color table was initialized successfully.
        :rtype: bool
        :description: This is a wrapper method for InitColorTable() from toolkit; Watch out for errors for more information.
        """
        return self.toolkit.InitColorTable(iColors, maxColors)

    def GetColor(self, valMin: np.float64, valMax: np.float64, val: np.float64) -> tuple[int, int]:
        """
        Gets color corresponding to specified value within range defined by minimum and maximum values.

        :param valMin: Minimum value in range.
        :type valMin: np.float64
        :param valMax: Maximum value in range.
        :type valMax: np.float64
        :param val: Value to get color for within range defined by min and max values.
        :type val: np.float64
        :return: Color corresponding to specified value within range defined by min and max values and index of
            color in table.
        :rtype: tuple[int, int]
        :description: This is a wrapper method for GetColor() from toolkit; Watch out for errors for more information.
        """
        color, idx = self.toolkit.GetColor(valMin, valMax, val, System.Int32(-1))
        return color, idx

    def GetColorTableEntries(self, result_i: np.float64, result_k: np.float64, scaleMin: np.float64,
                             scaleMax: np.float64) -> list:
        """
        Gets color table entries.

        :param result_i: Result i value.
        :type result_i: np.float64
        :param result_k: Result k value.
        :type result_k: np.float64
        :param scaleMin: Minimum scale value.
        :type scaleMin: np.float64
        :param scaleMax: Maximum scale value.
        :type scaleMax: np.float64
        :return: List of color table entries.
        :rtype: list
        :description: This is a wrapper method for GetColorTableEntries() from toolkit; Watch out for errors
            for more information.
        """
        return self.toolkit.GetColorTableEntries(result_i, result_k, scaleMin, scaleMax)

    def SetWidthScaleProperties(self, valMin: np.float64, widthMin: np.float64, valMax: np.float64,
                                widthMax: np.float64) -> bool:
        """
        Sets width scale properties.

        :param valMin: Minimum value.
        :type valMin: np.float64
        :param widthMin: Minimum width.
        :type widthMin: np.float64
        :param valMax: Maximum value.
        :type valMax: np.float64
        :param widthMax: Maximum width.
        :type widthMax: np.float64
        :return: Boolean indicating if width scale properties were set successfully.
        :rtype: bool
        :description: This is a wrapper method for SetWidthScaleProperties() from toolkit; Watch out for errors
            for more information.
        """
        return self.toolkit.SetWidthScaleProperties(valMin, widthMin, valMax, widthMax)

    def GetWidthFactor(self, actualValue: np.float64) -> np.float64:
        """
        Gets width factor corresponding to specified actual value.

        :param actualValue: Value to get width factor for.
        :type actualValue: np.float64
        :return: Width factor corresponding to specified actual value.
        :rtype: np.float64
        :description: This is a wrapper method for GetWidthFactor() from toolkit; Watch out for errors for more information.
        """
        return self.toolkit.GetWidthFactor(actualValue)

    def ColoratePipe(self, Tk: str, lengths: list, Colors: list, widthFactors: list):
        """
        Colorates pipe with specified lengths, colors and width factors.

        :param Tk: Key of pipe element.
        :type Tk: str
        :param lengths: List of lengths to colorate pipe with.
        :type lengths: list
        :param Colors: List of colors to colorate pipe with.
        :type Colors: list
        :param widthFactors: List of width factors to colorate pipe with.
        :type widthFactors: list
        :return: None
        :rtype: None
        :description: This is a wrapper method for ColoratePipe() from toolkit; Watch out for errors for more information.
        """
        result, error = self.toolkit.ColoratePipe(Tk, lengths, Colors, System.String.Empty, widthFactors)
        if not result:
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("Colorating pipe is successful")

    def ResetColoration(self):
        """
        Resets coloration of elements.

        :return: None
        :rtype: None
        :description: This is a wrapper method for ResetColoration() from toolkit; Watch out for errors for more information.
        """
        result, error = self.toolkit.ResetColoration(System.String.Empty)
        if not result:
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("Coloration reset is successful")

    def DoColoration(self):
        """
        Performs coloration of elements.

        :return: None
        :rtype: None
        :description: This is a wrapper method for DoColoration() from toolkit; Watch out for errors for more information.
        """
        result, error = self.toolkit.DoColoration(System.String.Empty)
        if not result:
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("Coloration is done")

    def MoveElementTo(self, Tk: str, newX: np.float64, newY: np.float64):
        """
        General Method for moving an Object to a specified ABSOLUTE Location.
        This Method only applies to Symbol-Objects (and Texts).
        Thus Calling it on Line Objects such as Pipes, Polylines, Polygones
        has no effect.

        :param Tk: The tk (key) of the Element
        :type Tk: str
        :param newX: New absolute X-Position
        :type newX: np.float64
        :param newY: New absolute Y-Position
        :type newY: np.float64
        :return: None
        :rtype: None
        :description: This is a wrapper method for MoveElementTo() from toolkit; Watch out for errors for more information.
        """
        result, error = self.toolkit.MoveElementTo(Tk, newX, newY)
        if not result:
            _log_message("Error: " + error)

    def MoveElementBy(self, Tk: str, dX: np.float64, dY: np.float64):
        """
        General Method for moving an Object by a defined (relative) Amount.
        This Method only applies to both Symbol-Objects (incl. Texts) and also
        to Line Objects such as Pipes, Polylines, Polygones.
        Calling this Method on a Pipe would also move the both End Nodes of the Pipe.

        :param Tk: The tk (key) of the Element
        :type Tk: str
        :param dX: The Amount of Translation in X-Direction
        :type dX: np.float64
        :param dY: The Amount of Translation in Y-Direction
        :type dY: np.float64
        :return: None
        :rtype: None
        :description: This is a wrapper method for MoveElementBy() from toolkit; Watch out for errors for more information.
        """
        result, error = self.toolkit.MoveElementBy(Tk, dX, dY)
        if not result:
            _log_message("Error: " + error)

    def AddNewText(self, tkCont: str, x: np.float64, y: np.float64, color: int, textContent: str,
                   angle_degree: np.float32, faceName: str, heightPt: np.float32, isBold: bool,
                   isItalic: bool, isUnderlined: bool, idRef: str, description: str) -> str:
        """
        Method for inserting a new Text within a Container

        :param tkCont: The (tk) key of the Container to insert the Text in
        :type tkCont: str
        :param x: Absolute x-Coordinate of the Text (left)
        :type x: np.float64
        :param y: Absolute y-Coordinate of the Text (bottom)
        :type y: np.float64
        :param color: The desired Color as RGB
        :type color: int
        :param textContent: The textual Content of the Text. Max 80 Characters
        :type textContent: str
        :param angle_degree: Angle in Degree
        :type angle_degree: np.float32
        :param faceName: Face Name of the Font (max. 32 Characters). Entering a non-installed
            Face Name will assume it to be 'Arial'
        :type faceName: str
        :param heightPt: The height in Point
        :type heightPt: np.float32
        :param isBold: True if the Font should be bold
        :type isBold: bool
        :param isItalic: True if the Font should be italic
        :type isItalic: bool
        :param isUnderlined: True if the Font should be underlined
        :type isUnderlined: bool
        :param idRef: user-defined Reference ID. Max 40 Characters
        :type idRef: str
        :param description: Description of Text. Max 254 Characters
        :type description: str
        :return: The TK of the newly inserted Text, otherwise '-1'.
        :rtype: str
        :description: This is a wrapper method for AddNewText() from toolkit; Watch out for errors for more information.
        """
        Tk, error = self.toolkit.AddNewText(tkCont, x, y, color, textContent, angle_degree,
                                            faceName, heightPt, isBold, isItalic, isUnderlined, idRef, description)
        if Tk == "-1":
            _log_message("Error : " + error)
        return Tk

    def GetTextProperties(self, Tk: str) -> textProperties:
        """
        Method for getting Properties of a Text

        :param Tk: The tk (key) of the Element
        :type Tk: str
        :return: return all text properties bundled in a namedtuple 'textProperties'
        :rtype: textProperties
        :description: This is a wrapper method for GetTextProperties() from toolkit; Watch out for errors
            for more information.
        """
        (result, error, x, y, color, textContent, angle_degree, faceName, heightPt, isBold, isItalic,
         isUnderline, idRef, description) = self.toolkit.GetTextProperties(Tk)
        if not result:
            _log_message("Error: " + error)
        return textProperties(x=x, y=y, color=color, textContent=textContent, angle_degree=angle_degree, faceName=faceName,
                              heightPt=heightPt, isBold=isBold, isItalic=isItalic, isUnderline=isUnderline, idRef=idRef,
                              description=description)

    def AddNewNumericalDisplay(self, tkCont: str, x: np.float64, y: np.float64, color: int,
                               angle_degree: np.float32, faceName: str, heightPt: np.float32, isBold: bool,
                               isItalic: bool, isUnderlined: bool, description: str, forResult: bool, tkObserved: str,
                               elemPropertyNameOrResult: str, prefix: str, unit: str, numDec: int, absValue: bool) -> str:
        """
        Method for inserting a new numerical Display into a Container

        :param tkCont: The (tk) key of the Container to insert the numerical Display in
        :type tkCont: str
        :param x: Absolute x-Coordinate of the numerical Displa (left)
        :type x: np.float64
        :param y: Absolute y-Coordinate of the numerical Displa (bottom)
        :type y: np.float64
        :param color: The desired Color as RGB
        :type color: int
        :param angle_degree: Angle in Degree
        :type angle_degree: np.float32
        :param faceName: Face Name of the Font (max. 32 Characters). Entering a non-installed
            Face Name will assume it to be 'Arial'
        :type faceName: str
        :param heightPt: The height in Point
        :type heightPt: np.float32
        :param isBold: True if the Font should be bold
        :type isBold: bool
        :param isItalic: True if the Font should be italic
        :type isItalic: bool
        :param isUnderlined: True if the Font should be underlined
        :type isUnderlined: bool
        :param description: Description of Text. Max 254 Characters
        :type description: str
        :param forResult: True if it should display a Calculation Result of an Element, False if it
            should display an Element Property
        :type forResult: bool
        :param tkObserved: The tk (Key) of the Element observed by this num. Display
        :type tkObserved: str
        :param elemPropertyNameOrResult: a String representing the Result-Property or the
            Element Property Name, depending on Parameter 'forResult'.
            eg. "L" if a Pipe Length is observed or "QMAV" for the Result 'Average Flow Rate' on Pipe.
        :type elemPropertyNameOrResult: str
        :param prefix: Prefix (precedes the Text), max. 80 Characters
        :type prefix: str
        :param unit: User-defined Unit, max. 80 Characters
        :type unit: str
        :param numDec: Number of Decimals Digits
        :type numDec: str
        :param absValue: True if a absolute Value should be displayed
        :type absValue: bool
        :return: The TK of the newly inserted numerical display, otherwise '-1'.
        :rtype: str
        :description: This is a wrapper method for AddNewNumericalDisplay() from toolkit; Watch out for errors
            for more information.
        """
        Tk, error = self.toolkit.AddNewNumericalDisplay(tkCont, x, y, color, angle_degree, faceName, heightPt,
                                                        isBold, isItalic, isUnderlined, description, forResult, tkObserved,
                                                        elemPropertyNameOrResult, prefix, unit, numDec, absValue)
        if Tk == "-1":
            _log_message("Error : " + error)
        return Tk

    def AddNewDirectionalArrow(self, tkCont: str, x: np.float64, y: np.float64, lineColor: int, lineWidth: np.float64,
                               fillColor: int, isFilled: bool, symbolFactor: np.float64, description: str,
                               tkObserved: str, elemResultProperty: str, EPS: np.float32):
        """
        Adds an external arrow.

        :param tkCont: The (tk) key of the Container
        :type tkCont: str
        :param x: x-coordinate of the directional arrow.
        :type x: np.float64
        :param y: y-coordinate of the directional arrow.
        :type y: np.float64
        :param lineColor: Color of the directional arrow's line.
        :type lineColor: int
        :param lineWidth: Width of the arrow's line in mm.
        :type lineWidth: np.float64
        :param fillColor: Fill color of the arrow.
        :type fillColor: int
        :param isFilled: Boolean indicating if the arrow is filled.
        :type isFilled: bool
        :param symbolFactor: Symbol factor of the arrow.
        :type symbolFactor: np.float64
        :param description: The Description, max 254 Characters
        :type description: str
        :param tkObserved: The Tk (key) of the Element this array shall be bound to
        :type tkObserved: str
        :param elemResultProperty: The Property Name of a Result on the bound Element
        :type elemResultProperty: str
        :param EPS: Display Tolerance.
            Arrow direction is only displayed if the absolute value of the data point Result value is greater
            than the specified tolerance
        :type EPS: np.float32
        :return: Tk of the added directional arrow.
        :rtype: str
        :description: This is a wrapper method for AddNewDirectionalArrow() from toolkit; Watch out for errors
        for more information.
        """
        Tk, error = self.toolkit.AddNewDirectionalArrow(tkCont, x, y, lineColor, lineWidth, fillColor, isFilled,
                                                        symbolFactor, description, tkObserved, elemResultProperty, EPS)
        if Tk == "-1":
            _log_message("Error : " + error)
        return Tk

    def GetNumericalDisplayProperties(self, Tk: str) -> numericalDisplayProperties:
        """
        Method for getting Properties of a numerical display

        :param Tk: The tk (key) of the Element
        :type Tk: str
        :return: return all the properties bundled in a namedtuple 'numericalDisplayProperties'
        :rtype: numericalDisplayProperties
        :description: This is a wrapper method for GetNumericalDisplayProperties() from toolkit; Watch out for errors
            for more information.
        """
        (result, x, y, color, angle_degree, faceName, heightPt, isBold, isItalic, isUnderline, description, forResult,
         tkObserved, elemPropertyNameOrResult,
         prefix, unit, numDec, absValue, error) = self.toolkit.GetNumericalDisplayProperties(Tk)
        if not result:
            _log_message("Error: " + error)
        return numericalDisplayProperties(x=x, y=y, color=color, angle_degree=angle_degree, faceName=faceName,
                                          heightPt=heightPt, isBold=isBold, isItalic=isItalic, isUnderline=isUnderline,
                                          description=description, forResult=forResult, tkObserved=tkObserved,
                                          elemPropertyNameOrResult=elemPropertyNameOrResult,
                                          prefix=prefix, unit=unit, numDec=numDec, absValue=absValue)

    def SetFont(self, Tk: str, textContent: str, color: int, angle_degree: np.float32, faceName: str, heightPt: np.float32,
                isBold: bool, isItalic: bool, isUnderlined: bool):
        """
        Sets the Font on a Element that has Font.
        This Method only applies to Texts, numerical Displays, Block Symbols and Block References.

        :param Tk: The tk (key) of the Element which Font has to be retrieved
        :type Tk: str
        :param color: The desired Color as RGB
        :type color: int
        :param textContent: Only has Effect on TEXTs
        :type textContent: str
        :param angle_degree: Text angle
        :type angle_degree: np.float32
        :param faceName: Face Name of the Font
        :type faceName: str
        :param heightPt: The height in Point
        :type heightPt: np.float32
        :param isBold: True if the Font should be bold
        :type isBold: bool
        :param isItalic: True if the Font should be italic
        :type isItalic: bool
        :param isUnderlined: True if the Font should be underlined
        :type isUnderlined: bool
        :return: None
        :rtype: None
        :description: This is a wrapper method for SetFont() from toolkit; Watch out for errors for more information.
        """
        result, error = self.toolkit.SetFont(Tk, textContent, color, angle_degree, faceName, heightPt, isBold,
                                             isItalic, isUnderlined)
        if not result:
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("Font is set")

    def GetFont(self, Tk: str) -> fontInformation:
        """
        Method for getting font related information

        :param Tk: The tk (key) of the Element
        :type Tk: str
        :return: return all the properties bundled in a namedtuple 'fontInformation'
        :rtype: fontInformation
        :description: This is a wrapper method for GetFont() from toolkit; Watch out for errors for more information.
        """
        (result, textContent, color, angle_degree, faceName, heightPt, isBold,
         isItalic, isUnderline, error) = self.toolkit.GetFont(Tk)
        if not result:
            _log_message("Error: " + error)
        return fontInformation(textContent=textContent, color=color, angle_degree=angle_degree,
                               faceName=faceName, heightPt=heightPt,
                               isBold=isBold, isItalic=isItalic, isUnderline=isUnderline)

    def AddNewStreet(self, name: str, number: str, place: str, district: str, idref: str) -> str:
        """
        Method for adding a new Street

        :param name: Street Name, max. 80 Characters
        :type name: str
        :param number: Street Number, max. 80 characters (it may be a official Number)
        :type number: str
        :param place: The name of the Place hosting the Street, max. 80 characters
        :type place: str
        :param district: The name of the District under the Place, max. 80 characters
        :type district: str
        :param idref: Reference ID, max. 40 characters
        :type idref: str
        :return: returns the TK of the newly inserted Street, otherwise '-1'.
        :rtype: str
        :description: This is a wrapper method for AddNewStreet() from toolkit; Watch out for errors for more information.
        """
        Tk, error = self.toolkit.AddNewStreet(name, number, place, district, idref)
        if Tk == "-1":
            _log_message("Error : " + error)
        return Tk

    def AddNewHouse(self, x: np.float64, y: np.float64, symbolFactor: np.float64, fkStreet: str,
                    houseNumber: int, numberSuffix: int,
                    postalCode: int, dsn: str, fkNode: str, fkDH_Customer: str, idRef: str):
        """
        Method for inserting a new House within the main Container of the Model

        :param x: Absolute x-Coordinate of the House
        :type x: np.float64
        :param y: Absolute y-Coordinate of the House
        :type y: np.float64
        :param symbolFactor: The Symbol Factor
        :type symbolFactor: np.float64
        :param fkStreet: The tk (Key) of the Street if any (or just an emty String ot '-1' if none)
        :type fkStreet: str
        :param houseNumber: The House number
        :type houseNumber: int
        :param numberSuffix: The house Number Suffix, max. 40 characters
        :type numberSuffix: int
        :param postalCode: The Postal Code
        :type postalCode: int
        :param dsn: The official Number of the Street (if known), max. 80 Characters
        :type dsn: str
        :param fkNode: Only for non-District Heating Networks: The tk (key) of the Node connected to the House (if any)
        :type fkNode: str
        :param fkDH_Customer: Only for District Heating Networks: The tk (key) of the DH Consumer connected
            to the House (if any)
        :type fkDH_Customer: str
        :param idRef: User-defined Reference ID
        :type idRef: str
        :return: returns the TK of the newly inserted House, otherwise '-1'.
        :rtype: str
        :description: This is a wrapper method for AddNewHouse() from toolkit; Watch out for errors for more information.
        """
        Tk, error = self.toolkit.AddNewHouse(x, y, symbolFactor, fkStreet, houseNumber, numberSuffix, postalCode,
                                             dsn, fkNode, fkDH_Customer, idRef)
        if Tk == "-1":
            _log_message("Error : " + error)
        return Tk

    def AddNewCustomer(self, x: np.float64, y: np.float64,  z: np.float32, symbolFactor: np.float64,
                       fkHouse: str, consumption: np.float64, counterId: str, customerId: str, dimension: str,
                       divisionType: str, customerGroup: str, idRef: str) -> str:
        """
        Method for inserting a new Customer within the main Container of the Model

        :param x: Absolute x-Coordinate of the Customer
        :type x: np.float64
        :param y: Absolute y-Coordinate of the Customer
        :type y: np.float64
        :param z: Absolute z-Coordinate of the Customer
        :type z: np.float32
        :param symbolFactor: The Symbol Factor
        :type symbolFactor: np.float64
        :param fkHouse: The tk (Key) of the House the Customer is attached to (or empty String or '-1' if none)
        :type fkHouse: str
        :param consumption:  Consumption Value Q0 (NODE) or W0 (DH-Consumer).
            The consumption Value can have different Dimensions.In Water usually Qa - i.e. [m^3/ a]. In Gas[Nm^3/ a].
            In heat, it is usually a power in [kW] or[MW].
        :type consumption: np.float64
        :param counterId: ID point of consumption (from reference data for identification). max 40 Characters
        :type counterId: str
        :param customerId: ID of the Customer who is the contractual Partner of the CC for this point of consumption
            (from reference data for identification). max 40 Characters
        :type customerId: str
        :param dimension: Dimension of consumption m3/a, Nm3/a, kW, kWh, MW or MWh, max 12 Characters
        :type dimension: str
        :param divisionType: Division type, max 12 Characters ( should be 'W-', 'W+', 'F-', 'G-' or 'K-'
            depending on Netrworkm type);
            W- = consumer in the water network (outflow);
            W+ = "consumer" in the collection network (inflow);
            F- = consumer in the district heating network (W0);
            G- = consumer in the gas network (outflow);
            K- = consumer in the refrigeration network;
        :type divisionType: str
        :param customerGroup: Name of Customer Group, just to differenciate Customers,  max 80 Characters
        :type customerGroup: str
        :param idRef: ID n Reference System, max 40 Characters
        :type idRef: str
        :return: returns the TK of the newly inserted Customer, otherwise '-1'.
        :rtype: str
        :description: This is a wrapper method for AddNewCustomer() from toolkit; Watch out for errors for more information.
        """
        Tk, error = self.toolkit.AddNewCustomer(x, y, z, symbolFactor, fkHouse, consumption, counterId,
                                                customerId, dimension, divisionType, customerGroup, idRef)
        if Tk == "-1":
            _log_message("Error : " + error)
        return Tk

    def AddNewValveOnPipe(self, tkPipe: str, iSymbolType, position: np.float32, name: str, description: str,
                          isPostureStatic, fkSWVT: str, openClose: bool, idRef: str):
        """
        Insert a new Net Valve of Pipe. If the Pipe does'nt lie on the main Container, nothing shall be done.

        :param tkPipe: The tk (key) of the Pipe
        :type tkPipe: str
        :param iSymbolType: Symbol Type:
            Possible values are:
            1 = Gate Valve
            2 = Flap Valve
            3 = Plug Valve
        :type iSymbolType: NetValveTypes
        :param position: Position on Pipe: Possible Values are:
            0 = at the Beginning of the Pipe (by Node Ki)
            -1 = at the End of the Pipe (by Node Kk)
            -2 = at the Middle of the Pipe
            or every Value in the interval [0, L] where L is the technical Length of the Pipe.
        :type position: np.float32
        :param name: A Name for the Valve, max 40 Characters
        :type name: str
        :param description: Description of the Valve, max 254 Characters
        :type description: str
        :param isPostureStatic: Option if the Posture is statically open/closed or time depemdant.
            Enter NetValvePostures.STATIC_OPEN_CLOSE if Posture is always open / closed
            otherwise enter NetValvePostures.TIME_DEP_TABLE if the Posture depends on a Setpoint Table (SWVT)
        :type isPostureStatic: NetValvePostures
        :param fkSWVT: the pk (key) of the SetPoint Table, in Case the Parameter 'isPostureStatic'
            is entered as NetValvePostures.TIME_DEP_TABLE
        :type fkSWVT: str
        :param openClose: Only usable in Case the Parameter 'isPostureStatic' is entered as NetValvePostures.
            STATIC_OPEN_CLOSE. So entering in that case 'True', resp. 'False' assumes the Valve is always open resp. closed.
        :type openClose: bool
        :param idRef: Reference ID, max 40 Characters
        :type idRef: str
        :return: returns the TK of the newly inserted Valve, otherwise '-1'.
        :rtype: str
        :description: This is a wrapper method for AddNewValveOnPipe() from toolkit; Watch out for errors
            for more information.
        """
        iSymbolType_net = self.to_dotnet_enum(iSymbolType, self.NetValveTypes)
        isPostureStatic_net = self.to_dotnet_enum(isPostureStatic, self.NetValvePostures)
        Tk, error = self.toolkit.AddNewValveOnPipe(tkPipe, iSymbolType_net, position, name, description, isPostureStatic_net,
                                                   fkSWVT, openClose, idRef)
        if Tk == "-1":
            _log_message("Error : " + error)
        return Tk

    def AddNewHydrant(self, x: np.float64, y: np.float64, z: np.float64, iType, symbolFactor: np.float64, fkNode: str,
                      L: np.float32, dn: np.float32, roughness: np.float32,
                      ph_min: np.float32, ph_soll: np.float32, qm_soll, activity,
                      idRef: str, name: str, description: str):
        """
        Method for inserting a new Customer within the main Container of the Model

        :param x: The X-Coordinate of the Hydrant
        :type x: np.float64
        :param y: The Y-Coordinate of the Hydrant
        :type y: np.float64
        :param z: The Z-Coordinate of the Hydrant
        :type z: np.float32
        :param iType: Type of Hydrant. Possible Value are:
            1 = Subsurface
            11 = Surface
        :type iType: Hydrant_Type
        :param symbolFactor: The Symbol Factor
        :type symbolFactor: np.float64
        :param fkNode: The tk (key) of a Node within the main Comntainer if the Hydrant is attached to a Node
        :type fkNode: str
        :param L: Length of the Connection Pipe
        :type L: np.float32
        :param dn: Nominal Diameter of the Hydrant in [mm]
        :type dn: np.float32
        :param roughness: Roughness coefficient (k-value) Connecting pipe
        :type roughness: np.float32
        :param ph_min: Minimum pressure at the tapping point
        :type ph_min: np.float32
        :param ph_soll: Set pressure at the binding point
        :type ph_soll: np.float32
        :param qm_soll: Target extraction quantity
        :type qm_soll: Hydrant_QM_SOLL
        :param activity: Activity status (0=inactive | 1=calculated in the extinguishing water plugin | 2=calculated)
        :type activity: Hydrant_Activity
        :param idRef: Reference ID
        :type idRef: str
        :param name: Name of the Hydrant, max 40 Characters
        :type name: str
        :param description: Description, max 254 Characters
        :type description: str
        :return: returns the TK of the newly inserted Hydrant, otherwise '-1'.
        :rtype: str
        :description: This is a wrapper method for AddNewHydrant() from toolkit; Watch out for errors for more information.
        """
        iType_net = self.to_dotnet_enum(iType, self.Hydrant_Type)
        qm_soll_net = self.to_dotnet_enum(qm_soll, self.Hydrant_QM_SOLL)
        activity_net = self.to_dotnet_enum(activity, self.Hydrant_Activity)
        Tk, error = self.toolkit.AddNewHydrant(x, y, z, iType_net, symbolFactor, fkNode, L, dn, roughness, ph_min,
                                               ph_soll, qm_soll_net, activity_net, idRef, name, description)
        if Tk == "-1":
            _log_message("Error : " + error)
        return Tk

    def RemoveAllExternalVisualObjects(self):
        """
        Removes all External Visual Objects (external Polygones, Ellipses, Polylines, Arrows, Circles Texts)
        from the Model and eventually refresh Views.

        :return: None
        :rtype: None
        :description: This is a wrapper method for RemoveAllExternalVisualObjects() from toolkit
        """
        self.toolkit.RemoveAllExternalVisualObjects()

    def EnableOrDisableOutputComments(self, outputComments: bool):
        """
        Enable or disable additional output comments while using methods from SIR3S_Model class.
        These comments could help you understand about the positive outcome of a method.
        Default value is True

        :param outputComments: To enable pass true and to disable pass false
        :type outputComments: bool
        :return: None
        :rtype: None
        :description: This is a helper function
        """
        self.outputComments = outputComments

    def RefreshViews(self):
        """
        Refreshes the views.

        :return: None
        :rtype: None
        :description: This is a wrapper method for RefreshViews() from toolkit; Watch out for errors for more information.
        """
        result, error = self.toolkit.RefreshViews()
        if not result:
            _log_message("Error: " + error)
        else:
            if self.outputComments:
                _log_message("Refresh successful")
                

    ## Changes for https://github.com/3SConsult/sir3stoolkit/issues/10
    
    def UnmarkAll(self, tkCONT) -> bool:
        """
        Unmarks all Elements within the Container with TK = tkCONT. 
        If tkCONT = "-1", all Elements in ALL Views(Containers) are unmarked.
        Unmarking an Element also unmarks all its Connection Lines.

        :param tkCONT: The TK of the Container, which all Elements should be unmarked. 
                       Enter "-1" if yow want to unmark the whole Model
        :type tkCONT: str
        :return: True if everything went OK, otherwise False.
        :rtype: bool
        :description: This is a wrapper method for UnmarkAll() from toolkit
        """ 
        isSet, error = self.toolkit.UnmarkAll(tkCONT)
        if not isSet:
            _log_message("Error: " + error)
        return isSet

    def GetMarkedElements(self, tkCONT):
        """
        Retrieves a list of all Elements marked within the Container with TK = tkCONT.
        Enter "-1" if you want to retrieve all marked Elements in ALL Views(Containers).
        If a Connection Line is marked, the main part of the Element is also returned in the List.

        :param tkCONT: A token used to identify and filter the marked elements. Cannot be null or empty.
        :type tkCONT: str
        :return: A list of strings representing the marked elements. Returns an empty list if no elements are found.
        :rtype: list
        :description: This is a wrapper method for GetMarkedElements() from toolkit
        """ 
        markedElements, error = self.toolkit.GetMarkedElements(tkCONT)
        if error != "":
            _log_message("Error: " + error)
        return markedElements
    
    def MarkElement(self, tk) -> bool:
        """
        Marks an element AND ALL its connection Lines

        :param tk: The token used to identify the element to be marked. Cannot be null or empty.
        :type tk: str
        :return: True if the element was successfully marked; otherwise False.
        :rtype: bool
        :description: This is a wrapper method for MarkElement() from toolkit
        """ 
        isSet, error = self.toolkit.MarkElement(tk)
        if not isSet:
            _log_message("Error: " + error)
        return isSet

    def UnmarkElement(self, tk) -> bool:
        """
        Unmarks the Element and ALL its Connection Lines

        :param tk: The Key of the Element
        :type tk: str
        :return: True if everything went OK, otherwise False.
        :rtype: bool
        :description: This is a wrapper method for UnmarkElement() from toolkit
        """ 
        isSet, error = self.toolkit.UnmarkElement(tk)
        if not isSet:
            _log_message("Error: " + error)
        return isSet

    def IsElementMarked(self, tk) -> bool:
        """
        Determines whether the specified element (OR any of its Connection Lines) is marked based on the provided Key.

        :param tk: The Key of the Element
        :type tk: str
        :return: True  if the element is marked; otherwise False.
        :rtype: bool
        :description: This is a wrapper method for IsElementMarked() from toolkit
        """ 
        isSet, error = self.toolkit.IsElementMarked(tk)
        if error != "":
            _log_message("Error: " + error)
        return isSet


# Class definition for ModelRepair
class SIR3S_ModelRepair:
    def __init__(self, model_instance):
        if (model_instance is not None):
            self.modelrepair, self.toolkit  = model_instance.CreateModelRepair()
            self.model_instance = model_instance
        else:
            _log_message("Error: Toolkit instance necessary is null")
        if (self.modelrepair is None):
            _log_message("Error in initializing the model repair")
        else:
            _log_message("Initialization complete")  
            
    def GetListOfRepairTool(self):
        """
        Fetches the list of repair tools available

        :return: listofTool
        :rtype: List
        :description: This is a wrapper method for GetListOfRepairTool() from toolkit
        """
        resultValue, listofTool = self.toolkit.GetListOfRepairTool(self.modelrepair)
        if not resultValue:
            _log_message("GetListOfRepairTool() has failed")
        return listofTool

    def CheckRepairTool(self, toolName, tol, adjustnodes, nodeDegree):
        """
        Checks the said repair tool

        :param toolName: Name of the tool to be executed
        :type toolName: str
        :param tol: tol
        :type tol: np.float64
        :param adjustnodes: adjustnodes
        :type adjustnodes: bool
        :param nodeDegree: nodeDegree
        :type nodeDegree: int
        :return: imr
        :rtype: IModelRepairMethod
        :description: This is a wrapper method for CheckRepairTool() from toolkit
        """
        resultValue, imr = self.toolkit.CheckRepairTool(self.modelrepair, toolName, tol, adjustnodes, nodeDegree)
        if not resultValue:
            _log_message("CheckRepairTool() has failed")
        else:
            _log_message("CheckRepairTool() has succeeded")
        return imr
       
    def ExecuteRepairTool(self, imr, table):
        """
        Executes the said repair tool

        :param imr: IModelRepairMethod returned from CheckRepairTool()
        :type imr: IModelRepairMethod
        :param table: intended table, e.g, "ROHR"
        :type table: str
        :return: None
        :rtype: None
        :description: This is a wrapper method for ExecuteRepairTool() from toolkit
        """
        resultValue = self.toolkit.ExecuteRepairTool(imr, table)
        if not resultValue:
            _log_message("ExecuteRepairTool() has failed")
        else:
            _log_message("ExecuteRepairTool() has succeeded")
            
