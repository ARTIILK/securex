# SecureX Installation Procedures

This document describes the procedures for installing and distributing the SecureX package via both apt server and pip.

## Distribution Methods

### 1. Debian Package (APT Server Distribution)

#### Building the Debian Package

The SecureX project is structured to build a proper Debian package that can be distributed through APT repositories.

1. **Build the package:**
   ```bash
   cd /workspace/securex_project
   dpkg-deb --build . securex_1.0_all.deb
   ```

2. **Verify the package:**
   ```bash
   dpkg --info securex_1.0_all.deb
   dpkg --contents securex_1.0_all.deb
   ```

#### Setting up APT Repository

To distribute SecureX through an APT repository:

1. **Create the repository structure:**
   ```
   apt-repo/
   ├── dists/
   │   └── stable/
   │       ├── main/
   │       │   └── binary-amd64/
   │       │       └── Packages
   │       └── Release
   └── pool/
       └── main/
           └── s/
               └── securex/
                   └── securex_1.0_all.deb
   ```

2. **Place the package in the repository:**
   ```bash
   mkdir -p apt-repo/pool/main/s/securex/
   cp securex_1.0_all.deb apt-repo/pool/main/s/securex/
   ```

3. **Generate package index:**
   ```bash
   cd apt-repo
   apt-ftparchive packages pool/ > dists/stable/main/binary-amd64/Packages
   gzip -c dists/stable/main/binary-amd64/Packages > dists/stable/main/binary-amd64/Packages.gz
   ```

4. **Create Release file:**
   ```bash
   apt-ftparchive release dists/stable > dists/stable/Release
   ```

5. **Sign the repository (recommended):**
   ```bash
   gpg --clearsign -o dists/stable/InRelease dists/stable/Release
   gpg -abs -o dists/stable/Release.gpg dists/stable/Release
   ```

#### Client Installation via APT

Users can install SecureX using the following steps:

1. **Add repository:**
   ```bash
   echo "deb [trusted=yes] https://your-apt-server.com/stable/ ./" | sudo tee /etc/apt/sources.list.d/securex.list
   ```

2. **Update package list:**
   ```bash
   sudo apt update
   ```

3. **Install SecureX:**
   ```bash
   sudo apt install securex
   ```

### 2. Python Package (Pip Distribution)

#### Building the Python Package

The SecureX project can also be distributed as a Python package:

1. **Install build tools:**
   ```bash
   pip install build twine
   ```

2. **Build the package:**
   ```bash
   python -m build
   ```

3. **Upload to PyPI:**
   ```bash
   python -m twine upload dist/*
   ```

#### Client Installation via Pip

Users can install SecureX using pip:

1. **Install from PyPI:**
   ```bash
   pip install securex-vault
   ```

2. **Install from source:**
   ```bash
   pip install git+https://github.com/username/securex.git
   ```

## Dependencies

Both distribution methods ensure that the required system dependencies are installed:

- `fscrypt` - For file encryption
- `oathtool` - For TOTP verification

These dependencies are declared in the Debian control file and installation scripts will ensure they are available.

## Post-Installation

After installation, the system will have:

- The `securex` command available in PATH
- Default directories created for user convenience
- Proper permissions set for security

## Verification

After installation, verify the installation:

```bash
securex --help
```

This should display the help information for the SecureX tool.

## Uninstallation

### For Debian Package:
```bash
sudo apt remove securex
```

### For Pip Package:
```bash
pip uninstall securex-vault
```

## Security Considerations

1. The installation process preserves the security model of SecureX
2. Default directories are created with appropriate permissions (700)
3. Configuration files maintain restricted permissions (600)
4. The vault remains encrypted and requires TOTP authentication