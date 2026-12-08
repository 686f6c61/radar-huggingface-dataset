# Ternii/Qwen3.6-35B-A3B-TR2.27-GK-GGUF

## Resumen

TR2.27-GK es una cuantización ternaria (aproximadamente 2,27 trits por peso) del modelo Qwen3.6-35B-A3B, publicada por el usuario Ternii (editor: Wai Chung) bajo licencia Apache-2.0. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen, con 34.660.610.688 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (la designación A3B del nombre). Su objetivo es reducir el peso del modelo a 16,64 GB para que pueda ejecutarse en equipos con memoria unificada limitada, como MacBooks de Apple Silicon de 16 o 24 GB, o en dispositivos como el DGX Spark.

La innovación principal de esta ficha es el formato TR Quantisation, que emplea tipos de tensor propios (`TQ9_128` y `TQ27_128`) inexistentes en llama.cpp upstream. Esto implica que el modelo solo puede cargarse con el fork parcheado del autor, y no es compatible con LM Studio, Ollama ni compilaciones estándar de llama.cpp. Respecto a la versión anterior TR2.25-G, esta variante mejora la fidelidad al modelo original: la divergencia media (KLD) se reduce de 0,176 a 0,087, la coincidencia del token top pasa del 79,7 % al 88,3 % y la perplejidad baja de 8,12 a 7,38 (frente a 7,06 del original en Q8_0).

