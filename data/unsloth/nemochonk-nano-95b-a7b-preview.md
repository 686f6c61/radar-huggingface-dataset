# unsloth/NemoChonk-Nano-95B-A7B-Preview

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Mistral en colaboracion con NVIDIA dentro de la Nemotron Coalition, y redistribuido en Hugging Face por el equipo de Unsloth. Con 95,2B parametros totales y solo 6,7B activos por token, esta disenado para ofrecer un rendimiento de frontera con un coste de inferencia bajo y un footprint de GPU reducido: segun la model card, cabe en una unica H100 o H200.

El modelo destaca por combinar una ventana de contexto de 1M de tokens, entrada multimodal (texto e imagen, salida solo texto), razonamiento configurable por peticion (low, high, max) y soporte para unas 50 lenguas. Se presenta como la primera colaboracion de preentrenamiento conjunto entre Mistral y NVIDIA, y apunta a cargas de produccion de alto volumen como copilotos, generacion de codigo, resumenes, traduccion y flujos agenticos de varios pasos.

Su relevancia actual radica en la relacion capacidad/coste: compite en indices de inteligencia y agentes con modelos de 125B a 594B parametros totales manteniendo solo 6,7B activos, lo que reduce drasticamente el coste por token en despliegues de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer), segun model card |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (precision nativa); FP8 en despliegue (H100/H200) |
| Idiomas soportados | ~50 lenguas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiquetada como `other`) |
| Formato de pesos | no disponible (repo de 63,3 GB; tag vLLM) |
| Tokenizer | n4-v6 (~262k de vocabulario) |
| Modalidades | Texto e imagen de entrada, texto de salida |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |
| Hardware recomendado | 1x H100 o 1x H200 (FP8) |

## Arquitectura y entrenamiento

La model card describe un modelo de arquitectura mixture-of-experts con 95,2B parametros totales y 6,7B activos por token, lo que implica que solo una fraccion de los expertos se activa en cada paso de inferencia. El modelo utiliza un tokenizer propio denominado n4-v6 con un vocabulario de aproximadamente 262k tokens, y se distribuye en precision MXFP4, lo que explica en parte el tamano del repositorio (63,3 GB) y su encaje en una sola GPU de centro de datos.

En cuanto al entrenamiento, se indica que es el primer modelo preentrenado conjuntamente por Mistral y NVIDIA a traves de la Nemotron Coalition. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si emplea innovaciones especificas como decodificacion especulativa o atencion lineal. El modelo incorpora un mecanismo de esfuerzo de razonamiento configurable (low, high, max) que ajusta el tiempo de respuesta frente a la precision por peticion.

## Capacidades

