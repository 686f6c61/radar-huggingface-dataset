# olka-fi/Qwen4-35B-A3B-MXFP4

## Resumen

Qwen4-35B-A3B-MXFP4 es una cuantizacion del modelo multimodal Qwen4-35B-A3B desarrollada por el usuario olka-fi, pensada especificamente para su despliegue en vLLM. El modelo base, de arquitectura MoE con 56.800 millones de parametros totales y aproximadamente 3.000 millones activos por token, es capaz de procesar entradas de imagen y texto (pipeline image-text-to-text) y combina mecanismos de atencion completa, atencion lineal tipo Mamba y tablas de embedding n-gram por capa (PLE).

La aportacion de esta version es una receta de cuantizacion selectiva: los expertos enrutados del MoE (unos 32.000 millones de parametros distribuidos en 40 capas y 256 expertos) se almacenan en MXFP4 con solo pesos cuantizados (activaciones en 16 bits), mientras que las tablas PLE se toman en FP8 E4M3 directamente del checkpoint oficial FP8 de Qwen. El resto de componentes (atencion, shared experts, routers, torre de vision, lm_head, embeddings) permanece en bf16 sin modificar.

El resultado es un checkpoint de 45,9 GB frente a los 60,2 GB del FP8 oficial y los aproximadamente 114 GB del bf16. En una DGX Spark (GB10) decodifica entre 1,2 y 1,7 veces mas rapido que el FP8 oficial, lo que lo convierte en una opcion atractiva para servir el modelo en hardware con memoria limitada sin renunciar a la ventana de contexto completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion completa + atencion lineal tipo Mamba, hyper-connections, tablas PLE n-gram, torre de vision) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | Aproximadamente 3.000 millones (MoE, 40 capas x 256 expertos) |
| Longitud de contexto | 32.768 tokens en la configuracion de servicio recomendada; capacidad de KV cache de 1,12M tokens en GB10 con `--gpu-memory-utilization 0.90` |
| Tipos de cuantizacion | MXFP4 (E2M1, grupos de 32, escalas E8M0) en expertos enrutados; FP8 E4M3 en tablas PLE; bf16 en el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato compressed-tensors (`mxfp4-pack-quantized`); requiere vLLM, no compatible con transformers estandar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y 256 expertos enrutados por capa, combinando atencion completa con atencion lineal tipo Mamba (state blocks), hyper-connections y un cabezal MTP (multi-token prediction) para decodificacion especulativa. Incorpora ademas una torre de vision para entradas image-text-to-text y tablas de embedding n-gram por capa (PLE) con 128 shards de 1,25 millones de filas y 128 dimensiones cada uno.

La cuantizacion de esta version se aplico con llm-compressor mediante `model_free_ptq` y el esquema MXFP4A16, sin datos de calibracion (round-to-nearest). Los expertos enrutados ocupan unos 17 GB y presentan un error relativo de pesos del 11,5% (similitud coseno 0,993). Las tablas PLE se copian byte a byte del checkpoint FP8 oficial de Qwen (error relativo por fila del 2,6%) y se cargan en vLLM mediante la clave de configuracion `text_config.ple_embedding_dtype = "float8_e4m3fn"`. El resto de pesos permanece identico al bf16 original. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre las fases de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (thinking) configurable via `reasoning_effort`.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text) gracias a la torre de vision integrada.
- Generacion de codigo y resolucion de problemas matematicos, con soporte de decodificacion especulativa MTP para acelerar la generacion.
- Tool calling y function calling nativos, con parser dedicado (`--tool-call-parser qwen4`).
- Soporte de agentes y razonamiento multi-turno con contexto largo (hasta 32.768 tokens en la configuracion recomendada).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Razonamiento con etiquetas think y parser de razonamiento especifico (`--reasoning-parser qwen4`).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens y tool calling para consultar sistemas internos (pedidos, incidencias, estado de cuenta) sin perder el hilo de la conversacion.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o explicacion de errores, con la ventaja de que el checkpoint de 45,9 GB cabe en GPUs de gama alta con memoria unificada.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de facturas, capturas o diagramas y responder preguntas sobre ellos en un mismo flujo.
- Razonamiento matematico asistido: con modo thinking activado y decodificacion especulativa MTP, es adecuado para resolver problemas tipo GSM8K en entornos de evaluacion o tutoria automatizada.
- Despliegue en hardware de borde o estaciones de trabajo: la reduccion a 23,8 GiB de pesos en GPU permite servir el modelo en una DGX Spark (GB10) con KV cache de 1,12M tokens, habilitando asistentes locales con contexto largo.
- Agentes autonomos multi-paso: la combinacion de tool calling, contexto largo y modo de razonamiento permite construir agentes que planifican, ejecutan herramientas y verifican resultados en dominios como operaciones o soporte tecnico.
- Procesamiento por lotes de alto rendimiento: con 16 peticiones concurrentes alcanza 380 tok/s de salida total en GB10, adecuado para tareas de sintesis, clasificacion o extraccion a gran escala.

