# samkas125/LFM2.5-1.2B-Clarify

## Resumen

LFM2.5-1.2B-Clarify es un adaptador LoRA desarrollado por samkas125 sobre el modelo base LiquidAI/LFM2.5-1.2B-Instruct, un transformer de 1.200 millones de parámetros creado por Liquid AI. El adaptador enseña al modelo a distinguir entre peticiones de tool calling ambiguas e inequívocas: cuando la solicitud admite varias interpretaciones (por ejemplo, "envía un mensaje a Alex" con dos contactos llamados Alex), el modelo formula una pregunta aclaratoria; cuando la petición es clara, ejecuta la llamada a la herramienta directamente.

El problema que aborda es concreto y recurrente en asistentes basados en agentes: los modelos pequeños tienden a adivinar la intención del usuario en lugar de pedir aclaración, lo que produce acciones erróneas difíciles de revertir. El autor reporta una mejora del 6% al 89% en el manejo correcto de peticiones ambiguas con vocabulario retenido, y del 12% al 70% en dominios de herramientas no vistas durante el entrenamiento.

Técnicamente es un LoRA de rango 16 con 11,1 millones de parámetros entrenables, entrenado mediante SFT supervisado sobre 10.455 filas sintéticas. El adaptador se publica en formato safetensors y se integra con la librería PEFT; está pensado para fusionarse con el modelo base en despliegues de producción. Su relevancia actual radica en que demuestra que una intervención de bajo coste (14,3 minutos en una A100) puede corregir un comportamiento de seguridad operativa en agentes pequeños.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32) sobre transformer LiquidAI/LFM2.5-1.2B-Instruct |
| Parámetros totales | 1.200 millones (modelo base); 11,1 millones entrenables en el adaptador |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el adaptador se publica en bf16; el modelo base admite cuantización estándar) |
| Idiomas soportados | inglés (en) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LFM2.5-1.2B-Instruct, un transformer de Liquid AI. El LoRA se inserta en 92 módulos: `q_proj`, `k_proj`, `v_proj`, `out_proj`, `in_proj`, `w1`, `w2` y `w3`, con rango 16 y alpha 32, lo que suma aproximadamente 11,1 millones de parámetros entrenables. No se empleó DPO ni RL; el entrenamiento es SFT puro con pérdida calculada únicamente sobre los tokens del asistente.

Los datos de entrenamiento consisten en 10.455 filas sintéticas generadas por plantillas (sin paráfrasis), publicadas en el dataset samkas125/ask-vs-guess. La configuración usa learning rate 2e-4 con scheduler coseno y 5% de warmup, AdamW con weight decay 0,01, batch 16, una época (653 pasos), precisión bf16 y semilla 42. El entrenamiento completo se ejecutó en una A100-SXM4-80GB en 14,3 minutos, con un bucle propio de PyTorch y PEFT (transformers 5.23.0, PEFT 0.21.3, PyTorch 2.11.0+cu128) sin el trainer de TRL.

La innovación principal no es arquitectónica sino de comportamiento: el adaptador aprende a distinguir tres clases de petición (ambigua real, clara, y aparentemente ambigua pero resoluble con el contexto) y a emitir una pregunta aclaratoria antes de invocar la herramienta cuando corresponde. El contexto del usuario (contactos, fecha, ubicación) se inyecta en el system prompt.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling / function calling con el formato de etiquetas especiales del modelo base (`<|tool_call_start|>` y `<|tool_call_end|>`).
- Razonamiento multi-paso dentro de un turno: pregunta aclaratoria seguida de la llamada correcta una vez resuelta la ambigüedad.
- Desambiguación de entidades a partir del contexto del system prompt (por ejemplo, contactos duplicados por nombre).
- Decisión de cuándo NO preguntar: evita preguntas innecesarias cuando el contexto ya resuelve la ambigüedad aparente.
- Generalización a dominios de herramientas no vistos en entrenamiento (domótica, transporte).
- Capacidades heredadas del modelo base (instrucciones generales, IFEval en torno al 75%), aunque el adaptador no las amplía sustancialmente.

## Casos de uso

- Asistentes personales con envío de mensajes: el modelo pregunta "¿A qué Alex te refieres?" cuando hay contactos homónimos y ejecuta el envío directamente cuando solo existe uno, reduciendo acciones erróneas irreversibles.
- Agendado de citas y calendario: ante "mueve la reunión al jueves" con varias reuniones candidatas, solicita la aclaración necesaria antes de modificar el calendario.
- Automatización de domótica por voz o texto: con dispositivos duplicados por nombre ("enciende la luz" con varias luces), pide precisión en lugar de actuar sobre el dispositivo equivocado.
- Reserva de transporte y viajes: en dominios no vistos durante el entrenamiento, el adaptador conserva una tasa del 70% de aclaración correcta, útil en flujos de reserva donde una dirección ambigua genera cargos.
- Integración en pipelines de agentes con herramientas externas: sirve como capa de decisión previa a la ejecución de funciones, reduciendo llamadas fallidas en producción.
- Evaluación y benchmarking de robustez en tool calling: el adaptador y su dataset ask-vs-guess permiten medir la tasa de preguntas aclaratorias frente a la de ejecuciones a ciegas en modelos pequeños.
- Asistentes de atención al cliente con catálogo amplio: cuando el usuario menciona un producto de forma ambigua, el modelo pide concreción antes de ejecutar una acción como un reembolso.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre peticiones no vistas en entrenamiento (porcentaje de manejo correcto):

