# Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit

## Resumen

Qwen3-4B-Thinking-2507-MLX-8bit es una cuantización en 8 bits del modelo Qwen3-4B-Thinking-2507 de Qwen, publicada por Xylolabs y empaquetada en formato MLX para su ejecución con mlx-lm sobre Apple Silicon (chips M1, M2, M3, M4). Resuelve el problema de desplegar un modelo de razonamiento de 4.000 millones de parámetros en equipos con memoria unificada limitada: los pesos ocupan 4,274 GB y caben con una ventana de contexto de 32K dentro de 16 GB de memoria unificada.

La ficha destaca por su orientación práctica: no se limita a publicar los pesos, sino que incluye una medición de fidelidad frente al modelo BF16 original, con un 98,3 % de acuerdo Top-1 y una divergencia KL media de 0,0020 sobre WikiText-2, chat y prosa reservada. Es relevante ahora porque Qwen3-4B-Thinking-2507 es un modelo de razonamiento con modo de pensamiento (etiquetas think) y la variante 8 bits de MLX mantiene prácticamente intacta la distribución de probabilidades del original mientras reduce el peso a menos de la mitad respecto a un BF16 típico de ~8 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3 con modo de razonamiento (modelo base Qwen/Qwen3-4B-Thinking-2507); empaquetado MLX para mlx-lm |
| Parámetros totales | 4B (según el modelo base); el recuento no está verificado en el repo |
| Parámetros activos | no disponible |
| Longitud de contexto | 32K (validada con 16 GB de memoria unificada según el autor) |
| Tipos de cuantización | 8 bits; el mismo autor ofrece variantes de 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx); repositorio de 4,3 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-Thinking-2507, un transformer decoder-only con modo de pensamiento que genera una cadena de razonamiento delimitada por etiquetas think antes de la respuesta final. Xylolabs no entrena el modelo: cuantiza los pesos del original a 8 bits y los convierte al formato MLX para su ejecución con mlx-lm, la librería de Apple Silicon. No se publican detalles del dataset de entrenamiento ni del proceso de alineación (RLHF/DPO) en la información disponible.

La innovación relevante de esta ficha es la cuantización en sí y su validación: el autor reporta un 98,3 % de acuerdo Top-1 medio con BF16 y una KL media de 0,0020, medidos sobre WikiText-2, conversaciones de chat y texto reservado. Además, la model card compara sus variantes de 3, 4, 6 y 8 bits con archivos de otros autores en un documento BENCHMARKS.md. Los archivos de 3 y 4 bits quedan por debajo de 4,5 bits por peso.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento explícito (etiquetas think).
- Razonamiento matemático y lógico como parte del modelo base Thinking-2507.
- Generación de código y uso general de diálogo conversacional.
- Soporte de tool calling / function calling: no confirmado en la información disponible para esta ficha.
- Capacidades multilingües: no disponibles; el modelo base Qwen3 es conocido por su soporte multilingüe, pero esta ficha no lista idiomas.
- Ejecución local en Apple Silicon mediante mlx-lm, con prompts conversacionales y generación por streaming.

## Casos de uso

- Desarrollo y pruebas de agentes de código en Mac: el modelo se integra directamente en mlx-lm y el autor propone un prompt de "Slowstart for humans" para que un agente de programación lance la inferencia, lo que facilita viñetas de prototipado sin servidores externos.
- Razonamiento asistido en local: el modo de pensamiento permite resolver problemas de geometría, lógica o matemáticas de nivel medio sin enviar datos a la nube, gracias a los 4,274 GB de pesos en memoria unificada.
- Chatbots conversacionales con contexto largo en portátiles: con 32K de ventana caben documentos extensos o historiales multipartida en 16 GB de memoria unificada.
- Evaluación de cuantizaciones: la tabla de fidelidad frente a BF16 (98,3 % Top-1, KL 0,0020) permite usar este archivo como referencia para decidir entre las variantes de 3, 4, 6 y 8 bits en función del presupuesto de memoria.
- Generación de texto sobre documento largo en un Mac de sobremesa: resumenes, extracción y reescritura de textos con 32K de contexto sin conexión.
- Herramientas de desarrollo con mlx-lm: la CLI `mlx_lm.generate` permite rápidamente probar prompts y temperaturas, o integrar el modelo en scripts de Python para automatizar tareas de texto.

## Benchmarks y rendimiento

El autor publica una tabla de fidelidad frente al modelo BF16 en WikiText-2, chat y prosa reservada:

| Archivo | Tamaño (GB) | KL media | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs 3-bit | 2,061 | 0,0979 | 87,1 % |
| Xylolabs 4-bit | 2,318 | 0,0612 | 88,6 % |
| Xylolabs 6-bit | 3,269 | 0,0041 | 96,9 % |
| Xylolabs 8-bit | 4,274 | 0,0020 | 98,3 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 4,274 GB de pesos; según el autor, con 32K de contexto cabe en 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con al menos 16 GB de memoria unificada; no es compatible con GPU NVIDIA/AMD porque depende de MLX.
- No cabe en GPUs de consumo x86/nvidia con MLX, pero el modelo base Qwen3-4B-Thinking-2507 puede ejecutarse en GPUs como RTX 4090 (24 GB) si se usa un formato adecuado (no disponible para esta ficha).
- Despliegue: mlx-lm (`pip install -U mlx-lm`; `mlx_lm.generate --model Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit --prompt "Hello"`). No se indican opciones de vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit | 4B (8 bits, 4,274 GB) | 32K | 98,3 % Top-1, KL 0,0020 vs BF16 | Apache 2.0 | MLX (Apple Silicon) |
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit | 4B (4 bits, 2,318 GB) | 32K (no confirmado) | 88,6 % Top-1, KL 0,0612 | Apache 2.0 | MLX |
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit | 4B (6 bits, 3,269 GB) | 32K (no confirmado) | 96,9 % Top-1, KL 0,0041 | Apache 2.0 | MLX |
| Qwen/Qwen3-4B-Thinking-2507 (BF16) | 4B | no disponible | Referencia BF16 | Apache 2.0 | Hugging Face (transformers) |

No se dispone de datos de comparación con cuantizaciones GGUF de terceros en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con mlx-lm; no es un checkpoint GGUF ni safetensors estándar para transformers, vLLM o llama.cpp.
- El modo de pensamiento (etiquetas think) consume tokens en la cadena de razonamiento antes de la respuesta, lo que aumenta la latencia y el coste de generación.
- El acuerdo Top-1 del 98,3 % implica que un 1,7 % de tokens difieren del BF16; en tareas sensibles conviene validar con el modelo original.
- Los datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) no están publicados; no se puede inferir calidad en esas tareas solo desde la fidelidad frente a BF16.
- El recuento de parámetros de la ficha de Hugging Face no está verificado; no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- Idiomas soportados no disponibles en la ficha; la model card del modelo base no se ha incluido en esta información.
- Sin datos de sesgos ni de riesgo de alucinación específicos para esta cuantización.
- Licencia Apache 2.0: permite uso comercial con las condiciones estándar de la licencia (atribución y aviso de cambios).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-mlx-8bit/
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
