# plantcad/genecad_revision_models

## Resumen

GeneCAD revision models es una colección de checkpoints de los modelos de estructura génica GeneCAD, publicados por el equipo plantcad para reproducir los resultados del manuscrito revisado de GeneCAD (Bioinformatics, BIOINF-2026-2172). No se trata de un modelo único, sino de un conjunto de pesos entrenados bajo distintas condiciones de supervisión (U, B, M y R) con tres semillas cada una, más dos modelos de ablación. El objetivo es la anotación automática de genes en genomas de plantas: dado un fragmento de ADN, el modelo predice la estructura de los genes (exones, intrones y marco de lectura).

Técnicamente, el modelo parte del backbone PlantCAD2 (`emarro/pcad2-200M-cnet-baseline`, revisión `5574ff5d`), una arquitectura de tipo transformer con codificación de ADN sobre ventanas de 8.192 pares de bases, embedding de tokens de 256 dimensiones y 8 capas de head-encoder. Se entrena con 1.753 pasos de optimizador, batch efectivo de 384 y tasa de aprendizaje 2e-4 con decaimiento coseno, sobre ocho especies vegetales.

La relevancia de esta publicación es fundamentalmente de reproducibilidad: el repositorio incluye los pesos iniciales compartidos, las listas de genes excluidos por condición, los scripts de análisis, las predicciones de todos los genes evaluados y los ficheros de evidencia de entrenamiento. Es material de referencia para investigadores que quieran replicar o auditar los resultados del artículo, no un modelo listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre secuencia de ADN (backbone PlantCAD2, `emarro/pcad2-200M-cnet-baseline`, revision `5574ff5d`); 8 capas de head-encoder, token embedding de 256 |
| Parametros totales | no disponible (el backbone de referencia se denomina "200M", pero la cifra exacta del modelo completo no se detalla en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de 8.192 pb |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de genomica, no de lenguaje natural); especies de entrenamiento: ocho especies vegetales, entre ellas *A. thaliana* y *O. sativa* |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints de PyTorch Lightning (`last.ckpt`) e inicializacion en `.pt`; no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone PlantCAD2, un transformer entrenado sobre secuencias de ADN que procesa ventanas de 8.192 pares de bases. Sobre ese backbone se añaden 8 capas de head-encoder con embedding de tokens de 256 dimensiones para la tarea de predicción de estructura génica. El entrenamiento se realizó en 2 GPU NVIDIA GH200 (TACC Vista) durante 1.753 pasos de optimizador, con batch efectivo de 384 (2 GPU × 4 × 48 de acumulación) y tasa de aprendizaje 2e-4 con decaimiento coseno.

Las cuatro condiciones de entrenamiento comparten especies, ventanas, código y schedule, y difieren únicamente en qué genes anotados se usan como supervisión: la condición U usa todos los genes representables por el pipeline; B aplica un control de calidad estructural básico; M aplica selección MMLR con un conjunto positivo de isoformas de *A. thaliana* y *O. sativa* respaldadas por PeptideAtlas (sin datos de maíz); y R elimina genes al azar para igualar la retención de M. Cada condición se entrenó con las semillas 11, 22 y 33. Los modelos de ablación de la Fig. 4a son `NOPT` (backbone sustituido por inicialización aleatoria de la misma arquitectura) y `SP2` (solo dos especies de entrenamiento), ambos interrumpidos por cuota de almacenamiento y reanudados desde los checkpoints en los pasos 1.400 y 1.200 hasta el paso 1.753.

## Capacidades

- Predicción de estructura génica: anotación de exones, intrones y marco de lectura a partir de secuencias de ADN de plantas en ventanas de 8.192 pb.
- Anotación de genomas completos mediante la herramienta `genecad predict`, que procesa un fichero FASTA y genera predicciones en formato GFF.
- Generalización entre especies: entrenado sobre ocho especies vegetales, con ablación específica para evaluar el efecto del número de especies (`SP2` con solo dos).
- Evaluación comparativa: el repositorio incluye predicciones de GeneCAD y de cinco herramientas comparadas, con métricas de gffcompare.
- Reproducibilidad de experimentos: checkpoints por condición y semilla, evidencia de entrenamiento y scripts de análisis.
- No soporta tool calling, agentes, visión, audio ni capacidades de lenguaje natural; es un modelo especializado en biología computacional.

## Casos de uso

