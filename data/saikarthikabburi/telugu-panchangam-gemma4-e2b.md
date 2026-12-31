# saikarthikabburi/telugu-panchangam-gemma4-e2b

## Resumen
`telugu-panchangam-gemma4-e2b` es un ajuste fino (LoRA fusionado) del modelo base `google/gemma-4-E2B`, publicado por el usuario saikarthikabburi, orientado a responder preguntas sobre el Panchangam telugu (calendario astrológico hindú) en telugu, inglés y telugu romanizado. El modelo no almacena conocimiento astronómico propio: su función es emitir llamadas a una herramienta externa (un motor de cálculo proporcionado por el proyecto GitHub del autor) y convertir el resultado en una respuesta natural. Este patrón de function calling especializado permite respuestas deterministas en fechas y horas sin exigir que el modelo memorice efemérides.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con `transformers`. Está optimizado para una única tarea y una sola pregunta por turno, con un formato de conversación propio del proyecto (no el chat template nativo de Gemma). Por su tamaño efectivo y su despliegue en 4-bit, es viable en GPU de consumo como una RTX 4050, lo que lo hace relevante para desarrolladores que quieren asistentes de calendario o rituales regionales sin depender de APIs en la nube. El autor publica además una variante desde cero de 44M parámetros (`telugu-panchangam-44m`) entrenada con los mismos datos.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, subtipo `gemma4_text`), ajuste fino con LoRA fusionado sobre `google/gemma-4-E2B` |
| Parámetros totales | No disponible (el alcance del contador de parámetros de Hugging Face está marcado como no verificado; el repo ocupa 5,8 GB) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bfloat16 nativo; 4-bit NF4 vía `bitsandbytes` con `llm_int8_skip_modules=["embed_tokens","lm_head","per_layer_model_projection"]` |
| Idiomas soportados | Telugu (te), inglés (en); también telugu romanizado y preguntas mixtas según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con `transformers`) |

## Arquitectura y entrenamiento
El modelo parte de `google/gemma-4-E2B` y aplica un ajuste fino con LoRA sobre un conjunto de conversaciones específico de preguntas del Panchangam. El autor publica una etapa previa como `gemma-4-e2b-te-trimmed`, sobre la que se realizó el ajuste. Una de las modificaciones destacadas es la conversión a texto puro, eliminando componentes multimodales del modelo base para centrar el uso en texto y function calling.

El entrenamiento enseñó al modelo a: (1) emitir un bloque estructurado de llamada a herramienta con campos como `date`, `city` y `fields`; y (2) transformar el resultado devuelto por el motor en una respuesta breve en el idioma de la pregunta. El sistema espera un mensaje de sistema con formato exacto `today: YYYY-MM-DD (Weekday). default city: ciudad.` y un template de chat propio del proyecto (`telugu_llm.agent.chat_format`). No hay datos disponibles sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades
- Generación de texto breve y respuestas conversacionales en telugu, inglés y telugu romanizado.
- Emisión de llamadas a herramienta (tool calling) en un formato JSON propio para consultar el motor del Panchangam.
- Encadenamiento de dos pasos: llamada a herramienta y redacción de la respuesta con el resultado devuelto.
- Gestión de small talk básico sin disparar la herramienta (10 de 10 correctas en evaluación).
- Respuesta en el mismo idioma de la pregunta (100% en la evaluación del autor).
- Declinación explícita ante preguntas fuera del dominio para las que fue entrenado.
- No dispone de visión, audio ni otras modalidades tras el recorte a texto.

## Casos de uso
- Asistente de consulta diaria del Panchangam: integrar el modelo con el motor `telugu-panchangam` para responder preguntas como "repu rahukalam eppudu?" devolviendo la ventana horaria exacta para una ciudad concreta.
- Atención al cliente en servicios astrológicos o templos: responder preguntas sobre horas auspiciosas (rahukalam, yamagandam, etc.) para 15 ciudades cubiertas, manteniendo el idioma de la consulta.
- Bots de Telegram o WhatsApp para comunidades telugus: desplegar el modelo con `bitsandbytes` en una GPU de consumo (RTX 4050 o superior) para servir consultas de baja concurrencia con respuestas estructuradas y verificables.
- Agentes de calendario en aplicaciones regionales: usar el modelo como capa de enrutamiento que decide cuándo invocar la herramienta y presenta el resultado, delegando el cálculo en código determinista.
- Pruebas de prototipado de function calling para idiomas de bajos recursos: servir como ejemplo reproducible de ajuste fino LoRA con formato de tool call propio sobre un Gemma de tamaño E2B.
- Automatización de avisos de fechas de ceremonias (matrimonios, pujas, samskaras): consumir el JSON de la herramienta desde el modelo y formatear mensajes en telugu o inglés para calendarios programados.
- Evaluación o investigación en modelos multilíngües de dominio específico: comparar el comportamiento de un modelo de 2B ajustado frente a la variante 44M entrenada desde cero sobre el mismo conjunto de datos.

