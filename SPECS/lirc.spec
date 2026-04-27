%global _hardened_build 1
%global __python %{__python3}

%global released 1
%global tag devel

Name:           lirc
Version:        0.10.2
Release:        1%{?dist}
Summary:        Linux infrared remote control package
Summary(ru):    Пакет управления ИК-пультами для Linux
License:        GPL-2.0-only AND LicenseRef-Callaway-BSD
URL:            http://www.lirc.org/

Source0:        https://downloads.sourceforge.net/project/lirc/LIRC/%{version}/lirc-%{version}.tar.bz2
Source2:        99-remote-control-lirc.rules

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

# RU: Патчи.
# EN: Patches.
Patch1:         https://src.fedoraproject.org/rpms/lirc/raw/rawhide/f/0001-build-install-media-lirc.h-BTS-872074.patch
Patch2:         https://src.fedoraproject.org/rpms/lirc/raw/rawhide/f/0002-Revert-build-Fix-missing-media-lirc.h-BTS-872074.patch
Patch3:         https://src.fedoraproject.org/rpms/lirc/raw/rawhide/f/0003-asyncio.get_event_loop-can-return-an-error-in-python.patch

BuildRequires:  alsa-lib-devel
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  checkpolicy
BuildRequires:  doxygen
BuildRequires:  expect
BuildRequires:  gcc-c++
BuildRequires:  kernel-headers
BuildRequires:  libftdi-devel
BuildRequires:  libtool
BuildRequires:  libusb-compat-0.1-devel
BuildRequires:  libusb1-devel
BuildRequires:  libxslt
BuildRequires:  libXt-devel
BuildRequires:  make
# BuildRequires:  man2html-core
BuildRequires:  portaudio-devel
BuildRequires:  python3-devel
BuildRequires:  python3-PyYAML
BuildRequires:  python3-setuptools
BuildRequires:  socat
BuildRequires:  systemd-devel
BuildRequires:  /usr/bin/xsltproc

Requires:       %{name}-libs%{?_isa} = %{version}-%{release}
Requires:       lockdev

%description
LIRC is a package that allows you to decode and send infra-red and other signals
of many (but not all) commonly used remote controls. It includes daemons that
decode received signals and user-space applications that allow controlling a
computer with a remote control.

Installing this package will install most of the LIRC sub-packages. For a
smaller installation, install lirc-core and add only the needed components.

%description -l ru
LIRC — пакет для декодирования и передачи инфракрасных и других сигналов многих
(но не всех) распространённых пультов дистанционного управления. Включает
демоны для декодирования принимаемых сигналов и пользовательские утилиты для
управления компьютером с помощью пульта.

Установка этого пакета подтянет большинство подпакетов LIRC. Для минимальной
установки используйте lirc-core и добавляйте только нужные компоненты.

%package core
Summary:        LIRC core components
Summary(ru):    Основные компоненты LIRC
Requires:       lirc-libs%{?_isa} = %{version}-%{release}
Requires:       systemd

%description -n %{name}-core
Core components of LIRC: lircd daemons, the devinput and default drivers, and
most of the applications.

%description -l ru -n %{name}-core
Основные компоненты LIRC: демоны lircd, драйвер devinput и драйвер по умолчанию,
а также большинство утилит.

%package compat
Summary:        Compatibility package installing all LIRC packages
Summary(ru):    Пакет совместимости, устанавливающий все подпакеты LIRC
Obsoletes:      lirc <= 0.9.1a
Provides:       lirc = %{version}-%{release}
Requires:       lirc-core%{?_isa} = %{version}-%{release}
Requires:       lirc-config = %{version}-%{release}
Requires:       lirc-tools-gui%{?_isa} = %{version}-%{release}
Requires:       lirc-drv-ftdi%{?_isa} = %{version}-%{release}
Requires:       lirc-drv-portaudio%{?_isa} = %{version}-%{release}

%description -n %{name}-compat
Compatibility meta-package that pulls in most LIRC subpackages, roughly matching
the behavior of older monolithic LIRC packages.

