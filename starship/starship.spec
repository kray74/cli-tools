%global debug_package %{nil}

Name: starship
Version: 1.28.1
Release: 1%{?dist}
Summary: The minimal, blazing-fast, and infinitely customizable prompt for any shell

License: ISC
URL: https://github.com/starship/starship
Source0: %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

BuildRequires: cargo
BuildRequires: rust
BuildRequires: curl
BuildRequires: gcc
BuildRequires: gawk
BuildRequires: tzdata

%description
%{summary}.

%prep
%autosetup

%build
# Install required rust version if system is too old
%global rust_required 1.95.0
rust_version=$(rustc --version | awk '{print $2}')
if [ "$(printf '%s\n' "$rust_version" "%{rust_required}" | sort -V | head -n1)" = "$rust_version" ] &&
	[ "$rust_version" != "%{rust_required}" ]; then
	bash <(curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs) --profile=minimal -y
	. "$HOME/.cargo/env"
fi
cargo build --release --locked

%install
install -Dpm 0755 -t %{buildroot}%{_bindir}/ target/release/%{name}

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}

%changelog
* Sat Dec 26 2026 Vasiliy Biryukov <kray74vb@gmail.com> - 1.28.1-1
- chore(starship): update to 1.28.1

* Sun Dec 13 2026 Vasiliy Biryukov <kray74vb@gmail.com> - 1.28.0-1
- chore(starship): update to 1.28.0

* Sat Oct 24 2026 Vasiliy Biryukov <kray74vb@gmail.com> - 1.27.0-2
- fix(starship): add gcc dependency

* Sat Oct 24 2026 Vasiliy Biryukov <kray74vb@gmail.com> - 1.27.0-1
- chore(starship): update to 1.27.0

* Tue Jun 30 2026 Vasiliy Biryukov <kray74vb@gmail.com> - 1.26.0-2
- fix(starship): tzdata package is required for tests

* Tue Jun 30 2026 Vasiliy Biryukov <kray74vb@gmail.com> - 1.26.0-1
- chore(starship): update to 1.26.0

* Sun Jun 07 2026 Vasiliy Biryukov <kray74vb@gmail.com> - 1.25.1-1
- feat(starship): add starship package
