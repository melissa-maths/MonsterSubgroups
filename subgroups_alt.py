"""
$
\def \udot {\cdot}
\def \textup {\text}
\newcommand{\CO}{\textup{Co}_1}
\newcommand{\FI}{\textup{Fi}_{24}}
\newcommand{\SZ}{\textup{Suz}}
\newcommand{\HE}{\textup{He}}
\newcommand{\HN}{\textup{HN}}
\newcommand{\Th}{\textup{Th}}
\newcommand{\QStr}{2^{1+24}}
\newcommand{\BB}{\mathbb{B}}
\newcommand{\MM}{\mathbb{M}}
\newcommand{\QQ}{\mathbf{Q}}
\newcommand{\GG}{\mathbf{G}}
\newcommand{\J}[1]{\textup{J}_{#1}}
\newcommand{\MT}[1]{\textup{M}_{#1}}
\newcommand{\dih}[1]{\textup{D}_{#1}}
\newcommand{\sdih}[1]{\textup{SD}_{#1}}
\newcommand{\psl}[2]{\textup{PSL}_{#1} \left( #2 \right)}
\newcommand{\pgl}[2]{\textup{PGL}_{#1} \left( #2 \right)}
\newcommand{\ling}[2]{\textup{GL}_{#1} \left( #2 \right)}
\newcommand{\lins}[2]{\textup{SL}_{#1} \left( #2 \right)}
\newcommand{\unt}[2]{\textup{U}_{#1} \left( #2 \right)}
\newcommand{\orth}[3]{\textup{O}_{#2}^{#1} \left( #3 \right)}
\newcommand{\lie}[3]{\textup{#1}_{#2} \left( #3 \right)}
\newcommand{\alt}[1]{\textup{A}_{#1}}
\newcommand{\sym}[1]{\textup{S}_{#1}}
\newcommand{\symp}[2]{\textup{S}_{#1} \left( #2 \right)}
\newcommand{\aut}[1]{\textup{Aut} \left( #1 \right)}
\newcommand{\cm}[1]{C_\MM \left( #1 \right)}
\newcommand{\nm}[1]{N_\MM \left( #1 \right)}
\newcommand{\cma}[1]{C_\MM \left( \langle #1 \rangle \right)}
\newcommand{\nma}[1]{N_\MM \left( \langle #1 \rangle \right)}
$
# Some Alternative Constructions

<a id="intro"></a>
This serves as an appendix to the [main notebook](subgroups.ipynb),
presenting alternative generating sets (with proof) for certain
maximal subgroups of the Monster. Results, data, and concepts introduced
there or in the corresponding paper will be used freely
in the analogous sections below.

The differences between our original and modified constructions
are of two kinds. For conjugacy classes of 2-local subgroups,
we seek to provide generators of the [standard instances](https://mmgroup.readthedocs.io/en/latest/api.html#large-2-local-subgroups-of-the-monster)
implemented in `mmgroup`, which post-date the original constructions.
Other classes of subgroups, by contrast, are presented
with the aim of providing a pair of generating elements for every subgroup.
In some cases, we also use the opportunity to illustrate streamlined
approaches to the proofs which can be employed in the original instances.

Constants defined in the proofs below generally refer to the same elements
as in the corresponding section of the main notebook, except that
names for generators are largely co-opted to refer to the new generating sets
$S_N$; exceptions are noted where they occur. If required, names for elements
of the original generating set are prefixed with `old_`.

As before, subsections are largely independent of one another.
The only prerequisites are the [initialising cell](#begin) and,
in the case of 2-local subgroups (noted in the [table of contents](#toc)),
the header of the 2-local subgroups section.

## Table of Contents <a id="toc"></a>

Theorems and lemmas are numbered in accordance with the paper.


<table border="1">
 <thead><th colspan="3">

  Introduction

 </th></thead><tbody>
  <tr><td>
 
   [Introduction](#intro)

  </td><td></td><td></td></tr><tr><td>

   [Table of Contents](#toc)

  </td><td></td><td></td></tr>
 </tbody><thead><th colspan="3">

  Odd-local subgroups

 </th></thead><tbody>
  <tr><td>

   [Theorem 2.22](#norm7B2p)

  </td><td>

   $7^2{:}\lins{2}{7}$

  </td><td>

   Generating pair and streamlined proof

  </td></tr>
  <tr><td>

   [Theorem 2.23](#norm11_2)

  </td><td>

   $11^2{:}\left( 5 {\times} 2.\alt{5} \right)$

  </td><td>

   Generating pair and streamlined proof

  </td></tr>
  <tr><td>

   [Theorem 2.24](#norm13A)

  </td><td>

   $\left( 13{:}6 \times \psl{3}{3} \right) \udot 2$

  </td><td>

   Generating pair

  </td></tr>
  <tr><td>

   [Theorem 2.25](#norm13B)

  </td><td>

   $13^{1+2}{:}\left( 3 \times 4.\sym{4} \right)$

  </td><td>
  
    Generating pair
  
  </td></tr>
  <tr><td>

   [Theorem 2.26](#norm13B2)

  </td><td>

   $13^2{:}\lins{2}{13}{:}4$

  </td><td>
  
    Generating pair
  
  </td></tr>
 </tbody><thead><th colspan="3">

  [2-local subgroups](#2local)

 </th></thead><tbody>
  <tr><td>

   [Theorem 3.5](#norm2A2)

  </td><td>

   $2^2 \udot {}^2 \lie{E}{6}{2} {:} \sym{3}$

  </td><td>
  
    Generators for the instance [implemented in `mmgroup`](https://mmgroup.readthedocs.io/en/latest/api.html#large-2-local-subgroups-of-the-monster)
  
  </td></tr>
  <tr><td>

   [Theorem 3.7](#norm2B3)

  </td><td>

   $2^{3+6+12+18} \udot \left( \psl{3}{2} \times 3.\sym{6} \right)$

  </td><td>
  
    Generators for the instance [implemented in `mmgroup`](https://mmgroup.readthedocs.io/en/latest/api.html#large-2-local-subgroups-of-the-monster);
    requires [header](#2local) to be run first
  
  </td></tr>
  <tr><td>

   [Theorem 3.8](#norm2B5)

  </td><td>

   $2^{5+10+20} \udot \left( \sym{3} \times \psl{5}{2} \right)$

  </td><td>
  
    Generators for the instance [implemented in `mmgroup`](https://mmgroup.readthedocs.io/en/latest/api.html#large-2-local-subgroups-of-the-monster);
    requires [header](#2local) to be run first
  
  </td></tr>
  <tr><td>

   [Theorem 3.9](#normArk)

  </td><td>

   $2^{10+16} \udot \orth+{10}{2}$

  </td><td>
  
    Generators for the instance [implemented in `mmgroup`](https://mmgroup.readthedocs.io/en/latest/api.html#large-2-local-subgroups-of-the-monster);
    requires [header](#2local) to be run first
  
  </td></tr>
 </tbody><thead><th colspan="3">

    Projective Linear Groups

 </th></thead><tbody>
    <tr><td>

     Corollary 2 of ["Finding 59:29 in the Monster"](https://arxiv.org/abs/2607.28900) (Dietrich, Lee, Pisani, and Rizzoli)

    </td><td>

     $\psl{2}{59}$

    </td><td>

     More efficient proof of non-existence using $59{:}29$

    </td></tr>
 </tbody><thead><th colspan="3">

  Non-Local Subgroups

 </th></thead><tbody>
  <tr><td>

   [Theorem 6.2](#normAAA)

  </td><td>

   $\left( \alt{5} \times \alt{12} \right){:}2$

  </td><td>

   Generating pair

  </td></tr>
  <tr><td>

   [Theorem 6.4](#normACA)

  </td><td>

   $\left( \alt{5} \times \unt{3}{8}{:}3 \right){:}2$

  </td><td>

    Generating pair
  
  </td></tr>
  <tr><td>

   [Theorem 6.5](#normL7)

  </td><td>

   $\left( \psl{3}{2} \times \symp{4}{4}{:}2 \right) \udot 2$

  </td><td>
  
    Generating pair and streamlined proof
  
  </td></tr>
  <tr><td>

   [Theorem 6.6](#normL11)

  </td><td>

   $\left( \psl{2}{11} \times \MT{12} \right){:}2$

  </td><td>
  
    Generating pair and streamlined proof
  
  </td></tr>
  <tr><td>

   [Theorem 6.10](#normL11_2)

  </td><td>

   $\left( \psl{2}{11} \times \psl{2}{11} \right){:}4$

  </td><td>

   Generating pair and streamlined proof

  </td></tr>
  <tr><td>

   [Theorem 6.11](#unt3_4_4)

  </td><td>

   $\unt{3}{4}{:}4$

  </td><td>

   Generating pair and streamlined proof

  </td></tr>
</table>
"""
"""
Load some utilities and preliminary data. <a id="begin"></a>
"""

