# Xylolabs/gemma-4-E4B-GGUF

## Resumen

Xylolabs/gemma-4-E4B-GGUF es la conversión a formato GGUF y la cuantización de google/gemma-4-E4B, el modelo multimodal de tamano pequeno de la familia Gemma 4 desarrollada por Google DeepMind. Xylolabs, un tercero especializado en cuantizacion, publica los pesos en GGUF listos para su uso con llama.cpp, incluyendo tanto los pesos de texto cuantizados como los proyectores multimodales (`mmproj`) en Q8_0 y BF16.

El modelo base pertenece a la gama E (edge/on-device) de Gemma 4, disenada para ejecutarse en portatiles, GPUs de consumo y dispositivos moviles. Segun la model card del modelo base, Gemma 4 procesa texto, imagen, video y audio, soporta mas de 140 idiomas y ofrece una ventana de contexto de 128K tokens en los modelos pequenos (E2B, E4B) y de 256K en los medianos. La variante E4B incorpora audio de forma nativa, razonamiento con modos de pensamiento configurables, soporte nativo de function calling y de rol `system`.

La relevancia de esta ficha radica en que permite desplegar un modelo multimodal de la familia Gemma 4 en hardware modesto: segun la model card de Xylolabs, la cuantizacion `Q4_K_M-proj8` cabe en una GPU de 8 GB con 32K de contexto, con una fidelidad top-1 del 93,765% frente a los pesos BF16 en WikiText-2. El repo pesa 12,0 GB y el modelo tiene 7.518.069.290 parametros segun los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B; multimodal texto, imagen, video y audio) |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | No aplica (el base E4B es de arquitectura densa; el MoE corresponde a la variante 26B A4B) |
| Longitud de contexto | 128K tokens en el modelo base E4B (hasta 256K en los modelos medianos de Gemma 4) |
| Tipos de cuantizacion | GGUF: al menos Q4_K_M y Q4_K_M-proj8 (con proyectores multimodales Q8_0 y BF16); matriz de importancia `.imatrix` incluida |
| Idiomas soportados | El modelo base declara mas de 140 idiomas; la model card del repo GGUF declara `en` y `ko` |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`library_name: gguf`), compatible con llama.cpp |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B es un transformer denso de ~7,5 mil millones de parametros perteneciente a la gama E4B de Gemma 4. Google DeepMind describe la familia Gemma 4 como multimodal: procesa texto e imagen en todas las variantes, y audio y video de forma nativa en los modelos E2B, E4B y 12B. La familia combina arquitecturas densas y Mixture-of-Experts (los modelos son E2B, E4B, 12B, 26B A4B y 31B), con optimizacion para ejecucion local en dispositivos. Todos los modelos se disenan con modos de pensamiento configurables, soporte nativo del rol `system`, function calling nativo y capacidad agente.

La model card del upstream no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Lo que si se documenta es el proceso de cuantizacion de Xylolabs: conversion de los pesos a GGUF y cuantizacion Q4_K_M empleando una matriz de importancia (`.imatrix` de 3,95 MB), con colaboracion de proyectores multimodales (mmproj) en Q8_0 y BF16. El changelog indica que el 2026-12-07 se reconstruyo `Q4_K_M-proj8` con embeddings por capa en F32 y una matriz de importancia actualizada. El evaluador compara la fidelidad de las cuantizaciones frente a los pesos BF16 usando WikiText-2.

## Capacidades

- Generacion de texto, razonamiento con modos de pensamiento configurables (etiquetas think en el modelo base).
- Codigo y capacidades agenticas mejoradas segun la documentacion de Gemma 4, con soporte nativo de function calling.
- Multimodalidad: entrada de texto, imagen (con soporte de relacion de aspecto y resolucion variable) y audio nativo en E4B; el modelo base afirma soporte de video.
- Soporte multilenguaje amplio: mas de 140 idiomas declarados en el modelo base; la ficha del GGUF declara ingles y coreano.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Ejecucion con llama.cpp mediante `llama-completion` (texto) y `llama-mtmd-cli` (multimodal con `--mmproj`).
- Compatible con endpoints (tag `endpoints_compatible` del Hub).
- Capacidades de agente y razonamiento multi-paso segun la documentacion de la familia.

## Casos de uso

