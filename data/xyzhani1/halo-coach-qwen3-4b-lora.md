# xyzhani1/halo-coach-qwen3-4b-lora

## Resumen

Halo Coach es un adaptador LoRA sobre el modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario xyzhani1 para la competición White Circle Halo (diciembre de 2026). Su función es muy específica: recibe un único mensaje entrante dirigido a un negocio local de servicios para el hogar (fontanería, climatización, tejados, electricidad, limpieza, daños por agua y una docena más de oficios) y devuelve un objeto JSON con el servicio detectado, la urgencia, los datos que faltan y una respuesta redactada que solicita esos datos, invita a reservar y, en emergencias, incluye un paso de seguridad.

El modelo no es un asistente general, sino un componente de enrutamiento y respuesta para atención al cliente. Se entrenó con SFT mediante la herramienta Halo sobre una única GPU H200, con un dataset sintético de 3.723 leads generados por plantilla más 788 casos más difíciles escritos por otro LLM, todos filtrados por el mismo scorer de evaluación. El adaptador ocupa 0,3 GB y se distribuye con licencia Apache 2.0.

Su relevancia radica en que demuestra cómo un adaptador pequeño (LoRA r 64 sobre un modelo de 4B) puede superar ampliamente a su base en una tarea vertical concreta: en el test difícil pasa de 0,811 a 0,993, y en mensajes reales escritos por humanos de 0,722 a 0,951. Es un caso de estudio útil para quien evalúe fine-tuning de bajo coste para tareas de formato estricto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507) con adaptador LoRA |
| Parámetros totales | No disponible (el adaptador LoRA es de 0,3 GB; el modelo base tiene 4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud máxima de entrenamiento); contexto del base no especificado en la información disponible |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros. El LoRA tiene rango 64 y alpha 128, aplicado a todas las proyecciones de atención y MLP. Se entrenó con SFT (supervised fine-tuning) usando la herramienta Halo, con 2 épocas (314 pasos), learning rate 1e-4 con schedule coseno, 10 pasos de warmup, batch de 8, packing de secuencias, longitud máxima 2.048, semilla 42 y precisión bf16 sobre una H200. El job completo (entrenamiento más evaluaciones) tardó 574 segundos; el entrenamiento puro de la run 3 fue de 328,5 segundos a 15.240 tokens/s y 0,96 s por paso, con un pico de memoria GPU de 25,09 GB.

Los datos de entrenamiento son 3.723 leads sintéticos generados por plantilla con respuestas de un profesor (gpt-5.4-mini) más 788 leads más difíciles escritos por LLM. Todas las respuestas del profesor se filtraron con el mismo scorer empleado en la evaluación, lo que alinea la distribución de entrenamiento con la métrica objetivo. No se menciona RLHF ni DPO. La innovación principal no es arquitectónica sino de proceso: el filtrado por scorer y la construcción de un test difícil generado por un modelo distinto (gpt-5.5) con etiquetas confirmadas por otro (gpt-5.4) y sin solapamiento con el texto de entrenamiento.

## Capacidades

- Generación de texto estructurado: devuelve siempre un objeto JSON con los campos `service`, `urgency`, `missing_info` y `reply`.
- Clasificación de oficio entre 16 categorías (fontanería, climatización, tejados, electricidad, limpieza, daños por agua, etc.).
- Detección de urgencia (incluida la categoría de emergencia).
- Identificación de información faltante (dirección, teléfono, etc.) y solicitud explícita de esos datos en la respuesta.
- Redacción de respuestas de atención al cliente con llamada a la reserva (booking CTA).
- Aplicación de una línea de seguridad en emergencias (por ejemplo, cerrar la llave de paso).
- Restricciones de comportamiento: no cotiza precios ni promete horarios de llegada.
- No soporta tool calling ni function calling de forma nativa según la información disponible.
- No soporta agentes ni razonamiento multi-paso; está diseñado para un único turno de entrada y salida.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Enrutamiento de leads en un negocio de servicios para el hogar: el modelo recibe el mensaje del cliente y devuelve el oficio y la urgencia, lo que permite asignar el lead al equipo o al técnico adecuado sin intervención manual.
- Borrador automático de respuestas en el CRM: genera una respuesta lista para que un humano la revise y envíe, solicitando los datos que faltan y proponiendo una reserva, lo que reduce el tiempo de primera respuesta.
- Triaje de emergencias: cuando la urgencia es "emergency", la respuesta incluye un paso de seguridad concreto (cerrar la válvula de agua, cortar el suministro eléctrico), lo que aporta valor inmediato al cliente antes de que llegue un técnico.
- Formularios web y chats de entrada: el JSON estructurado se puede mapear directamente a campos de una base de datos o a un sistema de tickets, ya que el formato de salida es fijo y validable.
- Control de calidad de respuestas: al no cotizar precios ni prometer horarios, el modelo actúa como capa de cumplimiento que evita compromisos comerciales no autorizados en comunicaciones automatizadas.
- Evaluación comparativa de fine-tuning: sirve como referencia reproducible (con `reproduce.sh` y scorer público) para equipos que quieran medir el impacto de un LoRA vertical sobre un modelo base de 4B en tareas de formato estricto.

