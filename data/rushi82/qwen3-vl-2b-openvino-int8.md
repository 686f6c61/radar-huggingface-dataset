# rushi82/Qwen3-vl-2b-openVino-int8

## Resumen

Qwen3-vl-2b-openVino-int8 es una conversión a formato OpenVINO con cuantización INT8 del modelo multimodal Qwen3-VL de 2 mil millones de parámetros, publicada por el usuario rushi82 en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: toma los pesos originales de Qwen3-VL (desarrollado por el equipo Qwen de Alibaba) y los transforma mediante NNCF y optimum-intel para su ejecución optimizada en hardware Intel, tanto CPU como GPU integrada o discreta.

El interés de esta ficha reside en que Qwen3-VL es la familia de modelos vision-language de tercera generación de Qwen, con capacidades de razonamiento visual, OCR y comprensión de documentos, y esta conversión concreta permite ejecutar la variante de 2B en equipos sin GPU dedicada. El repositorio ocupa 2,4 GB, lo que es coherente con un modelo de 2B parámetros cuantizado a INT8 junto con los componentes de visión y tokenizador.

La información publicada por el autor es muy limitada: no se declara licencia, ni idiomas, ni pipeline, ni resultados de evaluación. La model card se reduce a una lista de dependencias de instalación. Por tanto, esta ficha distingue explícitamente entre los datos verificables del repositorio y las características conocidas del modelo base Qwen3-VL-2B, que se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (base: Qwen3-VL); artefacto convertido a OpenVINO IR con cuantizacion INT8 |
| Parametros totales | 2B (segun el nombre del modelo; no verificado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen3-VL soporta contexto largo, pero la cifra concreta no se declara aqui |
| Tipos de cuantizacion | INT8 (via NNCF 2.19.0 y optimum-intel) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en el repositorio |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El artefacto es una conversión, no un entrenamiento. La arquitectura subyacente corresponde a Qwen3-VL, un transformer multimodal que combina un encoder de visión con un decoder de lenguaje, diseñado para tareas de comprensión de imágenes, documentos y vídeo además de generación de texto. La conversión aplica el pipeline de optimum-intel con NNCF para producir un grafo OpenVINO con pesos cuantizados a INT8, lo que reduce el tamaño y acelera la inferencia en CPU y aceleradores Intel.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de alineación (RLHF/DPO) en la información proporcionada. Tampoco se documenta en la model card qué partes del modelo (vision tower, language model, embeddings) han sido cuantizadas ni con qué calibración, un dato relevante porque la cuantización INT8 de componentes de visión puede degradar tareas de OCR y grounding si no se calibra con cuidado.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Qwen3-VL-2B.
- Comprensión de imágenes: descripción, respuesta a preguntas visuales y análisis de escenas.
- OCR y comprensión de documentos, capacidad característica de la familia Qwen-VL.
- Procesamiento de vídeo (según las capacidades declaradas del modelo base; no verificado en esta conversión).
- Ejecución en CPU Intel mediante OpenVINO GenAI, sin requerir GPU dedicada.
- Integración con OpenVINO Tokenizers para el pipeline de tokenización.
- Soporte de tool calling y modo thinking: no disponible en la información de este repositorio; depende de la plantilla de chat incluida, que no se documenta.

## Casos de uso

- OCR en entornos de escritorio o servidores sin GPU: el modelo puede extraer texto de facturas, tickets o formularios ejecutándose en CPU Intel con OpenVINO, lo que abarata el despliegue frente a alternativas que exigen CUDA.
- Asistente de accesibilidad local: descripción de imágenes para personas con discapacidad visual en aplicaciones de escritorio, aprovechando que el artefacto corre en hardware de consumo.
- Procesamiento por lotes de documentos escaneados: clasificación y extracción de campos en pipelines internos donde el throughput en CPU es suficiente y se prioriza no enviar datos a la nube.
- Prototipado rápido de aplicaciones vision-language: gracias a la API de openvino-genai, un desarrollador puede validar un flujo de VQA o captioning en su portátil antes de invertir en infraestructura mayor.
- Automatización de control de calidad visual en línea de producción: inspección de imágenes con modelos pequeños desplegados en PC industriales con CPU Intel, sin GPU.
- Servicio FastAPI de inferencia multimodal: la model card incluye fastapi y uvicorn entre las dependencias, lo que sugiere un despliegue como microservicio HTTP para tareas de análisis de imagen bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, latencia ni throughput, ni comparación con el modelo original en FP16/BF16 para medir la pérdida por cuantización.

## Requisitos de hardware

- VRAM: no aplica en el caso principal; el artefacto está pensado para CPU y aceleradores Intel. El repositorio pesa 2,4 GB, por lo que se necesita al menos esa cantidad de RAM libre más overhead del runtime.
- GPU recomendadas: GPUs integradas Intel (iGPU) y GPUs discretas Intel Arc; también puede ejecutarse en CPU. No se documenta soporte para NVIDIA.
- GPU de consumo: no se declara compatibilidad con RTX 4090 u otras GPUs NVIDIA a través de este artefacto; para esas GPUs conviene usar los pesos originales en safetensors.
- Despliegue: OpenVINO GenAI 2025.4.1, OpenVINO 2025.4.1, OpenVINO Tokenizers 2025.4.1.0, NNCF 2.19.0, optimum-intel, transformers 4.57.3. La model card menciona además FastAPI y Uvicorn para servir el modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-vl-2b-openVino-int8 (este) | 2B | no disponible | OpenVINO IR INT8 | no disponible | Conversión comunitaria, sin benchmarks publicados |
| Qwen3-VL-2B (original) | 2B | según model card oficial de Qwen | safetensors | según licencia de Qwen | Pesos de referencia; requiere GPU o runtime compatible |
| Qwen2.5-VL-3B | ~3B | según model card oficial | safetensors, GGUF (comunidad) | según licencia de Qwen | Generación anterior, ampliamente desplegada |
| SmolVLM-2B | ~2B | según model card oficial | safetensors | Apache 2.0 (según release de Hugging Face) | Alternativa ligera para VLM en dispositivo |

La comparación de rendimiento no es posible con los datos disponibles: este repositorio no publica métricas y las cifras oficiales de los modelos base no se incluyen en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio; antes de uso comercial hay que verificar la licencia del modelo base Qwen3-VL en su model card oficial.
- No hay benchmarks que cuantifiquen la pérdida de precisión introducida por la cuantización INT8, especialmente en OCR y grounding visual.
- El repositorio tiene muy poca tracción (5 descargas, 0 likes) y un único mantenedor; no hay garantía de mantenimiento ni de actualizaciones.
- La model card no documenta la plantilla de chat, los tokens especiales ni el procedimiento de calibración, lo que dificulta reproducir el pipeline.
- Riesgo de alucinación inherente a los modelos de 2B parámetros, acentuado en tareas de razonamiento complejo o imágenes con texto denso.
- El artefacto está atado a versiones concretas de OpenVINO (2025.4.1) y transformers (4.57.3); mezclar versiones puede romper la carga.
- En Windows se requiere Microsoft Visual C++ Redistributable, según indica la propia model card.
- No se declaran idiomas soportados; el multilingüismo depende del modelo base y no está verificado en esta conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rushi82/Qwen3-vl-2b-openVino-int8
- Documentación de OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- optimum-intel: https://github.com/huggingface/optimum-intel
- NNCF: https://github.com/openvinotoolkit/nncf
- Familia Qwen3-VL (modelo base): no se ha proporcionado el enlace oficial en la información disponible.
