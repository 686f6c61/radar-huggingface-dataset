# sh0ck0r/Muse-Glimmer-1.5-30B-heretic

## Resumen

Muse-Glimmer-1.5-30B-heretic es una version "decensored" (abliterada) del modelo multimodal Muse Glimmer 1.5 30B de Meta Superintelligence Labs, publicada por el usuario sh0ck0r. El modelo original es un transformer causal denso de unos 29,6B parametros con un encoder de percepcion ViT-G/14 de ~1,8B (total ~29,78B segun metadatos del Hub), disenado para flujos agenticos y generacion de codigo con enfasis en despliegue local eficiente, y soporta entradas de texto, imagen y video con salida de texto y una ventana de contexto de 1M+ tokens.

La variante heretic aplica una tecnica de ablacion de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre las capas 25 a 52 para reducir la tasa de rechazos (refusals) manteniendo el comportamiento general. Segun la model card, el modelo pasa de 33/100 rechazos en el original a 24/100 en esta version, con una divergencia KL de 0,0020 respecto al modelo base.

Es relevante porque combina capacidades multimodales nativas (imagen y video), contexto de 1M+ tokens, soporte de tool calling y esquemas de cuantizacion optimizados para hardware consumer (NVFP4 e INT4), todo bajo licencia Apache 2.0 y con un proceso de reproduccion documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso causal con encoder de percepcion (ViT-G/14) |
| Parametros totales | ~29,78B (metadatos del Hub); ~29,6B segun model card, incluyendo encoder (~1,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (original), NVFP4, INT4w/INT8a mediante QAD (quantization-aware distillation); drafter DFlash-2 W4A16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Detalles adicionales de arquitectura del modelo base: dimension oculta 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido con ventana deslizante de 2048, atencion con gates, 32 cabezas Q / 2 cabezas KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, RoPE con theta=500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales), hasta 4.096 tokens visuales por imagen, cutoff de conocimiento 2026-02-28.

## Arquitectura y entrenamiento

El modelo es un transformer denso causal con un encoder de percepcion ViT-G/14 de 50 capas, anchura 1536 y patch size 14, con aproximadamente 1,8B parametros. La atencion alterna capas locales (ventana deslizante de 2048) y globales en patron 3:1, con atencion con gates y GQA 16:1. El posicionamiento emplea RoPE (theta 500.000) solo en las capas locales. El modelo original ha sido entrenado con datos multimodales de fuentes publicas, terceros y productos de Meta, curados por redes de proveedores externos y personal de Meta, e incluye entrenamiento extendido de contexto para soportar 1M+ tokens.

Sobre esta base, la variante heretic aplica una ablacion de rango arbitrario (ARA) con los siguientes parametros: start_layer_index 25, end_layer_index 52, preserve_good_behavior_weight 0,7139, steer_bad_behavior_weight 0,0002, overcorrect_relative_weight 0,1269 y neighbor_count 14, generada con Heretic v2.1.0. El proceso es reproducible (directorio `reproduce` en el repositorio). La model card del modelo base tambien menciona quantization-aware distillation (QAD) para los esquemas NVFP4 e INT4, junto con drafters DFlash-2 de ~2,8B y 5 capas para decodificacion especulativa, y encoders de percepcion PTQ de precision mixta. No se detalla el numero exacto de tokens de entrenamiento ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional e instruccional en ingles y otros idiomas no especificados.
- Razonamiento multi-paso y tareas agenticas con trazas de razonamiento mas concisas que la version 1.0.
- Generacion y comprension de codigo integrada en tareas de larga duracion.
- Soporte multimodal: entrada de imagen y video (hasta 4.096 tokens visuales por imagen), salida de texto.
- Comprension de imagenes con un encoder ViT-G/14 dedicado.
- Capacidad de tool calling y function calling (mencionada en la model card como "tool use").
- Flujos de agente con contexto de 1M+ tokens para tareas extensas.
- Modo de razonamiento eficiente con trazas reducidas respecto a la generacion base.
- Comportamiento decensored: menor tasa de rechazos (24/100 frente a 33/100 del original) mediante ablacion de capas.

## Casos de uso