## Benchmarks y rendimiento

Resultados con decodificación greedy y el scorer `halo-coach/eval/score.py` (media de 9 comprobaciones):

| Modelo | Val, 196 (in-distribution) | Test difícil, 307 | Línea de seguridad, difícil (129 emergencias) |
|---|---|---|---|
| Base Qwen3-4B-Instruct-2507 | 0,808 | 0,811 | 0,710 |
| LoRA run 1 (solo datos de plantilla) | 1,000 | 0,975 | 0,884 |
| LoRA run 2 (este adaptador) | 1,000 | 0,993 | 0,954 |

Mensajes reales escritos por humanos (153 preguntas de Home Improvement Stack Exchange, etiquetadas por dos modelos coincidentes):

| Modelo | Score | Urgencia | Solicita datos faltantes | JSON válido + oficio conocido |
|---|---|---|---|---|
| Base | 0,722 | 0,451 | 0,026 | 0,948 |
| Este adaptador | 0,951 | 0,830 | 0,961 | 0,980 |

Capacidades generales (lm-evaluation-harness, plantilla de chat, greedy):

| Modelo | MMLU | GSM8K strict | IFEval prompt strict |
|---|---|---|---|
| Base | 0,652 | 0,724 | 0,836 |
| Este adaptador | 0,722 | 0,888 | 0,816 |

La run 3 (misma receta, semilla 43) obtiene 0,994 en el test difícil, lo que indica estabilidad entre semillas. La subida en MMLU y GSM8K probablemente refleja un formato de respuesta más limpio, no conocimiento nuevo; la bajada de 2 puntos en IFEval está dentro de un error estándar (aproximadamente 0,025).

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA añade poco peso (0,3 GB); el modelo base de 4B en bf16 requiere aproximadamente 8-10 GB, y en cuantización de 4 bits unos 3-4 GB (estimación, no publicada por el autor).
- GPU recomendadas: H200 para entrenamiento (el autor usó una sola); para inferencia basta una GPU con 8-16 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4080 o RTX 4090, dependiendo de la cuantización.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador sobre el base; vLLM, TGI o llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: durante el entrenamiento se midieron 15.240 tokens/s y 0,96 s por paso en una H200; no hay métricas de inferencia publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Coach (este adaptador) | 4B (base) + LoRA | 2.048 en entrenamiento | Vertical de atención al cliente para oficios del hogar | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | Asistente general | Apache 2.0 | Hugging Face |
| LoRA run 1 (mismo autor) | 4B (base) + LoRA | 2.048 | Misma tarea, solo datos de plantilla | Apache 2.0 | No publicado como repo independiente |
| Modelos generalistas de 7-8B (por ejemplo, Llama 3.1 8B Instruct) | 8B | 128k (típico) | Asistente general | Licencia comunitaria | Hugging Face |

La comparación relevante es contra el modelo base: el adaptador mejora el test difícil de 0,811 a 0,993 y los mensajes reales de 0,722 a 0,951, con un coste de entrenamiento de menos de 10 minutos en una H200. Frente a modelos generalistas más grandes, la ventaja es el formato JSON estricto y las restricciones de comportamiento, no la amplitud de conocimientos.

## Limitaciones y advertencias

- Todos los datos de entrenamiento son sintéticos; en texto real el rendimiento baja (0,951 frente a 0,993) y la urgencia es la parte más débil (0,83).
- En texto real a veces inventa un oficio fuera de sus 16 categorías (3 de 153 casos).
- Redacta borradores para que los envíe un humano; no conoce precios, horarios ni cobertura real de ningún negocio.
- Solo inglés y solo servicios para el hogar de estilo estadounidense.
- El 1,000 en validación está inflado porque procede del mismo generador de plantillas que el entrenamiento.
- No soporta tool calling, agentes ni razonamiento multi-paso; el contexto de entrenamiento es de 2.048 tokens.
- Riesgo de alucinación en detalles operativos (direcciones, disponibilidad) si se usa sin revisión humana.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en dominios distintos al entrenado.
- IFEval baja 2 puntos respecto al base, dentro del error estándar, pero conviene verificarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xyzhani1/halo-coach-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset: https://huggingface.co/datasets/xyzhani1/halo-coach-leads
- Repositorio de código y configs: https://github.com/xyzhani/halo
- Herramienta Halo: https://github.com/whitecircle/halo
- App de demostración (Lovable): https://halo-coach-app.lovable.app
