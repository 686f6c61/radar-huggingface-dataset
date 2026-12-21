# Xylolabs/Llama-3.1-8B-NVFP4

## Resumen

Llama-3.1-8B-NVFP4 es una versión cuantizada en formato NVFP4 (4 bits de punto flotante nativo de NVIDIA) del modelo meta-llama/Llama-3.1-8B, publicada por Xylolabs. El modelo base es el conocido transformer autorregresivo de 8.000 millones de parámetros de Meta, con una ventana de contexto de 128k tokens y entrenado sobre más de 15 billones de tokens. La cuantización NVFP4 reduce el tamaño del checkpoint a aproximadamente 6,03 GB, lo que permite desplegar el modelo con requisitos de memoria muy inferiores a los de la versión BF16.

La relevancia de esta variante radica en que permite ejecutar un modelo de 8B con calidad cercana al original en GPUs NVIDIA que soportan el formato FP4 (arquitecturas Blackwell y H200), manteniendo una divergencia KL media de 0,03293 en modo W4A16 y de 0,07895 en modo W4A4 frente al modelo BF16 de referencia. El modelo se distribuye en formato safetensors y está pensado para servirse con vLLM usando la cuantización `modelopt_fp4`.

Al tratarse de una cuantización del checkpoint oficial de Meta, hereda las capacidades del Llama 3.1 instruct: generación de texto multilingüe (8 idiomas oficiales), razonamiento, generación de código y soporte de tool calling. La licencia es la Llama 3.1 Community License, con las mismas restricciones que el modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Grouped-Query Attention (GQA), cuantizado en NVFP4 |
| Parámetros totales | 8B (modelo base; recuento no verificado en esta variante) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128k tokens (configurado a 32768 en el ejemplo de vLLM de la model card) |
| Tipos de cuantización | NVFP4 (W4A16 y W4A4), 4 bits de punto flotante con escalado por bloque |
| Idiomas soportados | Inglés, alemán, francés, italiano, portugués, hindi, español y tailandés |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 6,0 GB |
| Modelo base | meta-llama/Llama-3.1-8B (commit d04e592bb4) |
| Librería | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base Llama 3.1 8B es un transformer autorregresivo con 8.000 millones de parámetros que emplea Grouped-Query Attention (GQA) para mejorar la escalabilidad en inferencia. Fue entrenado por Meta sobre más de 15 billones de tokens de datos públicos en línea, con fecha de corte de conocimiento en diciembre de 2023. La versión instruct se alineó mediante supervised fine-tuning (SFT) y RLHF para mejorar la utilidad y la seguridad de las respuestas.

Esta variante concreta aplica cuantización NVFP4 mediante el toolkit ModelOpt de NVIDIA, generando pesos de 4 bits con escalado por bloque. La model card reporta dos modos de ejecución: W4A16 (pesos en 4 bits, activaciones en 16 bits) y W4A4 (pesos y activaciones en 4 bits). El modo W4A16 conserva mejor la fidelidad al modelo de referencia (KL media de 0,03293 y 91,44% de coincidencia Top-1), mientras que W4A4 reduce aún más el coste computacional a cambio de mayor divergencia (KL media de 0,07895 y 86,55% Top-1).

## Capacidades

- Generación de texto multilingüe en los 8 idiomas oficiales del modelo base.
- Razonamiento de múltiples pasos y resolución de problemas complejos.
- Generación y comprensión de código en múltiples lenguajes de programación.
- Soporte de tool calling y function calling, heredado del Llama 3.1 instruct.
- Capacidad para agentes y razonamiento multi-paso.
- Ventana de contexto larga de hasta 128k tokens (limitada a 32768 en el ejemplo de despliegue).
- No dispone de capacidades de visión ni de audio (el modelo base es solo texto).
- No dispone de modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 128k tokens, manteniendo el historial de la conversación sin truncamientos agresivos y con un coste de memoria reducido por la cuantización NVFP4.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas unitarias, aprovechando el bajo consumo de memoria para desplegar en GPUs de gama media-alta.
- Asistentes de documentación técnica: con 128k tokens de contexto, el modelo puede ingerir manuales completos o documentación de repositorios y responder preguntas sobre ellos, siendo la cuantización NVFP4 adecuada para servir varias instancias por GPU.
- Procesamiento de documentos largos: resumen y extracción de información de contratos, informes o artículos extensos, aprovechando la ventana de contexto y la fidelidad del modo W4A16.
- Generación de datos sintéticos y destilación: la licencia Llama 3.1 permite usar las salidas del modelo para mejorar otros modelos, y la cuantización reduce el coste de generar grandes volúmenes de datos.
- Chatbot multilingüe: el modelo cubre español, inglés, alemán, francés, italiano, portugués, hindi y tailandés, lo que permite atender usuarios en varios idiomas con un único despliegue.
- Razonamiento y análisis de datos estructurados: el modelo puede interpretar y transformar datos en formatos como JSON o CSV dentro de pipelines de automatización, con soporte de tool calling para invocar funciones externas.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad frente al modelo BF16 de referencia, medidas en una GPU NVIDIA H200 sobre 158 fragmentos de 512 tokens de WikiText-2, chat en inglés y prosa reservada:

| Cuantización | Tamaño | KL WikiText-2 | KL Chat | KL Held-out | KL Media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 6,03 GB | 0,03983 | 0,02601 | 0,03295 | 0,03293 | 91,44% |
| Xylolabs NVFP4 (W4A4) | 6,03 GB | 0,08795 | 0,06454 | 0,08435 | 0,07895 | 86,55% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,03 GB solo para los pesos en NVFP4; con overhead de KV cache y activaciones, se recomienda al menos 8-12 GB de VRAM para contextos moderados.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de la model card) y GPUs con soporte nativo de FP4 (arquitecturas Blackwell). El formato NVFP4 requiere hardware compatible con el formato de punto flotante de 4 bits de NVIDIA.
- GPU de consumo: no se garantiza compatibilidad con GPUs consumer que no soporten NVFP4; no disponible información sobre ejecución en RTX 4090 u otras.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando de la model card: `vllm serve Xylolabs/Llama-3.1-8B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`). No se mencionan otras opciones como llama.cpp o Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-NVFP4 (Xylolabs) | 8B | 128k | NVFP4 (W4A16/W4A4) | Llama 3.1 Community | Hugging Face |
| meta-llama/Llama-3.1-8B | 8B | 128k | BF16 | Llama 3.1 Community | Hugging Face |
| Llama-3.1-8B en otras cuantizaciones (GGUF/INT8) | 8B | 128k | GGUF, INT8, etc. | Llama 3.1 Community | Hugging Face (comunidad) |

La ventaja diferencial de esta variante es la cuantización NVFP4 nativa para hardware NVIDIA con soporte FP4, con métricas de fidelidad publicadas. Frente al modelo BF16 original, reduce el tamaño a 6,03 GB manteniendo una coincidencia Top-1 del 91,44% en modo W4A16. No se dispone de datos comparativos con otras cuantizaciones de la comunidad en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos del modelo base Llama 3.1 8B, entrenado sobre datos públicos en línea.
- Riesgo de alucinación: presente como en cualquier LLM de 8B; la cuantización NVFP4 introduce además una divergencia adicional frente al BF16 (KL media de 0,03293 en W4A16 y 0,07895 en W4A4).
- Limitaciones de contexto: la model card muestra un ejemplo con `--max-model-len 32768`, aunque el modelo base soporta hasta 128k; el uso de contextos muy largos aumenta el consumo de KV cache.
- Restricciones de licencia: Llama 3.1 Community License, con política de uso aceptable; el uso comercial está permitido bajo los términos de la licencia.
- Caveat de hardware: NVFP4 requiere GPUs NVIDIA compatibles con FP4; no es un formato portable a hardware no NVIDIA ni a GPUs consumer sin soporte.
- Repositorio con 0 descargas y 0 likes; modelo recién creado (diciembre de 2026), sin validación comunitaria extensa.
- El recuento de parámetros no está verificado en esta variante y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-NVFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Repositorio Llama: https://github.com/meta-llama/llama3
- Llama Recipes: https://github.com/meta-llama/llama-recipes
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Llama-3.1-8B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Llama-3.1-8B-NVFP4/blob/main/accuracy-by-size.csv
- Paper referenciado en tags: https://arxiv.org/abs/2204.05149
