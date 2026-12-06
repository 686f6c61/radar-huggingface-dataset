# webmp3/Unofficial-Qwen4-25B-A3B-GGUF

## Resumen

Unofficial-Qwen4-25B-A3B-GGUF es una edición compacta no oficial del modelo Qwen4-35B-A3B, publicada por el usuario webmp3 en Hugging Face. No se trata de un lanzamiento del equipo Qwen, sino de un derivado comunitario que reduce selectivamente la capacidad del backbone MoE disperso del modelo original para obtener un artefacto aproximadamente un 30% más pequeño (17,41 GB frente a 24,72 GB en el primer shard), manteniendo el presupuesto de unos 3B de parámetros activos por token.

El modelo conserva la arquitectura híbrida de atención lineal y completa del linaje qwen4exp, el soporte de contexto largo nativo y la compatibilidad con la tabla de búsqueda de tokens y el proyector de visión del modelo base. Se distribuye en formato GGUF cuantizado (UD-Q4_K_XL) y está pensado para su ejecución local en llama.cpp, incluyendo builds Vulkan y CPU, sin necesidad de parámetros de anulación.

Su relevancia radica en que ofrece un compromiso entre tamaño y calidad para despliegues en hardware de consumo: según las comprobaciones locales del autor, la perplejidad en alemán e inglés apenas se degrada (1,9557 frente a 1,8484 del modelo de referencia) mientras que la velocidad de decodificación mejora ligeramente. Es, por tanto, una opción práctica para quienes necesitan un MoE de gran contexto en una GPU de gama alta consumer o en un equipo con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atención híbrida lineal/completa (qwen4exp) |
| Parametros totales | 45.445.182.592 (~45,4B, dato de safetensors del modelo base) |
| Parametros activos | ~3B por token (variante A3B) |
| Longitud de contexto | Contexto largo nativo (valor exacto no disponible); ejemplo de despliegue con `-c 16384` |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (mezcla dinámica unsloth); tabla de tokens en iq4_nl; proyector de visión en F16 |
| Idiomas soportados | Inglés (en), alemán (de), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards numerados + mmproj F16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos dispersa con atención híbrida que combina capas de atención lineal con capas de atención completa, identificada en el ecosistema como qwen4exp. El tronco compacto resultante conserva 40 capas MoE y mantiene el presupuesto de aproximadamente 3B de parámetros activos por token, lo que permite un coste de cómputo por token bajo pese al tamaño total del modelo.

El proceso de construcción de esta edición no oficial consistió en una reducción selectiva de capacidad sobre la cuantización UD-Q4_K_XL del modelo original, seguida de una calibración ligera de pesos tras la compresión sobre prompts multilingües, de código, de uso de herramientas y matemáticos. No se documentan en la información disponible el número de tokens de entrenamiento original, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. El autor ajusta la etiqueta `tokenizer.ggml.pre = "qwen35"` para que las builds actuales de llama.cpp carguen el modelo directamente sin `--override-kv`.

## Capacidades

- Generación de texto conversacional multilingüe en inglés, alemán y chino.
- Razonamiento y matemáticas, con calibración específica sobre prompts matemáticos según el autor.
- Generación de código, con calibración sobre prompts de programación.
- Uso de herramientas (tool use / function calling), mencionado explícitamente en el proceso de calibración.
- Soporte de visión gracias al proyector mmproj-F16 heredado del modelo base.
- Capacidad de contexto largo nativa del linaje qwen4exp.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistente conversacional local multilingüe: el modelo gestiona diálogos multi-turno en inglés, alemán y chino con una ventana de contexto ampliable, adecuado para equipos con memoria unificada que no pueden alojar el modelo de 35B completo.
- Generación de código en estaciones de trabajo: su calibración sobre prompts de programación y su soporte de tool calling permiten integrarlo en asistentes de IDE o pipelines de revisión que se ejecutan en local sin depender de la nube.
- Automatización de agentes con uso de herramientas: el soporte de function calling y el bajo coste por token (3B activos) lo hacen viable para bucles de razonamiento multi-paso en producción con latencias controladas.
- Procesamiento de documentos largos: el contexto largo nativo y la atención híbrida permiten resumir o extraer información de contratos, informes o hilos de correo extensos en una sola pasada.
- Análisis de imágenes con texto: el proyector de visión heredado (mmproj-F16) habilita tareas de descripción, extracción de datos de capturas o moderación visual combinadas con generación de texto.
- Despliegue en hardware de consumo: con 17,41 GB para el primer shard, cabe en GPUs de 24 GB o en sistemas con memoria unificada, lo que permite prototipado y demos sin infraestructura dedicada.
- Servicio de inferencia ligero con llama.cpp: la compatibilidad directa con llama-server y la opción de descargar la tabla de tokens a RAM del sistema facilitan servir el modelo en equipos con VRAM limitada.

