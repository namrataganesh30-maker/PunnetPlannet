from collections import defaultdict

def calculate_blood(p1_abo, p1_rh, p2_abo, p2_rh):

    abo_dist = combine_parents(p1_abo.upper(), p2_abo.upper())
    rh_dist = combine_parents(p1_rh, p2_rh)

    final_dist = defaultdict(float)

    for abo_geno, abo_prob in abo_dist.items():
        abo_type = abo_phenotype(abo_geno)

        for rh_geno, rh_prob in rh_dist.items():
            rh_type = rh_phenotype(rh_geno)

            final_type = abo_type + rh_type
            final_dist[final_type] += abo_prob * rh_prob

    return dict(final_dist)


def combine_parents(geno1, geno2):
    p1 = allele_distribution(geno1)
    p2 = allele_distribution(geno2)

    child_dist = defaultdict(float)

    for a1, p_a1 in p1.items():
        for a2, p_a2 in p2.items():
            genotype = ''.join(sorted([a1, a2]))
            child_dist[genotype] += p_a1 * p_a2

    return child_dist


def allele_distribution(genotype):
    if len(genotype) != 2:
        raise ValueError("Genotype must have exactly 2 alleles.")

    a1, a2 = genotype[0], genotype[1]

    if a1 == a2:
        return {a1: 1.0}
    else:
        return {a1: 0.5, a2: 0.5}


def abo_phenotype(genotype):
    if genotype in ["AA", "AO"]:
        return "A"
    elif genotype in ["BB", "BO"]:
        return "B"
    elif genotype == "AB":
        return "AB"
    elif genotype == "OO":
        return "O"


def rh_phenotype(genotype):
    if "R" in genotype:
        return "+"
    else:
        return "-"