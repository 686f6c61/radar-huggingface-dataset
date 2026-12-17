# Xylolabs/Qwen2.5-14B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-NVFP4 es una versión cuantizada en formato NVFP4 (W4A16) del modelo Qwen/Qwen2.5-14B-Instruct, publicada por Xylolabs. El modelo base es un transformer decoder-only de Qwen con 14.000 millones de parámetros, orientado a generación de texto conversacional y tareas de instrucciones. La cuantización se ha realizado con ModelOpt en el esquema W4A16_NVFP4, manteniendo en BF16 las capas de embedding (`embed_tokens`), la cabeza de salida (`lm_head`) y las layer norms, con un peso total de 10,548 GB repartido en 3 shards.

La relevancia de esta ficha radica en que ofrece una alternativa de menor huella de memoria para desplegar Qwen2.5-14B-Instruct en hardware NVIDIA compatible con FP4, con métricas de degradación publicadas frente al modelo en BF16 (KL y top-1 en WikiText-2, chat y texto reservado). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen2.5-14B-Instruct) |
| Parametros totales | 14B (modelo base; recuento sin verificar en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 W4A16 (ModelOpt), con `embed_tokens`, `lm_head` y layer norms en BF16; tag 8-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards, 10,548 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint Qwen/Qwen2.5-14B-Instruct (revisión `cf98f3b3bbb457ad9e2bb7baf9a0125b6b88caa8`). La arquitectura subyacente es la de Qwen2.5, un transformer decoder-only con atención por grupos (GQA) y RoPE, entrenado por Qwen para instrucciones y conversación. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica de esta publicación es la cuantización NVFP4 con ModelOpt en el esquema W4A16_NVFP4: pesos en 4 bits con escalas de punto flotante y activaciones en 16 bits, dejando en BF16 las capas sensibles (embeddings, `lm_head` y layer norms). El autor publica métricas de fidelidad frente al modelo BF16 medidas en NVIDIA H200 con PyTorch y `transformers 5.27.0`: KL de 0,062670 y top-1 del 91,50 % en WikiText-2; KL de 0,069258 y top-1 del 92,63 % en chat; KL de 0,018111 y top-1 del 94,63 % en texto reservado; y una comprobación de respuestas de 32/33 frente a 32/33 en BF16.

## Capacidades

- Generación de texto y conversación multi-turno en el estilo instructivo de Qwen2.5.
- Razonamiento y resolución de problemas de matemáticas y lógica (capacidades heredadas del modelo base).
- Generación y comprensión de código (capacidades heredadas del modelo base).
- Soporte de tool calling y function calling (heredado de Qwen2.5-Instruct).
- Capacidades multilingües (heredadas del modelo base; el listado concreto de idiomas no está disponible en esta ficha).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con el estilo instructivo de Qwen2.5; la ventana de contexto concreta no está disponible en esta ficha y debe consultarse en la model card del modelo base.
- Generación de código en producción: al heredar el soporte de tool calling de Qwen2.5-Instruct, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o documentación técnica.
- Asistentes de razonamiento y matemáticas: el modelo base de 14B ofrece un equilibrio entre capacidad de razonamiento y coste de despliegue, adecuado para tutoría o resolución de problemas paso a paso.
- Despliegue en infraestructura NVIDIA con FP4: al estar cuantizado en NVFP4 (W4A16), reduce la huella de memoria frente al BF16 y permite servir el modelo en GPUs con soporte de FP4, como H200, con las métricas de degradación publicadas.
- Prototipado y evaluación de cuantizaciones: útil para equipos que comparan la fidelidad de NVFP4 frente a BF16 usando las métricas KL y top-1 publicadas en BENCHMARKS.md.
- Servicio de generación de texto vía TGI o endpoints compatibles: el tag `text-generation-inference` y `endpoints_compatible` indica compatibilidad con infraestructura de serving estándar.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización NVFP4 frente a BF16, medidas en NVIDIA H200 (PyTorch, `transformers 5.27.0`, W4A16):

| Metrica | Xylolabs NVFP4 | BF16 (referencia) |
|---|---:|---:|
| Tamano | 10,548 GB | no disponible |
| WikiText-2 KL | 0,062670 | no disponible |
| WikiText-2 top-1 | 91,50 % | no disponible |
| Chat KL | 0,069258 | no disponible |
| Chat top-1 | 92,63 % | no disponible |
| Held-out KL | 0,018111 | no disponible |
| Held-out top-1 | 94,63 % | no disponible |
| Answer check | 32/33 | 32/33 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta versión cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 10,548 GB en pesos NVFP4; a ello hay que sumar overhead de activaciones y KV cache, no cuantificado en la información disponible.
- GPU recomendadas: NVIDIA H200 (donde se midieron las métricas de precisión); se requiere hardware con soporte de FP4 para aprovechar el formato NVFP4.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; el formato NVFP4 no es estándar en GPUs de consumo actuales.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference y endpoints compatibles según los tags del repo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-NVFP4 | 14B (base) | no disponible | NVFP4 W4A16 | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct | 14B | no disponible en esta ficha | BF16 (original) | apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen2.5-14B-Instruct (GGUF, AWQ, GPTQ) | 14B | no disponible | 4/8 bits | apache-2.0 | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a la versión cuantizada; no se dispone de datos de rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce una degradación medible frente a BF16: KL de 0,062670 en WikiText-2 y top-1 del 91,50 %, por lo que no es equivalente bit a bit al modelo original.
- El formato NVFP4 requiere hardware NVIDIA con soporte de FP4; no es portable a GPUs sin esa capacidad.
- El recuento de parámetros del repo no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Riesgo de alucinación heredado del modelo base Qwen2.5-14B-Instruct; no se documentan mitigaciones específicas en esta versión.
- Sesgos conocidos del modelo base no documentados en la información proporcionada.
- La lista de idiomas soportados no está disponible en esta ficha; debe consultarse la model card del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar LICENSE y NOTICE del repo.
- El modelo tiene 70 descargas y 0 likes en el momento de la consulta; es una publicación reciente con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
