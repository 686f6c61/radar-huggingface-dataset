# nesoai-dev-org/unsloth-NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

Mistral 5 Nano Preview (familia NemoChonk) es un modelo de lenguaje de tipo mixture-of-experts desarrollado por Mistral AI en colaboración con NVIDIA a través de la Nemotron Coalition. Cuenta con 95.200 millones de parámetros totales y 6.700 millones activos por token, lo que permite servir el modelo en una sola GPU (H100 o H200) manteniendo un coste de inferencia bajo incluso en cargas de alto volumen. La ficha corresponde a la cuantización GGUF publicada por el usuario nesoai-dev-org mediante Unsloth Dynamic v3.1 con imatrix.

El modelo destaca por combinar una ventana de contexto de 1 millón de tokens, entrada multimodal (texto e imagen) y un mecanismo de esfuerzo de razonamiento configurable por petición (low, high, max). Está orientado a desarrolladores y empresas que necesitan capacidades frontier en un footprint reducido, así como a investigadores que quieran ejecutar y ajustar el modelo en local. Es relevante ahora porque los modelos MoE de gran tamaño total y pocos parámetros activos se han convertido en la vía principal para desplegar inteligencia de gama alta en infraestructura asequible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer), detalles internos no disponibles |
| Parametros totales | 95.192.439.439 (~95,2B) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1 con imatrix); precision original MXFP4 |
| Idiomas soportados | ~50 idiomas, entre ellos en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | GGUF (repo de 283,4 GB); pesos originales del modelo base en formato no disponible |

## Arquitectura y entrenamiento

Mistral 5 Nano Preview es un modelo de arquitectura mixture-of-experts con 95,2B parámetros totales y 6,7B activos por token, entrenado conjuntamente con NVIDIA dentro de la Nemotron Coalition. El tokenizer es n4-v6, con un vocabulario de aproximadamente 262.000 tokens, y la precisión nativa del modelo base es MXFP4. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF, DPO u otras fases de alineamiento; esa información no está disponible.

Las innovaciones declaradas por el autor se centran en el control del razonamiento por petición (esfuerzo low, high o max, siendo high el valor por defecto), la ventana de contexto de 1M tokens y la entrada multimodal de texto e imagen con salida de texto. No se documentan detalles sobre mecanismos de atención, decodificación especulativa u otras optimizaciones internas.

## Capacidades

- Generación de texto, razonamiento y matemáticas, con nivel de esfuerzo de razonamiento ajustable por petición (low, high, max).
- Generación y comprensión de código, evaluada en benchmarks de agentes de programación (Terminal-Bench, FrontierCode, SWE-Atlas-QnA).
- Entrada multimodal: acepta texto e imagen y produce texto.
- Capacidades de agente y razonamiento multi-paso, con soporte para descomposición de tareas y definición explícita de herramientas.
- Multilingüe: aproximadamente 50 idiomas, incluyendo español, inglés, francés, alemán, portugués, italiano, japonés, coreano, ruso, chino, árabe, hindi y tailandés, entre otros.
- Procesamiento de documentos largos y sesiones agénticas extendidas gracias a la ventana de 1M tokens.
- Conversacional (tag `conversational` en el Hub) y compatible con endpoints.
- No se documenta soporte explícito de tool calling/function calling más allá de las recomendaciones de prompting para flujos agénticos; no disponible como capacidad confirmada.
- No se documentan capacidades de audio.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 1M tokens, manteniendo el historial completo del cliente sin truncar y con coste de inferencia bajo por los 6,7B parámetros activos.
- Generación de código en producción: integrable en pipelines de CI/CD y harnesses de agentes de programación, con resultados sólidos en Terminal-Bench 4.1 (32,8) y FrontierCode 2.0 (28,2) según el índice de Artificial Analysis.
- Copilotos de escritorio y asistentes locales: el modelo puede ejecutarse en una sola GPU H100/H200 o, en cuantización GGUF, en GPUs de consumo como la RTX 5090 (172 tok/s según Unsloth), lo que lo hace adecuado para asistentes embebidos.
- Resumen y análisis de documentos largos: la ventana de 1M tokens permite procesar informes extensos, contratos o expedientes completos sin fragmentación agresiva.
- Traducción multilingüe: con ~50 idiomas soportados, cubre traducción y localización en entornos empresariales con un único modelo.
- Flujos agénticos multi-paso: la combinación de esfuerzo de razonamiento configurable (max para tareas complejas) y contexto extenso permite orquestar tareas de automatización con múltiples pasos y herramientas.
- Investigación y fine-tuning local: investigadores pueden ejecutar y ajustar el modelo en local gracias a la disponibilidad de pesos GGUF y a la documentación de Unsloth para requisitos de RAM/VRAM.

## Benchmarks y rendimiento

Datos de Artificial Analysis Intelligence Index v5.0.2 (Mistral 5 Nano Preview en modo Max):