## Benchmarks y rendimiento
Evaluación del autor sobre 145 preguntas escritas a mano, no usadas en entrenamiento:

| Métrica | Este modelo | `telugu-panchangam-44m` |
|---|---:|---:|
| Respuesta correcta (119 preguntas con respuesta) | 92% | 82% |
| Declinación correcta (16 preguntas) | 94% | 69% |
| Small talk sin invocar herramienta (10 preguntas) | 100% | 100% |
| Responde en el idioma de la pregunta | 100% | 100% |
| Total de 145 preguntas manejadas correctamente | 134 (92%) | 118 (81%) |
| Segundos por respuesta (RTX 4050 laptop, 4-bit) | 8,2 | 2,4 |

Exactitud por idioma (respuestas correctas): telugu 94%, inglés 100%, telugu romanizado 80%, mixto 100%.

Nota del autor: las cifras corresponden al modelo tal como fue entrenado (pesos Gemma en 4-bit más matrices LoRA encima). El archivo publicado fusiona el LoRA en los pesos bfloat16 originales, lo que rinde 132/145 (91%) tanto en bfloat16 como en 4-bit.

## Requisitos de hardware
- VRAM para inferencia en bfloat16: 5,8 GB (dato del autor para los pesos).
- VRAM en 4-bit (bitsandbytes NF4): sustancialmente menor que en bf16, apto para GPUs de consumo con 8-12 GB; el autor menciona explícitamente una RTX 4050 laptop.
- GPUs recomendadas: cualquier GPU consumidora con ≥8 GB en 4-bit; en bf16 se recomienda ≥8-12 GB. Para producción y mayor concurrencia, A10, L4, A100 o H100.
- Opciones de despliegue: `transformers` + `accelerate` (según la model card), `bitsandbytes` para cuantización 4-bit, `endpoints_compatible` está marcado en Hugging Face. vLLM, Ollama, llama.cpp o TGI no se mencionan explícitamente para este modelo.
- Latencia aproximada: 8,2 s por respuesta en 4-bit sobre una RTX 4050 laptop (según el autor). No hay datos de throughput.

## Comparativa con modelos similares
| Modelo | Base | Tamaño | Enfoque | Licencia | Rinde |
|---|---|---|---|---|---|
| `telugu-panchangam-gemma4-e2b` | `google/gemma-4-E2B` + LoRA | No disponible (repo 5,8 GB) | Panchangam con tool calling | Apache 2.0 | 92% (145 preguntas) |
| `telugu-panchangam-44m` | Desde cero | 44M | Panchangam con tool calling | No especificada en la información disponible | 81% (145 preguntas) |
| `google/gemma-4-E2B` | — | Etiqueta E2B | Modelo base generalista | Según Google | No disponible |

Otros modelos comparables de la misma categoría (asistentes astronómicos con tool calling) no están disponibles en la información consultada.

## Limitaciones y advertencias
- El modelo no conoce el Panchangam por sí mismo: requiere el motor del proyecto para cualquier fecha u hora. Sin herramienta, no debe confiarse en fechas ni horas generadas.
- Errores ortográficos en la pregunta pueden provocar declinaciones erróneas: 4 de los 11 fallos registrados se debieron a variantes como "rahukalm" o "panchangm".
- Puede malinterpretar fechas o ciudades en la llamada a herramienta (por ejemplo, "sankranti roju (jan 14)" convertido en 14 de octubre). Recomendación del autor: mostrar la llamada a herramienta junto con la respuesta.
- El formato del mensaje de sistema y el chat template son propios del proyecto; usar el template oficial de Gemma rompe el comportamiento esperado.
- Diseñado para una sola pregunta por turno: no mantiene conversaciones largas bien formadas.
- La cobertura geográfica del motor es de 15 ciudades: 13 en Andhra Pradesh y Telangana, más Chennai y Bengalauru.
- Tradiciones y editores del Panchangam difieren: para ceremonias debe contrastarse con un sacerdote o un Panchangam impreso.
- El ajuste fino cubre solo esta tarea; fuera del dominio, el modelo recurre al comportamiento base de Gemma 4 E2B, sin ajuste de instrucciones ni de seguridad.
- No hay datos disponibles sobre sesgos generales ni sobre el contexto máximo utilizable.
- Restricción de licencia Apache 2.0 compatible con uso comercial; verificar las obligaciones de atribución.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/saikarthikabburi/telugu-panchangam-gemma4-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Variante en construcción previa: https://huggingface.co/saikarthikabburi/gemma-4-e2b-te-trimmed
- Variante de 44M entrenada desde cero: https://huggingface.co/saikarthikabburi/telugu-panchangam-44m
- Repositorio GitHub del proyecto (motor y agente): https://github.com/abburisaikarthik/telugu-panchangam-llm
