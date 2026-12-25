# Twu31/Qwen3.5-4B-Ascend-Compact-W8A8

## Resumen

Qwen3.5-4B-Ascend-Compact-W8A8 es una conversión cuantizada en formato W8A8 del modelo multimodal Qwen/Qwen3.5-4B, publicada por el usuario Twu31 y orientada específicamente a su despliegue con vLLM-Ascend sobre aceleradores Huawei Ascend. El checkpoint conserva el codificador visual original y la plantilla de chat del modelo base, y está destinado a cargas de trabajo image-text-to-text en una única tarjeta NPU.

La propuesta del autor es reducir el espacio ocupado por los tensores de pesos (5,60 GiB) y la memoria pico en NPU (12,35 GiB en una Ascend 910B2 de 64 GB) frente a otras recetas W8A8 de la comunidad para el mismo modelo base, manteniendo la precisión en tareas cortas. La cuantización emplea escalas simétricas por canal de salida calculadas a partir del máximo absoluto de cada fila y escalas dinámicas de 8 bits para las activaciones, sin necesidad de datos de calibración.

El modelo resulta relevante para equipos que despliegan modelos multimodales de 4B en infraestructura Ascend y necesitan un checkpoint listo para vLLM-Ascend con menor huella de memoria y latencias de respuesta corta competitivas frente a alternativas comunitarias y frente al modelo en BF16.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base Qwen/Qwen3.5-4B, multimodal image-text-to-text) |
| Parametros totales | No disponible (la model card advierte que el recuento de parámetros no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A8 (pesos 8 bits simétricos por canal de salida, activaciones 8 bits con escalas dinámicas) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5,60 GiB de tensores; tamaño del repo 6,0 GB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Qwen3.5-4B en la documentación proporcionada. El checkpoint es una cuantización del modelo original: los pesos se almacenan en 8 bits con escalas simétricas por canal de salida derivadas del máximo absoluto de cada fila, mientras que las activaciones usan escalas dinámicas de 8 bits. Este esquema no requiere datos de calibración, lo que simplifica la reproducibilidad del proceso de conversión.

El export conserva la disposición de embeddings compartidos del modelo original, a diferencia de otros checkpoints W8A8 de la comunidad para el mismo modelo base, que incluyen una cabeza de salida BF16 separada. Esa decisión de diseño explica parte de la diferencia de tamaño de fichero. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y, presumiblemente, multilingüe (idiomas no confirmados en la documentación).
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), con soporte para lectura de texto en imágenes.
- Razonamiento de un solo turno y respuestas cortas; el ejemplo de la model card desactiva el modo de razonamiento (etiquetas think) para generar hasta 32 tokens.
- Capacidad de lectura de tablas y texto pequeño en imágenes, con mejora significativa al reescalar la entrada (de 13/24 aciertos a 640×480 a 24/24 a 960×720 en las 24 tareas de imagen evaluadas).
- No se documenta soporte explícito de tool calling, function calling ni uso como agente multi-paso en la información disponible.
- No se documentan capacidades de audio.

## Casos de uso

- Atención al cliente en infraestructura Ascend: el modelo puede gestionar conversaciones de texto con respuestas cortas y baja latencia (205,27 ms de media en peticiones cortas sobre una Ascend 910B2), adecuado para despliegues en entornos con NPU Huawei donde no hay GPU NVIDIA disponible.
- Lectura de documentos y tablas en imágenes: el checkpoint responde correctamente a preguntas sobre cantidades en tablas (ejemplo incluido en la model card: leer la cantidad de la fila K39) cuando la imagen se reescala a 768-960 px de ancho, útil para digitalización de facturas, inventarios o formularios.
- Asistente multimodal de bajo consumo en edge/NPU: con 12,35 GiB de pico en NPU y 5,60 GiB de tensores, cabe en una única Ascend 910B2 de 64 GB dejando margen para el resto del stack, lo que permite servir varias instancias o compartir la tarjeta con otros servicios.
- Evaluación comparativa de recetas de cuantización: el checkpoint sirve como referencia reproducible para medir el impacto de W8A8 dinámico frente a BF16 y W4A8 en tareas cortas, con métricas de coincidencia de primer token (564/608 frente a BF16) y latencia P95.
- Generación de respuestas breves en pipelines de clasificación o extracción: el modelo produce respuestas de ~4 tokens de media con parada en EOS, adecuado para tareas de extracción de campos o etiquetado donde no se requiere generación larga.
- Prototipado de aplicaciones image-text-to-text en vLLM-Ascend: el repositorio incluye un script `recipe/run_example.py` que facilita la carga local del checkpoint y la generación con prompt de chat, útil para validar integraciones antes de pasar a producción.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones internas del autor sobre tareas cortas, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Checkpoint | Tensores (GiB) | Pico NPU (GiB) | MC /608 | Coincidencia BF16 /608 | Retenido /120 | Respuesta (ms) |
|---|---:|---:|---:|---:|---:|---:|
| Dynamic W8A8 (este modelo) | 5,60 | 12,35 | 438 | 564 | 67 | 205,27 |
| zhourunyu/Qwen3.5-4B-W8A8-Ascend | 7,39 | 13,03 | 428 | 572 | 63 | 216,70 |
| Eco-Tech/Qwen3.5-4B-w8a8 | 8,11 | 13,72 | 438 | 577 | 63 | 205,55 |
| Qwen BF16 | 8,68 | 15,47 | 435 | 608 | 63 | 213,88 |
| Earlier mixed W4A8 | 4,82 | 11,81 | 425 | 497 | 57 | 199,84 |

