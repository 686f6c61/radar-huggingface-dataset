# oberoi12/Llama-PropIntent-Qwen2.5-3B-QLoRA

## Resumen

Llama-PropIntent-Qwen2.5-3B-QLoRA es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen2.5-3B-Instruct, desarrollado por el usuario oberoi12. Su funcion es convertir consultas inmobiliarias del Reino Unido, redactadas en estilo WhatsApp o correo electronico, en JSON estricto validado con Pydantic. Resuelve el problema de la extraccion de informacion estructurada (intent, presupuesto, ubicacion, numero de habitaciones, fecha de mudanza, mascotas, preguntas) a partir de texto libre conversacional, un caso tipico en el sector proptech.

El modelo no es un modelo fundacional nuevo: es un adaptador de bajo rango (r=16) que modifica el comportamiento del Qwen2.5-3B-Instruct para que respete un esquema fijo y unas reglas de etiquetado definidas en un system prompt fijo. Con solo 3.000 ejemplos sinteticos de entrenamiento, el autor reporta una mejora sustancial frente al modelo base y frente a un Qwen2.5-32B con prompting y decodificacion por esquema JSON.

Es relevante ahora porque demuestra que un adaptador pequeno (3B parametros, repo de 0,1 GB) puede superar en una tarea de extraccion estructurada a modelos mucho mayores, con una latencia mediana de 549 ms, lo que lo hace viable para despliegue en produccion de bajo coste. La licencia del modelo base (Qwen Research License) restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA (QLoRA, 4-bit NF4) |
| Parametros totales | 3B (modelo base) + adaptador LoRA r=16, alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso max length 1024) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para entrenamiento; GGUF 4-bit para inferencia en CPU (repo separado) |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-research (Qwen Research License), solo uso no comercial |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repo separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. El entrenamiento uso QLoRA con cuantizacion 4-bit NF4 del modelo base, LoRA con r=16, alpha=32, dropout de 0,05 y proyecciones q/k/v/o/gate/up/down. Los datos son 3.000 consultas sinteticas de entrenamiento y 300 de validacion del dataset oberoi12/propintent-enquiries. El objetivo fue SFT solo sobre las completaciones (tokens de prompt enmascarados), usando Unsloth y el SFTTrainer de TRL, con AdamW de 8 bits, learning rate 2e-4, scheduler coseno, 3% de warmup, batch efectivo de 16, 3 epocas y longitud maxima de 1024 tokens. El checkpoint se selecciono por perdida de validacion (0,0050). El entrenamiento completo se ejecuto en una unica NVIDIA GeForce RTX 5090 en 13,4 minutos de reloj, con un pico de 27,46 GB de VRAM.

La innovacion principal no es arquitectonica sino de especializacion: el adaptador aprende las convenciones de etiquetado (precedencia de intenciones, semantica de presupuesto, resolucion de fechas relativas contra una linea "Today") definidas en un system prompt fijo que debe enviarse siempre. El modelo produce JSON que se puede validar directamente con Pydantic.

## Capacidades

