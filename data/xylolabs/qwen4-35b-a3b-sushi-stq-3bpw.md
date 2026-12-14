# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-3bpw es una cuantizacion de 3 bits por peso (3bpw) del modelo Qwen4-35B-A3B, desarrollada por Xylolabs mediante su formato propietario Sushi STQ. El modelo base, Qwen4-35B-A3B, es un modelo Mixture of Experts (MoE) de la familia Qwen4 de Alibaba, disenado para inferencia eficiente con arquitectura hibrida de atencion lineal y atencion dispersa, y una ventana de contexto nativa de 1.000.000 de tokens. Esta version cuantizada preserva el backbone de lenguaje completo, la torre de vision, el drafter MTP y la tabla n-gram por capa, sin omitir modulos.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano en hardware Apple Silicon con memoria unificada de 24 GB o superior, algo imposible con los pesos en BF16. El formato STQ combina cuantizacion mixta por clase de tensor: expertos enrutados con precision PAIR1 variable, atencion densa y DeltaNet con SPEC1, y embeddings/cabezas en 8 bits. El resultado es un modelo multimodal (image-text-to-text) con capacidades conversacionales y de agente, aunque con perdida de precision medible frente al BF16 original.

El modelo esta publicado bajo licencia Apache 2.0 y requiere la herramienta `sushi` (beamivalice/sushi) para su ejecucion, lo que limita su portabilidad a macOS sobre Apple Silicon. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks estandar en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (atencion lineal + atencion dispersa), con torre de vision y drafter MTP |
| Parametros totales | 35B (segun denominacion del modelo base; no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, segun denominacion; no verificado) |
| Longitud de contexto | 1.000.000 de tokens (nativo, segun model card del base) |
| Tipos de cuantizacion | STQ 3bpw: PAIR1 mixto (K=2.0-4.0) en expertos enrutados, SPEC1 K=6.0 en atencion densa/DeltaNet/shared experts/PLE, 8-bit group_size=64 affine en embeddings/LM head/router, BF16 en normas/conv1d/vision tower, BF16 lossless en tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (trunk-stq, model-trunk, layer-0..39, mtp-0, ngram-00000..00010) |
| Tamano del repo | 57.0 GB (53.07 GiB descargados; 14.919 GiB de pesos GPU residentes; 12.235 GB de shards de expertos enrutados) |
| Hardware objetivo | Apple Silicon con 24 GB+ de memoria unificada |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE que combina atencion lineal con atencion dispersa, disenada para reducir la huella de cache y acelerar la inferencia en secuencias largas, permitiendo una ventana de contexto nativa de 1.000.000 de tokens. Incorpora ademas n-gram embeddings para mejorar la calidad del modelo sin incrementar el coste computacional ni la memoria del acelerador. La familia Qwen4 se presenta como orientada a aplicaciones agenticas de largo horizonte, con entrenamiento orientado a flujos de trabajo de conocimiento profesional.

Esta version cuantizada no aporta entrenamiento nuevo: es una conversion de los pesos de Qwen/Qwen4-35B-A3B (commit e45bb9529f) mediante el formato Sushi STQ de Xylolabs. La cuantizacion aplica precision diferenciada por clase de tensor: los expertos enrutados usan PAIR1 con K entre 2.0 y 4.0 mediante MCKP asimetrico global sobre 6 grupos (ventana 16, pair1-w16-v1); la atencion densa, DeltaNet, shared experts y proyecciones PLE usan SPEC1 K=6.0 (spec1-w15); embeddings, LM head, router y proyecciones pequenas usan 8-bit affine group_size=64 con OBS; y las normas, conv1d y la torre de vision se mantienen en BF16/FP32. El drafter MTP usa PAIR1 K=4.0 (n=64) y la tabla n-gram por capa se conserva en BF16 sin perdida. No se especifican en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno, con pipeline image-text-to-text.
- Procesamiento de imagenes mediante la torre de vision incluida en `model-trunk.safetensors`.
- Razonamiento de largo horizonte y tareas agenticas, segun las capacidades declaradas del modelo base Qwen4.
- Decodificacion especulativa mediante el drafter MTP incluido (`mtp-0.safetensors`), que acelera la generacion.
- Soporte de contexto extremadamente largo (hasta 1.000.000 de tokens en el modelo base).
- Tabla n-gram por capa en BF16 que contribuye a la calidad sin coste adicional de computo.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para esta cuantizacion.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno con contexto muy largo gracias a su ventana de 1.000.000 de tokens, ejecutandose en un equipo Apple Silicon con 24 GB o mas de memoria unificada mediante `sushi serve`.
- Analisis de documentos extensos con imagenes: al ser image-text-to-text, permite procesar capturas, diagramas o paginas escaneadas junto con texto largo, adecuado para revision de informes o contratos en local.
- Prototipado de agentes de largo horizonte: la arquitectura del base esta orientada a tareas sostenidas de conocimiento, y el drafter MTP acelera la generacion en bucles agenticos.
- Desarrollo y pruebas sin conexion: al ejecutarse en hardware local con licencia Apache 2.0, sirve para entornos con requisitos de privacidad o sin acceso a la nube.
- Evaluacion de cuantizacion en produccion: util para equipos que quieran medir la degradacion (KL medio 0.072025, top-1 del 87,72% en WikiText-2) frente al BF16 antes de adoptar el formato STQ.
- Generacion asistida en flujos de trabajo de conocimiento: redaccion, resumen y extraccion de informacion sobre corpus largos, aprovechando el contexto extendido y la preservacion de la tabla n-gram.
- Inferencia en memoria limitada: con 14.919 GiB de pesos GPU residentes y 12.235 GB de shards enrutados, es viable en equipos que no pueden alojar el modelo completo en BF16.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad frente a BF16 (divergencia KL y acuerdo top-1) en WikiText-2, chat y texto retenido, para las variantes de cuantizacion de Xylolabs:

