# shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-38GB

## Resumen

Mistral-5-Nano-LookAtMyQuant-38GB es una cuantizacion del modelo Mistral 5 Nano (checkpoint base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, una arquitectura MoE de 95.000 millones de parametros totales y 7.000 millones activos) publicada por el usuario shinmegamiboson. El trabajo reduce el peso residente de 58,24 GB a 38,38 GB (40,02 GB en disco), un 34% menos de memoria, manteniendo la ejecucion tanto en GPU NVIDIA como en Apple Silicon mediante el runtime propio `lamq` (LookAtMyQuant, version 0.8.8 o superior).

La relevancia de esta publicacion es practica: permite servir un modelo MoE de ~95B en equipos con 16-24 GB de VRAM o en Macs con memoria unificada moderada, gracias a la combinacion de cuantizacion agresiva de los expertos enrutados (Row Trellis a 2,5-3,5 bits por peso) y streaming de expertos desde disco o memoria host. El autor reporta que la version cuantizada iguala o supera ligeramente al checkpoint original en razonamiento, codigo y recuperacion de contexto largo hasta 131.072 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 32 capas de linear attention + 8 capas de sparse attention de una sola cabeza, 28 capas de mezcla de expertos |
| Parametros totales | 95.000 millones (modelo base NemoChonk-Nano-95B-A7B) |
| Parametros activos | 7.000 millones (A7B) |
| Longitud de contexto | 131.072 tokens (verificado en tareas de recuperacion) |
| Tipos de cuantizacion | Row Trellis 2,5-3,5 bits en expertos enrutados; Lloyd-Max 8 bits en linear-attention, shared-expert, sparse-attention, FFN denso y output head; BF16 en proyecciones latentes y embeddings |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | Pesos propietarios del runtime `lamq` (no GGUF ni safetensors estandar documentados); repo de 78,4 GB en Hugging Face |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido que intercala 8 capas de sparse attention de una sola cabeza con 32 capas de linear attention, y contiene 28 capas de mezcla de expertos. Esta combinacion reduce drasticamente el coste del cache de inferencia: las 32 capas de linear attention almacenan un estado recurrente fijo de 28,4 MB por secuencia, mientras que las 8 capas de sparse attention guardan KV en FP8 nativo a unos 4,6 KB por token, lo que equivale a aproximadamente 0,67 GB por secuencia a 131.072 tokens.

La cuantizacion aplicada por el autor usa Row Trellis a 2,5-3,5 bits por peso (antes de escalas) para empaquetar los expertos enrutados, Lloyd-Max de 8 bits para el resto de matrices lineales y BF16 para proyecciones latentes y embeddings. Las filas de embedding se leen desde disco con `os.pread`, de modo que la tabla de vocabulario no consume VRAM. El runtime `lamq` soporta streaming de expertos desde disco (preset de Mac) o desde memoria host (presets pequenos de CUDA), ademas de decodificacion especulativa opcional mediante un modelo drafter separado y un encoder de imagen opcional. No se dispone de datos sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de razonamiento configurable (presupuesto de hasta 32.768 tokens y "max reasoning effort").
- Resolucion de problemas de matematicas de competicion (AIME 2025) y ciencia (GPQA Diamond).
- Generacion de codigo evaluada en LiveCodeBench v6.
- Recuperacion de informacion en contexto largo: multi-needle retrieval y three-hop retrieval hasta 131.072 tokens.
- Conocimiento factual en modo closed-book (TriviaQA).
- Capacidad multimodal opcional mediante un encoder de imagen Pixtral publicado en un repositorio separado (ChartQA y DocVQA reportados alli).
- Decodificacion especulativa opcional con modelo drafter dedicado (`Mistral-5-Nano-LookAtMyQuant-mtp`).
- Servidor compatible con la API de OpenAI (`/v1/chat/completions` con streaming) y sesion de chat en terminal.
- Soporte de tool calling y agentes: no documentado explicitamente en la informacion disponible.

## Casos de uso

- Inferencia de un MoE de 95B en estacion de trabajo con 16-24 GB de VRAM: el preset `16gb` de CUDA hace streaming de expertos desde memoria host, permitiendo ejecutar el modelo en GPUs consumer de gama alta sin adquirir hardware de datacenter.
- Ejecucion local en Apple Silicon: el preset `24gb_mac` con `--cache-gb` configurable permite servir el modelo en Macs con memoria unificada, util para desarrollo offline y prototipado sin coste de API.
- Razonamiento matematico y cientifico de alta dificultad: con 88,33% en AIME 2025 y 90,00% en GPQA Diamond, es adecuado para pipelines de resolucion de problemas tecnicos donde se necesita un presupuesto de razonamiento largo.
- Asistencia de programacion en produccion: 68,00% en LiveCodeBench v6 y soporte de servidor OpenAI-compatible permiten integrarlo como backend de herramientas de autocompletado o revision de codigo.
- Analisis de documentos largos y recuperacion multi-salto: con 100% en tareas de recuperacion hasta 131.072 tokens, sirve para QA sobre contratos, informes o bases de conocimiento extensas.
- Procesamiento de graficos y documentos escaneados: acoplando el encoder de imagen Pixtral opcional (`--vision auto`) se habilita extraccion de datos de ChartQA y DocVQA.
- Servicio de chat multi-turno con contexto extenso: el bajo coste de cache (28,4 MB de estado recurrente + ~0,67 GB de KV a 131k tokens) hace viable mantener muchas sesiones concurrentes en un solo servidor.

