# TeamIDE/Qwen3.6-35B-A3B-Pantheon-K80

## Resumen

Qwen3.6-35B-A3B-Pantheon-K80 es un repositorio de cuantizaciones GGUF del modelo Qwen3.6-35B-A3B (Alibaba Cloud / Qwen team), publicado por TeamIDE bajo el paraguas de su proyecto Moltra (anteriormente Pantheon). Incluye dos ficheros: un Q3_K_M sin modificar de bartowski y un Q8_0 propio generado con `llama-quantize` a partir de los pesos BF16 del modelo original. La propuesta no es un modelo nuevo, sino un empaquetado listo para arrancar en equipos con NVIDIA Tesla K80, con el head MTP (multi-token prediction) injertado para habilitar decodificación especulativa.

El modelo base es un MoE de 35.505.251.456 parámetros totales con aproximadamente 3B activos por token (la nomenclatura A3B del nombre). El repositorio ocupa 54,9 GB y se distribuye bajo licencia Apache 2.0. Su interés ahora es práctico: permite ejecutar un MoE de 35B en GPUs Kepler antiguas (K80, 24 GB de VRAM por placa con dos GPUs) mediante cuantización agresiva y decodificación especulativa, con métricas de throughput medidas y publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3.6-35B-A3B) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | ~3B (según nomenclatura A3B; no disponible el dato exacto) |
| Longitud de contexto | No disponible en la informacion del repo; el autor mide a 8k, 14k y 32k |
| Tipos de cuantizacion | Q3_K_M y Q8_0 (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 54,9 GB |
| Capa MTP | Incluida en ambos ficheros (blk.40.*, Q8_0) |
| Ficheros | `Qwen_Qwen3.6-35B-A3B-Q3_K_M.gguf`, `Qwen3.6-35B-A3B-Q8_0.gguf` |
| SHA256 (Q8_0) | `0bd4666292101b41b1965008814f0948c1a6a7e0bd7187e7a12ce6dd1d16212e` |
| Tamano Q8_0 | 37.801.097.248 bytes |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con mezcla de expertos (MoE): 35,5B parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia frente a un denso de tamaño equivalente. El repositorio añade una capa de multi-token prediction (MTP) en `blk.40.*` que Moltra utiliza para decodificación especulativa, acelerando el decode sin cambiar la distribución de salida.

El Q8_0 se construyó cuantizando los pesos BF16 del modelo original con `llama-quantize`: todos los tensores 2-D en Q8_0 y los routers de expertos y tensores 1-D en BF16/F32. Como la conversión BF16 no incluía head MTP, este se tomó sin cambios del GGUF de bartowski y se injertó; el autor verificó 753/753 tensores byte a byte contra su fuente. El Q3_K_M se redistribuye sin modificar desde bartowski. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el repo).
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen3.6-35B-A3B, no verificadas en este repositorio.
- Generación de código: heredada del modelo base, no verificada aquí.
- Decodificación especulativa mediante capa MTP, activada por Moltra.
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling, agentes y capacidades multimodales: no disponible en la información proporcionada.
- Multilingüismo: no disponible (los idiomas del repo no están declarados).

## Casos de uso

- Inferencia local en hardware Kepler (Tesla K80): el Q3_K_M cabe en una placa K80 (dos GPUs, 24 GB) y el Q8_0 en dos placas (cuatro GPUs), permitiendo servir un MoE de 35B en equipos de segunda mano con coste de adquisición bajo.
- Servicio de chat conversacional con contexto medio (8k–14k tokens): el autor mide 21,3–22,0 tok/s en Q8_0 y 24,5 tok/s en Q3_K_M a 8k, suficiente para un usuario interactivo con temperatura 0,7.
- Procesado de prompts largos en modo batch: con 14k de contexto el throughput se mantiene (20,9 tok/s en Q8_0) y a 32k baja a ~13,4 tok/s, útil para resúmenes o extracción de información sobre documentos extensos.
- Aceleración mediante decodificación especulativa: al incluir la capa MTP, Moltra puede generar varios tokens por paso de verificación, reduciendo la latencia percibida en GPUs con poca potencia de cómputo.
- Despliegue en pipelines de CI/CD o entornos air-gapped: al ser GGUF y Apache 2.0, el modelo se puede versionar y ejecutar con llama.cpp sin dependencias de servicios en la nube.
- Reproducción de benchmarks o evaluación de cuantizaciones: el repositorio documenta hashes y verificación tensor a tensor, lo que facilita auditar diferencias de calidad entre Q3_K_M y Q8_0 en tareas propias.
- Prototipado de agentes conversacionales: la etiqueta `endpoints_compatible` sugiere integración con APIs compatibles con OpenAI, aunque las capacidades de tool calling no están confirmadas en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de inferencia medidas en Pantheon:

