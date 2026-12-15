# oberoi12/Llama-PropIntent-Qwen2.5-3B-QLoRA

## Resumen

Llama-PropIntent-Qwen2.5-3B-QLoRA es un adaptador QLoRA (PEFT) publicado por el usuario oberoi12 sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Su proposito es convertir consultas inmobiliarias del Reino Unido (estilo WhatsApp o correo electronico) en JSON estricto validado con Pydantic, con un esquema fijo de campos como intencion, tipo de listado, presupuesto, ubicacion, habitaciones minimas, fecha de entrada, mascotas, ventanas de visita y preguntas.

El modelo resuelve un problema de extraccion estructurada de informacion en un dominio muy concreto (proptech britanico) y lo hace con un adaptador ligero de 0,1 GB que se monta sobre el modelo base de 3B parametros. Es relevante porque demuestra que un ajuste fino pequeno (QLoRA con rango 16) puede superar ampliamente a un modelo de 32B con prompting y decodificacion guiada por esquema en esta tarea, con una latencia mediana de 549 ms frente a 1289 ms.

La arquitectura subyacente es la de Qwen2.5-3B-Instruct (transformer decoder-only), y el adaptador se entrena con Unsloth y TRL SFTTrainer sobre 3000 ejemplos sinteticos. La licencia del modelo base es Qwen Research License, de uso exclusivamente no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA |
| Parametros totales | 3B (modelo base); adaptador LoRA no disponible en numero de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso max length 1024) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para entrenamiento; GGUF 4-bit disponible en repo separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Research License (other), solo uso no comercial |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repo oberoi12/Llama-PropIntent-Qwen2.5-3B-GGUF |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen2.5-3B-Instruct cuantizado en 4-bit NF4 (QLoRA). La configuracion LoRA usa r=16, alpha=32, dropout=0.05 y se aplica a las proyecciones q, k, v, o, gate, up y down. El objetivo es SFT solo sobre las completions (tokens de prompt enmascarados), con Unsloth y TRL SFTTrainer.

Los datos son 3000 ejemplos de entrenamiento y 300 de validacion, todos consultas sinteticas del dataset oberoi12/propintent-enquiries. El optimizador es AdamW 8-bit con LR 2e-4, scheduler coseno, 3% warmup, batch efectivo 16, 3 epocas y longitud maxima 1024. El checkpoint se selecciona por perdida de validacion (0.0050). El entrenamiento se realizo en una NVIDIA GeForce RTX 5090 en 13,4 minutos de reloj con un pico de 27,46 GB de VRAM.

Una innovacion destacable es el uso de un system prompt fijo (incluido como system_prompt.txt en el repo) que define el esquema y las convenciones de etiquetado (precedencia de intenciones, semantica de presupuesto, resolucion de fechas relativas contra la linea "Today"). El modelo aprende esas convenciones concretas, por lo que el system prompt debe enviarse siempre.

## Capacidades

- Extraccion estructurada de informacion: convierte texto libre de consultas inmobiliarias en JSON con campos definidos (intent, listing_type, budget_min/max/period, location, bedrooms_min, move_in_date, pets, viewing_windows, questions).
- Clasificacion de intencion entre seis categorias: book_viewing, ask_question, make_offer, request_callback, cancel_viewing y general_enquiry.
- Resolucion de fechas relativas contra una fecha de referencia proporcionada en el prompt ("Today: ...").
- Generacion de JSON valido en el 100,0% de los casos de test segun la model card.
- Soporte de conversacion multi-turno mediante plantilla de chat de Qwen.
- Capacidad multilingue limitada: solo ingles.
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente inmobiliaria automatizada: el modelo procesa mensajes de WhatsApp o correo de interesados y devuelve un JSON con la intencion y los datos clave, lo que permite enrutar la consulta al equipo adecuado sin revision manual.
- Extraccion de leads en portales inmobiliarios: integrado en un pipeline de ingestion, convierte cada consulta entrante en un registro estructurado con presupuesto, ubicacion y fecha de entrada, listo para insertar en un CRM.
- Deteccion de ofertas economicas: al clasificar intent como make_offer y extraer budget_min/max/period, el sistema puede priorizar y alertar automaticamente al agente comercial.
- Gestion de citas de visita: el campo viewing_windows y la resolucion de fechas relativas permiten proponer horarios concretos en un calendario sin intervencion humana.
- Filtrado de preguntas frecuentes: las consultas con intent ask_question y el campo questions se derivan a un bot de respuestas o a una base de conocimiento.
- Analitica de demanda: agregando los JSON extraidos de miles de consultas se pueden construir informes sobre zonas demandadas, presupuestos medios y tipos de vivienda solicitados.
- Despliegue en servidor compatible con OpenAI: mediante vLLM con --enable-lora y --lora-modules, el adaptador se sirve como un modelo adicional en /v1/chat/completions, lo que facilita integrarlo en aplicaciones existentes.

