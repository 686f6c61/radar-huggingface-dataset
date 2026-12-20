# nokkela-ai/NemoChonk-Flash-422B-A24B-Preview

## Resumen

NemoChonk-Flash-422B-A24B-Preview es un modelo de lenguaje multimodal de tipo mixture-of-experts (MoE) desarrollado por Mistral AI (bajo la marca NemoChonk) y distribuido en Hugging Face mediante un fork independiente de Nokkela.AI. Con 422,1 mil millones de parametros totales y 24,1 mil millones activos por token, ofrece una ventana de contexto de 1 millon de tokens y entrada multimodal (texto e imagen), con salida exclusivamente textual. Fue preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition.

El modelo esta disenado para cargas de trabajo de produccion que requieren equilibrio entre inteligencia frontier, velocidad y coste, con especial enfasis en flujos agenticos y generacion de codigo, incluyendo uso de herramientas multi-paso y tareas de horizonte largo. Incorpora niveles de esfuerzo de razonamiento configurables (low, high, max) que permiten ajustar latencia frente a precision por peticion.

Su relevancia actual radica en que compite con modelos abiertos frontier de mayor tamano total (como DeepSeek V4.1 Flash o GLM-5.3) manteniendo un numero total de parametros menor, y en que su licencia Mistral 5 Ecosystem Open-Weight permite uso comercial bajo condiciones especificas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer multimodal (texto e imagen) |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 48 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | safetensors (repo de 258,3 GB) |
| Tokenizer | n4-v6 (vocabulario de ~262k) |
| Modalidades | Entrada texto e imagen, salida texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |
| Hardware minimo recomendado | 8xH100, 4xH200, 2xB200 o 2xB300 |
| Pipeline | image-text-to-text |
| Region | eu |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con 422,1B parametros totales y 24,1B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso de tamano equivalente. El tokenizer n4-v6 con vocabulario de ~262k tokens esta optimizado para cobertura multilingue amplia (48 idiomas). La entrada es multimodal (texto e imagen), mientras que la salida es solo texto.

El preentrenamiento se realizo conjuntamente con NVIDIA a traves de la Nemotron Coalition. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo soporta niveles de esfuerzo de razonamiento configurables (low, high, max), lo que sugiere un entrenamiento orientado a razonamiento adaptativo, aunque los detalles tecnicos de dicho mecanismo no estan disponibles. La recomendacion de muestreo del autor es temperature=1.0, top_p=1.0 y min_p=0.005.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos con niveles de esfuerzo configurables (low, high, max).
- Comprension de imagenes como entrada (image-text-to-text), con salida textual.
- Generacion y edicion de codigo, con fortaleza declarada en cargas agenticas y de programacion.
- Soporte de tool calling y function calling para flujos agenticos multi-paso.
- Razonamiento de horizonte largo y sesiones agenticas extendidas gracias a la ventana de 1M tokens.
- Capacidades multilingues en 48 idiomas, incluyendo espanol, ingles, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, hindi y muchos otros.
- Modo de razonamiento adaptativo por peticion: low para latencia, max para tareas complejas.
- Capacidad de procesar documentos largos (PDF, informes) segun los benchmarks GDP.pdf reportados.

## Casos de uso

- Copilotos de programacion en produccion: el modelo puede integrarse en IDE o pipelines de CI/CD para generar, revisar y parchear codigo, aprovechando su soporte de tool calling y su rendimiento en Terminal-Bench 4.1 (44,4) y SWE-Atlas-QnA-AA (57,5).
- Flujos agenticos multi-paso: con 1M tokens de contexto y tool calling, es adecuado para agentes que ejecutan tareas largas (busqueda, edicion de archivos, ejecucion de comandos) manteniendo el estado de la sesion sin truncar.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar informes, contratos o bases de codigo completas en una sola pasada; su puntuacion en GDP.pdf (27) lo situa por delante de alternativas como DeepSeek V4.1 Flash (22,8) o GLM-5.3 (11,2).
- Automatizacion de operaciones y terminal: con Terminal-Bench 4.1 (44,4) y AutomationBench-AA (71,4), es util para agentes que operan entornos de linea de comandos y automatizan tareas administrativas.
- Atencion al cliente multilingue: los 48 idiomas soportados y la ventana de contexto larga permiten gestionar conversaciones multi-turno con historial extenso y clientes en distintos idiomas.
- Revision de seguridad defensiva: el Cyber Index v1 (65,0) indica capacidad para encontrar y parchear debilidades (CWE-Bench-AA), triaje de hallazgos de escaneres y reproduccion de bugs de memoria.
- Asistentes con entrada de imagen: la modalidad image-text-to-text permite tareas como extraccion de informacion de capturas, diagramas o documentos escaneados, con salida textual estructurada.
- Investigacion cientifica asistida: con CritPt v2 Hard (53,5) y Terminal-Bench-Science 0.1 (22,9), puede apoyar tareas de razonamiento cientifico y analisis tecnico.

## Benchmarks y rendimiento

### Artificial Analysis Intelligence Index v5.0.2

