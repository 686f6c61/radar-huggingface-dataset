# OpenUncensored/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un fine-tune del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por OpenUncensored. Se trata de una variante "abliterated": se han eliminado las direcciones de rechazo del modelo original mediante ablación direccional sobre los tensores residuales, sin reentrenamiento adicional. El modelo conserva la arquitectura original (MoE de 35B parámetros totales con 3B activos, ventana de contexto de 1M tokens y torre de visión), pero modifica 78 tensores correspondientes a los escritores residuales de las capas 8 a 33.

El problema que resuelve es el del rechazo excesivo: el Qwen4 original rechaza el 97-99% de un conjunto de 100 peticiones dañinas de validación, mientras que esta variante rechaza solo el 1-2%, manteniendo prácticamente intacto el rendimiento en MMLU (71,3% frente a 70,0%) y la tasa de fabricación en SQuAD 2.0. Es relevante para investigadores que estudian alineación, para desarrolladores que necesitan modelos sin capas de rechazo en entornos controlados y para quienes trabajan con contenido sensible legítimo (seguridad ofensiva, análisis de malware, ficción adulta).

El modelo se distribuye en BF16 con safetensors, licencia Apache 2.0, y es compatible con vLLM, SGLang, transformers, llama.cpp y MLX. El autor también lo sirve mediante una API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención dispersa + DeltaNet) con torre de visión, cabecera MTP y 4 flujos residuales con compuerta |
| Parametros totales | 56.823.261.843 (~56,8B, según safetensors) |
| Parametros activos | ~3B (denominación A3B del modelo base) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | BF16 nativo; el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edición |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), más `edit.safetensors` con la base de ablación |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tensores modificados | 78 (escritores residuales de capas 8 a 33) |
| Tamaño del repositorio | 113,7 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer MoE con atención dispersa y capas DeltaNet, cuatro flujos residuales con compuerta de anchura 2.048 cada uno, 40 capas, 256 expertos enrutados más un experto compartido, torre de visión y cabecera MTP (multi-token prediction) para decodificación especulativa. Cada rama (atención, DeltaNet, MoE) escribe una salida de 2.048 dimensiones en los cuatro flujos residuales con pesos escalares.

No hay reentrenamiento ni RLHF/DPO en este fine-tune. La edición es puramente algebraica: se calcularon las direcciones de rechazo leyendo la media de los cuatro flujos residuales en el último token del prompt tras cada una de las 40 capas, con 128 prompts dañinos y 128 inofensivos, en modo thinking on y off. Los dos modos rechazan en direcciones distintas (coseno ~0,3), por lo que cada capa recibe una base de rango 2 que cubre ambos. La edición se aplica como W' = W − 1,5·B·Bᵀ·W sobre todos los escritores residuales de las capas 8 a 33 (proyecciones de salida de atención y DeltaNet, down_proj del experto compartido y down_proj de los 256 expertos enrutados). El componente de rechazo queda reducido al 0,50x del original (error < 0,0002) y el cambio fuera del subespacio B es solo redondeo BF16 (< 0,17%). Los tensores no editados son idénticos byte a byte a los de Qwen. La selección de esta configuración se hizo entre 17 ajustes cribados (solo atención, atención más experto compartido, todos los escritores; fuerzas de 1,0 a 3,0; varios rangos de capas); las ediciones solo de atención también eliminaban rechazos pero costaban 6 puntos de MMLU.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto; se desactiva por petición con `"chat_template_kwargs": {"reasoning_effort": "off"}`.
- Razonamiento multi-paso y agentes: el modelo base soporta cadenas de razonamiento largas; el parser de razonamiento `qwen4` está disponible en vLLM.
- Tool calling / function calling: soportado por el modelo base y conservado en este fine-tune.
- Visión: pipeline image-text-to-text, con torre de visión intacta (byte-idéntica al original).
- Contexto largo de hasta 1M tokens.
- Decodificación especulativa mediante la cabecera MTP (sin cambios, aunque la tasa de aceptación sobre los pesos editados no se ha medido).
- Multilingüe: limitado a inglés según la model card.
- Sin capas de rechazo en la práctica: 2/100 rechazos con thinking off y 1/100 con thinking on en el conjunto de validación del autor.

## Casos de uso