## Benchmarks y rendimiento

Resultados sobre las mismas 400 consultas de test, mismo system prompt y decodificacion greedy:

| Sistema | JSON valido | Precision de intencion | Slot micro-F1 | Exact match | Latencia p50 |
|---|---:|---:|---:|---:|---:|
| Qwen2.5-3B-Instruct, zero-shot | 83,5% | 51,7% | 0,754 | 16,2% | 545 ms |
| Qwen2.5-3B-Instruct, 5-shot | 86,8% | 69,5% | 0,847 | 35,2% | 469 ms |
| Qwen2.5-3B-Instruct, retrieved 5-shot | 93,8% | 73,5% | 0,873 | 44,2% | 463 ms |
| Este adaptador (zero-shot) | 100,0% | 97,0% | 0,978 | 87,2% | 549 ms |
| Qwen2.5-32B-Instruct-AWQ, 5-shot + JSON-schema decoding | 98,5% | 86,8% | 0,925 | 59,5% | 1289 ms |

Segun la model card, el adaptador es 2,3 veces mas rapido en mediana que el modelo de 32B con prompting y decodificacion guiada por esquema, y obtiene +5,3 puntos de slot-F1. Frente a su propio modelo base mejora +22,4 puntos de slot-F1 y pasa de 83,5% a 100,0% de JSON valido. La version GGUF 4-bit obtiene 0,969 de slot-F1 y 100,0% de JSON valido en CPU sobre los mismos 400 elementos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento QLoRA alcanzo un pico de 27,46 GB en una RTX 5090. Para inferencia con el adaptador sobre el modelo base en 4-bit se espera un consumo muy inferior, pero no se proporciona cifra concreta.
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento se realizo en 1x NVIDIA GeForce RTX 5090.
- Cabe en GPU de consumo: si, segun la model card la version GGUF 4-bit puede ejecutarse en CPU y en portatil con llama.cpp, Ollama o LM Studio; no se especifican modelos de GPU concretos.
- Opciones de despliegue: transformers + peft, vLLM (con --enable-lora y --lora-modules), llama.cpp, Ollama y LM Studio mediante el GGUF.
- Latencia y throughput: latencia mediana p50 de 549 ms para el adaptador zero-shot en el entorno de evaluacion; no se proporciona throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Slot micro-F1 (test) | JSON valido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-3B-Instruct) | 3B + LoRA | No disponible | 0,978 | 100,0% | Qwen Research (no comercial) | Hugging Face, GGUF, vLLM |
| Qwen2.5-3B-Instruct (base, zero-shot) | 3B | No disponible | 0,754 | 83,5% | Qwen Research (no comercial) | Hugging Face |
| Qwen2.5-3B-Instruct (base, retrieved 5-shot) | 3B | No disponible | 0,873 | 93,8% | Qwen Research (no comercial) | Hugging Face |
| Qwen2.5-32B-Instruct-AWQ (5-shot + JSON-schema) | 32B | No disponible | 0,925 | 98,5% | Qwen Research (no comercial) | Hugging Face |

## Limitaciones y advertencias

- Entrenado y evaluado sobre consultas sinteticas; la precision con trafico real de bandeja de entrada sera menor.
- Dominio unico (inmobiliario del Reino Unido) y un unico esquema fijo; no generaliza a otros dominios sin reentrenamiento.
- Las convenciones de etiquetado (precedencia de intenciones, semantica de presupuesto, resolucion de fechas) estan definidas en el system prompt; el modelo aprendio esas convenciones concretas y requiere enviar siempre el system prompt.
- Solo ingles.
- Licencia Qwen Research License: uso no comercial exclusivamente (investigacion y evaluacion). El uso comercial requiere permisos adicionales del titular de la licencia del modelo base.
- Riesgo de alucinacion en campos no presentes en el mensaje: no se documenta un mecanismo de absteccion para campos ausentes.
- El adaptador depende del modelo base Qwen2.5-3B-Instruct; no es un modelo autonomo.
- No se dispone de informacion sobre sesgos conocidos ni sobre evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oberoi12/Llama-PropIntent-Qwen2.5-3B-QLoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Repositorio de codigo y benchmark: https://github.com/ratishoberoi/propintent-qlora
- Resultados detallados: https://github.com/ratishoberoi/propintent-qlora/blob/master/results/results.md
- Dataset: https://huggingface.co/datasets/oberoi12/propintent-enquiries
- Version GGUF: https://huggingface.co/oberoi12/Llama-PropIntent-Qwen2.5-3B-GGUF
- Demo (Space): https://huggingface.co/spaces/oberoi12/propintent
