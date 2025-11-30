"""Utilities for file operations."""


import tarfile
import zipfile
from pathlib import Path


def safe_extract_zip(zf: zipfile.ZipFile, dest: Path) -> None:
    """Extract a zip file safely.

    Args:
      zf: The zip file to extract.
      dest: The destination directory to extract the zip file to.
    """
    for member in zf.namelist():
        member_path = dest / member
        if not member_path.resolve().is_relative_to(dest.resolve()):
            raise Exception(f"Unsafe path detected in zip: {member}")
        zf.extract(member, dest)


def safe_extract_tar(tf: tarfile.TarFile, dest: Path) -> None:
    """Extract a tar file safely.

    Args:
      tf: The tar file to extract.
      dest: The destination directory to extract the tar file to.
    """
    for member in tf.getmembers():
        member_path = dest / member.name
        if not member_path.resolve().is_relative_to(dest.resolve()):
            raise Exception(f"Unsafe path detected in tar: {member.name}")
        tf.extract(member, dest)


def get_package_root() -> Path:
    """Get the root directory of the ageing_analysis package.

    This function returns the root directory of the package, which works both
    when running from source and when installed as a package.

    Returns:
        Path to the package root directory.
    """
    # Get the directory containing this file (ageing_analysis/utils/)
    utils_dir = Path(__file__).parent
    # Go up one level to get the package root (ageing_analysis/)
    package_root = utils_dir.parent
    return package_root


def get_storage_path(relative_path: str) -> str:
    """Get an absolute path for a storage file relative to the package root.

    This function resolves storage paths relative to the package root directory,
    ensuring that files can be found whether the package is installed or run from source.

    Args:
        relative_path: The relative path within the package (e.g., "storage/cfd_rate/file.parquet")

    Returns:
        Absolute path as a string.

    Examples:
        >>> get_storage_path("storage/cfd_rate/integrated_cfd_rate.parquet")
        '/path/to/ageing_analysis/storage/cfd_rate/integrated_cfd_rate.parquet'
    """
    # Resolve relative to the package root first (primary method)
    # This handles both installed packages and source installations
    package_root = get_package_root()
    # Go up one level to get the project root (where storage/ is located)
    project_root = package_root.parent
    project_path = project_root / relative_path
    
    # If the project root path exists, use it (this is the correct path for installed modules)
    if project_path.exists():
        return str(project_path.resolve())
    
    # If project root path doesn't exist, try current working directory
    # This handles the case when running from source with a different working directory
    cwd_path = Path.cwd() / relative_path
    if cwd_path.exists():
        return str(cwd_path.resolve())
    
    # If neither exists, return the project root path anyway
    # (This allows files to be created in the correct location)
    # Use resolve() to handle any path normalization issues (e.g., spaces in directory names)
    return str(project_path.resolve())