Es relevante ahora porque demuestra que es posible acercar la fidelidad de una cuantización ternaria a la de un 4-bit estándar (Q4_K_M logra KLD 0,046) con un tamaño menor (16,64 GB frente a 21,17 GB) y un rendimiento en decodificación superior en Apple Silicon (131,1 tokens/s frente a 111,6 en M5 Max). El coste es la dependencia de un runtime no estándar y la ausencia de soporte para herramientas de despliegue convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base Qwen3.6-35B-A3B |
| Parametros totales | 34.660.610.688 (34,66 B) |
| Parametros activos | Aproximadamente 3 B (designación A3B) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen3.6-35B-A3B no detalla contexto en esta ficha) |
| Tipos de cuantizacion | Ternaria TR Quantisation, 2,27 trits por peso de media; tipos de tensor `TQ9_128` y `TQ27_128`; escalas por grupo calibradas con GPTQ |
| Idiomas soportados | Inglés (etiqueta `language: en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (16,64 GB), solo para llama.cpp parcheado |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos con 34,66 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token. La cuantización TR2.27-GK no implica reentrenamiento: se aplica sobre los pesos del modelo original (revisión `995ad96e`) mediante una traducción a representación ternaria con calibración GPTQ de los códigos y ajuste de las escalas por grupo a datos de calibración (el sufijo K indica este ajuste). Respecto a TR2.25-G, la cabeza de salida y algunos tensores no correspondientes a expertos usan 3 trits en lugar de 2, mientras que los expertos enrutados mantienen el mismo número de trits.

El formato requiere un fork específico de llama.cpp (serie de parches sobre `ggml-org/llama.cpp` en el commit `ff5a233`), con soporte para Metal (Apple Silicon), CPU Arm y CUDA (probado solo en DGX Spark GB10). En CUDA, la ruta de prompt con tensor cores altera las salidas, y puede desactivarse con `GGML_CUDA_TQ_MM=0`. No se proporciona cabeza MTP para este archivo, por lo que solo emplea drafting por n-gramas. Los datos de calibración y ajuste no se detallan más allá de la mención a los datasets `nvidia/OpenCodeInstruct`, `EleutherAI/hendrycks_math` y `openai/gsm8k` en las etiquetas del repositorio.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3.6-35B-A3B.
- Razonamiento matemático: los benchmarks GSM8K reportados alcanzan 90,90 % en DGX Spark con CUDA.
- Generación de código: HumanEval+ 92,68 % y MBPP+ 90,21 % en las mismas condiciones.
- No incluye codificador de visión: es un modelo exclusivamente de texto.
- No se documenta soporte explícito de tool calling ni function calling en la información proporcionada.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de lo heredado del modelo base.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma del repositorio.
- No dispone de cabeza MTP (multi-token prediction) en este archivo; el drafting especulativo se limita a n-gramas.

## Casos de uso

- Ejecución local en MacBook con 16 GB de RAM unificada: el modelo cabe gracias al modo de caché de expertos (8.400 MiB) y decodifica a unos 38 tokens/s en un MacBook Air M5 de 16 GB, lo que permite asistentes conversacionales offline sin conexión.
- Estaciones de trabajo Apple Silicon de 24 GB o más: con 4k de contexto cabe completamente en memoria con unos 0,19 GB de margen, adecuado para tareas de generación de texto y análisis de documentos de longitud media.
- Despliegue en DGX Spark (GB10) con CUDA: decodifica a 80,4 tokens/s y procesa prompts de 512 tokens a 1.977 tokens/s, útil para prototipos de inferencia en entornos con memoria limitada.
- Evaluación de técnicas de cuantización extrema: investigadores que estudien el impacto de la representación ternaria en la fidelidad (KLD 0,087, perplejidad 7,38) pueden usar este modelo como referencia frente a Q4_K_M.
- Generación de código en local para entornos con requisitos de privacidad: con HumanEval+ de 92,68 %, puede emplearse en tareas de autocompletado o generación de fragmentos sin enviar datos a la nube, siempre que se acepte la dependencia del runtime parcheado.
- Experimentación con llama.cpp personalizado: desarrolladores que quieran probar los tipos de tensor `TQ9_128` y `TQ27_128` y comparar el rendimiento de Metal frente a CUDA en hardware con memoria unificada.
- Sustitución de TR2.25-G en Macs de 24 GB o más cuando prime la fidelidad al original sobre la velocidad de decodificación (3-7 % más lento).

## Benchmarks y rendimiento

| Metrica | TR2.27-GK | TR2.25-G | Q4_K_M | Original Q8_0 |
|---|---|---|---|---|
| Tamano del archivo | 16,64 GB | 16,49 GB | 21,17 GB (propio) / 20,54 GB (ggml-org) | No disponible |
| KLD medio vs Q8_0 (menor es mejor) | 0,087 | 0,176 | 0,046 | 0 (referencia) |
| Coincidencia de token top | 88,3 % | 79,7 % | 90,9 % | 100 % |
| Perplejidad | 7,38 | 8,12 | 7,06 | 7,06 |
| GSM8K (DGX Spark, CUDA, r5) | 90,90 % | 90,37 % | No medido | No disponible |
| HumanEval+ (DGX Spark, CUDA, r5) | 92,68 % | 92,07 % | No medido | No disponible |
| MBPP+ (DGX Spark, CUDA, r5) | 90,21 % | 91,27 % | No medido | No disponible |
| Decodificación mono-usuario, Mac M5 Max (Metal) | 131,1 tok/s | 134,5 tok/s | 111,6 tok/s (ggml-org) | No disponible |
| Decodificación mono-usuario, DGX Spark (CUDA) | 80,4 tok/s | 86,6 tok/s | 70,1 tok/s (ggml-org) | No disponible |
| Procesamiento de prompt 512 tokens, Mac M5 Max / DGX Spark | 2.525 / 1.977 tok/s | 2.543 / 1.995 tok/s | 3.408 / 2.744 tok/s (ggml-org) | No disponible |

Las cifras de KLD, perplejidad y coincidencia de token top se midieron con 10 fragmentos de 512 tokens de WikiText-2 frente al modelo original en Q8_0, usando `llama-perplexity` sobre CPU del M5 Max. Las cifras de velocidad y precisión se midieron con la release r5, sin modificaciones.

## Requisitos de hardware

- VRAM/RAM estimada: 16,64 GB para los pesos; en Mac de 24 GB cabe en memoria con 4k de contexto y unos 0,19 GB de margen; en Mac de 16 GB requiere el modo de caché de expertos (8.400 MiB) y deja unos 38 tokens/s.
- GPU recomendadas: Apple Silicon con Metal (M5 Max medido), DGX Spark GB10 con CUDA (único hardware CUDA probado), CPU Arm en Linux.
- Cabe en GPU de consumo: en Macs de 16 GB mediante caché de expertos; en Macs de 24 GB o más de forma holgada. No se documenta compatibilidad con RTX 4090 ni otras GPU de consumo NVIDIA.
- Opciones de despliegue: exclusivamente llama.cpp parcheado del repositorio `ternii-ai/tritq-vllm` (binarios precompilados `llama.cpp-tr-b11721-r7` para macOS arm64 con Metal y Linux arm64 con CPU y CUDA). No funciona en LM Studio, Ollama ni llama.cpp estándar. No existe checkpoint para vLLM.
- Latencia y throughput: 131,1 tokens/s en decodificación mono-usuario sobre M5 Max (Metal); 80,4 tokens/s en DGX Spark (CUDA); procesamiento de prompt de 512 tokens a 2.525 tokens/s en M5 Max y 1.977 tokens/s en DGX Spark. La release r7 mejora la decodificación en Metal unas 1,3 veces respecto a r6 en el mismo código (medido sobre TR2.25-G); en DGX Spark, r6 decodifica a 87,7 tokens/s frente a 79,7 de r5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD vs Q8_0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TR2.27-GK (este) | 34,66 B (3 B activos) | No disponible | 0,087 | Apache-2.0 | GGUF, solo llama.cpp parcheado |
| TR2.25-G | 34,66 B (3 B activos) | No disponible | 0,176 | Apache-2.0 | GGUF, solo llama.cpp parcheado; incluye checkpoint vLLM |
| Q4_K_M (ggml-org) | 34,66 B (3 B activos) | No disponible | 0,046 | Apache-2.0 | GGUF, compatible con LM Studio, Ollama y llama.cpp estándar |

La comparación se limita a variantes de cuantización del mismo modelo base, ya que no se dispone de datos de benchmarks frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Requiere obligatoriamente el fork parcheado de llama.cpp del autor; las compilaciones estándar, LM Studio y Ollama no pueden cargarlo debido a los tipos de tensor `TQ9_128` y `TQ27_128`.
- Solo se ha probado CUDA en DGX Spark (GB10); no hay validación documentada en otras GPU NVIDIA.
- En CUDA, la ruta de prompt con tensor cores altera las salidas respecto a la ruta sin tensor cores (`GGML_CUDA_TQ_MM=0` la desactiva).
- Modelo exclusivamente de texto: sin codificador de visión y sin cabeza MTP; el drafting especulativo se limita a n-gramas.
- Idioma limitado al inglés según la etiqueta del repositorio; no se documentan capacidades multilingües.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de sesgo en esta ficha.
- La licencia Apache-2.0 permite uso comercial, pero la dependencia de un runtime no estándar y sin mantenimiento garantizado supone un riesgo para producción.
- El modo de caché de expertos en Mac de 16 GB es experimental y puede abortar con micro-lotes grandes en versiones anteriores a r6.
- No se proporciona checkpoint para vLLM, lo que limita el despliegue en servidores de alto rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ternii/Qwen3.6-35B-A3B-TR2.27-GK-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Versión anterior TR2.25-G: https://huggingface.co/Ternii/Qwen3.6-35B-A3B-TR2.25-G-GGUF
- Runtime parcheado (llama.cpp): https://github.com/ternii-ai/tritq-vllm/tree/main/runtime/llama.cpp
- Binarios precompilados r7: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r7
- Binarios precompilados r5: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r5
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset hendrycks_math: https://huggingface.co/datasets/EleutherAI/hendrycks_math
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
