#!/bin/bash

REFMINER=~/guava-quality-study/tools/RefactoringMiner/bin/RefactoringMiner
GUAVA_REPO=~/guava-quality-study/guava
RESULTS_DIR=~/guava-quality-study/results/refactoring

RELEASES=(v10.0 v11.0 v12.0 v13.0 v14.0 v15.0 v16.0 v17.0 v18.0 v19.0 v20.0 v21.0 v22.0 v23.0 v24.0 v25.0 v26.0 v27.0 v28.0 v29.0)

mkdir -p $RESULTS_DIR

# Iterar sobre pares consecutivos de releases
for (( i=0; i<${#RELEASES[@]}-1; i++ )); do
  FROM=${RELEASES[$i]}
  TO=${RELEASES[$((i+1))]}
  PAIR="${FROM}_to_${TO}"

  echo "Detectando refatorações: $FROM → $TO"

  $REFMINER \
    -bc $GUAVA_REPO $FROM $TO \
    -json $RESULTS_DIR/${PAIR}.json

  echo "✓ Salvo: $RESULTS_DIR/${PAIR}.json"
done

echo "RefactoringMiner concluído para todos os pares!"
