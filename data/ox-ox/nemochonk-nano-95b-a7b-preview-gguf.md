# ox-ox/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es una conversion a formato GGUF del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por Mistral AI. La conversión la firma el usuario ox-ox y está pensada para su uso con llama.cpp, con soporte específico para Apple Silicon (Metal) y para el encabezado de predicción multi-token (MTP) que acelera la decodificación.

El modelo cuenta con 95.192.439.439 parámetros totales con aproximadamente 7 mil millones activos por token (A7B), lo que lo sitúa en la categoría de modelos MoE de gran tamaño total pero coste de inferencia reducido. La conversión preserva los pesos MXFP4 originales de los expertos de Mistral y el tronco en BF16, sin recuantizar, e incluye archivos opcionales para el codificador de visión y el cabezal MTP de borrador.

Su relevancia actual radica en que permite ejecutar un modelo de 95B parámetros en un Mac de 128 GB de memoria unificada a velocidades de 28-35 tokens por segundo, algo inviable con modelos densos de tamaño equivalente. El soporte en llama.cpp master se incorporó el 17 de diciembre mediante el PR #35028.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer con capas recurrentes; tronco BF16, expertos MXFP4 |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7B (A7B) |
| Longitud de contexto | Hasta 128k tokens verificados en recuperación de clave; configuración de ejemplo con -c 16384 |
| Tipos de cuantizacion | MXFP4 (expertos, pesos originales de Mistral) + BF16 (tronco); sin recuantización |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Experts con 95.192.439.439 parámetros totales y aproximadamente 7B activos por token. La conversión GGUF mantiene los expertos en MXFP4 tal como los publicó Mistral y el tronco en BF16, con escalas FP8 que actúan como rejilla de redondeo (no como multiplicador). El modelo incluye capas recurrentes, lo que se refleja en el mecanismo de rollback del borrador MTP en la rama de Théophile Lafargue (eauchs).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La innovación técnica destacable en esta conversión es el soporte de decodificación especulativa mediante un cabezal MTP (multi-token prediction) que actúa como modelo borrador, con un máximo recomendado de un token de borrador para mantener la tasa de aceptación. También se incluye un codificador de visión opcional (mmproj) y soporte de "reasoning effort" configurable en la petición (low, high, max).

## Capacidades

- Generación de texto conversacional con plantilla de chat incluida en el archivo GGUF.
- Razonamiento con nivel de esfuerzo configurable mediante el parámetro reasoning_effort (low, high por defecto, max).
- Capacidad de visión mediante el codificador mmproj opcional (3,4 GB).
- Soporte de tool calling / function calling verificado en llama-server.
- Decodificación especulativa mediante cabezal MTP para acelerar la generación (hasta 35,6 tok/s en M3 Max con 1 token de borrador).
- Ventana de contexto larga: recuperación de clave correcta verificada en 1k, 4k, 11k, 32k, 64k y 128k tokens.
- Capacidades multilingües: no disponible en la información proporcionada.
- Compatible con endpoints (tag endpoints_compatible).

## Casos de uso

- Asistente conversacional local en Mac de 128 GB: el modelo cabe en memoria unificada y ofrece 28-35 tok/s con Metal, adecuado para uso personal o de desarrollo sin GPU dedicada.
- Procesamiento de documentos largos: la ventana de contexto verificada hasta 128k tokens permite resumir, extraer información y responder preguntas sobre contratos, informes o bases de código extensas.
- Análisis de imágenes con el codificador mmproj: descripción de capturas, extracción de texto de imágenes y preguntas visuales integradas en el flujo de llama-server.
- Agentes con tool calling: el soporte verificado de function calling permite construir agentes que invocan APIs, ejecutan comandos o consultan bases de datos en pipelines multi-paso.
- Razonamiento con esfuerzo ajustable: usar reasoning_effort=low para tareas rápidas de clasificación o extracción, y high/max para problemas matemáticos o de planificación complejos.
- Generación de código asistida en local: integrable en editores o scripts mediante llama-server con la API compatible de OpenAI, sin depender de servicios en la nube.
- Decodificación especulativa en producción: el cabezal MTP separado permite acelerar la generación en un 17-25 % adicional (33,6-35,6 frente a 28,4-28,7 tok/s) cuando la latencia es crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad de inferencia en un M3 Max de 128 GB con Metal y decodificación greedy:

| Metrica | llama.cpp master | Rama eauchs |
|---|---|---|
| Generacion | 28,7 tok/s | 28,4 tok/s |
| MTP draft, 1 token | 33,6 tok/s | 35,6 tok/s |
| MTP draft, 3 tokens | 28,3 tok/s | 31,0 tok/s |
| Prompt, 1k tokens | 787-860 tok/s | no disponible |
| Prompt, 11k tokens | 417 tok/s | no disponible |
| Prompt, 64k tokens | 379 tok/s | no disponible |
| Prompt, 128k tokens | 278 tok/s | no disponible |
| Cache de contexto a 139k tokens | 1,5 GB | no disponible |
| Tiempo de carga | 6-12 s | no disponible |

## Requisitos de hardware

- VRAM/memoria estimada: el archivo principal ocupa 58,0 GB (dos partes); con MTP y mmproj se añaden 5,1 GB y 3,4 GB respectivamente. La versión con MTP integrado ocupa 59,9 GB. Se recomienda un Mac con 128 GB de memoria unificada; el autor indica que no cabe en 128 GB la variante Flash 422B.
- GPU recomendadas: Apple Silicon con Metal (M3 Max de 128 GB es la referencia medida). No se proporcionan datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible en la información proporcionada; el tamaño de 58 GB supera la VRAM de tarjetas consumer habituales.
- Opciones de despliegue: llama.cpp (master desde el 17 de diciembre, PR #35028; o rama eauchs con commit ea376968d). Se compilan llama-server, llama-cli y llama-mtmd-cli. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 28,7 tok/s de generación y 787-860 tok/s de prompt a 1k en M3 Max; el rendimiento cae un tercio o más cuando la máquina está caliente.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. El único modelo mencionado es la variante Flash 422B del mismo ecosistema, que no cabe en 128 GB y por tanto no se incluye en este repositorio.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B (este) | 95,2B totales / ~7B activos | hasta 128k verificados | mistral-5-ecosystem-open-weight-license | GGUF en Hub |
| NemoChonk Flash 422B | no disponible | no disponible | no disponible | mencionado, no incluido (no cabe en 128 GB) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta; como modelo de lenguaje generativo, aplican los riesgos habituales.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados; el contexto verificado llega a 128k tokens en recuperación de clave, pero la configuración de ejemplo usa 16k.
- Restricciones de licencia: licencia mistral-5-ecosystem-open-weight-license (other); revisar los términos antes de uso comercial. Los pesos son de Mistral; la conversión no está afiliada a Mistral.
- Caveats de producción: el soporte en llama.cpp master rechaza el archivo con el cabezal MTP integrado (hay que cargar el modelo plano y el borrador por separado); la rama eauchs es necesaria para el archivo con MTP embebido. El rendimiento cae un tercio o más con la máquina caliente. En CPU los logits difieren ligeramente de Metal. Un solo token de borrador MTP es el punto óptimo; más tokens reducen la tasa de aceptación. Las escalas FP8 del tronco deben aplicarse como rejilla de redondeo, no como multiplicador, o el modelo produce salidas incoherentes ("le le le le").

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ox-ox/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- PR de soporte en llama.cpp master: https://github.com/ggml-org/llama.cpp/pull/35028
- PR de la rama eauchs: https://github.com/ggml-org/llama.cpp/pull/35025
- Repositorio de la rama: https://github.com/eauchs/llama.cpp
- Perfil del autor de la conversión: https://x.com/eauchs
