# OpenVINO/Mistral-7B-Instruct-v0.3-int4-cw-ov

## Resumen

Mistral-7B-Instruct-v0.3-int4-cw-ov es una version cuantizada del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, convertida al formato OpenVINO IR (Intermediate Representation) y publicada por el equipo OpenVINO. Se trata de un transformer decoder-only de 7.000 millones de parametros, comprimido a INT4 simetrico con cuantizacion channel-wise (`INT4_SYM_CW`, ratio 1.0) mediante `nncf.compress_weights`.

El objetivo de esta distribucion es habilitar la inferencia del modelo en las NPU integradas de los procesadores Intel Core Ultra 200V y Intel Core Ultra Series 3, con OpenVINO 2026.5.1 como version minima de runtime. Resuelve el problema de ejecutar un LLM de 7B en hardware de consumo sin GPU dedicada, reduciendo el peso de los pesos a 4 bits y aprovechando la aceleracion NPU del SoC.

Es relevante para desarrolladores que quieran desplegar un modelo instructivo de calidad razonable en portatiles y equipos de sobremesa con NPU Intel, con licencia Apache 2.0 y sin depender de una GPU NVIDIA o AMD. El repositorio ocupa 11,3 GB, lo que incluye los pesos cuantizados y los ficheros auxiliares del formato OpenVINO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basado en Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | INT4 simetrico channel-wise (`INT4_SYM_CW`, ratio 1.0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (Intermediate Representation) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-Instruct-v0.3: un transformer decoder-only con atencion por ventana deslizante (sliding window attention) y 7.000 millones de parametros. Esta version concreta no ha sido reentrenada: es una conversion del checkpoint original de Mistral AI al formato OpenVINO IR, seguida de una compresion de pesos a 4 bits con `nncf.compress_weights` en modo `INT4_SYM_CW` con ratio 1.0.

La cuantizacion channel-wise aplica una escala por canal en lugar de por tensor, lo que reduce el error de cuantizacion respecto a esquemas per-tensor y permite mantener calidad aceptable con pesos de 4 bits. El modelo esta optimizado para ejecutarse en la NPU de Intel Core Ultra 200V y Core Ultra Series 3 mediante OpenVINO GenAI, con OpenVINO 2026.5.1 como baseline y el driver NPU 32.0.100.4023 en Windows como requisito minimo. No se dispone de informacion sobre datos de entrenamiento, tokens vistos, composicion del dataset ni procesos de RLHF o DPO en la informacion proporcionada; esos detalles corresponden al modelo base y no se reproducen en esta ficha.

## Capacidades

- Generacion de texto en modo instructivo, heredada de Mistral-7B-Instruct-v0.3.
- Razonamiento y respuesta a instrucciones conversacionales multi-turno.
- Generacion de codigo y tareas de programacion basicas, segun las capacidades del modelo base.
- Capacidades matematicas y de resolucion de problemas de complejidad media, segun el modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta version cuantizada (el modelo base v0.3 introduce soporte de tool calling, pero la model card de esta conversion no lo detalla).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo es exclusivamente de texto.
- Ejecucion en NPU Intel mediante OpenVINO GenAI, con API `LLMPipeline` y dispositivo `NPU`.

## Casos de uso

- Asistente conversacional local en portatiles con NPU Intel: el modelo permite ejecutar un LLM instructivo de 7B en equipos Core Ultra 200V o Series 3 sin GPU dedicada, usando `ov_genai.LLMPipeline(model_path, "NPU")` para generar respuestas en local con baja latencia y sin conexion a la nube.
- Generacion de codigo asistida en IDE sobre hardware de consumo: al estar cuantizado a INT4, el modelo cabe en la memoria del sistema y puede integrarse en extensiones de editor que ejecutan inferencia en la NPU, ofreciendo autocompletado y explicacion de codigo sin depender de servicios externos.
- Procesamiento de documentos y resumen en aplicaciones de escritorio: el modelo puede resumir correos, articulos o informes dentro de una aplicacion nativa Windows que use OpenVINO GenAI, manteniendo los datos en el dispositivo por privacidad.
- Chatbots de atencion al cliente en entornos edge: despliegue en equipos con NPU Intel para gestionar conversaciones multi-turno con contexto heredado del modelo base, reduciendo costes de infraestructura y latencia de red.
- Prototipado de agentes y pipelines de razonamiento en investigacion: util para validar flujos de tool calling y razonamiento multi-paso en local antes de escalar a modelos mayores o a infraestructura cloud.
- Educacion y demos de IA en el aula: al ejecutarse en NPU integrada y con licencia Apache 2.0, es adecuado para talleres y demostraciones de inferencia local de LLM en equipos de estudiantes sin GPU.
- Generacion de texto en aplicaciones industriales o de campo: escenarios con conectividad limitada donde se requiere un modelo instructivo local, como asistentes de mantenimiento o documentacion tecnica offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo esta disenado para ejecutarse en NPU, no en GPU, y el repositorio ocupa 11,3 GB en disco.
- GPU recomendadas: no aplica; el modelo esta optimizado para NPU Intel, no para GPU NVIDIA o AMD.
- NPU compatibles: Intel Core Ultra 200V e Intel Core Ultra Series 3.
- Requisitos de software: OpenVINO 2026.5.1 como baseline; en Windows, Intel NPU Driver 32.0.100.4023 como minimo.
- Opciones de despliegue: OpenVINO GenAI (`ov_genai.LLMPipeline` con dispositivo `NPU`), con paquetes `openvino-genai` y `huggingface_hub`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma objetivo |
|---|---|---|---|---|---|
| OpenVINO/Mistral-7B-Instruct-v0.3-int4-cw-ov | 7B | no disponible | INT4_SYM_CW | Apache 2.0 | NPU Intel (Core Ultra 200V, Series 3) |
| mistralai/Mistral-7B-Instruct-v0.3 | 7B | no disponible | FP16/BF16 (original) | Apache 2.0 | GPU/CPU generica |
| Otras conversiones OpenVINO de Mistral-7B | 7B | no disponible | INT4/INT8 segun variante | Apache 2.0 | CPU/GPU/NPU Intel |

La diferencia principal frente al modelo original es el formato y la cuantizacion: esta version sacrifica precision numerica (INT4) a cambio de ejecucion en NPU con menor huella de memoria. Frente a otras conversiones OpenVINO, se distingue por estar especificamente optimizada para NPU de Core Ultra 200V y Series 3 con `INT4_SYM_CW`.

## Limitaciones y advertencias

- La cuantizacion INT4 puede degradar la calidad de generacion respecto al modelo base en FP16/BF16, especialmente en tareas de razonamiento complejo y matematicas.
- Riesgo de alucinacion inherente a los LLM de 7B; la model card remite a las limitaciones del modelo base de Mistral AI.
- El modelo esta restringido a plataformas Intel con NPU compatible y requiere OpenVINO 2026.5.1 o superior; no es portable a GPU NVIDIA/AMD sin reconversion.
- En Windows se requiere el driver NPU 32.0.100.4023 o superior; el comportamiento puede variar segun runtime, plataforma y configuracion del driver.
- No se detallan los idiomas soportados en esta conversion; se heredan del modelo base, pero no estan verificados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar la model card del modelo base para condiciones adicionales.
- El soporte de tool calling y function calling no esta confirmado en esta version cuantizada; debe validarse antes de usarlo en produccion.
- El repositorio ocupa 11,3 GB, lo que puede ser relevante en equipos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/Mistral-7B-Instruct-v0.3-int4-cw-ov
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Documentacion del formato OpenVINO IR: https://docs.openvino.ai/2024/documentation/openvino-ir-format.html
- Guia de compresion de pesos OpenVINO: https://docs.openvino.ai/2025/openvino-workflow/model-optimization-guide/weight-compression.html
- Instrucciones de inferencia en NPU con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- Repositorio OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentacion de OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai/blob/master/src/README.md
- Ejemplos de OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai?tab=readme-ov-file#openvino-genai-samples
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
- Principios de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
