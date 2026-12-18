# staccs/Qwen4-35B-A3B-Uncensored-GGUF-Qwencoin

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-Qwencoin es una recopilación de cuantizaciones GGUF publicada por el usuario staccs sobre el modelo base Qwen/Qwen4-35B-A3B, una variante de arquitectura Mixture-of-Experts (MoE) de la familia Qwen4MoeForConditionalGeneration. El repositorio se presenta como un "open bake" en estado abierto: según la propia model card, la construcción de circuitos no está verificada y varias comprobaciones de conformidad figuran como pendientes o fallidas.

El modelo base ha sido sometido a un proceso de "abliteration" (eliminación de capas de rechazo) por parte de AtomicChat antes de la cuantización, lo que da lugar a una versión sin censura orientada a conversación y tareas de imagen-texto. El repositorio ofrece ocho tipos de cuantización (desde IQ2_XXS hasta Q8_0) compatibles con llama.cpp, con tamaños que van de 21,55 GiB a 55,87 GiB de pesos.

Su relevancia radica en que permite ejecutar un modelo MoE de gran tamaño en hardware de consumo y estaciones de trabajo con 24, 36 o 128 GB de memoria, aunque la documentación del autor advierte explícitamente de que el estado del "bake" no está cerrado y de que no se han generado tokens desde ningún checkpoint en los loaders alternativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE, `model_type: qwen4_moe`) |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 315,2 GB); el modelo base en safetensors |

Tabla de tamaños por cuantización (según la model card):

| Cuantizacion | Pesos (GiB) | Total (GiB) | 24 GB | 36 GB | 128 GB Strix Halo |
|---|---:|---:|:-:|:-:|:-:|
| IQ2_XXS | 21,55 | 21,71 | si | si | si |
| IQ2_XS | 22,57 | 22,72 | no | si | si |
| IQ3_S | 28,95 | 29,11 | no | si | si |
| IQ4_XS | 33,00 | 33,15 | no | si | si |
| Q4_K_M | 35,93 | 36,08 | no | no | si |
| Q5_K_M | 40,65 | 40,81 | no | no | si |
| Q6_K | 50,42 | 50,58 | no | no | si |
| Q8_0 | 55,87 | 56,03 | no | no | si |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Qwen4MoeForConditionalGeneration, una arquitectura Mixture-of-Experts con router aprendido. La model card indica que el checkpoint base es Qwen/Qwen4-35B-A3B, sobre el que AtomicChat aplicó abliteration y staccs realizó la cuantización con imatrix. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

El repositorio se describe como un "open bake" con circuitos en estado pendiente. La model card especifica que la construcción no ha superado la puerta de verificación: la fila `forward-reads-circuit` figura como fallida, `stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` están pendientes, y solo `card` pasa. El autor indica que el checkpoint no tiene mapa de pesos y que no se ha ejecutado `from_pretrained` completo. La familia se construye sobre `safetensors` en el modelo base, y el repositorio GGUF se distribuye para llama.cpp (builds HIP, Vulkan y Metal), con soporte nativo de qwen4 a partir de llama.cpp >= b12971 (PR #33626). Los loaders para ROCm, MLX y MPS están en pull requests abiertos y, según el autor, no se ha generado ningún token desde ningún checkpoint.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `image-text-to-text`).
- Capacidades de imagen-texto según el pipeline declarado, aunque no se detallan tareas concretas de visión.
- Modo "uncensored" mediante abliteration, orientado a respuestas sin las capas de rechazo del modelo base.
- Compatibilidad con llama.cpp y con endpoints compatibles (`endpoints_compatible`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada; la model card señala que no se detecta plantilla de chat nativa ni "tool slot" upstream.
- Capacidades multilingües: no disponible.
- Modo de razonamiento o "thinking mode": no disponible.

## Casos de uso

- Ejecución local en estaciones de trabajo: con cuantizaciones IQ2_XXS a IQ4_XS el modelo cabe en GPUs de 24 o 36 GB, lo que permite desplegarlo en hardware de escritorio mediante llama.cpp sin depender de la nube.
- Despliegue en Strix Halo (128 GB): las cuantizaciones Q4_K_M a Q8_0 caben en equipos con 128 GB de memoria unificada, adecuado para prototipado y pruebas de inferencia de mayor precisión.
- Investigación sobre abliteration: el repositorio permite comparar el comportamiento del modelo base frente a la variante sin censura en tareas de generación abierta.
- Evaluación de cuantizaciones: la disponibilidad de ocho tipos de cuantización con tamaños documentados facilita estudios de degradación de calidad frente a memoria empleada.
- Integración en pipelines con llama.cpp: el soporte nativo de qwen4 en llama.cpp >= b12971 permite servir el modelo con builds HIP, Vulkan o Metal en entornos de producción experimentales.
- Conversación multimodal experimental: el pipeline `image-text-to-text` sugiere uso en diálogo con entrada de imagen, aunque la model card no valida esta capacidad en el checkpoint cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni similares, y advierte de que el estado de la puerta de verificación no permite afirmar que el checkpoint ejecute los circuitos declarados.

## Requisitos de hardware

- VRAM estimada para inferencia: 21,71 GiB (IQ2_XXS) hasta 56,03 GiB (Q8_0) en memoria total, según la tabla de la model card.
- GPU de 24 GB: solo IQ2_XXS cabe (21,71 GiB totales).
- GPU de 36 GB: caben IQ2_XXS, IQ2_XS, IQ3_S e IQ4_XS.
- Strix Halo de 128 GB: caben todas las cuantizaciones, incluidas Q4_K_M, Q5_K_M, Q6_K y Q8_0.
- Opciones de despliegue: llama.cpp con builds HIP, Vulkan y Metal (soporte nativo qwen4 desde >= b12971, PR #33626). Los loaders ROCm, MLX y MPS están en pull requests abiertos y sin tokens generados según el autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF-Qwencoin | 56,4 B totales (MoE) | no disponible | apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,4 B totales (MoE) | no disponible | apache-2.0 | safetensors en Hugging Face |
| Otras cuantizaciones GGUF del mismo base | 56,4 B totales | no disponible | apache-2.0 | no disponible |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- La model card declara el "bake" en estado abierto: `forward-reads-circuit` falla y varias comprobaciones de conformidad están pendientes; el autor retira afirmaciones previas sobre circuitos presentes en los pesos.
- El checkpoint no tiene mapa de pesos y no se ha ejecutado `from_pretrained` completo según el autor; no hay evidencia de que la construcción produzca tensores ejecutables.
- No se detecta plantilla de chat nativa ni "tool slot" upstream, lo que limita el uso conversacional y de herramientas sin configuración adicional.
- La abliteration puede degradar la calidad del modelo base y aumentar la probabilidad de respuestas inapropiadas o alucinaciones; no hay benchmarks que cuantifiquen el efecto.
- Licencia apache-2.0 en el repositorio, pero el uso comercial debe verificar también las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Idiomas soportados no documentados.
- Los loaders ROCm, MLX y MPS están en pull requests abiertos y, según el autor, no han generado tokens desde ningún checkpoint.
- El repositorio incluye un archivo `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, según la model card.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-Uncensored-GGUF-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pull requests de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Sitio del autor: https://fullstacc.fun
- Los resultados de búsqueda web sobre "STACCS" corresponden a un juego de cartas y no guardan relación con este modelo.
