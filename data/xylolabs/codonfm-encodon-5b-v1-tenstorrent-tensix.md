# Xylolabs/CodonFM-Encodon-5B-v1-Tenstorrent-Tensix

## Resumen

CodonFM-Encodon-5B-v1-Tenstorrent-Tensix es una version cuantizada en formatos block-floating-point de Tenstorrent del modelo biológico nvidia/CodonFM-Encodon-5B-v1, publicada por Xylolabs. El modelo original es un encoder tipo masked language model (MLM) especializado en secuencias de codones de ADN, con arquitectura RoPE de 24 capas, dimensión oculta d=4096 y 32 cabezas de atención.

La relevancia de esta variante radica en que adapta los pesos lineales al formato de coma flotante por bloques que consumen los aceleradores Tensix de Tenstorrent (ttnn.bfloat8_b y ttnn.bfloat4_b), manteniendo embeddings, layer norms, sesgos y la proyección de salida de 69 codones en FP32. Esto permite desplegar un encoder de aproximadamente 5B parámetros en hardware Tensix sin reentrenamiento, con pérdidas de precisión numéricamente despreciables frente a la versión FP32 del modelo base.

El modelo pertenece a la categoría de modelos de genomics y biología computacional: su tarea principal es fill-mask sobre secuencias de codones (vocabulario de 69 elementos). La licencia es la NVIDIA Open Model License, no una licencia permisiva abierta estándar. El repositorio ocupa 19,4 GB e incluye dos builds (bfp8 y bfp4) de 9,71 GB cada uno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con RoPE, 24 capas, d=4096, 32 cabezas, ffn=16384 |
| Parametros totales | Aproximadamente 5B (según la denominación del modelo base; no se desglosa el recuento exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card no declara ventana de contexto) |
| Tipos de cuantizacion | Block-floating-point: ttnn.bfloat8_b (bfp8) y ttnn.bfloat4_b (bfp4) en capas lineales; MLM dense (cls.0) en bfloat8_b; embeddings, layer norms, sesgos, frecuencias rotatorias y proyección de salida de 69 codones en FP32 |
| Idiomas soportados | no disponible (se trata de un modelo de secuencias de codones, no de lenguaje natural) |
| Licencia | NVIDIA Open Model License (nvidia-open-model-license) |
| Formato de pesos | safetensors, con pesos BF16 cuyos valores están exactamente en la rejilla bfp8 o bfp4 de ttnn |
| Vocabulario | 69 codones |
| Pipeline | fill-mask |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo base es nvidia/CodonFM-Encodon-5B-v1, un encoder de 24 capas con Rotary Position Embeddings (RoPE), dimensión oculta de 4096, 32 cabezas de atención y dimensión FFN de 16384. La tarea de preentrenamiento es masked language modeling sobre secuencias de codones con un vocabulario de 69 tokens, lo que lo hace adecuado para representaciones contextuales de ADN a nivel de codón. Xylolabs no altera la arquitectura: sobre el checkpoint `b8e3a305` del modelo base, cuantiza las matrices lineales mediante Observar-Escalado-Pesado (OBS) combinado con GPTQ.

Las innovaciones de esta variante son exclusivamente de índole de cuantización y despliegue. Todas las matrices lineales cuantizadas se almacenan como tensores BF16 cuyos valores caen exactamente sobre la rejilla `ttnn.bfloat8_b` (carpeta `bfp8/`) o `ttnn.bfloat4_b` (carpeta `bfp4/`), de modo que el hardware Tensix puede consumirlas sin conversiones adicionales. Para ambas builds, el dense MLM (`cls.0`) se mantiene en `bfloat8_b`, y el resto de componentes críticos en precisión FP32. Según los datos de la model card, la divergencia media (KL) de los logits de codon enmascarado frente a FP32 es de 3,20e-09 para bfp8 y 7,33e-09 para bfp4, con una concordancia top-1 del 100,00 % y una similitud coseno de la representación oculta de 1,000000 y 0,999996 respectivamente. No se ofrece información sobre datos ni metodología de entrenamiento.

## Capacidades

- Predicción de codones enmascarados (fill-mask) sobre secuencias de codones de ADN, con recuperación del logit y la probabilidad de cada uno de los 69 tokens del vocabulario.
- Generación de representaciones contextuales de secuencias genómicas a nivel de codón, útil como encoder congelado para tareas downstream (clasificación, anotación, embeddings).
- Inferencia cuantizada en silicio Tensix mediante la pila ttnn/tt-metal, con pesos preparados para block-floating-point.
- Mantiene las capas sensibles (embeddings, layer norms, sesgos, frecuencias rotatorias y proyección de salida) en FP32, lo que conserva la fidelidad de las predicciones de bajo rango (KL ~1e-9 frente al modelo FP32).
- Soporte de ejecución mediante `XylolabsInc/tensix-runner` y una guía de ejecución en el Model Zoo de Xylolabs.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües de lenguaje natural: la tarea es exclusivamente genómica y de enmascarado.
- Concordancia top-1 del 100 % respecto a FP32 tanto en bfp8 como en bfp4, lo que permite sustituir el modelo base en pipelines de inferencia sin recalibración.

## Casos de uso