%description -l ru -n %{name}-compat
Мета-пакет совместимости, который устанавливает большинство подпакетов LIRC —
примерно как это было в старых «монолитных» версиях.

%package libs
Summary:        LIRC libraries
Summary(ru):    Библиотеки LIRC

%description -n %{name}-libs
Shared libraries used by applications to interface with LIRC.

%description -l ru -n %{name}-libs
Разделяемые библиотеки, которые используют приложения для работы с LIRC.

%package config
Summary:        LIRC configuration tools and data
Summary(ru):    Инструменты и данные для настройки LIRC
Requires:       lirc-core%{?_isa} = %{version}-%{release}
Requires:       lirc-doc = %{version}-%{release}
Requires:       gnome-icon-theme
Requires:       python3-PyYAML
BuildArch:      noarch

%description -n %{name}-config
Tools and data to support the LIRC configuration process.

%description -l ru -n %{name}-config
Инструменты и данные, необходимые для процесса настройки LIRC.

%package devel
Summary:        Development files for LIRC
Summary(ru):    Файлы разработки для LIRC
Requires:       lirc-core%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
Headers and pkg-config files for developing applications that use LIRC.

%description -l ru -n %{name}-devel
Заголовочные файлы и pkg-config файлы для разработки приложений, использующих LIRC.

%package doc
Summary:        LIRC documentation
Summary(ru):    Документация LIRC
BuildArch:      noarch

%description -n %{name}-doc
Documentation for LIRC.

%description -l ru -n %{name}-doc
Документация по LIRC.

%package disable-kernel-rc
Summary:        Disable kernel IR handling in favor of LIRC
Summary(ru):    Отключение обработки ИК в ядре в пользу LIRC
Requires:       %{name}%{?_isa} = %{version}-%{release}
BuildArch:      noarch

%description -n %{name}-disable-kernel-rc
Udev rule that disables kernel built-in handling of infrared devices (rc*)
so that LIRC becomes the only used protocol.

%description -l ru -n %{name}-disable-kernel-rc
Udev-правило, отключающее встроенную в ядро обработку ИК-устройств (rc*), чтобы
использовался только протокол LIRC.

%package tools-gui
Summary:        LIRC GUI tools
Summary(ru):    Графические утилиты LIRC
Requires:       lirc-core%{?_isa} = %{version}-%{release}

%description -n %{name}-tools-gui
Seldom used X11-based tools for debugging LIRC configurations.

%description -l ru -n %{name}-tools-gui
Редко используемые X11-утилиты для отладки конфигураций LIRC.

%package drv-portaudio
Summary:        Portaudio LIRC user-space driver
Summary(ru):    Пользовательский драйвер LIRC для Portaudio
License:        LicenseRef-Callaway-LGPLv2
Requires:       lirc-core%{?_isa} = %{version}-%{release}

%description -n %{name}-drv-portaudio
User-space driver supporting an IR receiver in microphone input using the
portaudio library.

%description -l ru -n %{name}-drv-portaudio
Пользовательский драйвер, поддерживающий ИК-приёмник через микрофонный вход с
использованием библиотеки portaudio.

%package drv-ftdi
Summary:        FTDI LIRC user-space driver
Summary(ru):    Пользовательский драйвер LIRC для FTDI
Requires:       lirc-core%{?_isa} = %{version}-%{release}

%description -n %{name}-drv-ftdi
User-space driver that works together with the kernel, providing support for
FTDI devices.

%description -l ru -n %{name}-drv-ftdi
Пользовательский драйвер, работающий совместно с ядром и обеспечивающий поддержку
устройств FTDI.

# RU: Не выдавать provides/requires из документации.
# EN: Do not generate provides/requires from documentation.
%global __provides_exclude_from ^%{_docdir}/.*$
%global __requires_exclude_from ^%{_docdir}/.*$

%prep
%setup -q -n %{name}-%{version}
%patch1 -p1 -b .media_lirc_h
%patch2 -p1 -b .media_lirc_h_revert
%patch3 -p1 -b .python_asyncio

