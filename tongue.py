from collections import defaultdict

from utils import parent_distribution, phenotype_distribution


def calculate_tongue(parent_1, parent_2):
    genotype_dist = parent_distribution(parent_1, parent_2)
    return phenotype_distribution(genotype_dist, phenotype)

def phenotype(genotype):
    return "Can Roll Tongue" if "T" in genotype else "Can't Roll Tongue"