- Extraccion de informacion estructurada a JSON estricto a partir de texto conversacional.
- Clasificacion de intencion en seis categorias: book_viewing, ask_question, make_offer, request_callback, cancel_viewing y general_enquiry.
- Extraccion de campos: listing_type, budget_min, budget_max, budget_period, location, bedrooms_min, move_in_date, pets, viewing_windows y questions.
- Resolucion de fechas relativas contra una linea de fecha de referencia ("Today").
- Generacion de texto conversacional heredada del modelo base Qwen2.5-3B-Instruct.
- Soporte de tool calling y function calling: no disponible de forma especifica en la informacion proporcionada (heredado del modelo base, no documentado para el adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidad especial: salida validada con Pydantic y esquema fijo; no se documenta modo thinking, vision ni audio.

## Casos de uso

- Triaje automatico de consultas inmobiliarias: el adaptador clasifica cada mensaje entrante de WhatsApp o correo en una de las seis intenciones y extrae los campos relevantes, permitiendo enrutar la consulta al equipo adecuado (agente comercial, soporte o gestion de visitas).
- Extraccion de presupuesto y ubicacion para matching de propiedades: a partir de budget_min, budget_max, budget_period, location y bedrooms_min, un sistema de recomendacion puede filtrar el inventario de inmuebles y proponer candidatos sin intervencion humana.
- Gestion de solicitudes de visita: los campos viewing_windows y move_in_date permiten agendar visitas automaticamente en la agenda de los agentes, resolviendo fechas relativas como "sat morning" o "8 February".
- Deteccion de ofertas y negociacion: la intencion make_offer junto con budget_min y budget_max permite disparar flujos de contraoferta o alertas al propietario cuando un inquilino propone una cifra concreta.
- Atencion al cliente automatizada: el campo questions recoge las preguntas del usuario ("Are bills included?"), que pueden responderse desde una base de conocimiento o derivarse a un humano, manteniendo el contexto de la conversacion.
- Procesamiento por lotes de bandejas de entrada: con 549 ms de latencia mediana y 100% de JSON valido en el conjunto de prueba, el adaptador puede procesar grandes volumenes de mensajes historicos para poblar un CRM con datos estructurados.
- Despliegue en infraestructura ligera: el adaptador sobre 3B parametros y su version GGUF 4-bit permiten ejecutarlo en portatiles o CPU mediante llama.cpp, Ollama o LM Studio, util para prototipos y equipos sin GPU dedicada.

## Benchmarks y rendimiento

Resultados sobre las mismas 400 consultas de test reservadas, mismo system prompt y decodificacion greedy:

| Sistema | JSON valido | Precision de intencion | Slot micro-F1 | Exact match | Latencia p50 |
|---|---:|---:|---:|---:|---:|
| Qwen2.5-3B-Instruct, zero-shot | 83,5% | 51,7% | 0,754 | 16,2% | 545 ms |
| Qwen2.5-3B-Instruct, 5-shot | 86,8% | 69,5% | 0,847 | 35,2% | 469 ms |
| Qwen2.5-3B-Instruct, retrieved 5-shot | 93,8% | 73,5% | 0,873 | 44,2% | 463 ms |
| Este adaptador (zero-shot) | 100,0% | 97,0% | 0,978 | 87,2% | 549 ms |
| Qwen2.5-32B-Instruct-AWQ, 5-shot + JSON-schema decoding | 98,5% | 86,8% | 0,925 | 59,5% | 1289 ms |

Frente al modelo de 32B con prompting, el adaptador es 2,3 veces mas rapido en la mediana y obtiene 5,3 puntos mas de slot-F1. Frente a su propio modelo base, gana 22,4 puntos de slot-F1 y pasa de 83,5% a 100,0% de JSON valido.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,1 GB; el modelo base Qwen2.5-3B-Instruct en FP16 requiere aproximadamente 6 GB, y en 4-bit alrededor de 2-3 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16; NVIDIA RTX 4090, A100 o H100 para despliegues de mayor throughput. El entrenamiento se realizo en una RTX 5090 con 27,46 GB de pico.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4070, RTX 4090, y en version GGUF 4-bit en portatiles y CPU.
- Opciones de despliegue: transformers + PEFT, vLLM con `--enable-lora --max-lora-rank 16`, llama.cpp, Ollama y LM Studio mediante el GGUF de oberoi12/Llama-PropIntent-Qwen2.5-3B-GGUF.
- Latencia y throughput: 549 ms de latencia mediana en el conjunto de prueba (frente a 1289 ms del 32B AWQ); el throughput no se documenta en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Slot-F1 (test) | JSON valido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-3B + LoRA) | 3B | no disponible | 0,978 | 100,0% | qwen-research (no comercial) | Hugging Face, GGUF |
| Qwen2.5-3B-Instruct (base) | 3B | no disponible | 0,754 (zero-shot) | 83,5% | qwen-research | Hugging Face |
| Qwen2.5-32B-Instruct-AWQ | 32B | no disponible | 0,925 (5-shot + schema) | 98,5% | qwen-research | Hugging Face |

La comparativa se limita a los sistemas evaluados por el autor en el mismo conjunto de prueba; no se dispone de datos de otros adaptadores de extraccion estructurada comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado solo con consultas sinteticas; la precision sobre trafico real de bandejas de entrada sera inferior a la reportada.
- Dominio unico (propiedades del Reino Unido) y un unico esquema fijo; no generaliza a otros dominios sin reentrenamiento.
- Las convenciones de etiquetado (precedencia de intenciones, semantica de presupuesto, resolucion de fechas) estan definidas en el system prompt; el modelo aprendio esas convenciones concretas y hay que enviar siempre ese prompt.
- Solo ingles.
- Licencia Qwen Research License: uso exclusivamente no comercial (investigacion y evaluacion). El uso comercial requiere licencia aparte del titular de Qwen.
- Los datos de entrenamiento se generaron con Meta Llama 3.1 bajo la Llama 3.1 Community License, lo que anade condiciones adicionales.
- Riesgo de alucinacion en campos no presentes en el mensaje: el modelo puede rellenar slots con valores inventados, aunque el JSON sea valido; conviene validar con Pydantic y con reglas de negocio.
- Sin datos publicados sobre sesgos demograficos o linguisticos especificos del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oberoi12/Llama-PropIntent-Qwen2.5-3B-QLoRA
- Codigo y benchmark completo: https://github.com/ratishoberoi/propintent-qlora
- Resultados detallados: https://github.com/ratishoberoi/propintent-qlora/blob/master/results/results.md
- Dataset: https://huggingface.co/datasets/oberoi12/propintent-enquiries
- Demo en vivo: https://huggingface.co/spaces/oberoi12/propintent
- Version GGUF: https://huggingface.co/oberoi12/Llama-PropIntent-Qwen2.5-3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Licencia Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B
