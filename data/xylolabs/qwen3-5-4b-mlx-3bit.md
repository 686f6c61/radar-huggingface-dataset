# Xylolabs/Qwen3.5-4B-MLX-3bit

## Resumen

Qwen3.5-4B-MLX-3bit es una cuantizacion de 3 bits en formato MLX affine del modelo Qwen/Qwen3.5-4B, publicada por Xylolabs para ejecucion en Apple Silicon con memoria limitada. El modelo base Qwen3.5-4B es un modelo causal de lenguaje con encoder de vision, de 4B parametros, desarrollado por Qwen (Alibaba), con arquitectura hibrida que combina Gated Delta Networks (atencion lineal) y atencion con compuertas, mas un FFN denso y entrenamiento con multi-token prediction (MTP). La cuantizacion emplea OBS/GPTQ con precision mixta y un mapa de precision especifico por tipo de capa, ocupando 2,389 GB con 4,28 bits por peso.

El interes de esta ficha es doble: por un lado, documenta una alternativa practica para ejecutar un modelo de 4B con capacidades multimodales y de agentes en portatiles y equipos de escritorio con chip Apple; por otro, muestra un caso de cuantizacion agresiva (3 bits) donde la perdida de fidelidad respecto al BF16 es medible y sustancial, lo que obliga a evaluar el compromiso entre tamano y calidad antes de usarlo en produccion.

El modelo base declara soporte para 201 idiomas y dialectos, vision unificada con fusion temprana, y arquitectura hibrida orientada a inferencia de alto rendimiento. Esta variante MLX conserva la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con encoder de vision; hibrida: Gated DeltaNet (atencion lineal) + Gated Attention + FFN denso; layout 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no disponible (no es MoE en la version 4B; la familia Qwen3.5 usa MoE disperso en otros tamanos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit MLX affine con precision mixta (grupo 64, OBS/GPTQ); embeddings y LM head en 6-bit affine; RMSNorms en BF16; atencion y capas sensibles iniciales/finales en 4-bit/3-bit mixto |
| Idiomas soportados | 201 idiomas y dialectos (segun el modelo base); no se detalla lista en esta variante |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

Datos adicionales de arquitectura del modelo base: dimension oculta 2560, 32 capas, embedding de tokens 248320 (padded), dimension intermedia del FFN 9216, Gated DeltaNet con 32 cabezas lineales para V y 16 para QK (dimension 128), Gated Attention con 16 cabezas Q y 4 KV (dimension 256, RoPE 64), LM output atado al embedding. Tamano del repo: 2,4 GB.

## Arquitectura y entrenamiento

El modelo base combina dos mecanismos de atencion en un patron repetido ocho veces: tres bloques de Gated DeltaNet (atencion lineal con estado recurrente) seguidos de un bloque de Gated Attention clasica con RoPE. Este diseno busca reducir el coste de atencion en secuencias largas manteniendo la capacidad de recuperacion de informacion de la atencion estandar. El FFN es denso, con dimension intermedia 9216, y el modelo se entrena con multi-token prediction (MTP), lo que permite decodificacion especulativa nativa.

El modelo base se entrena en dos fases (pre-entrenamiento y post-entrenamiento) con fusion temprana de tokens multimodales, de modo que el encoder de vision se integra desde el inicio del entrenamiento en lugar de anadirse como adaptador posterior. Qwen declara entrenamiento de RL escalado a entornos con millones de agentes y distribuciones de tareas progresivamente complejas, ademas de una infraestructura de entrenamiento multimodal con eficiencia cercana al 100 % respecto a texto solo. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

La cuantizacion de Xylolabs aplica OBS/GPTQ sobre el checkpoint BF16 fijado en el commit `851bf6e806ef`, con un mapa de precision que protege embeddings, LM head y normalizaciones, y degrada las proyecciones MLP a 3 bits. La evaluacion reportada mide divergencia KL y acuerdo top-1 frente al BF16 con `step=1024`.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento, codigo, matematicas y comprension visual segun las capacidades declaradas del modelo base Qwen3.5-4B.
- Vision: el modelo base incluye encoder de vision con fusion temprana; la cuantizacion MLX cubre los pesos del modelo, aunque no se detalla en la model card si el encoder de vision se cuantiza con el mismo esquema.
- Soporte multilingue amplio: 201 idiomas y dialectos declarados en el modelo base.
- Capacidades de agente y razonamiento multi-paso, respaldadas por el entrenamiento de RL del modelo base en entornos de agentes.
- Decodificacion especulativa mediante MTP, activable con `mtp_enabled = true` en oMLX >= 0.8.6rc1.
- Etiquetas think: el modelo base Qwen3.5 emplea modo de razonamiento con etiquetas think; no se detalla en esta variante si se conservan.
- Tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: con 2,389 GB de pesos, el modelo cabe en equipos Apple Silicon de 8 GB o 16 GB junto con la cache KV, permitiendo ejecutar un modelo de 4B con capacidades multimodales sin GPU dedicada.
- Prototipado de agentes en portatil: el modelo base esta entrenado con RL en entornos de agentes y soporta MTP para acelerar la generacion; en oMLX se puede activar la decodificacion especulativa para reducir latencia en bucles de razonamiento multi-paso.
- Asistentes conversacionales multilingues: los 201 idiomas del modelo base permiten desplegar un chatbot en varios idiomas con un unico checkpoint de 2,4 GB, util en entornos donde no se dispone de infraestructura cloud.
- Procesamiento de documentos con componentes visuales: al heredar el encoder de vision del modelo base, puede usarse para extraccion y resumen de informacion en imagenes o capturas, siempre que se valide la calidad tras la cuantizacion de 3 bits.
- Generacion de codigo asistida en editor local: integrable via `mlx-lm` u oMLX para autocompletado y explicacion de codigo en un flujo de desarrollo sin conexion.
- Evaluacion comparativa de cuantizaciones: el repo publica metricas KL y top-1 frente al BF16 y enlaza BENCHMARKS.md con rivales de la comunidad y baselines RTN, lo que lo convierte en un punto de referencia para estudiar el impacto de 3 bits en modelos hibridos.
- Educacion e investigacion: permite experimentar con arquitecturas hibridas (Gated DeltaNet + atencion) y con MTP en hardware de consumo, sin necesidad de GPUs de datacenter.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a Qwen/Qwen3.5-4B BF16 (`step=1024`), publicadas por el autor:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,610 | 0,001834 | 97,71 | 0,000964 | 98,19 | no disponible |
| Xylolabs MLX 6-bit | 3,718 | 0,002671 | 97,22 | 0,002062 | 97,76 | 6/7 |
| Xylolabs MLX 4-bit | 2,556 | 0,036317 | 89,99 | 0,041188 | 90,05 | no disponible |
| Xylolabs MLX 3-bit | 2,389 | 0,095749 | 85,72 | 0,097673 | 85,25 | 6/7 |

Interpretacion: el salto de 4 a 3 bits multiplica por aproximadamente 2,6 la divergencia KL en WikiText-2 (0,036 a 0,096) y reduce el acuerdo top-1 del 90 % al 85,7 %. La diferencia de tamano entre 4 y 3 bits es de solo 167 MB, por lo que el 3-bit solo se justifica en escenarios de memoria muy ajustada, tal como indica el propio autor. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,389 GB de pesos en 3 bits; con cache KV y overhead de runtime, el consumo practico se situa por encima de 3 GB, apto para equipos Apple Silicon de 8 GB en adelante.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada; el formato MLX no esta pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada; no es ejecutable en GPUs consumer NVIDIA con este formato.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), oMLX >= 0.8.6rc1 con `mtp_enabled = true` para decodificacion especulativa, y descarga via `hf download`. No es compatible con vLLM, TGI ni llama.cpp en este formato; para esos runtimes habria que usar el checkpoint original en Transformers.
- Latencia y throughput: no disponible; no se publican mediciones de tokens por segundo en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-4B-MLX-3bit | 4B | no disponible | 3-bit MLX affine, 2,389 GB | Apache 2.0 | Hugging Face, MLX |
| Xylolabs Qwen3.5-4B-MLX-4bit | 4B | no disponible | 4-bit MLX affine, 2,556 GB | Apache 2.0 | Hugging Face, MLX |
| Xylolabs Qwen3.5-4B-MLX-6bit | 4B | no disponible | 6-bit MLX affine, 3,718 GB | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3.5-4B (BF16) | 4B | no disponible | BF16, Transformers | Apache 2.0 | Hugging Face, vLLM, SGLang, KTransformers |

