import subprocess

# Example: run VEP
# subprocess.run("vep -i ../data/sample_variants.vcf -o ../annotations/vep_output.txt --everything --cache", shell=True)

# Example: run ANNOVAR
subprocess.run("""
table_annovar.pl data/sample_variants.vcf humandb/ -buildver hg38 \
-out annotations/annovar_output -remove -protocol refGene,clinvar_20220320,gnomad211_exome \
-operation g,f,f -nastring .
""", shell=True)
