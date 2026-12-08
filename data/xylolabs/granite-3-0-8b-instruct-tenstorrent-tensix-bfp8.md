# Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8

## Resumen

Esta ficha describe una versión cuantizada del modelo ibm-granite/granite-3.0-8b-instruct, publicada por Xylolabs, adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de los pesos originales de IBM a formatos de bloque en coma flotante (block floating point) propios del hardware Tensix: bfloat8_b y bfloat4_b, además de una variante bf16 con escala residual plegada. El objetivo es permitir desplegar un modelo de 8.372 millones de parámetros en NPUs de Tenstorrent con pérdida de calidad controlada y verificable.

La relevancia de esta publicación radica en su enfoque metodológico: el autor no solo distribuye los pesos cuantizados, sino que documenta métricas de divergencia (KL divergence) frente a la referencia en bf16 para cada formato, con límites explícitos. La variante BFP8 reporta una KL media de 0,00120 sobre 16.248 posiciones de texto en inglés y coreano, mientras que BFP4 llega a 0,06716, un compromiso más agresivo en tamaño (4,886 GB frente a 8,871 GB). Estos datos permiten al desarrollador evaluar el trade-off entre precisión y huella de memoria antes de desplegar.

El modelo base, Granite 3.0 8B Instruct, es un transformer decoder-only de IBM orientado a instrucciones, con licencia Apache 2.0. Esta conversión conserva esa licencia y añade scripts de empaquetado y verificación (`pack_tensix.py`, `verify_grid.py`) para validar la integridad de los pesos tras la conversión al formato Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Granite 3.0 8B Instruct) |
| Parametros totales | 8.372.187.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 con escala residual plegada, bfloat8_b (BFP8), bfloat4_b (BFP4) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos `quant4.json` e indice de pesos) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de 8.372 millones de parametros, publicado originalmente por IBM como Granite 3.0 8B Instruct. Esta version no reentrena el modelo: parte de los pesos del modelo base y aplica una cuantizacion de bloque en coma flotante (block floating point) disenada para las NPUs Tensix. En concreto, las capas de atencion y MLP se convierten a bfloat8_b o bfloat4_b, mientras que el resto de los pesos permanece en bf16. La variante bf16 adicional incorpora una tecnica de "residual folding" que pliega la escala residual en los pesos para simplificar el computo en hardware.

La conversion se realiza mediante la herramienta `tensix-bfp-gptq`, publicada por Xylolabs en GitHub. El repositorio incluye scripts de empaquetado (`pack_tensix.py`) y verificacion (`verify_grid.py`) que permiten comprobar que los valores empaquetados, tras ida y vuelta al formato Tensix, coinciden con los originales. No se documentan en la informacion disponible detalles sobre el dataset de calibracion mas alla de que la evaluacion KL se realizo sobre WikiText-2 (test) y Wikipedia en coreano, en formato plano y con plantilla de chat, sumando 16.248 posiciones evaluadas.

## Capacidades

