from collections import defaultdict

from utils import parent_distribution, phenotype_distribution


def calculate_widowspeak(parent_1, parent_2):
    genotype_dist = parent_distribution(parent_1, parent_2)
    return phenotype_distribution(genotype_dist, phenotype)

def phenotype(genotype):
    return "Widow's Peak" if "W" in genotype else "Straight Hairline"

