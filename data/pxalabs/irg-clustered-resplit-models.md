# PxALabs/irg-clustered-resplit-models

## Resumen

`PxALabs/irg-clustered-resplit-models` es un repositorio de artefactos de investigación del proyecto *Interpretable Regulatory Genomics* (PxA Labs), no un modelo de lenguaje. Contiene 57 ficheros de pesos entrenados para clasificar ventanas de 1.000 pb de elementos reguladores de la cromatina (cCRE de ENCODE SCREEN v4, ensamblado GRCh38) frente a negativos emparejados por contenido de GC, en tres biosamples: células T, K562 y GM12878.

El objetivo del experimento (W3.3, notebook 26) es auditar cómo el diseño del split de datos afecta al AUROC reportado. El split canónico retiene cromosomas completos (train chr1-14, X, Y; val chr15-18; test chr19-22), pero no elimina secuencias parálogas o derivadas de repeticiones compartidas entre splits. Este repositorio re-divide las mismas ventanas mediante clusters de similitud Jaccard de 8-mers (tau = 0,20) y reentrena los mismos modelos bajo ambos esquemas.

Incluye además un control de estratificación por etiquetas (notebook 31, añadido el 2026-12-05) que iguala tamaño y tasa de positivos de cada split a los del split cromosómico. El autor advierte explícitamente que son modelos de investigación para análisis de fuga de datos, no predictores de producción, y que las CNN están infraentrenadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tres familias: ShallowCNN (PyTorch), AttnCNN (PyTorch) y XGBoost sobre frecuencias de 6-mers |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de 1.000 pb por ventana |
| Tipos de cuantización | No disponible (pesos en precisión nativa de entrenamiento) |
| Idiomas soportados | No aplica (datos genómicos, no texto) |
| Licencia | MIT |
| Formato de pesos | `.pt` (state_dict de PyTorch guardado desde tensores CPU) y `.ubj` (formato nativo `save_model` de XGBoost) |
| Tamaño del repositorio | 0,2 GB |
| Número de ficheros de pesos | 57 (36 de W3.3 + 21 del control estratificado) |
| Datasets de entrenamiento | `PxALabs/encode-regulatory-elements` (v2.1, emparejado por GC), `PxALabs/irg-cluster-assignments` |
| Ventanas por biosample | 85.180 (células T), 114.480 (K562), 128.845 (GM12878) |
| Librería | PyTorch |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

Los modelos son clasificadores binarios de ventana: ShallowCNN (red convolucional poco profunda), AttnCNN (CNN con atención) y XGBoost entrenado sobre frecuencias de 6-mers (configuración del notebook 11: learning rate 0,1, límite de 1.000 árboles). El código es idéntico bajo ambos esquemas de split y el entrenamiento se limita a un máximo de 20 épocas. No se emplearon modelos de lenguaje preentrenados como backbone.

El diseño experimental compara dos particiones sobre las mismas ventanas. El split cromosómico retiene cromosomas completos. El split por clusters agrupa ventanas por índice Jaccard exacto de conjuntos de 8-mers canónicos (colapsados por hebra) sobre todas las parejas de cada biosample; los clusters son componentes conexas a Jaccard >= tau y se asignan íntegros a un único split (primero los mayores, al split con mayor déficit restante frente a los tamaños del split cromosómico). Se eligió tau = 0,20 por ser el menor valor de la rejilla (0,10; 0,15; 0,20; 0,30; 0,50) con componente mayor <= 10 % de ventanas en los tres biosamples y precisión BLAST >= 0,5. La métrica es el AUROC del ensamblado sobre el conjunto de test completo, con intervalos del 95 % por bootstrap sobre clusters (500 réplicas).

La regla precomprometida de W3.3 devolvió H1: el split cromosómico parecía optimista (diferencia > 0,01 con límite inferior del intervalo > 0 para XGBoost y ShallowCNN en 3 de 3 biosamples). El control de estratificación (notebook 31) iguala tamaño y número de positivos de todos los splits a los del split cromosómico (tasa de positivos 0,500 en los nueve splits) y devolvió H0 por poco margen: XGBoost supera el umbral de >= 0,02 en 2 de 3 biosamples y ShallowCNN en 1 de 3 (ShallowCNN K562 = 0,0193). Las seis diferencias de XGBoost/ShallowCNN siguen siendo positivas con intervalos por encima de cero (+0,016 a +0,028), aproximadamente el 36-54 % de la diferencia no estratificada previa (0,04-0,07). El autor concluye que la mayor parte de la brecha original es un efecto de cambio de población, y que el residuo restante no puede atribuirse a una causa concreta con este diseño.

## Capacidades

- Clasificación binaria de ventanas genómicas de 1.000 pb como elemento regulador o negativo emparejado por GC.
- Evaluación de sensibilidad al diseño de split (cromosómico frente a agrupado por similitud de 8-mers).
- Cuantificación de fuga de datos por homología mediante comparación de AUROC entre esquemas.
- Análisis de calibración por decil de GC y de respuesta a dosis (tablas `calibration_gc_decile.csv`, `dose_response.csv`).
- Validación por bins de Jaccard y curvas de precisión-recall (`validation_by_jaccard_bin.csv`, `validation_precision_recall.csv`).
- Control de estratificación por etiquetas con asignaciones ventana-a-split publicadas en `.csv.gz` y predicciones por ventana en `.parquet`.
- Verificación de integridad mediante `MANIFEST.sha256` (86 entradas).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo generativo.

