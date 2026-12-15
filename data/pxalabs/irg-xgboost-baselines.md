# PxALabs/irg-xgboost-baselines

## Resumen

Irg-xgboost-baselines es un conjunto de quince clasificadores gradient-boosted (tres biosamples × cinco semillas) publicados por PxALabs que predicen si una ventana genómica de 1.000 pb es un elemento regulador cis candidato (cCRE: PLS, pELS o dELS) de ENCODE para un biosample concreto (células T, K562 o GM12878), frente a un fondo genómico emparejado por contenido GC. Cada modelo se entrena a partir de frecuencias de 6-meros (4.096 características) sobre el dataset PxALabs/encode-regulatory-elements v2.1.

Forman parte del proyecto github.com/PxA-Labs/interpretable-regulatory-genomics y su función es servir de línea base de referencia ajustada frente a la que deben compararse las CNN y cualquier modelo posterior. No interviene ningún modelo preentrenado ni modelo de lenguaje: son modelos tabulares XGBoost puros, con un tamaño de repositorio de 0,1 GB.

Su relevancia es metodológica: ofrecen una línea base reproducible, con particiones cromosómicas estrictas (entrenamiento chr1-14, X, Y; validación chr15-18; test chr19-22), búsqueda de hiperparámetros documentada y métricas con desviación estándar entre semillas, lo que permite auditar si modelos más complejos aportan ganancias reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de árboles (XGBoost), clasificación tabular binaria |
| Parametros totales | No disponible (número de árboles y profundidad variables por modelo; hasta 1.500 árboles, profundidad 6-8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de 4.096 características de frecuencia de 6-meros sobre ventanas de 1.000 pb) |
| Tipos de cuantizacion | No aplica (formato binario nativo de XGBoost, `.ubj`) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; entrada de secuencia de ADN) |
| Licencia | MIT |
| Formato de pesos | Binario nativo de XGBoost (`.ubj`), sin pickle |

## Arquitectura y entrenamiento

Cada modelo es un `XGBClassifier` de XGBoost entrenado sobre características tabulares derivadas de la secuencia: frecuencias de 6-meros (4.096 dimensiones) calculadas por `xgb_features.py`, descartando ventanas que contienen nucleótidos N. Se entrenaron quince modelos (tres biosamples × cinco semillas) sobre las tablas `*_gc_matched` del dataset PxALabs/encode-regulatory-elements v2.1, con partición por cromosomas: entrenamiento chr1-14, X, Y; validación chr15-18; test chr19-22. Los cromosomas de test nunca se usaron para selección.

La búsqueda de hiperparámetros fue un random search sobre 24 configuraciones en los cromosomas de validación (semilla 0, early stopping sobre AUC de validación, hasta 1.500 árboles, paciencia 50). Espacio explorado: `max_depth` {4, 6, 8}, `learning_rate` {0.05, 0.1}, `subsample` {0.6, 0.8, 1.0}, `colsample_bytree` {0.3, 0.5, 0.8}, `min_child_weight` {1, 5, 10}, `reg_lambda` {1, 5, 20}. Configuraciones seleccionadas: tcell (depth 6, lr 0.05, subsample 0.6, colsample 0.3, min_child_weight 10, lambda 1); k562 (depth 6, lr 0.05, subsample 1.0, colsample 0.3, min_child_weight 5, lambda 20); gm12878 (depth 8, lr 0.05, subsample 1.0, colsample 0.3, min_child_weight 1, lambda 20). El entrenamiento se ejecutó en GPU mediante el kernel de Kaggle `purvanshj009/irg-09-xgb-tuned` v2 (git `ff83f8f`).

## Capacidades

- Clasificación binaria tabular de ventanas genómicas de 1.000 pb como cCRE (PLS, pELS o dELS) o fondo genómico emparejado por GC, para un biosample específico (tcell, k562, gm12878).
- Extracción de características de secuencia mediante frecuencias de 6-meros (4.096 características) con la función `kmer_features` incluida en el repositorio.
- Inferencia de probabilidad calibrada de pertenencia a cCRE (`predict_proba`), con evaluación recomendada sobre las cinco semillas reportando la dispersión.
- Reproducibilidad verificada: manifiesto con SHA-256, tamaño, hiperparámetros seleccionados, mejor iteración y AUROC de validación y test por archivo.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Línea base de referencia en investigación de genómica reguladora: comparar cualquier modelo de secuencia (CNN, transformers de ADN) contra estos XGBoost ajustados para determinar si la ganancia de un modelo más complejo es real y no artefacto de partición o ajuste.
- Clasificación rápida de ventanas candidatas en genomas completos: al operar sobre 4.096 características tabulares, la inferencia es muy económica en CPU y permite puntuar millones de ventanas de 1.000 pb sin GPU.
- Control de atajos de composición: la evaluación "matched" (emparejada por GC y CpG observed/expected, con igual número de positivos y negativos por bin) sirve para detectar si un clasificador se apoya en sesgos de composición en lugar de la señal reguladora.
- Auditoría metodológica de pipelines: las particiones cromosómicas fijas y el manifiesto con hashes permiten reproducir exactamente las métricas y verificar que no hay fuga de datos entre entrenamiento y test.
- Selección de características de secuencia: comparar el rendimiento con k=6 frente a otros valores de k o representaciones alternativas para decidir qué codificación usar en modelos posteriores.
- Docencia y formación en bioinformática: ejemplo completo y reproducible de un flujo de clasificación supervisada con búsqueda de hiperparámetros, early stopping y evaluación multi-semilla sobre datos ENCODE reales.
- Filtrado preliminar en pipelines de anotación: usar la probabilidad del modelo como primera etapa de descarte antes de aplicar modelos más costosos o validación experimental.