## Benchmarks y rendimiento

Evaluacion comparativa del modelo cuantizado (38 GB) frente al checkpoint original, sobre NVIDIA H100 y H200, con temperatura 1,0, min-p 0,005 y presupuesto de 32.768 tokens:

| Prueba | Intentos | Precision 38 GB | Precision original |
|---|---:|---:|---:|
| Razonamiento y codigo (global) | 240 | 80,42% | 77,50% |
| Razonamiento y codigo (solo respuestas completas) | 192 | 96,02% | 94,90% |
| AIME 2025 | 60 | 88,33% | 81,67% |
| GPQA Diamond | 80 | 90,00% | 87,50% |
| LiveCodeBench v6 | 100 | 68,00% | 67,00% |
| TriviaQA (closed-book) | 200 | 80,50% | 80,50% |
| Multi-needle retrieval | 12 | 100,00% | 100,00% |
| Three-hop retrieval | 12 | 100,00% | 91,67% |
| Retrieval a 32.768 tokens | 8 | 100,00% | 100,00% |
| Retrieval a 65.536 tokens | 8 | 100,00% | 100,00% |
| Retrieval a 131.072 tokens | 8 | 100,00% | 87,50% |
| Todas las tareas de retrieval | 24 | 100,00% | 95,83% |

Resultados pareados (solo un modelo acierta): 11 victorias del modelo de 38 GB frente a 4 del original sobre 240 intentos (McNemar p = 0,118); en los 192 intentos donde ambos terminaron, 3 frente a 1 (p = 0,625). Las diferencias no son estadisticamente significativas. Los resultados de ChartQA y DocVQA se publican en el repositorio del encoder de imagen, no en esta model card.

## Requisitos de hardware

- VRAM residente: 38,38 GB de pesos en memoria (40,02 GB en disco), segun el autor. Existen presets de 16 GB y 24 GB que hacen streaming de expertos desde memoria host o disco.
- GPU recomendadas: NVIDIA H100 y H200 para la evaluacion oficial; cualquier GPU CUDA con al menos 16 GB de VRAM puede usar los presets con streaming.
- Apple Silicon: preset `24gb_mac` con cache de expertos configurable mediante `--cache-gb` (por ejemplo, 10 GB).
- Cabe en GPU consumer de gama alta (RTX 4090 de 24 GB) usando el preset de 16 GB con streaming de expertos; el preset de 12 GB corresponde al modelo de 24 GB, no a este de 38 GB.
- Opciones de despliegue: runtime `lamq` (LookAtMyQuant >= 0.8.8) con subcomandos `generate`, `chat` y `serve`; servidor OpenAI-compatible en el puerto configurable. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo confirma replay exacto de CUDA Graph frente a ejecucion directa en los 75 workers de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|
| Mistral-5-Nano-LookAtMyQuant-38GB | 95B totales / 7B activos (MoE) | 131.072 tokens | mistral-5-ecosystem-open-weight-license | Pesos `lamq`, 38,38 GB residentes |
| Mistral 5 Nano original (NemoChonk-Nano-95B-A7B-Preview) | 95B totales / 7B activos (MoE) | 131.072 tokens | mistral-5-ecosystem-open-weight-license | Checkpoint original, 58,24 GB residentes |
| Mistral-5-Nano-LookAtMyQuant-24GB | 95B totales / 7B activos (MoE) | 131.072 tokens | mistral-5-ecosystem-open-weight-license | Pesos `lamq`, preset de 12 GB disponible |

No se dispone de datos de otros modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,5-3,5 bits en expertos enrutados introduce perdida de precision no cuantificada de forma independiente; las diferencias frente al original en las pruebas pareadas no alcanzan significacion estadistica, pero tampoco se ha demostrado equivalencia formal.
- Los resultados de razonamiento incluyen 39 respuestas truncadas sobre 240 intentos (16,25%), que se contabilizan como incorrectas; en produccion con presupuestos de tokens menores el truncamiento puede aumentar.
- La evaluacion se realizo exclusivamente en H100 y H200; no hay datos de rendimiento en GPUs consumer ni en Apple Silicon.
- El runtime `lamq` es obligatorio: los pesos no estan en formatos estandar (GGUF, safetensors) y no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita la integracion en infraestructuras existentes.
- La licencia `mistral-5-ecosystem-open-weight-license` ("other") impone restricciones que deben revisarse antes de cualquier uso comercial; no se detallan en la informacion disponible.
- No se documentan idiomas soportados ni sesgos conocidos.
- El modelo tiene 81 descargas y 0 likes en Hugging Face, con fecha de creacion de diciembre de 2026; es una publicacion de terceros, no oficial de Mistral AI, por lo que la reproducibilidad y el soporte dependen del autor.
- El modelo base es un checkpoint "Preview" (NemoChonk-Nano-95B-A7B-Preview), lo que implica posible inestabilidad o cambios en versiones posteriores.
- El soporte de tool calling y de agentes no esta documentado; no debe asumirse en disenos de produccion sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-38GB
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo drafter (decodificacion especulativa): https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-mtp
- Encoder de imagen (Pixtral, ChartQA y DocVQA): https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-vision
- Version de 24 GB: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-24GB
- Version de 32 GB: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-32GB
- Runtime LookAtMyQuant en PyPI: `pip install lookatmyquant` (Apple Silicon) / `pip install 'lookatmyquant[cuda]'` (NVIDIA CUDA)
