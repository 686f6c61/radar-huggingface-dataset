# Ternii/Qwen3.6-35B-A3B-TR2.25-G-GGUF

## Resumen

Qwen3.6-35B-A3B-TR2.25-G es una cuantizacion ternaria extrema del modelo Qwen3.6-35B-A3B del equipo Qwen, publicada por el usuario Ternii bajo el identificador `Ternii/Qwen3.6-35B-A3B-TR2.25-G-GGUF`. Se trata de una traduccion de pesos a una representacion de trits (base 3) que promedia 2,25 trits por peso, sin reentrenamiento, empaquetada como un unico fichero GGUF para llama.cpp. El objetivo es permitir la ejecucion de un modelo MoE de aproximadamente 34.660 millones de parametros totales en equipos con 16 GB de memoria unificada, como un MacBook Air con Apple Silicon.

La relevancia de esta publicacion radica en su caracter experimental: introduce tipos de tensor propios (`TQ9_128`, `TQ27_128`, `TQ81_128`) que no existen en el llama.cpp upstream, por lo que requiere una bifurcacion parcheada del runtime. No es un modelo nuevo, sino un artefacto de compresion agresiva con perdida de fidelidad medible (KLD medio de 0,176 frente al original, perplejidad 8,12). El autor ofrece una alternativa de mayor fidelidad (TR2.27-GK) con la mitad de deriva.

