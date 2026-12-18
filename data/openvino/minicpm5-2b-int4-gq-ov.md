# OpenVINO/MiniCPM5-2B-int4-gq-ov

## Resumen

MiniCPM5-2B-int4-gq-ov es la conversion a formato OpenVINO IR del modelo MiniCPM5-2B de OpenBMB, con los pesos comprimidos a INT4 simetrico mediante NNCF (compresion group-wise con group_size 128). El modelo original es un LLM de 2.000 millones de parametros orientado a generacion de texto conversacional en ingles y chino, publicado bajo licencia Apache 2.0. Esta variante esta especificamente optimizada para ejecucion en la NPU integrada de los procesadores Intel Core Ultra 200V, Core Ultra Series 3 y Core Series 3.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 2B en hardware cliente Intel sin GPU dedicada, con un repositorio de solo 1,6 GB gracias a la compresion INT4. Es una opcion practica para despliegues en portatiles y equipos de escritorio con NPU, donde el consumo energetico y la ausencia de VRAM dedicada son factores limitantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only, segun modelo base; detalles no disponibles) |
| Parametros totales | 2B (segun nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 simetrico (INT4_SYM), group-wise, group_size=128, ratio=1.0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (comprimido con NNCF) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base MiniCPM5-2B (tipo de atencion, capas, dimensiones ocultas ni datos de entrenamiento). Lo que si se documenta es el proceso de conversion y compresion: los pesos del modelo original se transformaron a OpenVINO IR y se comprimieron con `nncf.compress_weights` en modo INT4_SYM con ratio 1.0 y group_size 128, lo que reduce el tamano del repositorio a 1,6 GB. Esta compresion group-wise preserva mejor la precision que una cuantizacion por tensor completa, a costa de un mayor overhead de metadatos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Pipeline de text-generation con soporte de chat multi-turno mediante `ChatHistory` en OpenVINO GenAI.
- Ejecucion en NPU integrada de Intel Core Ultra 200V, Core Ultra Series 3 y Core Series 3.
- Inferencia via OpenVINO GenAI (`LLMPipeline`) con dispositivo configurable (`NPU`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional local en portatiles con NPU Intel: el modelo puede gestionar conversaciones multi-turno mediante `ChatHistory` en OpenVINO GenAI, ejecutandose en la NPU sin consumir GPU dedicada ni VRAM del sistema.
- Generacion de texto en aplicaciones de escritorio con requisitos de privacidad: al ejecutarse localmente en el equipo del usuario, los datos no salen del dispositivo, lo que es adecuado para procesamiento de texto sensible en entornos Windows con NPU Intel.
- Sistemas RAG en cliente: la documentacion de OpenVINO Notebooks incluye ejemplos de generacion de texto con RAG, por lo que el modelo puede integrarse como generador en pipelines de recuperacion aumentada ejecutados localmente.
- Prototipado de aplicaciones de IA en hardware Intel: desarrolladores que quieran validar flujos de inferencia en NPU pueden usar este modelo como referencia con el runtime OpenVINO 2026.5.1.
- Procesamiento de texto bilingue ingles-chino en entornos ofimaticos: resumenes, reescritura o clasificacion de documentos en ambos idiomas en equipos con NPU Intel.
- Inferencia de bajo consumo energetico en dispositivos edge con Core Ultra: al delegar el computo en la NPU, se reduce el consumo frente a ejecutar en CPU o GPU, util en equipos alimentados por bateria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en sentido estricto; el modelo esta pensado para ejecutarse en NPU integrada. El repositorio ocupa 1,6 GB en disco.
- Hardware objetivo: NPU de Intel Core Ultra 200V, Intel Core Ultra Series 3 e Intel Core Series 3.
- GPU dedicada: no requerida ni documentada para esta variante.
- Runtime: OpenVINO 2026.5.1 como requisito minimo.
- Driver: Intel NPU Driver 32.0.100.4023 (minimo) en Windows.
- Despliegue: OpenVINO GenAI (`openvino-genai`), con `LLMPipeline` y dispositivo `NPU`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OpenVINO/MiniCPM5-2B-int4-gq-ov | 2B | no disponible | OpenVINO IR INT4 | Apache 2.0 | Optimizado para NPU Intel |
| openbmb/MiniCPM5-2B | 2B | no disponible | no disponible | Apache 2.0 | Modelo base original, sin cuantizar |
| Alternativas de 2B en formato GGUF | 2B aprox. | no disponible | GGUF | variable | No disponibles en la informacion proporcionada |

La unica comparacion directa documentada es con el modelo base `openbmb/MiniCPM5-2B`, del que esta variante es una version cuantizada a INT4 y convertida a OpenVINO IR. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT4 puede degradar la calidad de generacion respecto al modelo base en tareas sensibles a precision; no se publican metricas de la perdida de calidad.
- El comportamiento puede variar segun la configuracion de runtime, plataforma y driver, tal como advierte la model card.
- Soporte linguistico limitado a ingles y chino; no se documenta castellano.
- No se documentan capacidades de tool calling, agentes ni vision, lo que limita su uso en flujos agenticos.
- La model card remite a la del modelo original para limitaciones detalladas, que no estan incluidas en la informacion disponible.
- Requiere OpenVINO 2026.5.1 y driver NPU especifico; versiones anteriores pueden no funcionar.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/MiniCPM5-2B-int4-gq-ov
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- OpenVINO IR format: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- NNCF: https://github.com/openvinotoolkit/nncf
- Guia de optimizacion OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia en NPU con GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentacion GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- OpenVINO Notebooks (LLM): https://openvinotoolkit.github.io/openvino_notebooks/?search=LLM
- OpenVINO Notebooks (RAG): https://openvinotoolkit.github.io/openvino_notebooks/?search=RAG+system&tasks=Text+Generation
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
