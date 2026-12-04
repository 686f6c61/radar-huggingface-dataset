# SIXlabdesign/ccvox-qwen3.5-9b

## Resumen

ccvox-qwen3.5-9b es un espejo byte a byte del modelo Qwen3.5-9B convertido a 4 bits para MLX por mlx-community, publicado por SIXlabdesign para su uso en ccVox, una aplicación nativa de dictado para macOS. El modelo original lo desarrolla el equipo Qwen (Alibaba Cloud, Tongyi Lab) y este repositorio no introduce ningún ajuste fino: simplemente redistribuye los pesos cuantizados en formato MLX para su consumo desde mlx-swift-lm en Apple Silicon.

El modelo resuelve un problema muy concreto: reescribir un dictado en el propio Mac antes de insertarlo en la aplicación activa. Cuando el usuario pulsa el atajo de un modo mientras dicta, el modelo pule, traduce u organiza el texto según las instrucciones de ese modo. Se distribuye con licencia Apache 2.0, soporta chino e inglés y ocupa unos 6,0 GB en disco, con un pico de memoria de 5,8 GB medido en un Apple M3.

Es relevante para desarrolladores que quieran integrar reescritura de texto local en aplicaciones macOS sin depender de la nube, y como referencia de cómo un modelo de 9B en 4 bits MLX se comporta en hardware de consumo. No es un modelo entrenado desde cero ni ajustado: es una conversión de pesos con fines de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B; no se detalla en la informacion) |
| Parametros totales | 9B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (cuantización afín, grupos de 64) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), dos shards con índice `model.safetensors.index.json` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Qwen3.5-9B en la documentación proporcionada: no se especifica si es un transformer denso, MoE o híbrido, ni el número de tokens de entrenamiento, la composición del dataset o si hubo RLHF/DPO. Lo único documentado es el proceso de conversión: mlx-community transformó los pesos originales a 4 bits MLX mediante cuantización afín con grupos de 64, y SIXlabdesign replicó esos archivos sin modificarlos (commit `8b2b98c`).

La innovación técnica destacable de este repositorio no está en el modelo sino en su configuración de inferencia dentro de ccVox: decodificación greedy con una penalización de presencia de 1,5 aplicada sobre los últimos 20 tokens, pensada para evitar los bucles típicos del greedy puro sin introducir la variabilidad del sampling. El razonamiento está desactivado (`enable_thinking: false`) y la longitud de respuesta se limita a entre 256 y 4096 tokens, con un máximo de cuatro tokens por carácter del dictado; si la respuesta alcanza ese límite, se descarta y se inserta el dictado original.

## Capacidades

- Generación de texto y reescritura: pulido, reorganización y cambio de tono de un dictado.
- Traducción entre chino e inglés, con mayor precisión que la variante de 4B según las mediciones del autor.
- Procesamiento de texto únicamente: los pesos de visión están presentes en los archivos pero no se utilizan.
- Modo de razonamiento desactivado en el despliegue de ccVox (etiquetas think no empleadas en producción).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a chino e inglés según la model card.

## Casos de uso

- Dictado con reescritura local en macOS: la aplicación captura la voz, transcribe y pasa el texto al modelo, que lo pule antes de insertarlo en la aplicación activa. Es el caso de uso original y el único documentado por el autor.
- Traducción de dictados zh-en en tiempo real: el usuario dicta en un idioma y el modo configurado devuelve el texto en el otro, con la ventaja de que todo ocurre en el dispositivo y sin enviar audio ni texto a servidores externos.
- Organización de notas dictadas: un modo puede reordenar y estructurar ideas sueltas en párrafos coherentes, aprovechando la mayor precisión de organización del 9B frente al 4B.
- Cambio de tono de comunicaciones: reescribir un correo o mensaje dictado en un registro más formal o más cercano, aunque el autor advierte que en reescrituras grandes el modelo añade contenido propio.
- Prototipado de asistentes de escritura offline: integración vía mlx-swift-lm en aplicaciones macOS que necesiten generación de texto local sin conexión.
- Evaluación de modelos MLX en Apple Silicon: servir como referencia de rendimiento y consumo de memoria de un 9B en 4 bits para decidir entre las variantes 2B, 4B y 9B.
- Transcripción y normalización de actas de reunión: pasar el texto bruto de una transcripción por el modelo para obtener un resumen ordenado, siempre que se acepte el límite de tokens de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo aporta mediciones de latencia y memoria en hardware concreto:

| Métrica | Valor medido |
|---|---|
| Hardware de prueba | Apple M3 |
| Latencia (frase corta) | aproximadamente 3 s |
| Comparación con 4B | aproximadamente el doble de lento |
| Memoria pico | 5,8 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 5,8 GB en pico medidos en Apple M3 con la cuantización 4-bit MLX.
- Tamaño en disco: aproximadamente 6,0 GB (dos shards safetensors).
- GPU recomendadas: Apple Silicon (M1, M2, M3 y posteriores) por el uso de MLX; no se documenta soporte para GPU NVIDIA ni CUDA.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple Silicon con al menos 8 GB de memoria unificada; el pico medido de 5,8 GB deja poco margen en configuraciones de 8 GB.
- Opciones de despliegue: mlx-swift-lm (el usado por ccVox) y el ecosistema MLX de Apple; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: aproximadamente 3 s por frase corta en M3; no se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ccvox-qwen3.5-9b (este) | 9B | 4-bit MLX | no disponible | Apache 2.0 | Hugging Face, MLX |
| ccvox-qwen3.5-4b | 4B | 4-bit MLX | no disponible | Apache 2.0 | Hugging Face, MLX |
| ccvox-qwen3.5-2b | 2B | 4-bit MLX | no disponible | Apache 2.0 | Hugging Face, MLX |
| mlx-community/Qwen3.5-9B-4bit | 9B | 4-bit MLX | no disponible | Apache 2.0 | Hugging Face, MLX |

Las tres variantes de ccVox comparten licencia y formato; la diferencia está en tamaño, latencia y calidad de reescritura. El 9B es aproximadamente el doble de lento que el 4B pero traduce y organiza con más precisión, según el autor. El repositorio de mlx-community es la fuente original de los pesos que este modelo replica.

## Limitaciones y advertencias

- Solo texto: aunque los pesos de visión están en los archivos, no se usan; no debe esperarse capacidad multimodal.
- Idiomas limitados a chino e inglés según la model card; el rendimiento en castellano no está documentado.
- En reescrituras grandes, como un cambio de tono, el modelo tiende a añadir contenido propio no presente en el dictado original.
- La decodificación greedy con penalización de presencia es una configuración específica de ccVox; otros usos requerirían ajustar los parámetros de generación.
- Las respuestas que alcanzan el límite de tokens se descartan por completo, lo que puede provocar pérdida de reescrituras en dictados largos.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas en la información disponible.
- Licencia Apache 2.0, compatible con uso comercial, pero el modelo es obra del equipo Qwen y la conversión de mlx-community; este repositorio solo replica los archivos.
- Sin descargas ni valoraciones en el momento de la consulta; no hay evidencia de uso en producción fuera de ccVox.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SIXlabdesign/ccvox-qwen3.5-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Conversión original de mlx-community: https://huggingface.co/mlx-community/Qwen3.5-9B-4bit
- Variante 2B: https://huggingface.co/SIXlabdesign/ccvox-qwen3.5-2b
- Variante 4B: https://huggingface.co/SIXlabdesign/ccvox-qwen3.5-4b
