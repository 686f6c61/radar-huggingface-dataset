# Xylolabs/Mistral-7B-v0.3-MLX-6bit

## Resumen

Mistral-7B-v0.3-MLX-6bit es una versión cuantizada a 6 bits del modelo base mistralai/Mistral-7B-v0.3, publicada por Xylolabs y empaquetada en formato MLX para su ejecución eficiente en hardware Apple Silicon. El modelo original, desarrollado por Mistral AI, es un transformer decoder-only de 7.248 millones de parámetros con una ventana de contexto de 32.768 tokens y un vocabulario ampliado a 32.768 entradas respecto a la versión v0.2. Esta conversión concreta reduce el peso de los pesos de aproximadamente 14,5 GB en BF16 a 6,07 GB, manteniendo una fidelidad alta frente a la referencia según las métricas de divergencia KL publicadas por el autor de la cuantización.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 7B con contexto largo en equipos con memoria unificada limitada (por ejemplo, MacBook con 16 GB de RAM), a costa de una degradación mínima en la distribución de salida (KL de 0,001082 en WikiText-2 y 98,26% de acuerdo top-1). Es una pieza útil para prototipado local, inferencia en el borde y experimentación con la pila MLX, no para despliegues de producción en servidores GPU convencionales, donde otras herramientas como vLLM o TGI ofrecen mejor throughput.

El modelo base no es un modelo instruct ni dispone de mecanismos de moderación; es un modelo de lenguaje de propósito general entrenado para completar texto. Cualquier uso conversacional requiere ajuste fino o prompting específico, y la licencia Apache 2.0 permite uso comercial sin restricciones adicionales atribuibles al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo Llama), con atención de múltiples cabezas y RoPE |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base Mistral-7B-v0.3) |
| Tipos de cuantizacion | 6 bits (MLX); el autor publica también variantes de 3, 4 y 8 bits |
| Idiomas soportados | no disponible (el modelo base está entrenado mayoritariamente en inglés y lenguajes de programación, sin desglose oficial publicado) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (no GGUF) |
| Tamano del repo | 6,1 GB |
| Libreria | mlx |
| Modelo base | mistralai/Mistral-7B-v0.3 (commit caa1feb0e54d) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-v0.3: un transformer decoder-only con atención causal, normalización RMSNorm, activación SwiGLU, embeddings rotatorios (RoPE) y sin sesgos en las capas lineales, siguiendo el diseño popularizado por Llama 2. La versión v0.3 amplía el vocabulario del tokenizador de 32.000 a 32.768 entradas respecto a v0.2, lo que mejora la cobertura de ciertos tokens y la eficiencia de compresión en texto multilingüe y código. No se trata de un modelo MoE ni incorpora mecanismos de atención lineal o SSM.

El entrenamiento del modelo base fue realizado por Mistral AI; la model card no detalla el número exacto de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La model card original sí indica que la variante Instruct es un ajuste fino demostrativo del modelo base y que no incorpora mecanismos de moderación. La contribución de Xylolabs en este repositorio es exclusivamente la cuantización a 6 bits con la pila MLX, junto con una evaluación de fidelidad frente a la referencia BF16 en GPU completa, reportada mediante divergencia KL y acuerdo top-1 en WikiText-2, un conjunto de chat y un conjunto held-out. No se documentan innovaciones arquitectónicas adicionales en la conversión.

## Capacidades

- Generación de texto autoregresiva en inglés y otros idiomas presentes en el corpus de entrenamiento, sin garantía de calidad uniforme.
- Razonamiento de propósito general y respuesta a preguntas abiertas, limitado por el hecho de ser un modelo base sin ajuste instruct.
- Generación de código y texto técnico, favorecida por el vocabulario ampliado de 32.768 tokens.
- Capacidad de completar texto largo gracias a la ventana de 32.768 tokens del modelo base.
- No soporta de forma nativa tool calling ni function calling; requeriría prompting estructurado o ajuste fino.
- No soporta agentes multi-paso de forma nativa por la misma razón.
- No dispone de modo thinking, visión, audio ni otras modalidades.
- Capacidades multilingües no documentadas oficialmente; el modelo base se entrenó principalmente con datos en inglés.

## Casos de uso