| Benchmark | Mistral 5 Flash Preview (Max) 422,1B total, 24,1B activos | DeepSeek V4.1 Flash 1214 (Max) 552B total, 8B/16B activos | GLM-5.3 744B total, 40B activos | Amazon Ergo 1,1T total, 55B activos |
|---|---|---|---|---|
| Intelligence Index total | 40,4 | 40,6 | 31,3 | 38,0 |
| AA-Briefcase v1.1 | 58,7 | 56,8 | 49,9 | 56,5 |
| AutomationBench-AA | 71,4 | 73,4 | 62,2 | 69,0 |
| GDP.pdf | 27 | 22,8 | 11,2 | 16,2 |
| FrontierCode 2.0-AA | 24,9 | 28,4 | 21,6 | 28,8 |
| Terminal-Bench 4.1 | 44,4 | 53,0 | 40,9 | 49,0 |
| Terminal-Bench-Science 0.1 | 22,9 | 30,5 | 9,5 | 19,5 |
| CritPt v2 Hard | 53,5 | 42,0 | 33,5 | 38,0 |
| AA-Omniscience v1.1 Accuracy | 36,7 | 38,8 | 32,3 | 34,0 |
| AA-Omniscience v1.1 Non-hallucination | 54,9 | 35,8 | 61,1 | 77,4 |
| HLE-Diamond | 32,7 | 33,1 | 17,9 | 20,5 |

### Artificial Analysis Coding Agent Index v2.1

| Benchmark | Mistral 5 Flash Preview (Max) Mistral Vibe | DeepSeek V4.1 Flash 1214 (Max) DeepSeek Harness | GLM-5.3 (Max) OpenCode |
|---|---|---|---|
| Coding Agent Index total | 43,1 | 49,0 | 40,1 |
| Terminal-Bench 4.1 | 47,0 | 54,0 | 40,4 |
| SWE-Atlas-QnA-AA | 57,5 | 63,4 | 58,6 |
| FrontierCode 2.0 | 24,7 | 29,5 | 21,3 |

### Artificial Analysis Cyber Index v1 (preliminar)

| Benchmark | Mistral 5 Flash Preview 422,1B total, 24,1B activos | DeepSeek V4.1 Flash 1017 (Max) 552B total, 8B/16B activos | GLM-5.3 (Max) 744B total, 40B activos |
|---|---|---|---|
| Cyber Index total | 65,0 | no disponible | no disponible |

## Requisitos de hardware

- Hardware minimo recomendado por el autor: 8xH100, 4xH200, 2xB200 o 2xB300.
- VRAM estimada: no disponible de forma explicita; el repo de pesos ocupa 258,3 GB en safetensors, lo que da una cota inferior aproximada para cargar el modelo sin cuantizar.
- No cabe en GPU de consumo (RTX 4090, etc.) en precision completa; se requiere hardware de centro de datos o cuantizacion agresiva no documentada.
- Opciones de despliegue: el tag del repo incluye vLLM, por lo que vLLM es el motor de inferencia soportado de forma explicita. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El nivel de esfuerzo de razonamiento (low/high/max) permite ajustar latencia por peticion, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Intelligence Index | Coding Agent Index | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview (Mistral 5 Flash Preview) | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | 40,4 | 43,1 | Hugging Face (fork Nokkela.AI) |
| DeepSeek V4.1 Flash 1214 | 552B / 8B prefill, 16B decode | no disponible | no disponible | 40,6 | 49,0 | no disponible en la informacion |
| GLM-5.3 | 744B / 40B | no disponible | no disponible | 31,3 | 40,1 | no disponible en la informacion |
| Amazon Ergo | 1,1T / 55B | no disponible | no disponible | 38,0 | sin puntuacion | no disponible en la informacion |

El modelo de Mistral iguala practicamente a DeepSeek V4.1 Flash en Intelligence Index (40,4 frente a 40,6) con menos parametros totales (422,1B frente a 552B), y supera claramente a GLM-5.3 y Amazon Ergo en ese indice. En cambio, queda por detras de DeepSeek en Terminal-Bench 4.1 y Coding Agent Index, y por detras de Amazon Ergo en no-alucinacion (54,9 frente a 77,4).

## Limitaciones y advertencias

- El modelo no esta disenado para diagnostico medico, asesoria legal ni decisiones de alto riesgo sin revision humana, segun el propio autor.
- Riesgo de alucinacion: la puntuacion de no-alucinacion en AA-Omniscience v1.1 es 54,9, inferior a GLM-5.3 (61,1) y Amazon Ergo (77,4), lo que indica una tasa de alucinacion no despreciable en tareas de conocimiento.
- La licencia Mistral 5 Ecosystem Open-Weight License es de tipo "other" con condiciones especificas; es necesario revisar el archivo LICENSE.md antes de uso comercial.
- El modelo es un fork independiente de Nokkela.AI del original de Mistral AI; conviene verificar que los pesos y la configuracion coinciden con el modelo base antes de usarlo en produccion.
- No se dispone de informacion sobre sesgos conocidos, datos de entrenamiento ni procesos de alineacion (RLHF/DPO).
- El soporte de cuantizacion no esta documentado; el despliegue en hardware de consumo no es viable sin cuantizacion adicional no oficial.
- El modelo solo produce salida textual; no genera imagenes ni audio.
- La ventana de 1M tokens puede degradar la calidad en tareas que requieren atencion precisa sobre documentos muy largos, aunque no hay datos publicados al respecto.

## Enlaces

- Hugging Face (fork Nokkela.AI): https://huggingface.co/nokkela-ai/NemoChonk-Flash-422B-A24B-Preview
- Modelo base original (Mistral AI): https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Perfil de Mistral AI en Hugging Face: https://huggingface.co/mistralai
- Banner del fork (Nokkela.AI): https://raw.githubusercontent.com/NokkelaAI/nokkela-huggingface-fork-banner/main/nokkela-fork-banner.svg
- Licencia (LICENSE.md en el repo): https://huggingface.co/nokkela-ai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md