## Benchmarks y rendimiento

El autor publica comprobaciones locales ejecutadas con llama.cpp sobre Vulkan en una AMD Radeon 8060S:

| Modelo | Tamano shard 1 | Perplejidad DE/EN (12 chunks, c=512) | Velocidad de decodificacion |
|---|---:|---:|---:|
| Qwen4-35B-A3B-UD-Q4_K_XL (referencia) | 24,72 GB | 1,8484 +/- 0,05304 | ~36,2–48,8 tok/s |
| Unofficial-Qwen4-25B-A3B-Q4_K_XL | 17,41 GB | 1,9557 +/- 0,05956 | ~47,2–49,7 tok/s |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el primer shard ocupa 17,41 GB y el segundo 11,52 GB; para cargar el modelo completo se necesita aproximadamente 29 GB de memoria, aunque la tabla de tokens puede descargarse a RAM del sistema con `-ot "per_layer_token_embd=CPU"` para reducir la huella en GPU.
- GPU recomendadas: tarjetas con 24 GB o más (RTX 4090, RTX 3090, A100 40GB, H100) o sistemas con memoria unificada como el usado por el autor (AMD Radeon 8060S).
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) si se descarga la tabla de tokens a RAM; en GPUs de 16 GB no cabe el modelo completo.
- Opciones de despliegue: llama.cpp (llama-server, builds Vulkan y CPU), con compatibilidad directa sin `--override-kv`; no se documentan otras opciones como vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: según el autor, entre 47,2 y 49,7 tok/s de decodificación en una Radeon 8060S con llama.cpp Vulkan, ligeramente superior al modelo de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad DE/EN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unofficial-Qwen4-25B-A3B (este) | ~45,4B totales, ~3B activos | Largo nativo (valor no disponible) | 1,9557 | Apache 2.0 | GGUF, 2 shards |
| Qwen4-35B-A3B (base) | ~45,4B totales, ~3B activos | Largo nativo (valor no disponible) | 1,8484 | Apache 2.0 | Safetensors y GGUF |
| Unofficial-Qwen4-19B-A3B (variante hermana) | No disponible | No disponible | No disponible | Apache 2.0 | GGUF, 13,39 GB |

## Limitaciones y advertencias

- Modelo no oficial: no es un lanzamiento del equipo Qwen y no cuenta con su validación ni soporte.
- La reducción selectiva de capacidad introduce una degradación medible de calidad (perplejidad de 1,9557 frente a 1,8484 en la referencia), que puede acentuarse en tareas fuera de las usadas para calibración.
- Idiomas limitados a inglés, alemán y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos de lenguaje, sin datos específicos de mitigación en la información disponible.
- Sesgos conocidos: no disponible.
- La licencia Apache 2.0 permite uso comercial, pero al ser un derivado comunitario conviene verificar la trazabilidad de los pesos y las atribuciones del modelo base.
- El despliegue requiere mantener ambos shards en el mismo directorio y pasar el primero a llama-server; el segundo shard (tabla de tokens) no puede omitirse.
- Solo se documenta compatibilidad con llama.cpp; el soporte en otros motores de inferencia no está garantizado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webmp3/Unofficial-Qwen4-25B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones base de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante hermana de 19B: https://huggingface.co/webmp3/Unofficial-Qwen4-19B-A3B-GGUF
