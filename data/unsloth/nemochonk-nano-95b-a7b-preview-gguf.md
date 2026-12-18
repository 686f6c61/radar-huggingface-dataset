# unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es una cuantizacion en GGUF del modelo Mistral 5 Nano Preview, un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Mistral AI en colaboracion con NVIDIA a traves de la Nemotron Coalition. Cuenta con 95.200 millones de parametros totales y 6.700 millones de parametros activos por token, lo que permite desplegarlo en una unica GPU H100 o H200 manteniendo un coste de inferencia bajo en cargas de alto volumen.

El modelo destaca por su ventana de contexto de 1 millon de tokens, su capacidad multimodal (entrada de texto e imagen, salida de texto) y un esfuerzo de razonamiento configurable por peticion (low, high, max). Soporta aproximadamente 50 idiomas y esta orientado a desarrolladores y empresas que necesitan capacidades frontier en un footprint reducido de GPU.

Esta ficha corresponde a la version GGUF publicada por Unsloth, pensada para ejecucion local y despliegue con motores compatibles con GGUF como llama.cpp, Ollama o vLLM. La licencia es la Mistral 5 Ecosystem Open-Weight License, que impone condiciones especificas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles); el modelo base usa MXFP4 |
| Idiomas soportados | Aproximadamente 50: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | GGUF (cuantizacion de Unsloth); el modelo original se distribuye en MXFP4 |
| Tokenizer | n4-v6, vocabulario de ~262.000 tokens |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |
| Tamano del repositorio | 126,8 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura mixture-of-experts con 95,2B parametros totales y 6,7B activos, lo que reduce el coste computacional por token frente a un modelo denso equivalente. El tokenizer n4-v6 con ~262.000 entradas permite una cobertura amplia de idiomas y una tokenizacion mas eficiente en textos multilingues. El modelo base se distribuye en precision MXFP4 y esta disenado para ejecutarse en una unica GPU H100 o H200 en FP8.

Mistral 5 Nano Preview es el primer modelo preentrenado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal. La informacion disponible indica que el modelo incorpora un mecanismo de esfuerzo de razonamiento ajustable (low, high, max) que permite intercambiar latencia por precision por peticion.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional, con esfuerzo de razonamiento configurable (low, high, max).
- Procesamiento multimodal: acepta texto e imagen como entrada y produce texto como salida.
- Generacion de codigo y tareas de ingenieria de software, con resultados destacados en benchmarks de coding agent (Terminal-Bench 4.1, FrontierCode 2.0, SWE-Atlas-QnA-AA).
- Razonamiento matematico y cientifico (evaluado en CritPt v2 Hard y Terminal-Bench-Science 0.1).
- Capacidades agenticas y multi-step reasoning, con soporte para flujos de trabajo que requieren descomposicion de tareas y llamada a herramientas; la model card menciona definir las herramientas que el modelo puede invocar, aunque no se detalla el formato exacto de tool calling.
- Soporte multilingue en aproximadamente 50 idiomas, incluyendo espanol, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, hindi y muchos otros.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extendidas.
- Capacidades de seguridad defensiva (evaluado en Cyber Index v1: CWE-Bench-AA, DeepsecBench-AA, CyberGym-E2E-AA).
- No se menciona soporte de audio ni de salida de imagen.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 1M tokens, manteniendo el historial completo de la interaccion y el conocimiento del producto sin truncar. El esfuerzo de razonamiento "low" reduce la latencia en consultas simples.
- Copilotos de codigo en produccion: con 6,7B parametros activos y resultados solidos en Terminal-Bench 4.1 (32,8) y FrontierCode 2.0 (28,2), puede integrarse en pipelines de CI/CD para revision de codigo, generacion de parches y triaje de fallos, con coste de inferencia bajo en alto volumen.
- Analisis de documentos largos: la ventana de 1M tokens permite procesar informes financieros, expedientes legales o documentacion tecnica completa en una sola pasada, extrayendo resumenes y respuestas sin chunking agresivo.
- Traduccion multilingue: con ~50 idiomas soportados y un tokenizer de ~262.000 entradas, es adecuado para traduccion y localizacion de contenido en entornos empresariales, incluyendo espanol, frances, aleman y portugues.
- Agentes autonomos de larga duracion: el modelo puede ejecutar sesiones agenticas extendidas con descomposicion explicita de tareas y llamada a herramientas, usando el modo "max" de razonamiento para tareas complejas de varios pasos.
- Asistentes con entrada de imagen: al aceptar imagenes como entrada, puede usarse en aplicaciones de soporte tecnico donde el usuario envia capturas de pantalla, o en extraccion de informacion de documentos escaneados.
- Analisis de seguridad defensiva: los resultados en Cyber Index v1 (CWE-Bench-AA, DeepsecBench-AA, CyberGym-E2E-AA) lo hacen util para triaje de hallazgos de escaneres y localizacion de vulnerabilidades en codigo fuente.
- Investigacion y fine-tuning local: al estar disponible en GGUF y ser ejecutable en una sola GPU, investigadores pueden ejecutarlo y ajustarlo localmente con herramientas como Unsloth.

## Benchmarks y rendimiento

Resultados del Artificial Analysis Intelligence Index v5.0.2 (Mistral 5 Nano Preview en modo Max):

| Benchmark | Mistral 5 Nano Preview (Max)<br>95,2B total, 6,7B activos | Inkling 2 Small<br>594B total, 17B activos | Qwen4 35B A3B (xhigh)<br>35B total, 3B activos | Qwen3.8-Flash-Next<br>125B total, 6B activos |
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

