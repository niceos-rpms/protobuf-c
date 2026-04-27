%global _unpackaged_files_terminate_build 1
%global sover 1

# RU: Тесты по умолчанию выключены (включать при необходимости: --with check).
# EN: Tests are disabled by default (enable when needed: --with check).
%bcond_with check

Name:           protobuf-c
Version:        1.5.2
Release:        1%{?dist}
Summary:        Google Protocol Buffers implementation in C language
Summary(ru):    Реализация протокольных буферов Google для языка C
License:        BSD-2-Clause
URL:            https://github.com/protobuf-c/protobuf-c
Source0:        https://github.com/protobuf-c/protobuf-c/releases/download/v%{version}/protobuf-c-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gcc
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  pkgconfig(protobuf)

%description
protobuf-c provides a C implementation of Google Protocol Buffers, an efficient
method for serializing structured data for communication between applications
and systems. This package ships the shared library.

%description -l ru
protobuf-c содержит реализацию Google Protocol Buffers на языке C — эффективного
механизма сериализации структурированных данных, используемого для взаимодействия
между приложениями и системами. В этом пакете поставляется разделяемая библиотека.

%package        compiler
Summary:        Compiler for generating C code from .proto definitions
Summary(ru):    Компилятор для генерации кода на C из определений .proto
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       protobuf%{?_isa}

%description -n %{name}-compiler
This subpackage contains protoc-c and the protoc plugin for generating C code
from .proto definitions.

%description -l ru -n %{name}-compiler
Подпакет содержит protoc-c и плагин protoc для генерации кода на языке C из
определений .proto.

%package        devel
Summary:        Development files for the protobuf-c library
Summary(ru):    Файлы для разработки приложений с использованием protobuf-c
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-compiler%{?_isa} = %{version}-%{release}
Requires:       pkgconfig(protobuf)

%description -n %{name}-devel
Development files for protobuf-c: headers, pkg-config file and the unversioned
library symlink.

%description -l ru -n %{name}-devel
Файлы разработки protobuf-c: заголовки, файл pkg-config и неверсионированная
ссылка на библиотеку.

%prep
%autosetup -n protobuf-c-%{version}

%build
%configure --disable-static
%make_build

%check
%if %{with check}
%make_build check
%endif

%install
%make_install
find %{buildroot} -type f -name '*.la' -delete

# RU: Удаляем возможный служебный мусор Perl (обычно отсутствует для этого пакета).
# EN: Remove possible Perl build artifacts (usually not present for this package).
find %{buildroot} -type f -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete

%{_fixperms} %{buildroot}/*

%ldconfig_scriptlets

%files
%license LICENSE
%doc README.md TODO
%attr(0755,root,root) %{_libdir}/libprotobuf-c.so.%{sover}*

%files compiler
%{_bindir}/protoc-c
%{_bindir}/protoc-gen-c

%files devel
%dir %{_includedir}/google
%{_includedir}/protobuf-c/
%{_includedir}/google/protobuf-c/
%{_libdir}/libprotobuf-c.so
%{_libdir}/pkgconfig/libprotobuf-c.pc

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 1.5.2-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