- Generacion de codigo en repositorios extensos: con 1M+ tokens de contexto y soporte de tool calling, el modelo puede mantener en memoria ficheros completos, el historial de cambios y las trazas de ejecucion de varias iteraciones, lo que resulta util para tareas de refactorizacion o depuracion en CI/CD con contexto acumulado.
- Agentes autonomos multi-paso: la reduccion de trazas de razonamiento y la capacidad de tool calling permiten encadenar llamadas a APIs y acciones de sistema con menos coste computacional por paso.
- Analisis de imagenes y video en flujos de produccion: el encoder perceptivo procesa hasta 4.096 tokens visuales por imagen, adecuado para extraccion de informacion de capturas de pantalla, documentos escaneados o fotogramas de video con contexto adicional de texto.
- Asistentes conversacionales de largo recorrido: sesiones de atencion al cliente con historiales de 1M+ tokens sin truncar contexto, manteniendo coherencia entre interacciones.
- Automatizacion de tareas de desarrollo asistido: ejecucion de comandos, inspeccion de ficheros y generacion de parches mediante tool calling, con el modelo embebido en un IDE o pipeline.
- Analisis forense o de contenido sin restricciones de politicas: el ajuste heretic reduce los rechazos, idoneo para entornos de investigacion en seguridad que requieren que el modelo analice contenido sensible sin declinar la solicitud.
- Procesamiento de video y documentos con Q&A: combinando 1M+ tokens y hasta 4.096 tokens visuales por imagen, adecuado para consultas cruzadas entre multiples capturas y texto de referencia.
- Despliegue local en hardware consumer mediante NVFP4 o INT4, con drafter DFlash-2 para acelerar la decodificacion especulativa en entornos de escritorio.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (meta-models/Muse-Glimmer-1.5-30B) |
|---|---|---|
| Refusals | 24/100 | 33/100 |
| KL divergence | 0,0020 | 0 (por definicion) |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB de pesos (~29,78B x 2 bytes), mas KV cache. No cabe en GPUs consumer de 24 GB en BF16.
- Versiones cuantizadas: NVFP4 (para Blackwell) e INT4w/INT8a (para hardware con soporte INT8 nativo como Apple M5+, NVIDIA pre-Blackwell, GPU AMD/Intel y CPUs). El tamano del repo del Hub es de 59,6 GB, correspondiente al BF16.
- GPU recomendadas: NVIDIA Blackwell (NVFP4 nativo), H100/A100 para despliegue BF16; RTX 4090/consumer solo con cuantizacion agresiva.
- Opciones de despliegue: transformers (biblioteca declarada), esquemas compatibles con endpoints; soporte nativo en motores upstream anunciado como pendiente segun la model card (guia de "getting started" temporal).
- Latencia y throughput estimados: no disponibles. La model card menciona aceleracion por decodificacion especulativa con drafters DFlash-2 (~2,8B, 5 capas, W4A16) y QAD, pero no publica cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (original) | ~29,6B (incl. 1,8B vision) | 1M+ | texto+imagen+video -> texto | Apache 2.0 | 33/100 rechazos, KL 0 por definicion |
| Muse-Glimmer-1.5-30B-heretic (este) | ~29,78B (Hub) | 1M+ | texto+imagen+video -> texto | Apache 2.0 | 24/100 rechazos, KL 0,0020 |
| Muse Glimmer 1.0 | no disponible | no disponible | no disponible | no disponible | Arquitectura base de la que deriva 1.5 |
| DFlash-2 drafter (componente) | ~2,8B, 5 capas | N/A | N/A | no disponible | Drafter de decodificacion especulativa, no modelo autonomo |

No se dispone de datos de otros modelos de la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado/decensored: la reduccion de rechazos implica menor adherencia a politicas de seguridad del modelo base; puede generar contenido sensible que el original declinaria. No recomendado para despliegues produccion sin capas de moderacion adicionales.
- Divergencia KL de 0,0020 frente al original: pequena pero no nula; puede haber deterioro sutil en tareas que el modelo base resolvia correctamente.
- La ablacion afecta a las capas 25-52, que corresponden a capas profundas; el impacto exacto sobre tareas especificas no esta documentado.
- Riesgo de alucinacion inherente a los LLM; no se ha publicado una evaluacion especifica de alucinacion.
- Idiomas soportados no especificados en la model card; no se garantiza un rendimiento uniforme en castellano.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es de Meta y la variante heretic es de terceros; conviene revisar los terminos del modelo base.
- La model card indica que el soporte nativo en motores upstream aun no esta disponible y ofrece una guia temporal para ejecucion.
- El modelo no ha sido validado en el Hub (0 descargas, 0 likes en el momento de la consulta); calidad del proceso de ablacion verificable solo mediante el directorio `reproduce`.

## Enlaces

- Repositorio del modelo: https://huggingface.co/sh0ck0r/Muse-Glimmer-1.5-30B-heretic
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Heretic (proyecto de ablacion): https://heretic-project.org
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Paper sobre cuantizacion de KV cache: https://arxiv.org/abs/2609.19969
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Blog sobre quantization-aware training (NVIDIA): https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
