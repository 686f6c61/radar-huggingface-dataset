# Xylolabs/Ling-3.0-tiny-MLX-6bit

## Resumen

Ling-3.0-tiny-MLX-6bit es una cuantizacion en 6 bits del modelo inclusionAI/Ling-3.0-tiny, publicada por Xylolabs en formato MLX para ejecucion en Apple Silicon a traves de mlx-lm. El modelo original es un MoE hibrido de razonamiento con 7,9B parametros totales y 1,3B parametros activos por token, disenado para despliegue local en MacBook, Mac mini y dispositivos como NVIDIA DGX Spark sin necesidad de GPU de centro de datos.

La cuantizacion de Xylolabs aplica un mapa de precision mixta: mantiene en BF16/FP32 (sin perdida) las proyecciones `embed_q` y `unembed_out` de capas concretas, aplica 8 bits afines (group_size=64) a `lm_head`, MLPs de la primera capa, atencion no `embed_q`/`unembed_out` y `shared_experts`, y 6 bits afines (group_size=64) a `word_embeddings` y a las proyecciones `gate`, `up` y `down` de `switch_mlp` en las 23 capas de 128 expertos. El resultado es un checkpoint de 6,607 GB que conserva una divergencia KL muy baja frente a BF16 (KL de 0,016817 en WikiText-2 y 94,14% de acuerdo top-1).

Es relevante para desarrolladores que quieran ejecutar un modelo de razonamiento y uso agentico de factura reciente en hardware de consumo Apple con licencia MIT, obteniendo un ahorro de ~25% de tamano frente a la variante de 8 bits con una degradacion marginal en calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid linear attention: bloques 3:1 KDA (Kimi Delta Attention) y MLA (Multi-Head Latent Attention), con FFN MoE disperso de 128 expertos ruteados + 1 compartido |
| Parametros totales | 7,9B (modelo base); el recuento de parametros de la cuantizacion no esta verificado |
| Parametros activos | 1,3B por token (modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona validacion a 8K de contexto, sin declarar maximo) |
| Tipos de cuantizacion | 6-bit affine (group_size=64) en embeddings y `switch_mlp`; 8-bit affine (group_size=64) en el resto; BF16/FP32 sin perdida en `embed_q`/`unembed_out` de capas 3, 7, 11, 15, 19, 23 y en normas/convs del modelo base |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), checkpoint de 6,607 GB; libreria `mlx` |
| Modelo base | inclusionAI/Ling-3.0-tiny (`9a98e35fe1c9`) |
| Tamano del repositorio | 6,6 GB |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-tiny combina una atencion lineal hibrida con una pila alternada de 3 capas de KDA (Kimi Delta Attention) seguidas de 1 capa de MLA por cada bloque de 4 capas. Esta disposicion apila 6 bloques en total (24 capas si se cuenta por la referencia a `layers.{3,7,11,15,19,23}`), reduciendo el coste de modelado de contexto largo frente a atencion cuadratica completa. La FFN es un MoE disperso con 128 expertos ruteados mas 1 experto compartido, que activa 8 expertos ruteados y 1 compartido por token, lo que explica los 1,3B de parametros activos sobre 7,9B totales.

Ademas del pipeline de entrenamiento del modelo base, la cuantizacion realizada por Xylolabs introduce una innovacion tecnica a nivel de checkpoint: un mapa de precision por grupo de capas (`precision map`) que evita cuantizar a 6 bits las proyecciones de atencion `embed_q`/`unembed_out` de capas seleccionadas, manteniendolas en BF16/FP32. Esta decision preserva la fidelidad de las representaciones de atencion critica y se traduce en un acuerdo top-1 del 96,29% en la evaluacion de chat frente a BF16 en mlx-lm 0.32.2. No se han publicado detalles sobre tokens de entrenamiento, composicion del dataset, RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y respuesta conversacional multi-turno.
- Razonamiento hibrido: la model card describe soporte de respuestas rapidas y razonamiento multi-paso en un mismo modelo, con modo de pensamiento configurable por peticion mediante el parametro `enable_thinking`.
- Capacidades agenticas: la model card indica rendimiento equilibrado en tareas generales de agente.
- Generacion de codigo y ejecucion asistida en flujos de desarrollo.
- Razonamiento matematico y cientifico.
- Seguimiento de instrucciones.
- Soporte de contexto largo eficiente gracias a la atencion lineal KDA+MLA (validado a 8K en el modelo base).
- La model card no menciona tool calling/function calling explicito, ni vision ni audio.

## Casos de uso

