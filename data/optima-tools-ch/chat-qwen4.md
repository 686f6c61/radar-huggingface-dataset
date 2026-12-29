# optima-tools-ch/chat-qwen4

## Resumen

`optima-tools-ch/chat-qwen4` es una distribución GGUF cuantizada del modelo multimodal Qwen4 35B-A3B de Alibaba Cloud, empaquetada por Optima Tools para su uso dentro de su aplicación de chat (identificador interno `chat.qwen4`). Se trata de una cuantización UD-Q4_K_M en formato GGUF, con el proyector de visión `mmproj-BF16.gguf` incluido, pensada para ejecutarse en llama.cpp con aceleración Vulkan y consumo mixto de VRAM y RAM.

El modelo base es un Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura `35B-A3B`. El repositorio ocupa 36,1 GB y los pesos completos declarados en los metadatos del Hub suman 56.376.690.560 parámetros, lo que incluye el proyector de visión y posibles componentes auxiliares. La licencia es Apache 2.0.

Su relevancia es práctica: ofrece una vía reproducible (con hashes SHA-256 verificados) para desplegar localmente un modelo multimodal de razonamiento y chat en hardware de consumo alto, sin depender de APIs externas. Los archivos son idénticos byte a byte a los de la revisión `e1bd2361e113c6445bcacb4f1f9c8b99e46a2dda` de `unsloth/Qwen4-35B-A3B-GGUF`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con codificador de visión (proyector `mmproj-BF16.gguf`) |
| Parametros totales | 35B según nomenclatura del modelo base (56.376.690.560 en metadatos del Hub, incluyendo componentes auxiliares) |
| Parametros activos | Aproximadamente 3B (denominación A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | UD-Q4_K_M (GGUF); proyector de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (Copyright 2026 Alibaba Cloud) |
| Formato de pesos | GGUF (dos shards: 23,66 GB + 11,52 GB) más `mmproj-BF16.gguf` (0,90 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con activación dispersa: de los 35.000 millones de parámetros totales, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional por paso frente a un modelo denso de tamaño equivalente. Incorpora capacidad de visión mediante un proyector multimodal (`mmproj-BF16.gguf`) que permite entrada image-text-to-text.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La cuantización UD-Q4_K_M (Unsloth Dynamic) es una cuantización dinámica de 4 bits que asigna mayor precisión a capas sensibles, y se distribuye con un fichero `imatrix` asociado según las etiquetas del repositorio.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `conversational`).
- Razonamiento y modo de chat, según la descripción del paquete ("chat et raisonnement").
- Comprensión de imágenes (image-text-to-text) mediante el proyector de visión.
- Salida en JSON estructurado, verificado por el autor en sus pruebas.
- Capacidad multimodal combinada: texto e imágenes en la misma conversación.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan explícitamente tool calling, function calling ni modo agente en la información disponible.

## Casos de uso

- Chat local con privacidad: ejecutar un asistente conversacional en la propia máquina sin enviar datos a servicios externos, aprovechando la cuantización Q4_K_M para caber en 16-24 GB de VRAM más RAM del sistema.
- Análisis de imágenes en escritorio: describir, resumir o extraer información de capturas, documentos escaneados o fotografías usando el proyector de visión incluido.
- Generación de salida JSON para integración en aplicaciones: el autor verificó la producción de JSON, lo que permite usar el modelo como extractor estructurado en pipelines locales.
- Asistente de razonamiento para desarrolladores: resolución de problemas técnicos y explicación de código en un entorno de desarrollo sin conexión.
- Procesamiento de documentos con imagen y texto: combinación de OCR visual y razonamiento sobre el contenido en flujos de trabajo ofimáticos.
- Despliegue en estaciones de trabajo con GPU de consumo: uso en equipos con 24 GB de VRAM (por ejemplo, RTX 3090 o RTX 4090) y 48-64 GB de RAM, donde los expertos no residentes en VRAM se mantienen en memoria del sistema.
- Evaluación y benchmarking local de modelos MoE: comparar el rendimiento de un MoE de 35B-A3B cuantizado frente a alternativas densas en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16-24 GB para la cuantización UD-Q4_K_M, según la recomendación del autor.
- RAM del sistema: 48-64 GB recomendados; los expertos que no caben en la GPU permanecen en memoria RAM.
- GPU recomendadas: el autor probó con 24 GB de VRAM y Vulkan; no se especifican modelos concretos de GPU.
- Cabe en GPU de consumo de gama alta con 24 GB (RTX 3090, RTX 4090) siempre que se acompañe de RAM suficiente.
- Opciones de despliegue: llama.cpp (probado con la build b13759 y backend Vulkan); el formato GGUF es compatible con otros runners basados en llama.cpp, aunque no se documentan pruebas con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| optima-tools-ch/chat-qwen4 | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF Q4_K_M + mmproj | Cuantización de Qwen4-35B-A3B con visión |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF | Origen byte a byte de los ficheros de esta ficha |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | Apache 2.0 | Pesos originales | Modelo base de Alibaba Qwen |

No se dispone de datos de rendimiento comparado ni de otros modelos de referencia en la información proporcionada.

## Limitaciones y advertencias

- Alucinación: riesgo inherente a los modelos de lenguaje; no hay datos publicados de evaluación que lo cuantifiquen.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Idiomas: la lista de idiomas soportados no está disponible; la model card está en francés, pero no confirma el conjunto de idiomas del modelo.
- Licencia: Apache 2.0 permite uso comercial con atribución; el copyright corresponde a Alibaba Cloud 2026.
- Reproducibilidad: los ficheros son idénticos a los de Unsloth, con SHA-256 verificados; conviene comprobar los hashes tras la descarga.
- Requisitos de memoria: aunque los parámetros activos son ~3B, el modelo completo debe residir en VRAM+RAM, por lo que no cabe en equipos con poca memoria del sistema.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; es una distribución reciente y poco validada por la comunidad.
- La cuantización Q4_K_M introduce pérdida de precisión frente a los pesos originales en BF16/FP16.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que dependan de esas capacidades.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/optima-tools-ch/chat-qwen4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Revisión de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/e1bd2361e113c6445bcacb4f1f9c8b99e46a2dda
