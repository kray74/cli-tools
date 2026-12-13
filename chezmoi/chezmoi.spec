%global debug_package %{nil}

Name: chezmoi
Version: 2.75.0
Release: 1%{?dist}
Summary: Manage your dotfiles across multiple diverse machines, securely
License: MIT
URL: https://github.com/twpayne/chezmoi
Source: %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

Requires: git-core

BuildRequires: golang

# for tests
BuildRequires: git-core

%description
chezmoi helps you manage your personal configuration files
(dotfiles, like ~/.gitconfig) across multiple machines.

chezmoi provides many features beyond symlinking or using a bare git repo
including:
- templates (to handle small differences between machines)
- password manager support (to store your secrets securely)
- importing files from archives (great for shell and editor plugins)
- full file encryption (using age, gpg, git-crypt, or transcrypt)
- running scripts (to handle everything else).

%prep
%autosetup

%build
go build -buildmode=pie -o bin/%{name} -ldflags="-s -w \
	-X main.version=%{version} \
	-X main.date=$(date -u -I -d "@${SOURCE_DATE_EPOCH}")"

%install
install -Dpm 0755 -t %{buildroot}%{_bindir}/ bin/%{name}
install -Dpm 0644 completions/%{name}-completion.bash -t %{buildroot}%{bash_completions_dir}/%{name}.bash
install -Dpm 0644 -t %{buildroot}%{fish_completions_dir}/ completions/%{name}.fish
install -Dpm 0644 completions/%{name}.zsh -t %{buildroot}%{zsh_completions_dir}/_%{name}

%check
go test ./...

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}
%{bash_completions_dir}/%{name}.bash
%{fish_completions_dir}/%{name}.fish
%{zsh_completions_dir}/_%{name}

%changelog
* Sun Dec 13 2026 Vasiliy Biryukov <kray74vb@gmail.com> 2.75.0-1
- chore(chezmoi): update to 2.75.0

* Sat Nov 28 2026 Vasiliy Biryukov <kray74vb@gmail.com> 2.74.2-1
- chore(chezmoi): update to 2.74.2

* Sun Nov 15 2026 Vasiliy Biryukov <kray74vb@gmail.com> 2.74.1-2
- fix(chezmoi): add git-core to dependencies

* Sun Nov 15 2026 Vasiliy Biryukov <kray74vb@gmail.com> 2.74.1-1
- chore(chezmoi): update to 2.74.1

* Sat Oct 24 2026 Vasiliy Biryukov <kray74vb@gmail.com> 2.73.3-1
- chore(chezmoi): update to 2.73.3

* Sat Oct 17 2026 Vasiliy Biryukov <kray74vb@gmail.com> 2.73.1-1
- chore(chezmoi): update to 2.73.1

* Sat Oct 3 2026 Vasiliy Biryukov <kray74vb@gmail.com> 2.73.0-1
- chore(chezmoi): update to 2.73.0

* Sat Sep 19 2026 Vasiliy Biryukov <kray74vb@gmail.com> 2.72.2-1
- chore(chezmoi): update to 2.72.2

* Sat Sep 5 2026 Vasiliy Biryukov <kray74vb@gmail.com> 2.72.1-1
- chore(chezmoi): update to 2.72.1

* Sun Aug 9 2026 Vasiliy Biryukov <kray74vb@gmail.com> 2.72.0-1
- chore(chezmoi): update to 2.72.0

* Sat Jul 25 2026 Vasiliy Biryukov <kray74vb@gmail.com> 2.71.1-1
- chore(chezmoi): update to 2.71.1

* Sat Jul 11 2026 Vasiliy Biryukov <kray74vb@gmail.com> 2.71.0-1
- chore(chezmoi): update to 2.71.0

* Sat Jun 13 2026 Vasiliy Biryukov <kray74vb@gmail.com> 2.70.5-2
- fix(chezmoi): remove time from --version output

* Sat Jun 13 2026 Vasiliy Biryukov <kray74vb@gmail.com> 2.70.5-1
- feat(chezmoi): add chezmoi package
