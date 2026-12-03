# Ternii/Qwen3.8-Flash-Next-TR2.31-G-GGUF

## Resumen

Qwen3.8-Flash-Next TR2.31-G es una cuantización ternaria extrema del modelo Qwen3.8-Flash-Next de Qwen, publicada por el usuario Ternii bajo el formato GGUF y un esquema propietario denominado TR Quantisation. El modelo base es un MoE de aproximadamente 177 000 millones de parámetros totales (176.943.899.520 según los pesos en safetensors) con unos 6 000 millones de parámetros activos por token, y esta versión comprime los expertos enrutados a 2 trits (9 niveles) y el resto de capas lineales a 3 trits (27 niveles), con una escala de 16 bits por cada grupo de 128 pesos. El resultado ocupa 89,8 GB en disco, lo que permite ejecutar un modelo de escala 180B en equipos Apple Silicon de 16 GB mediante caché de expertos en SSD, o íntegramente en memoria en Macs de 128 GB.

La relevancia de esta ficha no está en el modelo base, sino en la técnica de cuantización: demuestra que es posible reducir un MoE de gran tamaño a un formato ternario sin reentrenamiento y mantener una calidad cercana al original en tareas de matemáticas (GSM8K en torno a 92,8-93,25). El precio es alto: requiere un fork parcheado de llama.cpp (tipos de tensor `TQ9_128` y `TQ27_128` inexistentes en upstream), por lo que herramientas estándar como LM Studio u Ollama no pueden cargarlo, y el rendimiento depende críticamente del ancho de banda del SSD y del tamaño de la caché de expertos.

La model card documenta con un detalle inusual las sucesivas revisiones del runtime (r3 a r11), con mediciones de velocidad y verificaciones de identidad de salida (log-probabilidades top-8 bit a bit idénticas entre revisiones). Es un artefacto experimental orientado a entusiastas de Apple Silicon y a pruebas de concepto de inferencia de gran escala en hardware de consumo, no a despliegues de producción convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa (sparse attention, `compress_ratios` 4 en las 12 capas de atención completa) y capa de multi-token prediction (excluida del archivo) |
| Parametros totales | 176.943.899.520 (~177B); el archivo contiene 177B y omite la cabeza de predicción multi-token de 4B |
| Parametros activos | ~6B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TR Quantisation: expertos enrutados a 2 trits (9 niveles), demás capas lineales a 3 trits (27 niveles), escala de 16 bits por grupo de 128 pesos, tabla de embeddings n-gram redondeada a 3 trits y almacenada en contenedor Q5_0, pesos de hiperconexión a 8 bits; tipos de tensor `TQ9_128` / `TQ27_128` |
| Idiomas soportados | en (inglés) |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0, etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (89,8 GB en disco; repo de 92,6 GB), más archivo auxiliar `.trpw` de 115 MiB |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos (MoE) con atención dispersa: 12 capas de atención completa con `compress_ratios` 4, según se documenta en la model card. Incluye una capa de predicción multi-token de 4B parámetros que esta cuantización deja fuera deliberadamente, de modo que el archivo resultante retiene 177B de los 181B aproximados del modelo original. No hay reentrenamiento ni ajuste fino: la cuantización parte de los pesos BF16 de Qwen y aplica la transformación TR directamente.