- Inferencia genómica sobre aceleradores Tenstorrent: el modelo se despliega en chips Tensix (Blackhole/Wormhole) aprovechando los formatos bfp8 y bfp4 nativos, reduciendo la huella de memoria de las matrices lineales respecto a FP32 manteniendo la fidelidad de los logits de codón (KL ~1e-9).
- Aplicaciones de anotación funcional de ADN basadas en MLM: se enmascara un codón en una secuencia y se obtienen las probabilidades de los 69 posibles codones, lo que sirve para construir mutaciones in silico, predicción de variantes o puntuación de regiones codificantes.
- Extracción de embeddings para modelos downstream: las representaciones contextuales del encoder de 24 capas y d=4096 pueden alimentar clasificadores de patogenicidad, metagenómica o predicción de elementos regulatorios como features congeladas de precisión alta.
- Sustitución de inferencia FP32 en clusters existentes con hardware Tenstorrent: la concordancia top-1 del 100 % y la KL de 3,20e-09 en bfp8 permiten reemplazar el checkpoint FP32 en producción sin perder calidad de predicción perceptible.
- Investigación con cuantización de 4 bits en bioinformática: la build `bfp4/` reduce el ancho de banda de pesos a la mitad de bfp8 manteniendo KL 7,33e-09 y similitud coseno 0,999996, útil para barrido masivo sobre genomas con memoria limitada.
- Plataformas de detección de mutaciones en producción: el modelo permite puntuar candidatos de mutaciones a partir de los logits de fill-mask, integrándose en pipelines que procesan muchos codones en paralelo sobre chips Tensix.
- Servicio de inferencia genómica con endpoint compatible (tag `endpoints_compatible`): puede exponerse como servicio gestionado para consultas de masked-codon prediction desde aplicaciones clínicas o de investigación, con carga de los safetensors en el runtime de ttnn.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de la cuantización frente al modelo FP32 del que deriva:

| Build | Capa dense MLM (`cls.0`) | Tamano total (GB) | KL de codón enmascarado vs FP32 | Concordancia top-1 | Coseno de la oculta |
|---|---|---:|---:|---:|---:|
| Xylolabs 8-bit grid (`bfp8/`) | `bfloat8_b` | 9,71 | 3,20e-09 | 100,00 % | 1,000000 |
| Xylolabs 4-bit grid (`bfp4/`) | `bfloat8_b` | 9,71 | 7,33e-09 | 100,00 % | 0,999996 |

## Requisitos de hardware

- VRAM/hardware: el modelo requiere aceleración Tensix; la model card no publica requisitos de VRAM para GPU convencional. El repositorio pesa 19,4 GB, repartido en dos builds de 9,71 GB cada una.
- GPU recomendadas: no aplica; el formato de pesos (block-floating-point ttnn) está pensado para chips Tenstorrent Tensix (Blackhole, Wormhole).
- ¿Cabe en GPU consumer? no disponible; no se han publicado conversiones a GGUF ni requisitos para GPU NVIDIA/AMD. Para un modelo de ~5B parámetros en bfp4/bfp8, el tamaño de pesos es de aproximadamente 9,71 GB por build, lo que en un formato convencional cabría en GPUs con 16-24 GB, pero la model card no documenta esa ruta.
- Opciones de despliegue: `XylolabsInc/tensix-runner` (ejecutor oficial del proyecto), pila ttnn/tt-metal en chips Tenstorrent, y la librería de referencia `transformers` para inspección de pesos. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- El Model Zoo de Xylolabs publica una guía de ejecución específica para este modelo (`modelzoo.xylolabs.com/m/codonfm-encodon-5b-v1-tenstorrent-tensix/`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/CodonFM-Encodon-5B-v1-Tenstorrent-Tensix | ~5B (24 capas, d=4096) | no disponible | NVIDIA Open Model License | Hugging Face (comunidad) | Cuantizado bfp8/bfp4 para Tensix |
| nvidia/CodonFM-Encodon-5B-v1 | ~5B | no disponible | NVIDIA Open Model License | Hugging Face (oficial) | Modelo base FP32/BF16 del que deriva esta variante |
| Otros modelos de genómica a nivel de codón | no disponible | no disponible | no disponible | no disponible | No se han proporcionado modelos comparables en la busqueda |

No hay datos públicos de rendimiento (benchmarks) para comparar sin inventar cifras; las únicas comparaciones verificables son contra el propio modelo base, con KL de 3,20e-09 (bfp8) y 7,33e-09 (bfp4) y concordancia top-1 del 100 %.

## Limitaciones y advertencias

- Licencia NVIDIA Open Model License: no es una licencia apagada permisiva (no es Apache ni MIT); conviene revisar los términos antes de uso comercial o redistribución.
- Sesgos: no se han documentado sesgos del modelo base; no se informa de la composición del dataset de entrenamiento ni de la cobertura taxonómica, por lo que la generalización a genomas no representados en entrenamiento es incierta.
- Riesgo de alucinación: al ser un modelo de fill-mask sobre 69 codones, no "inventa" texto, pero puede asignar probabilidades altas a codones incorrectos en regiones no codificantes o en contextos fuera de distribución; los logits deben interpretarse con cautela.
- Limitación de dominio: es un modelo de secuencias de codones (ADN); no procesa lenguaje natural, no tiene capacidades de generación libre, tool calling, visión ni audio.
- La longitud de contexto no se declara en la información proporcionada, lo que impide garantizar el comportamiento para secuencias largas.
- Cuantización: aunque la concordancia top-1 es 100 % frente a FP32, la KL de bfp4 (7,33e-09) es ligeramente mayor que la de bfp8 (3,20e-09); en aplicaciones sensibles a precisión conviene validar ambos builds.
- Dependencia de hardware: los pesos están formateados para Tensix y su uso fuera de esa pila requiere conversión y no está documentado oficialmente.
- Proyecto comunitario independiente: la model card aclara que no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- No se publican benchmarks de la tarea MLM (accuracy, perplexity) ni de latencia; la evaluación en producción queda a cargo del integrador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/CodonFM-Encodon-5B-v1-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/CodonFM-Encodon-5B-v1
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/codonfm-encodon-5b-v1-tenstorrent-tensix/
- Ejecutor Tensix: https://github.com/XylolabsInc/tensix-runner
- Proyecto de cuantización bfp: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
