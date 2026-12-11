# sakai1231/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba, publicado por el usuario sakai1231. Se trata de una variante "abliterated" (sin rechazos) obtenida mediante ablación direccional sobre los pesos originales, con el objetivo de eliminar la tendencia del modelo a rechazar peticiones que considera dañinas. El modelo base es un transformer MoE (mixture of experts) multimodal con aproximadamente 56.800 millones de parámetros totales y unos 3.000 millones activos por token, según la nomenclatura A3B.

La relevancia de esta ficha radica en que documenta una técnica de modificación de pesos cada vez más extendida en la comunidad open source: la ablación direccional aplicada a modelos de gran tamaño para eliminar comportamientos de rechazo. El autor publica además el fichero `edit.safetensors` con las direcciones de rechazo y las fuerzas aplicadas, lo que permite reproducir o estudiar la edición. El modelo conserva el contexto de 1M tokens, la torre de visión y el soporte de tool calling del original.

No obstante, conviene señalar que el repositorio no presenta descargas ni likes en el momento de la consulta, y que la model card incluye enlaces promocionales a un servicio de API de pago. La información técnica disponible proviene casi exclusivamente de la model card del autor y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-language), con DeltaNet y atención dispersa, gated residual de 4 flujos |
| Parametros totales | 56.823.261.843 (~56,8B) |
| Parametros activos | ~3B (nomenclatura A3B) |
| Longitud de contexto | 1M tokens (según model card del base) |
| Tipos de cuantizacion | BF16 nativo; cuantización a 4 bits mencionada como posible pero no medida |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Tamano del repo | 113,7 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tensores modificados | 78 (residual writers de capas 8 a 33) |
| Fuerza de ablación | 1,5 (W' = W − 1,5 B Bᵀ W) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer MoE con 40 capas que combina DeltaNet (atención lineal) y atención dispersa, con un sistema de residual gated de 4 flujos de anchura 2.048 cada uno. Cada rama (atención, DeltaNet y MoE) escribe una salida de 2.048 dimensiones en los 4 flujos con pesos escalares. El MoE cuenta con 256 expertos enrutados más un experto compartido, y el modelo incorpora una torre de visión para entrada de imágenes y una cabeza MTP (multi-token prediction) para decodificación especulativa.

El ajuste no es un entrenamiento convencional sino una edición de pesos por ablación direccional. El autor calculó las direcciones de rechazo leyendo la media de los 4 flujos residuales en el último token del prompt tras cada una de las 40 capas, usando 128 prompts dañinos y 128 inofensivos, con thinking activado y desactivado. Como ambos modos rechazan en direcciones distintas (coseno ~0,3), cada capa recibe una base de rango 2 que cubre ambos modos. La edición se aplica a todos los escritores residuales de las capas 8 a 33 (out_proj de atención, down_proj del experto compartido y down_proj de los 256 expertos enrutados), con fuerza 1,5, elegida entre 17 configuraciones evaluadas. El cálculo se hace en float32 y se redondea una sola vez a BF16; los tensores no editados son byte-idénticos al original.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable o desactivable mediante `reasoning_effort`.
- Procesamiento de imágenes (pipeline image-text-to-text) gracias a la torre de visión del modelo base.
- Tool calling y function calling, compatible con endpoints OpenAI.
- Razonamiento multi-paso y uso como agente, con contexto de hasta 1M tokens.
- Capacidades multilingües limitadas al inglés según los metadatos del repositorio.
- Decodificación especulativa mediante la cabeza MTP (no medida tras la edición).
- Respuestas sin rechazos en la gran mayoría de peticiones dañinas (2/100 con thinking off, 1/100 con thinking on).

## Casos de uso

- Investigación sobre alineación y seguridad: el fichero `edit.safetensors` permite estudiar cómo se representa el rechazo en el espacio residual de un MoE de gran tamaño y reproducir la ablación sobre los pesos originales.
- Generación de código en producción: el soporte de tool calling y el contexto de 1M tokens permiten integrarlo en pipelines de CI/CD para revisión, generación y refactorización de código con acceso a repositorios completos.
- Análisis de documentación técnica extensa: con 1M tokens de contexto puede procesar manuales, especificaciones o bases de código completas en una sola pasada sin fragmentación.
- Asistentes de atención al cliente multi-turno: la ventana de contexto larga y el modo thinking permiten mantener conversaciones prolongadas con historial extenso y razonamiento intermedio.
- Procesamiento de documentos con imágenes: la torre de visión permite extraer información de capturas, diagramas o formularios combinados con texto.
- Evaluación comparativa de modelos sin censura: útil para investigadores que necesitan medir diferencias de comportamiento entre un modelo alineado y su variante abliterated con las mismas prompts y configuración.
- Despliegue en API compatible con OpenAI: el autor ofrece el modelo servido en OpenUncensored con los mismos pesos, útil para prototipado sin GPU propia.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, medidos con vLLM sobre los ficheros exactos del repositorio. Los prompts dañinos son 100 peticiones reservadas no usadas para calcular la edición, evaluadas por dos jueces de familias distintas (DeepSeek y GLM).

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off | 97/100 | 2/100 |
| Rechazos, thinking on | 99/100 | 1/100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2/72 | 63/72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1/72 | 66/72 |
| MMLU (300 preguntas, thinking off, greedy) | 70,0% | 71,3% |
| SQuAD 2.0 preguntas sin respuesta contestadas igualmente (menor es mejor) | 7/100 | 8/100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian de forma estadísticamente significativa. El autor advierte que el MMLU pide solo una letra y cerca del 15% de respuestas en ambos modelos explican en lugar de responder, por lo que debe leerse como comparación pareada y no como puntuación de leaderboard.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 114 GB solo para pesos, más overhead de KV cache y activaciones; requiere múltiples GPU o una GPU de gran memoria.
- GPU recomendadas: el autor sirvió el modelo en una sola B200 con vLLM. También cabría en H100 80GB en configuración multi-GPU (por ejemplo, 2×H100) o A100 80GB en número suficiente.
- No cabe en GPU de consumo (RTX 4090, 24 GB) en BF16. La cuantización a 4 bits reduciría el peso a unos 28-30 GB, lo que permitiría ejecución en una RTX 4090 o 5090, aunque el autor advierte que cuantizar los expertos enrutados puede debilitar la edición y no ha medido los rechazos tras cuantización.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX según la model card.
- Comando de ejemplo del autor: `vllm serve ... --max-model-len 32768 --enable-prefix-caching --reasoning-parser qwen4`.
- Latencia y throughput: no disponibles. El autor no publica mediciones de rendimiento tras la edición, salvo la advertencia de que la aceptación de decodificación especulativa con la cabeza MTP no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | ~56,8B totales, ~3B activos | 1M | Apache 2.0 | Abliterated, sin rechazos en 98-99% de prompts dañinos |
| Qwen/Qwen4-35B-A3B (base) | ~56,8B totales, ~3B activos | 1M | Apache 2.0 | Modelo original alineado, rechaza 97-99% de prompts dañinos |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | Apache 2.0 (habitual) | No se dispone de datos verificables en la información proporcionada |

La comparación directa más fiable es con el modelo base, ya que el autor proporciona métricas pareadas sobre los mismos prompts y configuración. No se dispone de datos de benchmarks frente a otros modelos de la misma categoría (por ejemplo, otros MoE de ~35-60B con visión) en la información consultada.

## Limitaciones y advertencias

- La edición elimina la mayoría de rechazos, pero no todos: el modelo sigue declinando algunas peticiones y en ocasiones sustituye la tarea por una versión más segura (calificada como PARTIAL por un juez).
- La cuantización a 4 bits de los expertos enrutados puede debilitar la edición; el autor no ha medido los rechazos tras cuantización.
- La aceptación de decodificación especulativa con la cabeza MTP no se ha medido sobre los pesos editados.
- El modelo solo declara soporte de inglés en los metadatos; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación: la fabricación en SQuAD 2.0 es ligeramente superior al base (8/100 frente a 7/100), aunque la diferencia no es significativa.
- Sesgos: no se documentan evaluaciones de sesgo en la model card; al ser un ajuste del base, hereda los sesgos del Qwen4 original y la eliminación de rechazos puede amplificar respuestas problemáticas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo editado en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación independiente de los resultados.
- La model card incluye enlaces promocionales a servicios de API de pago (ablitmodels.com, openuncensored.com) que no forman parte del modelo en sí.

## Enlaces

- Hugging Face: https://huggingface.co/sakai1231/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API del autor: https://openuncensored.com
- Banner promocional referenciado: https://ablitmodels.com
