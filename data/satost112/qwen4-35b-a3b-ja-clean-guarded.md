# satost112/Qwen4-35B-A3B-ja-clean-guarded

## Resumen

Qwen4-35B-A3B-ja-clean-guarded es un ajuste fino del modelo MoE Qwen4-35B-A3B de Alibaba Qwen, publicado por satost112 (desarrollo atribuido a Skillbridge Inc. y su equipo Aile AI) bajo licencia Apache-2.0. El objetivo del modelo es reducir dos artefactos tipicos en la generacion en japones: la mezcla de caracteres chinos simplificados (propios del chino) en texto japones y la concatenacion de subpalabras en minusculas inglesas justo despues de caracteres japoneses (el patron `インtranet`). Para ello combina un ajuste de pesos de tercera version con un guard de inferencia ligero que actua sobre los logits.

Arquitectonicamente hereda la estructura MoE del modelo base, con 56.823.261.843 parametros totales almacenados en safetensors (el autor describe 35B de parametros totales y 3B activos por token en la model card, cifra que no coincide con el recuento real del repositorio). Solo se han modificado los shards `00031` a `00033`: la `lm_head` con una LoRA de rango 128 y las proyecciones de atencion de las seis ultimas capas; el resto del modelo, incluida la torre de vision y las 34 primeras capas, permanece congelado.

Es relevante para equipos que despliegan LLMs en produccion con audiencia japonesa y necesitan texto limpio sin fugas de caracteres chinos ni mezclas de alfabetos, algo que el modelo base incumple en un 46% de las respuestas segun las mediciones del autor. El modelo es multimodal (etiqueta image-text-to-text) y soporta modo de razonamiento con etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con capas de atencion lineal y atencion completa, torre de vision y `hyper_connection_mixer` |
| Parametros totales | 56.823.261.843 (segun safetensors); el autor declara 35B totales y 3B activos |
| Parametros activos | 3B (declarado por el autor, no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers/vLLM) |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 113,7 GB, shards `00001` a `00033`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B (revision `849378c8db0d4537b7c6731738147378729d8920`), un transformer MoE con 40 capas que combina atencion lineal y atencion completa, capas de expertos MoE en las 40 capas, un `hyper_connection_mixer` y una torre de vision para entrada image-text-to-text. El ajuste congela todo el cuerpo excepto la `lm_head` (donde se integra una LoRA de rango 128 mas una compuerta lineal de contexto de 9 clases de caracteres) y las proyecciones de atencion de las capas 34 a 39 (`self_attn.{q,k,v,o}_proj` en las capas 35 y 39, y `linear_attn.{in_proj_z,out_proj}` en las capas 34, 36, 37 y 38).

El entrenamiento de la tercera version uso 4.025 ejemplos que incluyen salidas autogeneradas por la segunda version y transiciones con modo de pensamiento (etiquetas think). El repositorio incluye ademas un guard de inferencia (`guard/vllm_ja_guard.py`, `guard/hf_ja_guard.py`, `guard/guard_meta.json`) que opera como procesador de logits: detecta el tipo de caracteres del prompt y las instrucciones de traduccion o salida en lengua extranjera, exime las palabras inglesas, citas, formulas y lenguas solicitadas presentes en la pregunta, y aplica una penalizacion suave de resta solo a la respuesta final tras el cierre de las etiquetas think. Ademas suprime subpalabras en minusculas inglesas sin espacio cuando el token anterior termina en caracter japones. El autor reporta decodificacion especulativa MTP con 3 tokens y unos 2.835 a 3.001 tokens por segundo en una NVIDIA H200.

## Capacidades

- Generacion de texto en japones e ingles con supresion de mezcla de caracteres chinos simplificados y de concatenaciones alfabeticas tras caracteres japoneses.
- Razonamiento con modo de pensamiento activable (etiquetas think) y modo sin pensamiento.
- Procesamiento de imagen y texto (pipeline image-text-to-text) heredado del modelo base.
- Generacion de codigo y terminos tecnicos en ingles sin degradacion segun el autor, gracias a la exencion de palabras inglesas en el guard.
- Respuesta a instrucciones de traduccion y salida en otras lenguas respetando la lengua solicitada.
- Integracion como procesador de logits en vLLM (V2 Model Runner) y en Hugging Face Transformers mediante `LogitsProcessorList`.
- Soporte de decodificacion especulativa MTP con 3 tokens en vLLM.
- Capacidades de tool calling y agentes: no documentadas en la informacion disponible.

## Casos de uso

- Atencion al cliente en japones: el modelo mantiene conversaciones multi-turno en japones con una tasa de mezcla de caracteres chinos del 0,7% (2 de 300) con el guard activo, frente al 46% del modelo base, lo que reduce las revisiones manuales de respuestas.
- Generacion de documentacion corporativa: redaccion de manuales y politicas internas donde la presencia de caracteres chinos o palabras inglesas pegadas a kanji resulta inaceptable para publicacion.
- Traduccion y localizacion ja-en: el guard respeta las instrucciones de salida en lengua extranjera y exime las citas y terminos tecnicos, adecuado para pipelines de localizacion con control de calidad automatizado.
- Procesamiento de documentos con imagenes: al heredar la torre de vision, puede extraer y describir contenido de capturas, formularios escaneados o diagramas y redactar el resultado en japones limpio.
- Asistencia tecnica en japones con terminologia inglesa: la exencion de palabras inglesas permite responder sobre APIs, frameworks y comandos sin que el guard elimine los terminos necesarios.
- Despliegue de alto rendimiento en vLLM: con MTP de 3 tokens y una H200 sostiene entre 2.835 y 3.001 tokens por segundo, apto para servicios con many concurrentes y baja latencia.
- Moderacion y reescritura de textos generados: puede usarse como segunda pasada para normalizar salidas de otros modelos y eliminar mezclas de alfabetos antes de publicar.

