%global srcname sabctools

Name:           python-%{srcname}
Version:        10.5.0
Release:        1%{?dist}
Summary:        C implementations of functions for use within SABnzbd
# par2cmdline: GPL-2.0-or-later, ParPar and rapidyenc: CC0-1.0, crcutil: Apache-2.0
License:        GPL-2.0-or-later AND CC0-1.0 AND Apache-2.0
URL:            https://github.com/sabnzbd/%{srcname}

# The bundled libraries are only in the PyPI tarball, not in the GitHub one
Source0:        https://files.pythonhosted.org/packages/source/s/%{srcname}/%{srcname}-%{version}.tar.gz

BuildRequires:  cmake >= 3.16
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  ninja-build
BuildRequires:  python3-devel
BuildRequires:  python3-pytest
# From the test group in pyproject.toml:
BuildRequires:  python3dist(chardet)
BuildRequires:  python3dist(portend)

%description
This module implements C implementations that are used within SABnzbd:

- yEnc decoding and encoding using SIMD routines
- CRC32 calculations
- Non-blocking SSL-socket reading
- Marking files as sparse
- Verifying and repairing files with par2

%package -n python3-%{srcname}
Summary:        %{summary}
Obsoletes:      python3-sabyenc < 6.0.0
# See extern/*/.sabctools-hash
Provides:       bundled(crcutil) = 1.0
Provides:       bundled(par2cmdline) = 2.0.0^git437d645
Provides:       bundled(parpar) = 0^gitf4fe1ce
Provides:       bundled(rapidyenc) = 0^gitd223ecc

%description -n python3-%{srcname}
This module implements C implementations that are used within SABnzbd:

- yEnc decoding and encoding using SIMD routines
- CRC32 calculations
- Non-blocking SSL-socket reading
- Marking files as sparse
- Verifying and repairing files with par2

%prep
%autosetup -p1 -n %{srcname}-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel -C install.strip=false

%install
%pyproject_install
%pyproject_save_files %{srcname}

%check
%pytest

%files -n python3-%{srcname} -f %{pyproject_files}
%license extern/par2cmdline/COPYING extern/rapidyenc/crcutil-1.0/LICENSE
%doc README.md

%changelog
* Sat Dec 26 2026 Simone Caronni <negativo17@gmail.com> - 10.5.0-1
- Update to 10.5.0.
- Update license, enable debuginfo.

* Wed Sep 09 2026 Simone Caronni <negativo17@gmail.com> - 9.6.3-1
- Update to 9.7.1.

* Sun May 10 2026 Simone Caronni <negativo17@gmail.com> - 9.4.0-1
- Update to 9.4.0.

* Mon Oct 13 2025 Simone Caronni <negativo17@gmail.com> - 8.2.6-2
- Fix tests.

* Tue Sep 02 2025 Simone Caronni <negativo17@gmail.com> - 8.2.6-1
- Update to 8.2.6.

* Sun Aug 25 2024 Simone Caronni <negativo17@gmail.com> - 8.2.5-1
- Update to 8.2.5.

* Mon Jun 24 2024 Simone Caronni <negativo17@gmail.com> - 8.2.0-1
- Update to 8.2.0.

* Wed Jan 31 2024 Simone Caronni <negativo17@gmail.com> - 1:8.1.0-1
- Update to 8.1.0.

* Sat Nov 11 2023 Simone Caronni <negativo17@gmail.com> - 1:7.1.2-1
- Downgrade to 7.1.2.

* Fri Nov 10 2023 Simone Caronni <negativo17@gmail.com> - 8.0.0-2
- Obsolete sabyenc.

* Fri Nov 10 2023 Simone Caronni <negativo17@gmail.com> - 8.0.0-1
- Update to 8.0.0.

* Fri Nov 10 2023 Simone Caronni <negativo17@gmail.com> - 7.0.2-2
- Clean up SPEC file.

* Sat May 27 2023 Simone Caronni <negativo17@gmail.com> - 7.0.2-1
- First build.
