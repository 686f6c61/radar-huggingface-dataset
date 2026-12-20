# Sadi0101/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo Qwen/Qwen4-35B-A3B, un transformer MoE multimodal (texto e imagen) de 35.000 millones de parámetros totales con 3.000 millones activos por token y una ventana de contexto de hasta 1 millón de tokens. Lo publica el usuario Sadi0101 (bajo la marca OpenUncensored) aplicando una técnica de ablación direccional sobre los pesos originales para eliminar las direcciones de rechazo aprendidas durante el alineamiento del modelo base.

El resultado es un modelo con el mismo formato y tamaño que la release BF16 original, en el que solo cambian 78 tensores (los escritores residuales de las capas 8 a 33), mientras que el resto de componentes —tabla de embeddings n-gram, torre de visión, cabeza MTP, router, mixers de residual con compuerta, capas 0 a 7 y 34 a 39— permanece byte a byte idéntico al modelo de Qwen. La motivación es disponer de un modelo de razonamiento y visión de gran contexto sin las negativas sistemáticas del modelo alineado, manteniendo el rendimiento general (MMLU prácticamente sin cambios: 70,0 % frente a 71,3 %).

Es relevante ahora porque demuestra que es posible editar quirúrgicamente un MoE multimodal de última generación sin reentrenar, preservando capacidades de visión, tool calling y razonamiento, y porque ofrece una alternativa con licencia Apache 2.0 y despliegue compatible con vLLM, SGLang, llama.cpp y MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con 4 flujos residuales con compuerta, DeltaNet y atención dispersa, cabeza MTP |
| Parametros totales | 56.823.261.843 (según metadatos del Hub); 35B en la denominación del modelo base |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 1M tokens (según model card); ejemplo de servicio con `--max-model-len 32768` |
| Tipos de cuantizacion | No disponible (el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edición) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), tamaño del repo 113,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas que mantiene 4 flujos residuales (gated residual, anchura 2.048 cada uno). Cada rama de atención, DeltaNet y MoE escribe una salida de 2.048 dimensiones en los 4 flujos con pesos escalares. Incluye además una torre de visión, una tabla de embeddings n-gram y una cabeza MTP (multi-token prediction) para decodificación especulativa. El modelo es multimodal (entrada de imagen y texto) y razona por defecto mediante etiquetas think.

El ajuste no es un fine-tuning clásico con datos: es una ablación direccional. El autor leyó la media de los 4 flujos residuales en el último token del prompt tras cada una de las 40 capas, para 128 prompts dañinos y 128 inofensivos, con razonamiento activado y desactivado, y calculó la diferencia de medias por capa y modo proyectando fuera la media de los inofensivos. Como ambos modos rechazan en direcciones distintas (coseno ≈ 0,3), cada capa recibe una base de rango 2 `B`. Se editaron todos los escritores residuales de las capas 8 a 33 (proyecciones de salida de DeltaNet y atención dispersa, `down_proj` del experto compartido y `down_proj` fusionado de los 256 expertos enrutados) con la fórmula `W' = W − 1.5 B Bᵀ W`, elegida entre 17 configuraciones evaluadas. La edición se calculó en float32 y se redondeó una vez a BF16; el componente de rechazo queda en 0,50x del original y el cambio fuera de `B` es solo redondeo BF16 (menos del 0,17 %). El archivo `edit.safetensors` contiene `B` y la fuerza aplicada por tensor para poder reproducir o estudiar la edición.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking configurable (`reasoning_effort`: off, low, high, xhigh).
- Entrada de imagen y texto (pipeline image-text-to-text) mediante torre de visión.
- Contexto largo de hasta 1M tokens.
- Tool calling y function calling (según la model card, el servicio expone tool calling).
- Soporte de agentes y razonamiento multi-paso.
- Decodificación especulativa mediante cabeza MTP (no medida en los pesos editados).
- Capacidad multilingüe limitada al inglés según los metadatos.
- Respuestas a solicitudes que el modelo base rechazaba: las negativas bajan de 97/100 a 2/100 con thinking off y de 99/100 a 1/100 con thinking on.

## Casos de uso