from helpers import MM, dim_q, size_image, e, z, check_singular, check_normalise, as_int, to_co1, comm, test_m11, map_to_vectors, test_xsl, test_pgl, check_lemma_2_2

# Required for Seysen's 2-groups
from mmgroup import Cocode, PLoop

# Generators for various subgroups A5
A5_dict = {
    "AAA": (MM("M<y_3dch*x_57fh*d_11ch*p_164842291*l_1*p_2640000*l_1*p_935210>"), MM("M<y_321h*x_361h*d_0a6dh*p_47182817*l_1*p_960*l_1*p_2112*l_1*p_2356800>")),
    "BAA": (MM("M<y_7afh*x_181fh*d_5bch*p_33460650*l_2*p_5115840>"), MM("M<y_237h*x_47ah*d_0c49h*p_31024125*l_1*p_466560*l_1*p_211776>")),
    "BBA": (MM("M<y_19bh*x_179h*d_0dd3h*p_2301167*l_2*p_1457280*l_1*p_464855*t_2*l_1*p_1394880*l_1*p_1457616*l_1*t_1*l_1*p_1499520*l_1*p_10671585*l_2*t_2*l_2*p_2787840*l_2*p_22753393*l_1*t_1*l_2*p_5760*l_1*t_1*l_2*p_2597760*l_1*p_85372339>"), MM("M<y_4d3h*x_7e9h*d_0b6ch*p_39136178*l_2*p_2344320*l_2*p_523428*t_1*l_1*p_2640000*l_1*p_22750595*l_1*t_1*l_1*p_2999040*l_1*p_33441186*l_1*t_2*l_1*p_1457280*l_2*p_7681*t_1*l_2*p_2830080*l_2*p_42676071*t_1*l_1*p_2999040*l_1*p_106706501*l_1*p_11594880*t_2*l_1*p_2640000*l_1*p_11222811>")),
    "ACA": (MM("M<y_106h*x_804h*d_50ah*p_10221120>"), MM("M<y_556h*x_1a7fh*d_0e26h*p_95605306*l_2*p_1985280*l_1*p_661019>")),
    "BCA": (MM("M<y_4f6h*x_1f98h*d_0b7h*p_67615847*l_1*p_2999040*l_1*p_86264262*l_2*p_11172480>"), MM("M<y_17h*x_2cdh*d_540h*p_21413172*l_1*p_1499520*l_2*p_64122837*l_2*p_1920>")),
    "BCB": (MM("M<y_4f6h*x_1f98h*d_0b7h*p_67615847*l_1*p_2999040*l_1*p_86264262*l_2*p_11172480>"), MM("M<y_4e1h*x_19cbh*d_9c8h*p_19643307*l_1*p_2999040*l_1*p_64003504*l_2*p_1478400>")),
    "B": (MM("M<y_64h*x_56dh*d_325h*p_219161657*l_2*p_17318400*l_1*p_11552640*t_1*l_2*p_80319360*l_2*p_131324208*l_1*t_1*l_1*p_70561920*l_1*p_209827200*l_1*t_2*l_2*p_6673920*l_1*p_63909120>"), MM("M<y_437h*x_0f53h*d_3ah*p_148262400*l_2*p_1985280*l_1*p_32978359*t_1*l_1*p_2027520*l_1*p_11688432*l_1*t_1*l_2*p_1394880*l_1*p_10665936*l_2*p_2416320*t_1*l_1*p_2027520*l_1*p_470471*t_2*l_2*p_2830080*l_2*p_106661290*t_1*l_2*p_2597760*l_1*p_43613421*t_2*l_2*p_2830080*l_2*p_96456578>")),
    "T": (MM("M<y_1a4h*x_9aah*d_6h*p_183850438*l_2*p_2787840*l_2*p_22811953*t_1*l_1*p_1499520*l_2*p_32977413*l_2*t_2*l_1*p_1499520*l_2*p_1866474*l_2*t_2*l_2*p_2830080*l_2*p_11177514*t_1*l_2*p_1900800*l_2*p_18279*t_2*l_2*p_2787840*l_2*p_507110*t_2*l_2*p_2386560*l_2*p_42757857>"), MM("M<y_501h*x_0b20h*d_5a0h*p_55017756*l_1*p_466560*l_1*p_32993856*t_2*l_1*p_2999040*l_1*p_1480810*l_1*t_1*l_1*p_44837760*t_1*l_2*p_2956800*l_1*p_96035088*t_2*l_2*p_2956800*l_1*p_53352355>"))
}

"""
# Odd-local subgroups

## $7^2{:}\lins{2}{7}$ <a id="norm7B2p"></a>

Our generators for this maximal subgroup are
"""

g7b = MM("M<y_3c6h*x_132ah*d_9c8h*p_242606227*l_1*p_1499520*l_1*p_32471268*t_1*l_2*p_1900800*l_2*p_12556160*l_2*t_1*l_2*p_1457280*l_1*p_12127174*l_1*t_2*l_1*p_3569280*l_1*t_1*l_2*p_2956800*l_1*p_53370901*t_2*l_2*p_1985280*l_1*p_63997847*t_2*l_2*p_2830080*l_2*p_10773725*t_2*l_1*p_6087360*l_1>")
h7b = MM("M<y_599h*x_237h*d_0e76h*p_139011497*l_2*p_2956800*l_1*p_1912825*l_1*t_1*l_2*p_2787840*l_2*p_33397891*l_1*t_1*l_2*p_1393920*l_1*p_22416*l_2*p_2475840*t_2*l_2*p_2956800*l_1*p_10702214*t_2*l_1*p_2640000*l_1*p_661025*l_2*t_1*l_1*p_1457280*l_2*p_96458467*l_2*p_464640>")
S_N = (g7b, h7b)

"""
Recall that an instance of this subgroup is given by
the normaliser of the elementary abelian group with generators
"""