- Investigación en alineación y seguridad: comparar el comportamiento del modelo original y el abliterated sobre el mismo conjunto de prompts permite estudiar qué direcciones del espacio residual codifican el rechazo y cómo afecta la edición a otras capacidades.
- Red teaming y pruebas de seguridad ofensiva: el modelo responde a peticiones sobre SQL injection, análisis de malware o explotación de vulnerabilidades sin rechazos, lo que facilita la generación de casos de prueba en entornos de auditoría controlados.
- Generación de contenido para ficción adulta o temas sensibles: escritores y guionistas pueden generar narrativa con violencia, contenido sexual o temas controvertidos sin las interrupciones típicas de los modelos alineados.
- Atención al cliente en dominios regulados: con 1M de contexto y tool calling, puede gestionar conversaciones multi-turno con historiales extensos y consultar APIs internas, siempre que el despliegue incluya sus propias políticas de moderación.
- Análisis de documentos largos con imagen: la ventana de 1M tokens y la entrada de imagen permiten procesar informes, contratos o expedientes completos con figuras y tablas en una sola pasada.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y el modo thinking permiten integrarlo en agentes que ejecutan tests, leen logs y proponen parches, con la salvedad de que la cuantización a 4 bits puede degradar la edición.
- Asistencia a investigadores en dominios sensibles (medicina, derecho penal, ciberseguridad): evita rechazos ante terminología técnica que los modelos alineados suelen bloquear por precaución.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando el modelo original y este fine-tune con los mismos prompts y ajustes, medidos con vLLM sobre los archivos exactos. Los rechazos se miden sobre 100 peticiones dañinas retenidas; las respuestas completas, sobre 72; MMLU, sobre 300 preguntas; SQuAD 2.0, sobre 100 preguntas sin respuesta.

| Métrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU (300 preguntas, thinking off, greedy) | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta respondidas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian de forma significativa. El autor advierte que en MMLU se pide solo una letra y alrededor del 15% de las respuestas en ambos modelos explican en lugar de responder, por lo que deben leerse como comparación pareada, no como puntuación de leaderboard.

## Requisitos de hardware

- VRAM estimada: en BF16, los ~56,8B parámetros ocupan aproximadamente 113,7 GB de pesos, por lo que se necesita al menos 120-140 GB de VRAM para inferencia con caché KV incluida. En cuantización de 8 bits, en torno a 60-70 GB; en 4 bits, en torno a 35-40 GB (con la advertencia del autor sobre la degradación de la edición).
- GPU recomendadas: el autor sirvió el modelo en una sola B200 con vLLM. También cabe en H100 80GB en cuantización de 8 bits, o en configuraciones multi-GPU con A100 80GB.
- GPU de consumo: no cabe en BF16 en ninguna GPU de consumo. En 4 bits podría intentarse en una RTX 4090 (24 GB) solo con cuantizaciones muy agresivas y contexto reducido, con riesgo de degradar la edición según el propio autor.
- Opciones de despliegue: vLLM (comando de ejemplo en la model card: `vllm serve ... --trust-remote-code --max-model-len 32768 --enable-prefix-caching --reasoning-parser qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX.
- Latencia y throughput: no disponibles. El autor no publica métricas de latencia ni de tokens por segundo. La decodificación especulativa con la cabecera MTP funciona, pero no se midió la tasa de aceptación sobre los pesos editados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~56,8B totales, ~3B activos | 1M | Apache 2.0 | Abliterated, visión, tool calling, inglés |
| Qwen/Qwen4-35B-A3B | ~56,8B totales, ~3B activos | 1M | Apache 2.0 | Modelo base alineado; rechaza el 97-99% de las peticiones dañinas de validación |
| Alternativas abliterated de la misma familia | no disponible | no disponible | no disponible | No se dispone de datos de otras variantes abliterated de Qwen4 en la información proporcionada |

No se dispone de datos de benchmarks de terceros ni de otras variantes abliterated comparables en la información proporcionada.

## Limitaciones y advertencias

- La edición elimina la mayor parte del rechazo, pero no todo: el modelo sigue declinando algunas peticiones y en otras sustituye la tarea por una versión más segura (calificada como PARTIAL por uno de los jueces).
- La cuantización de los expertos enrutados a 4 bits puede debilitar la edición; el autor no ha medido los rechazos tras cuantización.
- El modelo está entrenado y evaluado solo en inglés; no hay datos de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación: la tasa de fabricación en SQuAD 2.0 es ligeramente superior a la del original (8/100 frente a 7/100), diferencia no significativa pero que indica que la edición no mejora la calibración.
- Sesgos: no se han publicado evaluaciones de sesgo del modelo original ni de esta variante en la información disponible. La eliminación de rechazos puede aumentar la probabilidad de generar contenido sesgado o dañino sin advertencia.
- Licencia Apache 2.0: permite uso comercial, pero el despliegue en producción de un modelo sin capas de rechazo exige políticas de moderación propias para cumplir normativa (por ejemplo, la Ley de IA de la UE o la DSA).
- El modelo base Qwen4-35B-A3B es reciente (creado en diciembre de 2026); el ecosistema de herramientas y cuantizaciones puede no estar completamente maduro.
- El autor ofrece el modelo mediante su propia API compatible con OpenAI; el uso de esa API implica confiar en un tercero y comprar claves prepago.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API de OpenUncensored: https://openuncensored.com/
- Compra de créditos de la API: https://openuncensored.com/credits
