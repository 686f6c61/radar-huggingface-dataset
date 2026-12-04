# OpenVINO/Qwen4-35B-A3B-int4-ov

## Resumen

Qwen4-35B-A3B-int4-ov es una conversión al formato OpenVINO IR del modelo multimodal Qwen4-35B-A3B desarrollado por Qwen (Alibaba). Se trata de una cuantización INT4 de los pesos del modelo original, realizada por el equipo de OpenVINO con la herramienta NNCF, pensada para ejecutar inferencia eficiente sobre hardware Intel (CPU, iGPU y NPU) sin necesidad de GPUs dedicadas de gran formato. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que le permite mantener un coste de cómputo por token relativamente bajo pese a su tamaño total.

La relevancia de esta ficha radica en que permite desplegar un modelo multimodal de gran tamaño en entornos de infraestructura Intel, incluyendo portátiles y servidores sin aceleradores NVIDIA. El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas de imagen y texto y genera texto. La conversión incluye compresión INT4 asimétrica para el modelo de lenguaje y el módulo MTP (multi-token prediction), e INT8 simétrico para los embeddings de texto y n-gram y para los módulos de visión.

Es importante señalar que el autor etiqueta explícitamente esta conversión como experimental: no ha sido validada por completo con OpenVINO y requiere versiones de desarrollo (nightly) de Optimum Intel y OpenVINO GenAI. La licencia del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de tipo mixture-of-experts (MoE) con módulo MTP; conversión a OpenVINO IR |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | ~3B (según nombre del modelo base, A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4_ASYM (grupo 128) para lenguaje y MTP; INT8_SYM (grupo -1) para embeddings de texto, n-gram y visión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (compatible con OpenVINO GenAI y OpenVINO Model Server) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE): de los 35.000 millones de parámetros totales, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional de la inferencia manteniendo una capacidad de representación elevada. El pipeline image-text-to-text indica la presencia de un codificador visual que proyecta las imágenes a un espacio compartido con el modelo de lenguaje. La model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO en el modelo original; esos datos deben consultarse en la model card de Qwen/Qwen4-35B-A3B.

