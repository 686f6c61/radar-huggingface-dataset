# OpenVINO/Qwen2.5-Coder-0.5B-Instruct-int4-gq-ov

## Resumen

Qwen2.5-Coder-0.5B-Instruct-int4-gq-ov es una conversión a formato OpenVINO IR del modelo Qwen2.5-Coder-0.5B-Instruct de Qwen, con los pesos comprimidos a INT4 mediante NNCF. El objetivo de esta versión es ejecutar un modelo de generación de código y chat en las NPU integradas de los procesadores Intel Core Ultra (series 200V, Series 3 y Core Series 3), sin necesidad de GPU dedicada.

El modelo base es un transformer decoder-only de 0,5 mil millones de parámetros, especializado en código y conversación, con licencia Apache 2.0. Al estar cuantizado en INT4 con compresión simétrica por grupos (group_size=128), el repositorio ocupa aproximadamente 0,3 GB, lo que lo hace apto para inferencia local en portátiles y equipos de sobremesa con NPU Intel.

Su relevancia radica en que demuestra el despliegue de LLMs de código en hardware de consumo con aceleración NPU mediante OpenVINO GenAI, un caso de uso creciente para asistentes de programación offline y aplicaciones de privacidad local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parámetros totales | 0,5B (modelo base Qwen2.5-Coder-0.5B-Instruct) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | INT4_SYM, group_size=128, ratio=1.0 (NNCF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (comprimido INT4) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-Coder-0.5B-Instruct emplea una arquitectura transformer decoder-only con atención causal estándar, propia de la familia Qwen2. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La innovación técnica de esta versión concreta es la cuantización de pesos a INT4 simétrico con compresión por grupos de 128 mediante `nncf.compress_weights`, seguida de la conversión a OpenVINO IR. Esta compresión reduce el tamaño del repositorio a unos 0,3 GB y permite la inferencia en NPU Intel con OpenVINO 2026.5.1 como versión mínima de runtime.

## Capacidades

- Generación de texto y código en inglés (el modelo base está especializado en tareas de programación).
- Modo conversacional (variante Instruct), adecuado para chat multi-turno.
- Generación de código en múltiples lenguajes de programación (capacidad heredada del modelo base Qwen2.5-Coder).
- Razonamiento básico y resolución de problemas de programación de complejidad baja-media, limitado por el tamaño de 0,5B.
- Ejecución en NPU Intel Core Ultra mediante OpenVINO GenAI.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Autocompletado de código en IDE local: el modelo puede integrarse en editores como extensión de autocompletado offline, aprovechando la NPU para no consumir GPU ni CPU de forma intensiva.
- Asistente de programación en portátiles con Intel Core Ultra: al ejecutarse en NPU, permite mantener un asistente de código activo con bajo consumo energético y sin conexión a la nube.
- Generación de fragmentos de código en aplicaciones de escritorio: útil para herramientas que necesitan sugerir funciones, snippets o explicaciones de código en inglés dentro de una app nativa.
- Chat técnico de soporte para desarrolladores: la variante Instruct permite mantener conversaciones sobre APIs, errores y patrones de programación en inglés.
- Prototipado rápido de pipelines de generación de código en entornos con recursos limitados: el tamaño de 0,3 GB facilita la distribución y el despliegue en equipos sin GPU.
- Evaluación de despliegues OpenVINO GenAI en NPU: este modelo sirve como referencia para validar la cadena de herramientas OpenVINO 2026.5.1 + NNCF + GenAI en hardware Intel Core Ultra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo está pensado para NPU integrada. El repositorio ocupa 0,3 GB en disco, y la memoria necesaria en inferencia es del orden de unos cientos de MB a 1 GB según el runtime y la longitud de contexto.
- GPU recomendadas: no es el objetivo de esta versión; está optimizada para NPU Intel.
- NPU compatibles: Intel Core Ultra 200V, Intel Core Ultra Series 3 e Intel Core Series 3.
- Cabe en hardware de consumo: sí, en equipos con NPU Intel Core Ultra; no requiere GPU dedicada.
- Opciones de despliegue: OpenVINO GenAI (`openvino-genai`), con `LLMPipeline` sobre dispositivo `NPU`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta versión.
- Requisitos de software: OpenVINO 2026.5.1 (mínimo), Intel NPU Driver 32.0.100.4023 (mínimo en Windows).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-0.5B-Instruct-int4-gq-ov | 0,5B | No disponible | OpenVINO IR INT4 | Apache 2.0 | Hugging Face (OpenVINO) |
| Qwen2.5-Coder-0.5B-Instruct (original) | 0,5B | No disponible | Safetensors (BF16/FP16) | Apache 2.0 | Hugging Face (Qwen) |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | No disponible | Safetensors | Apache 2.0 | Hugging Face (Qwen) |

La diferencia principal frente al original es el formato y la cuantización: la versión OpenVINO permite ejecución en NPU Intel, mientras que el modelo original está orientado a GPU o CPU con frameworks estándar. Frente a la variante de 1,5B, esta versión sacrifica capacidad por tamaño y compatibilidad con hardware integrado.

## Limitaciones y advertencias

- El modelo base tiene solo 0,5B de parámetros, por lo que su capacidad de razonamiento complejo, generación de código extenso y precisión factual es limitada en comparación con modelos más grandes.
- Riesgo de alucinación en código y explicaciones técnicas, especialmente en tareas que requieren conocimiento de APIs poco comunes.
- El idioma declarado es únicamente inglés; el rendimiento en castellano no está garantizado.
- La cuantización INT4 puede degradar la calidad respecto al modelo original en BF16/FP16; no se han publicado métricas comparativas en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base y las condiciones de OpenVINO/NNCF.
- El despliegue está restringido a OpenVINO 2026.5.1 o superior y a NPU Intel compatibles; no es portable a otros runtimes sin reconversión.
- El comportamiento puede variar según la configuración de runtime, plataforma y driver, según advierte el propio autor.
- No se documentan capacidades de tool calling, agentes ni multilingüismo, lo que limita su uso en pipelines avanzados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/Qwen2.5-Coder-0.5B-Instruct-int4-gq-ov
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct/blob/main/LICENSE
- Documentación OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- NNCF: https://github.com/openvinotoolkit/nncf
- Guía de compresión de pesos OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia en NPU con GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentación OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- OpenVINO Notebooks (LLM): https://openvinotoolkit.github.io/openvino_notebooks/?search=LLM
- OpenVINO Notebooks (RAG): https://openvinotoolkit.github.io/openvino_notebooks/?search=RAG+system&tasks=Text+Generation
