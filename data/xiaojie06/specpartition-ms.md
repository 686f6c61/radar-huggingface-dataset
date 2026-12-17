# xiaojie06/SpecPartition-MS

## Resumen

SpecPartition-MS es un repositorio de investigación publicado por el usuario xiaojie06 en Hugging Face que agrupa checkpoints, código de entrenamiento y resultados de evaluación de un sistema de recuperación molecular (re-ranking) a partir de espectros de masas. No es un modelo de lenguaje generativo, sino un conjunto de modelos de re-ranking especializados en quimioinformática: dado un espectro de masas y un conjunto de candidatos estructurales o de fórmula, el modelo puntúa y ordena dichos candidatos para identificar la molécula correcta. El repositorio incluye seis checkpoints completos (R4-D 9k y R5 A–E 12k) con parámetros, estado del optimizador y estado de entrenamiento, además de 74.470 resultados de espectro×vista de la última ronda de evaluación.

La relevancia actual del proyecto radica en que aborda una tarea central en metabolómica y análisis químico: la identificación estructural a partir de espectros de masas. Los resultados reportados en MSG Test (17.556 espectros) muestran Top1 en torno al 41,9 % en la vista Mass y del 25,4 % en la vista Formula, con MCES@1 de ~10,2 y ~8,9 respectivamente. En el conjunto CASMI2022 con un pool fijo de 1.765.420 candidatos, el Top1 se sitúa entre el 11,2 % y el 11,6 %. La arquitectura concreta del modelo (transformer, GNN u otra) no se detalla en la información disponible.

El repositorio ocupa 23,2 GB y se distribuye sin una licencia explícita declarada, con advertencias claras del autor sobre la imposibilidad de reproducir el entrenamiento completo sin los datos y cachés de candidatos, que no se han subido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de re-ranking para espectrometría de masas; definiciones en `code/snapshot/root/code/`) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | en, zh |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch (`.pt`) con parámetros, optimizador y estado de entrenamiento |
| Tamaño del repositorio | 23,2 GB |
| Tarea | Recuperación molecular / re-ranking de candidatos a partir de espectros de masas |
| Checkpoints incluidos | R4-D (9.000 updates) y R5-A, B, C, D, E (12.000 updates) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo más allá de las referencias a ficheros de definición (`model4.py`, `model5.py`, `forward5.py`, `objectives5.py`, `teacher5.py`, `batch5.py`). Por los nombres de estos módulos se deduce que el sistema emplea un modelo de puntuación con componentes de evidencia de fragmentos (`forward5.py`), funciones de pérdida específicas (`objectives5.py`, incluyendo una variante de "protección de ranking correcto" en R5-E), muestreo de negativos duros (`teacher5.py`) y una ruta de datos de candidatos (`batch5.py`). No se especifica si se trata de un transformer, una red de grafos moleculares o una combinación.

El entrenamiento se organiza en rondas incrementales: R4-D parte de 9.000 updates y las cinco variantes R5 (A–E) continúan desde R4-D hasta 12.000 updates. Cada variante explora una hipótesis distinta: A es continuación directa, B aplica remuestreo de negativos duros, C añade una puntuación residual por picos de fragmento exclusivos, D amplía el pool de candidatos de entrenamiento y E introduce una pérdida de preservación de orden para no degradar rankings ya correctos. El autor indica que las cinco variantes mejoran ligeramente respecto al modelo padre, pero que ninguna satisface simultáneamente el criterio principal pre-registrado y las condiciones de protección, por lo que no se puede afirmar superioridad demostrada frente al control A con el mismo presupuesto. El entrenamiento usa una única semilla y el conjunto Test no se emplea para seleccionar el punto final. No se indica el número de tokens ni la composición del dataset, y los datos de entrenamiento, validación y test no se han subido al repositorio.

## Capacidades

- Re-ranking de candidatos estructurales y de fórmula a partir de espectros de masas, en dos vistas diferenciadas (Mass y Formula).
- Puntuación de conjuntos de candidatos de gran tamaño: hasta 1.765.420 posiciones de candidato en el protocolo CASMI2022.
- Evaluación con métricas de recuperación (Top1, Top3, Top5, Top10, Top20, Top50, Top100, Top200) y de similitud estructural (MCES@1).
- Capacidad de estratificación por polaridad, tipo de aducto y tamaño de pool de candidatos.
- Soporte multilingüe únicamente a nivel de documentación (inglés y chino); no es una capacidad de generación de texto.
- No es un modelo de lenguaje: no genera texto, no hace tool calling, no soporta agentes ni razonamiento multi-paso en el sentido de un LLM.
- No dispone de modo de visión, audio ni "thinking mode".