Dentro de la misma familia de cuantizaciones, el 3-bit ofrece el menor tamano (2,389 GB) a costa de una caida notable de fidelidad (KL 0,096 frente a 0,036 en 4-bit y 0,0018 en 8-bit). Frente al BF16 original, el 3-bit es la opcion mas agresiva y solo recomendable cuando la memoria es el cuello de botella. No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible: el acuerdo top-1 con el BF16 cae al 85,72 % en WikiText-2 y al 85,25 % en held-out; la divergencia KL de 0,096 es aproximadamente 50 veces mayor que la del 8-bit.
- El ahorro frente al 4-bit es minimo (167 MB) para una degradacion sustancial, por lo que en la mayoria de casos el 4-bit es una eleccion mas equilibrada.
- Riesgo de alucinacion incrementado por la cuantizacion agresiva, especialmente en tareas de razonamiento y codigo donde pequenos errores de pesos se amplifican.
- La model card no detalla el tratamiento del encoder de vision tras la cuantizacion; conviene validar tareas multimodales antes de usarlo en produccion.
- No se especifica la longitud de contexto soportada en esta variante; el modelo base emplea atencion lineal y atencion con compuertas, pero no hay cifra publicada aqui.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar las condiciones del modelo base Qwen3.5-4B por si existen terminos adicionales.
- El formato MLX limita el despliegue a ecosistema Apple; no es portable a servidores NVIDIA sin reconvertir.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir VRAM; la referencia de tamano es el peso real de 2,389 GB.
- No hay mediciones de latencia ni throughput publicadas, por lo que no se puede garantizar un rendimiento concreto en produccion.
- El modelo se publico en diciembre de 2026 y tiene 517 descargas y 0 likes; el soporte de la comunidad es reducido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: referenciado en la model card, no se proporciona URL directa en la informacion disponible.
