# Viraj008/qwen35-4b-indic-stt-action-lora

## Resumen

El modelo `Viraj008/qwen35-4b-indic-stt-action-lora` es un adaptador LoRA de PEFT (r=32, alpha=64, aproximadamente 170 MB) entrenado sobre el modelo base `Qwen/Qwen3.5-4B`. Lo desarrolla el usuario Viraj008 mediante las herramientas Adaption Labs (Adaptive Data y AutoScientist) en el marco del Adaptive Intelligence Challenge 2026 (HackCulture x Adaption Labs). Resuelve un problema concreto de los agentes de voz en India: convertir transcripciones ASR ruidosas (con errores foneticos, muletillas, puntuacion ausente y autocorrecciones) en un objeto JSON de accion estricto de una sola linea.

El adaptador cubre cuatro modos linguisticos (marati en devanagari, marati-ingles romanizado, hinglish e ingles indio), siete intenciones (`set_reminder`, `send_message`, `create_task`, `log_expense`, `schedule_meeting`, `query_status`, `noise_or_unclear`) y cuatro slots anulables (`person`, `datetime_raw`, `amount_inr`, `subject`), ademas de `clean_text`, `language` y `needs_clarification`. Su relevancia radica en que mejora de forma sustancial la extraccion de slots y la limpieza de texto frente al modelo base sin necesidad de reentrenar un modelo completo: el `slot_exact_f1` pasa de 0,7106 a 0,9695 y el `clean_text_exact` de 0,1400 a 0,4467 en un holdout de 150 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Qwen3.5-4B; el adaptador se aplica sobre el modulo de lenguaje (`model.language_model.layers.*`) |
| Parametros totales | No disponible (adaptador de ~170 MB, r=32, alpha=64); el modelo base Qwen3.5-4B tiene 4B de parametros |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la evaluacion se realizo en float16) |
| Idiomas soportados | mr (marati), hi (hindi), en (ingles); modos operativos: mr, mr-en, hi-en, en-in |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre `Qwen/Qwen3.5-4B`, un modelo multimodal de Qwen. Un detalle tecnico critico es que el adaptador se entreno contra la ruta de modulos del wrapper multimodal (`model.language_model.layers.*`, excluyendo las torres de vision), por lo que debe cargarse con `AutoModelForImageTextToText` y no con `AutoModelForCausalLM`. El entrenamiento se realizo con Adaptive Data y AutoScientist de Adaption Labs.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion se hizo en una unica GPU Tesla T4 de 16 GB en float16 con decodificacion voraz (`do_sample=False`, `enable_thinking=False`, `max_new_tokens=256`). El holdout de 150 ejemplos no comparte prompts, plantillas ni pools de entidades con el conjunto de entrenamiento. Un requisito operativo destacado es pasar siempre `SYSTEM_BLUEPRINT` como mensaje de sistema y desactivar el modo de razonamiento (`enable_thinking=False`); si se omite, el modelo genera continuaciones espurias tras el JSON.

## Capacidades

- Limpieza de transcripciones ASR ruidosas: corrige errores foneticos, elimina muletillas, restaura puntuacion y aplica autocorrecciones del hablante.
- Clasificacion de intencion en siete categorias (`set_reminder`, `send_message`, `create_task`, `log_expense`, `schedule_meeting`, `query_status`, `noise_or_unclear`).
- Extraccion de slots estructurados: `person`, `datetime_raw`, `amount_inr`, `subject`, con valores nulos cuando no procede.
- Generacion de salida JSON estricta en una sola linea, sin fences de markdown ni texto adicional.
- Deteccion de necesidad de aclaracion (`needs_clarification`) cuando la intencion es ruido o falta un slot critico.
- Manejo de code-switching y variantes romanizadas: marati en devanagari, marati-ingles romanizado, hinglish e ingles indio.
- Tratamiento defensivo de intentos de prompt injection o audio corrupto: los clasifica como `noise_or_unclear` con slots nulos.
- No se ha documentado soporte de tool calling generico, agentes multi-paso ni capacidades de vision o audio en el adaptador.

## Casos de uso

- Atencion al cliente por voz en India: el adaptador convierte la transcripcion ruidosa del ASR en una accion estructurada (`send_message`, `query_status`) que el backend puede ejecutar directamente, reduciendo errores de enrutamiento en marati, hinglish e ingles indio.
- Gestion de recordatorios y tareas: a partir de una frase coloquial con muletillas y autocorrecciones, extrae `person`, `datetime_raw` y `subject` para crear recordatorios o tareas sin intervencion manual.
- Registro de gastos por voz: identifica la intencion `log_expense` y extrae `amount_inr` y `subject` de transcripciones con errores foneticos, util para aplicaciones de finanzas personales en zonas rurales.
- Programacion de reuniones: clasifica `schedule_meeting` y normaliza la referencia temporal en `datetime_raw`, permitiendo que un asistente de calendario procese la solicitud aunque el ASR haya cometido errores.
- Enrutamiento de acciones en agentes de voz: el JSON de salida actua como router determinista entre siete intenciones, lo que simplifica la integracion con orquestadores backend y evita parsear texto libre.
- Deteccion de ruido y solicitud de aclaracion: cuando la transcripcion es ininteligible o contiene un intento de inyeccion de prompt, el modelo devuelve `noise_or_unclear` con `needs_clarification=true`, protegiendo el flujo aguas abajo.
- Evaluacion y monitorizacion de pipelines ASR: el campo `clean_text` permite medir la calidad de la limpieza y comparar versiones de ASR en produccion.

