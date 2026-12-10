# Ternii/Qwen4-35B-A3B-TR2.53-G-GGUF

## Resumen

Qwen4-35B-A3B-TR2.53-G es una cuantizacion ternaria del modelo Qwen4-35B-A3B de Alibaba (equipo Qwen), publicada por el usuario Ternii (Wai Chung). El modelo base es un transformer de tipo mixture-of-experts (MoE) con 55.518.065.792 parametros totales, de los cuales aproximadamente 3 mil millones estan activos por token (de ahi el sufijo A3B). Esta version traduce los pesos a trits (digitos -1, 0 y +1) mediante una tecnica propia denominada TR Quantisation, con calibracion de codigos mediante GPTQ, sin reentrenamiento.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo: el archivo GGUF ocupa 30,9 GB y, segun el autor, puede correr en MacBooks con Apple Silicon de 16 GB en adelante (con los expertos en SSD) o completamente en memoria a partir de 32 GB. Incluye ademas soporte para el DGX Spark de NVIDIA. Es un modelo solo de texto, sin codificador de vision, y con licencia Apache-2.0.

El punto critico es que requiere un llama.cpp parcheado: los tipos de tensor TQ9_128 y TQ27_128 no existen en el llama.cpp upstream, por lo que las builds estandar, LM Studio y Ollama no pueden cargarlo. El autor distribuye binarios precompilados para macOS arm64 (Metal) y Linux arm64 (CPU y CUDA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con hyper-connection mixers y tabla de embeddings n-gram |
| Parametros totales | 55.518.065.792 |
| Parametros activos | Aproximadamente 3B (sufijo A3B); no se detalla el reparto exacto por token |
| Longitud de contexto | Hasta 32k segun los ejemplos del autor (no se especifica el maximo oficial del modelo base) |
| Tipos de cuantizacion | Ternaria TR2.53-G: 2,53 trits por peso de media (2,25 trits en los 34,7B pesos no-embedding); hyper-connection mixers en Q8_0; routers, norms y tensores pequenos en 16 o 32 bits |
| Idiomas soportados | Ingles (segun la model card y los tags) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tipos de tensor TQ9_128 y TQ27_128, requieren llama.cpp parcheado) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura mixture-of-experts. Qwen4 incorpora dos componentes propios: hyper-connection mixers, que en esta cuantizacion se almacenan a 8 bits (Q8_0), y una tabla de embeddings n-gram de 20,5 mil millones de parametros que se almacena a 3 trits. El modelo no incluye codificador de vision ni capa de multi-token-prediction (MTP) utilizable: el autor construyo un archivo draft MTP y comprobo que resultaba mas lento que no usar drafting en un M5 Max (96,9 frente a 104,9 tokens/s con un token de draft).