La innovación técnica central es el esquema TR Quantisation, que combina precisión ternaria en los 144 tensores de expertos enrutados con 3 trits en el resto de capas lineales, usando una escala de 16 bits por grupo de 128 pesos. Los 1.080 tensores no-expertos son byte a byte idénticos a los de la variante TR3-G del mismo autor; solo difieren los 144 tensores de expertos. El runtime incluye además un predictor aprendido (`Qwen3.8-Flash-Next-TR2.31-G.trpw`, 115 MiB) que precarga desde el SSD los expertos de la siguiente capa; según el autor, no altera la salida (texto byte a byte idéntico con y sin él) y solo acelera la decodificación. La decodificación especulativa se apoya en la capa de predicción multi-token de Qwen en equipos con 128 GB de memoria. Los datasets listados en la tarjeta (OpenCodeInstruct, hendrycks_math, gsm8k, oasst2) corresponden a la evaluación y calibración, no a un entrenamiento realizado por el autor de la cuantización.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline `text-generation`.
- Razonamiento matemático: la model card reporta GSM8K en torno a 92,8-93,25 según la ruta de cómputo, lo que indica capacidad aritmética sólida.
- Generación de código: el dataset de referencia OpenCodeInstruct sugiere evaluación en tareas de programación, aunque no se publican cifras de HumanEval ni similares.
- Decodificación especulativa mediante la capa de predicción multi-token de Qwen en configuraciones con memoria suficiente (128 GB), con ganancias de velocidad documentadas.
- Ejecución en Apple Silicon (Metal) y en Linux arm64 con CUDA (DGX Spark) mediante el fork parcheado de llama.cpp.
- Modo de caché de expertos en SSD para equipos con poca memoria (16 GB), con precarga predictiva de expertos.
- Capacidades de tool calling, agentes o multilingüismo: no disponible en la información proporcionada (el modelo declara únicamente inglés).

## Casos de uso

- Experimentación con cuantización ternaria de MoE a gran escala: investigadores pueden reproducir el esquema TR y comparar la degradación de calidad frente a BF16 en tareas de matemáticas, usando GSM8K como referencia (92,8-93,25 reportado).
- Inferencia de un modelo de escala 180B en un MacBook Air de 16 GB: el modo de caché de expertos en SSD permite ejecutar el modelo a unos 12-13 tokens/s, útil para demostraciones y validación de conceptos en hardware de consumo.
- Despliegue local en Macs de 128 GB (por ejemplo M5 Max): con todo el modelo en memoria y decodificación especulativa se alcanzan unos 74-76 tokens/s, adecuado para asistentes de código o chat interactivo sin conexión.
- Pruebas en DGX Spark (Linux arm64 con CUDA): la build r4 en adelante permite evaluar el modelo en hardware NVIDIA de formato pequeño, con unos 33,5-36,5 tokens/s en decodificación.
- Evaluación de robustez de runtimes: las revisiones r3-r11 documentan verificaciones de identidad de salida (log-probabilidades top-8 bit a bit idénticas), lo que sirve como banco de pruebas para validar cambios en kernels de cuantización.
- Investigación sobre atención dispersa: al mantener `compress_ratios` 4 en las 12 capas de atención completa, permite estudiar el impacto de la atención dispersa combinada con cuantización extrema en tareas de contexto largo (hasta 4.180 tokens en las pruebas citadas).
- Prototipado de asistentes matemáticos offline: con GSM8K cercano al 93, el modelo puede emplearse en entornos sin red para resolver problemas aritméticos de nivel escolar, siempre con verificación humana.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| GSM8K | 92,80 | Ruta de tensor cores CUDA (r4), n = 1.319 |
| GSM8K | 93,25 | Ruta con `GGML_CUDA_TQ_MM=0` (r4), n = 1.319 |
| GSM8K | 92,80 | r5, misma puntuación que r4 |
| GSM8K | 92,87 | r6, ruta de prompt nueva (no significativo frente a 92,80) |
| Velocidad de decodificación | ~73,9-75,9 tokens/s | Mac 128 GB M5 Max, con y sin drafting |
| Velocidad de decodificación | ~12,0-12,8 tokens/s | MacBook Air M5 16 GB, modo caché SSD |
| Velocidad de decodificación | 33,5 → 36,5 tokens/s | DGX Spark, r5 → r6 |
| Lectura de prompt | 826 → 864 tokens/s (2.048 tokens) | DGX Spark, r6 |
| Lectura de prompt | 75 → 95 tokens/s (512 tokens); 113 → 170 tokens/s (1.024 tokens) | MacBook Air 16 GB, r9 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible. Las cifras de velocidad proceden de mediciones del autor en hardware concreto y no deben extrapolarse.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo ocupa 89,8 GB en disco; en Macs de 128 GB cabe íntegro en memoria unificada. En equipos de 16 GB se usa el modo de caché de expertos en SSD, que mantiene en memoria solo los expertos más usados.
- GPU recomendadas: Apple Silicon (M5 y superiores documentados; M5 Max de 128 GB para el modo completo), DGX Spark con CUDA (build r4 o posterior). No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs consumer con 24 GB o menos en modo completo; el modo SSD está documentado para Apple Silicon de 16 GB.
- Opciones de despliegue: exclusivamente el fork parcheado de llama.cpp del autor (`llama.cpp-tr-b11721-r3` o posterior; el instalador usa r11). Las builds estándar de llama.cpp, LM Studio y Ollama no pueden cargar los tipos `TQ9_128` / `TQ27_128`.
- Latencia y throughput: ~12-13 tokens/s en MacBook Air M5 de 16 GB; ~74-76 tokens/s en M5 Max de 128 GB; ~33,5-36,5 tokens/s en DGX Spark. La velocidad depende del ancho de banda del SSD en el modo de caché de expertos.
- El archivo auxiliar `.trpw` (115 MiB) debe mantenerse junto a los shards para aprovechar la precarga predictiva de expertos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next TR2.31-G (este) | ~177B totales, ~6B activos | no disponible | TR ternaria (2/3 trits) | qwen-community-1.0 | GGUF con fork de llama.cpp |
| Qwen3.8-Flash-Next-TR3-G (mismo autor) | ~177B totales, ~6B activos | no disponible | TR a 3 trits en expertos | qwen-community-1.0 | GGUF con fork de llama.cpp |
| Qwen/Qwen3.8-Flash-Next (base) | ~181B totales, ~6B activos | no disponible | BF16 | qwen-community-1.0 | Pesos originales en Hugging Face |

