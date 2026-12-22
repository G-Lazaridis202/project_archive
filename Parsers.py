#All are in Python

# Bed like parser 
def bed_like_parser_example(bed_like_string):
    final_dict = {}
    for part in bed_like_string.split(";"):
        all_parts = part.split(":")
        chr = part.split(":")[0]
        start_end = part.split(":")[1]
        start = start_end.split("-")[0]
        end = start_end.split("-")[1]
        final_dict[chr] = [int(start),int(end)]
    return final_dict
# Needs string like chr 1 : 50-60
# Creates a nice dictionary with all chrs 
# Can be expanded to contain if checks and cleaned up for efficiency

# Read example parser 
def read_parser_example(read_full_string):
    final_dict = {}
    for part in read_full_string.split(";"):
        key = part.split("=")[0] # AKA Read
        chrom = part.split("=")[1].split(":")[0]
        start = part.split("=")[1].split(":")[1].split("-")[0]
        end = part.split("=")[1].split(":")[1].split("-")[1].split("(")[0]
        strand = part.split("(")[1].strip(")")
        final_dict[key] = {"chrom":chrom,"start":int(start),"end":int(end),"strand":strand}
    return final_dict
#From RNA-seq for example

# Fasta Attribute Saver 
def fasta_h(fasta_h_file):
    result = {}
    for part in fasta_h_file.splitlines():
        if part.startswith(">"):
            seq, attrs = part.split(" ",1)
            inner_dict = {}
            for attr in attrs.split():
                attr_s, v = attr.split("=")
                if v.isdigit():
                    inner_dict[attr_s] = int(v)
                else:
                    inner_dict[attr_s] = v
            result[seq.lstrip(">")] = inner_dict
    return result
# If no attrs it crashes 
# To save FASTA Headers clenky, useful block 
