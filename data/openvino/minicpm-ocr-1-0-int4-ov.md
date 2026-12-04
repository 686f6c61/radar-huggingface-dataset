# OpenVINO/MiniCPM-OCR-1.0-int4-ov

## Resumen

MiniCPM-OCR-1.0-int4-ov es la conversión al formato OpenVINO IR, con compresión de pesos a INT4, del modelo MiniCPM-OCR-1.0 desarrollado por OpenBMB. Se trata de un modelo multimodal de tipo image-text-to-text especializado en reconocimiento óptico de caracteres (OCR) y comprensión de documentos, publicado por el equipo de OpenVINO de Intel. El modelo original se distribuye bajo licencia Apache 2.0 y está pensado para tareas de extracción de texto en imágenes, facturas, recibos y documentos escaneados.

La relevancia de esta variante reside en su formato de despliegue: al estar convertido a OpenVINO IR y cuantizado a INT4 (con capas MLP y embeddings en INT8), permite ejecutar inferencia de un modelo multimodal de OCR en CPU, GPU integrada o NPU de Intel sin necesidad de GPU dedicada. El repositorio ocupa 1,4 GB, lo que facilita su distribución y su uso en entornos de borde o en equipos de sobremesa con hardware Intel.

El modelo soporta únicamente inglés y chino, y está diseñado para conversaciones de un solo turno centradas en imágenes con una instrucción textual (por ejemplo, "Text Recognition:"). Su integración se realiza mediante Optimum Intel (con el backend OpenVINO) o mediante la librería OpenVINO GenAI, ambas compatibles con OpenVINO 2026.5.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal image-text-to-text con componente de visión y modelo de lenguaje (detalles de la arquitectura del modelo base no disponibles en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4_ASYM (modelo de lenguaje, excepto capas MLP), INT8_ASYM (capas MLP del LM y embeddings de tokens), INT8_SYM (componente de visión y embedding); group_size 64 en INT4, -1 en INT8; AWQ y scale_estimation activados |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (modelo convertido desde el modelo original de OpenBMB; no se distribuyen safetensors ni GGUF en este repositorio) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base MiniCPM-OCR-1.0 en la documentación proporcionada: no se especifican el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO. La model card de esta variante se limita a describir el proceso de conversión y cuantización, remitiendo a la model card original de OpenBMB para los detalles del modelo.

La innovación técnica destacable de esta variante es el proceso de compresión de pesos llevado a cabo con NNCF (`nncf.compress_weights`), que combina cuantización INT4 asimétrica en la mayor parte del modelo de lenguaje con INT8 en las capas MLP, los embeddings de tokens y el componente de visión. El proceso de cuantización utilizó AWQ (Activation-aware Weight Quantization) y estimación de escala, calibrado con 32 muestras del dataset TextVQA y un ratio de 1.0. El resultado es un artefacto de 1,4 GB optimizado para el runtime de OpenVINO.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos, recibos, facturas y capturas.
- Comprensión de documentos con salida de texto estructurado a partir de una instrucción textual.
- Conversación multimodal de tipo image-text-to-text con plantilla de chat (apply_chat_template).
- Generación de texto condicionada a imagen con decodificación determinista (do_sample=False en los ejemplos de la model card).
- Soporte de inferencia en CPU, GPU y NPU de Intel a través de OpenVINO.
- Integración con Optimum Intel mediante la clase OVModelForVisualCausalLM y con OpenVINO GenAI mediante VLMPipeline.
- Capacidades multilingües limitadas a inglés y chino.
- No se documentan en la información disponible capacidades de tool calling, agentes, modo thinking, audio ni visión general más allá del OCR.

## Casos de uso

- Digitalización de facturas y recibos: el modelo recibe la imagen del documento y una instrucción de reconocimiento de texto, devolviendo el contenido transcrito; su formato INT4 permite ejecutarlo en servidores sin GPU dedicada.
- Extracción de texto en escaneos de archivos administrativos: adecuado para pipelines por lotes en CPU donde el coste por inferencia y el tamaño del modelo (1,4 GB) son factores críticos.
- Procesamiento en el borde (edge): al ejecutarse sobre OpenVINO en CPU, GPU integrada o NPU de Intel, puede desplegarse en equipos de sobremesa, portátiles o dispositivos industriales para OCR local sin conexión a la nube.
- Automatización de entrada de datos en aplicaciones de escritorio: integración mediante OpenVINO GenAI en herramientas internas que necesiten transcribir imágenes introducidas por el usuario.
- Preprocesamiento documental en pipelines RAG: uso del modelo para convertir documentos escaneados en texto antes de indexarlos en un sistema de recuperación, aprovechando la inferencia en CPU para no competir por GPU con otros componentes.
- Verificación de documentos en movilidad: despliegue en dispositivos con hardware Intel para lectura de recibos o etiquetas en tiempo de captura, con latencia baja gracias a la cuantización INT4.
- Prototipado rápido de soluciones OCR: el tamaño reducido del repositorio y la compatibilidad con Optimum Intel permiten integrar el modelo en pocas líneas de código para validar casos de uso antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,4 GB en disco, por lo que la huella de memoria es reducida en comparación con el modelo original sin cuantizar.
- El modelo está diseñado para ejecutarse en CPU, GPU y NPU de Intel mediante OpenVINO, por lo que no requiere GPU dedicada.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090); la orientación del artefacto es el hardware Intel (CPU, iGPU, NPU).
- Cabe en equipos de consumo con hardware Intel; no se documenta compatibilidad con GPU NVIDIA ni AMD en esta variante.
- Opciones de despliegue: OpenVINO GenAI (VLMPipeline), Optimum Intel con backend OpenVINO (OVModelForVisualCausalLM), y los notebooks de OpenVINO Notebooks.
- Versiones mínimas: OpenVINO 2026.5.0 o superior, Optimum Intel 2.3.0 o superior, openvino-tokenizers 2026.5.0.0 o superior, transformers 5.21.0.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-OCR-1.0-int4-ov (este) | no disponible | no disponible | OpenVINO IR INT4/INT8 | Apache 2.0 | Hugging Face, 12 descargas |
| MiniCPM-OCR-1.0 (OpenBMB) | no disponible | no disponible | Pesos originales (no especificado) | Apache 2.0 | Hugging Face |
| Otros modelos OCR multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- El modelo está especializado en OCR; no debe esperarse un comportamiento de asistente general ni razonamiento complejo fuera del dominio documental.
- Riesgo de alucinación y de errores de transcripción en imágenes de baja calidad, manuscritos o layouts complejos; no se documentan métricas de precisión en la información disponible.
- La model card remite a la model card original de OpenBMB para las limitaciones del modelo base, que no se detallan en este repositorio.
- La cuantización INT4 puede introducir una pérdida de precisión respecto al modelo original; no se han publicado evaluaciones comparativas en la información disponible.
- Requiere OpenVINO 2026.5.0 o superior y Optimum Intel 2.3.0 o superior; versiones anteriores no son compatibles.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base y las condiciones de la licencia original.
- El modelo está pensado para hardware Intel; el rendimiento en otras plataformas no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenVINO/MiniCPM-OCR-1.0-int4-ov
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Documentación de OpenVINO: https://docs.openvino.ai/
- Repositorio OpenVINO en GitHub: https://github.com/openvinotoolkit/openvino
- Guía de optimización de modelos OpenVINO (compresión de pesos): https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Notebook de OCR con MiniCPM-OCR: https://github.com/openvinotoolkit/openvino_notebooks/tree/latest/notebooks/minicpm-ocr
- NNCF: https://github.com/openvinotoolkit/nncf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