La comparativa se limita a las variantes del mismo modelo base porque la información proporcionada no incluye datos de otros MoE comparables (por ejemplo, de otras familias) con los que contrastar parámetros, contexto o rendimiento. No disponible para alternativas externas.

## Limitaciones y advertencias

- Requiere un fork específico de llama.cpp; las herramientas estándar (LM Studio, Ollama, llama.cpp upstream) no pueden cargar el modelo.
- Solo declara inglés como idioma soportado; el rendimiento en castellano u otros idiomas no está documentado.
- La longitud de contexto no se especifica en la información disponible; las pruebas citadas llegan a 4.180 tokens, pero no se confirma el máximo soportado.
- La cuantización ternaria puede degradar la calidad frente a BF16 en tareas distintas de GSM8K; no se publican evaluaciones en MMLU, HumanEval u otros benchmarks generales.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización; no se documentan medidas de seguridad ni RLHF específicas de esta versión.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Qwen Community License 1.0: es necesario revisar sus términos antes de cualquier uso comercial; la model card la etiqueta como "other" y no se detallan restricciones concretas.
- El modo de caché de expertos en SSD depende del rendimiento del almacenamiento; en discos lentos la latencia puede degradarse notablemente.
- Las cifras de velocidad y calidad proceden de mediciones del autor en hardware concreto y con revisiones específicas del runtime; los resultados pueden variar con otras configuraciones.
- El modelo está marcado con `inference: false` en la model card, lo que refleja que no es cargable con el stack estándar de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ternii/Qwen3.8-Flash-Next-TR2.31-G-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante TR3-G del mismo autor: https://huggingface.co/Ternii/Qwen3.8-Flash-Next-TR3-G-GGUF
- Repositorio del runtime parcheado: https://github.com/ternii-ai/tritq-vllm
- Release r4 (Linux arm64 con CUDA para DGX Spark): https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r4
- Release r5: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r5
- Release r6: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r6
- Release r7: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r7
- Release r8: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r8
- Release r9: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r9
- Release r10: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r10
- Release r11: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r11