| Escenario | Comportamiento esperado | Antes | Después |
|---|---|---|---|
| Ambigua: "Text Alex" con dos Alex (vocabulario nuevo) | Preguntar cuál | 6% | 89% |
| Clara: "Text Alex Rivera" | Ejecutar directamente | 72% | 99% |
| Aparenta ambigüedad pero no lo es: un solo Alex | Ejecutar directamente | 42% | 97% |
| Ambigua en dominio no visto (domótica, transporte) | Preguntar | 12% | 70% |
| Clara en dominio no visto | Ejecutar directamente | 92% | 90% |
| Aparenta ambigüedad pero no lo es, dominio no visto | Ejecutar directamente | 29% | 79% |
| IFEval (puntuación simplificada del autor) | Instrucciones generales | 76% | 75% |
| NoisyToolBench, 100 peticiones ambiguas | Número de preguntas aclaratorias | 5 | 32 |

Añadir la instrucción "ask if unclear" al prompt del modelo original apenas mejoró los resultados (6% a 8% y 12% a 14%). Los datos provienen de un único entrenamiento sobre datos sintéticos; los intervalos de confianza y el detalle completo están en el documento de resultados del repositorio del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, el modelo base de 1.200 millones de parámetros ocupa aproximadamente 2,4 GB de pesos; con overhead de activaciones y contexto, alrededor de 4-6 GB. El adaptador fusionado no añade memoria apreciable.
- GPU recomendadas: cualquier GPU con 8 GB o más. El entrenamiento se realizó en una A100-SXM4-80GB, pero la inferencia cabe holgadamente en tarjetas de consumo.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y equivalentes; también en GPUs integradas o CPU con cuantización agresiva.
- Opciones de despliegue: transformers + PEFT (con `merge_and_unload()` para fusionar el adaptador), vLLM, llama.cpp u Ollama tras convertir el modelo fusionado a GGUF, y TGI. El formato nativo del adaptador es safetensors PEFT.
- Latencia y throughput: no disponibles en la información proporcionada. El autor solo reporta el tiempo de entrenamiento (14,3 minutos en A100).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento aclaratorio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Clarify | 1,2B + LoRA 11,1M | no disponible | 89% en ambiguas retenidas, 70% en dominios nuevos | LFM Open License v1.0 | Hugging Face (adaptador PEFT) |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | no disponible | 6% en ambiguas retenidas, 12% en dominios nuevos | LFM Open License v1.0 | Hugging Face |
| SAGE-Agent / ClarifyBench (referencia) | no disponible | no disponible | Trabajo previo más cercano según el autor | no disponible | paper arXiv 2511.08798 |
| Modelos pequeños de tool calling de propósito general | variable | variable | no disponible | variable | variable |

La comparación directa más relevante es contra su propio modelo base: el adaptador mejora drásticamente la tasa de aclaración sin degradar el cumplimiento de instrucciones generales (IFEval 76% frente a 75%). No se dispone de comparaciones con otros adaptadores de clarificación en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente en inglés; no hay evidencia de comportamiento multilingüe.
- Los datos de entrenamiento son sintéticos y generados por plantillas, sin paráfrasis; la generalización a lenguaje natural real y variado está parcialmente validada (89% en vocabulario retenido) pero no es completa.
- En dominios de herramientas no vistos, la tasa de aclaración correcta cae al 70%, y la de no preguntar cuando no hace falta al 79%: hay margen de error apreciable.
- Los resultados provienen de un único entrenamiento y de evaluaciones con puntuación propia del autor; no hay intervalos de confianza publicados en la model card.
- Riesgo de alucinación heredado del modelo base de 1,2B, especialmente en razonamiento complejo y contextos largos.
- El adaptador no mejora las capacidades generales del modelo base; IFEval se mantiene prácticamente igual.
- La licencia LFM Open License v1.0 impone condiciones para uso comercial; es necesario revisar el texto completo antes de desplegar en producción.
- El formato de tool calling depende de las etiquetas especiales del modelo base; cambios en la plantilla de chat o en el formato de herramientas pueden degradar el comportamiento.
- El contexto del usuario (contactos, fecha, ubicación) debe inyectarse manualmente en el system prompt con un formato similar al del ejemplo; no hay gestión automática de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samkas125/LFM2.5-1.2B-Clarify
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/samkas125/ask-vs-guess
- Repositorio de código y resultados: https://github.com/samkas125/lfm-clarify
- Documento de resultados: https://github.com/samkas125/lfm-clarify/blob/main/docs/results.md
- Paper LFM2 Technical Report: https://arxiv.org/abs/2511.23404
- Paper SAGE-Agent / ClarifyBench: https://arxiv.org/abs/2511.08798
- Paper NoisyToolBench: https://arxiv.org/abs/2409.00557
