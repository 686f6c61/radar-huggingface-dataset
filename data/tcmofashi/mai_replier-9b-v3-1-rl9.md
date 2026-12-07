# tcmofashi/mai_replier-9b-v3.1-rl9

## Resumen

mai_replier-9b-v3.1-rl9 es un ajuste fino (fine-tune) completo del modelo multimodal Qwen3.5-9B de Alibaba, desarrollado por el usuario tcmofashi. Está especializado en generar respuestas cortas y naturales para chats de grupo en chino, concretamente para el ecosistema de grupos de QQ. El modelo se presenta como un "replier" (respondedor) de estilo retro, pensado para insertarse en un flujo conversacional ya existente y producir una única intervención breve y con gancho.

Con 9.409.813.744 parámetros y pesos completos en BF16 (18,82 GB), hereda la arquitectura `Qwen3_5ForConditionalGeneration` del modelo base: 24 capas GDN (Gated DeltaNet) más 8 capas de atención completa, y un vocabulario de 248.320 tokens. Incorpora el módulo visual del modelo base, por lo que acepta entradas de imagen y texto intercaladas, algo relevante para grupos donde se comparten imágenes y stickers.

Su relevancia actual reside en la especialización vertical: frente a modelos generalistas que requieren prompts largos para adoptar un tono concreto, este ajuste está entrenado explícitamente para el formato de doble mensaje (system con personaje, user con contexto completo del grupo), sin cadena de pensamiento y con parámetros de muestreo afinados para respuestas de hasta 256 tokens. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (24 capas GDN + 8 capas Full Attention) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-model-len 16384`) |
| Tipos de cuantizacion | BF16 (pesos publicados); cuantizaciones GGUF/AWQ no publicadas oficialmente |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un único `model.safetensors`, BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer híbrido que combina 24 capas GDN (Gated DeltaNet, un mecanismo de atención lineal con estado recurrente) con 8 capas de atención completa. Esta mezcla busca reducir el coste computacional en contextos largos manteniendo la capacidad de recuperación exacta de información. El vocabulario de 248.320 tokens y el módulo de visión del modelo base se conservan íntegros.

El ajuste fino se orienta a la tarea de respuesta en grupo: el autor describe tres variantes de la misma familia (rl4, rl9 y v3.2-cot-rl2) con estilos y modos de razonamiento distintos. Esta versión (rl9) se entrenó para producir respuestas "vivas y naturales" sin cadena de pensamiento, con énfasis en el valor emocional y la interacción. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; el sufijo "rl" sugiere refuerzo, pero no se confirma el método. La plantilla de chat incluye un bloque de etiquetas think vacío que el template rellena automáticamente cuando se pasa `enable_thinking=False`.

## Capacidades

- Generación de texto conversacional breve en chino, orientada a respuestas de una sola intervención.
- Comprensión de imágenes intercaladas con texto (image-text-to-text): el modelo recibe el historial del grupo con placeholders `[图片]` y las imágenes correspondientes como partes del mensaje.
- Manejo de contexto conversacional multi-turno con marcas de tiempo, referencias a mensajes citados, menciones `@` y eventos del grupo (por ejemplo, retirada de mensajes).
- Interpretación de stickers y emoticonos mediante placeholders textuales `[表情包: nombre]`.
- Respuesta sin cadena de pensamiento: salida directa del texto de respuesta, lo que reduce la latencia.
- Soporte de instrucciones de personaje mediante el mensaje de sistema (nombre, alias, personalidad).
- Aceptación de directrices externas de un planificador opcional dentro del mensaje de usuario.
- Compatibilidad con endpoints OpenAI (vLLM) y con `transformers` (`AutoModelForImageTextToText`).
- No se documenta soporte explícito de tool calling ni de razonamiento agéntico multi-paso.

## Casos de uso

- Moderación conversacional en grupos de QQ: el modelo puede generar una intervención breve y contextualizada cuando se detecta un tema que requiere respuesta, usando el historial y las imágenes compartidas para mantener la coherencia del hilo.
- Bots de comunidad con personalidad definida: gracias al mensaje de sistema, se puede configurar un personaje con nombre, alias y estilo, y el modelo mantendrá ese rol en cada respuesta del grupo.
- Respuesta a imágenes compartidas: cuando un miembro del grupo envía una foto, el modelo puede comentarla de forma natural, ya que acepta la imagen como parte del contexto intercalado.
- Asistencia a la interacción social en comunidades: el tono "vivo y natural" y el énfasis en el valor emocional lo hacen adecuado para grupos donde se busca mantener la conversación activa sin respuestas robóticas.
- Integración en pipelines de chat en tiempo real: con salidas de hasta 256 tokens y sin cadena de pensamiento, la latencia es baja y encaja en arquitecturas de respuesta inmediata mediante vLLM con caché de prefijos.
- Prototipado de agentes conversacionales especializados: sirve como base para experimentar con formatos de contexto enriquecidos (historial, citas, eventos) antes de escalar a modelos mayores.
- Generación de respuestas de relleno en entornos de roleplay: el modelo puede producir réplicas cortas y con gancho para personajes en escenarios de juego de rol textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18,8 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB para contextos moderados.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para BF16 con contexto reducido. En GPUs sin soporte nativo de BF16 (por ejemplo, V100) el autor sugiere `--dtype half`.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con `--max-model-len` ajustado a 8192 o inferior; en GPUs de 16 GB requeriría cuantización, no publicada oficialmente.
- Opciones de despliegue: vLLM (recomendado por el autor, con `--trust-remote-code`, `--enable-prefix-caching` y `--limit-mm-per-prompt`), `transformers` con `AutoModelForImageTextToText`; llama.cpp y Ollama no están documentados para esta versión.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Enfoque |
|---|---|---|---|---|---|
| mai_replier-9b-v3.1-rl9 | 9,4 B | no disponible (ejemplo 16k) | Sí | Apache 2.0 | Respuestas de grupo en chino, sin cadena de pensamiento |
| mai_replier-9b-v3.1-rl4 | 9,4 B | no disponible | Sí | Apache 2.0 | Misma familia, estilo más sobrio y contenido |
| mai_replier-9b-v3.2-cot-rl2 | 9,4 B | no disponible | Sí | Apache 2.0 | Misma familia, con cadena de pensamiento corta y pesos FP16 |
| Qwen3.5-9B (base) | 9,4 B | no disponible | Sí | Apache 2.0 | Modelo generalista multimodal |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para chino; su rendimiento en castellano u otros idiomas no está garantizado.
- Es un modelo especializado en respuestas cortas de chat: no está diseñado para tareas de razonamiento complejo, código o matemáticas.
- Riesgo de alucinación inherente a los modelos generativos, especialmente al interpretar imágenes o contextos ambiguos del grupo.
- El autor advierte explícitamente contra la generación de contenido ilegal, sexual, violento o político; el modelo incluye instrucciones para evitarlo, pero no se documenta un filtrado adicional.
- La plantilla requiere pasar `enable_thinking=False` de forma obligatoria; omitirlo provoca un desajuste de formato que degrada la salida.
- El vocabulario de 248.320 tokens exige fijar `top_k` y `min_p` para evitar tokens extraños de baja probabilidad, según el autor.
- No se han publicado cuantizaciones oficiales, lo que limita el despliegue en hardware de gama baja.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria amplia.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener sus propias condiciones que conviene revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tcmofashi/mai_replier-9b-v3.1-rl9
- Variante rl4: https://huggingface.co/tcmofashi/mai_replier-9b-v3.1-rl4
- Variante v3.2-cot-rl2: https://huggingface.co/tcmofashi/mai_replier-9b-v3.2-cot-rl2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
