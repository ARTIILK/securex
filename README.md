# SecureX - Encrypted TOTP-protected Vault

SecureX is a command-line tool that provides an encrypted vault protected by Time-based One-Time Password (TOTP) authentication. Files are stored encrypted and can only be accessed through the CLI after successful TOTP verification.

## Features

- TOTP-based authentication for all access
- Uses fscrypt for file encryption
- Vault remains locked when not in use
- Only accessible through the securex CLI
- Automatic cleanup of accessed files after specified time

## Installation

### Using pip

```bash
pip install securex-vault
```

### Using Debian Package

```bash
wget https://github.com/<username>/securex/releases/download/v1.0/securex.deb
sudo apt install ./securex.deb
```

## Usage

### Setup

Initialize the secure vault:

```bash
securex setup
```

This will:
- Create the vault directory at `$HOME/.securex_vault`
- Create the access directory at `$HOME/.securex_access`
- Prompt for a TOTP secret
- Encrypt the vault using fscrypt

### Adding Files

Add a file to the vault:

```bash
securex add <file>
```

### Removing Files

Remove a file from the vault:

```bash
securex remove <file>
```

### Accessing Files

Copy all files from the vault to the access directory for a specified time:

```bash
securex get --time <minutes>
```

The files will be automatically deleted after the specified time.

## Commands

- `securex setup` - Initialize the secure vault
- `securex add <file>` - Add a file to the vault
- `securex remove <file>` - Remove a file from the vault
- `securex get --time <minutes>` - Copy all files to access directory for specified minutes

## Dependencies

- `fscrypt` - For file encryption
- `oathtool` - For TOTP verification

These will be automatically installed during package installation.

## Security

- All vault access requires TOTP verification
- The vault is encrypted using fscrypt
- The vault is locked when not in use
- Files in the access directory are automatically deleted after the specified time
- Configuration files are stored with restricted permissions

## Building the Package

### Building Debian Package

```bash
cd securex_project
dpkg-deb --build .
```

### Building Python Package

```bash
python setup.py sdist bdist_wheel
```

## License

MIT License - see LICENSE file for details.