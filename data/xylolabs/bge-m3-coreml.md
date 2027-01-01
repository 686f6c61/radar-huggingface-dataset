# Xylolabs/bge-m3-CoreML

## Resumen

bge-m3-CoreML es una conversión a Core ML en int8 de BAAI/bge-m3, un modelo de embeddings de frases basado en XLM-RoBERTa y desarrollado originalmente por el Beijing Academy of Artificial Intelligence (BAAI). Lo publica Xylolabs como paquete optimizado para ejecutarse en Apple Silicon, específicamente en el Neural Engine, manteniendo la salida de embeddings densos de 1024 dimensiones.

El modelo resuelve el problema de generar representaciones vectoriales densas para búsqueda semántica, similitud de frases y recuperación de información en local, sin depender de GPUs dedicadas ni de servicios en la nube. Su relevancia radica en que demuestra que una cuantización int8 orientada al Neural Engine puede igualar o superar ligeramente la precisión del modelo FP32 original (nDCG@10 de 79,52 frente a 79,39 en Ko-StrategyQA) consumiendo 33 mJ por consulta.

El paquete ocupa 563 MB (0,6 GB en el repositorio) e incluye ventanas de longitud compartida (`s32`, `s64`, `s128`, `s256`, `s512`, `s128x8`) con los mismos pesos. La model card no detalla parámetros totales ni longitud de contexto nativa del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo XLM-RoBERTa (base de BAAI/bge-m3), convertido a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el paquete ofrece ventanas de 32, 64, 128, 256 y 512 tokens |
| Tipos de cuantizacion | int8 (paquete Core ML); pesos computados con FP16 en entrada/salida |
| Idiomas soportados | no disponibles (heredados de BAAI/bge-m3) |
| Licencia | MIT |
| Formato de pesos | Core ML (paquete `.mlpackage`/`.mlmodelc` empaquetado con `embed.py`), int8 |
| Salida | Embeddings densos de 1024 dimensiones (FP16) |
| Relacion con modelo base | cuantizado a partir de BAAI/bge-m3 |
| Tamano del repo | 0,6 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de BAAI/bge-m3, un transformer basado en XLM-RoBERTa diseñado para generar embeddings de frases. La conversión de Xylolabs aplica cuantización int8 específica para Core ML y expone ventanas de longitud variable (`s32` a `s512`) que comparten pesos, lo que permite adaptar el coste computacional a la longitud del texto sin duplicar el modelo.

La model card no detalla el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas de ajuste). Tampoco se documentan innovaciones de arquitectura más allá de la cuantización y la segmentación en ventanas. El paquete incluye `embed.py`, un script de inferencia que gestiona la tokenización, el padding (con id 1) y la máscara de atención (`hide`, FP16 con 0 para tokens y -10000 para padding), y recomienda conservar el token final `</s>` al recortar textos para evitar errores en pasajes truncados.

## Capacidades

- Generación de embeddings densos de 1024 dimensiones para búsqueda semántica y similitud de frases (pipeline `feature-extraction`).
- Recuperación de información: la model card publica resultados de nDCG@10 en Ko-StrategyQA y SciFact.
- Capacidad multilingüe heredada de XLM-RoBERTa/BGE-M3 (la model card no detalla la lista de idiomas).
- Soporte de batching: ventana `s128x8` para procesar hasta 8 textos simultáneamente.
- No dispone de capacidades de generación de texto, tool calling, visión, audio ni modo de razonamiento.
- Integración con reranking mediante el paquete complementario `bge-reranker-v2-m3-CoreML`.

## Casos de uso

- Búsqueda semántica local en aplicaciones de macOS: indexar chunks de documentación y consultar embeddings generados en el Neural Engine con 33 mJ por consulta, sin enviar datos a la nube.
- Sistema RAG embebido en dispositivos Apple Silicon: usar `s128x8` para vectorizar lotes de pasajes y `bge-reranker-v2-m3-CoreML` para refinado, manteniendo latencias de 5–53 ms según longitud.
- Clasificación y deduplicación de documentos por similitud coseno, aprovechando la salida densa de 1024 dimensiones y el procesamiento por lotes.
- Recomendación de contenido y moteado semántico de artículos en apps nativas, con embeddings precalculados por pasaje (219 mJ por pasaje en Neural Engine).
- Búsqueda en correo o notas locales a través de APIs de macOS, con latencia de 5 ms para textos de hasta 64 tokens.
- Evaluación de calidad de traducciones o paráfrasis comparando embeddings de pares de frases, dado el rendimiento publicado en SciFact y Ko-StrategyQA.
- Agentes de código que necesitan ejecutar búsqueda semántica dentro del entorno del desarrollador usando el script `embed.py` y salida en `.npy`.

## Benchmarks y rendimiento

Resultados publicados en la model card (Apple M4, macOS 27.3, un texto por ejecución; nDCG@10):

