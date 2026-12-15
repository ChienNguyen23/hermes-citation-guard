"""Offline regression tests for the four false-positive causes (no network).

Run:  python3 -I tests/test_false_positives.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import _load  # noqa: E402

cg = _load.load()
ex, vf, src = cg.extract, cg.verify, cg.sources
HERE = Path(__file__).parent
FAILS = []


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f"  ({detail})" if detail and not cond else ""))
    if not cond:
        FAILS.append(name)


# ------------------------------------------------- root cause 1: initials parsing
NST_SAMPLE = r"""
Yu.Ts. Oganessian, J. Phys. G: Nucl. Part. Phys. 34, R165 (2007). doi:10.1088/0954-3899/34/4/R01
S. Hofmann, J. Phys. G: Nucl. Part. Phys. 42, 114001 (2015). doi:10.1088/0954-3899/42/11/114001
Yu.Ts. Oganessian, V.K. Utyonkov, Rep. Prog. Phys. 78, 036301 (2015). doi:10.1088/0034-4885/78/3/036301
S. Hofmann, G. Münzenberg, Rev. Mod. Phys. 72, 733 (2000). doi:10.1103/RevModPhys.72.733
G.G. Adamian, N.V. Antonenko, W. Scheid et al., Nucl. Phys. A 633, 409 (1998). doi:10.1016/S0375-9474(98)00124-9
T. Cap, M. Kowal, K. Siwek-Wilczyńska, Eur. Phys. J. A 58, 231 (2022). doi:10.1140/epja/s10050-022-00891-8
V.I. Zagrebaev, W. Greiner, Phys. Rev. Lett. 101, 122701 (2008). doi:10.1103/PhysRevLett.101.122701
V.I. Zagrebaev, W. Greiner, Phys. Rev. C 83, 044618 (2011). doi:10.1103/PhysRevC.83.044618
R. Yanez, W. Loveland, Phys. Rev. C 91, 044608 (2015). doi:10.1103/PhysRevC.91.044608
J.J. Cowan, C. Sneden, J.E. Lawler et al., Rev. Mod. Phys. 93, 015002 (2021). doi:10.1103/RevModPhys.93.015002
M. Arnould, S. Goriely, K. Takahashi, Phys. Rep. 450, 97 (2007). doi:10.1016/j.physrep.2007.06.002
Y. Blumenfeld, T. Nilsson, P. Van Duppen, Phys. Scr. T152, 014023 (2013). doi:10.1088/0031-8949/2013/T152/014023
D.J. Morrissey, Eur. Phys. J. Spec. Top. 150, 365 (2007). doi:10.1140/epjst/e2007-00348-7
R. Ringle, G. Bollen, K. Lund et al., Nucl. Instrum. Methods Phys. Res. B 496, 61 (2021). doi:10.1016/j.nimb.2021.03.020
G. Bollen, C. Campbell, S. Chouhan et al., Nucl. Instrum. Methods Phys. Res. B 266, 4442 (2008). doi:10.1016/j.nimb.2008.05.058
Y. Hirayama, Y.X. Watanabe, N. Imai et al., Nucl. Instrum. Methods Phys. Res. B 317, 480 (2013). doi:10.1016/j.nimb.2013.06.032
Y. Hirayama, Y.X. Watanabe, N. Imai et al., Nucl. Instrum. Methods Phys. Res. B 353, 4 (2015). doi:10.1016/j.nimb.2015.04.001
Y. Hirayama, M. Mukai, Y.X. Watanabe et al., Phys. Rev. C 96, 014307 (2017). doi:10.1103/PhysRevC.96.014307
Y. Hirayama, M. Mukai, P. Schury et al., Nucl. Instrum. Methods Phys. Res. A 1058, 168838 (2024). doi:10.1016/j.nima.2023.168838
M. Rosenbusch, M. Wada, S. Chen et al., Nucl. Instrum. Methods Phys. Res. A 1047, 167824 (2023). doi:10.1016/j.nima.2022.167824
D.S. Hou, A. Takamine, M. Rosenbusch et al., Phys. Rev. C 108, 054312 (2023). doi:10.1103/PhysRevC.108.054312
A.A. Valverde, M.S. Martin, W.S. Porter et al., arXiv:2603.12359 (2026). doi:10.48550/arXiv.2603.12359
P. Karvonen, I.D. Moore, T. Sonoda et al., Nucl. Instrum. Methods Phys. Res. B 266, 4794 (2008). doi:10.1016/j.nimb.2008.07.022
J. Äystö, Nucl. Phys. A 693, 477 (2001). doi:10.1016/S0375-9474(01)00923-X
J. Even, X. Chen, A. Soylu et al., Atoms 10, 59 (2022). doi:10.3390/atoms10020059
W.R. Pla\ss, T. Dickel, S. Purushothaman et al., Nucl. Instrum. Methods Phys. Res. B 317, 457 (2013). doi:10.1016/j.nimb.2013.07.063
T. Dickel, C. Hornung, D. Amanbayev et al., Nucl. Instrum. Methods Phys. Res. B 541, 275 (2023). doi:10.1016/j.nimb.2023.05.018
A. Rotaru, D. Amanbayev, D.L. Balabanski et al., Nucl. Instrum. Methods Phys. Res. B 512, 83 (2022). doi:10.1016/j.nimb.2021.11.018
S. Zemlyanoy, V. Zagrebaev, E. Kozulin et al., J. Phys.: Conf. Ser. 724, 012057 (2016). doi:10.1088/1742-6596/724/1/012057
K. Wang, L.-N. Sheng, G. Wang et al., JINST 20, P08023 (2025). doi:10.1088/1748-0221/20/08/P08023
J.C. Yang, J.W. Xia, G.Q. Xiao et al., Nucl. Instrum. Methods Phys. Res. B 317, 263 (2013). doi:10.1016/j.nimb.2013.08.046
H.-D. Betz, Rev. Mod. Phys. 44, 465 (1972). doi:10.1103/RevModPhys.44.465
D. Amanbayev, W.R. Pla\ss, T. Dickel et al., Eur. Phys. J. Spec. Top. 234, 861 (2025). doi:10.1140/epjs/s11734-025-01605-z
S. Schwarz, Int. J. Mass Spectrom. 299, 71 (2011). doi:10.1016/j.ijms.2010.09.021
M. Wada, Y. Ishida, T. Nakamura et al., Nucl. Instrum. Methods Phys. Res. B 204, 570 (2003). doi:10.1016/S0168-583X(02)02151-1
T. Brunner, M.J. Smith, M. Brodeur et al., Nucl. Instrum. Methods Phys. Res. A 676, 32 (2012). doi:10.1016/j.nima.2012.02.004
A. Mollaebrahimi, D. Amanbayev, S. Ayet San Andrés et al., Nucl. Instrum. Methods Phys. Res. A 1055, 168554 (2023). doi:10.1016/j.nima.2023.168554
P. Dendooven, S. Purushothaman, K. Gloos, Nucl. Instrum. Methods Phys. Res. A 558, 580 (2006). doi:10.1016/j.nima.2005.12.201
J.-H. Li, D.-S. Hou, H.-F. Zhu et al., Nucl. Phys. Rev. 41, 135 (2024). doi:10.11804/NuclPhysRev.41.2023CNPC63
G. Bollen, D.J. Morrissey, S. Schwarz, Nucl. Instrum. Methods Phys. Res. A 550, 27 (2005). doi:10.1016/j.nima.2005.06.041
G. Bollen, Int. J. Mass Spectrom. 299, 131 (2011). doi:10.1016/j.ijms.2010.09.032
M. Ranjan, P. Dendooven, S. Purushothaman et al., Nucl. Instrum. Methods Phys. Res. A 770, 87 (2015). doi:10.1016/j.nima.2014.09.075
"""
cits = ex.extract_citations(NST_SAMPLE, max_items=100)
check("nst sample: all 42 entries extracted", len(cits) == 42, len(cits))
by_doi = {c.get("doi", "").lower(): c for c in cits}
expected = [
    ("10.1088/0954-3899/34/4/R01", "Oganessian", 2007),
    ("10.1103/RevModPhys.44.465", "Betz", 1972),
    ("10.11804/NuclPhysRev.41.2023CNPC63", "Li", 2024),
    ("10.1016/j.nimb.2013.07.063", "Plaß", 2013),
    ("10.3390/atoms10020059", "Even", 2022),
    ("10.1088/1748-0221/20/08/P08023", "Wang", 2025),
    ("10.1088/0031-8949/2013/T152/014023", "Blumenfeld", 2013),
]
for doi, author, year in expected:
    c = by_doi.get(doi.lower(), {})
    got_author = c.get("first_author")
    ok_author = got_author == author or (author == "Plaß" and got_author == "Plass")
    check(f"nst: first author {author} ({doi})", ok_author, got_author)
    check(f"nst: year {year} ({doi})", c.get("year") == year, c.get("year"))

# ------------------------------------------------- root cause 2: titles / years / LaTeX
for doi, label in [("10.3390/atoms10020059", "Atoms"), ("10.1088/1748-0221/20/08/P08023", "JINST")]:
    c = by_doi.get(doi.lower(), {})
    check(f"nst: journal fragment is not a title ({label})",
          not c.get("title") or label.lower() not in c.get("title", "").lower(), c.get("title"))

wrapped = (r"\chg{Y. Blumenfeld, T. Nilsson, P. Van Duppen, Phys. Scr. T152, 014023 (2013). "
           r"doi:10.1088/0031-8949/2013/T152/014023}")
wc = ex.extract_citations(wrapped)
check("latex: \\chg{...} wrapper unwrapped -> first author Blumenfeld",
      len(wc) == 1 and wc[0].get("first_author") == "Blumenfeld", wc)
check("latex: \\chg{...} wrapper keeps year 2013", wc and wc[0].get("year") == 2013,
      wc and wc[0].get("year"))
latex_authors = [
    (r"W.R. Pla\ss, T. Dickel. (2013). A title here. J. 3, 4.", "Plaß"),
    (r'G. S\"ummerer, A. B. (2000). A title here. J. 1, 2.', "Sümmerer"),
    (r"J. Gu\'enaut, A. B. (2001). A title here. J. 2, 3.", "Guénaut"),
]
for raw, want in latex_authors:
    check(f"latex: first author {want}", ex.guess_first_author(raw) == want, ex.guess_first_author(raw))
check("diacritics: Plaß matches Plass",
      vf._name_match("Plaß", "W.R. Plass") == "exact", vf._name_match("Plaß", "W.R. Plass"))
check("diacritics: Pla\\ss matches Plaß", bool(vf._name_match(r"Pla\ss", "Plaß")),
      vf._name_match(r"Pla\ss", "Plaß"))
check("diacritics: Sümmerer matches Summerer",
      vf._name_match("Sümmerer", "G. Summerer") == "exact", vf._name_match("Sümmerer", "G. Summerer"))
check("diacritics: Guénaut matches Guenaut",
      vf._name_match("Guénaut", "J. Guenaut") == "exact", vf._name_match("Guénaut", "J. Guenaut"))
us = ex._strip_latex(r"The U\.S\. economy in 2020")
check("latex: escaped abbreviation periods U\\.S\\. survive intact",
      "U.S." in us and "Ṡ" not in us and "ė" not in us, us)
check("latex: \\\"o decodes to ö", ex._strip_latex(r'\"o') == "ö", ex._strip_latex(r'\"o'))
check("latex: \\'{e} decodes to é", ex._strip_latex(r"\'{e}") == "é", ex._strip_latex(r"\'{e}"))
check("latex: \\ss decodes to ß", ex._strip_latex(r"\ss") == "ß", ex._strip_latex(r"\ss"))
href = ex._strip_latex(r"\href{https://doi.org/10.1234/x}{Clickable title of paper}")
check("latex: \\href keeps only link text and does not glue it to the URL",
      "Clickable title of paper" in href and "xClickable" not in href and "https://doi.org" not in href,
      href)
check("latex: guess_first_author on \\href line is not the URL scheme",
      ex.guess_first_author(r"\href{https://doi.org/10.1234/x}{Clickable title of paper}") != "https",
      ex.guess_first_author(r"\href{https://doi.org/10.1234/x}{Clickable title of paper}"))
adj = ex._strip_latex(r"\cmd{One}\cmd{Two}")
check("latex: adjacent wrapper groups stay separated", adj.strip() == "One Two", adj)
yt = ex.guess_year("1. Denniston M, Jiles R. Chronic hepatitis C virus infection in the United States, "
                   "National Health and Nutrition Examination Survey 2003 to 2010. Ann Intern Med. "
                   "2014;160:293-300.", "Chronic hepatitis C virus infection in the United States, "
                   "National Health and Nutrition Examination Survey 2003 to 2010")
check("year: year inside the title is still not the publication year", yt == 2014, yt)
check("year: journal-fragment title no longer hides the only year (Even 2022)",
      ex.guess_year("J. Even, X. Chen, A. Soylu et al., Atoms 10, 59 (2022). doi:10.3390/atoms10020059",
                    "Atoms 10, 59 (2022)") == 2022)
check("year: journal-fragment title no longer hides the only year (Wang 2025)",
      ex.guess_year("K. Wang, L.-N. Sheng, G. Wang et al., JINST 20, P08023 (2025). "
                    "doi:10.1088/1748-0221/20/08/P08023", "JINST 20, P08023 (2025)") == 2025)
crisis = "Smith A, Lee B. The crisis (2008) revisited. J. Econ. doi:10.1234/x"
crisis_title = ex.guess_title(crisis)
check("year: real title with (2008) yields no year when none is present",
      ex.guess_year(crisis, crisis_title) is None, (crisis_title, ex.guess_year(crisis, crisis_title)))

# ------------------------------------------------- root cause 3: non-Latin names
check("tokens: CJK name is not empty", ex.tokens("李金海") == ["李金海"], ex.tokens("李金海"))
check("names: identical CJK name matches exact",
      vf._name_match("李金海", "李金海") == "exact", vf._name_match("李金海", "李金海"))
check("names: Latin vs CJK is uncomparable, not a mismatch",
      vf._name_match("Li", "李金海") == "uncomparable", vf._name_match("Li", "李金海"))


# ------------------------------------------------- fake registry
def rec(title, fam, year, doi=None, full=None, notices=None, **kw):
    r = {"source": "crossref", "doi": doi, "title": title,
         "authors": [{"family": fam, "full": full or f"{fam} A"}],
         "years": [year], "journal": "J", "type": "journal-article", "notices": notices or []}
    r.update(kw)
    return r


class FakeClient:
    def __init__(self):
        self.cache = src.Cache(None)
        self.by_doi = {
            "10.1234/real": rec("Sleep duration and mortality in older adults", "Kim", 2019, "10.1234/real"),
            "10.1234/retracted": rec("Vitamin X cures everything", "Fraud", 2015, "10.1234/retracted",
                                     notices=[{"type": "retraction", "notice_doi": "10.1234/notice",
                                               "year": 2017, "source": "retraction-watch"}]),
            "10.11804/nuclphysrev.41.2023cnpc63": rec(
                "A study of nuclear reactions", "李", 2024, "10.11804/NuclPhysRev.41.2023CNPC63",
                full="李金海"),
            "10.1088/0954-3899/34/4/r01": rec(
                "A title for Oganessian", "Oganessian", 2007, "10.1088/0954-3899/34/4/R01",
                full="Yu.Ts. Oganessian"),
            "10.1103/revmodphys.44.465": rec(
                "A title for Betz", "Betz", 1972, "10.1103/RevModPhys.44.465", full="H.-D. Betz"),
            "10.1016/j.nimb.2013.07.063": rec(
                "A title for Plass", "Plaß", 2013, "10.1016/j.nimb.2013.07.063", full="W.R. Plaß"),
            "10.3390/atoms10020059": rec(
                "A title for Even", "Even", 2022, "10.3390/atoms10020059", full="J. Even"),
            "10.1088/1748-0221/20/08/p08023": rec(
                "A title for Wang", "Wang", 2025, "10.1088/1748-0221/20/08/P08023", full="K. Wang"),
            "10.1088/0031-8949/2013/t152/014023": rec(
                "A title for Blumenfeld", "Blumenfeld", 2013,
                "10.1088/0031-8949/2013/T152/014023", full="Y. Blumenfeld"),
        }
        self.search_pool = list(self.by_doi.values())

    def doi(self, d):
        if d.lower() in self.by_doi:
            return dict(self.by_doi[d.lower()])
        raise src.NotFound(d)

    crossref_work = doi

    def pubmed(self, p):
        raise src.NotFound(p)

    def arxiv(self, a):
        raise src.NotFound(a)

    def crossref_search(self, q, rows=5):
        return [dict(r) for r in self.search_pool]

    def pubmed_title_search(self, t, limit=3):
        return []

    def arxiv_title_search(self, t, limit=3):
        return []


fc = FakeClient()


def status_of(line, client=fc):
    c = ex.extract_citations(line)
    assert c, line
    return vf.check_one(c[0], client)


# ------------------------------------------------- F2: uncomparable authors are order-independent
order_results = []
for author_pairs in ([("Smith", "Smith A"), ("王伟", "王伟 B")],
                     [("王伟", "王伟 B"), ("Smith", "Smith A")]):
    rr = rec("A title", author_pairs[0][0], 2024, "10.1234/order")
    rr["authors"] = [{"family": fam, "full": full} for fam, full in author_pairs]
    cc = {"raw": "Li 2024 doi 10.1234/order in a longer sentence with several more words",
          "doi": "10.1234/order", "first_author": "Li", "year": 2024}
    check(f"names: cited Li vs {[full for _, full in author_pairs]} -> no author issue",
          vf._author_check(cc, rr) is None, vf._author_check(cc, rr))
    fc.by_doi["10.1234/order"] = rr
    res = vf.check_one(cc, fc)
    order_results.append((res["status"], tuple(res["issues"])))
    check(f"verdict: uncomparable author note is honest ({[full for _, full in author_pairs]})",
          any("not comparable" in i for i in res["issues"])
          and not any("metadata agree" in i for i in res["issues"]), res["issues"])
fc.by_doi.pop("10.1234/order", None)
check("verdict: both author orders give the same result", order_results[0] == order_results[1],
      order_results)
rr = rec("A title", "Smith", 2024, "10.1234/order")
rr["authors"] = [{"family": "Smith", "full": "Smith A"}, {"family": "王伟", "full": "王伟 B"}]
check("names: first author uncomparable does not scan later authors for a pseudo-match",
      vf._author_check({"first_author": "王伟"}, rr) is None,
      vf._author_check({"first_author": "王伟"}, rr))


# ------------------------------------------------- root cause 4: positive contradiction only
for doi in ("10.1088/0954-3899/34/4/R01", "10.1103/RevModPhys.44.465",
            "10.11804/NuclPhysRev.41.2023CNPC63", "10.1016/j.nimb.2013.07.063",
            "10.3390/atoms10020059", "10.1088/1748-0221/20/08/P08023",
            "10.1088/0031-8949/2013/T152/014023"):
    c = [x for x in cits if x.get("doi", "").lower() == doi.lower()][0]
    r = vf.check_one(dict(c), fc)
    check(f"nst verdict: {doi} -> verified (not wrong_id)", r["status"] == "verified",
          f"{r['status']} {r['issues']}")
    check(f"nst verdict: {doi} has explanatory note",
          any("no title" in i or "agree" in i for i in r["issues"]), r["issues"])

r = vf.check_one({"raw": "A long enough citation mentioning Kim in a sentence with several more words "
                        "doi 10.1234/real", "doi": "10.1234/real", "first_author": "Kim"},
                 fc)
check("verdict: no title, only first author comparable and agreeing -> verified",
      r["status"] == "verified" and any("no title" in i for i in r["issues"]),
      f"{r['status']} {r['issues']}")
r = vf.check_one({"raw": "A long enough citation mentioning 2019 in a sentence with several more words "
                        "doi 10.1234/real", "doi": "10.1234/real", "year": 2019},
                 fc)
check("verdict: no title, only year comparable and agreeing -> verified",
      r["status"] == "verified" and any("no title" in i for i in r["issues"]),
      f"{r['status']} {r['issues']}")

r = status_of("1. Kim A, Lee B. Sleep duration and mortality in older adults. J. 2019;1:1-2. doi:10.1234/real")
check("verdict: matching title/author/year -> verified", r["status"] == "verified",
      f"{r['status']} {r['issues']}")
r = status_of("1. Kim A. Sleep duration and mortality in older adults. J. 2012;1:1-2. doi:10.1234/real")
check("verdict: year mismatch alone stays metadata_mismatch", r["status"] == "metadata_mismatch",
      f"{r['status']} {r['issues']}")

# BibTeX CJK author sighting
bib_cjk = """@article{li2024,
  title = {A study of nuclear reactions},
  author = {李金海 and Others, A.},
  journal = {J}, year = {2024}, doi = {10.11804/NuclPhysRev.41.2023CNPC63}}"""
bc = ex.parse_bibtex(bib_cjk)
check("bibtex: CJK first author kept", bc and bc[0].get("first_author") == "李金海", bc)
br = vf.check_one(bc[0], fc)
check("bibtex: identical CJK author is not a mismatch", br["status"] == "verified",
      f"{br['status']} {br['issues']}")
check("bibtex: no 'authors: cited' issue for identical CJK",
      not any(i.startswith("authors: cited") for i in br["issues"]), br["issues"])

# ------------------------------------------------- preserved behaviour (D)
r = status_of("1. Kim A. Sleep duration and mortality in older adults. J. 2019;1:1-2. doi:10.1234/nope")
check("preserved: nonexistent DOI -> id_not_found", r["status"] == "id_not_found",
      f"{r['status']} {r['issues']}")
r = status_of("1. Doe J. Gut microbiome shifts after antibiotic exposure in infants. J. 2019;1:1-2. "
              "doi:10.1234/real")
check("preserved: DOI resolves to a different paper -> wrong_id", r["status"] == "wrong_id",
      f"{r['status']} {r['issues']}")
r = vf.check_one({"raw": "Doe. Gut microbiome shifts after antibiotic exposure. J. 2019.",
                  "doi": "10.1234/real", "title": "Gut microbiome shifts after antibiotic exposure"},
                 fc)
check("preserved: title contradiction alone -> wrong_id", r["status"] == "wrong_id",
      f"{r['status']} {r['issues']}")
r = status_of("1. Fraud A. Vitamin X cures everything. J. 2015;1:1-2. doi:10.1234/retracted")
check("preserved: retracted article -> retracted", r["status"] == "retracted",
      f"{r['status']} {r['issues']}")
r = status_of("1. Roe Z. Quantum cats. J. 2023;5:e1-e9.")
check("preserved: no id and no searchable title -> unchecked", r["status"] == "unchecked",
      f"{r['status']} {r['issues']}")
r = status_of("If useful, I can also add Doe, Roe et al. (2012), DOI 10.1234/real.")
check("preserved: no-title citation, author AND year disagree -> wrong_id",
      r["status"] == "wrong_id", f"{r['status']} {r['issues']}")

print(f"\n{'OK' if not FAILS else 'FAILED'}: {len(FAILS)} failure(s)")
sys.exit(1 if FAILS else 0)
