# omko-ai/Qwen4-35B-A3B-AppleSilicon-36GB-MLX

## Resumen

Qwen4-35B-A3B-AppleSilicon-36GB-MLX es una build cuantizada en MLX del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, publicado por el usuario omko-ai. No es un modelo entrenado desde cero: es una redistribucion optimizada para ejecutarse en Macs con Apple silicon mediante el runtime oMLX.

La build ocupa 30,9 GB e esta pensada para equipos con 36 GB de memoria unificada o mas. Segun la model card, 22,6 GB de los pesos permanecen en memoria y 8,3 GB se leen desde el SSD gracias al mecanismo de offload N-gram, de modo que el modelo queda practicamente en el limite de RAM disponible en esas maquinas.

Su relevancia radica en la calidad de la cuantizacion: el autor reporta una KLD media de 0,080 respecto al modelo original, frente a 0,181 del checkpoint publico mas cercano en tamano (mlx-community oQ3e-mtp) y 0,294 de la build de 4 bits. Ademas conserva soporte de vision (entrada texto e imagen), decodificacion especulativa MTP y 20.480 tokens de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base Qwen4-35B-A3B; runtime MLX |
| Parametros totales | 35.000 millones (35B), segun nomenclatura del modelo base |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 20.480 tokens en esta build |
| Tipos de cuantizacion | 3 bits (tag "3-bit"); receta propietaria "Omko Fit v1" |
| Idiomas soportados | No disponible en la model card |
| Licencia | OOML (licencia propia "other"); el repo base apunta a Qwen/Qwen4-35B-A3B |
| Formato de pesos | safetensors para MLX (libreria mlx); repo de 30,9 GB |
| Entrada | Texto e imagen (pipeline image-text-to-text) |
| Runtime requerido | oMLX 0.8.5 o superior, macOS 15 o superior, Apple silicon |
| Memoria recomendada | 36 GB o mas |
| Decodificacion especulativa | MTP (multi-token prediction) habilitada automaticamente |
| Requiere trust_remote_code | Si (tokenizer como codigo Python) |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen/Qwen4-35B-A3B, es una arquitectura de mezcla de expertos con 35B parametros totales y 3B activados por token. Esta build conserva esa estructura y la adapta a MLX (el framework de Apple para inferencia en Apple silicon). No se especifican en la informacion disponible los detalles de entrenamiento del modelo base: numero de tokens, composicion del dataset, ni si se aplicaron RLHF o DPO.

La innovacion tecnica de esta build concreta reside en la cuantizacion y el esquema de memoria. Emplea 3 bits y una receta llamada "Omko Fit v1", con campos de configuracion especificos para offload en SSD (deepseek_v41_engram_ssd_offload, hy4_engram_ssd_offload, qwen4_ple_ssd_offload). La decodificacion especulativa mediante MTP se activa de forma automatica, lo que acelera la generacion al predecir varios tokens por paso. Tambien conserva la torre de vision del modelo original, lo que permite entrada de imagenes.

## Capacidades

- Generacion de texto conversacional (pipeline conversational) en multiples turnos.
- Entrada multimodal: texto e imagen (image-text-to-text).
- Vision: interpretacion de imagenes combinada con texto.
- Decodificacion especulativa MTP activada por defecto para reducir latencia.
- Contexto de 20.480 tokens.
- Compatible con API OpenAI-compatible a traves de oMLX en `http://localhost:8000/v1`.
- Uso como backend para agentes y aplicaciones que consuman esa API.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible de forma explicita en la model card.

## Casos de uso

