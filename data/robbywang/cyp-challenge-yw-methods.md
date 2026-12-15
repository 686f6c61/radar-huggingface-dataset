# robbywang/cyp-challenge-yw-methods

## Resumen

`robbywang/cyp-challenge-yw-methods` es un artefacto publicado en Hugging Face que documenta la submission final del alias anónimo **yw** al reto OpenADMET de predicción de inhibición directa de enzimas CYP (citocromo P450). No contiene un modelo de lenguaje ni pesos de red neuronal en el sentido habitual: es un informe metodológico que describe cómo se construyó un fichero de predicciones combinando columnas de ejecuciones previas, una por enzima (CYP1A2, CYP2C9, CYP2D6 y CYP3A4).

El objeto del reto es predecir intervalos de confianza de inhibición directa para moléculas candidatas, evaluados mediante MA-ST-RAE (media del ST-RAE por enzima). La submission obtuvo un MA-ST-RAE observado de 0.7404 en el leaderboard público en vivo. El autor declara explícitamente que no se publica código y que no se usaron datos propietarios ni datos de ensayos externos.

La relevancia actual es acotada: se trata de un registro reproducible de una estrategia de ensemble y selección por enzima en un benchmark de química computacional, útil para investigadores que quieran entender qué combinaciones de modelos (LightGBM, Chemprop, descriptores RDKit) funcionaron en cada diana, pero no es un modelo desplegable ni reutilizable como librería.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal única: ensemble por enzima de modelos tabulares LightGBM y grafos Chemprop 2.3.1 (BondMessagePassing depth-3, 256-dim) más descriptores RDKit |
| Parametros totales | No disponible (no se publican pesos ni recuento de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de regresión molecular, no secuencial) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No aplica |
| Licencia | No disponible |
| Formato de pesos | No disponible (solo se publica un fichero de predicciones con SHA-256 `80695a19012518a3fbfd5ec3086dd112701b307b27abacba41b9472ced05ed0f`) |

## Arquitectura y entrenamiento

La submission no reentrena ni reajusta conjuntamente: combina, por enzima, columnas de predicción de ejecuciones anteriores. Cada columna se eligió comparando el ST-RAE del leaderboard público en vivo de submissions previas que la contenían, por lo que la selección está ajustada a ese subconjunto ciego parcial.

Las tres ejecuciones fuente son:

- **CYP1A2** (`20261031T032022-cyp1a2-nested-support-conditioned-family-gate`, revisión `c232bdc94f87c336f3253b2e51c52bae87474d32`): modelo con puerta de soporte fija de ocho columnas, LP determinista de error de intervalo con penalización L1 de 0.01 sobre beta y pesos de entrenamiento restringidos a [0,1]. Features: intercepto, `m_z`, `d_z`, `abs_d_z`, `similarity_z`, `scaffold`, `m_z*d_z` y `similarity_z*d_z`. Validación con cinco folds canónicos aleatorios y por scaffold, holdout tipo test y cinco folds por clúster Butina archivado; 85 ajustes internos y 17 reajustes auditados.
- **CYP2C9 y CYP3A4** (`20261029T175417-cyp1a2-cyp3a4-fixed-descriptor-graph-ensemble`, revisión `911812692f61783085b34085e0fb498683c28dcc`): media fija `(L + GJ)/2` para CYP1A2 y CYP3A4, con `GJ` como ensemble de grafo de tres semillas en época 100. Chemprop 2.3.1 con `BondMessagePassing` depth-3 de 256 dimensiones, pooling mitad media y mitad máximo por componente, concatenación `X_d` a una `RegressionFFN` de dos capas y ocho salidas (hidden 256, dropout 0.1, sin batch normalization). Doce descriptores RDKit: `MolWt`, `MolLogP`, `TPSA`, `MolMR`, `NumHDonors`, `NumHAcceptors`, `NumRotatableBonds`, `RingCount`, `NumAromaticRings`, `FractionCSP3`, `HeavyAtomCount`, `NumHeteroatoms`. Componente histórico LightGBM con Morgan quiral en conteos, descriptores RDKit y respuestas de screening TDI anidadas.
- **CYP2D6** (`20261017T004159-cyp2d6-assay-tagged-nonhit-calibration`, revisión `06e1089342f4ec8297830b103935684e73668812`): LightGBM de intervalo con corrección de probabilidad de no-hit etiquetada por ensayo CYP2D6. Features: Morgan radio 2 en conteos con quiralidad, descriptores RDKit, clasificador de no-hit de screening CYP2D6 y modelos L1 separados de respuesta hit/no-hit.

Los datos provienen de los intervalos de inhibición directa del reto, tareas de screening a concentración única bajo condición TDI y archivos L, C y J completados con hash fijado. No se añadieron datos de ensayo nuevos.

