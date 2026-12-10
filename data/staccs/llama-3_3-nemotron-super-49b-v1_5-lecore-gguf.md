# staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF del modelo NVIDIA Llama-3.3-Nemotron-Super-49B-v1.5, publicadas por el usuario independiente staccs bajo el paraguas de su proyecto "QwenCoin". No se trata de un modelo nuevo, sino de una conversión de formato del checkpoint original de NVIDIA para su uso con llama.cpp, Ollama y LM Studio. El modelo base es un transformer denso de 49.867 millones de parámetros derivado de Llama-3.3-70B-Instruct mediante poda (pruning) y destilación por NVIDIA, con soporte para razonamiento y modo "thinking".

La relevancia de este repositorio es práctica: ofrece una versión de 19,72 GB (`lecore-mix`) que cabe en GPUs de consumo de 24 GB gracias a una asignación de bits por tensor basada en métricas de daño KL, y una versión estándar `Q4_K_M` de 30,22 GB para equipos con 36 GB o más. El autor reporta un 72,1% en MMLU 5-shot sobre subconjuntos reducidos, con ruido de muestreo estimado de ±2-4 puntos.

Conviene señalar que el repositorio incluye referencias a infraestructura propia del autor (TensorFold, QwenCoin, circuitos Lean 4) cuya verificación es limitada, y que el propio autor reconoce que no se ha generado ningún token desde los checkpoints de TensorFold. La ficha se centra en lo verificable: los ficheros GGUF y su uso con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: NVIDIA Nemotron NAS, derivado de Llama-3.3-70B-Instruct) |
| Parametros totales | 49.867.145.280 (~49,9 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el autor indica que no hay configuración de atención utilizable en el repo ni en el base para dimensionar el KV cache) |
| Tipos de cuantizacion | lecore-mix (mezcla por tensor: Q2_K, Q3_K, Q4_K, Q8_0), Q4_K_M |
| Idiomas soportados | en |
| Licencia | other (NVIDIA Open Model License + Llama 3.3 Community License Agreement) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 49,9 mil millones de parámetros. Según la model card, NVIDIA lo obtuvo a partir de Llama-3.3-70B-Instruct mediante técnicas de Neural Architecture Search (NAS) con poda estructurada, reduciendo el tamaño manteniendo el rendimiento. El autor de la cuantización menciona que el repo requiere soporte `nemotron-nas` en mlx-lm, lo que confirma que la arquitectura no es un Llama estándar.

Este repositorio concreto no entrena nada: solo cuantiza. El fichero `lecore-mix` se genera desde los pesos bf16 originales usando K-quants de llama.cpp, con la anchura de bits de cada tensor asignada según una medición de daño KL (leCore). Algunas anchuras no son múltiplos de 256, por lo que llama.cpp puede recurrir a un tipo compatible para esos tensores. El fichero `Q4_K_M` es una cuantización estándar de llama.cpp. No se dispone de información sobre el dataset de entrenamiento del modelo base, número de tokens, ni si hubo RLHF o DPO en esta información.

## Capacidades

- Generación de texto conversacional en inglés (el modelo base está orientado a instrucciones y diálogo).
- Razonamiento y modo "thinking" heredado del modelo base Nemotron (etiquetas think), aunque no se detalla su funcionamiento en esta ficha.
- Razonamiento matemático y de sentido común, evidenciado por el resultado parcial en MMLU.
- Capacidad multilingüe limitada: el repositorio declara únicamente inglés.
- Soporte de tool calling y function calling: no confirmado en la información disponible para esta cuantización.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 24 GB: el fichero `lecore-mix` (18,37 GiB de pesos) cabe en una RTX 3090 o 4090, permitiendo ejecutar un modelo de ~50 B en local sin cuantización agresiva adicional.
- Asistente de código y razonamiento en entornos aislados: al ejecutarse con llama.cpp u Ollama sin conexión, es adecuado para equipos que no pueden enviar datos a la nube y necesitan un modelo de instrucciones de tamaño medio-grande.
- Prototipado rápido con Ollama o LM Studio: el autor documenta comandos directos (`ollama run hf.co/...`) y búsqueda en el navegador de LM Studio, lo que facilita la evaluación sin configuración manual.
- Evaluación comparativa de cuantizaciones: al ofrecer dos variantes (lecore-mix y Q4_K_M) del mismo base, sirve para medir el impacto de la asignación de bits por tensor frente a una cuantización uniforme en tareas de razonamiento.
- Investigación sobre cuantización selectiva: el enfoque leCore (anchura por tensor según daño KL) es un caso de estudio para quienes investigan técnicas de compresión que preservan calidad.
- Generación de texto en inglés para pipelines de documentación o resumen: con 49,9 B de parámetros y contexto no especificado, es adecuado para tareas de redacción donde la latencia no sea crítica y el idioma sea inglés.
- Uso en Apple Silicon con 36 GB o más: el autor indica que en un Mac de 36 GB el fichero `lecore-mix` es el que cabe, lo que permite ejecución local en hardware de consumo de gama alta.

