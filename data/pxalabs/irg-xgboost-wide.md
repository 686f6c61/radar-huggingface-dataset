# PxALabs/irg-xgboost-wide

## Resumen

IRG XGBoost baselines (wider search, notebook 11) es un conjunto de quince clasificadores gradient-boosted (XGBoost) desarrollados por PxALabs que predicen si una ventana de 1.000 pares de bases del genoma humano corresponde a un elemento regulador cis candidato (cCRE: PLS, pELS o dELS) de ENCODE para un biosample concreto, frente a fondo genómico emparejado por contenido GC. El modelo no emplea redes neuronales ni modelos de lenguaje: la entrada son frecuencias de 6-meros (4.096 características) calculadas directamente sobre la secuencia de ADN.

Se trata de la continuación de `PxALabs/irg-xgboost-baselines` (notebook 09), con una búsqueda de hiperparámetros más amplia y el límite de árboles elevado de 1.500 a 8.000. Se publican tres biosamples (células T, K562 y GM12878) con cinco semillas cada uno, entrenados sobre el dataset `PxALabs/encode-regulatory-elements` v2.1 (tablas `*_gc_matched`). Su relevancia radica en que sirven como línea base reproducible y verificable (SHA-256 por fichero, reproducción de AUROC a cuatro decimales) para tareas de clasificación de elementos reguladores a partir de secuencia, dentro del proyecto `interpretable-regulatory-genomics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient-boosted decision trees (XGBoost), sin redes neuronales ni modelos de lenguaje |
| Parametros totales | No disponible (modelos de árboles; el número de parámetros no se reporta como tal) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana fija de 1.000 bp por muestra |
| Tipos de cuantizacion | No disponible (ficheros nativos `.ubj` de XGBoost) |
| Idiomas soportados | No aplica (entrada de secuencia de ADN) |
| Licencia | MIT |
| Formato de pesos | XGBoost native binary (`.ubj`); sin pickle |

## Arquitectura y entrenamiento

Cada modelo es un `XGBClassifier` de XGBoost entrenado sobre 4.096 características de frecuencia de 6-meros extraídas de ventanas de 1.000 bp (las ventanas que contienen `N` se descartan). El conjunto de datos es `PxALabs/encode-regulatory-elements` v2.1, tablas `*_gc_matched`, derivado de ENCODE SCREEN v4 cCREs y del genoma de referencia humano GRCh38. La partición es por cromosomas: entrenamiento en chr1-14, X e Y; validación en chr15-18; test en chr19-22, sin que los cromosomas de test se usaran para selección.

La búsqueda de hiperparámetros se hizo en dos fases: fase A, las tres mejores configuraciones del notebook 09 por biosample reejecutadas con hasta 8.000 árboles; fase B, ocho configuraciones aleatorias nuevas (semilla de espacio 777) sobre `max_depth` {6, 8, 10}, `learning_rate` {0.05, 0.08}, `subsample` {0.6, 0.8, 1.0}, `colsample_bytree` {0.1, 0.2, 0.3}, `min_child_weight` {1, 5, 10} y `reg_lambda` {20, 50, 100}, con hasta 4.000 árboles. La parada temprana se hizo sobre AUC de validación con paciencia 100. Los modelos finales usan la mejor configuración de validación por biosample con cinco semillas y hasta 8.000 árboles; la mejor iteración quedó entre 1.780 y 3.096 (ningún modelo alcanzó el tope). Configuración seleccionada: para tcell y k562, `max_depth` 8, `lr` 0.05, `subsample` 0.6, `colsample` 0.1, `min_child_weight` 5, `lambda` 100; para gm12878, `max_depth` 8, `lr` 0.05, `subsample` 1.0, `colsample` 0.3, `min_child_weight` 1, `lambda` 20. El entrenamiento se ejecutó en XGBoost 3.4.1 sobre GPU.

## Capacidades

- Clasificación binaria de ventanas de 1.000 bp como cCRE (PLS, pELS o dELS) de un biosample frente a fondo emparejado por GC.
- Extracción de características mediante la función `kmer_features` (frecuencias de 6-meros, `k=6`), incluida en el repositorio.
- Inferencia con probabilidad calibrada vía `predict_proba`; no hay salida de texto ni razonamiento simbólico.
- Reproducibilidad verificada: los quince ficheros se recargaron y se re-puntuaron con XGBoost 2.1.4 en CPU reproduciendo el AUROC a cuatro decimales.
- No soporta tool calling, agentes, capacidades multilingües, visión ni audio: es un clasificador tabular de un solo paso.

## Casos de uso

- Línea base de referencia en investigación de genómica reguladora: comparar clasificadores neuronales (por ejemplo los CNN del proyecto `PxALabs/irg-cnn-baselines`) contra un modelo de árboles entrenado sobre frecuencias de 6-meros, con métricas reproducibles y semillas múltiples.
- Anotación preliminar de regiones reguladoras candidatas: puntuar ventanas de 1.000 bp de un genoma con `predict_proba` para priorizar regiones antes de validación experimental (ChIP-seq, ATAC-seq, reporter assays).
- Control de atajos de composición: usar la evaluación emparejada por GC y CpG observed/expected para medir cuánto del rendimiento se explica por composición en lugar de motivo, ya que el modelo dispone de esa evaluación de subpoblación.
- Filtrado de candidatos en pipelines de análisis de ENCODE: integrar los `.ubj` en scripts de Python con `xgboost` para descartar ventanas de fondo y reducir el volumen antes de etapas más costosas.
- Estudio de estabilidad de semillas: los cinco modelos por biosample permiten reportar la dispersión (SD) de AUROC y evitar seleccionar semilla sobre datos de test.
- Docencia y prototipado de clasificación de secuencia: ejemplo mínimo y sin dependencias pesadas (solo `xgboost` y la función de características) para ilustrar extracción de k-meros y boosting de árboles en genómica.

## Benchmarks y rendimiento

Evaluación en cromosomas de test (chr19-22), media sobre 5 semillas, con desviación estándar entre paréntesis. "Matched" es un subconjunto emparejado por GC y CpG observed/expected con igual número de positivos y negativos por bin; no es comparable con el AUROC de la tarea completa.

| Biosample | Test AUROC | Matched AUROC | Anterior (nb09) |
|---|---|---|---|
| tcell | 0.8911 (0.0009) | 0.7458 (0.0033) | 0.8894 / 0.7431 |
| k562 | 0.8710 (0.0008) | 0.7724 (0.0019) | 0.8695 / 0.7686 |
| gm12878 | 0.8456 (0.0004) | 0.7575 (0.0006) | 0.8429 / 0.7526 |

Frente a las medias de 5 semillas de los CNN ajustados (`PxALabs/irg-cnn-baselines`), estos modelos superan a ShallowCNN en T cell y K562 (0.005 y 0.004 de AUROC completo) y quedan aproximadamente a la par o ligeramente por detrás en GM12878 (ShallowCNN +0.001 completo, +0.007 emparejado).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0.3 GB en total para los 15 ficheros, por lo que la inferencia es viable en CPU.
- GPU recomendadas: no se especifican; el entrenamiento se ejecutó en GPU con XGBoost 3.4.1 y la verificación se hizo en CPU con XGBoost 2.1.4.
- Cabe en cualquier GPU de consumo (y en CPU) dado el tamaño reducido de los modelos de árboles.
- Opciones de despliegue: biblioteca `xgboost` (Python) cargando ficheros `.ubj`; no aplican vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Test AUROC (tcell / k562 / gm12878) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IRG XGBoost wide (este) | XGBoost sobre 6-meros | 4.096 frecuencias de 6-meros | 0.8911 / 0.8710 / 0.8456 | MIT | Hugging Face `PxALabs/irg-xgboost-wide` |
| IRG XGBoost baselines (nb09) | XGBoost sobre 6-meros | 4.096 frecuencias de 6-meros | 0.8894 / 0.8695 / 0.8429 | MIT (proyecto) | Hugging Face `PxALabs/irg-xgboost-baselines` |
| IRG CNN baselines (ShallowCNN) | CNN sobre secuencia | Secuencia de 1.000 bp | Aprox. 0.886 / 0.867 / 0.8466 (inferido de las diferencias reportadas) | MIT (proyecto) | Hugging Face `PxALabs/irg-cnn-baselines` |

## Limitaciones y advertencias

- Modelos de línea base para clasificación de cCRE a partir de secuencia; no aptos para uso clínico ni para predicción de efecto de variantes.
- Cada modelo es específico del biosample con el que se entrenó; el uso cruzado entre biosamples no está cubierto.
- Los negativos son ventanas genómicas emparejadas por GC fuera de los cCREs del biosample, no elementos no reguladores validados.
- La búsqueda está truncada (3 + 8 configuraciones por biosample, una semilla) y las configuraciones seleccionadas quedan cerca del borde del espacio de búsqueda; es plausible una mejora adicional de aproximadamente 0.001. Solo se ajustó `k=6`.
- Los atajos de composición (GC, CpG) solo se controlan en la evaluación emparejada; el contenido repetitivo no se controla en entrenamiento.
- Nota de datos: las tablas anteriores del proyecto nombradas `k562_*` correspondían a elementos de células T; estos modelos usan las tablas corregidas v2.1.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de falsos positivos en la clasificación.
- Licencia MIT para pesos y código; al derivar de ENCODE SCREEN v4 y GRCh38, debe acreditarse también a ENCODE.

## Enlaces

- Hugging Face: https://huggingface.co/PxALabs/irg-xgboost-wide
- Repositorio del proyecto: https://github.com/PxA-Labs/interpretable-regulatory-genomics
- Dataset de entrenamiento: https://huggingface.co/datasets/PxALabs/encode-regulatory-elements
- Modelo predecesor: https://huggingface.co/PxALabs/irg-xgboost-baselines
- CNN de comparación: https://huggingface.co/PxALabs/irg-cnn-baselines
- Análisis y caveats: `docs/results/xgb_wide.md` en el repositorio de GitHub
- Kernel de origen: `purvanshj009/irg-11-xgb-wide` (Kaggle)
