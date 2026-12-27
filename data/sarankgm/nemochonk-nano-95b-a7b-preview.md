# sarankgm/NemoChonk-Nano-95B-A7B-Preview

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje multimodal de tipo mixture-of-experts (MoE) publicado por el usuario sarankgm en Hugging Face, presentado en su model card como "Mistral 5 Nano Preview", parte de la familia NemoChonk y primer modelo preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition. El modelo procesa texto e imagen como entrada y genera texto, con 95,2B parametros totales y 6,7B activos, lo que reduce el coste de inferencia en cargas de alto volumen.

Su relevancia actual radica en la combinacion de una ventana de contexto de 1M de tokens, entrada multimodal, esfuerzo de razonamiento configurable (low, high, max) y un huella de hardware reducida: segun el autor, cabe en una unica GPU H100 o H200. La model card lo posiciona como un modelo "frontier" de pesos abiertos orientado a desarrolladores y empresas que necesitan capacidades de lenguaje y vision en produccion, asi como a investigadores que quieren ejecutarlo o afinarlo localmente.

El repositorio ocupa 63,3 GB y la licencia declarada es la Mistral 5 Ecosystem Open-Weight License (en la etiqueta de licencia aparece como `mistral-5-ecosystem-open-weight-license`). La ficha se publica con fecha de creacion y actualizacion simultaneas (27 de diciembre de 2026) y sin descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE); detalles internos de capas y atencion no disponibles |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B (solo si es MoE) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (precision declarada); FP8 mencionado para despliegue en H100/H200 |
| Idiomas soportados | Aproximadamente 50: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiqueta: mistral-5-ecosystem-open-weight-license); etiqueta general `license:other` |
| Formato de pesos | No disponible (el repo ocupa 63,3 GB); tag de inferencia `vLLM` |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Tokenizer | n4-v6, vocabulario de aproximadamente 262k tokens |
| Hardware recomendado por el autor | 1x H100 o 1x H200 (FP8) |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |
| Sampling recomendado | temperature=1.0, top_p=1.0, min_p=0.005 |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo mixture-of-experts con 95,2B de parametros totales y 6,7B activos por token, disenado para servir en una unica GPU H100 o H200. El tokenizer es n4-v6, con un vocabulario de aproximadamente 262k entradas. La model card no detalla el numero de capas, la dimension del modelo, el numero de expertos por capa, el mecanismo de atencion (estandar, esparsa u otro) ni si incorpora decodificacion especulativa o cabezas MTP. Tampoco se describe la composicion del dataset de preentrenamiento, el numero de tokens vistos, ni el proceso de alineacion (RLHF, DPO u otros); estos datos figuran como no disponibles.

El unico dato de entrenamiento relevante que aporta la model card es que este modelo es el primer lanzamiento preentrenado de forma conjunta con NVIDIA a traves de la Nemotron Coalition. La innovacion funcional destacada es el control del esfuerzo de razonamiento por peticion (low, high, max), que permite intercambiar latencia por precision en cada llamada. Tambien se anuncia entrada multimodal de texto e imagen y una ventana de contexto de 1M de tokens para documentos largos y sesiones agenticas extensas.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo configurables (low, high, max; por defecto high).
- Procesamiento de imagenes como entrada con salida de texto (pipeline `image-text-to-text`), por ejemplo descripcion, extraccion de informacion y respuesta a preguntas sobre imagenes.
- Generacion de codigo y tareas de ingenieria de software, respaldada por resultados en FrontierCode 2.0-AA, Terminal-Bench 4.1 y SWE-Atlas-QnA-AA.
- Uso en entornos de agente de codigo: la model card menciona ejecucion del modelo en el arnes "Mistral Vibe" y recomienda descomponer tareas en pasos explicitos y definir herramientas.
- Capacidad de tool calling y function calling: la guia de prompting indica definir las herramientas que el modelo puede invocar en flujos agenticos.
- Razonamiento multipaso para tareas complejas, especialmente con esfuerzo max.
- Capacidades multilingues en aproximadamente 50 idiomas, incluidos espanol, ingles, frances, aleman, portugues, italiano, arabe, hindi, chino, japones y coreano.
- Documentos largos y sesiones agenticas prolongadas gracias a la ventana de 1M de tokens.
- Capacidad defensiva en seguridad: la model card publica resultados preliminares de un Cyber Index orientado a encontrar y parchear debilidades en codigo fuente.

## Casos de uso

