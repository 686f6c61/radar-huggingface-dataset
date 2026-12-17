# nxtlvltech/DeepSeek-V4.1-Flash-1214-B-Line-IQ

## Resumen

DeepSeek-V4.1-Flash-1214-B-Line-IQ es una cuantización agresiva del modelo MoE DeepSeek-V4.1-Flash-1214 de DeepSeek-AI, publicada por el usuario nxtlvltech bajo licencia MIT. El objetivo es reducir el peso original (unos 510 GB, dominado por 15.360 expertos enrutados) hasta unos 121 GB en el repositorio, de modo que el modelo completo —salvo las tablas Engram— quepa en la memoria de cuatro tarjetas Intel Arc Pro B70 de 32 GB con margen para contextos largos.

La cuantización mantiene el tronco (atención, expertos compartidos, router, normas y cabeza de salida) en la precisión original de DeepSeek (FP8/BF16 y Q8_0), y solo comprime los expertos enrutados a aproximadamente 1,52 bits por peso mediante formatos ggml IQ1_XS e IQ2_XXS. No es un archivo GGUF estándar: requiere el motor B-Line, un fork modificado de Xenithium, y no re-hospeda las tablas Engram del modelo original, que deben descargarse del repositorio de DeepSeek-AI.

Es relevante porque demuestra una vía para ejecutar un MoE de gran escala en hardware consumer/prosumer con aceleración Intel Arc, con capas MTP (multi-token prediction) conservadas para decodificación especulativa, aunque con una pérdida de calidad medible y documentada por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con capas MTP; tronco FP8/BF16, expertos cuantizados IQ1_XS/IQ2_XXS |
| Parametros totales | No disponible en la informacion proporcionada (el peso original ronda los 510 GB; el repo cuantizado ocupa 121,1 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible explicitamente; el autor reporta pruebas con 8 usuarios a ~64K tokens y ~1M tokens por usuario en la build candidata |
| Tipos de cuantizacion | Expertos enrutados: IQ1_XS (46 bytes por 256 pesos) e IQ2_XXS (66 bytes por 256 pesos); tronco FP8/BF16 sin cambios; cabeza de salida Q8_0; MTP en formato propio xf4 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Formato propietario B-Line (no GGUF estandar): `experts-iq-L00..L39`, `trunk-fp8-L00..L39`, `top.safetensors`, `engram-small-fp8.safetensors`, `trunk-mtp0..2`, `experts-xf4-mtp0..2` |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek-AI con 40 capas y 384 expertos enrutados por capa (15.360 expertos en total), mas expertos compartidos, atencion y router. La cuantizacion conserva intactos los bytes FP8/BF16 del tronco (atencion, expertos compartidos, router y normas), la cabeza de salida en Q8_0 y las capas de multi-token prediction (MTP) del original, que actuan como drafter para decodificacion especulativa. Solo los expertos enrutados se comprimen: 9.152 expertos quedan integramente en IQ1_XS y 6.208 usan IQ2_XXS en la proyeccion down, seleccionados por importancia, con un promedio de 1,52 bits por peso.

El proceso de cuantizacion se hizo capa por capa con compensacion de error estilo GPTQ por bloques, ejecutado en CPU con los cuantizadores ggml IQ1_XS/IQ2_XXS (MIT) durante 243 minutos con 12 procesos trabajadores. Los datos de calibracion son exclusivamente publicos: 48 secuencias de 512 tokens (24.576 tokens) extraidas de NVIDIA OpenCodeInstruct, Microsoft Orca-Math, Salesforce xLAM function-calling y NousResearch Hermes function-calling, en revisiones fijadas y documentadas. No se usaron datos privados ni conjuntos generados por modelos. Los prompts de evaluacion estan separados del texto de calibracion. La referencia para todas las comparaciones es una copia exacta de los pesos de DeepSeek (expertos FP4 copiados byte a byte).

## Capacidades

- Generacion de texto conversacional y continuacion de contexto largo (hasta ~1M tokens por usuario en pruebas del autor).
- Razonamiento con modo thinking: las respuestas de pensamiento terminan por si solas (5/5 en la build final).
- Generacion de codigo: 6/6 en tareas publicas de codigo y edicion de archivos con prompts cortos.
- Matematicas: 6/6 en tareas publicas de matematicas; 93 % de acuerdo top-1 con la copia exacta en chat de matematicas sin thinking.
- Tool calling / function calling: harness de 22 casos con 20-21/22 en tres ejecuciones de la build final.
- Capacidades de agente y razonamiento multi-paso: 90 % de acuerdo top-1 en chat de agente con thinking.
- Recuperacion en contexto largo (needle test): 8/8 con 8 usuarios a ~64K tokens y 8/8 a ~1M tokens en la build candidata.
- Decodificacion especulativa mediante las capas MTP conservadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local de un MoE de gran escala en hardware Intel Arc: el modelo cabe en 4 x Arc Pro B70 de 32 GB (~26,4 GiB por tarjeta), permitiendo inferencia privada sin GPU de centro de datos.
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto muy largo (pruebas con ~64K y ~1M tokens por usuario), adecuado para hilos de soporte extensos con historial completo.
- Generacion de codigo en produccion: soporta tool calling (20-21/22 en el harness) y edicion de archivos con prompts cortos a 139 tok/s de decodificacion, integrable en pipelines de asistencia de codigo.
- Agentes autonomos con razonamiento multi-paso: el modo thinking con 90 % de acuerdo top-1 en chat de agente y tool calling permiten bucles de planificacion y ejecucion de herramientas.
- Analisis de documentos largos y recuperacion de informacion: el needle test 8/8 a ~1M tokens por usuario valida el uso en tareas de QA sobre corpus extensos.
- Resolucion de problemas matematicos asistidos: 6/6 en tareas publicas y 93 % de acuerdo top-1 en chat de matematicas, util para tutoria o verificacion de calculos.
- Investigacion sobre cuantizacion extrema de MoE: el repositorio documenta metodologia, calibracion y metricas KL, sirviendo como referencia reproducible para estudiar formatos de ~1,5 bits por peso.

## Benchmarks y rendimiento

El autor no publica benchmarks estandar (MMLU, HumanEval, GSM8K); reporta metricas de fidelidad frente a la copia exacta de los pesos originales:

| Test | Resultado |
|---|---|
| KL media exacta, 12 prompts publicos cortos (2.772 tokens, todas las posiciones) | 0,536 |
| Top-1 identico a la copia exacta, mismos 12 prompts | 79,2 % |
| KL aproximada (solo top-5 logits), 200 prompts publicos | 0,292 (mediana 0,075) |
| Top-1 identico a la copia exacta, mismos 200 prompts | 76,5 % |
| 18 tareas publicas (6 codigo, 6 matematicas, 6 tool calls, greedy) | 18/18 (copia exacta 18/18) |
| Needle test corto (~1,5K tokens, 6 codigos) | 6/6 (copia exacta 6/6) |
| Tool calling, harness de 22 casos, T=1,0 (3 ejecuciones) | 21/22, 20/22, 21/22 |
| Needle test, 8 usuarios a ~64K tokens (build final) | 8/8 |
| Needle test, 8 usuarios a ~1M tokens (build candidata) | 8/8 (re-test en curso) |

Puntos debiles medidos (acuerdo top-1 con la copia exacta, sonda de 200 prompts): tool-call con thinking 50 %, chat de agente 65 %, matematicas con thinking 68 %. Puntos fuertes: matematicas chat sin thinking 93 %, agente con thinking 90 %.

Velocidad en B-Line sobre 4 x Arc Pro B70, 1 usuario, respuestas de 400 tokens via API OpenAI, greedy (decodificacion / extremo a extremo en tok/s): codigo 66/53, agente 63/51, matematicas 57/46, chat 43/37, edicion de archivo con prompt corto 139/44.

## Requisitos de hardware

- VRAM: ~26,4 GiB por tarjeta repartido en 4 tarjetas (111,3 GB de pesos totales, 103,7 GiB); el repositorio completo ocupa 121,1 GB.
- GPU recomendadas: 4 x Intel Arc Pro B70 de 32 GB (configuracion de referencia del autor). No se documenta soporte para NVIDIA ni AMD.
- Las tablas Engram (~190 GiB) no estan en el repositorio y residen en RAM del host, con una fila consultada por token; hay que descargarlas del repositorio de DeepSeek-AI.
- No cabe en GPU consumer de un solo dispositivo; requiere el motor B-Line (fork de Xenithium) y no es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput medidos: 37-53 tok/s extremo a extremo y 43-139 tok/s de decodificacion segun tarea, con 1 usuario y layout de 8 x 1M.
- Calidad de servicio con 8 usuarios concurrentes: needle test 8/8 a ~64K tokens (build final) y 8/8 a ~1M tokens (build candidata).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El autor indica explicitamente que no ha medido el modelo frente a otras cuantizaciones de DeepSeek-V4.1-Flash-1214 sobre texto en formato chat y no reclama superioridad sobre ninguna de ellas. La unica referencia cuantitativa es la copia exacta de los pesos originales de DeepSeek (FP4 en expertos), frente a la cual se reportan las metricas de la seccion de benchmarks.

## Limitaciones y advertencias

- Perdida de calidad real y medible: KL media exacta de 0,536 y acuerdo top-1 del 76,5-79,2 % con la copia exacta; el propio autor califica los valores absolutos de KL como altos.
- Puntos debiles en tool-call con thinking (50 % de acuerdo top-1), chat de agente (65 %) y matematicas con thinking (68 %).
- Calibracion escasa: 24.576 tokens, sin trayectorias de agente; puede degradar en dominios alejados de los datos de calibracion.
- El caso "call-inside-thinking" del harness de tool calling falla la comprobacion de palabras clave del evaluador aunque la llamada sea correcta.
- No es un GGUF estandar: requiere el motor B-Line (fork de Xenithium); no funciona en llama.cpp, Ollama, vLLM ni TGI.
- Las tablas Engram (~190 GiB) no se re-hospedan y deben obtenerse del repositorio de DeepSeek-AI; su ausencia impide ejecutar el modelo tal cual.
- Hardware restringido: solo se documenta la ejecucion en 4 x Intel Arc Pro B70; no hay datos para otras GPU.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; el autor no cambio el entrenamiento de seguridad ni el comportamiento del modelo base.
- Idiomas soportados no disponibles; no se documenta cobertura multilingue.
- Licencia MIT para el paquete de cuantizacion; los creditos del modelo pertenecen a DeepSeek-AI. Verificar terminos del modelo base antes de uso comercial.
- El re-test del needle test a ~1M tokens sobre la build final estaba en curso al publicarse la ficha; ese resultado es de la build candidata.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/DeepSeek-V4.1-Flash-1214-B-Line-IQ
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor B-Line (fork de Xenithium): https://github.com/nxtlvlyt/b-line
- Datasets de calibracion y procedencia: NVIDIA OpenCodeInstruct, Microsoft Orca-Math, Salesforce xLAM function-calling, NousResearch Hermes function-calling (revisiones fijadas en `DATASETS-ALLOWLIST.md` / `PROVENANCE-DATASETS.json` del repositorio)
- Ficheros de procedencia y verificacion en el repositorio: `PROVENANCE.json`, `SHA256SUMS`, `manifest.json`, `tier_map.json`
