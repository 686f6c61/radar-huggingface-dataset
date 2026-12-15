# OpenVINO/Phi-3.5-mini-instruct-int4-gq-ov

## Resumen

Phi-3.5-mini-instruct-int4-gq-ov es la version cuantizada a INT4 del modelo Phi-3.5-mini-instruct de Microsoft, convertida al formato OpenVINO IR (Intermediate Representation) y comprimida con NNCF para su despliegue en las NPU integradas de los procesadores Intel Core Ultra y Core Series 3. El modelo base es un transformer decoder-only de 3.800 millones de parametros con una ventana de contexto de 128.000 tokens, disenado para tareas de razonamiento, generacion de codigo y conversacion multilingue. Esta variante concreta no modifica la arquitectura: aplica compresion de pesos simetrica en grupos de 128 elementos (INT4_SYM, ratio 1.0) para reducir el peso del repositorio a 4,1 GB y permitir inferencia local en silicio de bajo consumo.

La relevancia de esta ficha radica en que representa un caso de despliegue edge/NPU: un modelo de 3,8 B en INT4 ejecutandose sobre la NPU de un portatil con Intel Core Ultra, sin GPU dedicada. Es una alternativa practica para aplicaciones de IA en local con requisitos de privacidad o latencia baja, aunque con las limitaciones propias de la cuantizacion INT4 y de un runtime especifico (OpenVINO 2026.5.1 o superior). El modelo se distribuye bajo licencia MIT, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-3.5-mini-instruct) |
| Parametros totales | 3,8 B (modelo base; no se indica recuento tras cuantizacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (segun modelo base) |
| Tipos de cuantizacion | INT4_SYM, group-wise, group_size=128, ratio=1.0 (NNCF) |
| Idiomas soportados | No disponible en la ficha de OpenVINO (el modelo base declara soporte multilingue) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (comprimido con NNCF); no safetensors ni GGUF |
| Runtime minimo | OpenVINO 2026.5.1 |
| Plataformas NPU | Intel Core Ultra Series 1, Core Ultra 200V, Core Ultra Series 3, Core Series 3 |
| Driver NPU (Windows) | Intel NPU Driver 32.0.100.4023 (minimo) |
| Tamano del repositorio | 4,1 GB |
| Descargas / likes | 96 / 1 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Phi-3.5-mini-instruct: un transformer decoder-only de 3,8 B de parametros con atencion de contexto largo (128.000 tokens) y tokenizador multilingue. Microsoft entreno la familia Phi-3.5 con una mezcla de datos sinteticos y filtrados de alta calidad, con fases de ajuste supervisado y optimizacion de preferencias; la model card de esta variante no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset, por lo que esos datos deben consultarse en la ficha del modelo base.

La innovacion tecnica de esta version es exclusivamente de despliegue: la conversion a OpenVINO IR y la compresion de pesos con NNCF en modo INT4_SYM con group_size=128. La cuantizacion por grupos reduce el error de reconstruccion respecto a una cuantizacion por canal, manteniendo el peso del modelo en torno a 4 GB. No se aplica cuantizacion de activaciones (solo pesos), lo que preserva mejor la precision numerica pero limita el ahorro de memoria en tiempo de ejecucion. El modelo esta etiquetado con `custom_code`, lo que implica que la carga requiere el runtime de OpenVINO y no es compatible directamente con transformers, vLLM o llama.cpp.

## Capacidades

- Generacion de texto y conversacion multi-turno en el modelo base.
- Razonamiento de varios pasos y resolucion de problemas matematicos (capacidad heredada de Phi-3.5-mini).
- Generacion y explicacion de codigo en varios lenguajes.
- Soporte multilingue segun el modelo base (la ficha de OpenVINO no enumera idiomas).
- Contexto largo de hasta 128.000 tokens en el modelo original; el rendimiento real en NPU con INT4 puede degradarse en contextos muy largos.
- Inferencia en NPU integrada de Intel sin GPU dedicada, con el runtime OpenVINO GenAI.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en esta variante.
- No se documenta modo de razonamiento explicito ni etiquetas think en la model card.

## Casos de uso

- Asistentes locales en portatiles con Intel Core Ultra: el modelo se ejecuta en la NPU via `ov_genai.LLMPipeline(model_path, "NPU")`, permitiendo un chatbot privado sin conexion a la nube y sin GPU dedicada, con un peso en disco de 4,1 GB.
- Procesamiento de documentos largos en el dispositivo: gracias a la ventana de 128.000 tokens del modelo base, se pueden resumir contratos, informes o expedientes completos en local, siempre que la NPU y el runtime soporten la longitud efectiva.
- Generacion de codigo en entornos corporativos con restricciones de privacidad: el modelo puede asistir en autocompletado y explicacion de fragmentos de codigo sin enviar el codigo fuente a servicios externos.
- Clasificacion y extraccion de informacion en pipelines de escritorio: integrado en aplicaciones Windows mediante OpenVINO GenAI, el modelo puede etiquetar tickets, correos o formularios en lotes pequenos con latencia baja.
- Prototipado de IA generativa en equipos de desarrollo sin GPU: permite validar prompts y flujos conversacionales en un portatil antes de escalar a un servidor con modelos mayores.
- Educacion y demos offline: al ser MIT y ejecutarse en NPU, es adecuado para talleres y aulas donde no hay acceso a internet ni a hardware de aceleracion dedicado.
- Filtrado y moderacion de contenido en el borde: el modelo puede preclasificar texto generado por usuarios en el propio dispositivo antes de enviarlo a un backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta variante no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de latencia o throughput en NPU. Cualquier cifra de rendimiento debe consultarse en la ficha de microsoft/Phi-3.5-mini-instruct, teniendo en cuenta que la cuantizacion INT4 puede introducir una degradacion adicional no cuantificada en esta ficha.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 4,1 GB en disco; en ejecucion en NPU la memoria de trabajo depende del runtime y de la longitud de contexto, no se proporciona cifra oficial.
- GPU recomendadas: no aplica; el modelo esta optimizado para NPU integrada de Intel. Puede ejecutarse en CPU con OpenVINO, pero no se documenta rendimiento.
- Plataformas NPU soportadas: Intel Core Ultra Series 1, Core Ultra 200V, Core Ultra Series 3 y Core Series 3.
- Cabe en consumer hardware: si, en portatiles y mini-PC con las NPU Intel listadas; no requiere GPU dedicada.
- Opciones de despliegue: OpenVINO GenAI (`openvino-genai`), con `LLMPipeline` sobre el dispositivo `"NPU"`; no es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Requisitos de software: OpenVINO 2026.5.1 o superior; en Windows, Intel NPU Driver 32.0.100.4023 o superior.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| OpenVINO/Phi-3.5-mini-instruct-int4-gq-ov | 3,8 B (INT4) | 128.000 | OpenVINO IR | MIT | NPU Intel / OpenVINO GenAI |
| microsoft/Phi-3.5-mini-instruct | 3,8 B (BF16/FP16) | 128.000 | safetensors | MIT | GPU/CPU con transformers, vLLM |
| Phi-3.5-mini en GGUF (comunidad) | 3,8 B (Q4_K_M) | 128.000 | GGUF | MIT | llama.cpp, Ollama, CPU/GPU |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | safetensors | Apache 2.0 | transformers, vLLM, llama.cpp |

La ventaja diferencial de esta variante es el soporte nativo de NPU Intel con un runtime especifico; su desventaja es la dependencia de OpenVINO 2026.5.1 y la ausencia de compatibilidad con el ecosistema GGUF/llama.cpp. Frente al modelo base en BF16, ofrece menor huella de memoria a costa de una precision potencialmente menor no cuantificada en la ficha.

## Limitaciones y advertencias

- La cuantizacion INT4_SYM con group_size=128 puede degradar la calidad en tareas de razonamiento y matematicas respecto al modelo base en BF16; no se publican metricas de esa degradacion.
- Solo se cuantizan pesos, no activaciones, por lo que el ahorro de memoria en inferencia es menor que en esquemas W4A4.
- Dependencia fuerte del runtime: requiere OpenVINO 2026.5.1 o superior y, en Windows, un driver NPU concreto; no funciona con transformers, vLLM, llama.cpp ni Ollama.
- El rendimiento puede variar segun la configuracion de plataforma y driver, tal como advierte la propia model card.
- La ficha de OpenVINO no enumera idiomas soportados; debe verificarse en el modelo base antes de asumir cobertura multilingue.
- No se documentan capacidades de tool calling, agentes ni vision en esta variante.
- Riesgo de alucinacion inherente a modelos de 3,8 B; no se han publicado evaluaciones especificas para esta version cuantizada.
- Licencia MIT: permite uso comercial, pero se recomienda revisar la ficha del modelo base para condiciones y avisos adicionales.
- El modelo esta etiquetado con `custom_code`, lo que implica codigo de carga no estandar y posibles riesgos de seguridad si se ejecuta sin revision.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/Phi-3.5-mini-instruct-int4-gq-ov
- Modelo base: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- OpenVINO IR: https://docs.openvino.ai/2024/documentation/openvino-ir-format.html
- NNCF: https://github.com/openvinotoolkit/nncf
- Guia de compresion de pesos OpenVINO: https://docs.openvino.ai/2024/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia GenAI en NPU: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Ejemplos OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai?tab=readme-ov-file#openvino-genai-samples
- Licencia MIT: https://choosealicense.com/licenses/mit/
- Principios de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