- Asistentes de chat y copilotos de alto volumen: con 6,7B de parametros activos, el coste por token se mantiene bajo en despliegues con muchas peticiones concurrentes, y el nivel de esfuerzo low permite reducir latencia en turnos simples.
- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de revision y correccion de codigo; sus resultados en Terminal-Bench 4.1 (32,8 en el indice de inteligencia, 25,8 en el arnes Mistral Vibe) y FrontierCode 2.0-AA (28,2) permiten estimar su rendimiento en tareas de agente de codigo.
- Flujos agenticos largos: con 1M de tokens de contexto y soporte de llamadas a herramientas, resulta adecuado para agentes que mantienen estado durante muchas interacciones, descomponen tareas en pasos y consultan herramientas externas.
- Analisis de documentos extensos: contratos, informes tecnicos o expedientes que superan la ventana de modelos de 128k-256k tokens pueden procesarse en una sola peticion, aunque conviene validar la recuperacion efectiva de informacion en posiciones lejanas del contexto.
- Traduccion y atencion multilingue: cubre aproximadamente 50 idiomas, lo que permite un unico modelo para traduccion, resumen y clasificacion en entornos con usuarios de idiomas diversos.
- Procesamiento de imagenes y documentos escaneados: la entrada multimodal permite extraer texto o describir figuras en un pipeline image-text-to-text, util en digitalizacion de formularios y soporte con capturas.
- Investigacion y ajuste fino local: su huella de una sola GPU H100/H200 y su licencia de pesos abiertos lo hacen viable para investigadores que quieran evaluar o afinar un modelo de tamano frontier sin un cluster completo.
- Revision de seguridad de codigo: los datos preliminares del Cyber Index (CWE-Bench-AA, DeepsecBench-AA, CyberGym-E2E-AA) apuntan a uso en triaje de hallazgos de escaneres y parcheo de vulnerabilidades bajo supervision humana.

## Benchmarks y rendimiento

Los resultados proceden de la model card y corresponden a la version "Mistral 5 Nano Preview (Max)" con 95,2B totales y 6,7B activos, comparada con modelos de otros fabricantes cuyos recuentos de parametros son los reportados por sus creadores.

### Artificial Analysis Intelligence Index v5.0.2

| Benchmark | Mistral 5 Nano Preview (Max) 95,2B/6,7B | Inkling 2 Small 594B/17B | Qwen4 35B A3B (xhigh) 35B/3B | Qwen3.8-Flash-Next 125B/6B |
|---|---|---|---|---|
| Intelligence Index total | 35,6 | 30,7 | 24,7 | 28,2 |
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

### Artificial Analysis Coding Agent Index v2.1

Media de tres evaluaciones de codigo agentico ejecutadas en un arnes de agente de codigo (Terminal-Bench 4.1, SWE-Atlas-QnA-AA y FrontierCode 2.0).

| Benchmark | Mistral 5 Nano Preview (Max), arnes Mistral Vibe | GLM-5.3-Flash (Max) 320B/18B, arnes Mistral Vibe |
|---|---|---|
| Coding Agent Index total | 31,1 | 36,8 |
| Terminal-Bench 4.1 | 25,8 | 34,3 |
| SWE-Atlas-QnA-AA | 48,4 | 57,3 |
| FrontierCode 2.0 | 19,2 | 18,8 |

Artificial Analysis no habia publicado puntuaciones del Coding Agent Index para Inkling 2 Small, Qwen4 35B A3B ni Qwen3.8-Flash-Next en el momento de redactar la model card.

### Artificial Analysis Cyber Index v1 (preliminar)

La model card describe este indice como la media equiponderada de tres evaluaciones de seguridad defensiva sobre codigo fuente (CWE-Bench-AA, DeepsecBench-AA con metrica F2 y CyberGym-E2E-AA). En la informacion proporcionada la tabla aparece truncada: solo consta la fila de cabecera con Mistral 5 Nano Preview (95,2B/6,7B), GLM-5.3-Flash (Max) (320B/18B) y el inicio del nombre de Inkling 2 Small, sin valores numericos disponibles.