## Capacidades

- Predicción de intervalos de confianza de inhibición directa para cuatro isoenzimas CYP: CYP1A2, CYP2C9, CYP2D6 y CYP3A4.
- Modelado de regresión molecular con descriptores fisicoquímicos RDKit y huellas Morgan quirales.
- Representación de grafos moleculares mediante Chemprop (`BondMessagePassing` con pooling dual media/máximo).
- Integración de señales de screening a concentración única bajo condición TDI como supervisión auxiliar.
- Calibración específica por enzima mediante clasificador de no-hit y modelos L1 separados.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- **Priorización de candidatos en descubrimiento temprano**: usar las predicciones por enzima como filtro preliminar para descartar moléculas con alta probabilidad de inhibición de CYP3A4 o CYP2D6 antes de ensayos in vitro, aprovechando que el ensemble combina descriptores y grafos.
- **Análisis de riesgo de interacciones farmacológicas**: las predicciones de CYP2D6 y CYP3A4 son las más relevantes clínicamente por su papel en el metabolismo de fármacos; el modelo permite estimar intervalos de inhibición para priorizar estudios de DDI.
- **Reproducción metodológica de ensembles por diana**: investigadores pueden replicar la estrategia de selección por enzima basada en ST-RAE del leaderboard para entender cómo se comportan modelos tabulares frente a modelos de grafo en cada CYP.
- **Auditoría de pipelines de validación**: el informe documenta validaciones con folds aleatorios, por scaffold y por clúster Butina, útil como referencia de buenas prácticas de validación en química computacional.
- **Comparación de familias de modelos**: sirve para evaluar empíricamente LightGBM con Morgan y descriptores frente a Chemprop en tareas de inhibición enzimática, ya que cada enzima usa una fuente distinta.
- **Construcción de benchmarks internos**: el fichero de predicciones con SHA-256 verificable puede usarse como referencia reproducible para comparar nuevas aproximaciones en el mismo conjunto ciego.

## Benchmarks y rendimiento

Resultados publicados en el leaderboard público en vivo (MA-ST-RAE global observado: 0.7404):

| Enzima | Ejecución fuente | ST-RAE en vivo |
|---|---|---:|
| CYP1A2 | `20261031T032022-cyp1a2-nested-support-conditioned-family-gate` | 0.772 |
| CYP2C9 | `20261029T175417-cyp1a2-cyp3a4-fixed-descriptor-graph-ensemble` | 0.5217 |
| CYP2D6 | `20261017T004159-cyp2d6-assay-tagged-nonhit-calibration` | 1.172 |
| CYP3A4 | `20261029T175417-cyp1a2-cyp3a4-fixed-descriptor-graph-ensemble` | 0.4958 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de artefacto.

## Requisitos de hardware

- No aplica VRAM de inferencia: no se publican pesos del modelo, solo un fichero de predicciones.
- No se especifican GPU recomendadas ni requisitos de cómputo para reproducir el pipeline.
- No cabe en GPU de consumo en el sentido de despliegue, porque no hay modelo desplegable.
- Opciones de despliegue: no disponibles; el autor declara que no se publica código.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (predicción de inhibición CYP en el reto OpenADMET) con datos públicos de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- **Sesgo de selección hacia el leaderboard público**: la elección de columna por enzima se hizo comparando el ST-RAE del leaderboard en vivo, que cubre solo parte de la serie ciega; el rendimiento en el conjunto ciego completo puede diferir.
- **Sin código publicado**: el autor declara explícitamente que no se publica código, lo que impide reproducir el pipeline de extremo a extremo.
- **Sin pesos ni modelo desplegable**: el artefacto es un informe y un fichero de predicciones, no un modelo reutilizable para nuevas moléculas.
- **Licencia no disponible**: no se especifica licencia, por lo que el uso comercial o la redistribución no están claramente permitidos.
- **Riesgo de sobreajuste al subconjunto público**: la selección por enzima está ajustada al subconjunto ciego parcial del leaderboard, lo que puede inflar el rendimiento observado.
- **CYP2D6 con ST-RAE más alto (1.172)**: es la enzima con peor rendimiento relativo del ensemble, lo que sugiere mayor dificultad o menor calidad de las predicciones para esa diana.
- **Dependencia de datos de screening TDI**: parte de la supervisión auxiliar proviene de ensayos a concentración única bajo condición TDI, con posibles diferencias de distribución respecto a los ensayos de inhibición directa.
- **Validación de CYP2D6 limitada**: el propio informe señala que las mediciones directas de CYP2D6 se seleccionan a partir de hits de screening, lo que limita lo que la validación por folds aleatorios puede establecer.

## Enlaces

- Hugging Face: https://huggingface.co/robbywang/cyp-challenge-yw-methods
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