| Pack | Pesos GPU | Shards enrutados | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Retenido KL / top-1 |
|---|---:|---:|---:|---|---|---|
| Xylolabs 4bpw | 18.671 GiB | 16.263 GB | 0.044292 | 0.053673 / 90.27% | 0.025427 / 92.50% | 0.053775 / 88.80% |
| Xylolabs 3bpw (este modelo) | 14.919 GiB | 12.235 GB | 0.072025 | 0.089854 / 87.72% | 0.042563 / 90.48% | 0.083656 / 86.00% |
| Xylolabs 2.25bpw | 12.106 GiB | 9.215 GB | 0.130726 | 0.161252 / 83.91% | 0.084552 / 87.54% | 0.146374 / 80.66% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 24 GB o mas en Apple Silicon (14.919 GiB de pesos GPU residentes; 40.6 GiB de tabla n-gram transmitida por streaming).
- GPU recomendadas: Apple Silicon con memoria unificada de 24 GB o superior. No se documenta soporte para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 24 GB o mas; no se confirma compatibilidad con GPU NVIDIA de consumo.
- Opciones de despliegue: exclusivamente `sushi` (beamivalice/sushi, con soporte Qwen4 STQ PAIR1/SPEC1) sobre macOS en Apple Silicon. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI para estos pesos cuantizados.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Descarga completa del repositorio: 53.07 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-3bpw | 35B (A3B) | 1.000.000 | 3bpw STQ | Apache 2.0 | Hugging Face, solo `sushi` en Apple Silicon |
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-4bpw | 35B (A3B) | 1.000.000 | 4bpw STQ | Apache 2.0 | Hugging Face, solo `sushi` en Apple Silicon |
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-2.25bpw | 35B (A3B) | 1.000.000 | 2.25bpw STQ | Apache 2.0 | Hugging Face, solo `sushi` en Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B) | 1.000.000 | BF16 | Apache 2.0 | Hugging Face, compatible con Transformers, vLLM, SGLang, TokenSpeed |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision respecto a BF16: KL medio de 0.072025 y acuerdo top-1 del 87,72% en WikiText-2; el 3bpw degrada mas que el 4bpw. No recomendado para tareas que exijan fidelidad cercana al modelo original.
- Dependencia exclusiva de `sushi` sobre macOS Apple Silicon: no es portable a vLLM, SGLang, llama.cpp ni TGI, lo que limita su uso en servidores Linux con GPU.
- La tabla n-gram se transmite por streaming (40.6 GiB), lo que puede afectar a la latencia y al uso de disco/memoria en equipos ajustados.
- No se documentan idiomas soportados ni evaluaciones multilingues para esta cuantizacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje: no se han publicado evaluaciones de veracidad para esta version.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime `sushi` puede condicionar el despliegue en produccion.
- El recuento de parametros (35B totales, 3B activos) procede de la denominacion del modelo y no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Variante 2.25bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Runtime sushi: https://github.com/beamivalice/sushi
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
