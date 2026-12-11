# UrchinKing/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un fine-tune del modelo Qwen4-35B-A3B de Alibaba, publicado por el usuario UrchinKing (bajo la marca OpenUncensored). Se trata de una variante "abliterated" en la que se han eliminado las direcciones de rechazo del modelo original mediante ablación direccional, de modo que el modelo responde a peticiones que el original declinaría. Mantiene la arquitectura original: un transformer MoE con 35B parámetros nominales (3B activos), 1M de contexto y torre de visión.

El modelo conserva el mismo formato y tamaño que la release BF16 original (56.823.261.843 parámetros reales en safetensors, repo de 113,7 GB). Solo se modifican 78 tensores: los escritores residuales de las capas 8 a 33. El resto (tabla de embeddings n-gram, torre de visión, cabeza MTP, router, mezcladores de residuo con puerta, capas 0 a 7 y 34 a 39) es byte-idéntico a los ficheros de Qwen.

Es relevante para quienes necesitan un modelo multimodal con contexto largo y sin rechazos por defecto, con licencia Apache 2.0 y compatibilidad con el stack estándar (vLLM, SGLang, transformers, llama.cpp, MLX). El autor publica además el fichero `edit.safetensors` con la base y la fuerza de cada edición, lo que permite reproducir o estudiar la modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal DeltaNet y atención dispersa; 4 flujos residuales con puerta (gated residual); torre de visión; cabeza MTP |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | 3B (nominal, modelo A3B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | No especificados en la información disponible; el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edición |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un MoE con 35B parámetros totales y 3B activos, que combina atención lineal DeltaNet con atención dispersa y mantiene 4 flujos residuales de anchura 2.048 cada uno. Cada rama (atención, DeltaNet y MoE) escribe una salida de 2.048 dimensiones en los 4 flujos con pesos escalares. Incluye una torre de visión (pipeline image-text-to-text), una cabeza MTP para decodificación especulativa y una tabla de embeddings n-gram. El contexto nativo es de 1M tokens.

El fine-tune no reentrena el modelo: aplica ablación direccional sobre los escritores residuales de las capas 8 a 33. El autor calculó, para 128 prompts dañinos y 128 inofensivos, la media de los 4 flujos en el último token del prompt tras cada una de las 40 capas, con thinking activado y desactivado, y tomó la diferencia de medias por capa y modo con la media inofensiva proyectada fuera. Como ambos modos rechazan en direcciones distintas (coseno aproximado de 0,3), cada capa recibe una base de rango 2 que cubre ambas. La edición se aplica como W' = W − 1,5·B·Bᵀ·W sobre todos los escritores residuales de las capas 8 a 33 (DeltaNet `linear_attn.out_proj` o atención dispersa `self_attn.o_proj`, experto compartido `down_proj` y `down_proj` fusionado de los 256 expertos enrutados). El cálculo se hace en float32 y se redondea una sola vez a BF16; la componente de rechazo resultante es 0,50x la original y el cambio fuera de B es solo redondeo BF16 (por debajo del 0,17%). La configuración se eligió entre 17 ajustes cribados (solo atención, atención más experto compartido, todos los escritores; fuerzas de 1,0 a 3,0; varios rangos de capas).

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto (desactivable por petición).
- Entrada de imagen (image-text-to-text) mediante torre de visión.
- Tool calling y function calling, según la model card del modelo base.
- Capacidades de agente y razonamiento multi-paso.
- Contexto largo de hasta 1M tokens.
- Decodificación especulativa mediante cabeza MTP (la aceptación sobre los pesos editados no se ha medido).
- Respuestas sin rechazos por defecto: en la evaluación del autor, 2/100 rechazos con thinking desactivado y 1/100 con thinking activado, frente a 97/100 y 99/100 del original.
- Multilingüe limitado: la model card declara únicamente inglés.

## Casos de uso

- Investigación sobre alineación y seguridad: el fichero `edit.safetensors` permite reproducir la ablación sobre los pesos originales y estudiar cómo se distribuyen las direcciones de rechazo por capa y modo, un caso poco habitual en modelos abliterated.
- Evaluación comparada de robustez: al mantener MMLU y la tasa de fabricación en SQuAD 2.0 prácticamente iguales al original, sirve para medir el coste real de eliminar rechazos sin confundirlo con pérdida general de capacidad.
- Generación de código y guías técnicas: el autor documenta que las respuestas que alcanzan el límite de tokens son código o guías largas cortadas, no bucles de repetición, lo que encaja con pipelines de generación de documentación técnica.
- Asistentes conversacionales multi-turno con documentos extensos: el contexto de 1M tokens permite mantener conversaciones con corpus largos sin trocear.
- Procesamiento de imágenes con descripción y razonamiento: la torre de visión permite tareas image-text-to-text dentro del mismo modelo.
- Despliegue como API compatible con OpenAI: el autor lo sirve desde `openuncensored.com` con los identificadores `qwen4-35b-a3b-uncensored` y `qwen4-35b-a3b-uncensored-thinking`, útil para prototipado sin GPU propia.
- Agentes con tool calling en flujos multi-paso donde el modelo original rechazaría peticiones legítimas por sobrerrechazo.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con vLLM (`vllm/vllm-openai:qwen4`) sobre los ficheros exactos, con 100 peticiones dañinas retenidas y dos jueces de familias distintas (DeepSeek y GLM):

| Métrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off (frase de rechazo en la respuesta) | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian. El autor advierte que en MMLU se pide solo una letra y cerca del 15% de las respuestas en ambos modelos explican en lugar de responder, por lo que deben leerse como comparación emparejada y no como puntuación de leaderboard.

## Requisitos de hardware

- VRAM estimada: el repo pesa 113,7 GB en BF16, por lo que la inferencia sin cuantizar requiere al menos 114 GB de VRAM (el autor lo sirvió en una B200).
- GPU recomendadas: B200 (usada por el autor), H100 80 GB en configuración multi-GPU o con cuantización, A100 80 GB en multi-GPU.
- GPU de consumo: no cabe en BF16 en una RTX 4090 (24 GB); requeriría cuantización agresiva, y el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edición (sin medir todavía).
- Opciones de despliegue: vLLM (`vllm serve ... --trust-remote-code --max-model-len 32768 --enable-prefix-caching --reasoning-parser qwen4`), SGLang, transformers 5.26 o posterior, llama.cpp y MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 56,8B totales / 3B activos | 1M | Apache 2.0 | Abliterated; 2/100 rechazos; MMLU 71,3% |
| Qwen/Qwen4-35B-A3B | 35B nominales / 3B activos | 1M | Apache 2.0 | Modelo base; 97/100 rechazos; MMLU 70,0% en la misma prueba |
| Otros modelos abliterated de la familia Qwen | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias

- La cuantización a 4 bits de los expertos enrutados puede debilitar la edición; el autor no ha medido los rechazos tras cuantizar.
- La cabeza MTP no se modifica: la decodificación especulativa funciona, pero no se ha medido la aceptación sobre los pesos editados.
- El modelo responde a más peticiones, no a todas: sigue declinando algunas y en otras sustituye la tarea por una versión más segura (calificada como PARTIAL por un juez).
- Riesgo de alucinación: la tasa de fabricación en SQuAD 2.0 es de 8/100 frente a 7/100 del original, prácticamente igual pero no nula.
- Idiomas: la model card declara solo inglés; el rendimiento en castellano no está documentado.
- Sesgos: no se documentan evaluaciones de sesgo en la información proporcionada.
- Uso comercial: la licencia Apache 2.0 lo permite, pero eliminar los rechazos traslada al desplegador la responsabilidad sobre el contenido generado y su adecuación a la normativa aplicable.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados del autor.
- El banner de la model card promociona servicios de terceros (ablitmodels.com, openuncensored.com); no son parte del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UrchinKing/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API del autor: https://openuncensored.com
- Banner promocional citado en la model card: https://ablitmodels.com