| Fichero | Hardware | Contexto | Decode (greedy / temp 0.7) | TTFT |
|---|---|---|---|---|
| Q8_0 | 4× K80 (2 placas), MTP on | 8k | 21,3 / 19,1 tok/s | 51 s para prompt de 8.444 tokens |
| Q8_0 | 4× K80 (2 placas), MTP on | 14k | 22,0 / 20,9 tok/s | no disponible |
| Q8_0 | 4× K80 (2 placas), MTP on | 32k | 13,8 / 13,4 tok/s | no disponible |
| Q3_K_M | 1 placa K80 (2 GPUs), MTP on | 8k / 14k / 32k | 24,5 / 19,7 / 13,6 tok/s (greedy) | no disponible |

El autor indica que la salida greedy del Q8_0 coincide con la referencia en CPU.

## Requisitos de hardware

- VRAM estimada: Q3_K_M cabe en una placa K80 (2 GPUs, 24 GB totales); Q8_0 requiere dos placas (4 GPUs, 48 GB totales). El fichero Q8_0 pesa 37,8 GB, por lo que necesita al menos ~40 GB de VRAM sumada más overhead de contexto.
- GPUs recomendadas: NVIDIA Tesla K80 (objetivo declarado). Para el modelo base sin cuantizar se necesitarían GPUs con más memoria (A100 80 GB, H100), aunque no se especifica en la información disponible.
- Consumer GPU: no cabe en RTX 4090 (24 GB) en Q8_0; Q3_K_M podría entrar en una GPU de 24 GB si el runtime gestiona bien el offload, pero no está verificado en la información proporcionada.
- Opciones de despliegue: llama.cpp (formato GGUF nativo) y Moltra (https://github.com/dcherrera/Moltra), que activa la decodificación especulativa con la capa MTP.
- Latencia y throughput: ver tabla de benchmarks; TTFT de 51 s para un prompt de 8.444 tokens en Q8_0 sobre 4× K80.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Pantheon-K80 (este) | 35,5B totales / ~3B activos | no disponible (medido hasta 32k) | Apache 2.0 | GGUF (Q3_K_M, Q8_0) | Orientado a K80, con MTP |
| Qwen/Qwen3.6-35B-A3B (base) | 35,5B totales / ~3B activos | no disponible | Apache 2.0 | BF16 (safetensors) | Modelo original de Alibaba Cloud |
| bartowski/Qwen_Qwen3.6-35B-A3B-GGUF | 35,5B totales / ~3B activos | no disponible | Apache 2.0 | GGUF (múltiples quants) | Fuente del Q3_K_M y de la capa MTP del Q8_0 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: la calidad en Q3_K_M puede degradarse frente al BF16 original, especialmente en tareas de razonamiento y código; el autor no publica evaluaciones de calidad.
- El Q8_0 es una modificación de los pesos originales (cuantización) con la capa MTP injertada desde un tercero (bartowski); aunque se verificó tensor a tensor, conviene auditar el hash SHA256 antes de usarlo en producción.
- La capa MTP solo aporta ventaja si el runtime (Moltra) la usa para decodificación especulativa; en otros runtimes se ignora o añade overhead.
- El throughput medido es bajo en términos absolutos (13–24 tok/s) y el TTFT es alto (51 s para 8,4k tokens); no es adecuado para aplicaciones de baja latencia o alto QPS.
- No hay información sobre idiomas soportados, sesgos, tasas de alucinación ni capacidades de tool calling/agentes en este repositorio; deben validarse contra la model card del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe conservar los avisos de copyright del modelo original (Qwen team, Alibaba Cloud) y de las cuantizaciones de bartowski.
- El hardware objetivo (Tesla K80) está descatalogado y sin soporte oficial de CUDA moderno; la viabilidad depende de builds específicos de llama.cpp/Moltra.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TeamIDE/Qwen3.6-35B-A3B-Pantheon-K80
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- GGUF de bartowski: https://huggingface.co/bartowski/Qwen_Qwen3.6-35B-A3B-GGUF
- Proyecto Moltra (antes Pantheon): https://github.com/dcherrera/Moltra
