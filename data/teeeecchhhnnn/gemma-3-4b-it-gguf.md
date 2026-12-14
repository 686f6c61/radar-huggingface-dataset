# teeeecchhhnnn/gemma-3-4b-it-GGUF

## Resumen

Gemma 3 4B IT es un modelo multimodal de Google DeepMind, publicado bajo la familia Gemma 3 y construido con la misma investigación y tecnología que los modelos Gemini. Esta ficha concreta corresponde a una cuantización GGUF del checkpoint instruction-tuned oficial `google/gemma-3-4b-it`, publicada por el usuario `teeeecchhhnnn` con el apoyo de Unsloth. El modelo acepta entradas de texto e imagen y genera texto, con una ventana de contexto de 128K tokens y soporte declarado para más de 140 idiomas.

El modelo resuelve tareas de generación de texto, razonamiento, respuesta a preguntas, resumen y comprensión de imágenes, con un tamaño (3.880.263.168 parámetros según metadatos del Hub) que permite desplegarlo en hardware de consumo. Su relevancia actual radica en que combina capacidades multimodales y contexto largo en un formato cuantizado GGUF, lo que facilita la inferencia local con llama.cpp u Ollama sin necesidad de GPUs de datacenter.

Esta ficha describe tanto el modelo base de Google como la cuantización GGUF distribuida en este repositorio. Conviene señalar que el repositorio es una publicación de terceros (no oficial de Google) y que no se han publicado resultados de benchmarks específicos de esta cuantización en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen), familia Gemma 3; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 3.880.263.168 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens de entrada; 8.192 tokens de salida |
| Tipos de cuantizacion | GGUF (el repositorio incluye el formato GGUF; variantes concretas Q4, Q5, Q8, etc. no detalladas en la informacion disponible) |
| Idiomas soportados | Segun la model card del modelo base: mas de 140 idiomas; la metadato del Hub de este repo declara solo `en` |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | GGUF (repo de 69,3 GB; el modelo base original esta en safetensors) |

## Arquitectura y entrenamiento

Gemma 3 es una familia de modelos multimodales de Google DeepMind que procesa texto e imágenes como entrada y genera texto como salida. Las imágenes se normalizan a 896 x 896 píxeles y se codifican en 256 tokens cada una. El modelo base de 4B se entrenó con 4 billones (trillones en notación anglosajona) de tokens, según la model card, sobre un corpus que incluye documentos web en más de 140 idiomas y código, entre otras fuentes. La model card no detalla en esta información la composición exacta del dataset ni las etapas de RLHF/DPO, aunque el checkpoint es la variante instruction-tuned (`-it`).

La innovación principal de la familia es la combinación de multimodalidad nativa (visión y texto) con una ventana de contexto de 128K tokens en el modelo de 4B, manteniendo un tamaño que permite despliegue local. No se dispone en la información proporcionada de detalles sobre mecanismos internos de atención, decodificación especulativa u otras optimizaciones específicas de esta variante.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas.
- Comprensión de imágenes: descripción, análisis de contenido visual y respuesta a preguntas sobre imágenes.
- Razonamiento y resumen de documentos largos gracias a la ventana de 128K tokens.
- Capacidades multilingües declaradas para más de 140 idiomas en el modelo base.
- Soporte de conversaciones multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Generación de código (el corpus de entrenamiento incluye código, según la model card).
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar hasta 128K tokens de entrada, lo que permite resumir contratos, informes o artículos largos en una sola pasada sin fragmentación.
- Asistencia en atención al cliente: conversaciones multi-turno con contexto amplio para resolver consultas que requieran recordar información previa de la sesión.
- Procesamiento de imágenes en local: descripción de capturas, extracción de información de gráficos o clasificación de contenido visual sin enviar datos a un servicio en la nube.
- Generación y revisión de código: el modelo puede integrarse en editores o pipelines de CI/CD para sugerencias y explicación de fragmentos de código, aprovechando el entrenamiento con código.
- Despliegue en entornos con recursos limitados: al ser una cuantización GGUF de 4B, puede ejecutarse en portátiles y estaciones de trabajo sin GPU dedicada de gama alta, lo que facilita prototipos y demos.
- Traducción y procesamiento multilingüe: con soporte declarado de más de 140 idiomas, útil para tareas de traducción o clasificación de textos en varios idiomas.
- Investigación y experimentación: base adecuada para fine-tuning con Unsloth y exportación posterior a GGUF, Ollama o llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta cuantización GGUF ni para el modelo base en la documentación proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~3,9B parámetros en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 3-4 GB de VRAM, las de 8 bits en torno a 5-6 GB y FP16 alrededor de 8 GB (estimaciones orientativas, no confirmadas en la información proporcionada).
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cabría esperar funcionamiento en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores, así como en A100/H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: probable por el tamaño del modelo, aunque no se confirma en la información disponible.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el repo declara `transformers` como librería y `endpoints_compatible`. Unsloth documenta exportación a GGUF, Ollama, llama.cpp y Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 3 4B IT (esta cuantizacion) | ~3,9B | 128K | Si (texto e imagen) | Gemma | GGUF en Hub |
| Gemma 3 1B IT | ~1B | 32K | Si | Gemma | Pesos abiertos |
| Gemma 3 12B IT | ~12B | 128K | Si | Gemma | Pesos abiertos |
| Gemma 3 27B IT | ~27B | 128K | Si | Gemma | Pesos abiertos |

La comparación con modelos de otros fabricantes (por ejemplo, Llama 3.2 o Qwen2.5-VL) no está disponible en la información proporcionada; los datos de rendimiento comparativo no se han publicado en esta ficha.

## Limitaciones y advertencias

- La cuantización GGUF puede introducir pérdida de precisión respecto al modelo original en safetensors; el grado de degradación depende de la variante concreta, no detallada en la información disponible.
- La metadato del Hub declara únicamente inglés (`en`), aunque la model card del modelo base afirma soporte de más de 140 idiomas; conviene verificar el rendimiento multilingüe real.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en esta información.
- Sesgos conocidos: no detallados en la información proporcionada; la model card remite al Responsible Generative AI Toolkit de Google.
- Licencia Gemma: el uso comercial está sujeto a los términos de uso de Google, que incluyen restricciones y obligaciones de atribución; es necesario revisarlos antes de un despliegue en producción.
- Repositorio de terceros: la cuantización la publica el usuario `teeeecchhhnnn`, no Google; no hay garantía de soporte ni de integridad más allá de la del propio autor.
- Sin resultados de benchmarks publicados para esta variante, por lo que las decisiones de producción deberían basarse en evaluaciones propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/teeeecchhhnnn/gemma-3-4b-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Página de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico de Gemma 3: https://goo.gle/Gemma3Report
- Responsible Generative AI Toolkit: https://ai.google.dev/responsible
- Gemma en Kaggle: https://www.kaggle.com/models/google/gemma
- Gemma en Vertex Model Garden: https://console.cloud.google.com/vertex-ai/publishers/google/model-garden/gemma3
- Términos de uso: https://ai.google.dev/gemma/terms
- Colección de Unsloth para Gemma 3: https://huggingface.co/collections/unsloth/gemma-3-67d12b7e8816ec6efa7e4e5b
- Guía de Unsloth para ejecutar Gemma 3: https://docs.unsloth.ai/basics/tutorial-how-to-run-gemma-3-effectively
- Blog de Unsloth sobre Gemma 3: https://unsloth.ai/blog/gemma3
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