## Casos de uso

- Identificación de metabolitos en metabolómica no dirigida: el modelo ordena los candidatos devueltos por un motor de búsqueda de fórmulas o estructuras y prioriza la molécula más probable, reduciendo el trabajo manual de revisión de cientos o miles de candidatos por espectro.
- Análisis de espectros en CASMI o conjuntos similares de gran pool: con 1,7 millones de candidatos y Top100 en torno al 75 %, el modelo sirve como etapa de re-ranking dentro de un pipeline de dos fases (generación de candidatos + re-ranking).
- Validación de pipelines de quimioinformática: los resultados JSON y los manifiestos SHA-256 permiten auditar y reproducir métricas de recuperación en entornos de investigación.
- Estudio de ablaciones metodológicas: las cinco variantes R5 permiten comparar estrategias de entrenamiento (negativos duros, evidencia de fragmentos, ampliación de pool, preservación de orden) sobre el mismo modelo padre.
- Integración en flujos de anotación de espectros de biblioteca: el re-ranking puede aplicarse a espectros experimentales antes de la confirmación con estándares auténticos, priorizando candidatos para verificación experimental.
- Investigación en espectrometría de masas con protocolos controlados: el repositorio documenta protocolos de evaluación (MSG v1.5 Mass/Formula, CASMI2022 sin truncar) y permite comparar contra baselines publicados (FLARE, MIST, ICEBERG, GLACIER) siempre que se respeten las condiciones de cada protocolo.

## Benchmarks y rendimiento

Resultados en MSG Test (17.556 espectros), Top-K en porcentaje:

| Rama | Mass Top1 / Top5 / Top20 | Formula Top1 / Top5 / Top20 | MCES@1 Mass / Formula ↓ |
|---|---|---|---|
| A: continuación directa | 41,93 / 69,37 / 86,65 | 25,43 / 50,30 / 73,34 | 10,211 / 8,916 |
| B: remuestreo de negativos duros | 41,93 / 69,33 / 86,60 | 25,39 / 50,26 / 73,36 | 10,214 / 8,922 |
| C: residual de picos de fragmento exclusivos | 41,95 / 69,37 / 86,65 | 25,42 / 50,30 / 73,36 | 10,213 / 8,904 |
| D: ampliación del pool de entrenamiento | 41,90 / 69,44 / 86,67 | 25,39 / 50,27 / 73,31 | 10,218 / 8,923 |
| E: preservación de orden unilateral | 41,88 / 69,40 / 86,64 | 25,27 / 50,21 / 73,30 | 10,220 / 8,943 |

El MCES@1 de Formula se calcula sobre 17.555 de 17.556 predicciones válidas (no se rellena con cero).

Resultados en CASMI2022 con pool fijo de 1.765.420 candidatos (500 espectros, 467/500 contienen la verdad en el pool original):

| Rama | Top1 / Top5 / Top20 (%) | Top100 (%) | MCES@1 ↓ |
|---|---|---|---|
| A | 11,40 / 31,20 / 54,20 | 75,00 | 10,765 |
| B | 11,20 / 31,60 / 54,00 | 75,20 | 10,754 |
| C | 11,60 / 31,80 / 54,20 | 75,80 | 10,814 |
| D | 11,60 / 31,40 / 53,80 | 75,40 | 10,741 |
| E | 11,20 / 31,40 / 53,80 | 75,20 | 10,761 |

