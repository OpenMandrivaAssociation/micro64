# Emulator is close-sourced and there is no debug info
# so we just disable empty debug package

%define _enable_debug_packages %{nil}
%define debug_package %{nil}

Name:		micro64
Version:	1.00.667
Release:	5
Summary:	Aimed to become the most accurate C64 Emulator
License:	Freeware
Group:		Emulators
URL:		https://blog.rosseaux.net/page/986c1ab5667d2dfa6ef552e6dd42fe27/micro64
Source0:	http://micro64.de/downloads/%{name}-%{version}.zip
Source1:	micro64.png

%description
The highly advanced successor of brotkaestchen (fr-051) from BeRo / farbrausch.

Currently it has 2 different VIC II emulation modes (both are half-cycle
exact):
- single pixel dot clock exact (very accurate, slow)
- dynamic pixel block-wise (quite fast, even on slower machines).

Normally you shouldn't notice any differences, except in demos with a lot of
VIC II trickery. If your computer is fast enough you definitely should use
the accurate mode.

Status: Still under heavy development! Due to constant nagging, we decided
that it's time to prove that micro64 is not vaporware. Enjoy the current state
pre-release. Test stuff. Report bugs. New builds will appear from time to time.

%prep
%setup -q -n %{name}

%build

%install
%__rm -rf %{buildroot}

%__mkdir_p %{buildroot}%{_datadir}/applications
%__cat > %{buildroot}%{_datadir}/applications/mandriva-%{name}.desktop << EOF
[Desktop Entry]
Name=Micro64
Comment=C64 emulator
Exec=%{name}
Icon=%{name}
Terminal=false
Type=Application
StartupNotify=true
Categories=Game;Emulator;
EOF

%__mkdir_p %{buildroot}%{_datadir}/pixmaps
%__install -m 644 %{SOURCE1} %{buildroot}%{_datadir}/pixmaps/%{name}.png

%__mkdir_p %{buildroot}%{_bindir}
%ifarch x86_64
%__install -m 755 x86_64-linux/%{name} %{buildroot}%{_bindir}/%{name}
%else
%__install -m 755 x86_32-linux/%{name} %{buildroot}%{_bindir}/%{name}
%endif

%clean
%__rm -rf %{buildroot}

%files
%{_bindir}/%{name}
%{_datadir}/applications/mandriva-%{name}.desktop
%{_datadir}/pixmaps/%{name}.png



%changelog
* Sun May 27 2012 Andrey Bondrov <abondrov@mandriva.org> 1.00.667-1mdv2012.0
+ Revision: 800818
- New version 1.00.667

* Thu Mar 22 2012 Andrey Bondrov <abondrov@mandriva.org> 1.00.666-1
+ Revision: 785980
- New version 1.00.666

* Sun Dec 18 2011 Andrey Bondrov <abondrov@mandriva.org> 0.0.655-1
+ Revision: 743428
- imported package micro64

