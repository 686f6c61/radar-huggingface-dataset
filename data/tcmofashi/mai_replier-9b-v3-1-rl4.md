# tcmofashi/mai_replier-9b-v3.1-rl4

## Resumen

mai_replier-9b-v3.1-rl4 es un ajuste fino completo del modelo multimodal Qwen3.5-9B, desarrollado por el usuario tcmofashi, orientado a la generación de respuestas cortas en chats de grupo en chino (concretamente en grupos de QQ). El modelo hereda la arquitectura Qwen3_5ForConditionalGeneration, con 9.409.813.744 parámetros totales, 24 capas GDN (Gated DeltaNet) combinadas con 8 capas de atención completa y un vocabulario de 248.320 tokens. Se distribuye en BF16 con un único archivo safetensors de aproximadamente 18,82 GB que incluye el módulo visual.

La propuesta del modelo es actuar como un "respondedor retro" (retro-replyer) que lee el historial de un grupo de chat, incluyendo imágenes intercaladas, y produce una única intervención breve y coherente con la personalidad asignada. Desactiva el modo de razonamiento (se invoca con `enable_thinking=False`) para priorizar la latencia baja, y su estilo se describe como "sobrio y contenido", centrado en la corrección lógica y el respeto de los límites contextuales de la conversación.