La innovación técnica destacable de esta versión es la cuantización realizada con NNCF mediante `nncf.compress_weights`: compresión INT4 asimétrica con tamaño de grupo 128 para el modelo de lenguaje y el módulo MTP, e INT8 simétrica para embeddings y visión. Además, la conversión soporta decodificación especulativa mediante el módulo MTP (multi-token prediction) integrado en OpenVINO GenAI, configurable con `num_assistant_tokens` y `assistant_confidence_threshold`. La model card no especifica detalles sobre atención lineal, decodificación especulativa externa ni otras innovaciones arquitectónicas del modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de imagen y texto y produce respuestas textuales, incluyendo resolución de problemas matemáticos y geométricos a partir de diagramas.
- Comprensión de imágenes: el pipeline image-text-to-text permite describir, analizar y razonar sobre contenido visual.
- Generación de código: la model card incluye ejemplos de generación de funciones Python (por ejemplo, fusionar dos listas enlazadas ordenadas).
- Decodificación especulativa con MTP: soporte nativo en OpenVINO GenAI para acelerar la generación mediante el módulo multi-token prediction.
- Despliegue como servicio compatible con la API de OpenAI: a través de OpenVINO Model Server, con endpoints `/v1` y soporte de streaming.
- Ejecución en CPU, iGPU y NPU de Intel: el pipeline `ov_genai.VLMPipeline` permite seleccionar el dispositivo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Asistencia en resolución de problemas matemáticos con diagramas: el modelo puede recibir una imagen con un problema geométrico y generar la solución paso a paso, como demuestra el ejemplo de la model card con el problema de los círculos inscritos en un cuadrado.
- Análisis de documentación técnica escaneada: integrado en un pipeline de OpenVINO GenAI, permite extraer y razonar sobre figuras, esquemas y texto de manuales técnicos en entornos sin GPU NVIDIA.
- Generación de código en estaciones de trabajo Intel: con OpenVINO GenAI y el módulo MTP para decodificación especulativa, puede asistir en la escritura de funciones y scripts directamente sobre CPU o iGPU.
- Despliegue de un servicio multimodal interno: mediante OpenVINO Model Server con API compatible con OpenAI, se puede exponer el modelo como endpoint REST para aplicaciones internas de análisis de imágenes y texto.
- Prototipado en portátiles con Intel Core Ultra: la cuantización INT4 reduce el peso del repositorio a 40,4 GB, lo que permite ejecución local en equipos con suficiente memoria RAM y NPU/iGPU, útil para demos y pruebas de concepto.
- Procesamiento por lotes de imágenes con preguntas asociadas: el pipeline VLM permite iterar sobre imágenes y prompts en servidores Intel Xeon, aprovechando la compresión INT8 de los módulos de visión.
- Evaluación comparativa de cuantizaciones: investigadores pueden usar esta conversión para medir la degradación de calidad frente al modelo original en FP16/BF16 en tareas de razonamiento visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 40,4 GB en INT4/INT8; se requiere al menos esa cantidad de memoria disponible para cargar los pesos, más overhead para el contexto y las activaciones. En CPU se necesita RAM equivalente; en iGPU/NPU, memoria compartida del sistema.
- GPU recomendadas: no se especifican GPU concretas; el modelo está orientado a hardware Intel (CPU, iGPU, NPU) mediante OpenVINO. No se mencionan requisitos para A100, H100 o RTX 4090.
- GPU de consumo: no disponible en la información proporcionada; la model card no confirma compatibilidad con GPUs de consumo.
- Opciones de despliegue: OpenVINO GenAI (`ov_genai.VLMPipeline`), OpenVINO Model Server (paquete binario para Windows o contenedor Docker `openvino/model_server:weekly`) con API compatible con OpenAI, y los notebooks de OpenVINO.
- Versiones requeridas: OpenVINO nightly 2027.0.0.dev20261202 o superior, openvino-genai y openvino-tokenizers nightly.
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa con MTP puede mejorar la velocidad de generación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenVINO/Qwen4-35B-A3B-int4-ov | 35B totales, ~3B activos | no disponible | Apache 2.0 | OpenVINO IR (INT4/INT8) | Conversión experimental para hardware Intel |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | Apache 2.0 | safetensors (original) | Modelo base sin cuantizar; requiere GPU de gran memoria |
| Otros modelos MoE multimodales de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Modelo experimental: el autor advierte que no ha sido validado por completo con OpenVINO y que depende de versiones de desarrollo (nightly) de Optimum Intel y OpenVINO GenAI; no se recomienda para producción sin validación previa.
- Requiere OpenVINO nightly 2027.0.0.dev20261202 o superior; las versiones estables pueden no ser compatibles.
- La cuantización INT4/INT8 puede introducir degradación de calidad frente al modelo base en FP16/BF16; no se aportan métricas de esa degradación.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de fiabilidad.
- Idiomas soportados no documentados en esta conversión; debe consultarse la model card del modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base enlazada en la model card.
- El tamaño del repositorio (40,4 GB) exige planificación de almacenamiento y memoria; la ejecución en CPU puede tener latencia elevada sin decodificación especulativa.
- Longitud de contexto no documentada; no se puede garantizar el rendimiento en conversaciones de contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/Qwen4-35B-A3B-int4-ov
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Documentación del formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Guía de compresión de pesos de OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- OpenVINO GenAI (repositorio): https://github.com/openvinotoolkit/openvino.genai
- Documentación de inferencia con GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Notebook de Qwen4-35B-A3B con OpenVINO: https://github.com/openvinotoolkit/openvino_notebooks/tree/latest/notebooks/qwen4
- OpenVINO Model Server: https://github.com/openvinotoolkit/model_server
- Documentación de despliegue baremetal de OVMS: https://docs.openvino.ai/ovms_baremetal
- NNCF (herramienta de cuantización): https://github.com/openvinotoolkit/nncf
