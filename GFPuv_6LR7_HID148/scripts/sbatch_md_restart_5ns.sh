#!/bin/bash
#SBATCH --job-name t9-gfpuvHID-md
#SBATCH -C GPU_GEN:VLT
#SBATCH --gpus 1
#SBATCH --nodes=1
#SBATCH --mem-per-cpu=8GB
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=8
#SBATCH --no-requeue
# partition and time limit go on the command line, e.g. sbatch -p gpu --time=18:00:00 ...
# this continues md.xyz/md.dyn in the run folder for another 5 ns

module load tinker9
date

RUNDIR=/scratch/users/asadi1/t9-gfpuvHID-md-54865817
cd $RUNDIR

# keep the last log and restart file, dynamic9 overwrites md.out
cp md.out md_before_${SLURM_JOB_ID}.out
cp md.dyn md_before_${SLURM_JOB_ID}.dyn

dynamic9 md.xyz -k md.key 5000000 1.0 5.0 4 300 1.0 > md.out

date
