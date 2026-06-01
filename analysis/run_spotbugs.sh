#!/bin/bash

# Ajuste para o seu caminho real
SPOTBUGS_JAR=~/guava-quality-study/tools/spotbugs/lib/spotbugs.jar
RELEASES_DIR=~/guava-quality-study/releases
RESULTS_DIR=~/guava-quality-study/results/spotbugs

RELEASES="v10.0 v11.0 v12.0 v13.0 v14.0 v15.0 v16.0 v17.0 v18.0 v19.0 v20.0"

for tag in $RELEASES; do
    echo "------------------------------------------"
    echo "Analisando bugs na release $tag..."
    mkdir -p "$RESULTS_DIR/$tag"
    
    # Aponta para a pasta de classes compiladas em vez do arquivo .jar
    CLASSES_DIR="$RELEASES_DIR/$tag/guava/target/classes"

    if [ -d "$CLASSES_DIR" ]; then
        java -jar "$SPOTBUGS_JAR" -xml:withMessages \
             -output "$RESULTS_DIR/$tag/spotbugs.xml" \
             "$CLASSES_DIR"
        echo "✓ XML gerado para $tag"
    else
        echo "✗ Erro: Pasta de classes não encontrada em $tag."
        echo "  Certifique-se de que a compilação funcionou nesta pasta."
    fi
done