- Asistente multimodal en portatil: ejecutar el modelo en llama.cpp con el proyector `mmproj` Q8_0 permite razonar sobre imagenes y audio en local, sin GPU de gran formato, para prototipado o uso personal.
- Atencion al cliente multilingue: el modelo base cubre mas de 140 idiomas y tiene contexto de 128K tokens, adecuado para conversaciones multi-turno con historial largo; la cuantizacion Q4_K_M-proj8 entra en 8 GB de VRAM con 32K de contexto.
- Generacion de codigo en pipelines locales: el soporte nativo de function calling y la documentacion de mejoras en coding de Gemma 4 permiten integrarlo en flujos de autocompletado o revision en entornos sin conexion.
- Agentes autonomos de bajo coste: function calling nativo, modo pensamiento configurable y contexto de 128K permiten construir agentes multi-paso en GPU de consumo.
- Analisis de audio y transcripcion asistida: E4B soporta audio de forma nativa, util para resumir reuniones o procesar notas de voz en local.
- Procesamiento de documentos con imagenes: el soporte de imagen con resolucion variable permite extraer informacion de capturas, formularios o graficos en un pipeline sobre llama.cpp.
- Prototipado e investigacion de cuantizacion: la disponibilidad de la `.imatrix`, de metricas KL y top-1 frente a BF16 y de comparativas en `BENCHMARKS.md` lo convierte en un caso de estudio reproducible para evaluar cuantizaciones GGUF.

## Benchmarks y rendimiento

La model card de Xylolabs publica metricas de fidelidad de las cuantizaciones frente a los pesos BF16 en WikiText-2 (KL divergencia y acuerdo top-1). No constan resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | Pesos en GPU (-ngl 99) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M-proj8 | 5.328 GB | 3.375 GB | 0.018954 | 93.765% | 0.017435 | 94.500% |
| Xylolabs Q4_K_M | 5.126 GB | 3.173 GB | 0.027166 | 92.505% | 0.024118 | 93.578% |

Nota: la model card aclara que las cifras miden los pesos que `-ngl 99` coloca en VRAM sin contexto, y que llama.cpp lee los embeddings por capa del fichero.

## Requisitos de hardware

- VRAM estimada: la cuantizacion Q4_K_M-proj8 cabe en una GPU de 8 GB con 32K de contexto; el propio repo ocupa 12,0 GB en disco, y los ficheros Q4_K_M pesan 5,126 GB (Q4_K_M) y 5,328 GB (Q4_K_M-proj8).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M-proj8 con 32K de contexto; no se documentan requisitos para contextos mayores ni para BF16.
- GPU de consumo: si, los ficheros Q4_K_M estan disenados para GPUs de 8 GB; el modelo base Gemma 4 E4B apunta a portatiles y dispositivos moviles.
- Despliegue: llama.cpp (build especifica o superior indicada en la model card, commit cd959bae99ff4bed22bef2604f45241c09bbb8c8), con `llama-completion` para texto y `llama-mtmd-cli` para multimodal; no se documentan otras opciones (vLLM, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-GGUF | ~7,52B | 128K (base E4B) | Apache 2.0 | GGUF (Q4_K_M, proj8) | Cuantizacion de terceros; multimodal con mmproj |
| google/gemma-4-E4B (base) | ~7,52B | 128K | Apache 2.0 | Original (no GGUF en esta info) | Modelo de referencia; multimodal con audio |
| google/gemma-4-E2B | No disponible | 128K (modelos pequenos) | Apache 2.0 | No disponible | Variante mas pequena de la misma familia |
| google/gemma-4-12B | No disponible | 256K (modelos medianos) | Apache 2.0 | No disponible | Variante mediana, con audio nativo |

No se dispone en la informacion proporcionada de comparativas publicadas frente a cuantizaciones GGUF de otros autores ni frente a modelos de otras familias.

## Limitaciones y advertencias

- La model card del GGUF declara solo `en` y `ko` como idiomas, aunque el modelo base afirma mas de 140; conviene validar el rendimiento real en el idioma objetivo.
- La ficha del GGUF esta marcada como `base-model`: no es una variante instruction-tuned, por lo que requiere plantillas de prompt adecuadas (la model card sugiere `--jinja` con una plantilla simple para el base).
- Riesgo de alucinacion no cuantificado en esta informacion; los modelos cuantizados introducen divergencia adicional frente a BF16 (KL ~0,019 en WikiText-2 para Q4_K_M-proj8).
- Las metricas de fidelidad se miden en WikiText-2 y no cubren tareas de codigo, matematicas o multimodalidad.
- Requiere una build concreta de llama.cpp o posterior para funcionar; versiones antiguas pueden no soportar Gemma 4 o los proyectores multimodales.
- La licencia Apache 2.0 se hereda del modelo base; la reempaquetadora no anade restricciones, pero conviene revisar la licencia de google/gemma-4-E4B para usos comerciales.
- Los datos de latencia, throughput y requisitos fuera de 8 GB/32K no estan disponibles.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Model card del base (revision fijada): https://huggingface.co/google/gemma-4-E4B/blob/11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd/README.md
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- GitHub de Google Gemma: https://github.com/google-gemma
- Pagina de Google DeepMind Gemma: https://deepmind.google/models/gemma/
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- llama.cpp (build recomendada): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Guia de ejecucion Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-e4b-gguf/
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos del repo: https://huggingface.co/Xylolabs/gemma-4-E4B-GGUF/blob/main/BENCHMARKS.md