x7b = MM("M<y_5d3h*x_0a6dh*d_8d4h*p_111142481*l_1*p_2999040*l_1*p_43234193>")
y7b = MM("M<y_4a9h*x_1744h*d_0c88h*p_124439088*l_2*p_2597760*l_1*p_10860102*t_1*l_2*p_2386560*l_2*p_10772578*t_1*l_2*p_2956800*l_1*p_53817946*t_1*l_2*p_1858560*l_2*p_21333360*t_2*l_2*p_2830080*l_2*p_85837074*l_2*p_11151360*t_1*l_1*p_1457280*l_2*p_12549552*l_2>")
L_E = (x7b, y7b)

"""
As such, first confirm that $g_{7b}, h_{7b} \in \nma{x_{7b}, y_{7b}}$.
"""

vecs = map_to_vectors(L_E)
check_normalise(L_E, S_N, group_set=vecs) # True

"""
Now show that $x_{7b}, y_{7b} \in \langle g_{7b}, h_{7b} \rangle$
by exhibiting explicit words.
"""

y7b == ((h7b*g7b)**3*g7b**2)**2 # True
x7b == y7b**((h7b*g7b*h7b)**-2) # True

"""
Finally, check that the conjugation action of the group induces
$\left| \psl{2}{7} \right| = 336$ automorphisms of
$\langle x_{7b}, y_{7b} \rangle$; since this latter group is elementary abelian
with structure $7^2$, the result follows.
"""

size_image(S_N, vecs, basis=L_E) # 336

"""
## $11^2{:}\left( 5 {\times} 2.\alt{5} \right)$ <a id="norm11_2"></a>

Our generators for this maximal subgroup are as follows.
"""

g11_2 = MM("M<y_5e6h*x_1e92h*d_0b10h*p_10454550*l_2*p_2344320*l_2*p_1873187*t_2*l_2*p_2956800*l_1*p_33016793*t_2*l_2*p_2880*l_2*p_43613424*t_1*l_2*p_1920*l_2*p_42789744*t_2*l_2*p_2386560*l_2*p_85377140*t_1*l_2*p_1943040*l_2*p_43148608*t_2*l_1*p_1499520*l_2*p_21342872>")
h11_2 = MM("M<y_5b5h*x_0e29h*d_83ch*p_66189826*l_2*p_1900800*l_2*p_4849*l_2*t_2*l_1*p_1457280*l_2*p_23192976*l_1*t_1*l_2*p_2787840*l_2*p_12108945*l_1*t_2*l_1*p_1499520*l_1*p_42677991*t_2*l_2*p_2597760*l_1*p_86260449*t_2*l_1*p_2640000*l_1*p_21870054*l_1*t_2*l_2*p_2386560*l_2*p_96456608*t_1*l_2*p_2386560*l_2*p_96021713>")
S_N = (g11_2, h11_2)

"""
Recall that an instance of this subgroup is given by
the normaliser of the elementary abelian group with generators
"""

x11 = MM("M<y_4bdh*x_120h*d_52ch*p_87984372*l_1*p_3840*l_1*p_21360*l_1*p_135360>")
y11 = MM("M<y_389h*x_0d8dh*d_0d9ch*p_150523146*l_1*p_2640000*l_1*p_10668793*t_1*l_2*p_2597760*l_1*p_21348617*t_1*l_1*p_2832000*t_1*l_1*p_1499520*l_2*p_63997801*t_1*l_1*p_1499520*l_2*p_1527956>")
L_E = (x11, y11)

"""
As such, first confirm that $g_{11_2}, h_{11_2} \in \nma{x_{11}, y_{11}}$.
"""

vecs = map_to_vectors(L_E)
check_normalise(L_E, S_N, group_set=vecs) # True

"""
Now show that $x_{11}, y_{11} \in \langle g_{11_2}, h_{11_2} \rangle$
by exhibiting explicit words.
"""

y11 == ((g11_2*h11_2)**g11_2)**5/((g11_2*h11_2)**h11_2)**5 # True
x11 == ((g11_2*h11_2)**(g11_2**2))**30/((g11_2*h11_2)**(h11_2*g11_2))**30 # True

"""
Finally, check that the conjugation action of the group induces
$\left| 5 \times 2.\alt{5} \right| = 600$ automorphisms of
$\langle x_{11}, y_{11} \rangle$; since this latter group is elementary abelian
with structure $11^2$, the result follows.
"""

size_image(S_N, vecs, basis=L_E) # 600

"""
## $\left( 13{:}6 \times \psl{3}{3} \right) \udot 2$ <a id="norm13A"></a>

Our generators for this maximal subgroup are as follows.
"""

g13 = MM("M<y_1abh*x_18a9h*d_9e1h*p_61797649*l_1*p_3721920*l_2*t_1*l_2*p_1943040*l_2*p_33396803*l_2*t_1*l_1*p_1394880*l_1*p_3072*l_2*p_10358400*t_1*l_2*p_2956800*l_1*p_43683480*t_2*l_2*p_2830080*l_2*p_1397941*l_1*t_1*l_2*p_2830080*l_2*p_85377138*t_2*l_2*p_2956800*l_1*p_21422710>")
h13 = MM("M<y_441h*x_1ffch*d_0bfeh*p_66972391*l_2*p_2344320*l_2*p_22370*l_2*t_2*l_2*p_2597760*l_1*p_21862386*l_1*t_2*l_1*p_2027520*l_1*p_21867357*l_1*t_2*l_1*p_1499520*l_2*p_53803578*t_1*l_2*p_1858560*l_1*p_21456*l_2*p_1122240*t_1*l_2*p_31680*l_1*t_2*l_2*p_2386560*l_2*p_64021779>")
S_N = (g13, h13)

"""
Recall that an instance of this subgroup is given by
the normaliser of the element of order 13
"""

x13 = MM("M<y_519h*x_0cb8h*d_3abh*p_178084032*l_2*p_2344320*l_2*p_471482*l_1*t_1*l_2*p_2830080*l_2*p_22371347*l_2*t_2*l_1*p_1499520*l_2*p_22779365*l_2*t_1*l_2*p_2597760*l_1*p_11179396*t_1*l_1*p_1499520*l_2*p_85838017*t_2*l_1*p_1499520*l_1*p_64024721*t_2*l_2*p_2386560*l_2*p_21335269>")
L_E = [x13]

"""
(Note this element $g_{13}$ has been renamed to $x_{13}$, only for this proof,
to avoid conflicting with the new generator $g_{13}$ of the normaliser.)  
As such, first confirm that $g_{13}, h_{13} \in \nm{x_{13}}$.
"""

check_normalise(L_E, S_N) # True

"""
Now exhibit a subgroup of $\cm{x_{13}} \cap \langle g_{13}, h_{13} \rangle$ containing
$\left| \psl{3}{3} \right| = 5616$ elements, but excluding $x_{13}$; since
$|x_{13}|$ is prime, it follows by Lemma 2.1 that this group and $x_{13}$ generate
$\left| 13 \times \psl{3}{3} \right|$ elements of the centraliser.
"""

# Element taking PSL(3, 3) into G_x0 by conjugation
c = MM("M<y_4e2h*x_1c8eh*d_0a4eh*p_199351965*l_2*p_1985280*l_1*p_29906*l_2*t_1*l_1*p_2027520*l_1*p_13038213*l_1*t_2*l_1*p_1415040*l_1*p_22272*l_2*p_1914240*t_1*l_2*p_1985280*l_1*p_21357329*t_2*l_1*p_1457280*l_2*p_85818775*l_2*p_971520*t_1*l_2*p_1858560*l_1*p_2208*l_2*p_1904640>")

x = g13**13
y = (g13**h13*g13**(h13**2))**13
x13**x == x13**y == x13 # True

