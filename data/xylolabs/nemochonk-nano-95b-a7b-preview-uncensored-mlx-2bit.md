# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit es una version cuantizada a 2 bits en formato MLX del modelo NemoChonk Nano Uncensored (95,2B parametros totales, 6,7B activos en arquitectura MoE), derivado a su vez de Mistral 5 Nano Preview, un modelo multimodal texto/imagen desarrollado por Mistral AI en colaboracion con NVIDIA a traves de la Nemotron Coalition. El modelo base fue modificado mediante una tecnica de "abliteration" para eliminar los filtros de rechazo, y esta publicacion concreta de Xylolabs lo adapta para ejecutarse en Apple Silicon con cuantizacion mixta de 2 bits (con pesos de vision en BF16).

El modelo resuelve el problema de servir un modelo de clase frontera con 1M de tokens de contexto en hardware relativamente modesto: los 95,2B parametros se comprimen a un repositorio de 32,5 GB, lo que permite su ejecucion en portatiles y equipos Apple Silicon de gama alta sin depender de GPUs de datacenter. La relevancia actual reside en que combina tres tendencias: arquitectura MoE de activacion reducida, contexto extremadamente largo y cuantizacion agresiva sub-4 bits, todo bajo una licencia de tipo open-weight con restricciones.

La ficha se elabora a partir de la informacion de la model card y metadatos de Hugging Face disponibles en diciembre de 2026. Los datos marcados como "no disponible" no aparecen en las fuentes consultadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), fusion de expertos, familia Mistral Large 5 (tag `mistral_large5`); detalles internos de atencion no disponibles |
| Parametros totales | 95,2B (modelo base) |
| Parametros activos | 6,7B (modelo base) |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantizacion | 2 bits en MLX, con mezcla de capas 4/8 bits; pesos de vision en BF16; el original emplea MXFP4 |
| Idiomas soportados | Aproximadamente 50 (segun el modelo base); lista detallada no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia `other`, fichero LICENSE.md) |
| Formato de pesos | MLX safetensors (32,5 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con 95,2B parametros totales y 6,7B activos por token, lo que mantiene el coste de inferencia equivalente al de un modelo denso de ~7B mientras ofrece capacidad de un modelo frontera. Fue entrenado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition, siendo el primer modelo conjunto de ambas organizaciones. Incluye entrada multimodal (texto e imagen) y salida textual, con un tokenizador n4-v6 de ~262k entradas (fichero `tekken.json`).

El base incorpora un mecanismo de "reasoning effort" con tres niveles (Low, High, Max; por defecto High) que permite ajustar por peticion la latencia frente a la precision. La model card no detalla numero de tokens de entrenamiento, composicion del dataset ni la receta de post-entrenamiento (RLHF/DPO). La variante Uncensored aplica abliteration (eliminacion de direcciones de rechazo mediante modificacion de pesos), mientras que esta version de Xylolabs anade cuantizacion MLX de 2 bits con capas mixtas de 4 y 8 bits y mantiene los pesos de vision en BF16. No se ha publicado informacion sobre innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en aproximadamente 50 idiomas.
- Razonamiento ajustable en tres niveles (Low/High/Max) por peticion.
- Entrada de imagenes y texto (image-text-to-text); salida solo texto.
- Razonamiento matematico y resolucion de problemas (reportada en GSM8K).
- Seguimiento de instrucciones (reportado en IFEval).
- Razonamiento de sentido comun y conocimiento general (reportado en MMLU, ARC-Challenge, HellaSwag).
- Contexto muy largo (1M tokens), adecuado para documentos extensos y sesiones de agente prolongadas.
- Soporte de tool calling/function calling y agentes: la model card menciona flujos agenticos y "Quickstart with agents", aunque no detalla la especificacion formal.
- Modo de razonamiento explicito controlable (equivalente a etiquetas think), con posibilidad de cerrar el bloque de pensamiento (`reasoning_effort="low"`).
- Transformacion Uncensored: respuestas sin filtros de rechazo.

## Casos de uso

- Atencion al cliente y copilotos en produccion: el modelo sirve conversaciones multi-turno con contexto de 1M tokens, por lo que puede mantener el historial completo de un cliente sin truncar; los 6,7B parametros activos permiten alto volumen con coste de inferencia contenido.
- Analisis de documentos largos: incorpora contratos, informes o expedientes completos de hasta 1M tokens en una sola peticion, lo que evita chunking destructivo.
- Automatizacion de agentes multi-paso: el soporte de tool calling y las sesiones largas permiten flujos de automatizacion con decenas de llamadas consecutivas sin perder contexto, regulando el coste via `reasoning_effort`.
- Generacion y revisión de codigo: la model card menciona generacion de codigo entre los usos previstos; su integracion en pipelines requiere orquestacion externa (el modelo no es un IDE).
- Traduccion multilingue: cubre ~50 idiomas, util para localizacion de contenidos y soporte internacional.
- Investigacion sobre cuantizacion y abliteration: el repositorio documenta metricas de divergencia KL frente al original para evaluar el impacto de la cuantizacion 2-bit en Apple Silicon.
- Doble investigacion sobre modelos sin filtros: la model card incluye una evaluacion emparejada para medir el coste en capacidades (MMLU, GSM8K, etc.) de la abliteration, util como referencia.
- Prototipado local en Mac: los 32,5 GB en MLX caben en un Mac Studio o MacBook Pro de gama alta, permitiendo experimentar con un modelo frontera sin infraestructura cloud.

## Benchmarks y rendimiento

La model card incluye dos evaluaciones distintas. La primera es la fidelidad de la cuantizacion 2-bit frente al checkpoint original de Mistral (WikiText-2, Mistral v15 chat y texto reservado):

| Metricas | MLX-2bit (32,48 GB) |
|---|---|
| Divergencia KL media | 0,26538 |
| KL WikiText-2 | 0,26702 |
| KL Chat | 0,21294 |
| KL texto reservado | 0,31618 |
| Acuerdo Top-1 | 80,22% |

La segunda evalua el efecto de la abliteration frente al modelo base, en GGUF `MXFP4_MOE` con `llama.cpp`, decodificacion greedy, `reasoning_effort="low"` y `max_length=8192`:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

Nota: estos ultimos valores corresponden al modelo Uncensored en GGUF MXFP4, no a la cuantizacion MLX-2bit. No hay tablas comparativas frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- Tamanos: repositorio de 32,5 GB en pesos MLX 2-bit (vision en BF16). El modelo base original requiere 1x H100 o 1x H200 en FP8.
- Este checkpoint esta pensado para Apple Silicon (formato MLX); no es ejecutable directo en CUDA sin convertir los pesos.
- VRAM/unified memory estimada: ~32,5 GB de pesos mas overhead de ejecucion (KV cache y activaciones); el contexto de 1M tokens tiene un coste de memoria adicional que no se detalla en la informacion disponible.
- Caben en Mac Studio / MacBook Pro de 64-128 GB de memoria unificada; no es recomendable en equipos de 32 GB o menos.
- Opciones de despliegue: MLX (`mlx`, `mlx_mistral_large5.py` y `tekken.json` incluidos), `huggingface_hub` para descarga, `mistral-common` para tokenizacion. No se mencionan `vLLM`, `llama.cpp` ni `Ollama` para esta version concreta (solo para una variante GGUF `MXFP4_MOE` usada en las evaluaciones).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (original) | 95,2B totales / 6,7B activos | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview-Uncensored (base de este) | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit (esta ficha) | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Otros modelos de clase frontera open-weight (no especificados) | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas numericas frente a modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: como cualquier modelo generativo, puede producir informacion falsa; la model card no documenta tasas especificas.
- Cuantizacion 2-bit: los pesos estan comprimidos de forma agresiva; se reporta una divergencia KL media de 0,265 y un acuerdo Top-1 del 80,22% respecto al original, lo que implica degradacion medible en calidad.
- Abliteration: los benchmarks muestran perdida de 1,82 pp en MMLU y 9,78 pp en GSM8K Flex (formato estricto), y un empeoramiento notable en el modo Flexible de GSM8K, senal de que el modelo puede fallar en tareas donde la precision importa.
- Sin filtros de rechazo: al estar abliterado, puede generar contenido inapropiado; no debe desplegarse en productos dirigidos al publico general sin moderacion adicional.
- Licencia: Mistral 5 Ecosystem Open-Weight License (`other`), con condiciones especificas en LICENSE.md; revisar antes de uso comercial.
- Contexto de 1M tokens: el coste de memoria de KV cache para contextos muy largos no esta documentado en este checkpoint.
- Solo Apple Silicon: el formato MLX no ejecuta en NVIDIA/AMD sin conversion previa; la model card no garantiza que exista una variante GGUF de 2 bits.
- Idiomas: aunque el base soporta ~50 idiomas, no se documenta el rendimiento especifico en castellano.
- Modelo Preview: la model card lo etiqueta como version preliminar, por lo que puede estar sujeto a cambios o retirada.
- No apto para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana, segun la model card.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit
- Modelo base Uncensored: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Repositorio al que apunta la model card: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fichero de licencia: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit/blob/main/LICENSE.md
- Benchmarks: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit/blob/main/BENCHMARKS.md
- Grafica KL media: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit/resolve/main/accuracy-mean-kl-dark.png
- Grafica Top-1: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit/resolve/main/accuracy-top1-dark.png