Esta version concreta no ha sido reentrenada: es una traduccion de pesos BF16 de Qwen a representacion ternaria mediante TR Quantisation, con calibracion de codigos GPTQ (-G). La tabla de embeddings n-gram se lee fila a fila directamente desde el archivo, sin cargarse en la GPU, lo que explica que el GGUF ocupe 30,9 GB en lugar de los ~16,5 GB de una version anterior equivalente (Qwen3.6-35B-A3B TR2.25-G). Los datasets listados en los tags (OpenCodeInstruct, hendrycks_math, gsm8k, oasst2, aya_dataset) corresponden al material de calibracion o evaluacion, no a un entrenamiento nuevo.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento con modo thinking opcional: el flag `--reasoning off` desactiva el razonamiento previo; sin el, el modelo piensa antes de responder.
- Generacion y edicion de codigo (el autor menciona tareas de code edits entre sus pruebas de velocidad).
- Matematicas y resolucion de problemas (pruebas con prompts de matematicas).
- Redaccion de prosa y documentos.
- Drafting n-gram opcional en el runtime: adivina los siguientes tokens a partir del texto ya presente en la conversacion y el modelo los verifica en un lote; ayuda en respuestas que repiten el prompt.
- No soporta vision ni audio (modelo solo de texto).
- Soporte multilingue limitado al ingles segun la model card.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Asistente de programacion local en MacBook: con 16-24 GB de RAM el modelo puede ejecutarse con los expertos en SSD y una cache de 8.400 MiB, permitiendo autocompletado y edicion de codigo sin enviar datos a la nube; el drafting n-gram acelera las respuestas que repiten fragmentos del prompt, tipico en code edits.
- Chat conversacional privado en escritorio: el script de arranque del autor levanta un servidor local en el navegador (http://127.0.0.1:8080) y todo el procesamiento ocurre en la maquina, adecuado para conversaciones multi-turno con contexto de hasta 32k tokens.
- Razonamiento matematico asistido: el modo thinking permite al modelo desarrollar cadenas de razonamiento antes de responder; util para resolver problemas paso a paso en entornos educativos o de investigacion.
- Procesamiento de documentos largos: con contexto de 32k tokens puede resumir o analizar documentos extensos en una sola pasada, siempre que el contenido este en ingles.
- Despliegue en DGX Spark: los binarios Linux arm64 con CUDA y `-ngl 99` permiten usar el modelo en el dispositivo compacto de NVIDIA para inferencia de texto en laboratorio o prototipado.
- Evaluacion e investigacion de cuantizacion ternaria: el modelo sirve como banco de pruebas para estudiar el impacto de TR Quantisation en calidad y velocidad frente a los pesos BF16 originales.
- Prototipado de agentes de texto: aunque no se documenta tool calling, el servidor compatible con llama-server y `--jinja` permite integrarlo en pipelines propios que gestionen el bucle de herramientas externamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo reporta datos de velocidad:

| Escenario | Medida |
|---|---|
| M5 Max, sin drafting, un token de draft MTP | 104,9 tokens/s (sin MTP) frente a 96,9 tokens/s (con MTP) |
| iPhone 18 Pro Max con MTP | De -1 % a +7 % segun el prompt |
| MacBook Pro M5 Max 128 GB, en memoria | Datos de decode parcialmente disponibles; el autor remite a la tabla de su model card (truncada en la informacion recibida) |
| Memoria GPU en Mac a 32k de contexto | Aproximadamente 16 GiB |

## Requisitos de hardware

- VRAM/RAM: aproximadamente 16 GiB de memoria GPU en Mac a 32k de contexto; el archivo completo ocupa 30,9 GB, de los cuales unos 14 GB son la tabla de embeddings n-gram que no se carga en GPU.
- Mac con Apple Silicon: funciona en MacBook de 16-24 GB (experimental, expertos en SSD con cache de 8.400 MiB) y completamente en memoria a partir de 32 GB.
- DGX Spark de NVIDIA: soportado mediante los binarios Linux arm64 con CUDA y `-ngl 99`.
- GPU de escritorio (A100, H100, RTX 4090): no se documenta soporte en la informacion disponible; los binarios publicados son solo macOS arm64 y Linux arm64.
- Despliegue: exclusivamente mediante el llama.cpp parcheado del autor (release llama.cpp-tr-b11721-r12); no funciona en llama.cpp upstream, LM Studio ni Ollama.
- Ajustes recomendados por el autor: `-c 4096 -fa on --jinja -np 1 --reasoning off`; en Macs de 16-24 GB, variables `LLAMA_MOE_SSD=1`, `LLAMA_MOE_CACHE_MIB=8400`, `LLAMA_MOE_CACHE_MAX_BATCH=512`, `LLAMA_MOE_ASYNC=1` y `caffeinate` para evitar que la GPU baje de frecuencia.
- Throughput: 104,9 tokens/s en decode en un M5 Max de 128 GB sin drafting (greedy, thinking off).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TR2.53-G (este) | 55,5B totales, ~3B activos | hasta 32k documentado | ternaria 2,53 trits, GGUF | Apache-2.0 | llama.cpp parcheado (Ternii) |
| Qwen3.6-35B-A3B TR2.25-G (mismo autor) | no disponible en la informacion | no disponible | ternaria 2,25 trits, GGUF | Apache-2.0 (presumible) | llama.cpp parcheado (Ternii) |
| Qwen3.8-Flash-Next TR2.31-G (mismo autor) | 180B | no disponible | ternaria 2,31 trits, GGUF | no disponible | llama.cpp parcheado (Ternii) |
| Qwen4-35B-A3B (base, BF16) | 55,5B totales, ~3B activos | no disponible | BF16 | Apache-2.0 | llama.cpp upstream, vLLM, TGI, etc. |

No se dispone de datos de benchmarks que permitan comparar la calidad de esta cuantizacion frente a las alternativas.

## Limitaciones y advertencias

- Requiere un llama.cpp parcheado con los tipos de tensor TQ9_128 y TQ27_128; las builds estandar, LM Studio y Ollama no pueden cargarlo.
- Solo soporta ingles segun la model card; el rendimiento en castellano no esta documentado.
- Modelo solo de texto: no hay vision ni audio.
- El modo thinking genera respuestas mucho mas largas al mismo ritmo de tokens, lo que aumenta la latencia total percibida.
- El drafting n-gram cambia ligeramente las salidas (los empates cercanos pueden resolverse al contrario) y su precision no fue medida para este modelo.
- El autor advierte de que la capa MTP no aporta velocidad (incluso la reduce en M5 Max), por lo que no se incluye archivo draft.
- El sufijo TR2.53 puede inducir a confusion: la media de 2,53 trits incluye la tabla n-gram a 3 trits; el resto del modelo usa 2,25 trits, el mismo presupuesto que la version anterior.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- La licencia Apache-2.0 del modelo base permite uso comercial, pero conviene verificar las condiciones del runtime parcheado del autor para produccion.
- El soporte en 16-24 GB es experimental y depende del estado del SSD y de la cache de expertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ternii/Qwen4-35B-A3B-TR2.53-G-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime parcheado (llama.cpp): https://github.com/ternii-ai/tritq-vllm/tree/main/runtime/llama.cpp
- Binarios precompilados: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r12
- Script de arranque para Mac: https://github.com/ternii-ai/tritq-vllm/blob/main/mac/qwen4-35b.sh
- Version anterior del mismo autor: https://huggingface.co/Ternii/Qwen3.6-35B-A3B-TR2.25-G-GGUF
- Version de 180B del mismo autor: https://huggingface.co/Ternii/Qwen3.8-Flash-Next-TR2.31-G-GGUF