| Checkpoint | TTFT (ms) | P95 respuesta (ms) | Tokens de salida | Fijo 16 ms | Texto | Imagen |
|---|---:|---:|---:|---:|---:|---:|
| Dynamic W8A8 | 176,20 | 255,83 | 3,94 | 320,78 | 60/96 | 7/24 |
| zhourunyu | 179,90 | 440,86 | 4,84 | 325,77 | 58/96 | 5/24 |
| Eco-Tech | 169,52 | 436,29 | 4,67 | 331,16 | 57/96 | 6/24 |
| Qwen BF16 | 168,25 | 531,50 | 5,39 | 333,72 | 57/96 | 6/24 |
| Earlier mixed W4A8 | 177,96 | 250,51 | 3,27 | 333,23 | 52/96 | 5/24 |

Reducción de latencia frente a referencias en los 120 prompts nuevos: +5,27% frente a zhourunyu (intervalo de confianza al 95% emparejado: [+0,90%, +9,77%]) y +0,14% frente a Eco-Tech (intervalo: [-4,44%, +5,08%]). En los 111 prompts con igual longitud de salida, este modelo tardó un 3,12% más que Eco-Tech.

## Requisitos de hardware

- VRAM/NPU estimada para inferencia: 5,60 GiB de tensores en disco y 12,35 GiB de pico muestreado en NPU sobre Ascend 910B2 de 64 GB.
- GPU/NPU recomendadas: Ascend 910B2 de 64 GB (entorno validado por el autor). No se documenta compatibilidad con GPU NVIDIA.
- Cabe en consumer GPU: no disponible; el checkpoint está orientado a vLLM-Ascend y no se documenta su uso en GPUs de consumo.
- Opciones de despliegue: vLLM-Ascend (backend validado), con script de ejemplo `recipe/run_example.py` para carga local. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 205,27 ms de media en peticiones cortas; TTFT de 176,20 ms; P95 de respuesta de 255,83 ms; 3,94 tokens de salida de media; 320,78 ms en el test fijo de 16 tokens. No se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Twu31/Qwen3.5-4B-Ascend-Compact-W8A8 | 4B (base) | No disponible | Apache 2.0 | Hugging Face | W8A8 dinámico, 5,60 GiB de tensores, 12,35 GiB de pico |
| zhourunyu/Qwen3.5-4B-W8A8-Ascend | 4B (base) | No disponible | No disponible | ModelScope | W8A8, 7,39 GiB de tensores, 13,03 GiB de pico, cabeza BF16 separada |
| Eco-Tech/Qwen3.5-4B-w8a8 | 4B (base) | No disponible | No disponible | ModelScope | W8A8, 8,11 GiB de tensores, 13,72 GiB de pico, cabeza BF16 separada |
| Qwen/Qwen3.5-4B (BF16) | 4B | No disponible | Apache 2.0 | Hugging Face | Modelo base sin cuantizar, 8,68 GiB de tensores, 15,47 GiB de pico |

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; no debe inferirse el tamaño real de pesos ni el consumo de VRAM a partir de él.
- Los benchmarks publicados son evaluaciones internas sobre un conjunto estrecho de tareas cortas (respuestas de ~4 tokens, límite de 32 tokens), no benchmarks estándar; no permiten extrapolar rendimiento en generación larga, razonamiento complejo o código.
- En el conjunto retenido de 120 prompts, este modelo alcanzó el límite de 32 tokens cuatro veces por ejecución; la diferencia de P95 frente a las referencias comunitarias es sensible a este recuento.
- Frente a Eco-Tech, el orden de ejecución alteró qué modelo terminaba antes; en los 111 prompts con igual longitud de salida, este modelo fue un 3,12% más lento.
- La lectura de texto pequeño en imágenes empeora notablemente sin reescalado: 13/24 aciertos a 640×480 frente a 24/24 a 960×720. Si no se pueden redimensionar las entradas, el rendimiento nativo es limitado.
- No se documentan sesgos conocidos, pero al ser una cuantización W8A8 del modelo base, hereda los sesgos de Qwen3.5-4B, no evaluados en la información disponible.
- Riesgo de alucinación: no evaluado en la documentación; las métricas de coincidencia con BF16 (564/608) indican divergencia en la primera token respecto al modelo original en un 7,2% de los casos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B debe verificarse por separado en su propia model card.
- El checkpoint está validado únicamente en vLLM-Ascend sobre Ascend 910B2; no hay evidencia de funcionamiento en otros backends o aceleradores.
- El autor advierte que las pruebas de selección (conjunto de 192 y test de opción múltiple) informaron la elección de candidatos antes de puntuar los 120 prompts retenidos, lo que introduce un posible sesgo de selección.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe más allá de lo que herede el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Twu31/Qwen3.5-4B-Ascend-Compact-W8A8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Referencia zhourunyu/Qwen3.5-4B-W8A8-Ascend: https://modelscope.cn/models/zhourunyu/Qwen3.5-4B-W8A8-Ascend
- Referencia Eco-Tech/Qwen3.5-4B-w8a8: https://modelscope.cn/models/Eco-Tech/Qwen3.5-4B-w8a8
