#!/bin/bash
#SBATCH --job-name=check_quotas
#SBATCH --output=quotas_output_2.txt
#SBATCH --error=quotas_error.txt
#SBATCH --time=00:10:00
#SBATCH --gres=gpu

OUTPUT_FILE="quotas_output_2.txt"
for dir in /scratch/grp/*; do
    echo "Quota for $dir:"
    sudo /usr/local/bin/ceph_quota --path "$dir" >> "$OUTPUT_FILE"
    echo "" >> "$OUTPUT_FILE"
done