| Build | Plataforma | Ko-StrategyQA | SciFact | Energia por consulta | Energia por pasaje |
|---|---|---:|---:|---:|---:|
| Original, FP32 | GPU server | 79,39 | 64,15 | - | - |
| Este paquete, int8 | Neural Engine | 79,52 | 64,19 | 33 mJ | 219 mJ |
| Este paquete, int8 | CPU | 79,55 | 64,23 | 117 mJ | 933 mJ |
| Este paquete, int8 | GPU | 79,58 | 64,17 | 210 mJ | 2.022 mJ |
| ozymandias211, int8 | Neural Engine | 79,49 | 64,35 | 327 mJ | 335 mJ |
| arhiocy, int8 | Neural Engine | 79,41* | 64,22* | 67 mJ | - |

*arhiocy limita a 128 tokens y no puede embeber pasajes; las puntuaciones usan el índice FP32 (el de este paquete: 79,44 y 64,17).

Latencia y energía por longitud en Neural Engine:

| Tokens en el texto | up to 32 | 33 to 64 | 65 to 128 | 129 to 256 | 257 to 512 |
|---|---:|---:|---:|---:|---:|
| Tiempo | 5 ms | 5 ms | 7 ms | 20 ms | 53 ms |
| Energia | 33 mJ | 42 mJ | 66 mJ | 138 mJ | 333 mJ |

No se publican benchmarks estándar adicionales (MMLU, HumanEval, GSM8K) por no ser un modelo generativo. El resto de resultados está en `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- Requiere Apple Silicon y macOS 15 o posterior; no se documenta soporte para otras plataformas.
- VRAM equivalente: el repositorio ocupa 0,6 GB y la model card indica 0,6 GB extra en el primer arranque; cabe en cualquier Mac con Apple Silicon.
- GPU recomendada: Apple M4 (medido en la model card); funciona también en CPU y GPU de los SoC Apple.
- No está diseñado para GPU dedicadas (A100, H100, RTX 4090); para esas plataformas se recomienda el modelo original BAAI/bge-m3.
- Opciones de despliegue: Core ML nativo desde Python con `coremltools`, `tokenizers`, `numpy` y `huggingface_hub`; en Swift se indica `computeUnits = .cpuAndNeuralEngine`.
- Latencia: 5 ms (hasta 64 tokens), 7 ms (hasta 128), 20 ms (hasta 256) y 53 ms (hasta 512) en Neural Engine.
- Arranque: 1–2 minutos y 0,6 GB extra la primera vez; 2 s en ejecuciones posteriores.
- Consideración de estabilidad: mantener las últimas matrices de entrada por ventana vivas mientras el modelo esté cargado para evitar cierres del proceso.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Limite de tokens | Ko-StrategyQA | SciFact | Energia/consulta (NE) | Licencia |
|---|---|---|---:|---:|---:|---:|---|
| Xylolabs/bge-m3-CoreML | Core ML | int8 | 512 | 79,52 | 64,19 | 33 mJ | MIT |
| ozymandias211/bge-m3-coreml-int8 | Core ML | int8 | no disponible | 79,49 | 64,35 | 327 mJ | no disponible |
| arhiocy/bge-m3-coreml | Core ML | int8 | 128 | 79,41 | 64,22 | 67 mJ | no disponible |
| BAAI/bge-m3 (original) | safetensors/PyTorch | FP32 | no disponible en la card | 79,39 | 64,15 | n/a (GPU server) | MIT |

## Limitaciones y advertencias

- Solo genera embeddings densos; no soporta embeddings dispersos ni multi-vector que sí ofrece BAAI/bge-m3 original.
- Exclusivo de Apple Silicon y macOS 15+; no es portable a Linux, Windows o GPUs NVIDIA.
- La model card no documenta sesgos del modelo base ni idiomas concretos; esos riesgos heredan de BAAI/bge-m3.
- Si se tokeniza manualmente y se recortan textos, es obligatorio conservar `</s>`; de lo contrario la model card reporta que 2 de 1.000 pasajes recortados salieron incorrectos en CPU.
- `arhiocy` no puede embeber pasajes por su límite de 128 tokens; no es directamente comparable en todos los escenarios.
- Gestión de memoria en Python: si no se retienen las últimas matrices de entrada por ventana, una pausa entre llamadas puede causar un crash.
- Licencia MIT, permisiva para uso comercial, sujeta a las condiciones del modelo base (también MIT).
- Comunidad reducida (34 descargas, 0 likes en el momento de la consulta), lo que implica menos soporte y validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/bge-m3-CoreML
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/bge-m3-coreml/
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Reranker complementario: https://huggingface.co/Xylolabs/bge-reranker-v2-m3-CoreML
- Alternativa ozymandias211: https://huggingface.co/ozymandias211/bge-m3-coreml-int8
- Alternativa arhiocy: https://huggingface.co/arhiocy/bge-m3-coreml
- Repositorio Xylolabs (assets y tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