- Anotación de genomas vegetales de novo: usar `genecad predict` con un checkpoint de la condición adecuada para generar anotaciones GFF de un genoma FASTA, aprovechando el entrenamiento sobre ventanas de 8.192 pb y ocho especies.
- Reproducción de resultados publicados: cargar los checkpoints por condición y semilla para regenerar las tablas y figuras del manuscrito revisado, usando los scripts de `analysis/` y los datos de `analysis/source_data/`.
- Auditoría metodológica: comparar las condiciones U, B, M y R para evaluar el impacto de la selección de genes de supervisión en la calidad de la anotación, con las tres semillas como medida de variabilidad.
- Estudio de ablaciones: usar los modelos `NOPT` y `SP2` para cuantificar la contribución del backbone PlantCAD2 y del número de especies de entrenamiento al rendimiento final.
- Benchmarking de herramientas de anotación: emplear `benchmark_predictions/` con las métricas de gffcompare para comparar GeneCAD con las cinco herramientas de referencia en un conjunto común de genes.
- Desarrollo de pipelines de anotación genómica: integrar los checkpoints en flujos de trabajo propios de bioinformática que necesiten un modelo de estructura génica entrenado específicamente para plantas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `benchmark_predictions/` con las predicciones puntuadas y las métricas de gffcompare, pero los valores numéricos no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el backbone de referencia se denomina "200M", lo que sugiere un modelo de tamaño moderado, pero no se confirma la cifra exacta ni los requisitos de memoria.
- GPU de entrenamiento: 2 × NVIDIA GH200 (TACC Vista), según la model card.
- GPU recomendadas para inferencia: no disponible; por el tamaño del backbone, es plausible que quepa en GPU de consumo, pero no se confirma en la información proporcionada.
- Opciones de despliegue: la herramienta propia `genecad predict` (CLI) con checkpoints de PyTorch Lightning; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeneCAD revision models | no disponible (backbone "200M") | 8.192 pb | Anotacion de estructura genica en plantas | Apache 2.0 | Hugging Face (checkpoints `.ckpt`) |
| PlantCAD2 (`emarro/pcad2-200M-cnet-baseline`) | ~200M (segun denominacion) | no disponible | Modelo base de ADN | no disponible en la informacion | Hugging Face (backbone de referencia) |
| Herramientas comparadas en el benchmark (cinco) | no disponible | no disponible | Anotacion genica | no disponible | Predicciones incluidas en `benchmark_predictions/` |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo especializado en genómica de plantas: no es un modelo de lenguaje y no debe evaluarse con métricas de NLP (MMLU, HumanEval, GSM8K).
- Cobertura de especies limitada: entrenado sobre ocho especies vegetales; el rendimiento en especies fuera de ese conjunto no está caracterizado en la información disponible.
- Condición M sin datos de maíz: la selección MMLR excluye maíz, lo que puede sesgar el comportamiento en esa especie.
- Checkpoints en formato PyTorch Lightning: requiere el código de `plantcad/genecad` (commit `0701f7f0d3e077fe22f81c2ea7f416e2351519cb`) para cargarlos; no hay pesos en safetensors ni GGUF.
- Los modelos de ablación `NOPT` y `SP2` fueron interrumpidos y reanudados, lo que puede introducir diferencias respecto a un entrenamiento continuo.
- Repositorio de 89,4 GB: requiere espacio de almacenamiento considerable para descargar todos los checkpoints, la evidencia y las predicciones.
- Riesgo de sobreajuste a las condiciones de supervisión: los resultados dependen de la lista de genes excluidos de cada condición, incluida en `training_inputs/selection/`.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se publica con fines de reproducibilidad científica y no se ha validado para producción.
- No se han publicado datos de sesgo, alucinación ni robustez fuera del dominio de genomas vegetales.

## Enlaces

- Hugging Face: https://huggingface.co/plantcad/genecad_revision_models
- Repositorio de código (commit de entrenamiento): https://github.com/plantcad/genecad (commit `0701f7f0d3e077fe22f81c2ea7f416e2351519cb`)
- Pull request con el código de entrenamiento: https://github.com/plantcad/genecad/pull/40
- Backbone PlantCAD2: https://huggingface.co/emarro/pcad2-200M-cnet-baseline (revisión `5574ff5d`)
- Manuscrito: GeneCAD, Bioinformatics, BIOINF-2026-2172 (referencia en la model card; sin URL directa en la información proporcionada)
