# unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es la version cuantizada en formato GGUF, publicada por Unsloth, del modelo Mistral 5 Nano Preview de Mistral AI. Se trata de un modelo de mezcla de expertos (MoE) con 95.192.439.439 parametros totales y 6,7B parametros activos, disenado para ofrecer un rendimiento de gama alta con un coste de inferencia reducido y un footprint de GPU pequeno. Admite entrada multimodal de texto e imagen, con salida de texto, y una ventana de contexto de 1 millon de tokens.

El modelo base fue el primer modelo preentrenado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition. Su relevancia actual radica en que combina una ventana de contexto de 1M tokens, razonamiento configurable en tres niveles (low, high y max) y soporte para cerca de 50 idiomas, todo ello en un paquete que cabe en una sola GPU H100 o H200. Esta variante GGUF de Unsloth emplea cuantizacion dinamica v3.1 con imatrix, orientada a maximizar la precision en inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1, con imatrix); niveles concretos no disponibles |
| Idiomas soportados | ~50: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (repo de 283,4 GB); safetensors disponible en el modelo base |

Otros datos relevantes del modelo base: tokenizer n4-v6 con vocabulario de ~262k tokens, precision MXFP4 y modalidades de texto e imagen como entrada y texto como salida.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos con 95,2B parametros totales de los que solo 6,7B se activan por token, lo que reduce el coste computacional por inferencia a pesar del tamano del modelo. El modelo base fue preentrenado conjuntamente por Mistral AI y NVIDIA mediante la Nemotron Coalition, la primera colaboracion de este tipo entre ambas companias. Se desconoce el numero exacto de tokens de entrenamiento, la composicion del dataset y si se aplicaron tecnicas de RLHF o DPO, ya que esa informacion no esta disponible en la documentacion proporcionada.

Entre las innovaciones destacables figuran el razonamiento configurable por peticion (low, high y max, con high por defecto), que permite ajustar latencia frente a precision, y una ventana de contexto de 1M tokens pensada para documentos largos y sesiones agenticas extensas. El tokenizer n4-v6, con un vocabulario de aproximadamente 262.000 tokens, facilita la cobertura de los cerca de 50 idiomas soportados. La version publicada por Unsloth aplica cuantizacion dinamica v3.1 con imatrix, una tecnica que asigna precision de forma selectiva por capas para preservar la calidad en la inferencia local.

## Capacidades

- Generacion de texto y razonamiento con nivel de esfuerzo configurable (low, high, max).
- Entrada multimodal: acepta texto e imagen y produce texto.
- Generacion de codigo y tareas de ingenieria de software, con evaluaciones agenticas publicadas (Terminal-Bench, FrontierCode, SWE-Atlas).
- Razonamiento matematico y cientifico de varios pasos (evaluado en CritPt y Terminal-Bench-Science).
- Soporte multilingue en aproximadamente 50 idiomas, incluidos espanol, ingles, frances, aleman, chino, japones, arabe, hindi y muchos otros.
- Flujos agenticos y razonamiento multi-paso; la model card recomienda descomponer tareas y definir herramientas explicitamente.
- Conversacional, con recomendaciones de muestreo: temperature=1.0, top_p=1.0 y min_p=0.005.
- Compatible con endpoints (tag endpoints_compatible en el Hub).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible, aunque la guia de prompting menciona definir herramientas para flujos agenticos.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1M tokens, manteniendo el historial completo de la interaccion sin truncar y con un coste de inferencia bajo al activar solo 6,7B parametros por token.
- Generacion de codigo en produccion: sus resultados en FrontierCode 2.0-AA (28,2) y Terminal-Bench 4.1 (32,8) lo hacen adecuado para asistentes de programacion y tareas agenticas de edicion de codigo en entornos de terminal.
- Analisis de documentos extensos: informes, contratos o expedientes de cientos de miles de tokens pueden procesarse en una sola pasada gracias al contexto de 1M tokens, con la opcion de razonamiento max para extraccion precisa.
- Traduccion y localizacion multilingue: con ~50 idiomas soportados, sirve para traducir contenido entre idiomas europeos, asiaticos y de Oriente Medio en pipelines de localizacion de producto.
- Copilotos con entrada visual: al aceptar imagenes como entrada, puede integrarse en asistentes que interpretan capturas de pantalla, diagramas o documentos escaneados y responden en texto.
- Flujos agenticos de automatizacion: su buen resultado en AutomationBench-AA (70,2) lo hace apto para agentes que ejecutan tareas multi-paso con herramientas definidas, descomponiendo el objetivo en pasos explicitos.
- Investigacion y fine-tuning local: al publicarse en GGUF y con guias de Unsloth para ejecucion y entrenamiento local, es util para investigadores que necesitan un modelo de gama alta en hardware propio.
- Resumen y sintesis de alto volumen: con 6,7B parametros activos y despliegue en una sola H100/H200, es viable para cargas de resumen masivo con coste controlado.