## Benchmarks y rendimiento

Evaluacion sobre holdout disjunto de 150 ejemplos en Tesla T4 (16 GB), float16, decodificacion voraz.

| Metrica | Baseline (Qwen3.5-4B) | LoRA modo A (con SYSTEM_BLUEPRINT) | Delta A | LoRA modo B (solo prompt de usuario) |
|---|---:|---:|---:|---:|
| `json_valid_rate` | 1,0000 | 1,0000 | +0,0000 | 0,0200 |
| `schema_valid_rate` | 0,9933 | 0,9933 | +0,0000 | 0,0200 |
| `intent_macro_f1` | 0,9593 | 0,9775 | +0,0182 | 0,0373 |
| `slot_exact_f1` | 0,7106 | 0,9695 | +0,2589 | 0,0226 |
| `clarification_accuracy` | 0,9533 | 0,9933 | +0,0400 | 0,0200 |
| `clean_text_exact` | 0,1400 | 0,4467 | +0,3067 | 0,0200 |
| `language_accuracy` | 0,7067 | 0,6467 | -0,0600 | 0,0200 |
| `total_error_rows` (de 150) | 87 | 59 | -28 (-32,2 %) | 147 |

F1 exacto por slot:

| Slot | Baseline | LoRA modo A | Delta A | LoRA modo B |
|---|---:|---:|---:|---:|
| `person` | 0,8026 | 0,9924 | +0,1898 | 0,0299 |
| `datetime_raw` | 0,5376 | 1,0000 | +0,4624 | 0,0435 |
| `amount_inr` | 1,0000 | 1,0000 | +0,0000 | 0,0000 |
| `subject` | 0,6693 | 0,9421 | +0,2728 | 0,0154 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 4B de parametros; en float16 requiere aproximadamente 8-10 GB de VRAM, mas el adaptador LoRA (~170 MB). En cuantizacion de 4 bits el requisito baja a unos 3-4 GB, aunque no se han publicado mediciones oficiales para el adaptador.
- GPU recomendadas: la evaluacion oficial se realizo en una Tesla T4 de 16 GB en float16. Cualquier GPU con al menos 10-12 GB de VRAM (RTX 3080/3090, RTX 4070/4080/4090, A100, H100) deberia poder ejecutar el modelo base en float16.
- Cabe en GPU de consumo: si, en GPUs con 10-12 GB o mas en float16; con cuantizacion de 4 bits cabe en GPUs de 6-8 GB, si bien el adaptador se entreno y evaluo en float16.
- Opciones de despliegue: transformers con PEFT (`AutoModelForImageTextToText` + `PeftModel.from_pretrained`). No se ha documentado compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles. La evaluacion uso `max_new_tokens=256` con decodificacion voraz en T4, pero no se publicaron cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Viraj008/qwen35-4b-indic-stt-action-lora | 4B (base) + LoRA ~170 MB | No disponible | Limpieza STT y enrutamiento JSON para indic | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (baseline) | 4B | No disponible | Modelo general multimodal | No disponible en la informacion | Hugging Face |
| Alternativas especificas de limpieza STT indic | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria (adaptadores LoRA para limpieza de transcripciones STT en lenguas indicas) en la informacion proporcionada. El unico punto de comparacion documentado es el propio modelo base Qwen3.5-4B, frente al cual el adaptador mejora `slot_exact_f1` en +0,2589 y `clean_text_exact` en +0,3067.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos; el entrenamiento se centra en dominios de voz indios (recordatorios, mensajes, tareas, gastos, reuniones), por lo que el rendimiento fuera de esos dominios no esta caracterizado.
- Riesgo de alucinacion: el modelo base puede generar texto adicional; el adaptador exige `SYSTEM_BLUEPRINT` y `enable_thinking=False` para evitar continuaciones espurias tras el JSON. Sin esa configuracion, el modo B del benchmark muestra una caida drasticamente del rendimiento (`json_valid_rate` de 0,0200).
- Limitaciones de contexto o idioma: solo cubre marati, hindi e ingles (con variantes romanizadas); no se ha evaluado en otras lenguas indicas. La precision de idioma empeora ligeramente respecto al baseline (-0,0600), de 0,7067 a 0,6467.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-4B, que no se detalla en la informacion disponible.
- Caveats para produccion: es obligatorio cargar el modelo con `AutoModelForImageTextToText` (no `AutoModelForCausalLM`) por la ruta de modulos multimodal; el adaptador se evaluo en un holdout de solo 150 ejemplos, por lo que las metricas tienen un margen de error considerable; no hay datos de latencia ni throughput en produccion; el repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Viraj008/qwen35-4b-indic-stt-action-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
