# Xylolabs/Qwen3-4B-MLX-3bit

## Resumen

Qwen3-4B-MLX-3bit es una cuantización de 3 bits en formato MLX affine del modelo Qwen3-4B de Alibaba Qwen, publicada por Xylolabs para su uso en Apple Silicon con memoria limitada. El modelo base es un transformer causal denso de 4.022 millones de parámetros (3.6B no-embedding), 36 capas y atención GQA con 32 cabezas de consulta y 8 de clave/valor, con una ventana de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN.

El interés de esta variante reside en el método de cuantización: no es un simple round-to-nearest, sino que emplea OBS (Optimal Brain Surgeon) con Hessiano completo en dos pasadas y reconstrucción por bloques, con un mapa de precisión mixta que mantiene embeddings y LM head en 6 bits, capas de atención sensibles en 4/3 bits y proyecciones MLP en 3 bits. El resultado ocupa 2.039 GB (4,05 bits por peso) y conserva un 84,89 % de acuerdo top-1 con el modelo BF16 en WikiText-2, lo que la hace viable para Macs con 8-16 GB de memoria unificada.

Es relevante ahora porque el ecosistema MLX permite ejecutar modelos de razonamiento de 4B en hardware de consumo Apple, y esta ficha documenta con transparencia el coste en fidelidad de bajar de 4 bits por peso, algo poco habitual en cuantizaciones de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA 32Q/8KV |
| Parametros totales | 4.022.468.096 (4.0B); 3.6B no-embedding |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | 3-bit MLX affine mixta (4,05 bpw): MLP a 3-bit, atención 4/3-bit, embeddings y LM head 6-bit, RMSNorm BF16; grupo de 64 |
| Idiomas soportados | no disponible en esta ficha; el modelo base Qwen3 declara 100+ idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 2,1 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B: un decoder transformer denso con 36 capas, normalización RMSNorm, atención con GQA (32 cabezas de consulta, 8 de clave/valor) y activación SwiGLU en las proyecciones MLP. El modelo base se entrenó en dos fases (pretraining y post-training) e incorpora un modo de razonamiento con etiquetas think que puede activarse o desactivarse dentro del mismo modelo. No se dispone de datos sobre el número exacto de tokens de entrenamiento ni sobre la composición del dataset en la información proporcionada.

La innovación de esta publicación es puramente de compresión: Xylolabs aplica OBS con Hessiano completo en dos pasadas y reconstrucción por bloques sobre los pesos del checkpoint fijado (`1cfa9a720891`), y asigna precisión de forma no uniforme según la sensibilidad de cada grupo de capas. Los embeddings y la LM head se mantienen en 6 bits, las proyecciones MLP bajan a 3 bits y las capas de atención y las primeras/últimas capas sensibles usan una mezcla de 4 y 3 bits. Los RMSNorm permanecen en BF16. El autor advierte explícitamente que este formato está pensado para entornos con memoria limitada y que queda por debajo de 4,5 bits por peso.

## Capacidades

- Generación de texto conversacional multi-turno con alineación de preferencias humanas del modelo base.
- Razonamiento explícito en modo thinking (matemáticas, lógica, código) y modo no-thinking para diálogo eficiente, conmutables en el mismo modelo.
- Generación de código y resolución de problemas matemáticos, heredadas de Qwen3.
- Soporte de tool calling y function calling en ambos modos (thinking y no-thinking), orientado a integración con herramientas externas.
- Capacidades de agente y razonamiento multi-paso, según las capacidades declaradas del modelo base.
- Instrucciones multilingües y traducción en más de 100 idiomas y dialectos según la model card de Qwen3 (no verificado en esta cuantización).
- Procesamiento de contexto largo hasta 131.072 tokens mediante YaRN (requiere configuración adicional).
- No incluye visión ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Asistente local en Mac: ejecutar el modelo con `mlx_lm.generate` en un MacBook con 8-16 GB de memoria unificada para tareas de chat y redacción, aprovechando los 2,04 GB de pesos y la ventana de 32K tokens.
- Razonamiento matemático y lógico en local: activar el modo thinking para problemas de varios pasos donde el usuario prefiere no enviar datos a la nube; el coste de fidelidad del 3-bit es aceptable en tareas de formato libre.
- Generación de código en entornos sin GPU dedicada: integrar el modelo en scripts de autocompletado o revisión de código en estaciones de trabajo Apple, con la salvedad de validar la salida por la pérdida de precisión frente a BF16.
- Prototipado de agentes con tool calling: usar el modelo como planificador ligero en un pipeline local que llame a APIs externas, aprovechando el soporte de function calling del modelo base.
- Traducción y atención al cliente multilingüe: desplegar respuestas en varios idiomas en un servidor Mac mini, con contexto suficiente para conversaciones multi-turno de hasta 32K tokens.
- Evaluación de cuantizaciones: servir como referencia práctica para medir la degradación real (KL de 0,157 en WikiText-2) frente a las variantes 4, 6 y 8 bits del mismo autor antes de decidir el formato de producción.
- Filtrado y clasificación de documentos largos: procesar textos de decenas de miles de tokens con YaRN activado para resumen o extracción de entidades en local.