- **Asistentes de escritorio en Mac locales**: al ejecutarse en oMLX con API compatible con OpenAI, se puede integrar como backend de aplicaciones de chat o editores sin salir del equipo, aprovechando los 20.480 tokens de contexto para conversaciones largas.
- **Analisis de imagenes con texto en local**: gracias al soporte image-text-to-text, sirve para describir capturas, extraer texto de documentos escaneados o responder preguntas sobre imagenes sin enviar datos a la nube.
- **Desarrollo asistido en Apple silicon**: un modelo de 35B con 3B activos ofrece razonamiento de calidad media-alta en un portatil, util para autocompletado de codigo y revision de fragmentos en entornos de desarrollo locales.
- **Generacion de resumenes y extraccion de informacion de contexto medio**: con 20k tokens de ventana, permite procesar informes, articulos o hilos largos en una sola pasada en un Mac de 36 GB o mas.
- **Prototipado de agentes**: la API OpenAI-compatible de oMLX permite conectar frameworks de agentes (LangChain, AutoGen, etc.) contra un endpoint local sin coste de tokens.
- **Procesamiento de documentos con privacidad**: al mantenerse los datos en el equipo y no requerir conexion externa, encaja en casos con requisitos de soberania de datos o confidencialidad.
- **Evaluacion comparativa de cuantizaciones**: la disponibilidad de builds Hermana (24 GB, 48 GB) permite medir el impacto de la cuantizacion en calidad (KLD) y velocidad sobre el mismo modelo base.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Reporta metricas de fidelidad respecto al modelo original (KLD media y porcentaje de "same top token") y velocidad de generacion medida en un Mac mini con Apple M5 Pro (48 GB) en oMLX:

| Build | Tamano (GB) | KLD media (menor es mejor) | Same top token | Velocidad (tok/s) |
|---|---|---|---|---|
| tc3oliver oQ4h-hc8-ple2-mtp | 30,06 | 0,100 | 91,3% | no disponible |
| **Omko MLX 36GB (esta build)** | **30,86** | **0,080** | **91,9%** | **89** |
| mlx-community oQ3e-mtp | 30,86 | 0,181 | 87,8% | 95,1 |
| Chungulus MXFP4 | 32,12 | 0,352 | 81,3% | no disponible |
| mlx-community 4bit | 32,15 | 0,294 | 83,3% | no disponible |

Comparativa entre builds de este mismo modelo (autor omko-ai):

| Build | Tamano | Para Macs con | Entrada | KLD media | Same top token | Velocidad (tok/s) |
|---|---|---|---|---|---|---|
| Omko MLX 24GB | 23,7 GB | 24 GB o mas | Solo texto | 0,241 | 86,1% | 75 |
| Omko MLX 36GB (esta build) | 30,9 GB | 36 GB o mas | Texto e imagen | 0,080 | 91,9% | 89 |
| Omko MLX 48GB | 34,9 GB | 48 GB o mas | Texto e imagen | 0,060 | 93,0% | 84 |

## Requisitos de hardware

- **Memoria**: Mac con Apple silicon y 36 GB de memoria unificada o mas. La build pesa 30,9 GB; con el offload SSD N-gram activado, el consumo en RAM es de aproximadamente 23 GB (22,6 GB en memoria y 8,3 GB leidos del SSD).
- **GPU**: unicamente GPUs integradas de Apple silicon (serie M). No es ejecutable en GPU NVIDIA ni AMD por el formato MLX.
- **Consumer GPU**: si, en Macs consumer con Apple M-series y 36 GB o mas; no cabe en Macs de 24 GB (para esas existe la build de 24 GB, solo texto).
- **Requisito de sistema**: macOS 15 o superior y oMLX 0.8.5 o superior (se recomienda evitar versiones rc).
- **Opciones de despliegue**: solo oMLX (aplicacion o CLI `omlx-cli serve`), que expone una API compatible con OpenAI. No es compatible con vLLM, llama.cpp, Ollama ni TGI para este formato.
- **Throughput estimado**: 89 tok/s en un Mac mini con Apple M5 Pro (48 GB) en oMLX; la build mlx-community oQ3e-mtp alcanza 95,1 tok/s, y la variante de 24 GB, 75 tok/s.
- **Requisitos de configuracion**: activar "Trust Remote Code" (el tokenizer es codigo Python) y "SSD N-gram Offload". En Macs de 36 GB se recomienda desactivar MTP para prompts de 20k a 32k tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Omko MLX 36GB (esta build)** | 35B totales / 3B activos | 20.480 | KLD 0,080; same top 91,9%; 89 tok/s | OOML | Hugging Face (omko-ai) |
| mlx-community oQ3e-mtp | 35B / 3B | no disponible | KLD 0,181; same top 87,8%; 95,1 tok/s | segun repo base | Hugging Face (mlx-community) |
| mlx-community 4bit | 35B / 3B | no disponible | KLD 0,294; same top 83,3% | segun repo base | Hugging Face (mlx-community) |
| tc3oliver oQ4h-hc8-ple2-mtp | 35B / 3B | no disponible | KLD 0,100; same top 91,3% | segun repo base | Hugging Face |
| Chungulus MXFP4 | 35B / 3B | no disponible | KLD 0,352; same top 81,3% | segun repo base | Hugging Face |

