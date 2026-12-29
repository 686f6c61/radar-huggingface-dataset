# Xylolabs/bge-m3-CoreML

## Resumen

Xylolabs/bge-m3-CoreML es una conversión a Core ML en int8 del modelo de embeddings BAAI/bge-m3, orientada a la inferencia en el Neural Engine de los chips Apple Silicon. Mantiene únicamente la salida de embeddings densos (vectores de 1024 dimensiones) y se distribuye como un paquete de 563 MB con pesos compartidos entre ventanas de 32, 64, 128, 256 y 512 tokens, además de un modo de lote de 8 textos de 128 tokens. El modelo resuelve la extracción de características y la similitud semántica en local, sin GPU dedicada y con un consumo energético muy bajo.

Su relevancia radica en la eficiencia: en un Apple M4 ejecutando en Neural Engine consume 33 mJ por consulta y 219 mJ por pasaje, frente a 117 mJ y 933 mJ en CPU y 210 mJ y 2022 mJ en GPU, con una precisión equivalente al modelo original en FP32 (nDCG@10 de 79,52 en Ko-StrategyQA y 64,19 en SciFact). El proyecto está publicado con licencia MIT, la misma que el modelo base, y forma parte de una familia de utilidades de Xylolabs que incluye un reranker complementario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer XLM-RoBERTa (encoder), empaquetado en Core ML |
| Parametros totales | no disponible (modelo base BAAI/bge-m3; el repo ocupa 0,6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Hasta 512 tokens (ventanas de 32, 64, 128, 256 y 512; lote 128x8) |
| Tipos de cuantizacion | int8 (pesos cuantizados, entrada FP16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Core ML (.mlpackage), con tokenizer.json |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada a int8 de BAAI/bge-m3, un encoder basado en XLM-RoBERTa entrenado para producir embeddings densos de 1024 dimensiones. La conversión conserva solo la cabeza de embedding denso: no incluye las salidas de embeddings dispersos ni multi-vector del bge-m3 original. Las distintas ventanas de longitud (`s32`, `s64`, `s128`, `s256`, `s512` y `s128x8`) comparten pesos, de modo que el paquete pesa 563 MB sea cual sea la longitud elegida.

No se detalla en la información disponible el proceso de cuantización (calibración, método exacto) ni datos de entrenamiento propios; el autor solo indica que el paquete parte del modelo base BAAI/bge-m3 y que la cuantización es int8. Se advierte que, al tokenizar manualmente, hay que conservar el token final `</s>` al recortar un texto, porque sin él 2 de cada 1000 pasajes recortados salieron mal en CPU; el script `embed.py` siempre lo mantiene.

## Capacidades

- Extracción de embeddings densos de 1024 dimensiones, en FP16, por texto.
- Similitud semántica y recuperación de pasajes (retrieval) mediante nDCG@10.
- Procesamiento de un texto por llamada o lotes de 8 textos de hasta 128 tokens (`s128x8`).
- Ejecución en Neural Engine, CPU o GPU de Apple Silicon mediante Core ML.
- Integración con tokenizadores `tokenizers` (tokenizer.json incluido) y utilidades Python (`coremltools`, `numpy`).
- No soporta generación de texto, tool calling, visión ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica local en aplicaciones macOS: indexar documentos con el modo por lotes `s128x8` y consultar con ventanas cortas, aprovechando los 33 mJ por consulta en Neural Engine.
- RAG en el dispositivo para asistentes personales o herramientas ofimáticas: generar embeddings de pasajes y recuperar los más cercanos antes de pasar el contexto a un LLM, sin coste de nube.
- Clasificación y agrupación de correos o notas por similitud semántica, usando los embeddings de 1024 dimensiones y ventanas de 256 o 512 tokens para textos más largos.
- Deduplicación de contenidos y detección de parafrases en catálogos o bases de conocimiento, con umbrales de similitud sobre los vectores normalizados.
- Reranking combinado: emparejar este modelo con bge-reranker-v2-m3-CoreML para una primera fase de recuperación barata seguida de un reranking más preciso.
- Sistemas de búsqueda en aplicaciones de escritorio con restricción energética (portátiles), priorizando Neural Engine por su menor consumo frente a CPU y GPU.

## Benchmarks y rendimiento

Retrieval medido en nDCG@10, Apple M4, macOS 27.3, un texto por vez:

| Build | Ejecucion | Ko-StrategyQA | SciFact | Energia por consulta | Energia por pasaje |
|---|---|---:|---:|---:|---:|
| Original, FP32 | GPU server | 79,39 | 64,15 | no disponible | no disponible |
| Este paquete, int8 | Neural Engine | 79,52 | 64,19 | 33 mJ | 219 mJ |
| Este paquete, int8 | CPU | 79,55 | 64,23 | 117 mJ | 933 mJ |
| Este paquete, int8 | GPU | 79,58 | 64,17 | 210 mJ | 2.022 mJ |
| ozymandias211, int8 | Neural Engine | 79,49 | 64,35 | 327 mJ | 335 mJ |
| arhiocy, int8 | Neural Engine | 79,41* | 64,22* | 67 mJ | no disponible |

*arhiocy tiene límite de 128 tokens y no puede embedir pasajes; las puntuaciones se calculan sobre el índice FP32 (el autor reporta 79,44 y 64,17 para esta comparación).

Latencia y energía en Neural Engine según longitud del texto:

| Tokens | hasta 32 | 33 a 64 | 65 a 128 | 129 a 256 | 257 a 512 |
|---|---:|---:|---:|---:|---:|
| Tiempo | 5 ms | 5 ms | 7 ms | 20 ms | 53 ms |
| Energia | 33 mJ | 42 mJ | 66 mJ | 138 mJ | 333 mJ |

Notas: la energía es una estimación del chip que incluye el estado inactivo y excluye la carga del modelo. La primera ejecución tarda entre 1 y 2 minutos y usa 0,6 GB extra; después arranca en unos 2 segundos.

## Requisitos de hardware

- Hardware: Apple Silicon (M1 o posterior) con macOS 15 o superior.
- Memoria: paquete de 563 MB; se reservan unos 0,6 GB adicionales durante la primera carga.
- GPU dedicada: no requiere GPU de terceros; el objetivo es el Neural Engine de Apple.
- Unidades de ejecución seleccionables: Neural Engine (menor consumo), CPU o GPU.
- No cabe en GPUs NVIDIA ni se puede usar en Linux o Windows sin herramientas adicionales, al ser un paquete Core ML.
- Despliegue con Python (`coremltools`, `tokenizers`, `numpy`, `huggingface_hub`) o Swift con `computeUnits` en `.cpuAndNeuralEngine`.
- Throughput aproximado: 5 ms por texto de hasta 64 tokens, 53 ms para 512 tokens, en Neural Engine en M4.
- Precaucion: en Python hay que mantener vivos los últimos arrays de entrada de cada ventana mientras el modelo está cargado; en caso contrario, una pausa entre llamadas puede provocar un cierre inesperado del proceso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 (Ko-StrategyQA / SciFact) | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/bge-m3-CoreML (int8) | no disponible (base bge-m3) | 512 tokens | 79,52 / 64,19 | MIT | Core ML, Apple Silicon |
| ozymandias211/bge-m3-coreml-int8 | no disponible | no disponible | 79,49 / 64,35 | no disponible | Core ML, Apple Silicon |
| arhiocy/bge-m3-coreml | no disponible | 128 tokens | 79,41 / 64,22* | no disponible | Core ML, Apple Silicon |
| BAAI/bge-m3 (FP32 original) | no disponible | 8.192 tokens (modelo original) | 79,39 / 64,15 (indexado FP32) | MIT | GPU server |

*Calculado sobre el índice FP32 por el límite de 128 tokens de arhiocy.

Ventaja de esta versión: menor consumo energético (33 mJ frente a 67 mJ de arhiocy y 327 mJ de ozymandias211) con precisión equivalente. Limitación frente al bge-m3 original: solo conserva embeddings densos y la ventana de 512 tokens del paquete, no las capacidades multilingües completas ni las salidas dispersas y multi-vector del original.

## Limitaciones y advertencias

- No incluye embeddings dispersos ni multi-vector: si el sistema depende de esas salidas de bge-m3, este paquete no es equivalente.
- La ventana máxima es de 512 tokens; textos más largos deben dividirse en fragmentos.
- Es exclusivo de Apple Silicon con macOS 15 o superior; no es portable a CUDA ni a otros sistemas.
- Solo se declara el idioma de la model card en inglés; los idiomas soportados no están listados en la ficha, aunque el modelo base es multilingüe.
- Riesgo de alucinación: no aplica en sentido generativo, pero los embeddings pueden fallar en dominios muy especializados o textos muy cortos; se recomienda evaluar con nDCG sobre el corpus propio.
- Sesgos: no se documentan análisis de sesgos; hereda los del modelo base XLM-RoBERTa/bge-m3.
- Licencia MIT permite uso comercial, pero conviene revisar el archivo NOTICE y las condiciones del modelo base.
- Errores de recuperación observados al recortar textos sin conservar `</s>` (2 de 1000 pasajes); usar siempre el tokenizador con el token final.
- No usar como modelo generativo: no produce texto, solo vectores.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/bge-m3-CoreML
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Reranker complementario: https://huggingface.co/Xylolabs/bge-reranker-v2-m3-CoreML
- Comparativa ozymandias211: https://huggingface.co/ozymandias211/bge-m3-coreml-int8
- Comparativa arhiocy: https://huggingface.co/arhiocy/bge-m3-coreml
- BENCHMARKS.md y NOTICE: en la raíz del repositorio de Hugging Face del modelo.
