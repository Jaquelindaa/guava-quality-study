#!/bin/bash

RELEASES="v16.0 v17.0 v18.0 v19.0 v20.0 v21.0 v22.0 v23.0 v24.0 v25.0 v26.0 v27.0 v28.0 v29.0"
CK_JAR=~/guava-quality-study/tools/ck.jar
RELEASES_DIR=~/guava-quality-study/releases
RESULTS_DIR=~/guava-quality-study/results/ck

for tag in $RELEASES; do
  echo "================================================"
  echo "Rodando CK para release: $tag"
  echo "================================================"

  SOURCE_DIR=$RELEASES_DIR/$tag/guava/src

  # Criar diretório de saída para a release
  mkdir -p $RESULTS_DIR/$tag

  # Rodar CK
  # Parâmetros: <diretório do projeto> <usar jars? false> <max files por partição: 0=default> <métricas de variáveis? true>
  java -jar $CK_JAR \
    $SOURCE_DIR \
    false \
    0 \
    true \
    $RESULTS_DIR/$tag/

  echo "CK concluído para $tag. Arquivos gerados em $RESULTS_DIR/$tag/"
done

echo "==============================="
echo "CK finalizado para todas as releases!"
echo "==============================="