## Benchmarks y rendimiento

Resultados publicados en la model card (Artificial Analysis Intelligence Index v5.0.2):

| Benchmark | Mistral 5 Nano Preview (Max) 95,2B total / 6,7B activos | Inkling 2 Small 594B total / 17B activos | Qwen4 35B A3B (xhigh) 35B total / 3B activos | Qwen3.8-Flash-Next 125B total / 6B activos |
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

La model card menciona tambien el Artificial Analysis Coding Agent Index v2.1 (media de Terminal-Bench 4.1, SWE-Atlas-QnA-AA y FrontierCode 2.0) y una comparativa con GLM-5.3-Flash (320B total, 18B activos), pero los valores completos de esa tabla no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- Hardware de referencia segun la model card: 1 GPU H100 o 1 GPU H200 en precision FP8 para el modelo base.
- Rendimiento reportado por Unsloth: 172 tok/s en una RTX 5090 con Unsloth Desktop (variante GGUF).
- El repo GGUF ocupa 283,4 GB en total, lo que refleja multiples niveles de cuantizacion; el tamano de cada archivo concreto no esta disponible.
- VRAM estimada por cuantizacion: no disponible en la informacion proporcionada; la guia de Unsloth (enlace mas abajo) detalla los requisitos de RAM y VRAM.
- Cabe en GPU de consumo: si, segun el dato de 172 tok/s en RTX 5090; otros modelos de consumo no confirmados.
- Opciones de despliegue: llama.cpp y Unsloth Desktop confirmados; vLLM, Ollama y TGI no confirmados en la informacion disponible.
- Latencia y throughput: 172 tok/s en RTX 5090 con Unsloth Desktop; resto de configuraciones no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Intelligence Index (AA v5.0.2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Nano Preview (NemoChonk 95B) | 95,2B / 6,7B | 1M tokens | 35,7 | Mistral 5 Ecosystem Open-Weight License | GGUF en Unsloth; base en Mistral AI |
| Inkling 2 Small | 594B / 17B | no disponible | 30,7 | no disponible | no disponible |
| Qwen4 35B A3B | 35B / 3B | no disponible | 24,7 | no disponible | GGUF y FP8 en Unsloth |
| Qwen3.8-Flash-Next | 125B / 6B | no disponible | 28,2 | no disponible | no disponible |
| GLM-5.3-Flash | 320B / 18B | no disponible | no disponible | no disponible | no disponible |

NemoChonk 95B lidera el Intelligence Index frente a las alternativas listadas, con ventaja especialmente marcada en AutomationBench-AA, Terminal-Bench y CritPt, aunque queda por detras de Inkling 2 Small en AA-Omniscience Accuracy y HLE-Diamond.

## Limitaciones y advertencias

- La model card indica explicitamente que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: la puntuacion de no-alucinacion en AA-Omniscience es 82,4, buena pero no perfecta; la precision en conocimiento (AA-Omniscience Accuracy, 19,7) es baja en terminos absolutos, por lo que conviene verificar datos factuales.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Licencia: Mistral 5 Ecosystem Open-Weight License; es una licencia "other" con terminos propios que deben revisarse antes de uso comercial. No es una licencia permisiva estandar como Apache 2.0.
- El modelo es una "Preview": puede haber cambios o discontinuidad en versiones futuras.
- La cuantizacion GGUF introduce perdida de precision respecto al modelo base en FP8/MXFP4; Unsloth afirma que su cuantizacion dinamica v3.1 con imatrix minimiza esa perdida, pero no se aportan cifras de degradacion.
- El contexto de 1M tokens no implica que el rendimiento se mantenga uniforme en toda la ventana; no hay datos publicados de evaluacion a longitud maxima.
- La cobertura de ~50 idiomas no garantiza calidad uniforme; no se publican resultados por idioma.
- El soporte de tool calling no esta confirmado explicitamente en la documentacion disponible.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Guia de Unsloth para ejecutar Mistral 5 Nano (NemoChonk 95B): https://unsloth.ai/docs/models/mistral-5-nemochonk
- Documentacion de Unsloth Dynamic v3.1 GGUFs: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Web de Unsloth: https://unsloth.ai/
- Repositorio GitHub de Unsloth: https://github.com/unslothai/unsloth/
- Comunidad Discord de Unsloth: https://discord.gg/unsloth
- Listado de modelos de Unsloth en Hugging Face: https://huggingface.co/unsloth/models
