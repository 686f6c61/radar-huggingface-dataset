# PxALabs/irg-clustered-resplit-models

## Resumen

El repositorio `PxALabs/irg-clustered-resplit-models` no contiene un modelo fundacional al uso, sino un conjunto de artefactos de investigación del proyecto *Interpretable Regulatory Genomics*. Reúne 36 archivos de pesos (redes convolucionales poco profundas, una CNN con atención y clasificadores XGBoost sobre k-mers de 6) entrenados para clasificar ventanas de 1.000 pb de elementos reguladores de ENCODE SCREEN v4 (GRCh38) frente a negativos emparejados por contenido GC, en tres biopsias: células T, K562 y GM12878.

El propósito del experimento W3.3 es auditar cómo el diseño del particionado de datos afecta al AUROC reportado. El proyecto compara el split canónico por cromosomas completos (entrenamiento chr1-14, X, Y; validación chr15-18; test chr19-22) con un re-particionado por clústeres de similitud Jaccard de 8-mers (tau = 0,20), que agrupa secuencias parálogas o derivadas de repeticiones y asigna clústeres completos a un único split. La hipótesis precomprometida H1 se cumplió literalmente: la brecha de AUROC entre ambos esquemas supera 0,01 con intervalo de confianza al 95 % cuyo límite inferior es positivo en las tres biopsias y para ambos tipos de modelo.

Es relevante ahora porque cuantifica de forma reproducible la fuga de homología en benchmarks de genómica reguladora, un problema metodológico recurrente. No obstante, los propios autores advierten de que el resultado no debe interpretarse como prueba de fuga por homología, ya que los conjuntos de test difieren en composición y tasa de positivos, y la medida de similitud tiene una exhaustividad muy baja (0,17 %). Son modelos de investigación para análisis de fuga, no predictores de producción, y las CNN están infraentrenadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tres familias: ShallowCNN (PyTorch), AttnCNN (PyTorch) y XGBoost sobre frecuencias de 6-mers |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de ventanas de 1.000 pb |
| Tipos de cuantización | no disponible (pesos en precisión de entrenamiento; sin versiones cuantizadas publicadas) |
| Idiomas soportados | no aplica (datos de secuencia genómica, no texto) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch `state_dict` guardado desde tensores CPU) para las CNN; `.ubj` (formato nativo `save_model` de XGBoost) para los modelos de 6-mers |

## Arquitectura y entrenamiento

El repositorio contiene 36 archivos de pesos que cubren 3 biopsias × 2 esquemas de particionado × (ShallowCNN con semillas 0-2, AttnCNN con semilla 0, XGBoost de 6-mers con semillas 0-2). La ShallowCNN y la AttnCNN son redes convolucionales de una dimensión sobre secuencia; el clasificador XGBoost usa frecuencias de 6-mers con la configuración del notebook 11 (tasa de aprendizaje 0,1, límite de 1.000 árboles). El código es idéntico bajo ambos splits, con un máximo de 20 épocas de entrenamiento.

Los datos provienen del dataset `PxALabs/encode-regulatory-elements` (ventanas v2.1 emparejadas por GC): 85.180 ventanas para células T, 114.480 para K562 y 128.845 para GM12878. La similitud se calcula como índice de Jaccard exacto sobre conjuntos de 8-mers canónicos (colapsados por hebra) por ventana, con todos los pares por biopsia; los clústeres son componentes conexas con Jaccard ≥ tau y se asignan íntegros a un split. Se eligió tau = 0,20 por ser el valor más bajo de la rejilla (0,10; 0,15; 0,20; 0,30; 0,50) que cumple que la componente mayor no supere el 10 % de las ventanas en cada biopsia y que la precisión frente a BLAST sea ≥ 0,5. La métrica es el AUROC de ensamble sobre el test completo, con intervalos al 95 % por bootstrap sobre clústeres (500 réplicas, remuestreo independiente de los dos tests). Se documentan dos enmiendas de protocolo (rejilla de tau y herramientas de alineamiento; presupuesto de entrenamiento) escritas antes de obtener resultados completos.

## Capacidades

- Clasificación binaria de ventanas genómicas de 1.000 pb como elemento regulador candidato (cCRE de ENCODE SCREEN v4) frente a negativo emparejado por GC.
- Clasificación específica por biopsia: células T, K562 y GM12878.
- Modelos XGBoost interpretables mediante frecuencias de 6-mers.
- Modelos CNN sobre secuencia cruda (ShallowCNN y AttnCNN con atención).
- Reproducción y auditoría del experimento W3.3 de sensibilidad al split.
- Inspección como líneas base para estudios de fuga de datos y sensibilidad al particionado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No es un backbone preentrenado ni un modelo de propósito general.

## Casos de uso

