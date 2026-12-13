#!/bin/bash
#SBATCH --job-name gfpuv-prepmin
#SBATCH --partition normal
#SBATCH --time=04:00:00
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=16GB

module load tinker9
cd $SLURM_SUBMIT_DIR

# short minimization of protein + CRO + crystal waters before soaking
# (cpu tinker, stops at maxiter in test.key)
minimize -k test.key 6lr7_tinker_combined.xyz 0.01 > min_prep.out
