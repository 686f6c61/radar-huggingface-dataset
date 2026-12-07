# whisperstream/stream-1

## Resumen

Stream-1 es un modelo de lenguaje especializado en la limpieza de transcripciones de dictado en inglés, desarrollado por whisperstream. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-2B, con 2.213.241.664 parámetros en su distribución completa en safetensors. Su propósito es transformar transcripciones crudas de reconocimiento de voz en texto limpio con formato de chat o correo electrónico, eliminando muletillas, repeticiones accidentales, añadiendo puntuación y resolviendo correcciones habladas, todo ello preservando el significado y el estilo del usuario.

El modelo está diseñado para ejecutarse en local ("on your own device") y se distribuye en formatos FP32 safetensors, F16 GGUF y Q4_K_M GGUF, lo que facilita su despliegue en entornos con recursos limitados mediante llama.cpp. Soporta dos modos de operación: Chat y Email, y utiliza los mismos prompts y formato de petición que su versión menor, Stream-1 Mini.

La relevancia de Stream-1 radica en su enfoque específico hacia la normalización de texto dictado, una tarea con aplicaciones directas en productividad personal y profesional. Su licencia Stream-1 permite uso comercial con atribución, y su tamaño compacto (aproximadamente 1,27 GB en Q4_K_M) lo hace adecuado para inferencia en CPU o GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basado en Qwen3.5-2B) |
| Parametros totales | 2.213.241.664 (safetensors); 1.881.825.088 en GGUF (solo modelo de lenguaje) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (contexto probado) |
| Tipos de cuantizacion | FP32 (safetensors), F16 GGUF, Q4_K_M GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | Stream-1 License (permite uso comercial con atribución) |
| Formato de pesos | Safetensors (FP32), GGUF (F16 y Q4_K_M) |

## Arquitectura y entrenamiento

Stream-1 se basa en la arquitectura transformer de Qwen3.5-2B, un modelo de 2.200 millones de parámetros. El ajuste fino se realizó sobre los pesos completos en FP32, que son la fuente de la conversión a GGUF. La model card indica que el codificador de visión de Qwen3.5-2B se mantiene sin cambios, pero el ajuste fino y la evaluación se centraron exclusivamente en texto. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO.

La innovación principal del modelo es su especialización en "dictado estructural": es capaz de interpretar comandos hablados in-place (como "new line", "new paragraph", "exclamation mark" o "bullet point") y convertirlos en formato estructurado, preservando el contenido literal cuando esas frases no actúan como comandos (por ejemplo, "a new line of products" se mantiene como texto). El modelo se sirve con temperatura 0, top_k 1 y top_p 1, lo que indica un uso determinista orientado a la normalización consistente. Se recomienda desactivar el modo de razonamiento (enable_thinking: False) durante la inferencia.

## Capacidades

- Limpieza de transcripciones de dictado en inglés: eliminación de muletillas, repeticiones accidentales y correcciones habladas.
- Adición de puntuación y formato: conversión de comandos hablados como "new line", "new paragraph", "exclamation mark" y "bullet point" en formato estructurado.
- Modo Chat: normalización de texto para conversaciones informales.
- Modo Email: formateo de saludos, párrafos y despedidas dictados.
- Resolución de correcciones habladas: por ejemplo, "tuesday no wednesday" se resuelve como "wednesday".
- Soporte de vocabulario opcional: bloque JSON `<VOCABULARY>` para excepciones de ortografía canónica (hasta 32 términos, 512 bytes UTF-8).
- Integración con llama.cpp mediante API compatible con OpenAI (`/v1/chat/completions`).
- No se mencionan capacidades de tool calling, agentes multi-paso, matemáticas, código ni visión en la información disponible.

## Casos de uso

- Limpieza de notas de voz para profesionales: un usuario dicta una idea o reunión y Stream-1 elimina muletillas y añade puntuación, generando un texto listo para pegar en un documento o correo.
- Redacción de correos electrónicos por dictado: en modo Email, el modelo formatea saludos, párrafos y despedidas, permitiendo componer correos completos sin teclear.
- Transcripción de reuniones y actas: integrado en un pipeline de reconocimiento de voz, convierte transcripciones crudas en actas legibles con viñetas y numeración.
- Asistentes de accesibilidad: personas con movilidad reducida pueden dictar texto y obtener contenido estructurado sin necesidad de edición manual.
- Integración en aplicaciones de mensajería: el modo Chat normaliza mensajes dictados para su envío en plataformas de chat, con correcciones y puntuación automáticas.
- Procesamiento por lotes de transcripciones: al ser determinista (temperatura 0) y ligero (1,27 GB en Q4_K_M), puede ejecutarse en CPU para limpiar grandes volúmenes de transcripciones de forma local y privada.
- Privacidad de datos: al ejecutarse en el propio dispositivo, es adecuado para entornos donde las transcripciones contienen información sensible y no deben enviarse a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 1.274.396.320 bytes (aproximadamente 1,27 GB), por lo que cabe en GPUs de consumo con 2 GB o más de VRAM. El F16 GGUF ocupa 3.775.708.832 bytes (aproximadamente 3,78 GB).
- GPU recomendadas: cualquier GPU compatible con llama.cpp; el modelo es lo suficientemente pequeño para ejecutarse en GPUs de consumo como RTX 3060, RTX 4060 o superiores. También puede ejecutarse en CPU con `-ngl 0`.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con al menos 2 GB de VRAM para Q4_K_M.
- Opciones de despliegue: llama.cpp (versión b12098 o posterior; las versiones anteriores a b11477 no pueden cargar el GGUF), mediante `llama-server` con API compatible con OpenAI. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stream-1 | 2.213.241.664 | 4.096 tokens (probado) | Stream-1 License (comercial con atribución) | Hugging Face (safetensors, GGUF) |
| Stream-1 Mini | No disponible | No disponible | No disponible | Hugging Face |
| Qwen3.5-2B (base) | 2.000 millones (aproximado) | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha entrenado ni evaluado para otros idiomas.
- La conversión de "spoken period, full stop, comma and question mark" está fuera del alcance de esta versión.
- El contexto probado es de 4.096 tokens; no se garantiza un rendimiento correcto con secuencias más largas.
- El ajuste fino y la evaluación se realizaron solo sobre texto; el codificador de visión se mantiene pero no se ha evaluado.
- Riesgo de alucinación: como todo modelo generativo, puede producir texto no presente en la transcripción original, aunque su configuración determinista (temperatura 0) reduce la variabilidad.
- La licencia Stream-1 permite uso comercial con atribución, pero se deben revisar los términos exactos en el archivo LICENSE y las atribuciones en NOTICE y LICENSE-APACHE-2.0.
- Es necesario usar la versión de llama.cpp b12098 o posterior; versiones anteriores a b11477 no pueden cargar el GGUF.
- Se debe usar el system prompt exacto del modo elegido y un único mensaje de usuario con la transcripción delimitada por `<TRANSCRIPT>` y `</TRANSCRIPT>`; un uso incorrecto del contrato de petición puede degradar los resultados.
- No se han publicado benchmarks que permitan evaluar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whisperstream/stream-1
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Stream-1 Mini: https://huggingface.co/whisperstream/stream-1-mini
- llama.cpp release b12098: https://github.com/ggml-org/llama.cpp/releases/tag/b12098
- Documentación de Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/guides/cli
