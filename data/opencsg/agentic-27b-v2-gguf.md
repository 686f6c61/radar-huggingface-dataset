# opencsg/Agentic-27B-V2-GGUF

## Resumen

Agentic-27B-V2-GGUF es la distribucion cuantizada en formato GGUF del modelo OpenCSG Agentic-27B-V2, un modelo de lenguaje multimodal (image-text-to-text) de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) desarrollado por OpenCSG, una iniciativa fundada en 2023 orientada a construir un ecosistema abierto de modelos de lenguaje. El modelo esta disenado especificamente para tareas de agente: uso de herramientas, function calling y razonamiento multi-paso, y se distribuye con etiquetas que lo vinculan a la familia Qwen (tag "qwen3.8").

El problema que aborda esta version es la brecha entre el modelo original en BF16 (que requiere al menos una GPU de 80 GB) y el hardware real de desarrolladores y empresas: tarjetas de 16-32 GB, Mac con Apple Silicon, GPU AMD/Intel o incluso despliegue en CPU. Para ello se publican 8 niveles de cuantizacion GGUF (de Q8_0 a IQ2_M, entre 29,1 GB y 10,8 GB) mas un proyector visual `mmproj` en F16 de 0,93 GB que habilita la entrada de imagenes.

La relevancia actual reside en que los modelos de agente leen datos privados (ficheros locales, correo, bases de datos, repositorios) y por tanto deben poder desplegarse de forma local o en intranet. La model card insiste en que, al encadenar decenas o cientos de llamadas por tarea, el error de cuantizacion se acumula, y por eso la version cuantizada se presenta con metricas de fidelidad frente a BF16 (97,3 % de coincidencia top-1 en Q4_K_M, 99,3 % en Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer multimodal image-text-to-text; la model card no detalla la arquitectura interna) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 262.144 tokens en vLLM con memoria suficiente; 32.768-131.072 tokens en los ejemplos de llama.cpp |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M; proyector visual mmproj en F16; el ecosistema completo incluye tambien FP8, INT8, NVFP4, W4A16, W4AFP8 y EXL3 (2,5 y 3,0 bpw) |
| Idiomas soportados | zh (chino), en (ingles) |
| Licencia | opencsg-model-and-dataset-license (licencia propia de OpenCSG, con autorizacion comercial aparte) |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); el repo base ofrece otros formatos (FP8, safetensors, EXL3) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la model card proporcionada. Los metadatos indican que es un modelo multimodal de tipo image-text-to-text, con un proyector visual separado en el repo GGUF (`mmproj-Agentic-27B-V2-F16.gguf`), y el tag "qwen3.8" sugiere que deriva de la familia Qwen. El pipeline de inferencia documentado emplea el parser de razonamiento `qwen3` y el parser de tool calls `qwen3_xml` en vLLM, lo que refuerza esa vinculacion.

En cuanto al entrenamiento, la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Si se documenta una innovacion relevante en el despliegue: soporte de decodificacion especulativa mediante MTP (multi-token prediction) en vLLM, con `num_speculative_tokens` configurable, y el uso de matrices de importancia (imatrix) calculadas con datos de calibracion especificos de tareas de agente para todas las cuantizaciones salvo Q8_0, lo que mejora la fidelidad de los niveles bajos.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Entrada de imagenes (image-text-to-text) mediante el proyector visual mmproj en F16.
- Uso de herramientas y function calling, con parser dedicado (`qwen3_xml`) en vLLM y soporte `--jinja` en llama.cpp.
- Razonamiento multi-paso y comportamiento agentico (tags "agent", "agentic").
- Modo de razonamiento con etiquetas think, activable mediante `--reasoning-parser qwen3`.
- Compatible con endpoints OpenAI (`endpoints_compatible`).
- Capacidad de ejecucion en CPU pura, GPU NVIDIA/AMD/Intel, Apple Silicon y Ascend.

## Casos de uso

- Agentes de codigo en local: el modelo puede leer repositorios, ejecutar busquedas y proponer parches dentro de un flujo de tool calling, manteniendo el codigo del cliente en la maquina. La version Q4_K_M (17,2 GB) cabe en una RTX 4090 de 24 GB con contexto de 32K.
- Automatizacion de back-office con datos privados: procesamiento de correo, ficheros locales y respuestas de API internas sin enviar nada a la nube, apoyandose en el despliegue via llama.cpp u Ollama.
- Asistente documental multimodal: extraccion de datos de capturas, formularios o diagramas combinando el mmproj con el modelo de texto para responder preguntas sobre el contenido visual.
- Orquestacion de pipelines CI/CD: integracion como servicio OpenAI-compatible (puerto 8000 por defecto) para tareas de revision, generacion de tests o triaje de incidencias con llamadas a herramientas.
- Despliegue en hardware no NVIDIA: al ofrecerse builds para Ascend 910B/910C, Apple M1-M5 y GPU AMD/Intel, sirve para entornos corporativos con infraestructura heterogenea.
- Prototipado en estaciones de trabajo modestas: con IQ2_M (10,8 GB, 13 GB de VRAM estimada a 32K) se puede validar un agente completo en una GPU de 16 GB antes de escalar a un nodo mayor.
- Evaluacion comparativa de cuantizaciones: el script `select_quant.py` y las tablas de coincidencia top-1 permiten medir el impacto de la cuantizacion en tareas agenticas reales (AutomationBench, SWE-bench Pro segun la model card).