- Agentes de codigo locales: el modelo puede actuar como backend de un agente de programacion en Apple Silicon o DGX Spark usando mlx-lm, sin enviar codigo a terceros, gracias a la licencia MIT y al bajo consumo de memoria (~8,34 GiB pico del modelo base en FP8 a 8K).
- Asistentes conversacionales embebidos en un Mac mini: el reducido consumo (1,3B parametros activos por token) permite servir conversaciones multi-turno a latencia baja (~86-90 tok/s en M4 Pro en FP8) en hardware domestico.
- Razonamiento matematico asistido en local: el modo `enable_thinking` permite generar cadenas de razonamiento en un mismo modelo para ejercicios y comprobaciones cientificas sin depender de una GPU dedicada.
- Automatizacion de agentes multi-paso en flujos de trabajo personales: tareas como resumen, clasificacion y planificacion encadenadas donde el coste por token importa y el hardware es limitado.
- Prototipado de pipelines sobre Apple Silicon: desarrolladores que trabajan en mac y necesitan ejecutar un LLM habilitado para agentes en M1/M2/M3/M4 sin cambiar de plataforma.
- Evaluacion comparativa de cuantizaciones: dado que Xylolabs publica variantes 4-bit, 6-bit y 8-bit con metricas de divergencia KL y acuerdo top-1, este checkpoint sirve como referencia para calibrar la precision optima de despliegue.
- Servicio de asistente de documentacion o soporte local: con ventana de 8K validada, gestiona conversaciones y consultas sobre documentacion corporativa sin salir del dispositivo.

## Benchmarks y rendimiento

Metricas publicadas por Xylolabs evaluando la cuantizacion frente a BF16 con mlx-lm 0.32.2 (ventanas de 80x512 en WikiText-2, 37x512 en chat y 40x512 en prosa retenida):

| Variante | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,607 | 0,016817 | 94,14% | 0,008599 | 96,29% | 0,012662 | 94,72% | 6/7 |
| Xylolabs MLX 8-bit | 8,868 | 0,011073 | 95,44% | 0,005724 | 96,97% | 0,008039 | 95,87% | 6/7 |
| Xylolabs MLX 4-bit | 5,521 | 0,061203 | 89,65% | 0,027711 | 93,25% | 0,038613 | 90,60% | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion en la informacion disponible. Las cifras de throughput mencionadas corresponden al modelo base en FP8: aproximadamente 100-105 tokens/s en NVIDIA DGX Spark y 86-90 tokens/s en un M4 Pro, con ~8,34 GiB de memoria pico a 8K de contexto.

## Requisitos de hardware

- Tamano del checkpoint: 6,607 GB (0,016 bits extra en proyecciones BF16/FP32). En Apple Silicon unificado, los 8 GB recomendados de memoria unificada serian insuficientes para 6,6 GB + KV cache; se recomienda 16 GB o mas en MacBook/Mac mini.
- GPU recomendadas para Mac: cualquier Apple Silicon con memoria unificada >= 16 GB (M1/M2/M3/M4, incluidos M4 Pro). La model card valida el modelo base en MacBook y Mac mini.
- GPU NVIDIA: la cuantizacion MLX es especifica de Apple MLX; en NVIDIA se recomienda usar los pesos BF16/FP8/INT4 del modelo base, validados en DGX Spark.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/Ling-3.0-tiny-MLX-6bit --prompt "Hello"`). Para otros stacks (vLLM, llama.cpp, Ollama, TGI) seria necesario usar el modelo base, ya que este checkpoint es MLX y safetensors.
- Latencia y throughput: no disponibles especificamente para esta cuantizacion; las cifras del modelo base en FP8 (~100-105 tok/s en DGX Spark y 86-90 tok/s en M4 Pro) sirven como referencia orientativa.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.0-tiny-MLX-6bit | 7,9B (base) | 1,3B | 8K validado (max no disponible) | MIT | Hugging Face, libreria mlx |
| Xylolabs/Ling-3.0-tiny-MLX-8bit | 7,9B (base) | 1,3B | 8K validado | MIT | Hugging Face, 8,868 GB |
| Xylolabs/Ling-3.0-tiny-MLX-4bit | 7,9B (base) | 1,3B | 8K validado | MIT | Hugging Face, 5,521 GB |
| inclusionAI/Ling-3.0-tiny (BF16/FP8/INT4) | 7,9B | 1,3B | 8K validado | MIT | Hugging Face, ModelScope, OpenRouter |

No se han identificado en la informacion proporcionada modelos de otras familias con los que comparar rendimiento de forma directa; las alternativas descritas son las variantes de cuantizacion del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce degradacion medible frente a BF16: acuerdo top-1 del 94,14% en WikiText-2 y del 94,72% en prosa retenida, con KL no nulos en todas las evaluaciones. Para tareas sensibles a fidelidad de texto se recomienda la variante 8-bit.
- El checkpoint esta disenado especificamente para MLX; no es directamente utilizable en vLLM, llama.cpp, Ollama ni TGI sin reconversion.
- No se especifica en la informacion disponible la longitud maxima de contexto; la cifra 8K corresponde a una validacion de memoria y no necesariamente al limite arquitectonico.
- No se proporciona listado de idiomas soportados; el modelo base es de origen inclusionAI (China) y el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; como cualquier LLM de 7,9B totales y 1,3B activos, su fiabilidad factual es inferior a modelos de mayor capacidad.
- Aunque la licencia MIT permite uso comercial, la model card original incluye la marca inclusionAI y recomienda revisar los terminos del modelo base antes de redistribucion en producto.
- No se ha verificado el contenido del repositorio fuera del checkpoint y metadatos (descargas 461, 0 likes, creado en diciembre de 2026 y actualizado el 26 de diciembre de 2026).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-6bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Variante 8-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.0-tiny-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- inclusionAI en ModelScope: https://modelscope.cn/organization/inclusionAI
- Ling-3.0-tiny en OpenRouter: https://openrouter.ai/inclusionai/ling-3.0-tiny:free