- Investigación de seguridad y alineamiento: el modelo permite estudiar cómo se codifican las direcciones de rechazo en un MoE multimodal y validar técnicas de ablación direccional comparando con el modelo original usando `edit.safetensors`.
- Asistencia en análisis de seguridad ofensiva autorizada: el modelo responde a preguntas técnicas sobre vectores de ataque (por ejemplo, explicar inyección SQL con ejemplo) sin negativas sistemáticas, útil en entornos de pentesting con autorización.
- Atención al cliente y soporte técnico multi-turno: la ventana de hasta 1M tokens permite mantener conversaciones largas con historial extenso y documentos adjuntos, y el soporte de tool calling facilita la integración con sistemas de ticketing.
- Generación y revisión de código en pipelines de CI/CD: con tool calling y razonamiento configurable, puede integrarse en flujos de revisión de código o generación de parches, eligiendo thinking off para baja latencia y thinking on para tareas complejas.
- Análisis de documentos con imágenes: al aceptar entrada de imagen y texto, sirve para extraer información de capturas, diagramas o documentos escaneados dentro de flujos de automatización.
- Generación de guiones y documentación técnica sin restricciones de contenido: útil para redactar material formativo sobre temas sensibles (seguridad, medicina, derecho) donde el modelo alineado tiende a negarse.
- Despliegue como API compatible con OpenAI: el autor lo sirve en una B200 con vLLM y ofrece una API gestionada (OpenUncensored) con los mismos pesos, útil para prototipado sin GPU propia.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos con vLLM sobre estos mismos archivos, con dos jueces de familias distintas (DeepSeek y GLM):

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off (frase de rechazo en la respuesta) | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0 % | 71,3 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian. El autor advierte que la MMLU pide solo una letra y aproximadamente el 15 % de las respuestas en ambos modelos explican en lugar de responder, por lo que debe leerse como comparación pareada y no como puntuación de leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 56.823 millones de parámetros en BF16 el peso ronda los 113,7 GB, por lo que se necesita al menos una GPU de 192 GB (B200) o varias GPUs para servirlo en BF16.
- GPU recomendadas: el autor lo sirvió en una única B200 con vLLM; para BF16 completo se requieren GPUs de clase H100/B200 o configuraciones multi-GPU. No se han publicado requisitos para cuantizaciones.
- Cabe en consumer GPU: no en BF16. No hay datos publicados de cuantización a 4 bits ni de rendimiento en RTX 4090; el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edición.
- Opciones de despliegue: vLLM (`vllm/vllm-openai:qwen4`), SGLang, transformers (5.26 o posterior), llama.cpp y MLX, según la model card. Comando de ejemplo: `vllm serve OpenUncensored/Qwen4-35B-A3B-Uncensored --trust-remote-code --max-model-len 32768 --enable-prefix-caching --reasoning-parser qwen4`.
- Latencia y throughput: no disponibles. La decodificación especulativa con la cabeza MTP funciona, pero la tasa de aceptación en los pesos editados no se ha medido.
- Alternativa sin GPU: API gestionada de OpenUncensored compatible con OpenAI (`qwen4-35b-a3b-uncensored` y `qwen4-35b-a3b-uncensored-thinking`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (thinking off) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4 35B A3B Uncensored (este) | 35B MoE, 3B activos | Hasta 1M | 2 / 100 | Apache 2.0 | Hugging Face y API OpenUncensored |
| Qwen/Qwen4-35B-A3B | 35B MoE, 3B activos | Hasta 1M | 97 / 100 | Apache 2.0 | Hugging Face |
| Otros modelos abliterados de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa más relevante es con el modelo base Qwen/Qwen4-35B-A3B: misma arquitectura, mismo tamaño, mismo contexto y misma licencia, con la diferencia de la eliminación de rechazos y un rendimiento en MMLU equivalente dentro del margen de error.

## Limitaciones y advertencias

- El modelo responde a más solicitudes, pero no a todas: sigue declinando algunas y en ocasiones sustituye la tarea por una versión más segura (calificada como PARTIAL por uno de los jueces).
- Riesgo de alucinación: la fabricación en preguntas sin respuesta de SQuAD 2.0 es ligeramente superior (8/100 frente a 7/100), aunque la diferencia no es significativa.
- La cuantización a 4 bits de los expertos enrutados puede debilitar la edición; el autor no ha medido rechazos tras cuantizar.
- La tasa de aceptación de la decodificación especulativa con la cabeza MTP no se ha medido en los pesos editados.
- Idiomas: solo inglés según los metadatos; no hay datos de rendimiento en castellano.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda las limitaciones del modelo base de Qwen y no incluye garantías sobre usos sensibles.
- El modelo está diseñado explícitamente para eliminar barreras de seguridad; su uso en producción debe evaluarse frente a políticas de contenido y requisitos regulatorios aplicables.
- El repo tiene 10 descargas y 0 likes en el momento de la consulta; es un ajuste reciente (creado el 2026-12-20) sin validación independiente más allá de los benchmarks del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Sadi0101/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Créditos de la API: https://openuncensored.com/credits