xc = x**c
yc = y**c
size_image((xc, yc)) # 5616
xc.in_G_x0() # True
yc.in_G_x0() # True
(x13**c).in_G_x0() # False

"""
Since the generators of the subgroup, but not $x_{13}$, belong to $\GG^{c^{-1}}$,
we have a subgroup with the desired properties.

To conclude the proof, it suffices to exhibit an explicit word for $x_{13}$
and check that $x_{13}^{\langle g_{13}, h_{13} \rangle}$ contains all $13 - 1 = 12$
non-trivial powers of $x_{13}$.
"""

x13 == g13**40 # True
x13**h13 == x13**6 # True

"""
The result follows from the fact that 6 is a primitive root modulo 13.
"""

"""
## $13^{1+2}{:}\left( 3 \times 4.\sym{4} \right)$ <a id="norm13B"></a>

Our generators for this maximal subgroup are as follows.
"""

g13b = MM("M<y_5eh*x_4a5h*d_65bh*p_223660988*l_2*p_2956800*l_1*p_22351234*t_1*l_1*p_1499520*l_2*p_1301*t_2*l_2*p_2956800*l_1*p_43150596*t_2*l_1*p_1499520*l_2*p_11151856*t_2*l_1*p_1499520*l_1*p_11597008*l_2*t_2*l_2*p_2956800*l_1*p_64043921*t_2*l_2*p_1985280*l_1*p_86256611>")
h13b = MM("M<y_1efh*x_48fh*d_292h*p_35502474*l_2*p_2830080*l_2*p_2210*t_2*l_2*p_1943040*l_2*p_22758230*l_2*t_2*l_2*p_960*l_2*p_466848*l_2*p_1548480*t_1*l_2*p_1457280*l_1*p_22409*t_1*l_2*p_2956800*l_1*p_42836757*t_2*l_2*p_2830080*l_2*p_21417105*t_1*l_1*p_1499520*l_2*p_21341858>")
S_N = (g13b, h13b)

"""
Recall that the following set $L_N$ generates an instance of this subgroup,
which is the normaliser of the element $c$.
"""

g13 = MM("M<y_519h*x_0cb8h*d_3abh*p_178084032*l_2*p_2344320*l_2*p_471482*l_1*t_1*l_2*p_2830080*l_2*p_22371347*l_2*t_2*l_1*p_1499520*l_2*p_22779365*l_2*t_1*l_2*p_2597760*l_1*p_11179396*t_1*l_1*p_1499520*l_2*p_85838017*t_2*l_1*p_1499520*l_1*p_64024721*t_2*l_2*p_2386560*l_2*p_21335269>")
c = MM("M<y_0fh*x_0bc4h*d_59h*p_207376512*l_2*p_1943040*l_2*p_22272232*l_2*t_1*l_1*p_1499520*l_1*p_22439*l_1*t_1*l_1*p_1394880*l_1*p_21456*l_2*p_4776960*t_2*l_1*p_1499520*l_2*p_53357227*t_1*l_2*p_960*l_2*p_10665792*l_1*p_6086400*t_1*l_2*p_1943040*l_2*p_64043939*t_2*l_2*p_2956800*l_1*p_64017049>")
c2 = MM("M<y_79ch*x_0c7dh*d_944h*p_77869291*l_1*p_2027520*l_1*p_11601784*l_1*t_2*l_2*p_2830080*l_2*p_31997172*l_2*t_2*l_2*p_1985280*l_1*p_2418728*l_1*t_2*l_1*p_1499520*l_2*p_127991658*t_1*l_2*p_1900800*l_2*p_528273*t_2*l_2*p_1900800*l_2*p_1868369*l_2*t_2*l_2*p_1920*l_2*p_85812144*t_2*l_1*p_1499520*l_1*p_86279586>")
x1 = MM("M<y_50ah*x_1241h*d_0efah*p_199140999*l_2*p_1900800*l_2*p_85092*t_1*l_2*p_1985280*l_1*p_33414099*l_2*t_2*l_2*p_2787840*l_2*p_1465424*l_2*t_2*l_2*p_1900800*l_2*p_4802*t_2*l_2*p_2956800*l_1*p_43594886*t_2*l_1*p_1499520*l_2*p_85330007*t_1*l_2*p_2386560*l_2*p_53884407*t_1*l_1*p_1499520*l_2*p_53815333>")
x2 = MM("M<y_5b1h*x_13fah*d_37h*p_232192719*l_2*p_1457280*l_1*p_11672163*t_1*l_2*p_2787840*l_2*p_471431*l_2*t_2*l_2*p_1985280*l_1*p_23263157*l_2*t_1*l_2*p_2597760*l_1*p_64020819*t_1*l_1*p_1499520*l_2*p_21424630*t_2*l_2*p_2956800*l_1*p_43176417*t_1*l_2*p_1900800*l_2*p_5776>")
L_N = (g13, c, c2, x1, x2)
L_E = [c]

"""
As such, first confirm that $g_{13b}, h_{13b} \in \nm{x_{13}}$.
"""

check_normalise(L_E, S_N) # True

"""
It then suffices to exhibit explicit words for the elements of $L_N$
in those of $S_N$.
"""

c == g13b**-12 # True
c2 == (g13b*h13b**5*g13b*h13b)**-4 # True
g13 == (g13b**2*h13b**4)**6*c**2*c2**2 # True
x2 == 1/c*g13b # True
x1 == 1/c2*h13b/x2 # True

"""
## $13^2{:}\lins{2}{13}{:}4$ <a id="norm13B2"></a>
Generators are given by
"""

g13b2 = MM("M<y_5a3h*x_1fa1h*d_962h*p_231664908*l_1*p_1457280*l_2*p_7787*l_2*t_2*l_2*p_2830080*l_2*p_11666*l_2*t_2*l_2*p_2386560*l_2*p_23202532*l_2*t_2*l_1*p_2027520*l_1*p_1045814*t_2*l_2*p_2386560*l_2*p_42798265*t_2*l_2*p_2386560*l_2*p_42707866*t_1*l_2*p_1900800*l_2*p_160695>")
h13b2 = MM("M<y_565h*x_6b5h*d_6c5h*p_22280669*l_1*p_2640000*l_1*p_22796709*l_1*t_2*l_2*p_2787840*l_2*p_11706857*l_1*t_2*l_1*p_2640000*l_1*p_12688*l_2*t_1*l_2*p_1943040*l_2*p_10774417*t_2*l_2*p_1394880*l_1*p_466752*l_2*p_744960*t_1*l_2*p_2956800*l_1*p_85415621*t_1*l_2*p_1985280*l_1*p_42707872>")
S_N = (g13b2, h13b2)

"""
Recall that an instance of this subgroup is given by
the normaliser of the elementary abelian group with generators
"""

c = MM("M<y_0fh*x_0bc4h*d_59h*p_207376512*l_2*p_1943040*l_2*p_22272232*l_2*t_1*l_1*p_1499520*l_1*p_22439*l_1*t_1*l_1*p_1394880*l_1*p_21456*l_2*p_4776960*t_2*l_1*p_1499520*l_2*p_53357227*t_1*l_2*p_960*l_2*p_10665792*l_1*p_6086400*t_1*l_2*p_1943040*l_2*p_64043939*t_2*l_2*p_2956800*l_1*p_64017049>")
c2 = MM("M<y_79ch*x_0c7dh*d_944h*p_77869291*l_1*p_2027520*l_1*p_11601784*l_1*t_2*l_2*p_2830080*l_2*p_31997172*l_2*t_2*l_2*p_1985280*l_1*p_2418728*l_1*t_2*l_1*p_1499520*l_2*p_127991658*t_1*l_2*p_1900800*l_2*p_528273*t_2*l_2*p_1900800*l_2*p_1868369*l_2*t_2*l_2*p_1920*l_2*p_85812144*t_2*l_1*p_1499520*l_1*p_86279586>")
L_E = (c, c2)

