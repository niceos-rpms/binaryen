%bcond_with check

Name:           binaryen
Version:        123
Release:        1%{?dist}
Summary:        Compiler infrastructure and toolchain library for WebAssembly
Summary(ru):    Инфраструктурная библиотека компилятора и инструментарий для WebAssembly
License:        Apache-2.0
URL:            https://github.com/WebAssembly/binaryen
Source0:        https://github.com/WebAssembly/binaryen/archive/refs/tags/version_123.tar.gz#%{name}-%{version}.tar.gz
Patch100:       binaryen-use-system-gtest.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  python3

%if %{with check}
BuildRequires:  libgtest-devel
BuildRequires:  python3(filecheck)
BuildRequires:  python3(lit)
BuildRequires:  rpm-build-nodejs
%endif

%description
Binaryen is a compiler and toolchain infrastructure library for WebAssembly,
written in C++.

%description -l ru
Binaryen — библиотека инфраструктуры компилятора и инструментария для
WebAssembly, написанная на C++.

%package        -n lib%{name}
Summary:        Shared library for %{name}
Summary(ru):    Общая библиотека для %{name}

%description -n lib%{name}
Shared library for Binaryen (WebAssembly toolchain).

%description -l ru -n lib%{name}
Общая библиотека Binaryen (инструментарий WebAssembly).

%package        devel
Summary:        Development files for Binaryen
Summary(ru):    Файлы для разработки Binaryen
Requires:       lib%{name} = %{version}

%description -n %{name}-devel
Headers and development files for Binaryen.

%description -l ru -n %{name}-devel
Заголовки и файлы для разработки Binaryen.

%prep
%autosetup -p1 -n binaryen-version_%{version}

%build
%cmake \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DCMAKE_INSTALL_LIBDIR=%{_lib} \
    -DBUILD_SHARED_LIB=ON \
    -DBUILD_STATIC_LIB=OFF \
    -DCMAKE_SKIP_RPATH=ON \
    -DCMAKE_SKIP_INSTALL_RPATH=ON \
    -DCMAKE_INSTALL_RPATH= \
%if %{with check}
    -DBUILD_TESTS=ON \
%else
    -DBUILD_TESTS=OFF \
%endif
    -DENABLE_WERROR=OFF

%cmake_build

%install
%cmake_install

%check
%if %{with check}
export LD_LIBRARY_PATH=%{_cmake_builddir}/lib:%{_cmake_builddir}/%{_lib}:$LD_LIBRARY_PATH
%{__python3} ./check.py \
    --binaryen-bin %{_cmake_builddir}/bin \
    --binaryen-lib %{_cmake_builddir}/lib
%endif

%ldconfig_scriptlets -n lib%{name}

%files
%license LICENSE
%doc README.md
%{_bindir}/wasm*

%files -n lib%{name}
%{_libdir}/lib%{name}.so*

%files devel
%{_includedir}/%{name}-c.h
%{_includedir}/wasm-delegations.def

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 123-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
