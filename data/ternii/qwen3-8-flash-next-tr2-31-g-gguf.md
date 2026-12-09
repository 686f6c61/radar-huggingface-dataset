# Ternii/Qwen3.8-Flash-Next-TR2.31-G-GGUF

## Resumen

Qwen3.8-Flash-Next-TR2.31-G-GGUF es una cuantización de tipo ternario del modelo Qwen3.8-Flash-Next de Qwen, publicada por el usuario Ternii. Se trata de un transformer con arquitectura MoE (mixture of experts) de 177B parámetros totales (el original tiene 180B; esta versión omite la cabeza de predicción multi-token de 4B) con 6B parámetros activos por token. La innovación principal es la cuantización TR (ternary/trit), que representa los pesos en trits (base 3) en lugar de bits: los expertos enrutados a 2 trits (9 niveles) y el resto de capas lineales a 3 trits (27 niveles), con una escala de 16 bits por grupo de 128 pesos. El resultado es un archivo de 89,8 GB que cabe en un MacBook Air de 16 GB manteniendo los expertos en SSD con una caché fija en memoria.

El modelo resuelve el problema de ejecutar modelos MoE de gran tamaño en hardware de consumo limitado, concretamente en Apple Silicon. Requiere una versión parcheada de llama.cpp (release `llama.cpp-tr-b11721-r3` o posterior) porque los tipos de tensor `TQ9_128` y `TQ27_128` no existen en la versión upstream, por lo que LM Studio y Ollama no pueden cargarlo. El rendimiento medido es de aproximadamente 73 tokens/s en un M5 Max de 128 GB (todo en memoria) y unos 12 tokens/s en un MacBook Air M5 de 16 GB (expertos en SSD).

La relevancia actual radica en que demuestra que es viable ejecutar un MoE de 177B parámetros en hardware de consumo con una pérdida de calidad mínima (GSM8K de 92,80 frente a 93,25 del modelo a precisión completa, diferencia no significativa). Está pensado para el ecosistema Apple Silicon y también para el DGX Spark con CUDA en Linux arm64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parametros totales | 176.943.899.520 (177B; el original tiene 180B, se omite la cabeza de predicción multi-token de 4B) |
| Parametros activos | 6B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TR ternaria: expertos enrutados a 2 trits (9 niveles), otras capas lineales a 3 trits (27 niveles), escala de 16 bits por grupo de 128 pesos, tabla de embeddings n-gram redondeada a 3 trits y almacenada en contenedor Q5_0, pesos de hiperconexión a 8 bits |
| Idiomas soportados | en (inglés) |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | GGUF (tipos de tensor TQ9_128 / TQ27_128, requieren llama.cpp parcheado) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un transformer con arquitectura MoE de 180B parámetros totales y 6B activos por token, desarrollado por el equipo Qwen. Incluye una capa de predicción multi-token (multi-token-prediction) de 4B parámetros que se omite en esta cuantización. La cuantización TR no implica reentrenamiento: se construye a partir de los pesos BF16 de Qwen, no de ningún checkpoint de NVIDIA, y utiliza la misma calibración y los mismos tensores no-expertos que la variante TR3-G (1.080 de 1.224 tensores son byte-idénticos; solo difieren los 144 tensores de expertos enrutados, que pasan a 2 trits en lugar de 3).

La innovación técnica clave es la representación ternaria de pesos con escalas compartidas por grupos de 128 pesos, junto con un sistema de caché de expertos en SSD para hardware con memoria limitada. En Macs de 128 GB el modelo completo cabe en memoria y un archivo adicional pequeño actúa como borrador especulativo usando la capa de predicción multi-token propia de Qwen. En equipos de 16 GB, los expertos permanecen en SSD y una caché fija en memoria retiene los más usados, con ajustes de solapamiento (`LLAMA_MOE_SSD_OVERLAP`) y lectura anticipada de expertos para prompts de 64 a 1.023 tokens. El modelo fue calibrado y validado con datasets como nvidia/OpenCodeInstruct, EleutherAI/hendrycks_math, openai/gsm8k y OpenAssistant/oasst2.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas (validado con GSM8K, 92,80 de precisión).
- Generación de código (calibrado con OpenCodeInstruct).
- Capacidad de decodificación especulativa mediante la capa de predicción multi-token de Qwen (solo en Macs con 128 GB).
- Ejecución en Apple Silicon (Metal) y en DGX Spark (Linux arm64 con CUDA).
- Soporte de prompts largos (lectura optimizada para prompts de 512 a 2.048 tokens).
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en MacBook Air de 16 GB: el modelo permite ejecutar un MoE de 177B parámetros en un portátil de consumo gracias a la caché de expertos en SSD, con unos 12,8 tokens/s en decodificación. Adecuado para desarrolladores que quieren probar modelos grandes sin infraestructura de servidor.
- Estación de trabajo Mac de 128 GB: con todo el modelo en memoria y decodificación especulativa, se alcanzan unos 75,9 tokens/s, lo que permite uso interactivo intensivo para generación de código y razonamiento.
- Generación de código en local: calibrado con OpenCodeInstruct, puede asistir en tareas de programación sin enviar datos a la nube, útil para entornos con requisitos de privacidad.
- Resolución de problemas matemáticos: con un GSM8K de 92,80, es adecuado para tutoría automatizada o verificación de cálculos en pipelines educativos.
- Prototipado de agentes conversacionales: el soporte multi-turno y la ventana de contexto (no especificada) permiten construir asistentes conversacionales en local para pruebas.
- Evaluación de cuantizaciones ternarias: sirve como referencia para investigadores que estudian el impacto de la cuantización extrema (2-3 trits) en la calidad de modelos MoE, con métricas reproducibles en hardware de consumo.
- Despliegue en DGX Spark: la build Linux arm64 con CUDA permite ejecutar el modelo en este dispositivo con lectura de prompts de hasta 1.327 tokens/s a `-ub 2048`.