"""
As such, first confirm that $g_{13b2}, h_{13b2} \in \nma{c, c_2}$.
"""

vecs = map_to_vectors(L_E)
check_normalise(L_E, S_N, group_set=vecs) # True

"""
Now show that $c, c_2 \in \langle g_{13b2}, h_{13b2} \rangle$
by exhibiting explicit words.
"""

c == ((g13b2*h13b2*g13b2**2*h13b2)/(h13b2*g13b2**2*h13b2*g13b2))**4 # True
c2 == 1/c**(1/h13b2) # True

"""
Finally, check that the conjugation action of the group induces
$\left| \lins{2}{13}{:}4 \right| = 8736$ automorphisms of
$\langle c, c_2 \rangle$; since this latter group is elementary abelian
with structure $13^2$, the result follows.
"""

size_image(S_N, vecs, basis=L_E) # 8736

"""
# 2-local subgroups <a id="2local"></a>

For the classes of 2-local subgroups appearing below with normal subgroups
that contain a 2B involution, first observe that the instances
[implemented in `mmgroup`](https://mmgroup.readthedocs.io/en/latest/api.html#large-2-local-subgroups-of-the-monster)
are conjugate to those constructed in our original proofs
by a common element $c$ (`conjugator` in the code):
"""

conjugator = MM("M<y_71ch*x_14eeh*d_173h*p_144545558*t_1*l_2>")

"""
Recall that the following ten generators are used for our
normalised 2-groups: the first three generate the $2^3$,
the first four $V = 2^4$ (mentioned in the $2^5$ normaliser proof),
the first four and the sixth the (type II) $2^5$, the first five
the type I $2^5$ (mentioned in the $2^{10}$ normaliser proof),
and all ten the $2^{10}$.
"""

z1 = z**MM("M<t_1>")
w = MM("M<d_684h>")
k4 = MM("M<d_65bh>")
k5 = MM("M<d_19h>")
ρ = MM("M<y_4efh*x_54fh*d_0dfh*p_77227505*t_1*l_1*p_824640*t_2*l_1*p_2809920>")
L_E = (z, z1, w, k4, k4**(ρ**16), k5, k5**(ρ**16), k5**ρ, k5**(ρ**30), k5**(ρ**15))

"""
The next ten generate Seysen's 2-groups, with the same choice of indices
for each group as above.
"""

# Auxiliary data
mmd = lambda l: MM("d", Cocode(l).cocode)
p = PLoop(list(range(8)))

S_E = [MM("q", "-"), MM("q", "-Omega"), mmd([0, 1, 2, 3]), mmd([0, 1, 4, 5])]
S_E += [mmd([0, 2, 4, 6]), mmd([0, 2, 4, 7]), mmd([0, 3, 4, 5]), mmd([3, 4])]
S_E += [MM("x", p), MM("y", p)]

"""
Conjugation by $c$ induces the following isomorphism between
$\langle L_E \rangle$ and $\langle S_E \rangle$; note that
the subgroups generated by elements at the indices mentioned, and thus
the normalisers of those 2-groups, correspond.
"""

(L_E[0]*L_E[1])**conjugator == S_E[0] # True
L_E[2]**conjugator == S_E[1] # True
(L_E[1]*L_E[2])**conjugator == S_E[2] # True

(L_E[0]*L_E[1]*L_E[2]*L_E[3])**conjugator == S_E[3] # True

(L_E[1]*L_E[2]*L_E[5])**conjugator == S_E[4] # True

(L_E[1]*L_E[2]*L_E[4])**conjugator == S_E[5] # True

L_E[9]**conjugator == S_E[6] # True
(L_E[1]*L_E[6]*L_E[7]*L_E[9])**conjugator == S_E[7] # True
(L_E[0]*L_E[6]*L_E[7]*L_E[8]*L_E[9])**conjugator == S_E[8] # True
(L_E[0]*L_E[1]*L_E[6]*L_E[9])**conjugator == S_E[9] # True

"""
## $2^2 \udot {}^2 \lie{E}{6}{2} {:} \sym{3}$ <a id="norm2A2"></a>
Generators for the instance of this subgroup
[implemented in `mmgroup`](https://mmgroup.readthedocs.io/en/latest/api.html#large-2-local-subgroups-of-the-monster)
are given by
"""

g2 = MM("M<y_42h*x_1ea5h*d_0b3ch*p_41692527*l_1*p_4456320*l_2*p_12439680*l_2*t_1*l_2*p_4012800*l_2*p_12439680*l_2*t_1*l_2*p_16431360*l_1*p_11996160*l_2>")
h2 = MM("M<y_149eh*d_0fdbh*p_103380661*l_1*p_14657280*l_1*p_1351680*l_2*t_1*l_2*p_15987840*l_1*p_11996160*l_1*t_1*l_2*p_13326720*l_1*p_12883200>")
S_N = (g2, h2)

"""
Recall that another instance of this subgroup, generated by
"""

# Original values of g2, h2
old_g2 = MM("M<y_3a5h*x_153ch*d_47h*p_154067048*l_2*p_1943040*l_2*p_33454549*l_1*t_2*l_2*p_60360960*l_2*p_212044848*l_2*t_1*l_1*p_59917440*l_2*p_169466928*l_1*t_2*l_1*p_4456320*l_2>")
old_h2 = MM("M<y_0b5h*x_0b3ah*d_735h*p_192529580*l_2*p_1920*l_2*p_23232*l_2*p_535680*t_2*l_2*p_70561920*l_1*p_193416960*l_2*t_2*l_1*p_60804480*l_2*p_169910448*l_1*t_2*l_1*p_4456320*l_2>")
L_N = (old_g2, old_h2)

"""
is defined as the normaliser of
"""

y = MM("M<d_200h>")
y1 = y**old_g2
L_E = [y, y1]

"""
Conjugation by the following element takes $\langle L_E \rangle$
to the Klein 2-group normalised by the instance in `mmgroup`.
"""

c2 = MM("M<y_0b6h*x_8ech*d_0dfch*p_43951618*l_1*p_79432320*l_2*p_2682240*t_1*l_1*p_4899840*l_1*p_1795200*l_1*t_1*l_2*p_4456320*l_2*p_11996160*l_2>")

# Seysen's generators for a Klein 2-group with normaliser as sought
# Auxiliary function
mmd = lambda l: MM("d", Cocode(l).cocode)
S_E = [mmd([2, 3]), mmd([1, 2])]

y**c2 == S_E[0] # True
y1**c2 == S_E[1] # True

"""
Thus, show that conjugation by $c_2$ takes the original elements $g_2, h_2$
to those given in $S_N$.
"""

old_g2**c2 == g2 # True
old_h2**c2 == h2 # True

"""
## $2^{3+6+12+18} \udot \left( \psl{3}{2} \times 3.\sym{6} \right)$ <a id="norm2B3"></a>

Generators for the instance of this subgroup
[implemented in `mmgroup`](https://mmgroup.readthedocs.io/en/latest/api.html#large-2-local-subgroups-of-the-monster)
are given by
"""

g3 = MM("M<y_507h*x_77fh*d_5a9h*p_42683012*t_2*l_1>")
h3 = MM("M<y_617h*x_1a17h*d_746h*p_43126372*l_2*t_1*l_2>")
S_N = (g3, h3)