Resultados del Artificial Analysis Coding Agent Index v2.1 (media de Terminal-Bench 4.1, SWE-Atlas-QnA-AA y FrontierCode 2.0, ejecutado en harness Mistral Vibe):

| Benchmark | Mistral 5 Nano Preview (Max)<br>95,2B total, 6,7B activos | GLM-5.3-Flash (Max)<br>320B total, 18B activos |
|---|---|---|
| Coding Agent Index total | 31,1 | 36,8 |
| Terminal-Bench 4.1 | 25,8 | 34,3 |
| SWE-Atlas-QnA-AA | 48,4 | 57,3 |
| FrontierCode 2.0 | 19,2 | 18,8 |

Artificial Analysis no ha publicado puntuaciones del Coding Agent Index para Inkling 2 Small, Qwen4 35B A3B ni Qwen3.8-Flash-Next. Los datos del Cyber Index v1 estan incompletos en la informacion disponible (solo se muestran encabezados y valores parciales).

## Requisitos de hardware

- Hardware de referencia del modelo base: 1 GPU H100 o 1 GPU H200 en FP8.
- El repositorio GGUF ocupa 126,8 GB en total (suma de todas las variantes de cuantizacion); el tamano de cada variante concreta no esta detallado en la informacion disponible.
- Con 95,2B parametros totales y cuantizacion GGUF de 4 bits, la VRAM estimada rondaria los 50-55 GB, lo que permite ejecucion en GPUs profesionales como A100 80GB, H100 80GB, H200 o en configuraciones multi-GPU consumer; no se dispone de cifras oficiales de VRAM por variante.
- No cabe en una unica GPU consumer de 24 GB (RTX 4090) en cuantizaciones de 4 bits o superiores; serian necesarias cuantizaciones de 2-3 bits o reparto entre varias GPUs, aunque el modelo base esta disenado para H100/H200.
- Opciones de despliegue: llama.cpp, Ollama y vLLM (la model card incluye la etiqueta vLLM y endpoints_compatible). Unsloth ofrece herramientas de ejecucion local y fine-tuning.
- Latencia y throughput estimados: no disponibles. El modelo declara bajo coste de inferencia por sus 6,7B parametros activos, pero no se publican cifras concretas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Intelligence Index | Licencia |
|---|---|---|---|---|---|
| Mistral 5 Nano Preview | 95,2B | 6,7B | 1M | 35,7 | Mistral 5 Ecosystem Open-Weight License |
| Inkling 2 Small | 594B | 17B | no disponible | 30,7 | no disponible |
| Qwen4 35B A3B | 35B | 3B | no disponible | 24,7 | no disponible |
| Qwen3.8-Flash-Next | 125B | 6B | no disponible | 28,2 | no disponible |
| GLM-5.3-Flash | 320B | 18B | no disponible | no disponible (Coding Agent Index 36,8) | no disponible |

Mistral 5 Nano Preview obtiene el mayor Intelligence Index del grupo (35,7) con un numero de parametros activos inferior a Inkling 2 Small (6,7B frente a 17B) y un total muy inferior (95,2B frente a 594B). En el Coding Agent Index, GLM-5.3-Flash supera a Nano (36,8 frente a 31,1) pese a ser un modelo mucho mayor (320B totales, 18B activos). En AA-Omniscience Accuracy, Inkling 2 Small supera a Nano (33,8 frente a 19,7), aunque Nano obtiene mejor tasa de no alucinacion (82,4 frente a 73,3).

## Limitaciones y advertencias

- La model card indica explicitamente que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: aunque la tasa de no alucinacion en AA-Omniscience v1.1 es alta (82,4), la precision en conocimiento factual (19,7) es inferior a la de modelos comparables como Inkling 2 Small (33,8), lo que sugiere cautela en tareas que dependen de conocimiento enciclopedico.
- Licencia: Mistral 5 Ecosystem Open-Weight License (etiquetada como "other" en Hugging Face). Es necesario revisar el archivo LICENSE.md para conocer las restricciones exactas de uso comercial antes de desplegar en produccion.
- La informacion sobre el proceso de entrenamiento (datos, RLHF/DPO, composicion del dataset) no esta disponible, lo que limita la evaluacion de sesgos potenciales.
- El modelo es una version "Preview", lo que implica que puede cambiar en futuras iteraciones y que su soporte a largo plazo no esta garantizado.
- La cuantizacion GGUF puede introducir degradacion de calidad respecto al modelo original en MXFP4; no se publican evaluaciones de las variantes GGUF concretas.
- El contexto de 1M tokens es una capacidad nominal; el rendimiento efectivo en ventanas muy largas no esta cuantificado en la informacion disponible.
- El soporte de tool calling se menciona de forma generica en las guias de prompting, pero no se detalla el formato exacto ni la compatibilidad con estandares como OpenAI function calling.
- El modelo no soporta salida de imagen ni audio, solo entrada de texto e imagen y salida de texto.

## Enlaces

- Hugging Face (GGUF de Unsloth): https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Mistral AI en Hugging Face: https://huggingface.co/mistralai
- Unsloth (web oficial): https://unsloth.ai/
- Unsloth (repositorio GitHub): https://github.com/unslothai/unsloth
- Unsloth Desktop (documentacion): https://unsloth.ai/docs/desktop
- Modelos de Unsloth en Hugging Face: https://huggingface.co/unsloth/models