## Benchmarks y rendimiento

Evaluación en cromosomas de test (chr19-22), media sobre 5 semillas con desviación estándar entre paréntesis. "Matched" se refiere a un subconjunto de test emparejado por GC y CpG observed/expected, con igual número de positivos y negativos por bin; no es comparable con el AUROC de la tarea completa.

| Biosample | Test AUROC | Matched AUROC | Default sin ajustar (mismo código) |
|:--|--:|--:|--:|
| tcell | 0,8894 (0,0003) | 0,7431 (0,0012) | 0,8845 / 0,7347 |
| k562 | 0,8695 (0,0004) | 0,7686 (0,0011) | 0,8636 / 0,7614 |
| gm12878 | 0,8429 (0,0008) | 0,7526 (0,0011) | 0,8350 / 0,7452 |

Frente a las CNN ajustadas de PxALabs/irg-cnn-baselines, estos modelos están a la par en T cell y K562 y ligeramente por detrás en GM12878 (ShallowCNN +0,004 en la tarea completa y +0,012 en matched). El análisis completo y las advertencias están en `docs/results/xgb_tuned.md` del repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; la inferencia de XGBoost sobre 4.096 características tabulares se ejecuta en CPU con huella de memoria del orden de megabytes por modelo.
- GPU recomendadas: no se requiere GPU para inferencia. El entrenamiento se realizó en GPU (XGBoost con soporte GPU), pero no se especifica el modelo de GPU utilizado.
- Cabe en cualquier GPU consumer y en CPU convencional; el repositorio completo ocupa 0,1 GB.
- Opciones de despliegue: biblioteca `xgboost` (carga de `.ubj` con `XGBClassifier.load_model`), integrable en Python, contenedores o pipelines de datos; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Test AUROC (tcell / k562 / gm12878) | Licencia | Disponibilidad |
|:--|:--|:--|:--|:--|:--|
| Irg-xgboost-baselines (este) | XGBoost tabular | Frecuencias de 6-meros (4.096) | 0,8894 / 0,8695 / 0,8429 | MIT | Hugging Face |
| Irg-cnn-baselines (PxALabs) | CNN de secuencia | Secuencia de ADN | A la par en tcell y k562; +0,004 en gm12878 (ShallowCNN) | No disponible | Hugging Face |
| XGBoost sin ajustar (mismo código) | XGBoost tabular | Frecuencias de 6-meros | 0,8845 / 0,8636 / 0,8350 | MIT | No guardado |

## Limitaciones y advertencias

- Son líneas base de referencia para clasificación de cCRE basada en secuencia; no están destinadas a uso clínico ni a predicción de efectos de variantes.
- Cada modelo es específico del biosample con el que se entrenó; el uso cruzado entre biosamples no está cubierto.
- Los negativos son ventanas genómicas emparejadas por GC fuera de los cCRE del biosample, no elementos no reguladores validados experimentalmente.
- La búsqueda de hiperparámetros se truncó: las configuraciones seleccionadas quedan en el borde del espacio explorado (learning rate y colsample más bajos probados; lambda más alto en dos biosamples) y la mejor iteración fue 1.369-1.499 del límite de 1.500 árboles, por lo que los modelos probablemente siguen ligeramente subajustados.
- Solo se ajustó k=6; la búsqueda de 24 configuraciones usó una única semilla y las diferencias de validación entre configuraciones fueron pequeñas (aproximadamente 0,005-0,007).
- Los atajos de composición (GC, CpG) solo se controlan en la evaluación matched; el contenido repetitivo no se controla en entrenamiento.
- Los modelos de comparación sin ajustar no se guardaron.
- Nota de datos: las tablas anteriores del proyecto llamadas `k562_*` eran en realidad elementos de células T; estos modelos usan las tablas corregidas v2.1.
- Riesgo de alucinación: no aplica (no es un modelo generativo); el riesgo relevante es la extrapolación a distribuciones genómicas o biosamples no representados en entrenamiento.
- Licencia MIT para pesos y código; al derivar de ENCODE SCREEN v4 y del genoma humano de referencia GRCh38, debe acreditarse también a ENCODE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PxALabs/irg-xgboost-baselines
- Dataset de entrenamiento: https://huggingface.co/datasets/PxALabs/encode-regulatory-elements
- Repositorio del proyecto: https://github.com/PxA-Labs/interpretable-regulatory-genomics
- Modelos CNN de comparación: https://huggingface.co/PxALabs/irg-cnn-baselines
- Kernel de entrenamiento: https://www.kaggle.com/code/purvanshj009/irg-09-xgb-tuned
- Análisis y advertencias: `docs/results/xgb_tuned.md` en el repositorio de GitHub