- Generacion de texto e instrucciones en el marco del modelo base Granite 3.0 8B Instruct.
- Razonamiento y respuesta a preguntas en formato conversacional multi-turno (soporta plantilla de chat).
- Capacidades multilingues heredadas del modelo base (la evaluacion de esta conversion cubre ingles y coreano).
- Ejecucion sobre NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante `ttnn`, con layouts TILE y tipos bfloat8_b/bfloat4_b.
- Compatibilidad con `transformers` para carga en bf16 (variante `bfp8/` y `bfp4/` se cargan como bf16 con `dtype="bfloat16"`).
- Verificacion de integridad de pesos mediante scripts incluidos (`pack_tensix.py`, `verify_grid.py`).
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada para esta conversion (depende del modelo base, no documentado aqui).

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la variante BFP8 en una NPU Wormhole o Blackhole para servir generacion de texto con una huella de 8,871 GB y una divergencia KL media de 0,00120 frente a bf16, adecuada para entornos donde el consumo energetico y la disponibilidad de NPUs son prioritarios.
- Inferencia con restricciones severas de memoria: usar la variante BFP4 (4,886 GB) en escenarios donde el espacio en DRAM del acelerador es limitado, aceptando una KL media de 0,06716 a cambio de reducir casi a la mitad el tamano respecto a BFP8.
- Validacion de pipelines de cuantizacion: emplear `pack_tensix.py` y `verify_grid.py` para comprobar que los pesos empaquetados en Tensix conservan los valores originales, integrable en un CI que valide conversiones antes de desplegar.
- Prototipado en `transformers`: cargar la carpeta `bfp8/` con `AutoModelForCausalLM` en bf16 y `device_map="auto"` para probar el comportamiento del modelo en GPU convencional antes de migrar a Tensix.
- Investigacion sobre block floating point: comparar las metricas KL publicadas (bf16, BFP8, BFP4) para estudiar el impacto de la precision de bloque en la calidad de un modelo de 8B, con un conjunto de evaluacion reproducible (WikiText-2 y Wikipedia coreana).
- Servicio de chat en ingles y coreano: aprovechar la evaluacion documentada en ambos idiomas para desplegar un asistente conversacional en entornos Tenstorrent donde esos dos idiomas sean el foco.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL media a BF16 | Cobertura de evaluacion |
|---|---|---|---|
| bf16 (residual folding) | 16,34 | 0,000832725213 | 16.248 posiciones, ingles/coreano, plano y chat |
| BFP8 | 8,871 | 0,00120 | 16.248 posiciones, ingles/coreano, plano y chat |
| BFP4 | 4,886 | 0,06716 | 16.248 posiciones, ingles/coreano, plano y chat |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada para inferencia: 16,34 GB (bf16), 8,871 GB (BFP8), 4,886 GB (BFP4), segun los tamanos empaquetados publicados.
- GPU recomendadas: no especificadas en la informacion; la carga en `transformers` se documenta con `device_map="auto"` y `dtype="bfloat16"`, lo que requiere al menos ~17 GB de memoria para la variante bf16.
- Hardware objetivo principal: NPUs Tenstorrent Tensix (Wormhole, Blackhole), con `ttnn` y layouts TILE.
- Cabe en GPU de consumo: la variante BFP4 (4,886 GB) es la mas viable en GPUs consumer con 8 GB o mas; BFP8 requiere ~9 GB; bf16 requiere ~17 GB, fuera del alcance de la mayoria de GPUs consumer.
- Opciones de despliegue: `transformers` (carga en bf16), `ttnn`/`tt-metal` para ejecucion nativa en Tensix, scripts `pack_tensix.py` y `verify_grid.py`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/hardware | Notas |
|---|---|---|---|---|---|
| Xylolabs granite-3.0-8b-instruct-Tenstorrent-Tensix (BFP8) | 8.372 M | no disponible | Apache 2.0 | safetensors + Tensix (bfloat8_b) | Conversion para NPUs Tenstorrent, KL 0,00120 |
| ibm-granite/granite-3.0-8b-instruct | 8.372 M | no disponible | Apache 2.0 | safetensors (bf16) | Modelo base original de IBM |
| Variante BFP4 del mismo repo | 8.372 M | no disponible | Apache 2.0 | safetensors + Tensix (bfloat4_b) | 4,886 GB, KL 0,06716 |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento funcional con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La variante BFP4 presenta una divergencia KL media de 0,06716, muy superior a la de BFP8 (0,00120); puede degradar la calidad de forma perceptible en tareas sensibles.
- La evaluacion KL se limita a 16.248 posiciones de ingles y coreano; no hay evidencia publicada sobre otros idiomas ni sobre tareas de razonamiento o codigo.
- El modelo esta disenado para ejecutarse en NPUs Tenstorrent Tensix; el soporte en GPU convencional se limita a la carga en bf16 via `transformers`, sin garantias de rendimiento optimo.
- No se documentan datos sobre sesgos, alucinacion o comportamiento en produccion especificos de esta conversion; estos riesgos heredan del modelo base Granite 3.0 8B Instruct.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero `NOTICE` del repositorio para conocer los cambios introducidos por Xylolabs.
- El repositorio ocupa 49,0 GB e incluye tres variantes; descargar solo la carpeta necesaria (`--include "bfp8/*"`) para evitar transferencias innecesarias.
- No se dispone de informacion sobre la longitud de contexto efectiva tras la conversion ni sobre posibles limitaciones introducidas por el empaquetado Tensix.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8)
- [Modelo base ibm-granite/granite-3.0-8b-instruct](https://huggingface.co/ibm-granite/granite-3.0-8b-instruct)
- [Repositorio tensix-bfp-gptq en GitHub](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Documentacion de Tenstorrent](https://docs.tenstorrent.com)
- [BENCHMARKS.md del repositorio](https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8/blob/main/BENCHMARKS.md)
- [Fichero LICENSE](https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8/blob/main/LICENSE)
