# novembee/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo de lenguaje multimodal nativo con arquitectura de mezcla de expertos (MoE), desarrollado por Moonshot AI. Se presenta como un modelo agéntico de pesos abiertos y el más capaz de la clase 3T de la compañía hasta la fecha. Está post-entrenado a partir de Kimi K3 mediante aprendizaje por refuerzo conjunto a gran escala en cientos de dominios, y es el primer modelo de la serie K3.1. La ficha de Hugging Face que nos ocupa (novembee/Kimi-K3.1-Pro) es un espejo del modelo publicado por Moonshot AI.

El modelo combina 2,8 billones de parámetros totales con 104 mil millones de parámetros activos por token, lo que lo sitúa en la categoría de MoE de gran escala con activación dispersa. Incorpora una ventana de contexto de un millón de tokens y una arquitectura de atención híbrida compuesta por 69 capas KDA (atención lineal) y 24 capas Gated DSA (atención dispersa con compuerta), lo que reduce el coste computacional en secuencias largas frente a la atención densa tradicional.

Su relevancia actual radica en que combina capacidades multimodales (entrada de imagen y texto), razonamiento agéntico multi-paso, generación de código, creación 3D e investigación financiera en un único modelo de pesos abiertos con contexto de un millón de tokens. El repositorio ocupa 1.561,4 GB en formato safetensors con cuantización de 8 bits mediante compressed-tensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención híbrida KDA + Gated DSA |
| Parametros totales | 2,8 billones (2.780.110.363.392 según safetensors) |
| Parametros activos | 104 mil millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8 bits (compressed-tensors) |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro (license: other) |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

Kimi K3.1 Pro emplea una arquitectura transformer de tipo MoE con 93 capas, de las cuales una es densa. La composición de atención es híbrida: 69 capas de KDA (atención lineal) y 24 capas de Gated DSA (atención dispersa con compuerta). La dimensión oculta de atención es de 7.168 con 96 cabezas de atención. La capa DSA utiliza 32 cabezas de índice con dimensión de 128 y un top-K de 2.048.

El bloque MoE cuenta con 896 expertos, de los cuales se seleccionan 16 por token, más 2 expertos compartidos. La dimensión latente del MoE es 3.584 y la dimensión oculta por experto es 3.072. El vocabulario es de 160.000 tokens. El modelo se post-entrena desde Kimi K3 mediante aprendizaje por refuerzo conjunto a gran escala en cientos de dominios downstream, lo que según la model card mejora codificación, creación 3D, investigación financiera, precisión factual y capacidades agénticas. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento multi-paso con contexto de hasta un millón de tokens.
- Procesamiento multimodal nativo: entrada de imagen y texto (pipeline image-text-to-text).
- Generación de código y tareas de programación, con mejoras declaradas en codificación.
- Creación 3D, según la model card.
- Investigación financiera y análisis de datos financieros.
- Capacidades agénticas: razonamiento multi-paso y ejecución de tareas encadenadas.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible el listado de idiomas.
- Modo de razonamiento extendido (thinking mode): no confirmado en la información disponible.

## Casos de uso

- Análisis de documentos extensos: con un millón de tokens de contexto, el modelo puede procesar informes anuales completos, expedientes o bases de código de gran tamaño en una sola pasada sin fragmentación.
- Generación de código en producción: su especialización declarada en codificación y su naturaleza agéntica permiten integrarlo en pipelines de revisión y generación de código, aunque la integración con herramientas concretas debe validarse.
- Investigación financiera automatizada: análisis de estados financieros, comparación de múltiplos y extracción de datos de informes largos, aprovechando el contexto extendido y la mejora declarada en precisión factual.
- Creación 3D asistida: generación y manipulación de descripciones y estructuras 3D según la capacidad declarada por el autor.
- Agentes autónomos multi-paso: tareas que requieren planificación, uso de herramientas y razonamiento encadenado sobre contextos largos.
- Procesamiento multimodal documento-imagen: extracción de información de capturas, gráficos o documentos escaneados combinados con texto.
- Asistencia técnica especializada: conversaciones multi-turno con historial extenso gracias a la ventana de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio en 8 bits ocupa 1.561,4 GB, por lo que la inferencia requiere un clúster multi-GPU de gran escala. No es viable en una sola GPU.
- GPU recomendadas: despliegue en múltiples H100 o A100 de 80 GB; el número exacto de GPU necesarias no está disponible en la información proporcionada.
- Consumer GPU: no cabe en ninguna GPU de consumo (RTX 4090, etc.) ni siquiera con cuantización agresiva, dado el tamaño de 2,8 billones de parámetros.
- Opciones de despliegue: transformers con custom_code y compressed-tensors; soporte de vLLM, llama.cpp, Ollama o TGI no confirmado en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8T | 104B | 1M tokens | kimi-k3.1-pro (other) | Pesos abiertos en HF |
| Kimi K3 | no disponible | no disponible | no disponible | no disponible | Referencia de post-entrenamiento |
| Otros modelos 3T-class | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos alternativos en la información proporcionada para establecer una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la model card declara mejoras en precisión factual, pero no se aportan métricas.
- Limitaciones de contexto o idioma: se desconoce el listado de idiomas soportados; el contexto es de un millón de tokens pero el rendimiento en el extremo superior de la ventana no está documentado.
- Restricciones de licencia: licencia "other" bajo el nombre "kimi-k3.1-pro"; es imprescindible revisar el archivo LICENSE del repositorio original de Moonshot AI antes de cualquier uso comercial.
- El repositorio consultado (novembee/Kimi-K3.1-Pro) es un espejo con 0 descargas y 0 likes; para producción debe verificarse la integridad frente al repositorio oficial de Moonshot AI.
- Requiere custom_code y compressed-tensors, lo que puede limitar la compatibilidad con herramientas de inferencia estándar.
- El tamaño del repositorio (1.561,4 GB) impone requisitos de almacenamiento y ancho de banda considerables.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/novembee/Kimi-K3.1-Pro
- Hugging Face (organización oficial): https://huggingface.co/moonshotai
- Blog técnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Quickstart de API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Chat: https://www.kimi.ai
- Página de Moonshot AI: https://www.moonshot.ai
- X (Twitter): https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
- Licencia: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
