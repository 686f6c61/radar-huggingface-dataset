# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB es una cuantización del modelo Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos) publicada por el usuario shinmegamiboson bajo el formato propietario LookAtMyQuant. El objetivo es ejecutar el modelo con un pico de 5,3 GB de RAM residente, manteniendo el resto de los pesos en flash y transmitiéndolos bajo demanda mediante `os.pread` con alineación de 4.096 bytes. Es una build temprana (21,88 GB en disco) que antecede a la versión 5.3 + 17.5 GB del mismo autor.

La relevancia de esta ficha radica en que demuestra una técnica de offload agresivo de expertos enrutados (MoE) combinada con tablas n-gram/embedding de 100 millones de tokens (7,07 GB) y cuatro modos de router conmutables incluidos en `steering.safetensors`. El modelo base es Qwen/Qwen4-35B-A3B, con licencia no especificada en la información disponible, y el repositorio acumula 34.296 descargas y 9 likes en Hugging Face.

La build reporta 3,29 tokens por segundo en una NVIDIA H100 con router `stock` (64 tokens generados tras warmup, sin modelo borrador) y una precisión combinada de 88,59% en `stock` o 84,41% en `sweetspot` (modo por defecto) sobre un conjunto de 263 ítems.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con capas densas, cabecera de salida y expertos enrutados en caliente; offload de expertos fríos a flash |
| Parametros totales | 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | No disponible explícitamente; los benchmarks cubren ventanas de 8K–32K y divergencia 0–16K |
| Tipos de cuantizacion | LookAtMyQuant packed (`qwen4-packed-1-split`), derivado de la build Sweet Spot de 14,7 GB; cuantización de 4 bits para el drafter especulativo (51,9 MB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (capas empaquetadas) + `layer_XX_cold.bin` (expertos fríos alineados a 4.096 bytes) + `steering.safetensors` (routers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos. Sobre esa base, LookAtMyQuant reorganiza el checkpoint en dos niveles: pesos calientes residentes en memoria (4,78 GB de pesos calientes más routers conmutables, 0,256 GB de caché LRU de expertos fríos y ~0,45 GB de KV cache y overhead de runtime) y 17,07 GB de flash frío que incluyen tablas n-gram/embedding de 100 millones de tokens (7,07 GB). Los expertos fríos se almacenan en ficheros `layer_XX_cold.bin` alineados a 4.096 bytes y se transmiten con `os.pread`; la tabla n-gram de la capa 1 se transmite con `os.pread` paralelo de 16 vías y admite fijado opcional en RAM con `--ple-ram-mb`.

La innovación principal es el conjunto de cuatro routers conmutables en `steering.safetensors` (~40 MB cada uno) que permiten intercambiar el compromiso entre precisión y tráfico de flash sin modificar ningún peso de experto: `stock` (160,0 MB/token, 88,59% de precisión combinada), `balanced` (139,7 MB/token, 86,31%), `sweetspot` (78,4 MB/token, 84,41%, modo por defecto) y `turbo` (53,2 MB/token, 78,33%). Se soporta decodificación especulativa con un drafter de 4 bits de 51,9 MB (1,87 tokens por paso de verificación, pérdida 0,0000). No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés con pipeline `text-generation` y modo conversacional.
- Razonamiento matemático de competición y problemas tipo MATH-500 (nivel 5).
- Razonamiento científico de nivel de posgrado.
- Razonamiento multi-salto sobre ventanas de 8K–32K tokens.
- Modo de razonamiento explícito activable mediante el parámetro `thinking=True` en la API de Python.
- Ejecución en Apple Silicon (MLX) y NVIDIA CUDA mediante el runtime LookAtMyQuant.
- Decodificación especulativa con drafter de 4 bits para acelerar la generación.
- Conmutación instantánea de router (`stock`, `balanced`, `sweetspot`, `turbo`) para ajustar precisión frente a tráfico de flash.
- No se documenta soporte de tool calling, function calling, visión, audio ni capacidades de agente multi-paso en la información disponible.

## Casos de uso

- Inferencia de un MoE de 35B en equipos con poca RAM: el pico de 5,3 GB residentes permite ejecutar el modelo en portátiles o estaciones con 8–16 GB de RAM, siempre que se acepte el coste de lectura de flash (78,4 MB/token en `sweetspot`).
- Razonamiento matemático en entornos educativos o de investigación: el modo `stock` alcanza 80,00% en Competition Math (60 ítems) y 98,51% en MATH-500 L5 (67 ítems), adecuado para tutores de matemáticas con verificación de pasos.
- Preguntas científicas de posgrado: 75,00% en Graduate Science (64 ítems) con router `stock`, útil para asistentes de documentación técnica en dominios científicos.
- Razonamiento sobre documentos largos (8K–32K): el modo `balanced` y `sweetspot` alcanzan 100,00% en Multi-Hop (72 ítems), adecuado para resumen y QA sobre contratos o informes extensos.
- Despliegue en Apple Silicon con MLX: la API de Python (`runtime_mlx.Runtime`) permite integrar el modelo en aplicaciones locales de escritorio con streaming y modo `thinking`.
- Aceleración con drafter especulativo: el drafter de 51,9 MB (1,87 tokens por paso de verificación) reduce el número de lecturas de flash por token generado en pipelines interactivos.
- Evaluación comparativa de técnicas de cuantización: el repositorio publica diez builds con métricas de precisión y divergencia, útil para investigar el compromiso memoria-precisión en MoE.

## Benchmarks y rendimiento

| Router Mode | Cold Flash Read per Token | Competition Math (60) | MATH-500 L5 (67) | Graduate Science (64) | 8K–32K Multi-Hop (72) | Combined Accuracy (263 items) | 0–16K Next-Token Divergence (nats/token) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `stock` | 160,0 MB | 80,00% | 98,51% | 75,00% | 98,61% | 88,59% | 0,0495 |
| `balanced` | 139,7 MB | 71,67% | 97,01% | 73,44% | 100,00% | 86,31% | 0,0628 |
| `sweetspot` (default) | 78,4 MB | 70,00% | 95,52% | 68,75% | 100,00% | 84,41% | 0,0813 |
| `turbo` | 53,2 MB | 70,00% | 100,00% | 59,38% | 81,94% | 78,33% | 0,1004 |

Rendimiento de decodificación: 3,29 tokens por segundo en NVIDIA H100 (80 GB) con router `stock`, 64 tokens generados tras warmup, LookAtMyQuant 0.6.2 y sin modelo borrador. La build 5.3 + 17.5 GB reporta 3,36 tokens por segundo en las mismas condiciones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 5,3 GB de pico residente (4,78 GB de pesos calientes y routers, 0,256 GB de caché LRU de expertos fríos, ~0,45 GB de KV cache y overhead) más 17,07 GB de flash frío.
- Almacenamiento: 21,88 GB en disco para esta build (25,3 GB de tamaño total del repositorio).
- GPU recomendadas: NVIDIA H100 (80 GB) verificada a 3,29 tokens/s; Apple Silicon vía MLX soportado por el runtime; NVIDIA CUDA soportado con `--device cuda`.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU de consumo; el requisito real es el almacenamiento flash y el ancho de banda de lectura, no la VRAM.
- Opciones de despliegue: runtime LookAtMyQuant (`pip install git+https://github.com/ShinMegamiBoson/lookatmyquant.git`), CLI `lamq generate`, API de Python `runtime_mlx.Runtime`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,29 tokens/s en H100 con `stock`; no se reportan cifras para otros modos ni para Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB (esta build) | 35B totales / 3B activos | No disponible (benchmarks hasta 32K) | 84,41% (`sweetspot`) / 88,59% (`stock`) en 263 ítems | No disponible | Hugging Face, runtime LookAtMyQuant |
| Qwen4-35B-A3B-LookAtMyQuant-14.7GB | 35B totales / 3B activos | No disponible | 88,59% en 263 ítems | No disponible | Hugging Face |
| Qwen4-35B-A3B-LookAtMyQuant-19.1GB | 35B totales / 3B activos | No disponible | 90,11% en 263 ítems | No disponible | Hugging Face |
| Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB (mobile split) | 35B totales / 3B activos | No disponible | 85,17% (`stock`) / 74,90% (`fast`) | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible | No disponible | Hugging Face |

Las alternativas comparadas son builds del mismo autor sobre el mismo modelo base; no se dispone de datos de modelos de otros proveedores para comparar en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial; debe verificarse con el autor antes de producción.
- Solo inglés: el modelo está etiquetado como `en`; no hay evidencia de capacidades multilingües.
- Alto tráfico de flash: 78,4 MB/token en `sweetspot` y 160,0 MB/token en `stock`; el rendimiento depende críticamente del ancho de banda de lectura del almacenamiento.
- Throughput bajo: 3,29 tokens/s en H100, insuficiente para aplicaciones interactivas de alta concurrencia.
- Build temprana: el propio autor indica que esta es una build anterior y recomienda la 5.3 + 17.5 GB.
- Riesgo de alucinación: no se reportan evaluaciones de fidelidad factual ni tasas de alucinación; los benchmarks son de razonamiento y matemáticas.
- Runtime propietario: requiere el paquete LookAtMyQuant; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que limita la integración en stacks estándar.
- Divergencia de tokens: la divergencia 0–16K de 0,0813 nats/token en `sweetspot` implica desviaciones respecto al modelo de referencia en ventanas largas.
- Sesgos: no se documentan análisis de sesgo demográfico, cultural o de seguridad.
- Tamaño del repositorio: 25,3 GB en disco, superior a los 21,88 GB de la build, por los ficheros adicionales del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 5.3 + 17.5 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB
- Build Sweet Spot 14.7 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Build 19.1 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-19.1GB
- Build 11.4 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.4GB
- Build mobile split 3.5–10.6 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB
- Drafter especulativo 4 bits: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Runtime LookAtMyQuant (GitHub): https://github.com/ShinMegamiBoson/lookatmyquant
- Comparativa de builds y comandos: https://lookatmyquant.com/qwen4/
- Tiempos de ejecución comparados: https://lookatmyquant.com/qwen4/#earlier