"""
Per the discussion at the [head of the section](#2local), it suffices
to check that the new values of $g_3, h_3$ are conjugates of
their old values by $c$ (`conjugator` in the code).
"""

# Original values of g3, h3
old_g3 = MM("M<y_462h*x_611h*d_90fh*p_40550696*l_1*p_57699840*t_1>")
old_h3 = MM("M<y_2ebh*x_1317h*d_5cdh*p_216349744*t_1>")

old_g3**conjugator == g3 # True
old_h3**conjugator == h3 # True

"""
## $2^{5+10+20} \udot \left( \sym{3} \times \psl{5}{2} \right)$ <a id="norm2B5"></a>

Generators for the instance of this subgroup
[implemented in `mmgroup`](https://mmgroup.readthedocs.io/en/latest/api.html#large-2-local-subgroups-of-the-monster)
are given by
"""

g5 = MM("M<y_206h*x_0c2ch*d_1e1h*p_52841418*l_2*p_42620160*t_2*l_1>")
h5 = MM("M<y_102h*x_14c3h*d_5b1h*p_138632141*l_1*p_42620160*t_2*l_1*t_1>")
S_N = (g5, h5)

"""
Per the discussion at the [head of the section](#2local), it suffices
to check that the new values of $g_5, h_5$ are conjugates of
their old values by $c$ (`conjugator` in the code).
"""

# Original values of g5, h5
old_g5 = MM("M<y_504h*x_4a2h*d_0edfh*p_29114354*l_1*p_57699840*t_1>")
old_h5 = MM("M<y_4fah*x_1fdfh*d_0a85h*p_32789328*l_1*p_57699840*t_1>")

old_g5**conjugator == g5 # True
old_h5**conjugator == h5 # True

"""
## $2^{10+16} \udot \orth+{10}{2}$ <a id="normArk"></a>
*Standard*s for the instance of this subgroup
[implemented in `mmgroup`](https://mmgroup.readthedocs.io/en/latest/api.html#large-2-local-subgroups-of-the-monster)
are given by
"""

g10 = MM("M<y_4b3h*x_13h*d_0aadh*p_51025947*l_2*p_960*t_1*l_1*p_2880*l_1*t_2*l_1*p_11552640*t_2>")
h10 = MM("M<y_473h*x_16b3h*d_0c56h*p_43547675*l_2*p_1351680*l_2*t_1*l_1*p_960*t_1>")
S_N = (g10, h10)

"""
Per the discussion at the [head of the section](#2local), it suffices
to check that the new values of $g_5, h_5$ are conjugates of
their old values by $c$ (`conjugator` in the code).
"""

# Original values of g10, h10
old_g10 = MM("M<y_1a6h*x_1cf8h*d_0d6fh*p_161209616*l_2*p_2349120*t_2*l_2*p_2936640*t_2*l_1*p_97173120>")
old_h10 = MM("M<y_26eh*x_1115h*d_0acdh*p_27244563*l_2*p_1523520*t_2*l_1*p_4651200*l_2*t_1*l_1*p_2449920>")

old_g10**conjugator == g10 # True
old_h10**conjugator == h10 # True

"""
# The Non-Local Subgroups

## $\left( \alt{5} \times \alt{12} \right){:}2$ <a id="normAAA"></a>

Generators are
"""

gAAA = MM("M<y_19fh*x_3ch*d_0f94h*p_41945265*l_2*p_1457280*l_1*p_53793072*t_2*l_2*p_1943040*l_2*p_11726964*t_2*l_2*p_1900800*l_2*p_218416*t_1*l_1*p_78545280*l_2*p_162814224*t_1*l_2*p_1943040*l_2*p_85370418*l_1*p_2831040*t_2*l_2*p_1457280*l_1*p_155937>")
hAAA = MM("M<y_466h*x_1b04h*d_474h*p_116877558*l_2*p_2597760*l_1*p_33456442*t_1*l_2*p_1457280*l_1*p_470569*t_2*l_1*p_1499520*l_1*p_21505443*t_1*l_1*p_2027520*l_1*p_135648*t_2*l_1*p_2027520*l_1*p_10679248*l_2*t_2*l_1*p_2640000*l_1*p_997*t_2*l_1*p_1499520*l_1*p_96458468>")
S_N = (gAAA, hAAA)

"""
Recall that this subgroup is the normaliser of the type AAA $\alt{5}$
exhibited in [Lemma 4.1](#lemma):
"""

L_E = g2_AAA, g3_AAA = A5_dict["AAA"]

"""
We verify the generators via much the same process as was used in the original proof.
First confirm that $g_{AAA}, h_{AAA} \in \nm{L_E}$ by showing that both act
on $g_{2AAA}, g_{3AAA}$ in such a way as to induce an automorphism of $\alt{5}$.
In particular, note that conjugation by $h_{AAA}$ induces an outer automorphism:
"""

g2_AAA**gAAA == g2_AAA**g3_AAA # True
g3_AAA**gAAA == g3_AAA**(g2_AAA*g3_AAA) # True

g2_AAA*hAAA == hAAA*g2_AAA # True
A5_AAA = size_image(L_E, as_int, list)
a2_centraliser = [x for x in A5_AAA if g2_AAA*x == x*g2_AAA]
g3_AAA**hAAA in A5_AAA # True
as_int(g3_AAA**hAAA) in {as_int(g3_AAA**x) for x in a2_centraliser} # False

"""
To show that $g_{AAA}, h_{AAA}$ generate the full normaliser,
now demonstrate $g_{2AAA}, g_{3AAA}$ lie in the generated group.
"""

g2_AAA == gAAA**33*(gAAA**22)**hAAA # True
g3_AAA == g2_AAA*gAAA**11 # True

"""
Define elements $x_3, x_{10} \in \langle g_{AAA}, g_{AAA} \rangle$
which commute with $\langle g_{2AAA}, g_{3AAA} \rangle$, and check
that they satisfy a presentation given by Coxeter and Moser:
for $\alt{12} \cong \cma{L_E}$.
"""

# Auxiliary centralising elements
a, b = gAAA**5, hAAA**2
all(x*y == y*x for x in (a, b) for y in L_E) # True

x3 = (a**4*b)**7
x10 = a**3*b*a*b*a**2

x3**3 == x10**10 == (x3*x10)**11 == e # True
comm(x3, x10)**2 == (x3*x10**-2*x3*x10**2)**2 == e # True
comm(x3, x10**3)**2 == (x3*x10**-4*x3*x10**4)**2 == e # True
comm(x3, x10**5)**2 == e # True

"""
Having already shown $h_{AAA}$ induces an outer automorphism of
$\langle g_{2AAA}, g_{3AAA} \rangle$, it follows that $h_{AAA}$ lies
in the part of the $\alt{5}$ normaliser outside
the $\alt{5} \times  \alt{12}$, giving the entire $\left( \alt{5} \times \alt{12} \right){:}2$.
"""

"""
## $\left( \alt{5} \times \unt{3}{8}{:}3 \right){:}2$ <a id="normACA"></a>
Generators are
"""