## Benchmarks y rendimiento

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 72,1% | – | – |

Los datos provienen de lm-eval-harness 0.4.9, ejecutado sobre los pesos desquantizados a bf16 en GPU. MMLU se evaluó sobre las primeras 10 preguntas de cada una de las 57 materias y GSM8K sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, por lo que el autor advierte de un ruido de muestreo de ±2-4 puntos. No se publican resultados de GSM8K para este checkpoint ni cifras de throughput.

## Requisitos de hardware

- VRAM estimada (solo pesos): `lecore-mix` 18,37 GiB; `Q4_K_M` 28,14 GiB.
- El KV cache no se pudo dimensionar según el autor, por lo que el consumo total en inferencia será superior al tamaño de los pesos.
- GPU de 24 GB: solo cabe `lecore-mix` (el autor marca "yes" para 24 GB en ese fichero y "no" para Q4_K_M).
- GPU de 36 GB: caben ambas variantes.
- 128 GB Strix Halo (pool HIP medido de 107,87 GiB): caben ambas.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, A100 40/80 GB, H100, RTX 4090 (24 GB, solo lecore-mix), RTX 3090 (24 GB, solo lecore-mix).
- Despliegue: llama.cpp (builds HIP, Vulkan y Metal), Ollama, LM Studio. TensorFold (ROCm, MLX, MPS) está en PRs abiertos y el autor reconoce que no se ha generado ningún token desde esos checkpoints.
- Latencia y throughput: no publicados ("No throughput numbers are published for this checkpoint").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Formato |
|---|---|---|---|---|---|
| Este repo (lecore-mix) | ~49,9 B | no disponible | 72,1% (subconjunto) | NVIDIA Open Model + Llama 3.3 | GGUF |
| nvidia/Llama-3_3-Nemotron-Super-49B-v1_5 (base) | ~49,9 B | no disponible | no disponible en esta ficha | NVIDIA Open Model + Llama 3.3 | safetensors |
| Llama-3.3-70B-Instruct | 70 B | 128 K (según documentación pública de Meta) | no disponible en esta ficha | Llama 3.3 Community License | safetensors, GGUF |

La comparación con el base es directa: misma arquitectura y licencia, distinto formato y precisión. Frente a Llama-3.3-70B-Instruct, este modelo es aproximadamente un 29% más pequeño en parámetros, lo que reduce los requisitos de VRAM a costa de capacidad potencial. No se dispone de datos de benchmarks del base ni de Llama-3.3-70B-Instruct en la información proporcionada, por lo que no se puede establecer una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- Solo inglés: el repositorio declara `en` como único idioma; no es adecuado para producción en castellano sin evaluación adicional.
- Contexto no documentado: el autor no pudo dimensionar el KV cache por falta de configuración de atención utilizable, lo que impide planificar despliegues con contexto largo.
- Benchmarks sobre subconjuntos: el 72,1% de MMLU se midió sobre 570 preguntas (10 por materia), con ruido de ±2-4 puntos; no es comparable directamente con cifras de MMLU completo.
- Licencia dual restrictiva: se aplican simultáneamente la NVIDIA Open Model License y la Llama 3.3 Community License Agreement; el uso comercial requiere revisar ambas.
- Infraestructura no verificada: las referencias a TensorFold, QwenCoin y circuitos Lean 4 provienen del propio autor; este último admite que no se ha generado ningún token desde esos checkpoints. No deben tomarse como funcionalidad garantizada.
- Fichero adicional sin manifiesto: el repo incluye `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, lo que genera incertidumbre sobre su propósito.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual para esta cuantización.
- Sesgos: no documentados en la información disponible; el modelo base hereda los sesgos de Llama-3.3-70B-Instruct.
- Sin garantías de mantenimiento: el repositorio lo mantiene un usuario individual, no NVIDIA; la actualización más reciente es de diciembre de 2026.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-GGUF
- Modelo base: https://huggingface.co/nvidia/Llama-3_3-Nemotron-Super-49B-v1_5
- Export MLX del mismo autor: https://huggingface.co/staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-mlx
- Build HRR del mismo autor: https://huggingface.co/staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-hrr
- TensorFold (GitHub): https://github.com/staccDOTsol/TensorFold
- QwenCoin (GitHub): https://github.com/staccDOTsol/qwencoin
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Perfil del autor en Hugging Face: https://huggingface.co/staccs
- Perfil del autor en GitHub: https://github.com/staccDOTsol
- Servicio de inferencia del autor: https://aichat.fyi
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Licencia Llama 3.3: https://www.llama.com/llama3_3/license/