## Casos de uso

- Auditoría de fuga de datos en pipelines genómicos: comparar el AUROC obtenido con split cromosómico frente al obtenido con split por clusters de 8-mers para detectar si el rendimiento reportado depende de secuencias parálogas o derivadas de repeticiones compartidas entre particiones.
- Reproducción del experimento W3.3: los 36 ficheros de pesos y las tablas `auroc.csv`, `gaps.csv` y `protocol.json` permiten regenerar la comparación completa con el mismo código y la misma regla precomprometida.
- Estudio de cambio de población: el control estratificado (21 pesos adicionales, `control_auroc.csv`, `control_gaps.csv`) permite separar cuánto de la brecha se debe a diferencias en composición y tasa de positivos frente a un residuo no atribuible.
- Línea base para métodos de partición sensibles a similitud de secuencia: los modelos ShallowCNN, AttnCNN y XGBoost 6-mer sirven como referencia al evaluar nuevas estrategias de split (por ejemplo, agrupación por homología BLAST o por familias de repeticiones).
- Análisis de calibración condicionada por GC: la tabla `calibration_gc_decile.csv` permite estudiar si el modelo está peor calibrado en deciles de GC extremos, relevante para datos genómicos sesgados por composición.
- Selección de umbral de similitud en particiones de datos: `cluster_stats.csv` y `background_jaccard_quantiles.csv` documentan la distribución de similitud entre ventanas y respaldan la elección de tau = 0,20 con componente mayor <= 10 %.
- Inspección de predicciones por ventana: los ficheros `control_preds_{tcell,k562,gm12878}_stratified.parquet` permiten análisis de errores a nivel de ventana individual en el split de test estratificado.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card describe cualitativamente los resultados de la regla precomprometida (H1 en W3.3, H0 en el control estratificado) y rangos de diferencias de AUROC (+0,016 a +0,028 en el control; 0,04-0,07 en el experimento sin estratificar), pero los valores de AUROC por biosample y modelo están en las tablas `results/auroc.csv`, `results/gaps.csv` y `results/control_auroc.csv`, cuyo contenido no se incluye en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño total del repositorio es de 0,2 GB para 57 ficheros de pesos, lo que sugiere modelos pequeños, pero no se detalla el tamaño por fichero.
- GPU recomendadas: no disponible. Los pesos se guardan como `state_dict` desde tensores CPU, por lo que la inferencia en CPU es viable; no se documenta requisito de GPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no se confirma en la documentación.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `.pt`) y XGBoost (`save_model`/carga nativa sobre `.ubj`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.
- Espacio en disco: 0,2 GB para el repositorio completo; los ficheros de predicciones y asignaciones están comprimidos (`.csv.gz`, `.parquet`).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparación con otros modelos o repositorios de clasificación de elementos reguladores (por ejemplo, modelos tipo DeepSEA, Basenji o Enformer), ni datos de rendimiento de alternativas que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- Los propios autores declaran que son modelos de investigación para análisis de fuga de datos, no predictores de producción.
- Las CNN están infraentrenadas: máximo 20 épocas y no ajustadas hasta convergencia.
- No deben usarse para uso clínico o diagnóstico, ni para predicción de efectos de variantes.
- No deben usarse como backbone preentrenado: no se emplearon modelos de lenguaje preentrenados y las CNN no están ajustadas.
- No se deben extraer conclusiones sobre actividad reguladora en otros tipos celulares, ensamblados o tamaños de ventana distintos de los tres biosamples y las ventanas de 1.000 pb de GRCh38.
- El resultado H1 del experimento W3.3 no debe leerse como prueba de fuga por homología: los dos conjuntos de test difieren en composición y tasa de positivos, y la medida de similitud (Jaccard de 8-mers) no detectó la mayoría de las parejas alineables.
- El control estratificado devuelve H0 por un margen estrecho (ShallowCNN K562 = 0,0193 frente al umbral de 0,02), y el umbral de 0,02 fue una elección del proyecto, no un estándar externo.
- Persiste un residuo positivo de diferencia (+0,016 a +0,028) cuyo origen no puede separarse con este diseño: los conjuntos de test estratificados siguen difiriendo en mezcla de tamaños de cluster, contenido de GC y contenido de repeticiones.
- La tasa de positivos de los conjuntos de test del cluster split original era de 0,23-0,28 frente a 0,50, lo que impide atribuir la brecha inicial a fuga de datos.
- Licencia MIT: permite uso comercial, pero la idoneidad técnica para producción está descartada por los propios autores.
- No hay información sobre sesgos demográficos o de otro tipo; el ámbito es genómico y limitado a tres líneas celulares.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado pipeline ni idiomas soportados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PxALabs/irg-clustered-resplit-models
- Repositorio de código del proyecto: https://github.com/PxA-Labs/interpretable-regulatory-genomics
- Dataset de ventanas: https://huggingface.co/datasets/PxALabs/encode-regulatory-elements
- Dataset de asignaciones de cluster: https://huggingface.co/datasets/PxALabs/irg-cluster-assignments
- Documentación de resultados del control: `docs/results/cluster_control_w33.md` en el repositorio de código
