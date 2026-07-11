%global tl_name xstix2
%global tl_revision 79273

Name:		texlive-%{tl_name}
Epoch:		1
Version:	20260603
Release:	%{tl_revision}.1
Summary:	Extended support for STIXTwo fonts
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/unicodetex/latex/xstix2
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/xstix2.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/xstix2.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
Using resources of the fontspec package, the xstix2 package adjusts
letter widths of the STIXTwo fonts and makes all the fonts in this
collection available.