Todas son cuantizaciones del mismo modelo base Qwen/Qwen4-35B-A3B; la diferencia clave es la fidelidad respecto al original (KLD) y el soporte de vision. Las builds "oQ3e" ofrecen algo mas de throughput pero peor fidelidad y contexto/offload no detallados.

## Limitaciones y advertencias

- **Licencia restrictiva**: la build usa la licencia "OOML", distinta de la del modelo base; su texto no esta en la informacion disponible. Antes de uso comercial hay que revisar `LICENSE` en el repo y, en su caso, las condiciones de Qwen/Qwen4-35B-A3B.
- **Requisito de confianza en codigo remoto**: el tokenizer es codigo Python que exige activar `trust_remote_code`, lo que implica ejecutar codigo del autor; audita el contenido antes de habilitarlo en entornos sensibles.
- **Solo Apple silicon**: no es ejecutable en GPU NVIDIA/AMD; no hay soporte para vLLM, llama.cpp, Ollama ni TGI. El despliegue queda atado a oMLX.
- **Margen de memoria ajustado**: con 36 GB, la build consume ~23 GB en RAM mas offload desde SSD; prompts de 20k a 32k requieren desactivar MTP, lo que reduce la latencia.
- **Idiomas no verificados**: no se documentan los idiomas soportados; conviene evaluar la calidad del castellano antes de usar en produccion.
- **KLD no nula**: aunque 0,080 es bajo, supone una deriva respecto al modelo original; en tareas sensibles (razonamiento matemático fino, codigo con APIs recientes) puede notarse frente al original en precision completa.
- **Riesgo de alucinacion**: como todo LLM, puede inventar hechos y referencias; no hay datos de evaluacion especifica de la build frente al original.
- **Sesgos**: no disponible en la informacion proporcionada.
- **Receta propietaria**: "Omko Fit v1" y los ficheros de configuracion de offload (deepseek_v41_engram_ssd_offload, hy4_engram_ssd_offload, qwen4_ple_ssd_offload) son especificos del autor y del runtime; cambios en versiones futuras de oMLX pueden romper la configuracion.
- **Velocidad**: 89 tok/s es inferior a la de mlx-community oQ3e-mtp (95,1 tok/s), un compromiso a favor de la fidelidad.

## Enlaces

- Build en Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-36GB-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build hermana de 24 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX
- Build hermana de 48 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-48GB-MLX
- Repositorio oMLX: https://github.com/jundot/omlx
- Release oMLX 0.8.5 (macOS 26/27): https://github.com/jundot/omlx/releases/download/v0.8.5/oMLX-0.8.5-macos26-27.dmg
- Release oMLX 0.8.5 (macOS 15): https://github.com/jundot/omlx/releases/download/v0.8.5/oMLX-0.8.5-macos15-sequoia.dmg
- Receta Omko Fit v1 (changelog): https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Instalador de uv: https://docs.astral.sh/uv/
