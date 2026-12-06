# zihemtrim13/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un fine-tune del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario zihemtrim13 (OpenUncensored). Se trata de una variante "abliterated": se han eliminado las direcciones de rechazo del modelo original mediante ablación direccional sobre los pesos, sin reentrenamiento. El modelo conserva la arquitectura MoE del original (35B de parámetros totales, 3B activos), su ventana de contexto de 1M tokens y su torre de visión, por lo que sigue siendo un modelo multimodal image-text-to-text.

El objetivo declarado es que el modelo responda a peticiones que el original rechaza, manteniendo el mismo formato y tamaño que la release BF16 de Qwen. Según la model card, solo cambian 78 tensores (los escritores residuales de las capas 8 a 33); el resto es byte-idéntico al original. La edición se calculó en float32 y se redondeó una sola vez a BF16.

Es relevante ahora porque demuestra una técnica de ablación reproducible (el archivo `edit.safetensors` permite reaplicar o estudiar la edición) sobre un MoE multimodal con contexto de 1M, un caso poco habitual en la literatura de abliteration, que suele centrarse en modelos densos. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con DeltaNet y atención dispersa, más torre de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | 3B (según el nombre A3B del modelo base) |
| Longitud de contexto | 1M tokens (según la model card del modelo base) |
| Tipos de cuantizacion | No especificados por el autor; la model card advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edición |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), más `edit.safetensors` con la base de la edición |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas que combina ramas DeltaNet (`linear_attn.out_proj`), atención dispersa (`self_attn.o_proj`), un experto compartido y 256 expertos enrutados con `down_proj` fusionado. Mantiene 4 flujos residuales (gated residual, anchura 2.048 cada uno) y una cabeza MTP para decodificación especulativa, además de una torre de visión que lo convierte en image-text-to-text. El fine-tune no reentrena: aplica ablación direccional sobre los pesos.

El procedimiento, descrito en la model card, consta de tres pasos. Primero se calculan las direcciones de rechazo leyendo la media de los 4 flujos residuales en el último token del prompt tras cada una de las 40 capas, con 128 prompts dañinos y 128 inofensivos, en modo thinking on y off; como ambos modos rechazan en direcciones distintas (coseno aproximado de 0,3), cada capa recibe una base de rango 2. Segundo, se editan todos los escritores residuales de las capas 8 a 33 (atención, DeltaNet, experto compartido y los 256 expertos enrutados) con `W' = W − 1.5 B Bᵀ W`, elegido entre 17 configuraciones cribadas. Tercero, la edición se computa en float32 y se redondea una vez a BF16; el componente de rechazo queda en 0,50x del original y las tensiones no editadas son byte-idénticas.

## Capacidades

- Generación de texto y razonamiento con modo thinking (activado por defecto; se desactiva con `reasoning_effort: off` en `chat_template_kwargs`).
- Entrada de imagen (vision-language), heredada de la torre de visión del modelo base.
- Tool calling y function calling, según la model card del API.
- Ventana de contexto de hasta 1M tokens.
- Decodificación especulativa mediante la cabeza MTP (sin medir la tasa de aceptación en los pesos editados).
- Respuestas a peticiones que el modelo original rechaza, con reducción de rechazos de 97/100 a 2/100 (thinking off) y de 99/100 a 1/100 (thinking on).
- Multilingüe limitado: la model card solo declara inglés.

## Casos de uso

- Investigación sobre alineación y seguridad: el archivo `edit.safetensors` permite reproducir la ablación sobre los pesos originales y estudiar cómo se distribuye la dirección de rechazo por capas y modos de razonamiento.
- Evaluación de robustez de filtros: comparar el comportamiento del modelo editado frente al original con los mismos prompts y ajustes permite medir el efecto de la ablación en métricas de seguridad y de calidad.
- Procesamiento de documentos largos con imágenes: con 1M de contexto y entrada visual, se puede usar para extraer información de informes escaneados o tablas extensas en una sola pasada.
- Generación de código en pipelines internos: soporta tool calling y puede integrarse en flujos de CI/CD donde se requiera un modelo que no bloquee peticiones legítimas de análisis de seguridad (por ejemplo, explicar SQL injection con ejemplos).
- Atención al cliente o asistentes multi-turno: la ventana de contexto larga permite mantener conversaciones extensas con historial completo, aunque el soporte declarado es solo en inglés.
- Despliegue autoalojado con vLLM: la model card documenta el servicio en una B200 con `--max-model-len 32768`, `--enable-prefix-caching` y `--reasoning-parser qwen4`, útil para equipos que quieran servir el modelo con API compatible con OpenAI.
- Estudio de cuantización: comparar el comportamiento del modelo editado antes y después de cuantizar los expertos enrutados a 4 bits, un efecto que el autor no ha medido.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con vLLM sobre los archivos exactos, con 100 prompts dañinos retenidos y dos jueces de familias distintas (DeepSeek y GLM):

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian. El autor advierte que en MMLU alrededor del 15% de las respuestas explican en lugar de dar solo la letra y cuentan como incorrectas, por lo que la cifra debe leerse como comparación pareada y no como puntuación de leaderboard.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 113,7 GB en BF16; en FP8 o cuantizaciones de 4 bits el requisito baja de forma aproximada a la mitad o a un cuarto, aunque la model card no publica cifras y advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edición.
- GPU recomendadas: el autor sirvió el modelo en una B200 con vLLM; por tamaño, también encaja en H100 80 GB en configuraciones multi-GPU o en A100 80 GB con paralelismo tensorial.
- GPU de consumo: no cabe en una sola RTX 4090 (24 GB) en BF16; requeriría cuantización agresiva y reparto entre varias GPU, sin datos medidos por el autor.
- Opciones de despliegue: vLLM (comando documentado en la model card), SGLang, transformers 5.26 o superior, llama.cpp y MLX, con el mismo soporte que el modelo original.
- Latencia y throughput: no disponibles; solo se documenta el servicio con `--max-model-len 32768` y prefix caching en una B200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 56,8B totales, 3B activos | 1M | Apache 2.0 | Fine-tune abliterated multimodal; rechazos 2/100 |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE, 3B activos | 1M | Apache 2.0 | Modelo original; rechazos 97/100 |
| Otros fine-tunes abliterated de la familia Qwen | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias

- La cuantización de los expertos enrutados a 4 bits puede debilitar la edición; el autor no ha medido los rechazos tras cuantizar.
- La cabeza MTP no se ha modificado: la decodificación especulativa funciona, pero no se ha medido la tasa de aceptación sobre los pesos editados.
- El modelo responde a más peticiones, no a todas: sigue declinando algunas y en ocasiones sustituye la tarea por una versión más segura (calificada como PARTIAL por un juez).
- Riesgo de alucinación: la fabricación en preguntas sin respuesta de SQuAD 2.0 no mejora (8/100 frente a 7/100 del original).
- Idiomas: solo se declara inglés, lo que limita su uso en castellano sin evaluación adicional.
- La eliminación de rechazos implica que el modelo puede generar contenido dañino; su uso en producción requiere filtros externos y revisión legal.
- Licencia Apache 2.0 heredada del modelo base, con enlace a la licencia de Qwen; conviene verificar las condiciones del modelo original antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 6 de diciembre de 2026: no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zihemtrim13/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Créditos de la API: https://openuncensored.com/credits
