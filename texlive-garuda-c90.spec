%global tl_name garuda-c90
%global tl_revision 60832

Name:		texlive-%{tl_name}
Version:	%{tl_revision}
Release:	1
Summary:	TeX support (from CJK) for the garuda font
Group:		Publishing
URL:		https://www.ctan.org/pkg/garuda-c90
License:	LPPL
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/garuda-c90.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/garuda-c90.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
BuildRequires:	texlive-tlpkg
%texlive_base_requires
Requires:	texlive(fonts-tlwg)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
TeX support (from CJK) for the garuda font

