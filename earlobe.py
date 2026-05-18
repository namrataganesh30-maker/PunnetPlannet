from collections import defaultdict

from utils import parent_distribution, phenotype_distribution


def calculate_earlobe(parent_1, parent_2):
    genotype_dist = parent_distribution(parent_1, parent_2)
    return phenotype_distribution(genotype_dist, phenotype)

def phenotype(genotype):
    return "Free Earlobes" if "E" in genotype else "Attached Earlobes"