- Prototipado local en Apple Silicon: cargar el modelo con MLX en un Mac con memoria unificada de 16 GB o más para experimentar con generación de texto y contexto largo sin depender de la nube, aprovechando el tamaño reducido de 6,07 GB.
- Asistente de redacción offline: usar el modelo como autocompletado o generador de borradores en aplicaciones de escritorio para macOS, donde MLX ofrece inferencia nativa y bajo consumo energético.
- Generación de código en entornos de desarrollo locales: integrar el modelo en un plugin de editor para sugerencias de código, aceptando la latencia de un 7B cuantizado en lugar de un modelo mayor alojado en servidor.
- Análisis de documentos largos: procesar contratos, artículos o informes de hasta 32.768 tokens en una sola pasada para tareas de resumen extractivo o extracción de entidades, siempre con validación humana.
- Investigación en cuantización: servir como punto de comparación reproducible frente a las variantes de 3, 4 y 8 bits del mismo autor, usando las métricas KL y top-1 publicadas para estudiar el compromiso tamaño-fidelidad.
- Educación y demos: desplegar el modelo en talleres o charlas sobre IA open source en portátiles Apple, evitando la necesidad de GPU dedicada y mostrando el flujo completo de descarga, carga y generación con MLX.
- Generación de datos sintéticos a pequeña escala: producir textos de entrenamiento o aumentación de datasets en local, con revisión posterior, aprovechando la licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la referencia BF16 en GPU completa, no benchmarks de capacidad (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles:

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit (esta ficha) | 6,07 GB | 0,001082 | 98,26% | 0,000843 | 98,76% | 0,000899 | 98,35% | 6/7 |
| MLX 8-bit | 7,70 GB | 0,000534 | 98,74% | 0,000475 | 99,06% | 0,000659 | 98,86% | no disponible |
| MLX 4-bit | 4,20 GB | 0,017594 | 93,20% | 0,012895 | 94,82% | 0,016213 | 93,12% | no disponible |
| MLX 3-bit | 3,528 GB | 0,057627 | 89,64% | 0,044853 | 90,94% | 0,040110 | 90,55% | 7/7 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: en torno a 6,1 GB solo para los pesos; con overhead de activaciones y caché KV para 32.768 tokens, se recomienda un mínimo de 12-16 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y superiores) con al menos 16 GB de memoria unificada; el modelo no está pensado para GPU NVIDIA/AMD convencionales por el formato MLX.
- En GPU de consumo tipo RTX 4090 no es directamente ejecutable con MLX; requeriría conversión a otro formato (por ejemplo, GGUF o safetensors estándar) para usar con llama.cpp, vLLM o TGI.
- Opciones de despliegue: MLX (librería nativa), mlx-lm para generación, y potencialmente conversión a GGUF para llama.cpp u Ollama si se desea portar a otras plataformas.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del chip Apple concreto y de la longitud de contexto utilizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Mistral-7B-v0.3-MLX-6bit | 7,25B | 32.768 | safetensors MLX 6-bit | Apache 2.0 | Cuantización MLX, foco en Apple Silicon |
| mistralai/Mistral-7B-v0.3 (base) | 7,25B | 32.768 | safetensors BF16 | Apache 2.0 | Referencia completa, requiere ~14,5 GB |
| Xylolabs/Mistral-7B-v0.3-MLX-8bit | 7,25B | 32.768 | safetensors MLX 8-bit | Apache 2.0 | Mayor fidelidad (KL 0,000534), 7,70 GB |
| Xylolabs/Mistral-7B-v0.3-MLX-4bit | 7,25B | 32.768 | safetensors MLX 4-bit | Apache 2.0 | Menor tamaño (4,20 GB), top-1 93,20% |

No se dispone de comparación con modelos de otros fabricantes en la información proporcionada; cualquier comparación con Llama 3.1 8B, Qwen2.5 7B o Gemma 2 9B requeriría datos de benchmarks que no se han publicado aquí.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones de forma fiable sin ajuste fino o prompting específico.
- No incorpora mecanismos de moderación; puede generar contenido inapropiado, sesgado o dañino.
- Riesgo de alucinación inherente a los modelos de lenguaje de 7B, especialmente en dominios especializados.
- Idiomas soportados no documentados oficialmente; el rendimiento fuera del inglés puede degradarse.
- La cuantización a 6 bits introduce una divergencia pequeña pero no nula respecto al modelo BF16 (KL 0,001082 en WikiText-2), lo que puede afectar a tareas sensibles a la distribución exacta de probabilidades.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente compatible con vLLM, TGI o llama.cpp sin conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación comunitaria independiente de las métricas publicadas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el usuario debe verificar el cumplimiento de las licencias de las dependencias (MLX, tokenizador) y de cualquier dato de entrenamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-6bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-3bit
- Benchmarks detallados: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-6bit/blob/main/BENCHMARKS.md
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Librería MLX: https://github.com/ml-explore/mlx
- mistral-inference: https://github.com/mistralai/mistral-inference