sed -i -e 's/#effective-user/effective-user /' lirc_options.conf
sed -i -e '/^effective-user/s/=$/= lirc/' lirc_options.conf
sed -i '/User=/s/; *//' systemd/lircd.service
sed -i '/Group=/s/; *//' systemd/lircd.service
sed -i 's/; *user=/User=/' systemd/irexec.service
sed -i 's/; *group=/Group=/' systemd/irexec.service
sed -i -e "s|/usr/local/etc/|%{_sysconfdir}/|" contrib/irman2lirc

# RU: Конфигурация sysusers.d.
# EN: sysusers.d configuration.
cat > lirc.sysusers.conf <<'EOF'
u lirc - 'LIRC daemon user, runs lircd.' /var/log/lirc -
m lirc dialout
m lirc lock
m lirc input
EOF

%build
autoreconf -fi
export PYTHON=%{__python3}

%configure \
    --docdir="%{_pkgdocdir}" \
    --enable-uinput \
    --enable-devinput \
    --with-lockdir=%{_localstatedir}/lock/lockdev

%make_build LANG=C.utf8 V=0

%check
if test -d python-pkg/tests; then
    (cd python-pkg/tests && %{__python3} -m unittest discover)
fi

echo "Plugins: 40" > summary.ok
echo "Drivers: 51" >> summary.ok
echo "Errors: 0"   >> summary.ok
tools/lirc-lsplugins -U plugins/.libs -s > summary
diff -w summary summary.ok

%install
%make_install V=0 LIBTOOLFLAGS="--silent %{?Wnone}"

chmod 0755 %{buildroot}%{_datadir}/lirc/contrib/irman2lirc
find %{buildroot} -type f -name '*.la' -delete

install -pm 0755 contrib/irman2lirc %{buildroot}%{_bindir}/irman2lirc
install -Dpm 0644 contrib/60-lirc.rules %{buildroot}%{_udevrulesdir}/60-lirc.rules
install -Dpm 0644 %{SOURCE2} %{buildroot}%{_udevrulesdir}/99-remote-control-lirc.rules

mkdir -p %{buildroot}%{_tmpfilesdir}
echo "d %{_rundir}/lirc  0755  lirc  lirc  -" > %{buildroot}%{_tmpfilesdir}/lirc.conf

install -m 0644 -D lirc.sysusers.conf %{buildroot}%{_sysusersdir}/lirc.conf

%post -n %{name}-core
%systemd_post lircd.service lircmd.service
systemd-tmpfiles --create %{_tmpfilesdir}/lirc.conf || :

%preun -n %{name}-core
%systemd_preun lircd.service lircmd.service

%postun -n %{name}-core
%systemd_postun_with_restart lircd.service lircmd.service

%post -n %{name}-libs -p /sbin/ldconfig
%postun -n %{name}-libs -p /sbin/ldconfig

%files
%license COPYING COPYING.ciniparser COPYING.curl
%doc ChangeLog

%files -n %{name}-compat

%files -n %{name}-drv-portaudio
%{_libdir}/lirc/plugins/audio.so
%{_datadir}/lirc/configs/audio.conf

%files -n %{name}-drv-ftdi
%{_libdir}/lirc/plugins/ftdi.so
%{_datadir}/lirc/configs/ftdi.conf

%files -n %{name}-tools-gui
%{_bindir}/irxevent
%{_bindir}/xmode2
%{_mandir}/man1/irxevent*
%{_mandir}/man1/xmode2*