## Benchmarks y rendimiento

La model card no publica resultados numericos de benchmarks estandar (MMLU, HumanEval, GSM8K). Si incluye metricas de fidelidad de cuantizacion frente a BF16 (coincidencia top-1) y menciona evaluaciones en AutomationBench y SWE-bench Pro sin cifras concretas:

| Version | Tamano | VRAM estimada 32K / 128K | Coincidencia top-1 con BF16 |
|---|---:|---:|---:|
| Q8_0 | 29,1 GB | 30 / 36 GB | 99,3 % |
| Q6_K | 22,5 GB | 24 / 30 GB | 98,8 % |
| Q5_K_M | 19,8 GB | 21 / 27 GB | 98,4 % |
| Q4_K_M | 17,2 GB | 19 / 25 GB | 97,3 % |
| IQ4_XS | 15,8 GB | 18 / 24 GB | 97,0 % |
| Q3_K_M | 14,0 GB | 16 / 22 GB | 94,5 % |
| IQ3_XXS | 11,9 GB | 14 / 20 GB | 93,0 % |
| IQ2_M | 10,8 GB | 13 / 19 GB | 90,3 % |

No se han publicado resultados de benchmarks de calidad del modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 13 GB (IQ2_M, 32K) y 36 GB (Q8_0, 128K); el proyector visual anade 0,93 GB.
- GPU recomendadas: A100/H100/H200 para BF16 y contextos largos; L40S, A800 o H20 en entornos empresariales; RTX 4090 (24 GB) para Q4_K_M o IQ4_XS con 32K; RTX 30/40/50 de gama media para IQ3_XXS o IQ2_M.
- Cabe en GPU de consumo: si, desde una RTX 3060 de 12 GB (IQ2_M) hasta una RTX 4090 (Q4_K_M/Q5_K_M).
- Apple Silicon: builds para M1-M5; con 36 GB de memoria unificada se pueden usar niveles medios.
- Ascend: builds para Atlas A2/A3 (910B, 910C) mediante vLLM-Ascend.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio, vLLM (FP8/INT8/NVFP4/W4A16/W4AFP8 con MTP especulativo), ExLlamaV3/TabbyAPI (EXL3), vLLM-Ascend.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agentic-27B-V2 | 27,3 B | hasta 262.144 | si (mmproj) | opencsg-model-and-dataset-license | GGUF, FP8, EXL3, Ascend, Apple |
| Qwen3 (familia, referencia por tag) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de 27B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables de modelos comparables en la informacion proporcionada; la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Sesgos: no documentados en la model card; al entrenarse principalmente en chino e ingles, el rendimiento en otras lenguas no esta garantizado.
- Alucinacion: no se publican tasas de alucinacion ni evaluaciones especificas; en tareas agenticas el riesgo se amplifica al encadenar llamadas.
- Cobertura idiomatica limitada a zh y en; el castellano no figura entre los idiomas soportados.
- Licencia propia de OpenCSG: el uso comercial requiere solicitar autorizacion (contacto indicado en la model card); no es una licencia OSI estandar.
- La cuantizacion degrada la fidelidad: IQ2_M baja al 90,3 % de coincidencia top-1, lo que puede ser insuficiente para agentes con muchas llamadas encadenadas.
- El contexto maximo de 262.144 tokens solo es viable con memoria abundante; en configuraciones de consumo el limite practico es 32K.
- No se documentan los datos de entrenamiento, por lo que no se puede auditar la procedencia del dataset.
- La model card advierte de que los resultados en AutomationBench y SWE-bench Pro se mantienen cercanos a BF16 en W4A16, pero no aporta cifras absolutas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/opencsg/Agentic-27B-V2-GGUF
- Modelo base: https://huggingface.co/opencsg/Agentic-27B-V2
- Repositorio de modelos OpenCSG: https://huggingface.co/opencsg
- Licencia: https://huggingface.co/opencsg/Agentic-27B-V2-GGUF/blob/main/OpenCSG%E6%A8%A1%E5%9E%8B%E4%B8%8E%E6%95%B0%E6%8D%AE%E9%9B%86%E8%AE%B8%E5%8F%AF%E5%8D%8F%E8%AE%AE.md
- Coleccion Hugging Face: https://huggingface.co/collections/opencsg/agentic-27b-v2-6b0c4321c9f8ad3219df7b87
- Coleccion ModelScope: https://www.modelscope.cn/collections/opencsg/Agentic-27B-V2
- Coleccion OpenCSG: https://opencsg.com/collections/599
- Contacto comercial: lorraineg@opencsg.com
- Web de OpenCSG: https://opencsg.com/
- GitHub de OpenCSG: https://github.com/OpenCSGs