La ficha describe un artefacto de cuantizacion, no un modelo base: todas las capacidades, arquitectura y datos de entrenamiento corresponden al modelo Qwen3.6-35B-A3B subyacente, sobre el que esta publicacion no aporta informacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) del modelo base Qwen3.6-35B-A3B; pesos cuantizados a trits (TR2.25) |
| Parametros totales | 34.660.610.688 (dato real en safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 4096`) |
| Tipos de cuantizacion | Ternaria TR2.25 (2,25 trits por peso de media); tipos de tensor `TQ9_128`, `TQ27_128`, `TQ81_128`; cabeza MTP opcional en Q8_0 |
| Idiomas soportados | en (segun metadatos de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (un unico fichero); MTP como fichero separado opcional |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es una arquitectura de mezcla de expertos (MoE) del equipo Qwen. Sobre esta publicacion no se detalla la composicion del dataset de entrenamiento del modelo base ni si hubo RLHF o DPO; los datasets listados en los metadatos (nvidia/OpenCodeInstruct, EleutherAI/hendrycks_math, openai/gsm8k) corresponden probablemente a la evaluacion o al material asociado, no a un reentrenamiento, ya que la model card afirma explicitamente "no retraining".

La innovacion tecnica de esta publicacion es la cuantizacion ternaria TR (TR Quantisation): una traduccion de pesos a trits con codigos y escalas identicos a la variante no-GGUF (`Ternii/Qwen3.6-35B-A3B-TR2.25-G`), empaquetada en GGUF. Incluye una cabeza MTP (multi-token-prediction) opcional como fichero de borrador separado (1,34 GiB en Q8_0) para decodificacion especulativa, y el runtime parcheado incorpora un bucle de decodificacion opcional (`LLAMA_DECLOOP=1 GGML_METAL_DECLOOP=1`) y drafting por n-gramas. Soporta Metal (Apple Silicon) y, desde la revision r4, CUDA (probado solo en DGX Spark GB10).

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tarea `conversational`).
- Razonamiento y matematicas: la model card reporta evaluacion en GSM8K.
- Generacion de codigo: evaluacion en HumanEval+ y MBPP+.
- Decodificacion especulativa mediante cabeza MTP opcional y drafting por n-gramas.
- Capacidades multilingues: los metadatos solo declaran ingles (`en`).
- Modelo solo de texto: sin codificador de vision.
- No se documentan en la informacion disponible capacidades de tool calling, function calling ni razonamiento agente multi-paso.

## Casos de uso

- Inferencia local en MacBook con 16 GB: el caso principal declarado por el autor; el instalador coloca los expertos en SSD por debajo de 24 GB y los mantiene en memoria a partir de 24 GB, permitiendo ejecutar un MoE de ~35B en hardware consumer.
- Desarrollo y pruebas en Apple Silicon: investigacion sobre cuantizacion ternaria y su impacto en calidad, usando la variante TR2.25 como referencia de baja fidelidad y TR2.27-GK como comparacion de mayor fidelidad.
- Evaluacion comparativa de runtimes: medir throughput y latencia de llama.cpp parcheado en Metal y CUDA (por ejemplo, DGX Spark: 91,7 tokens/s de decodificacion, 3.699 tokens/s de prompt con `-ub 2048` en r12).
- Prototipado de asistentes conversacionales en local sin conexion, aprovechando el pipeline de chat del servidor llama.cpp con plantilla Jinja.
- Generacion de codigo asistida en entornos aislados, apoyandose en las puntuaciones reportadas de HumanEval+ (92,07) y MBPP+ (91,01) en la ruta CUDA.
- Experimentacion con decodificacion especulativa: uso de la cabeza MTP y del bucle de decodificacion para estudiar ganancias de velocidad con salida identica (×1,04 en M5 Max segun el autor).

## Benchmarks y rendimiento

Datos reportados por el autor para la ruta CUDA (DGX Spark), comparando rutas internas del runtime:

| Benchmark | Valor reportado |
|---|---|
| GSM8K | 90,83 (ruta nueva) vs 90,37 (ruta r5) |
| HumanEval+ | 92,07 (ambas rutas) |
| MBPP+ | 91,01 (ruta nueva) vs 91,27 (ruta r5) |
| KLD medio (vs original) | 0,176 |
| Top token coincidente | 80 % |
| Perplejidad | 8,12 |

Comparacion con la variante de mayor fidelidad TR2.27-GK: KLD 0,087, top token 88 %, perplejidad 7,38; GSM8K, HumanEval+ y MBPP+ a nivel.

Rendimiento de inferencia reportado: M5 Max en memoria, 166,1 tokens/s con drafting y bucle (r10); DGX Spark, 91,7 tokens/s de decodificacion y 3.699 tokens/s de prompt a `-ub 2048` (r12). No se han publicado resultados de benchmarks del modelo base Qwen3.6-35B-A3B en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el fichero GGUF ocupa aproximadamente 19 GB de repo; el autor lo prueba en un MacBook Air de 16 GB (expertos en SSD) y recomienda 24 GB o mas para mantener todo en memoria.
- Apple Silicon: soporte Metal; binarios macOS arm64 (macOS 13.3+). Probado en M5 Max y MacBook Air M5 de 16 GB.
- CUDA: soportado desde r4, probado solo en DGX Spark (GB10). En CUDA la ruta de prompt con tensor cores altera las salidas (`GGML_CUDA_TQ_MM=0` la desactiva).
- GPU consumer: no se documenta soporte en RTX 4090 ni otras GPU consumer; el soporte CUDA se limita a DGX Spark.
- Despliegue: exclusivamente llama.cpp parcheado (serie `tritq-vllm`, binarios `llama.cpp-tr-b11721-r7` a `r12`). No funciona en compilaciones upstream, LM Studio ni Ollama.
- Latencia/throughput: M5 Max 159,7 → 166,1 tokens/s (r10 vs r9, con drafting); MacBook Air 16 GB ×1,05 con r7; DGX Spark 85,5 → 91,7 tokens/s (r7 vs r5).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-TR2.25-G (esta ficha) | ~34,66B totales (MoE) | no disponible | Ternaria TR2.25, GGUF | apache-2.0 | HF, requiere llama.cpp parcheado |
| Qwen3.6-35B-A3B-TR2.27-GK | ~34,66B totales (MoE) | no disponible | Ternaria TR2.27, GGUF | apache-2.0 | HF, requiere llama.cpp parcheado; mayor fidelidad |
| Qwen/Qwen3.6-35B-A3B (base) | ~34,66B totales (MoE) | no disponible | safetensors originales | apache-2.0 | HF, runtime estandar |

No se dispone de datos de benchmarks del modelo base en la informacion proporcionada para una comparacion cuantitativa completa.

## Limitaciones y advertencias

- Perdida de fidelidad medible: KLD medio 0,176, top token 80 %, perplejidad 8,12; el autor recomienda TR2.27-GK si se busca mayor fidelidad.
- Requiere un runtime no estandar: los tipos de tensor `TQ9_128`, `TQ27_128` y `TQ81_128` no existen en llama.cpp upstream; no carga en LM Studio, Ollama ni compilaciones oficiales.
- En CUDA, la ruta de prompt con tensor cores cambia las salidas; la precision se midio a nivel, no bit a bit.
- Modelo solo de texto, sin vision; idioma declarado unicamente ingles.
- No se documentan capacidades de tool calling, agentes ni contexto largo en la informacion disponible.
- Riesgo de alucinacion inherente al modelo base; no cuantificado en esta publicacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero la dependencia de un fork parcheado de llama.cpp implica mantenimiento propio.
- El modo de cache de expertos en SSD para 16 GB tiene restricciones (por ejemplo, `-ub` limitado).

## Enlaces

- Hugging Face: https://huggingface.co/Ternii/Qwen3.6-35B-A3B-TR2.25-G-GGUF
- Variante de mayor fidelidad: https://huggingface.co/Ternii/Qwen3.6-35B-A3B-TR2.27-GK-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B (revision `995ad96e`)
- Repositorio del runtime: https://github.com/ternii-ai/tritq-vllm/tree/main/runtime/llama.cpp
- Release r7: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r7
- Release r6: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r6
- Release r11: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r11
- Release r12: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r12
- Instalador macOS: https://raw.githubusercontent.com/ternii-ai/tritq-vllm/main/mac/qwen36-35b.sh
