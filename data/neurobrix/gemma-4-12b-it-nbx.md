# Neurobrix/gemma-4-12B-it-nbx

## Resumen

`Neurobrix/gemma-4-12B-it-nbx` es un reempaquetado del modelo multimodal `google/gemma-4-12B-it` de Google, publicado por Neurobrix bajo la librería propia `neurobrix` y con etiquetas que apuntan a un backend de inferencia local basado en Triton. El modelo resuelve tareas de imagen-texto-a-texto (image-text-to-text), es decir, comprensión conjunta de imágenes y texto con generación de respuestas en lenguaje natural, y se distribuye con pesos en un formato propietario del ecosistema Neurobrix en lugar de safetensors o GGUF estándar.

El interés de esta ficha radica en que se trata de una variante de despliegue, no de un entrenamiento nuevo: el modelo base es Gemma 4 de 12B parámetros en su variante instruction-tuned (it), y Neurobrix lo adapta para ejecución local optimizada con kernels Triton. El repositorio ocupa 26,0 GB, lo que es coherente con pesos de precisión alta (probablemente bf16/fp16) más posibles artefactos adicionales de cuantización o compilación.

La información pública disponible es muy limitada: el repositorio tiene 0 descargas y 0 likes, no declara idiomas soportados y el acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face antes de la descarga. Esto implica que cualquier evaluación rigurosa debe hacerse contra la model card oficial de `google/gemma-4-12B-it`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-12B-it; se asume transformer multimodal con codificador de visión, no confirmado en la información proporcionada) |
| Parametros totales | 12B (según el identificador del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo ocupa 26,0 GB, compatible con pesos bf16/fp16; no se listan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio de la librería `neurobrix` (no se especifica safetensors, GGUF ni otro formato estándar) |
| Modelo base | google/gemma-4-12B-it |
| Pipeline | image-text-to-text |
| Librería | neurobrix |
| Acceso | Restringido (gated) |
| Tamaño del repositorio | 26,0 GB |
| Fecha de creación | 2026-12-21 |
| Fecha de actualización | 2026-12-21 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la información proporcionada. Las etiquetas del repositorio indican que se trata de un modelo multimodal de tipo image-text-to-text derivado por fine-tuning o reempaquetado de `google/gemma-4-12B-it`, con 12B parámetros. La etiqueta `base_model:finetune:google/gemma-4-12B-it` sugiere que Neurobrix ha realizado algún tipo de ajuste o conversión sobre el modelo base, pero no se especifica si hubo entrenamiento adicional, destilación o únicamente conversión de formato.

Las etiquetas `triton`, `local-inference` y `nbx` apuntan a que la contribución principal de Neurobrix es de infraestructura: kernels Triton para acelerar la inferencia local y un formato de pesos propio (`nbx`) gestionado por su librería `neurobrix`. No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Generación de texto condicionada por imagen (pipeline image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y razonamiento multimodal básico.
- Procesamiento conjunto de entradas de imagen y texto, según el pipeline declarado.
- Capacidades de generación de texto del modelo base Gemma 4 12B-it (razonamiento, código, matemáticas) presumiblemente heredadas, aunque no verificadas en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (el campo de idiomas no está declarado).
- Modo thinking, visión avanzada, audio: no disponible en la información proporcionada.

## Casos de uso

- Descripción automática de imágenes para accesibilidad: el modelo puede recibir una imagen y generar texto alternativo descriptivo, integrándose en pipelines de publicación de contenido para cumplir requisitos de accesibilidad web.
- Moderación de contenido visual con contexto textual: combinando imagen y texto de acompañamiento, el modelo puede clasificar o resumir publicaciones en plataformas sociales, aprovechando la ventana de contexto del modelo base (no disponible en la información).
- Extracción de información de documentos escaneados: el pipeline image-text-to-text permite pasar capturas o escaneos y obtener respuestas estructuradas, útil en digitalización de facturas o formularios.
- Asistente multimodal en local: gracias a las etiquetas `local-inference` y `triton`, el modelo está orientado a despliegue en infraestructura propia sin depender de APIs externas, adecuado para entornos con requisitos de privacidad.
- Generación de código asistida por capturas de pantalla: el modelo puede recibir una captura de un error o de una interfaz y generar explicaciones o fragmentos de código, siempre que el modelo base conserve las capacidades de código de Gemma 4.
- Prototipado de aplicaciones de visión-lenguaje: para investigadores que necesitan un modelo de 12B ejecutable localmente con kernels Triton, este reempaquetado simplifica la integración con la librería `neurobrix`.
- Evaluación comparativa de backends de inferencia: al ser una variante de despliegue del mismo modelo base, sirve para medir el rendimiento de los kernels Triton de Neurobrix frente a vLLM, llama.cpp u otras alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 12B parámetros y un repositorio de 26,0 GB, se estima que los pesos en bf16/fp16 requieren del orden de 24 GB de VRAM, más overhead de activaciones y del codificador de visión (estimación orientativa, no confirmada en la información proporcionada).
- GPU recomendadas: no disponible. Por tamaño, cabría esperar GPUs de 24 GB o más (RTX 4090, A10, L4, A100 40/80 GB, H100), pero no se especifica en la información.
- Compatibilidad con GPU de consumo: no confirmada. Un modelo de 12B en bf16 no cabe en GPUs de 8-16 GB sin cuantización, y no se listan variantes cuantizadas.
- Opciones de despliegue: la librería declarada es `neurobrix` con backend Triton. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neurobrix/gemma-4-12B-it-nbx | 12B | no disponible | image-text-to-text | Apache 2.0 | Gated en Hugging Face |
| google/gemma-4-12B-it (base) | 12B | no disponible en la información | image-text-to-text | Apache 2.0 (según el repo derivado) | Modelo base oficial de Google |
| Otros modelos de 12B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas (por ejemplo, modelos de la familia Qwen-VL o Llama Vision) porque la información proporcionada no incluye benchmarks ni especificaciones del modelo base más allá del identificador.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede bloquear pipelines automatizados de CI/CD.
- Formato de pesos propietario (`nbx`): no es compatible directamente con safetensors, GGUF ni las herramientas estándar del ecosistema (vLLM, llama.cpp, Ollama, TGI). Requiere la librería `neurobrix`.
- Información muy escasa: 0 descargas, 0 likes, sin idiomas declarados, sin benchmarks y sin model card detallada en la información proporcionada. No se recomienda su adopción en producción sin validación propia.
- Riesgo de alucinación: inherente a los modelos generativos de 12B; no se han publicado evaluaciones de fidelidad ni de tasas de alucinación.
- Sesgos conocidos: no disponible. Al derivar de Gemma 4, heredaría los sesgos del modelo base, pero no se documentan en la información proporcionada.
- Limitaciones de contexto e idioma: no disponible; no se especifica la longitud de contexto ni los idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-12B-it` y los términos de acceso gated de Hugging Face antes de desplegar.
- Fecha de creación futura (2026-12-21): el repositorio aparece con fecha posterior a la actualidad en la información proporcionada, lo que puede indicar un artefacto de prueba o una fecha mal registrada; conviene verificar la integridad del repositorio antes de confiar en él.
- Sin garantías de mantenimiento: al ser un reempaquetado de un tercero con 0 descargas, no hay evidencia de soporte continuado ni de actualizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Neurobrix/gemma-4-12B-it-nbx
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Librería `neurobrix`: no disponible (no se proporciona enlace en la información)
- Paper, blog o demo: no disponible