- Generacion de texto en unas 50 lenguas, incluidas espanol, ingles, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, hindi y muchas otras.
- Razonamiento multi-paso con nivel de esfuerzo ajustable (low, high, max), pensado para tareas simples de baja latencia o para problemas complejos.
- Capacidad multimodal: acepta imagenes junto con texto y produce texto.
- Ventana de contexto de 1M tokens, adecuada para documentos largos y sesiones agenticas extendidas.
- Soporte de flujos agenticos y llamada a herramientas, segun las recomendaciones de prompting de la model card (descomposicion explicita de tareas y definicion de herramientas).
- Generacion de codigo y tareas de ingenieria de software, evaluadas en los indices de Artificial Analysis (FrontierCode, Terminal-Bench, SWE-Atlas-QnA).
- Capacidades de seguridad defensiva y analisis de codigo, evaluadas en el Cyber Index (CWE-Bench-AA, DeepsecBench-AA, CyberGym-E2E-AA).
- Capacidad de seguir instrucciones estructuradas con system message, few-shot y formatos definidos.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1M tokens, manteniendo el historial completo de la interaccion y el conocimiento del cliente sin truncar.
- Copilotos de codigo en IDE: con 6,7B parametros activos y soporte de tool calling, puede integrarse en asistentes de programacion que necesitan baja latencia y acceso a herramientas (busqueda, ejecucion, edicion) en flujos de varios pasos.
- Generacion y revision de codigo en pipelines de CI/CD: su buen resultado en FrontierCode 2.0 y Terminal-Bench 4.1 lo hace adecuado para tareas de parcheo, explicacion de errores y revision automatica de cambios.
- Analisis de documentos largos: informes financieros, contratos o expedientes de cientos de miles de tokens pueden procesarse en una sola pasada gracias al contexto de 1M, con salida resumida o estructurada.
- Traduccion y localizacion multilingue: con ~50 idiomas soportados, sirve para traducir contenido entre lenguas europeas, asiaticas y de Oriente Medio en un unico modelo, reduciendo la necesidad de modelos especializados por par de idiomas.
- Agentes autonomos de investigacion: la combinacion de razonamiento configurable (max), tool calling y contexto largo permite construir agentes que descomponen tareas, llaman a herramientas y mantienen estado durante sesiones extensas.
- Analisis de imagenes con salida textual: descripcion de capturas, extraccion de informacion de documentos escaneados o soporte a tareas de vision-lenguaje en produccion.
- Seguridad defensiva y triaje de vulnerabilidades: los resultados del Cyber Index sugieren su uso en revision de codigo fuente para detectar y parchear debilidades (CWE) y triar hallazgos de escaneres.

## Benchmarks y rendimiento

Resultados publicados en la model card (Artificial Analysis Intelligence Index v5.0.2):

| Benchmark | Mistral 5 Nano Preview (Max) 95,2B/6,7B | Inkling 2 Small 594B/17B | Qwen4 35B A3B (xhigh) 35B/3B | Qwen3.8-Flash-Next 125B/6B |
|---|---|---|---|---|
| Intelligence Index total | **35,7** | 30,7 | 24,7 | 28,2 |
| AA-Briefcase v1.1 | **54,6** | 51,4 | 49,4 | 53,2 |
| AutomationBench-AA | **70,2** | 45,6 | 57,9 | 55,9 |
| GDP.pdf | 23,6 | **25,2** | 15,6 | 15,6 |
| FrontierCode 2.0-AA | **28,2** | 25,4 | 16,1 | 27,1 |
| Terminal-Bench 4.1 | **32,8** | 13,6 | 21,2 | 24,2 |
| Terminal-Bench-Science 0.1 | **18,1** | 5,7 | 5,2 | 7,1 |
| CritPt v2 Hard | **40,0** | 35,0 | 13,5 | 24,5 |
| AA-Omniscience v1.1 Accuracy | 19,7 | **33,8** | 18,9 | 23,5 |
| AA-Omniscience v1.1 Non-hallucination | **82,4** | 73,3 | 79,6 | 53,2 |
| HLE-Diamond | 24,6 | **28,7** | 11,1 | 16,3 |

Resultados del Artificial Analysis Coding Agent Index v2.1 (media de Terminal-Bench 4.1, SWE-Atlas-QnA-AA y FrontierCode 2.0):

| Benchmark | Mistral 5 Nano Preview (Max) 95,2B/6,7B (Mistral Vibe) | GLM-5.3-Flash (Max) 320B/18B (Mistral Vibe) |
|---|---|---|
| Coding Agent Index total | 31,1 | **36,8** |
| Terminal-Bench 4.1 | 25,8 | **34,3** |
| SWE-Atlas-QnA-AA | 48,4 | **57,3** |
| FrontierCode 2.0 | **19,2** | 18,8 |

Artificial Analysis no habia publicado puntuaciones del Coding Agent Index para Inkling 2 Small, Qwen4 35B A3B ni Qwen3.8-Flash-Next en el momento de la model card. El Cyber Index v1 se presenta como preliminar y la tabla aparece truncada en la informacion disponible, por lo que no se incluyen sus valores completos.

## Requisitos de hardware

