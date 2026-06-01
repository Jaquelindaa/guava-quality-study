#!/bin/bash

RELEASES="v10.0 v11.0 v12.0 v13.0 v14.0 v15.0 v16.0 v17.0 v18.0 v19.0 v20.0 v21.0 v22.0 v23.0 v24.0 v25.0 v26.0 v27.0 v28.0 v29.0"
RELEASES_DIR=~/guava-quality-study/releases

for tag in $RELEASES; do
  echo "Compilando release $tag..."
  cd $RELEASES_DIR/$tag

  # Tentar compilar com Maven (ignorando testes para economizar tempo)
  mvn compile -DskipTests -q 2>&1 | tail -5

  if [ $? -eq 0 ]; then
    echo "✓ $tag compilada com sucesso"
  else
    echo "✗ Erro na compilação de $tag — verificar manualmente"
  fi
done
