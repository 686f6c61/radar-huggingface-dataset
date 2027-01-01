# pastashrimps/Hydra-1-Flash-oQ4e-mtp

## Resumen

Hydra-1-Flash-oQ4e-mtp es una conversion cuantizada en formato MLX (oQ4e, generado con oMLX 0.8.6rc1) del checkpoint FP8 fusionado de perplexity-ai/hydra-1-flash, un modelo de mezcla de expertos (MoE) de 321.323B parametros disenado por Perplexity AI para investigacion web. La conversion, publicada por el usuario pastashrimps, conserva el codificador visual en BF16 y la cabeza nativa de prediccion multi-token (MTP), lo que permite decodificacion especulativa sin modelo borrador adicional.

El backbone de lenguaje es un MoE con 42 capas y 288 expertos enrutados por capa (8 activos por token), complementado con una cabeza MTP de 7.433B parametros y un encoder de vision de 0.564B. La cuantizacion asigna bits de forma heterogenea a los expertos enrutados: el checkpoint completo promedia 4.851 bits por peso (backbone: 4.836 bpw) y ocupa 194.879 GB en disco, lo que lo situa en un regimen de despliegue en hardware Apple Silicon de gran capacidad (MLX), no en GPUs de consumo convencionales.

Su relevancia radica en que permite ejecutar localmente un modelo de investigacion web de escala 321B con cuantizacion de 4-5 bits selectiva guiada por importancia, manteniendo MTP nativo, vision y llamadas a herramientas. La licencia resultante es compuesta: MITNC-1.0 para las contribuciones originales de pastashrimps y MIT para el material upstream (Perplexity AI y Z.AI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con encoder de vision y cabeza MTP; formato MLX |
| Parametros totales | 321.323B (backbone 313.327B + vision 0.564B + MTP 7.433B) |
| Parametros activos | No disponible (8 de 288 expertos enrutados por capa en 42 capas MoE; total activo por token no publicado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ4e heterogeneo: 4-bit affine (75.938%), 5-bit affine (21.052%), 8-bit affine (2.793%), BF16 (0.189%), FP32 (0.027%); grupos de 64 pesos comparten escala y sesgo BF16 (+0.5 bpw) |
| Idiomas soportados | No disponible |
| Licencia | Compuesta: MITNC-1.0 para contribuciones de pastashrimps + MIT upstream (Perplexity AI, Z.AI) |
| Formato de pesos | safetensors en formato MLX; tamaño total de descarga 194.879 GB |

## Arquitectura y entrenamiento

El modelo base es Perplexity Hydra 1 Flash, un MoE de 321B parametros entrenado para investigacion web. Cada una de las 42 capas MoE enruta cada token a 8 de 288 expertos. La arquitectura incluye un encoder de vision (0.564B, mantenido en BF16) y una cabeza nativa de prediccion multi-token (MTP, 7.433B) que actua como borrador para decodificacion especulativa. El checkpoint fuente es el FP8 fusionado publicado por Perplexity en el repositorio `perplexity-ai/hydra-1-flash` (revision 0932da0b...).

La cuantizacion oQ4e se aplico en oMLX 0.8.6rc1 con asignacion de bits personalizada para los expertos enrutados. La calibracion uso 1.024 secuencias de 512 tokens, seguida de redondeo ponderado por importancia y refinamiento capa por capa. Cada una de las 42 capas MoE se evaluo en tres precisiones para medir su fidelidad frente al FP8 original: el reparto final usa 5 bits en las proyecciones gate, up y down de cuatro capas y en la proyeccion down de otras 16, mientras que el resto de pesos de expertos enrutados queda en 4 bits. Los datos de entrenamiento del modelo base (tokens, composicion, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento conversacional.
- Entrada de imagen: el pipeline es image-text-to-text y el encoder de vision se conserva en BF16.
- Llamadas a herramientas (tool calling): probado en oMLX 0.8.6rc1 con MTP nativo activado.
- Investigacion web profunda (deep-research) mediante el harness oficial de Perplexity, que anade busqueda web, ejecucion de codigo en sandbox y coordinacion entre agentes.
- Decodificacion especulativa nativa mediante la cabeza MTP incluida, sin modelo borrador separado.
- Razonamiento de multiples pasos y coordinacion multiagente a traves del harness.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito / thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion web automatizada: el modelo esta disenado y entrenado especificamente para tareas de research; junto al harness de Perplexity puede encadenar busquedas web, leer paginas y sintetizar conclusiones con su ventana de contexto (no publicada).
- Asistente conversacional con imagenes: al mantener el encoder de vision en BF16 y el pipeline image-text-to-text, puede responder preguntas sobre capturas, documentos escaneados o diagramas tecnicos en flujos conversacionales.
- Ejecucion local en Apple Silicon de gran capacidad: la conversion MLX con MTP nativo hace viable usar un modelo de 321B en Mac Studio o clusters de Mac para desarrollo, prototipado o entornos con requisitos de privacidad.
- Agente con tool calling: la integracion de function calling probada en oMLX permite construir agentes que consulten APIs, ejecuten codigo y coordinen subtareas.
- Analisis de documentos tecnicos con codigo: la combinacion de vision y generacion de codigo lo hace apto para revisar especificaciones con diagramas y producir scripts de verificacion o extraccion.
- Generacion acelerada en tiempo real mediante MTP: al incluir la cabeza de prediccion multi-token, reduce latencia en decodificacion autoregresiva frente a inferencia pura sin borrador, algo util en aplicaciones interactivas o de baja latencia.
- Evaluacion comparativa de cuantizaciones: el reparto heterogeneo de bits por capa sirve como referencia para estudiar el impacto de oQ4e frente al FP8 fuente en modelos MoE grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de cuantizacion (bits por peso, distribucion y almacenamiento), no puntuaciones de tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma oficial; el paquete completo ocupa 194.879 GB en disco, por lo que la carga necesita al menos ~195 GB de memoria en el dispositivo de inferencia (a sumar el margen de activaciones y cache KV).
- GPU recomendadas: el formato es MLX (Apple Silicon); se requiere hardware Apple Silicon con al menos ~195 GB unificados, como Mac Studio M3 Ultra de 256 GB o superiores.
- Cabeza de prediccion multi-token: añade 4.309 GB de tensores, ya incluidos en el total.
- GPU consumer: no cabe en GPUs de consumo tipicas (RTX 4090 con 24 GB) ni en A100 80 GB individuales; requiere configuraciones multi-GPU o unified memory muy grande.
- Opciones de despliegue: oMLX (probado en 0.8.6rc1, con MTP activado en ajustes del modelo); vLLM, llama.cpp, Ollama o TGI no estan documentados para este formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra-1-Flash-oQ4e-mtp | 321.323B (MoE, 8/288) | No disponible | Sin benchmarks publicados | Compuesta MIT + MITNC-1.0 | Hugging Face (210 descargas) |
| perplexity-ai/hydra-1-flash (FP8) | 321B (MoE) | No disponible | Sin datos en la informacion | Upstream MIT | Hugging Face, checkpoint oficial |
| Modelos MLX de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay otros modelos comparables con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en tareas de investigacion: aunque disenado para web research, conviene anadir verificacion de fuentes; no se publican tasas de hallucination.
- Cualquier cambio de licencia: la licencia es compuesta (MITNC-1.0 + MIT); MITNC-1.0 impone restricciones de uso no comercial sobre las contribuciones de pastashrimps, por lo que es necesario revisar LICENSING.md antes de usarlo en produccion comercial.
- Tamaño extremo: 194.879 GB totales y arquitectura de 321B restringen el despliegue a hardware de gran memoria; no es utilizable en setups de consumo.
- Debe activarse MTP manualmente en oMLX antes de cargar el modelo; de lo contrario la aceleracion de decodificacion no se aprovecha.
- La informacion proporcionada no cubre idiomas, longitud de contexto ni datos de sesgo; no se pueden descartar sesgos del dataset base.
- Existe riesgo de degradacion por cuantizacion selectiva: algunas proyecciones quedan en 4 bits y otras en 5/8, con sesgo y escala compartidos por grupo de 64 pesos; las tareas sensibles a precision deberian compararse con el FP8 original.
- No hay benchmarks publicados del modelo ni verificación externa de calidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/pastashrimps/Hydra-1-Flash-oQ4e-mtp
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Licencia compuesta: https://huggingface.co/pastashrimps/Hydra-1-Flash-oQ4e-mtp/blob/main/LICENSING.md
- Licencia MITNC-1.0: https://huggingface.co/pastashrimps/Hydra-1-Flash-oQ4e-mtp/blob/main/LICENSE-MITNC-1.0.txt
- Licencia MIT: https://huggingface.co/pastashrimps/Hydra-1-Flash-oQ4e-mtp/blob/main/LICENSE
- Documentacion de cuantizacion oQ (oMLX): https://github.com/jundot/omlx/blob/v0.8.6rc1/docs/oQ_Quantization.md
- Harness de Perplexity: https://github.com/perplexityai/hydra
- Checkpoint FP8 fuente: https://huggingface.co/perplexity-ai/hydra-1-flash/tree/0932da0b01300e77c6e7fdbe536d16ab147b2a9f