El MCES@1 de CASMI se calcula sobre 498 de 500 muestras válidas. Las cinco ramas obtienen un Top1 / Top10 de fórmula del 82,40 % / 93,60 % dentro del pool (re-ranking de fórmulas devueltas por SIRIUS, no generación abierta de fórmulas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño de los checkpoints individuales no se detalla, aunque el repositorio completo ocupa 23,2 GB y los checkpoints incluyen estado del optimizador, por lo que el peso de inferencia será sustancialmente menor que el fichero de checkpoint.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se indica si el modelo cabe en tarjetas como RTX 4090.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI; el repositorio incluye código de inferencia y definiciones de modelo en `code/snapshot/root/code/`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

El autor compara sus resultados con reportes de la literatura (FLARE, MIST, ICEBERG, GLACIER) y con el baseline oficial v1.5, pero advierte que esos valores son reportes archivados, no re-ejecuciones bajo el mismo protocolo, y que existen diferencias en fórmulas madre conocidas, aumentación con espectros sintéticos, completado de energía de colisión y aislamiento de entrenamiento.

| Sistema | Tipo | Contexto / pool | Licencia | Disponibilidad |
|---|---|---|---|---|
| SpecPartition-MS (R5) | Re-ranking de candidatos | MSG v1.5 y CASMI2022 (1,7 M candidatos) | No disponible | Público en Hugging Face |
| FLARE | Reporte de literatura | No comparable directamente | No disponible | No disponible |
| MIST | Reporte de literatura | No comparable directamente | No disponible | No disponible |
| ICEBERG | Reporte de literatura | No comparable directamente | No disponible | No disponible |
| GLACIER | Reporte de literatura | No comparable directamente | No disponible | No disponible |

No se dispone de una comparativa numérica homogénea con estos sistemas en la información proporcionada; el propio autor señala que no deben mezclarse protocolos (CSI, pool real de fórmulas, pool controlado de 256 candidatos).

## Limitaciones y advertencias

- Licencia no declarada: el repositorio es público, pero no se concede automáticamente licencia sobre las bibliotecas de espectros originales, código de terceros ni artículos; el uso comercial queda sin definir.
- No es reproducible de extremo a extremo: no se han subido datos de entrenamiento, validación, test, cachés de candidatos ni salidas por candidato; el propio autor indica que no es un paquete autónomo para reentrenar o re-ejecutar la evaluación completa.
- Riesgo de sobreajuste al conjunto de test: el autor reconoce que durante el desarrollo se ha inspeccionado repetidamente Test y CASMI, por lo que no puede afirmar incondicionalmente que esos conjuntos nunca se hayan observado.
- Resultados modestos en pool grande: en CASMI2022 con 1,7 millones de candidatos el Top1 se queda en el 11,2–11,6 %, lo que limita su uso como identificador autónomo y lo hace dependiente de una etapa previa de generación de candidatos.
- Sin superioridad demostrada entre variantes: ninguna rama R5 satisface el criterio principal pre-registrado y las condiciones de protección; las diferencias entre A–E son pequeñas y con una sola semilla de entrenamiento.
- Idiomas: la documentación está en inglés y chino; no hay capacidades lingüísticas adicionales.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de asignar alta puntuación a candidatos incorrectos cuando el pool no contiene la molécula verdadera (por ejemplo, 467/500 en CASMI original).
- Los resultados de 15k no están incluidos; las cifras publicadas corresponden a 12k y no deben extrapolarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xiaojie06/SpecPartition-MS
- Guía de versión histórica: `releases/history-20261129/README.md` (relativo al repositorio)
- Guía de versión deep19: `releases/deep19-20261129/README.md`
- Ronda r12 same-pool 500: `releases/r12-same-pool-500-20261127/README.md`
- Resumen de la ronda r12: `releases/r12-same-pool-500-20261127/SUMMARY.md`
- Informe completo R5 12k: `results/r5_12000/FINAL_REPORT.md`
- Métricas R5 12k: `results/r5_12000/FINAL_VERIFIED.json`
- Protocolos de evaluación: `EVALUATION_PROTOCOLS.md`
- Manifiesto de resultados: `MANIFEST.json`
- Manifiesto de modelos: `models/MANIFEST.json`
- Manifiesto de código: `code/MANIFEST.json`
- Límites de uso del código: `code/README.md`
- Comparativa completa hasta R3: `results/overview_through_r3/COMPARISON.md`
- Auditoría de fuentes oficiales v1.5: `baselines/official_v15_source_audit.json`
- Baselines públicos: `baselines/best_vs_official_baselines.json`
- Figuras: `figures/r4_manuscript/model.png`, `figures/r4_manuscript/paired-effects.png`, `figures/c03_c08/training_loss.png`, `figures/c03_c08/loss_components.png`