| Benchmark | Mistral 5 Nano Preview (Max) 95,2B/6,7B | Inkling 2 Small 594B/17B | Qwen4 35B A3B (xhigh) 35B/3B | Qwen3.8-Flash-Next 125B/6B |
|---|---|---|---|---|
| Intelligence Index total | 35,7 | 30,7 | 24,7 | 28,2 |
| AA-Briefcase v1.1 | 54,6 | 51,4 | 49,4 | 53,2 |
| AutomationBench-AA | 70,2 | 45,6 | 57,9 | 55,9 |
| GDP.pdf | 23,6 | 25,2 | 15,6 | 15,6 |
| FrontierCode 2.0-AA | 28,2 | 25,4 | 16,1 | 27,1 |
| Terminal-Bench 4.1 | 32,8 | 13,6 | 21,2 | 24,2 |
| Terminal-Bench-Science 0.1 | 18,1 | 5,7 | 5,2 | 7,1 |
| CritPt v2 Hard | 40,0 | 35,0 | 13,5 | 24,5 |
| AA-Omniscience v1.1 Accuracy | 19,7 | 33,8 | 18,9 | 23,5 |
| AA-Omniscience v1.1 Non-hallucination | 82,4 | 73,3 | 79,6 | 53,2 |
| HLE-Diamond | 24,6 | 28,7 | 11,1 | 16,3 |

Notas del autor: los recuentos de parámetros son los reportados por cada fabricante; los 35B de Qwen4 35B A3B excluyen 20B de embedding n-gram y 2B de cabeza MTP, y los 125B de Qwen3.8-Flash-Next excluyen 51B de embedding n-gram y 4B de cabeza MTP.

También se menciona el Artificial Analysis Coding Agent Index v2.1 (media ponderada de Terminal-Bench 4.1, SWE-Atlas-QnA-AA y FrontierCode 2.0), pero la tabla comparativa con GLM-5.3-Flash está incompleta en la información disponible y no se incluyen valores numéricos.

## Requisitos de hardware

- Hardware recomendado por el autor para el modelo base: 1x H100 o 1x H200 en FP8.
- Precisión nativa del modelo base: MXFP4.
- Repo GGUF completo: 283,4 GB (incluye múltiples cuantizaciones; el tamaño de cada fichero individual no está disponible).
- Según Unsloth, el modelo alcanza 172 tok/s en una RTX 5090 con Unsloth Desktop, lo que indica que las cuantizaciones GGUF caben en GPUs de consumo de gama alta.
- Opciones de despliegue: llama.cpp y Unsloth Desktop (documentados); vLLM, TGI u Ollama no se mencionan explícitamente en la información disponible.
- Requisitos de RAM/VRAM para cada cuantización GGUF: consultar la guía de Unsloth enlazada; no se detallan en la model card.
- Latencia y throughput: solo se conoce el dato de 172 tok/s en RTX 5090 con Unsloth Desktop; no hay más cifras disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Intelligence Index v5.0.2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Nano Preview | 95,2B / 6,7B | 1M tokens | 35,7 (Max) | Mistral 5 Ecosystem Open-Weight License | Pesos GGUF en HF (base: mistralai/NemoChonk-Nano-95B-A7B-Preview) |
| Inkling 2 Small | 594B / 17B | no disponible | 30,7 | no disponible | no disponible |
| Qwen4 35B A3B | 35B / 3B | no disponible | 24,7 (xhigh) | no disponible | no disponible |
| Qwen3.8-Flash-Next | 125B / 6B | no disponible | 28,2 | no disponible | no disponible |

Mistral 5 Nano Preview supera a los tres modelos comparables en el índice global de inteligencia y en benchmarks de agentes (Terminal-Bench 4.1, AutomationBench-AA), aunque queda por detrás de Inkling 2 Small en AA-Omniscience Accuracy (19,7 frente a 33,8) y HLE-Diamond (24,6 frente a 28,7).

## Limitaciones y advertencias

- La model card declara explícitamente que el modelo no está diseñado para diagnóstico médico, asesoramiento legal ni otras decisiones de alto riesgo sin revisión humana.
- Riesgo de alucinación: la puntuación de no-alucinación en AA-Omniscience v1.1 es 82,4, buena pero no perfecta; la precisión de conocimiento (19,7) es relativamente baja, lo que sugiere cautela en tareas que dependan de conocimiento factual enciclopédico.
- Licencia "Mistral 5 Ecosystem Open-Weight License" (license: other): no es una licencia open source estándar; es necesario revisar el archivo LICENSE.md para conocer las restricciones de uso comercial antes de desplegar en producción.
- El modelo es una versión "Preview", por lo que su comportamiento y disponibilidad pueden cambiar.
- La cuantización GGUF introducida por Unsloth Dynamic v3.1 puede degradar ligeramente la precisión respecto a los pesos originales en MXFP4.
- El repo GGUF ocupa 283,4 GB, lo que exige espacio de almacenamiento considerable si se descargan todas las variantes.
- La información sobre el proceso de entrenamiento (datos, alineamiento) no está disponible, lo que dificulta evaluar sesgos conocidos.
- No se documentan sesgos específicos en la información proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nesoai-dev-org/unsloth-NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: mistralai/NemoChonk-Nano-95B-A7B-Preview (referenciado en metadatos del Hub)
- Guía de Unsloth para Mistral 5 Nano (NemoChonk 95B): https://unsloth.ai/docs/models/mistral-5-nemochonk
- Documentación de Unsloth Dynamic v3.1 GGUFs: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