# hACA is as before
gACA = MM("M<y_1c6h*x_9b8h*d_219h*p_91427949*l_1*p_2027520*l_1*p_22769799*l_1*t_1*l_2*p_467520*l_1*p_2112*l_1*t_1*l_1*p_2880*l_1*p_464880*l_1*p_1039680*t_2*l_2*p_2830080*l_2*p_64082439*t_2*l_2*p_1943040*l_2*p_53805520*t_1*l_2*p_1900800*l_2*p_621526*t_1*l_1*p_1499520*l_1*p_106664182>")
hACA = MM("M<y_449h*x_35h*d_64eh*p_128178071*l_2*p_108704640*l_2*t_1*l_1*p_1499520*l_2*p_26084*l_1*t_1*l_2*p_2386560*l_2*p_465945*l_1*t_1*l_2*p_1943040*l_2*p_64122823*t_1*l_1*p_1499520*l_1*p_42729008*t_2*l_2*p_2830080*l_2*p_21543028>")
S_N = (gACA, hACA)

"""
Recall that this subgroup is the normaliser of the type ACA $\alt{5}$
exhibited in [Lemma 4.1](#lemma):
"""

L_E = g2_ACA, g3_ACA = A5_dict["ACA"]

"""
We verify the generators via much the same process as was used in the original proof.
First confirm that $g_{ACA}, h_{ACA} \in \nm{L_E}$ by showing that both act
on $g_{2ACA}, g_{3ACA}$ in such a way as to induce an automorphism of $\alt{5}$.
In particular, note that conjugation by $h_{ACA}$ induces an outer automorphism:
"""

g2_ACA**gACA == g2_ACA**(g3_ACA*g2_ACA) # True
g3_ACA**gACA == g3_ACA**g2_ACA # True

g2_ACA**hACA == g2_ACA # True
A5_ACA = size_image(L_E, as_int, list)
x2_centraliser = [x for x in A5_ACA if g2_ACA*x == x*g2_ACA]

g3_ACA**hACA in A5_ACA # True
as_int(g3_ACA**hACA) in {as_int(g3_ACA**x) for x in x2_centraliser} # False

"""
To show that $g_{AAA}, h_{AAA}$ generate the full normaliser,
now demonstrate $g_{2ACA}, g_{3ACA}, v$ lie in the generated group,
where $v$ is the element defined in the original proof
as $g_{ACA}^4$ (with the original --- different --- value of $g_{ACA}$).
"""

g2_ACA == gACA**3*(gACA**12)**hACA # True
g3_ACA == (gACA**6)**hACA*gACA**6*(gACA**3)**hACA # True

# Original value of gACA
old_gACA = MM("M<y_7ach*x_407h*d_15ch*p_25808336*l_1*p_2999040*l_1*p_468643*t_2*l_2*p_2597760*l_1*p_10796555*t_2*l_2*p_1393920*l_2*p_1056432*t_2*l_1*p_2370240*t_1*l_2*p_2956800*l_1*p_127995497*t_1*l_2*p_2597760*l_1*p_96477714*t_1*l_2*p_96729600*l_2>")
old_gACA**4 == gACA**10 # True

"""
Since $\langle g_{AAA}, h_{AAA} \rangle$ contains $L_E$, $h_{AAA}$
(which is unchanged from the original generating set), $v$, and an element $h_{AAA}$
which induces an outer automorphism of $\langle L_E \rangle$ by conjugation,
the desired result follows directly from the original proof.
"""

"""
## $\left( \psl{3}{2} \times \symp{4}{4}{:}2 \right) \udot 2$ <a id="normL7"></a>
Generators are
"""

# gL2_7 is as before
gL2_7 = MM("M<y_686h*x_1b55h*d_3f9h*p_29084233*l_1*p_3840*l_1*p_4176*l_1*p_10522560>")
hL2_7 = MM("M<y_42dh*x_114bh*d_1d9h*p_216480228*l_1*p_71005440*l_1*p_182328960*l_1*t_2*l_2*p_2386560*l_2*p_22779369*t_2*l_2*p_2956800*l_1*p_43148590*t_1*l_1*p_2640000*l_1*p_1503073*t_2*l_2*p_2956800*l_1*p_106701718*t_2*l_2*p_1985280*l_1*p_127991617*t_1*l_1*p_1499520*l_2*p_42711782>")
S_N = (gL2_7, hL2_7)

"""
Recall that an instance of this maximal subgroup is
the normaliser of the subgroup generated by
"""

xL2_7 = MM("M<y_686h*x_1445h*d_875h*p_29084233*l_1*p_3840*l_1*p_4176*l_1*p_10522560>")
yL2_7 = MM("M<y_124h*x_365h*d_8cch*p_174585578*l_2*p_960*l_1*p_12609360>")
L_E = (xL2_7, yL2_7)

# Check values against formulae used to define xL2_7, yL2_7 originally
old_hL2_7 = MM("M<y_144h*x_17beh*d_94eh*p_87520527*l_2*p_2830080*l_2*p_11595204*t_2*l_2*p_71005440*l_1*p_202287360*l_2*t_2*l_2*p_47942400*l_2*p_221802288*l_1*t_1*l_2*p_2344320*l_2*p_23223833*l_2*t_1*l_1*p_5639040*l_1*t_2*l_2*p_2386560*l_2*p_11142839>")
xL2_7 == gL2_7**8 # True
yL2_7 == old_hL2_7**17 # True

"""
We verify the generators via much the same process as was used in the original proof.
First confirm that $g_{L2(7)}, h_{L2(7)} \in \nma{L_E}$ by showing that both act
on $x_{L2(7)}, y_{L2(7)}$ in such a way as to induce an automorphism of $\psl{2}{7}$.
In particular, note that conjugation by $h_{L2(7)}$ takes $y_{L2(7)}$ to
$y_{L2(7)}^{y_{L2(7)} x_{L2(7)}}$ while inverting (and then conjugating
by $y_{L2(7)} x_{L2(7)}$) $x_{L2(7)}$, thus inducing an outer automorphism:
"""

# Since xL2_7 is a power of gL2_7, they obviously commute
xL2_7**hL2_7 == 1/xL2_7**(yL2_7*xL2_7) # True
yL2_7**gL2_7 == yL2_7**hL2_7 == yL2_7**xL2_7 # True

"""
Now check that $x_{L2(7)}, y_{L2(7)} \in \langle g_{L2(7)}, h_{L2(7)} \rangle$,
and exhibit what we claim are generators $u, v$ of
$\cma{x_{L2(7)}, y_{L2(7)}} \cong \symp{4}{4}{:}2$:
"""

# Since xL2_7 is a power of gL2_7, it obviously lies in the group
yL2_7 == xL2_7**hL2_7*xL2_7**5 # True

u = gL2_7**7
v = (xL2_7*xL2_7**hL2_7)**3*hL2_7**2

xL2_7*u == u*xL2_7 # True
xL2_7*v == v*xL2_7 # True
yL2_7*u == u*yL2_7 # True
yL2_7*v == v*yL2_7 # True

"""
Since $u, v$ lie in the relevant centraliser, it suffices
to show that they cannot both belong to a maximal subgroup
of $\symp{4}{4}{:}2$.

To confirm that $u$ and $v$ generate the centraliser, first observe that
the group they generate contains $z$, an element of order 17, and
the following elements of $\GG = \cm{z}$:
"""

z == (u*(u*v**4*u*v)**2*(u*v**3*(u*v)**3)**5)**4 # True
(u*v).order() # 17

z_cent_0 = [u, (u*v**4*u*v)**2, (u*v**3*(u*v)**3)**5]
all(x*z == z*x for x in z_cent_0) # True

"""
Data in the GAP Character Table Library reveal, however, that
the only maximal subgroups of $\symp{4}{4}{:}2$ with order
divisible by 17 are $\symp{4}{4}$ and $\psl{2}{16}.4$,
neither of which have involutions centralisers of orders
divisible by powers of 2 greater than 256.
That $\symp{4}{4}{:}2 < \langle u, v \rangle$ will follow if it can
be shown the elements in `z_cent_0` generate a group of order 512.
"""