Es relevante ahora porque ejemplifica una tendencia concreta: ajustes finos de modelos multimodales de ~9B para tareas conversacionales muy específicas (chat de grupo, respuesta corta, rol) con instrucciones de despliegue listas para producción (vLLM, parámetros de muestreo calibrados, plantilla de chat propia). La licencia Apache 2.0 facilita su reutilización comercial, aunque el soporte idiomático declarado se limita al chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer híbrido: 24 capas GDN + 8 capas Full Attention) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 16384` |
| Tipos de cuantizacion | no disponible (solo se publican pesos BF16; el autor no lista GGUF ni otras cuantizaciones) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, archivo único `model.safetensors` de ~18,82 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer híbrido que alterna 24 capas GDN (Gated DeltaNet, un mecanismo de atención lineal con estado recurrente) con 8 capas de atención completa, y emplea un vocabulario de 248.320 tokens. Incluye un módulo visual que permite entradas de imagen intercaladas con texto, procesadas mediante `AutoModelForImageTextToText` y `AutoProcessor`. La generación se realiza sin cadena de pensamiento: la plantilla de chat prellena un bloque de etiquetas think vacío cuando se pasa `enable_thinking=False`.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El sufijo "rl4" del nombre sugiere una cuarta iteración de ajuste por refuerzo, pero no se aporta documentación que lo confirme. El autor publica tres variantes de la misma familia (rl4 y rl9 sin razonamiento, y una v3.2-cot-rl2 con cadena de pensamiento corta), lo que indica un proceso iterativo de ajuste sobre la misma base. Tampoco se documentan innovaciones técnicas adicionales más allá del formato de prompt de doble mensaje (system para la personalidad, user para el contexto completo del grupo).

## Capacidades

- Generación de texto conversacional breve en chino, orientada a una sola intervención por turno.
- Comprensión de imágenes intercaladas en el historial de chat (entrada image-text-to-text), con reglas de escalado recomendadas (640 px para las tres imágenes más recientes, 128 px para las anteriores).
- Interpretación de formatos de historial de grupo: marcas de tiempo, menciones con @, citas de respuesta, placeholders de stickers e imágenes y eventos del grupo (por ejemplo, retirada de mensajes).
- Diferenciación entre las intervenciones propias del personaje y las del resto de participantes mediante la marca `{角色名}(你)`.
- Seguimiento de una personalidad definida en el mensaje de sistema (nombre, alias, descripción de personaje).
- Compatibilidad con un "planificador externo" que inyecta directrices de estilo o análisis de la conversación en el mensaje de usuario.
- Sin modo de razonamiento: salida directa con `enable_thinking=False`; la variante con cadena de pensamiento corta es otro repositorio de la misma familia.
- Compatibilidad con la API OpenAI de vLLM (chat completions) y con `transformers`.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Moderación conversacional en grupos de QQ: el modelo lee el historial completo con marcas de tiempo y eventos del grupo y genera una intervención breve y contextualizada, adecuada para bots que participan sin dominar la conversación.
- Bots de rol en comunidades de chat: la separación entre mensaje de sistema (personalidad) y mensaje de usuario (contexto) permite definir personajes estables y mantener su coherencia a lo largo de múltiples turnos.
- Respuesta a mensajes con imágenes: al aceptar partes de imagen intercaladas, puede comentar capturas, memes o fotos compartidas en el grupo, una capacidad poco habitual en ajustes finos de este tamaño.
- Asistentes de comunidad con latencia baja: la generación sin cadena de pensamiento y el límite de 256 tokens por respuesta lo hacen apto para responder en tiempo real dentro de un flujo de mensajes.
- Integración en pipelines de chat mediante API compatible con OpenAI: el ejemplo de despliegue con vLLM (`vllm serve`, prefix caching, límite de imágenes por prompt) permite conectarlo a clientes existentes sin adaptadores propios.
- Prototipado de agentes conversacionales con planificador externo: el campo opcional de directrices permite que un sistema superior decida el tono o la longitud de la respuesta y el modelo la ejecute.
- Investigación sobre estilos de respuesta: la familia publica variantes "sobria" y "animada" con los mismos parámetros base, lo que facilita experimentos comparativos de estilo con un único cambio de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los pesos ocupan unos 18,82 GB, por lo que se necesitan al menos ~20 GB solo para pesos; con caché KV y margen operativo, el autor recomienda `--gpu-memory-utilization 0.90`, lo que apunta a GPUs de 24 GB o más para contexto moderado.
- GPU recomendadas: Ampere o posterior con soporte nativo de BF16 (A100, H100, L40S, RTX 4090/3090). En arquitecturas sin BF16 nativo (por ejemplo, V100) el autor sugiere `--dtype half`.
- GPU de consumo: cabe en RTX 4090/3090 (24 GB) en BF16 con contexto reducido; con `--max-model-len 8192` el margen es mayor. No se documentan cuantizaciones que permitan bajarlo a GPUs de 12-16 GB.
- Opciones de despliegue: vLLM (ejemplo oficial con `--trust-remote-code`, prefix caching y `--limit-mm-per-prompt`), transformers con `AutoModelForImageTextToText` y `AutoProcessor`. La model card menciona parámetros equivalentes en llama.cpp (`--repeat-penalty 1.15`), aunque no se publican pesos GGUF.
- Latencia y throughput: no disponibles. La generación sin cadena de pensamiento y `max_tokens=256` están pensados para respuestas rápidas en chat.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| mai_replier-9b-v3.1-rl4 | 9,41 B | no disponible (ejemplo a 16 384) | texto + imagen | Apache 2.0 | Ajuste para chat de grupo en chino, sin razonamiento |
| mai_replier-9b-v3.1-rl9 | 9,41 B (misma base) | no disponible | texto + imagen | Apache 2.0 | Misma familia, estilo "animado"; mismos parámetros de muestreo |
| mai_replier-9b-v3.2-cot-rl2 | 9 B (misma base) | no disponible | texto + imagen | Apache 2.0 | Variante con cadena de pensamiento corta; FP16 y `max_tokens=1024` |
| Qwen3.5-9B (base) | 9 B | no disponible | texto + imagen | según el modelo base | Modelo generalista del que derivan los tres ajustes |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de otros autores.

## Limitaciones y advertencias

- El único idioma declarado es el chino; no hay evidencia de calidad en castellano u otros idiomas.
- El modelo está ajustado para respuestas cortas de una sola intervención (256 tokens); no es adecuado para generación de texto largo, código o razonamiento complejo.
- Requiere pasar `enable_thinking=False` de forma explícita; si se omite, la plantilla entra en la rama de razonamiento y se produce un desajuste de formato con un modelo entrenado sin cadena de pensamiento.
- El autor recomienda fijar `top_k=40` y `min_p=0.05` por la presencia de un vocabulario de 248K tokens; sin estos filtros pueden aparecer tokens extraños de baja probabilidad.
- Riesgo de alucinación no cuantificado: no se publican evaluaciones de fidelidad ni de tasa de errores.
- Sesgos: no documentados; al entrenarse para imitar conversaciones de grupos de QQ, puede reproducir registros coloquiales, jerga o dinámicas sociales de esas comunidades.
- La model card incluye instrucciones para evitar contenido ilegal, sexual, violento o político, lo que indica que el filtrado depende en parte del prompt y no de un sistema de seguridad independiente.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base Qwen3.5-9B.
- No se documentan cuantizaciones oficiales ni pesos GGUF; el despliegue en hardware modesto requiere conversión propia.
- El repositorio no tiene descargas ni likes en el momento de la consulta, por lo que no existe validación comunitaria del rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/tcmofashi/mai_replier-9b-v3.1-rl4
- Variante de estilo animado: https://huggingface.co/tcmofashi/mai_replier-9b-v3.1-rl9
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
