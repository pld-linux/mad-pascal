Summary:	Mad Pascal - Turbo Pascal cross compiler for 6502 CPU based computers
Summary(pl.UTF-8):	Mad Pascal - skrośny kompilator Turbo Pascala dla komputerów z procesorem 6502
Name:		mad-pascal
Version:	1.7.6
Release:	1
# note: wlibs are GPL v3, but they are not packaged currently
License:	MIT
Group:		Development/Tools
#Source0Download: https://github.com/tebe6502/Mad-Pascal/releases
Source0:	https://github.com/tebe6502/Mad-Pascal/archive/v%{version}/Mad-Pascal-%{version}.tar.gz
# Source0-md5:	940c99987483a3eb25d1a918c052a0a7
URL:		https://mads.atari8.info/
BuildRequires:	fpc
BuildRequires:	rpm-build >= 4.6
# fpc archs
ExclusiveArch:	%{ix86} %{x8664} %{arm} aarch64 ppc ppc64 ppc64le sparc sparcv9 mips mipsel m68k
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		_vimdatadir	%{_datadir}/vim

%ifarch i586
%define		archopt	-OpPENTIUM
%endif
%ifarch i686 pentium2 athlon
%define		archopt	-OpPENTIUM2
%endif
%ifarch pentium3
%define		archopt	-OpPENTIUM3
%endif
%ifarch pentium4
%define		archopt	-OpPENTIUM4
%endif

%if 0%{?_enable_debug_packages}
%define		debugopt -g -gw
%endif

%description
Mad-Pascal (MP) is a 32-bit Turbo Pascal compiler for Atari 8-Bit and
other MOS 6502 CPU-based computers. By design, it is compatible with
the Free Pascal Compiler (FPC) (the "-MDelphi" switch should be
active). This means the possibility of obtaining executable code for
Atari 8-bit, Windows, and every other platform for which FPC exists.
Mad-Pascal is not a port of FPC. It has been written based on
SUB-Pascal (2009) and XD-Pascal (2010), the author of which is Vasiliy
Tereshkov.

%description -l pl.UTF-8
Mad-Pascal (MP) to 32-bitowy kompilator Turbo Pascala dla 8-bitowego
Atari i innych komputerów opartych na procesorze MOS 6502. Projektowo
jet zgodny z kompilatorem FPC (przełącznik "-MDelphi" powinien być
włączony). Oznacza to możliwość generowania kodu wykonywalnego dla
8-bitowego Atari, Windows i każdej innej platformy, dla której
istnieje FPC. Mad-Pascal nie jest portem FPC - został napisany w
oparciu o implementacje SUB-Pascal (2009) i XD-Pascal (2010) autorstwa
Wasilija Tereszkowa.

%package examples
Summary:	Example code for Mad Pascal
Summary(pl.UTF-8):	Przykładowy kod dla Mad Pascal
Group:		Development/Libraries
Suggests:	%{name} = %{version}-%{release}
BuildArch:	noarch

%description examples
Example code for Mad Pascal.

%description examples -l pl.UTF-8
Przykładowy kod dla Mad Pascal.

%prep
%setup -q -n Mad-Pascal-%{version}

%build
cd origin

fpc -Mdelphi -vh -O3 %{?archopt} %{?debugopt} mp.pas

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{_datadir}/mad-pascal

install -Dp origin/mp $RPM_BUILD_ROOT%{_bindir}/mp
cp -pr base lib $RPM_BUILD_ROOT%{_datadir}/mad-pascal

install -d $RPM_BUILD_ROOT%{_examplesdir}
cp -pr samples $RPM_BUILD_ROOT%{_examplesdir}/%{name}-%{version}
find $RPM_BUILD_ROOT%{_examplesdir}/%{name}-%{version} -name .gitignore | xargs %{__rm}
find $RPM_BUILD_ROOT%{_examplesdir}/%{name}-%{version} -name '*.exe' | xargs %{__rm}
%{__rm} $RPM_BUILD_ROOT%{_examplesdir}/%{name}-%{version}/*benchmark.7z

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.md
%attr(755,root,root) %{_bindir}/mp
%{_datadir}/mad-pascal

%files examples
%defattr(644,root,root,755)
%{_examplesdir}/%{name}-%{version}