## Benchmarks y rendimiento

| Benchmark | TR2.31-G (r4, CUDA) | TR2.31-G (r6, CUDA) | Referencia BF16 | Notas |
|---|---|---|---|---|
| GSM8K | 92,80 | 92,87 | 93,25 | n = 1.319; diferencias no significativas |

Rendimiento medido en hardware:

| Hardware | Modo | Decodificación (tokens/s) | Lectura de prompt (tokens/s) |
|---|---|---|---|
| MacBook Air M5, 16 GB | Expertos en SSD | 12,8 | 95 (512 tokens), 170 (1.024 tokens) |
| Mac M5 Max, 128 GB | Todo en memoria, con drafting | 75,9 | no disponible |
| Mac M5 Max, 128 GB | Todo en memoria, sin drafting | ~66,6 (×1,14 respecto a 75,9/1,03) | no disponible |
| DGX Spark (CUDA) | r6 | 36,5 | 864 (2.048 tokens, `-ub 512`); 1.327 (`-ub 2048`, r12) |

## Requisitos de hardware

- VRAM/RAM estimada: 89,8 GB en disco; en Macs de 128 GB cabe completo en memoria; en equipos de 16 GB los expertos se mantienen en SSD con caché en RAM.
- GPU recomendadas: Apple Silicon (M5 Max de 128 GB para rendimiento completo; M5 de 16 GB para modo SSD); NVIDIA DGX Spark (Linux arm64 con CUDA).
- Cabe en GPU de consumo: sí, en Apple Silicon de 16 GB o más (con modo SSD); no se documenta soporte para GPUs NVIDIA de consumo.
- Opciones de despliegue: exclusivamente llama.cpp parcheado (release `llama.cpp-tr-b11721-r3` o posterior; el instalador usa r11 en macOS y r12 en CUDA). No funciona con llama.cpp upstream, LM Studio ni Ollama.
- Latencia y throughput: 12,8 tokens/s en MacBook Air M5 16 GB; 75,9 tokens/s en M5 Max 128 GB con drafting; 36,5 tokens/s en DGX Spark.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-TR2.31-G (este) | 177B | 6B | no disponible | qwen-community-1.0 | GGUF ternario | Requiere llama.cpp parcheado; 89,8 GB |
| Qwen3.8-Flash-Next-TR3-G | 177B | 6B | no disponible | qwen-community-1.0 | GGUF ternario | Misma calibración; expertos a 3 trits en lugar de 2 |
| Qwen3.8-Flash-Next (BF16) | 180B | 6B | no disponible | qwen-community-1.0 | safetensors | Modelo original a precisión completa; requiere mucha más memoria |

No se dispone de datos de benchmarks de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Requiere una versión parcheada de llama.cpp; las builds estándar, LM Studio y Ollama no pueden cargarlo.
- Solo soporta inglés según la model card.
- La longitud de contexto no está especificada.
- El rendimiento en modo SSD (16 GB) es bajo (12,8 tokens/s) y depende de la velocidad del SSD.
- La cuantización a 2-3 trits puede degradar la calidad en tareas distintas de las evaluadas (solo se reporta GSM8K).
- La licencia qwen-community-1.0 puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de sesgos.
- La decodificación especulativa con drafting solo está disponible en Macs de 128 GB.
- Las rutas CUDA con tensor cores cambian las salidas respecto a la ruta estándar (diferencias no significativas en GSM8K, pero relevantes para reproducibilidad).

## Enlaces

- Hugging Face: https://huggingface.co/Ternii/Qwen3.8-Flash-Next-TR2.31-G-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante TR3-G: https://huggingface.co/Ternii/Qwen3.8-Flash-Next-TR3-G-GGUF
- Repositorio llama.cpp parcheado: https://github.com/ternii-ai/tritq-vllm
- Release r4: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r4
- Release r5: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r5
- Release r6: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r6
- Release r7: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r7
- Release r8: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r8
- Release r9: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r9
- Release r10: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r10
- Release r11: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r11
- Release r12: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r12