## Benchmarks y rendimiento

Mediciones del autor en `pfgen-bench` (30 intentos) y sobre 300 preguntas japonesas, con `presence_penalty` (pp) indicado:

| Modelo | pfgen-bench | Chino simplificado (sin pensar, pp=1.5) | Chino simplificado (sin pensar, pp=0) | Chino simplificado (pensando, low) | Concatenacion inglesa tras japones (pp=1.5) | Otras lenguas (pp=1.5) |
|---|---:|---:|---:|---:|---:|---:|
| Este modelo + guard | 0,7584 | 2/300 (0,7%) | 1/300 (0,3%) | 3/300 (1,0%) | 0/300 (0,0%) | 5/300 (1,7%) |
| ja-clean (v2, solo pesos) | 0,7613 | 5/300 (1,7%) | 1/300 (0,3%) | 7/300 (2,3%) | 6/300 (2,0%) | 6/300 (2,0%) |
| Este modelo (v3, solo pesos) | 0,7461 | 5/300 (1,7%) | 4/300 (1,3%) | 11/300 (3,7%) | 3/300 (1,0%) | 8/300 (2,7%) |
| Rango de 5 derivados publicos | 0,6380-0,7471 | 1,3%-21,0% | 1,0%-9,0% | 2,0%-17,3% | 0,3%-23,0% | 1,3%-21,3% |
| Qwen4-35B-A3B original | 0,7285 | 138/300 (46,0%) | 113/300 (37,7%) | 175/300 (58,3%) | 66/300 (22,0%) | 141/300 (47,0%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 113,7 GB en safetensors; en BF16 requiere aproximadamente 114 GB de VRAM, por encima de cualquier GPU de consumo. Con cuantizacion a 8 bits rondaria 57 GB y a 4 bits unos 29 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: el autor valida con NVIDIA H200 (1 GPU). Para BF16 se necesitan H100 80 GB en configuracion multi-GPU, A100 80 GB x2 o H200; para cuantizacion 4 bits podria caber en una RTX 4090 24 GB o A6000 48 GB, sin datos verificados.
- GPU de consumo: no cabe en BF16 en ninguna GPU de consumo; solo con cuantizacion agresiva y sin garantias de calidad.
- Despliegue: vLLM (V2 Model Runner, con `--trust-remote-code`, `--reasoning-parser qwen3`, `--logits-processors vllm_ja_guard:JaCleanLogitsProcessor` y `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`), y Hugging Face Transformers con `LogitsProcessorList` y el guard `hf_ja_guard.JaCleanHfLogitsProcessor`. Ollama, llama.cpp y TGI no estan documentados para este modelo.
- Latencia y throughput: 2.835 a 3.001 tokens por segundo en una H200 con MTP de 3 tokens, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pfgen-bench | Mezcla chino simplificado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo + guard | 56,8B totales / 3B activos | no disponible | 0,7584 | 0,7% | Apache-2.0 | Hugging Face |
| satost112/Qwen4-35B-A3B-ja-clean (v2) | 56,8B totales / 3B activos | no disponible | 0,7613 | 1,7% | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales / 3B activos | no disponible | 0,7285 | 46,0% | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste se limita a la `lm_head` y a seis capas finales; las capacidades generales del modelo dependen integramente del base Qwen4-35B-A3B y no se han reentrenado.
- El guard de inferencia es un componente externo obligatorio para alcanzar las cifras de 0,7% de mezcla de chino; sin el, la tasa sube a 1,7% y la de concatenacion inglesa a 1,0%.
- El guard aplica penalizaciones sobre logits y puede alterar la distribucion de salida en casos limite, especialmente con contenido mixto ja-en no contemplado en sus reglas de exencion.
- El modelo solo declara soporte de japones e ingles; el rendimiento en otras lenguas no esta documentado.
- Riesgo de alucinacion inherente al modelo base, no evaluado de forma especifica en la model card.
- La discrepancia entre los 35B declarados y los 56,8B reales en safetensors debe tenerse en cuenta al planificar el hardware.
- El modelo se publico en diciembre de 2026 con 0 descargas y 0 likes, sin validacion independiente de las metricas del autor.
- Requiere `--trust-remote-code` en vLLM y Transformers, lo que implica ejecutar codigo del repositorio.
- La licencia Apache-2.0 permite uso comercial, pero deben conservarse los archivos `LICENSE` y `NOTICE` incluidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean-guarded
- Version sin guard (v2): https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Codigo, evaluacion y datasets: https://github.com/skill-bridge/qwen4-ja-clean
- Desarrollador (Skillbridge Inc.): https://skillbridge.co.jp/
- Equipo Aile AI: https://skillbridge.co.jp/ai-kaihatsu-teigaku/
