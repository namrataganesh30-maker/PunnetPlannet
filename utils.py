from collections import defaultdict

def allele_distribution(genotype):
    if genotype[0] == genotype[1]:
        return {genotype[0]: 1.0}
    else:
        return {
            genotype[0]: 0.5,
            genotype[1]: 0.5
        }


def parent_distribution(parent_1, parent_2):
    p1 = allele_distribution(parent_1)
    p2 = allele_distribution(parent_2)

    child_dist = defaultdict(float)

    for a1, p_a1 in p1.items():
        for a2, p_a2 in p2.items():
            genotype = ''.join(sorted([a1, a2]))
            child_dist[genotype] += p_a1 * p_a2

    return dict(child_dist)


def phenotype_distribution(genotype_dist, phenotype):
    phenotypes = defaultdict(float)
    for genotype, prob in genotype_dist.items():
        phenotypes[phenotype(genotype)] += prob
    return dict(phenotypes)