%files -n %{name}-config
%{_bindir}/irdb-get
%{_bindir}/lirc-config-tool
%{_bindir}/lirc-setup
%{_mandir}/man1/irdb-get*
%{_mandir}/man1/lirc-config-tool*
%{_mandir}/man1/lirc-setup*
%{_datadir}/lirc/configs/*
%exclude %{_datadir}/lirc/configs/ftdi.conf
%exclude %{_datadir}/lirc/configs/audio.conf

%files -n %{name}-core
%doc README AUTHORS NEWS
%dir %{_sysconfdir}/lirc
%{_sysconfdir}/lirc/lircd.conf.d
%config(noreplace) %{_sysconfdir}/lirc/lirc*.conf
%config(noreplace) %{_sysconfdir}/lirc/irexec.lircrc
%{_tmpfilesdir}/lirc.conf
/lib/systemd/system/irexec.service
/lib/systemd/system/lircd-setup.service
/lib/systemd/system/lircd-uinput.service
/lib/systemd/system/lircd.service
/lib/systemd/system/lircd.socket
/lib/systemd/system/lircmd.service
%{_udevrulesdir}/60-lirc.rules
%{_bindir}/ircat
%{_bindir}/irexec
%{_bindir}/irman2lirc
%{_bindir}/irpipe
%{_bindir}/irpty
%{_bindir}/irrecord
%{_bindir}/irsend
%{_bindir}/irsimreceive
%{_bindir}/irsimsend
%{_bindir}/irtestcase
%{_bindir}/irtext2udp
%{_bindir}/irw
%{_bindir}/lirc-init-db
%{_bindir}/lirc-lsremotes
%{_bindir}/lirc-make-devinput
%{_bindir}/lircrcd
%{_bindir}/mode2
%{_bindir}/pronto2lirc
%{_sbindir}/lirc-lsplugins
%{_sbindir}/lircd
%{_sbindir}/lircd-setup
%{_sbindir}/lircd-uinput
%{_sbindir}/lircmd
%{_libdir}/lirc/plugins
%exclude %{_libdir}/lirc/plugins/ftdi.so
%exclude %{_libdir}/lirc/plugins/audio.so
%{_libdir}/python%{python3_version}/site-packages/lirc
%{_libdir}/python%{python3_version}/site-packages/lirc-setup
%{_datadir}/lirc
%{_localstatedir}/lib/lirc/images
%{_localstatedir}/lib/lirc/plugins
%exclude %{_datadir}/lirc/configs/*
%{_mandir}/man1/ircat.1*
%{_mandir}/man1/irexec.1*
%{_mandir}/man1/irpipe.1*
%{_mandir}/man1/irpty.1*
%{_mandir}/man1/irrecord.1*
%{_mandir}/man1/irsend.1*
%{_mandir}/man1/irsimreceive.1*
%{_mandir}/man1/irsimsend.1*
%{_mandir}/man1/irtestcase.1*
%{_mandir}/man1/irtext2udp.1*
%{_mandir}/man1/irw.1*
%{_mandir}/man1/lirc-lsplugins.1*
%{_mandir}/man1/lirc-lsremotes.1*
%{_mandir}/man1/lirc-make-devinput.1*
%{_mandir}/man1/mode2.1*
%{_mandir}/man1/pronto2lirc.1*
%{_mandir}/man5/lircd.conf.5*
%{_mandir}/man5/lircrc.5*
%{_mandir}/man8/lircd-setup.8*
%{_mandir}/man8/lircd-uinput.8*
%{_mandir}/man8/lircd.8*
%{_mandir}/man8/lircmd.8*
%{_mandir}/man8/lircrcd.8*
%{_sysusersdir}/lirc.conf
%exclude %{_bindir}/lirc-data2table
%exclude %{_bindir}/lirc-postinstall
%exclude %{_mandir}/man1/lirc-postinstall.1*

%files -n %{name}-libs
%license COPYING COPYING.ciniparser COPYING.curl
%{_libdir}/libirrecord.so.*
%{_libdir}/liblirc.so.*
%{_libdir}/liblirc_client.so.*
%{_libdir}/liblirc_driver.so.*

%files -n %{name}-devel
%{_includedir}/lirc
%{_includedir}/lirc_client.h
%{_includedir}/lirc_driver.h
%{_includedir}/lirc_private.h
%{_libdir}/libirrecord.so
%{_libdir}/liblirc.so
%{_libdir}/liblirc_client.so
%{_libdir}/liblirc_driver.so
%{_libdir}/pkgconfig/lirc-driver.pc
%{_libdir}/pkgconfig/lirc.pc

%files -n %{name}-doc
%{_pkgdocdir}

%files -n %{name}-disable-kernel-rc
%{_udevrulesdir}/99-remote-control-lirc.rules

%changelog
* Wed Jan 28 2026 NiceOS Team <niceos@ncsgp.ru> - 0.10.2-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
