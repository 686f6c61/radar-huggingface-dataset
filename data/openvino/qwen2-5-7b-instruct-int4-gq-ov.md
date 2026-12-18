# OpenVINO/Qwen2.5-7B-Instruct-int4-gq-ov

## Resumen

`OpenVINO/Qwen2.5-7B-Instruct-int4-gq-ov` es la version cuantizada a INT4 del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, convertida al formato OpenVINO IR (Intermediate Representation) y optimizada por Intel para inferencia en NPU. El modelo base es un transformer decoder-only de 7.600 millones de parametros con capacidad de generacion de texto, razonamiento, codigo y soporte multilingue en 13 idiomas, incluyendo castellano.

La relevancia de esta variante radica en su compresion de pesos mediante NNCF (`nncf.compress_weights`) con cuantizacion simetrica INT4 por grupos de 128 elementos (`INT4_SYM`, ratio 1.0), lo que reduce el peso del repositorio a 4,5 GB y permite ejecutar un modelo de 7B en NPUs integradas de Intel Core Ultra 200V y Core Ultra Series 3, hardware sin GPU dedicada. Esto habilita inferencia local en portatiles y equipos de sobremesa con bajo consumo energetico, un escenario historicamente reservado a modelos mucho mas pequenos.

El modelo se distribuye bajo licencia Apache 2.0, mantiene la biblioteca `openvino` como runtime y requiere OpenVINO 2026.5.1 como version base, junto con el driver NPU de Intel 32.0.100.4023 en Windows.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 7.600 millones (modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | INT4 simetrico por grupos (`INT4_SYM`, group_size=128, ratio=1.0) |
| Idiomas soportados | Chino, ingles, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes, arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (Intermediate Representation) con pesos comprimidos a INT4 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only con atencion causal estandar, desarrollado por Alibaba Qwen. La model card de esta variante no detalla la composicion del dataset de entrenamiento ni si hubo fases de RLHF o DPO en el modelo original; esa informacion corresponde a la model card de `Qwen/Qwen2.5-7B-Instruct`, que no se incluye en la informacion proporcionada.

La innovacion tecnica de esta ficha concreta es el proceso de compresion: los pesos se cuantizan a INT4 simetrico con tamano de grupo 128 mediante `nncf.compress_weights` de NNCF (Neural Network Compression Framework de OpenVINO). La cuantizacion por grupos preserva mejor la precision que la cuantizacion por tensor completa, al mantener una escala independiente cada 128 pesos. El resultado es un grafo OpenVINO IR que puede ejecutarse en NPU, GPU o CPU mediante OpenVINO Runtime y la libreria OpenVINO GenAI.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat instructiva.
- Razonamiento, matematicas y generacion de codigo (capacidades heredadas de Qwen2.5-7B-Instruct).
- Soporte multilingue en 13 idiomas, con castellano incluido.
- Ejecucion en NPU de Intel Core Ultra 200V y Core Ultra Series 3 mediante OpenVINO GenAI.
- Compatible con pipelines de generacion de texto RAG (documentado en OpenVINO Notebooks).
- No se documenta soporte explicito de tool calling, function calling, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatiles con Intel Core Ultra 200V: el modelo se ejecuta en la NPU integrada sin GPU dedicada, permitiendo chatbots privados con datos que no salen del dispositivo.
- Generacion de texto aumentada por recuperacion (RAG) en entornos de escritorio: la documentacion de OpenVINO Notebooks incluye ejemplos de RAG con este tipo de modelos, adecuados para buscar y resumir documentacion interna en local.
- Procesamiento de documentos multilingues en espanol, ingles, frances, aleman, etc.: el soporte de 13 idiomas permite traducir, resumir y clasificar contenido sin depender de servicios en la nube.
- Prototipado de aplicaciones de IA en el borde (edge) con bajo consumo: al ejecutarse en NPU, el modelo es adecuado para demos y pruebas de concepto en equipos con restricciones termicas y de bateria.
- Generacion asistida de codigo en IDE local: las capacidades de codigo de Qwen2.5-7B-Instruct permiten autocompletado y explicacion de fragmentos en un entorno de desarrollo sin conexion.
- Educacion y experimentacion con cuantizacion INT4: el modelo sirve como referencia para evaluar el impacto de la compresion `INT4_SYM` group_size=128 frente al modelo original en tareas de generacion.
- Automatizacion de resumenes y extraccion de informacion en flujos de trabajo de oficina: integrable via OpenVINO GenAI en scripts de Python para procesar correos, actas o informes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 4,5 GB en disco con pesos INT4; la memoria necesaria en ejecucion es del orden de 4-6 GB, dependiendo de la longitud de contexto y del runtime.
- GPU recomendadas: no se documentan GPU dedicadas; el modelo esta optimizado para NPU de Intel Core Ultra 200V y Core Ultra Series 3.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada. El formato OpenVINO IR puede ejecutarse en CPU y GPU Intel via OpenVINO Runtime, pero no se detallan modelos concretos.
- Opciones de despliegue: OpenVINO GenAI (`ov_genai.LLMPipeline`) con dispositivo `"NPU"`; tambien ejecutable en CPU/GPU mediante OpenVINO Runtime. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Requisitos de software: OpenVINO 2026.5.1 (base), driver NPU de Intel 32.0.100.4023 en Windows.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| OpenVINO/Qwen2.5-7B-Instruct-int4-gq-ov | 7,6B (INT4) | No disponible | OpenVINO IR | Apache 2.0 | NPU Intel Core Ultra 200V / Series 3 |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | No disponible en la informacion | Safetensors (BF16/FP16) | Apache 2.0 | GPU/CPU genericos |
| Otras variantes OpenVINO de Qwen2.5 | No disponible | No disponible | OpenVINO IR | Apache 2.0 | NPU/GPU/CPU Intel |

La comparativa se limita al modelo base y a la familia OpenVINO; no se dispone de datos de benchmarks ni de otras variantes cuantizadas en la informacion proporcionada para establecer diferencias de rendimiento.

## Limitaciones y advertencias

- La cuantizacion INT4 introduce perdida de precision frente al modelo original en BF16/FP16; el impacto exacto no esta cuantificado en la informacion disponible.
- El modelo esta optimizado para NPU de Intel Core Ultra 200V y Series 3; en otras plataformas el rendimiento puede degradarse o no estar soportado.
- Requiere OpenVINO 2026.5.1 y, en Windows, el driver NPU 32.0.100.4023 como minimo; versiones anteriores pueden fallar.
- El funcionamiento puede variar segun la configuracion de runtime, plataforma y driver, segun advierte la propia model card.
- Riesgo de alucinacion y sesgos: no se detallan en la informacion proporcionada; se remite a la model card de Qwen2.5-7B-Instruct.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero se recomienda revisar los terminos del modelo base.
- No se documenta soporte de tool calling, agentes, vision ni audio en esta variante.
- El numero de descargas y likes es 0 en el momento de la consulta, lo que indica un modelo reciente o poco difundido; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/Qwen2.5-7B-Instruct-int4-gq-ov
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Documentacion OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- NNCF (compresion de pesos): https://github.com/openvinotoolkit/nncf
- Guia de optimizacion de modelos OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia en NPU con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentacion OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- OpenVINO Notebooks (LLM): https://openvinotoolkit.github.io/openvino_notebooks/?search=LLM
- OpenVINO Notebooks (RAG): https://openvinotoolkit.github.io/openvino_notebooks/?search=RAG+system&tasks=Text+Generation