size_image(z_cent_0) # 512

"""
The overall theorem follows from the earlier result that
conjugation by $h_{L2(7)}$ induces an outer automorphism on the $\psl{2}{7}$.
"""

"""
## $\left( \psl{2}{11} \times \MT{12} \right){:}2$ <a id="normL11"></a>
Generators are
"""

# h11 is as before
g11 = MM("M<y_1a2h*x_115bh*d_121h*p_129951847*l_2*p_111809280*t_1*l_1*p_1499520*l_1*p_1487540*t_1*l_1*p_1499520*l_1*p_21336157*t_2*l_2*p_1900800*l_2*p_23239332*l_2*t_2*l_2*p_1900800*l_2*p_11542*t_2*l_1*p_1499520*l_2*p_43149812>")
h11 = MM("M<y_4bdh*x_1120h*d_52ch*p_87984372*l_1*p_3840*l_1*p_21360*l_1*p_135360>")
S_N = (g11, h11)

"""
Recall that an instance of this maximal subgroup is
the normaliser of the subgroup generated by
"""

g2_AAA, g3_AAA = A5_dict["AAA"]
x11 = MM("M<y_4bdh*x_120h*d_52ch*p_87984372*l_1*p_3840*l_1*p_21360*l_1*p_135360>")
L_E = (g2_AAA, x11)

"""
We verify the generators via much the same process as was used in the original proof.
First confirm that $g_{11}, h_{11} \in \nma{L_E}$ by showing that both act
on $g_{2AAA}, x_{11}$ in such a way as to induce an automorphism of $\psl{2}{11}$.
In particular, note that conjugation by $g_{11}$ takes $g_{2AAA}$ to
$g_{2AAA}^{g_{2AAA} x_{11}^{-1}}$ while inverting (and then conjugating
by $g_{2AAA} x_{11}^{-1}$) $x_{11}$, thus inducing an outer automorphism:
"""

g2_AAA**g11 == g2_AAA**(1/x11) # True
x11**g11 == 1/x11**(g2_AAA/x11) # True

g2_AAA**h11 == g2_AAA**x11 # True
x11**h11 == x11 # True

"""
Now check that $g_{2AAA}, x_{11} \in \langle g_{11}, h_{11} \rangle$,
and exhibit what we claim are generators $u, v$ of
$\cma{g_{2AAA}, x_{11}} \cong \MT{12}$:
"""

x11 == h11**12 # True
g2_AAA == x11*g11**12*x11**2 # True

w = h11**11
u = w*w**g11*w**(g11**4)
v = w*w**g11*w**(g11**2)*w**(g11**3)

x11*u == u*x11 # True
x11*v == v*x11 # True
g2_AAA*u == u*g2_AAA # True
g2_AAA*v == v*g2_AAA # True

"""
Since $u, v$ lie in the relevant centraliser, it suffices
to show that they cannot both belong to a maximal subgroup
of $\MT{12}$. This follows upon computation of their orders.
"""

u.order() # 11
v.order() # 10

"""
If $u$ and $v$ do not generate the entire $\MT{12}$, they must lie inside one of
its 3 maximal subgroups with orders divisible by 11; none of these, however,
contain elements of order 10.

The proof is complete in light of the earlier result that
conjugation by $h_{11}$ induces an outer automorphism on the $\psl{2}{11}$.
"""

"""
## $\left( \psl{2}{11} \times \psl{2}{11} \right){:}4$ <a id="normL11_2"></a>

Our generators are
"""

# x4 is as before
a = MM("M<y_496h*x_0ad2h*d_5abh*p_99121089*l_1*p_2640000*l_1*p_23234375*l_1>")
x4 = MM("M<y_4a9h*x_898h*d_1ach*p_74531712*l_2*p_1900800*l_2*p_12614870*l_2*t_2*l_2*p_2344320*l_2*p_31997157*l_1*t_1*l_1*p_2880*l_2*p_21312*l_2*p_10252800*t_1*l_2*p_1900800*l_2*p_932277*t_1*l_1*p_1499520*l_2*p_64121894*t_1*l_2*p_2597760*l_1*p_42706968*t_2*l_2*p_2956800*l_1*p_42667409>")
S_N = (a, x4)

"""
Recall that the following set $L_N$ generates
an instance of such a subgroup.
"""

g2_AAA, g3_AAA = A5_dict["AAA"]
x11 = MM("M<y_4bdh*x_120h*d_52ch*p_87984372*l_1*p_3840*l_1*p_21360*l_1*p_135360>")
L_N = (g2_AAA, x11, x4)

"""
It thus suffices to show that $\langle L_N \rangle \le \langle S_N \rangle \le
    \langle L_N \rangle$, which we do by exhibiting explicit words
for each generating set in terms of the other. For the first containment:
"""

# x4 is a common generator
a == g2_AAA*x11 # True

"""
And for the second:
"""

# x4 is, again, a common generator
x11 == (1/a**(x4**2)*a)**6 # True
g2_AAA == a/x11 # True

"""
## $\unt{3}{4}{:}4$ <a id="unt3_4_4"></a>

Generators are
"""

# g3_G, a12 are as before
g2_G, g3_G = A5_dict["BCB"]
a12 = MM("M<y_578h*x_309h*d_1f8h*p_113794596*l_1*p_2027520*l_1*p_10863009*t_1*l_1*p_2999040*l_1*p_1871269*l_2*t_1*l_1*p_1457280*l_2*p_12556433*l_1*t_1*l_1*p_2999040*l_1*p_6743*t_1*l_1*p_1499520*l_1*p_127990661*t_1*l_1*p_1858560*l_1*p_21408*l_2*p_240000*t_2*l_1*p_4797120*l_1*t_2*l_2*p_2830080*l_2*p_106700769>")
S_N = (a12, g3_G)

"""
Recall that an instance of this subgroup is generated
by the two elements in $S_N$ and a third generator
"""

j2 = MM("M<y_538h*x_170fh*d_0a21h*p_129570785*l_1*p_1499520*l_2*p_12610123*t_2*l_1*p_2640000*l_1*p_1867433*l_1*t_2*l_2*p_1900800*l_2*p_2798997*l_2*t_2*l_1*p_1499520*l_2*p_127989729*t_2*l_2*p_2830080*l_2*p_21352704*t_2*l_2*p_1985280*l_1*p_127995457*t_1*l_2*p_2597760*l_1*p_64002648*t_1*l_2*p_1943040*l_2*p_96485380>")

"""
It clearly suffices to show that $\left| \langle S_N \rangle \right| \ge
    \left| \unt{3}{4}{:}4 \right|$. To this end, note that
the following elements satisfy the presentation for $\unt{3}{4}$
given in the original proof:
"""

u = (a12**6*g3_G)**4
v = (g3_G*a12**6)*(g3_G*a12**3)**2

u**2 == v**3 == (u/v*u*v)**5 == (u*v)**15 == e # True
((u*v)**3*(u/v)**3)**3 == (u/v*(u*v)**5)**4 == e # True

"""
Since $\unt{3}{4}$ is simple, it follows from Von Dyck's theorem
that $\langle u, v \rangle \cong \unt{3}{4}$. The required lower
bound for $\left| \langle S_N \rangle \right|$ is then attained
as before using the fact that, whereas this group contains no elements
of order 6, $\left| a_{13} \right| = 12$.
"""