## Benchmarks y rendimiento

Rendimiento medido en una DGX Spark (GB10) con `vllm/vllm-openai:qwen4`, MTP activado (3 tokens especulativos), prompts GSM8K y 512 tokens generados por peticion (greedy, thinking off):

| Peticiones concurrentes | FP8 oficial: decode por peticion | FP8 oficial: salida total | Este modelo: decode por peticion | Este modelo: salida total | Aceleracion |
|---|---|---|---|---|---|
| 1 | 46,8 tok/s | 45 tok/s | 57,4 tok/s | 57 tok/s | 1,23x |
| 4 | 27,4 tok/s | 106 tok/s | 43,7 tok/s | 163 tok/s | 1,54x |
| 16 | 14,3 tok/s | 221 tok/s | 24,6 tok/s | 380 tok/s | 1,72x |

- Aceptacion MTP: 2,9 tokens por paso de media.
- Time to first token (1, 4 y 16 peticiones): 141, 202 y 422 ms para este modelo; 201, 308 y 564 ms para el FP8 oficial.
- Sin MTP: 34,5 tok/s para una peticion y 289 tok/s totales con 16 peticiones.
- Evaluacion GSM8K: split de test completo (1.319 preguntas), thinking off, greedy, 0-shot, maximo 1.024 tokens de salida; los resultados numericos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: 23,8 GiB de pesos en GPU segun la model card; el checkpoint en disco ocupa 45,9 GB (incluye tablas PLE en FP8 fijadas en memoria host).
- GPU recomendadas: NVIDIA DGX Spark (GB10) es el hardware de referencia medido; por tamano, tambien cabe en A100 40/80 GB, H100 y GPUs con al menos 24-32 GB de VRAM efectiva.
- GPU de consumo: tecnicamente podria caber en RTX 4090 (24 GB) solo si se ajusta la utilizacion de memoria y se reduce la longitud de contexto, ya que los pesos solos ocupan 23,8 GiB; no hay mediciones publicadas en esa GPU.
- Opciones de despliegue: exclusivamente vLLM mediante la imagen `vllm/vllm-openai:qwen4` (arm64 y amd64); no es compatible con transformers estandar ni con llama.cpp/Ollama por el uso de la clave de configuracion especifica de vLLM para las tablas PLE.
- Latencia y throughput: 57,4 tok/s por peticion con 1 peticion concurrente y 380 tok/s totales con 16 en GB10; TTFT entre 141 y 422 ms segun concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato / tamano | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP4 (este) | 56,8B / ~3B | 32.768 tokens (config. recomendada) | MXFP4 + FP8 + bf16, 45,9 GB | Apache 2.0 | vLLM (imagen qwen4) |
| Qwen4-35B-A3B-FP8 (oficial) | 56,8B / ~3B | 32.768 tokens (config. recomendada) | FP8, 60,2 GB | Apache 2.0 | vLLM |
| Qwen4-35B-A3B (bf16 original) | 56,8B / ~3B | no disponible | bf16, ~114 GB | Apache 2.0 | transformers / vLLM |

Frente al FP8 oficial, este checkpoint reduce el tamano un 24% y mejora el throughput entre 1,23x y 1,72x segun concurrencia, con un coste de precision en los expertos (error relativo del 11,5%). Frente al bf16 original, la reduccion de memoria es de aproximadamente el 60%, lo que habilita su despliegue en hardware con memoria unificada.

## Limitaciones y advertencias

- La cuantizacion MXFP4 de los expertos introduce un error relativo de pesos del 11,5% (similitud coseno 0,993); puede degradar tareas que dependan de matices finos en el conocimiento almacenado en los expertos.
- No es compatible con transformers estandar: la clave `text_config.ple_embedding_dtype` es especifica de vLLM, lo que limita las opciones de despliegue y herramientas de inspeccion.
- Requiere una imagen de vLLM no publicada en release estable (`vllm/vllm-openai:qwen4`), lo que implica dependencia de una build concreta y riesgo de divergencia con versiones futuras.
- Con decodificacion especulativa MTP, `--max-num-seqs` debe fijarse en 64 o menos en GB10; el valor por defecto de 256 provoca fallo de arranque por exceso de bloques de estado de atencion lineal.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base en la informacion proporcionada.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones especificas de fidelidad para esta cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B por si impusieran restricciones adicionales.
- El checkpoint tiene solo 86 descargas y 0 likes en el momento de la ficha; no cuenta con validacion comunitaria amplia.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/olka-fi/Qwen4-35B-A3B-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Model card original del modelo base: https://huggingface.co/olka-fi/Qwen4-35B-A3B-MXFP4/blob/main/README-base-model.md