- VRAM estimada: no se publica una cifra explicita; la model card indica que el modelo cabe en 1x H100 o 1x H200 en precision FP8. El repositorio ocupa 63,3 GB, lo que da una referencia del peso de los pesos en MXFP4.
- GPU recomendadas: NVIDIA H100 o H200 (una sola unidad) para el despliegue de referencia en FP8.
- GPU de consumo: no disponible en la informacion proporcionada; no se confirma que quepa en RTX 4090 u otras consumer GPU.
- Opciones de despliegue: el modelo esta etiquetado con `vLLM`, y la model card menciona servir en una unica GPU. No se indican soportes explicitos para llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Ajuste de esfuerzo de razonamiento: permite reducir latencia usando el nivel `low` en peticiones sensibles al tiempo y `max` en tareas complejas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Rendimiento (AA Intelligence Index) |
|---|---|---|---|---|
| Mistral 5 Nano Preview (NemoChonk 95B A7B) | 95,2B / 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | 35,7 |
| Inkling 2 Small | 594B / 17B | no disponible | no disponible | 30,7 |
| Qwen4 35B A3B | 35B / 3B (excluye 20B embedding n-gram y 2B cabeza MTP) | no disponible | no disponible | 24,7 |
| Qwen3.8-Flash-Next | 125B / 6B (excluye 51B embedding n-gram y 4B cabeza MTP) | no disponible | no disponible | 28,2 |
| GLM-5.3-Flash | 320B / 18B | no disponible | no disponible | no disponible en la tabla de Intelligence Index; Coding Agent Index 36,8 |

La comparativa se limita a los datos publicados en la model card. NemoChonk Nano obtiene el mayor Intelligence Index del grupo con el menor numero de parametros activos (6,7B), aunque queda por debajo de GLM-5.3-Flash en el Coding Agent Index (31,1 frente a 36,8) y de Inkling 2 Small en HLE-Diamond y AA-Omniscience Accuracy.

## Limitaciones y advertencias

- La model card declara explicitamente que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: aunque el indice de no-alucinacion de AA-Omniscience v1.1 es alto (82,4), la precision de conocimiento en ese mismo benchmark es baja (19,7), por lo que conviene verificar hechos en tareas de conocimiento factual.
- Licencia: Mistral 5 Ecosystem Open-Weight License (etiquetada como `other`). No se detallan en la informacion disponible las condiciones exactas para uso comercial, por lo que es necesario revisar el archivo LICENSE.md antes de desplegar en produccion.
- Estado de vista previa: el nombre del modelo incluye "Preview", lo que sugiere que puede cambiar en versiones posteriores.
- Contexto: aunque la ventana es de 1M tokens, no se han publicado mediciones de rendimiento en el extremo de esa ventana ni datos sobre degradacion con contextos muy largos.
- Idiomas: se listan ~50 lenguas, pero no se proporcionan metricas de calidad por idioma; el rendimiento puede variar entre ellas.
- Hardware: el despliegue de referencia requiere H100 o H200 en FP8; no hay confirmacion de que sea viable en GPU de consumo.
- Distribucion: la ficha corresponde a un repositorio de Unsloth (redistribucion), con 0 descargas y 0 likes en el momento de la consulta; no se especifica el formato de pesos exacto ni scripts de conversion.
- Datos de entrenamiento no disponibles: no se informa del numero de tokens, composicion del dataset ni metodos de alineacion, lo que dificulta evaluar sesgos conocidos.

## Enlaces

- Hugging Face (repositorio Unsloth): https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview
- Hugging Face (organizacion Mistral): https://huggingface.co/mistralai
- Unsloth (web oficial): https://unsloth.ai/
- Unsloth (repositorio GitHub): https://github.com/unslothai/unsloth
- Unsloth Desktop (documentacion): https://unsloth.ai/docs/desktop
- Unsloth (modelos en Hugging Face): https://huggingface.co/unsloth/models