- Auditoría metodológica de benchmarks genómicos: permite recalcular la brecha de AUROC entre un split por cromosomas y uno por clústeres de similitud, usando los CSV de resultados y el `protocol.json` incluidos para verificar la reproducibilidad del análisis.
- Estudio de fuga de homología en datos de ENCODE: los pesos permiten inspeccionar cómo secuencias parálogas o derivadas de repeticiones inflan las métricas cuando se reparten entre train y test.
- Docencia sobre diseño de particionados: útil para mostrar con datos concretos por qué un hold-out por cromosomas no elimina la similitud de secuencia entre conjuntos.
- Comparación de familias de modelos en genómica reguladora: XGBoost sobre 6-mers frente a CNN sobre secuencia, con semillas múltiples para estimar varianza de entrenamiento.
- Desarrollo de líneas base para nuevos clasificadores de elementos reguladores: sirve como referencia de rendimiento bajo dos protocolos de evaluación distintos.
- Análisis de calibración por deciles de GC: los archivos `calibration_gc_decile.csv` y `test_composition.csv` permiten estudiar cómo el emparejamiento por GC y la tasa de positivos afectan al AUROC reportado.
- Réplica de experimentos de sensibilidad al split en otros tejidos o ensamblados: el código y el esquema de nombres facilitan adaptar el pipeline a nuevos conjuntos.

## Benchmarks y rendimiento

AUROC de ensamble sobre el test completo y brecha (cromosoma menos clúster) con intervalo de confianza al 95 %:

| Biopsia | Modelo | Cromosoma | Clúster | Brecha [IC 95 %] |
|---|---:|---:|---:|---|
| Células T | XGBoost 6-mer | 0,892 | 0,839 | +0,053 [+0,041, +0,066] |
| Células T | ShallowCNN | 0,885 | 0,833 | +0,052 [+0,040, +0,066] |
| K562 | XGBoost 6-mer | 0,872 | 0,818 | +0,054 [+0,039, +0,067] |
| K562 | ShallowCNN | 0,866 | 0,815 | +0,050 [+0,036, +0,066] |
| GM12878 | XGBoost 6-mer | 0,845 | 0,802 | +0,043 [+0,032, +0,054] |
| GM12878 | ShallowCNN | 0,845 | 0,808 | +0,037 [+0,025, +0,049] |

Las brechas del AttnCNN (una semilla) son +0,045, +0,070 y +0,046 para células T, K562 y GM12878 respectivamente. Los límites inferiores de los intervalos de las 9 brechas en `gaps.csv` se sitúan entre +0,025 y +0,055 aproximadamente.

Resultado de las hipótesis precomprometidas:

| Hipótesis | Resultado |
|---|---|
| H1 | Cumplida literalmente (3 de 3 biopsias para ambos modelos; recuento de H0 = 0) |
| H0 | No cumplida |
| H2 | No cumplida: precisión 1,00 (699 pares), exhaustividad 0,17 % frente a referencia respaldada por BLAST |

Composición de los tests (`test_composition.csv`): la tasa de positivos es 0,50 en todos los tests por cromosomas, pero 0,277 / 0,230 / 0,257 (células T / K562 / GM12878) en los tests por clústeres. La fracción de ventanas de test en un clúster no singleton es 0,54-0,59 en el split por cromosomas frente a 0,00-0 en el split por clústeres (dato truncado en la información disponible).

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera con soporte CUDA o incluso CPU; los pesos `.pt` se guardaron desde tensores CPU y los `.ubj` se ejecutan en CPU con XGBoost.
- Cabe en GPU consumer: sí, sin restricciones prácticas dado el tamaño del repositorio.
- Opciones de despliegue: PyTorch para las CNN y la API nativa de XGBoost para los modelos de 6-mers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | AUROC | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| IRG clustered re-split (este repo) | CNN + XGBoost sobre 6-mers | no disponible | ventanas de 1.000 pb | 0,802-0,892 según split y biopsia | MIT | Hugging Face |
| Baseline XGBoost 6-mer del mismo proyecto | XGBoost | no disponible | ventanas de 1.000 pb | incluido en este repo | MIT | Hugging Face |
| Otros modelos de genómica reguladora comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros en la información proporcionada para establecer comparaciones externas fiables.

## Limitaciones y advertencias

- No son predictores de producción: los autores los describen explícitamente como artefactos de investigación para análisis de fuga.
- Las CNN están infraentrenadas (máximo 20 épocas), por lo que su rendimiento no refleja el potencial de la arquitectura.
- El resultado H1 no debe leerse como prueba de fuga por homología: los tests difieren en composición y tasa de positivos, y la medida de similitud tiene una exhaustividad de solo 0,17 % frente a BLAST.
- H2 no se cumplió: la precisión es alta (1,00) pero la exhaustividad es muy baja, de modo que la mayoría de pares alineables no se detectan con el umbral de Jaccard de 8-mers.
- Uso previsto restringido: no apto para uso clínico ni diagnóstico, predicción de efectos de variantes, ni afirmaciones sobre actividad reguladora en otros tipos celulares, ensamblados o tamaños de ventana.
- No debe usarse como backbone preentrenado; no se emplearon modelos de lenguaje preentrenados.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de sobreinterpretar las métricas si se ignoran las diferencias de composición entre tests.
- Licencia MIT: permite uso comercial, pero los autores desaconsejan explícitamente el uso en producción.
- Sesgos potenciales: dependencia de la composición del dataset de ENCODE y del emparejamiento por GC, que puede no representar otras distribuciones genómicas.
- Cobertura limitada a tres biopsias y a GRCh38; no se garantiza generalización a otros tejidos ni ensamblados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PxALabs/irg-clustered-resplit-models
- Proyecto en GitHub: https://github.com/PxA-Labs/interpretable-regulatory-genomics
- Dataset de elementos reguladores: https://huggingface.co/datasets/PxALabs/encode-regulatory-elements
- Dataset de asignaciones de clústeres: https://huggingface.co/datasets/PxALabs/irg-cluster-assignments
