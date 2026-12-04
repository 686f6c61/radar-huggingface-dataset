# prithivMLmods/Inkling-2-Mini-abliterated-GGUF

## Resumen

Inkling-2-Mini-abliterated-GGUF es una conversión a formato GGUF del checkpoint abliterated de Inkling-2-Mini, el modelo multimodal de pesos abiertos desarrollado por Thinking Machines Lab. La versión abliterated la produce el equipo Huihui-AI y la conversión a GGUF la publica prithivMLmods. El modelo original es un transformer autorregresivo con bucle (looped Transformer), arquitectura MoE dispersa de 24 capas con 128 expertos por capa y enrutamiento de 8 expertos por token, 26.400 millones de parámetros totales y 3.400 millones de parámetros activos.

La innovación estructural principal es el bucle de pesos compartidos sobre las 12 capas centrales, lo que resulta en 48 aplicaciones de capa por token, combinado con atención híbrida local/global y una ventana de contexto de hasta 1 millón de tokens. El modelo incorpora además un codificador de visión, lo que lo sitúa en la categoría image-text-to-text.

Este repositorio concreto ofrece múltiples cuantizaciones (Q2_K hasta BF16, pasando por NVFP4 y MXFP4_MOE) pensadas para inferencia local con llama.cpp, Ollama y runtimes compatibles con GGUF, incluyendo formatos FP4 optimizados para hardware NVIDIA Blackwell. La relevancia actual radica en la disponibilidad de un MoE multimodal de 26B con contexto de 1M tokens en formatos ejecutables en estaciones de trabajo y GPUs de consumo de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con bucle (looped Transformer), MoE dispersa de 24 capas, 128 expertos por capa, 8 expertos activos por token, atención híbrida local/global, codificador de visión |
| Parametros totales | 26.070.390.272 (26,07B) |
| Parametros activos | 3,4B |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | BF16, NVFP4, MXFP4_MOE, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_K_S, Q4_K_M, Q5_0, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (variantes dspark) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer autorregresivo con bucle: las 12 capas centrales comparten pesos y se aplican de forma recurrente, de modo que cada token atraviesa 48 aplicaciones de capa efectivas aunque la red tenga 24 capas físicas. La capa MoE dispersa contiene 128 expertos por capa con enrutamiento top-8 por token, lo que explica la relación entre 26,4B parámetros totales y 3,4B activos. La atención es híbrida, alternando mecanismos locales y globales para hacer viable una ventana de contexto de 1M tokens. Incluye un codificador de visión para entrada image-text-to-text.

El checkpoint publicado aquí es una versión abliterated, es decir, con las direcciones de rechazo eliminadas del modelo original mediante técnicas de modificación de pesos. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La conversión a GGUF se realizó con las herramientas de llama.cpp a partir del checkpoint de Huihui-AI. El repositorio incluye variantes dspark preparadas para decodificación especulativa y formatos NVFP4/MXFP4 orientados a hardware Blackwell (sm120, GB202, B200, B300, RTX Pro 6000).

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text, codificador de visión).
- Razonamiento multi-paso y soporte de decodificación especulativa mediante los pesos dspark.
- Enrutamiento de expertos por token (MoE top-8) para eficiencia computacional.
- Inferencia local en llama.cpp, llama-server y Ollama.
- Cuantización NVFP4 y MXFP4_MOE para aceleración en GPUs NVIDIA Blackwell.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Procesamiento de documentos largos: la ventana de 1M tokens permite ingerir informes completos, expedientes o bases de código extensas en una sola pasada sin truncado, algo poco habitual en modelos de este tamaño.
- Análisis de imágenes con contexto textual: al ser image-text-to-text, sirve para describir capturas técnicas, extraer datos de gráficos o responder preguntas sobre diagramas junto a documentación asociada.
- Asistente conversacional local: con cuantizaciones Q4_K_M (17,5 GB) o Q5_K_M (19,9 GB) se puede desplegar en una estación de trabajo con una sola GPU de 24 GB, manteniendo conversaciones multi-turno con historial largo.
- Inferencia en hardware Blackwell: las variantes NVFP4 (22,9 GB) y MXFP4_MOE (14,8 GB) aprovechan FP4 nativo en RTX Pro 6000, B200 o B300 para reducir huella de memoria y aumentar throughput.
- Decodificación especulativa de baja latencia: los pesos dspark (BF16 de 749 MB o Q8_0 de 404 MB) permiten configurar un modelo borrador para acelerar la generación en llama.cpp.
- Investigación sobre alineación y abliteration: al ser una versión sin rechazos, es útil para estudiar el comportamiento del modelo sin capas de seguridad, siempre en entornos controlados.
- Prototipado con Ollama: el formato GGUF estándar permite arrancar el modelo con un comando en entornos de desarrollo sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: Q2_K 10,9 GB; Q3_K_S 12,6 GB; Q4_K_M 17,5 GB; Q5_K_M 19,9 GB; Q6_K 23,5 GB; BF16 52,2 GB; NVFP4 22,9 GB; MXFP4_MOE 14,8 GB.
- Cabe en GPU de consumo: Q4_K_M y Q5_K_M en tarjetas de 24 GB (RTX 3090, RTX 4090); Q2_K y Q3 en tarjetas de 12-16 GB con margen ajustado.
- GPU recomendadas: RTX 4090 o RTX 3090 para cuantizaciones K-quant; RTX Pro 6000, B200 y B300 para NVFP4 y MXFP4_MOE; A100/H100 para BF16.
- Despliegue: llama.cpp, llama-cli, llama-server, Ollama y runtimes compatibles con GGUF. El modelo base también es compatible con transformers y text-generation-inference.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling-2-Mini (abliterated GGUF) | 26,07B / 3,4B | 1M tokens | Apache 2.0 | GGUF |
| Modelos MoE de ~20-30B con contexto largo | no disponible | no disponible | no disponible | no disponible |
| Alternativas multimodales abliterated | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado las direcciones de rechazo, por lo que puede generar contenido que el modelo original bloquearía. Requiere filtros externos en producción.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a modelos generativos, sin datos de evaluación que lo cuantifiquen.
- El contexto de 1M tokens exige memoria KV considerable; en la práctica la ventana efectiva depende del hardware y del runtime.
- Licencia Apache 2.0 permite uso comercial, pero la modificación abliterated puede acarrear implicaciones de responsabilidad sobre el contenido generado.
- No se documenta soporte de tool calling, lo que limita su uso en pipelines de agentes que dependan de function calling.
- El repositorio ocupa 299,6 GB; la descarga selectiva de una sola cuantización es imprescindible.
- Las variantes NVFP4 y MXFP4 requieren hardware Blackwell y un motor de inferencia con soporte específico; en otras GPUs no son utilizables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/Inkling-2-Mini-abliterated-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint abliterated de Huihui-AI: no disponible en la información proporcionada
- Paper, blog o demo oficial: no disponible en la información proporcionada