No se han publicado en la informacion disponible resultados de benchmarks clasicos adicionales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 63,3 GB, coherente con pesos en precision MXFP4 (95,2B parametros a 4 bits mas overhead). Con cuantizacion MXFP4 el modelo cabe en una GPU de 80 GB con margen para cache KV; el autor indica explicitamente 1x H100 o 1x H200 en FP8.
- GPU recomendadas: una unica NVIDIA H100 o H200 segun la model card. En FP8, los 95,2B parametros requeririan aproximadamente 95 GB solo de pesos, por lo que el despliegue FP8 en una H100 de 80 GB no estaria garantizado sin cuantizacion adicional; conviene verificar la configuracion exacta antes de aprovisionar.
- GPU de consumo: no disponible. No hay datos que confirmen que el modelo completo quepa en tarjetas como RTX 4090 (24 GB) o RTX 5090; el tamano del repo (63,3 GB) excede la VRAM de cualquier GPU de consumo individual, por lo que haria falta descarga a CPU o cuantizacion agresiva no documentada.
- Opciones de despliegue: la etiqueta del modelo incluye `vLLM` como motor soportado. No se menciona soporte de llama.cpp, Ollama, TGI ni otros motores. Para 1M de tokens de contexto, la cache KV sera el factor dominante de memoria y habra que medirla con la configuracion de atencion concreta del modelo.
- Latencia y throughput: no disponibles. La model card solo indica cualitativamente que el nivel low es el mas rapido y el max el mas lento, y que el coste de inferencia es bajo a alto volumen por los 6,7B de parametros activos.

## Comparativa con modelos similares

| Criterio | Mistral 5 Nano Preview (Max) | Inkling 2 Small | Qwen4 35B A3B (xhigh) | Qwen3.8-Flash-Next |
|---|---|---|---|---|
| Parametros totales / activos | 95,2B / 6,7B | 594B / 17B | 35B / 3B (sin contar embedding n-gram de 20B ni cabeza MTP de 2B) | 125B / 6B (sin contar embedding n-gram de 51B ni cabeza MTP de 4B) |
| Contexto | 1M tokens | No disponible | No disponible | No disponible |
| Intelligence Index v5.0.2 | 35,6 | 30,7 | 24,7 | 28,2 |
| Coding Agent Index v2.1 | 31,1 (arnes Mistral Vibe) | No disponible | No disponible | No disponible |
| Multimodalidad | Texto e imagen de entrada | No disponible | No disponible | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License | No disponible | No disponible | No disponible |
| Disponibilidad | Repositorio Hugging Face, 63,3 GB, 0 descargas | No disponible | No disponible | No disponible |

Frente a GLM-5.3-Flash (320B totales, 18B activos), el Coding Agent Index total es inferior (31,1 frente a 36,8) y tambien en Terminal-Bench 4.1 (25,8 frente a 34,3) y SWE-Atlas-QnA-AA (48,4 frente a 57,3), aunque es ligeramente superior en FrontierCode 2.0 (19,2 frente a 18,8), con menos de un tercio de los parametros totales.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, composicion del dataset ni evaluaciones de seguridad de contenido; debe asumirse riesgo de sesgo no medido en los aproximadamente 50 idiomas declarados.
- Riesgo de alucinacion: aunque el bloque de benchmarks cita una puntuacion de no alucinacion de 82,4 en AA-Omniscience v1.1, la precision de conocimienton en esa misma prueba es baja (19,7), de modo que el modelo tiende a no responder antes que a inventar, pero su cobertura factual es limitada. Conviene verificar afirmaciones factuales en produccion.
- Ventana de contexto: el modelo anuncia 1M de tokens, pero no se han publicado evaluaciones especificas de recuperacion en contextos largos (por ejemplo, needle-in-a-haystack o RULER); la precision en posiciones lejanas no esta garantizada.
- Licencia: la Mistral 5 Ecosystem Open-Weight License no se reproduce en la informacion disponible y la etiqueta general es `license:other`; antes de uso comercial hay que leer `LICENSE.md` para conocer restricciones de uso, redistribucion y atribucion.
- Uso prohibido o desaconsejado segun el autor: no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- Estado de publicacion: el repositorio tiene 0 descargas y 0 likes, fue creado y actualizado el mismo dia y se etiqueta como "Preview"; la reproducibilidad de los resultados de la model card fuera del entorno del autor no esta verificada de forma independiente.
- Los resultados comparativos proceden de la propia model card y de Artificial Analysis; en el Cyber Index la informacion esta truncada y no permite extraer valores.
- Requisitos de despliegue: el modelo con 95,2B parametros a MXFP4 ocupa 63,3 GB, por lo que no cabe en GPU de consumo y su ejecucion en 80 GB con 1M de contexto dependera de la cache KV y de la configuracion de atencion.

## Enlaces

- Hugging Face: https://huggingface.co/sarankgm/NemoChonk-Nano-95B-A7B-Preview
- Licencia (archivo dentro del repositorio): https://huggingface.co/sarankgm/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Perfil de Mistral en Hugging Face, mencionado en la model card: https://huggingface.co/mistralai
- Papers, blogs, repositorios de codigo y demos adicionales: no disponibles en la informacion proporcionada.