## Benchmarks y rendimiento

Datos de fidelidad publicados por el autor frente a Qwen3-4B en BF16 (KL divergencia menor es mejor; acuerdo top-1 mayor es mejor; `step=1024`):

| Cuantizacion | Tamano (GB) | KL WikiText-2 | Top-1 WikiText-2 (%) | KL held-out | Top-1 held-out (%) | Answer check |
|---|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 8-bit | 4,274 | 0,001937 | 97,88 | 0,001736 | 97,89 | no disponible |
| Xylolabs MLX 6-bit | 3,366 | 0,004043 | 97,16 | 0,003486 | 97,42 | 6/7 |
| Xylolabs MLX 4-bit | 2,318 | 0,060429 | 89,18 | 0,067858 | 88,93 | no disponible |
| Xylolabs MLX 3-bit | 2,039 | 0,157093 | 84,89 | 0,138248 | 85,34 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantización en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 2,039 GB; con overhead de MLX y caché KV para 32K tokens, se recomienda un mínimo de 6-8 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). El formato MLX no es compatible con GPU NVIDIA ni AMD.
- Cabe en cualquier Mac con 8 GB o más de memoria unificada; en modelos de 16 GB o más permite contextos largos con holgura.
- Despliegue: `mlx-lm` (CLI `mlx_lm.generate` y API Python `mlx_lm.generate`). No es compatible con vLLM, TGI, llama.cpp ni Ollama en su formato actual, ya que los pesos son safetensors MLX, no GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del chip Apple concreto y del tamaño de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-MLX-3bit | 4,0B | 32K (131K YaRN) | 3-bit MLX (4,05 bpw) | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs/Qwen3-4B-MLX-4bit | 4,0B | 32K (131K YaRN) | 4-bit MLX | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs/Qwen3-4B-MLX-6bit | 4,0B | 32K (131K YaRN) | 6-bit MLX | Apache 2.0 | Apple Silicon (MLX) |
| Qwen/Qwen3-4B (BF16) | 4,0B | 32K (131K YaRN) | BF16 | Apache 2.0 | GPU/CPU genérica |

La comparativa con alternativas de otros autores (por ejemplo, cuantizaciones GGUF de Qwen3-4B para llama.cpp) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de fidelidad notable: KL de 0,157 y acuerdo top-1 del 84,89 % frente a BF16 en WikiText-2; el propio autor la sitúa por debajo de 4,5 bits por peso y la recomienda solo para entornos con memoria limitada.
- Riesgo de alucinación y degradación en tareas sensibles a precisión (matemáticas exactas, código con sintaxis estricta); conviene validar la salida antes de usarla en producción.
- El modelo base Qwen3 puede entrar en repeticiones sin fin según su model card; se recomienda ajustar los parámetros de muestreo y fijar `presence_penalty` en 1,5.
- El soporte multilingüe de 100+ idiomas corresponde al modelo base y no se ha verificado en esta cuantización de 3 bits.
- Limitación de plataforma: requiere MLX y Apple Silicon; no se puede ejecutar en GPU NVIDIA, AMD ni en la mayoría de servidores Linux sin hardware Apple.
- La ventana de 131.072 tokens requiere activar YaRN manualmente; el contexto nativo es de 32.768 tokens.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad de la cuantización; el mantenimiento del repo depende de Xylolabs.
- Fecha de creación del repo (2026-12-05) y número de descargas bajo (249); no hay validación independiente de los resultados publicados.

## Enlaces

- [Hugging Face: Xylolabs/Qwen3-4B-MLX-3bit](https://huggingface.co/Xylolabs/Qwen3-4B-MLX-3bit)
- [Modelo base: Qwen/Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B)
- [Variante 4-bit](https://huggingface.co/Xylolabs/Qwen3-4B-MLX-4bit)
- [Variante 6-bit](https://huggingface.co/Xylolabs/Qwen3-4B-MLX-6bit)
- [Variante 8-bit](https://huggingface.co/Xylolabs/Qwen3-4B-MLX-8bit)
- [Blog de Qwen3](https://qwenlm.github.io/blog/qwen3/)
- [Repositorio GitHub de Qwen3](https://github.com/QwenLM/Qwen3)
- [Documentación de Qwen](https://qwen.readthedocs.io/en/latest/)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Paper de referencia arXiv:2309.00071](https://arxiv.org/abs/2309.00071)
- [Paper de referencia arXiv:2505.09388](https://arxiv.org/abs/2505.09388)
