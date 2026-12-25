# Viraj008/qwen35-4b-indic-stt-action-lora

## Resumen

`qwen35-4b-indic-stt-action-lora` es un adaptador LoRA de PEFT (r=32, alpha=64, ~170 MB) entrenado sobre `Qwen/Qwen3.5-4B` por el autor Viraj008 con la plataforma Adaption Labs (Adaptive Data + AutoScientist) en el marco del Adaptive Intelligence Challenge 2026 (HackCulture x Adaption Labs). El adaptador resuelve un problema concreto de los agentes de voz en la India: convertir transcripciones ASR ruidosas —con errores fonéticos, muletillas, autocorrecciones, falta de puntuación y alternancia de idiomas— en un objeto JSON de acción minificado de una sola línea.

El adaptador cubre cuatro modos de idioma: maratí en devanagari (`mr`), maratí-inglés romanizado (`mr-en`), hinglish (`hi-en`) e inglés indio (`en-in`), con siete intenciones (`set_reminder`, `send_message`, `create_task`, `log_expense`, `schedule_meeting`, `query_status`, `noise_or_unclear`) y cuatro slots anulables (`person`, `datetime_raw`, `amount_inr`, `subject`) más `clean_text`, `language` y `needs_clarification`.

Es relevante porque demuestra que una adaptación LoRA de ~170 MB sobre un modelo base de 4B puede conseguir F1 macro de intención de 1,0000 y 96,0 % de exactitud funcional (144/150) en un holdout congelado de `n=150`, partiendo de un base con 80/150 de exactitud funcional y 0,7106 de F1 de slots. La clave técnica es un detalle de despliegue: usar `stop_strings=["\n"]` en la generación para evitar que el modelo continúe tras el objeto JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer multimodal Qwen (capa `model.language_model.layers.*`, torres de visión excluidas) |
| Parametros totales | No disponible (modelo base Qwen/Qwen3.5-4B; adaptador LoRA de ~170 MB, rango r=32, alpha=64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible (repo en safetensors; la evaluación se realizó en float16) |
| Idiomas soportados | `mr` (maratí, devanagari), `hi`, `en`; con modos de salida `mr`, `mr-en`, `hi-en`, `en-in` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere el base `Qwen/Qwen3.5-4B`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-4B`, un modelo transformer multimodal. Según la model card, AutoScientist entrenó el LoRA contra la ruta de módulos del wrapper multimodal (`model.language_model.layers.*`, excluyendo las torres de visión), por lo que la carga correcta exige `AutoModelForImageTextToText` y no `AutoModelForCausalLM`. El adaptador tiene rango 32 y alpha 64, con un tamaño de repositorio de 0,2 GB.

El dataset y el entrenamiento proceden de la plataforma Adaption Labs (Adaptive Data + AutoScientist): no se detalla en la información disponible el número de tokens ni la composición exacta del conjunto. Las ablaciones indican que se compararon configuraciones con `r=16` y `lr=2.5e-5` (v2-B) y una variante con 3.200 filas y `r=32` (v3-B), frente a la v1-B publicada. La evaluación se hizo en una única GPU Tesla T4 de 16 GB en float16, con decodificación greedy (`do_sample=False`, `enable_thinking=False`, `max_new_tokens=256`), sobre un holdout congelado de `n=150` sin solapamiento de prompts, plantillas ni entidades con el entrenamiento. No se menciona el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Post-procesado de transcripciones ASR: normaliza texto ruidoso con errores fonéticos, muletillas, autocorrecciones y puntuación ausente.
- Enrutado de acciones a JSON estructurado: genera un único objeto JSON minificado y de una sola línea conforme a un esquema estricto.
- Clasificación de intenciones en 7 clases: `set_reminder`, `send_message`, `create_task`, `log_expense`, `schedule_meeting`, `query_status`, `noise_or_unclear`.
- Extracción de slots: `person`, `datetime_raw`, `amount_inr`, `subject` (todos anulables), además de `clean_text`, `language` y `needs_clarification`.
- Manejo de code-switching: cuatro modos de salida (`mr`, `mr-en`, `hi-en`, `en-in`), con exactitud de idioma de 0,9467 en el modo B.
- Generación en modo no pensamiento (`enable_thinking=False`), con dos modos de inferencia: Mode B (solo transcripción del usuario, requiere `stop_strings=["\n"]`) y Mode A (con prompt de sistema `SYSTEM_BLUEPRINT`, parada natural en EOS).
- Tool calling y uso de agentes de varios pasos: no disponibles como capacidades documentadas del adaptador; la salida estructurada JSON permite integrarlo en pipelines de acción, pero no se documenta function calling nativo.

## Casos de uso

- Atención al cliente por voz en maratí: el adaptador convierte la transcripción ASR de una llamada en una acción ejecutable (`query_status`, `send_message`) con la entidad y el texto limpio, reduciendo el trabajo de normalización aguas abajo.
- Asistente de recordatorios y agendas: `set_reminder` y `schedule_meeting` extraen `datetime_raw`, `person` y `subject` en un JSON de una línea que se valida directamente contra el esquema antes de escribir en el calendario.
- Registro de gastos dictados: `log_expense` extrae `amount_inr` y `subject` de transcripciones en hinglish o inglés indio; es útil cuando el usuario dicta mezclando idiomas y el ASR introduce errores fonéticos.
- Enrutado de intenciones en agentes telefónicos multilingües: con 7 intenciones y exactitud funcional del 96,0 % en el holdout, el adaptador decide si la transcripción debe crear una tarea, enviar un mensaje o marcar `noise_or_unclear` para pedir aclaración.
- Limpieza y almacenamiento de transcripciones: `clean_text` y `language` permiten guardar una versión normalizada de la transcripción con la etiqueta de modo de idioma, mejorando la búsqueda posterior.
- Detección de ambigüedad antes de actuar: el campo `needs_clarification` permite al sistema solicitar confirmación al usuario en lugar de ejecutar una acción con slots incompletos; la exactitud de la bandera es de 0,9933 en el modo B.
- Despliegue en infraestructura modesta: el adaptador requiere solo ~170 MB adicionales sobre el base y la evaluación se hizo en una T4 de 16 GB en float16; encaja en entornos de inferencia con presupuesto de VRAM limitado.

## Benchmarks y rendimiento

Evaluación en una Tesla T4 de 16 GB, float16, greedy, `enable_thinking=False`, `max_new_tokens=256`, holdout congelado `n=150`. La tabla "Stop-Guarded Comparison" usa `stop="\n"` o `raw_decode`, con 0 discrepancias en las 900 predicciones.

| Modelo | JSON | Schema | Intent Macro-F1 | Slot Exact F1 | Clar Acc | Clean Exact | Lang Acc | Filas con error | Exact. funcional |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Base (`Qwen/Qwen3.5-4B`) | 1,0000 | 0,9933 | 0,9593 | 0,7106 | 0,9533 | 0,1400 | 0,7067 | 87 | 80/150 |
| v1-A (con `SYSTEM_BLUEPRINT`) | 1,0000 | 0,9933 | 0,9775 | 0,9695 | 0,9933 | 0,4467 | 0,6467 | 59 | 140/150 |
| v1-B (este repo + `stop="\n"`) | 1,0000 | 1,0000 | 1,0000 | 0,9771 | 0,9933 | 0,3400 | 0,9467 | 14 | 144/150 (96,0 %) |
| v2-B (ablación: `r=16`, `lr=2.5e-5`) | 1,0000 | 0,9133 | 0,9383 | 0,8434 | 0,8867 | 0,3733 | 0,8600 | 47 | 108/150 |
| v3-B (ablación: 3.200 filas, `r=32`) | 1,0000 | 1,0000 | 1,0000 | 0,9580 | 1,0000 | 0,3800 | 0,9200 | 22 | 139/150 |
| v3-A (con `SYSTEM_BLUEPRINT`) | 1,0000 | 1,0000 | 0,9743 | 0,9602 | 1,0000 | 0,4867 | 0,4067 | 93 | 137/150 |

Puntuaciones sin guarda de parada (antes de `stop_strings=["\n"]`):

- v1-B (raw): `json_valid_rate` 0,0200 -> 1,0000; schema 0,0200 -> 1,0000; `intent_macro_f1` 0,0373 -> 1,0000; `slot_exact_f1` 0,0226 -> 0,9771; `language_accuracy` 0,0200 -> 0,9467; `total_error_rows` 147 -> 14.
- v3-B (raw): `json_valid_rate` 0,8000 -> 1,0000 (30/30 desbordamientos verificados con JSON válido en la línea 1 seguido de `\n`); `intent_macro_f1` 0,8569 -> 1,0000; `slot_exact_f1` 0,8419 -> 0,9580; `language_accuracy` 0,7200 -> 0,9200; `total_error_rows` 50 -> 22.

El desglose por slot (`v1-A` frente a `v1-B` con guarda frente a `v3-B` con guarda) aparece truncado en la información proporcionada, por lo que no se reproduce completo.

## Requisitos de hardware

- VRAM estimada para inferencia: ~170 MB adicionales para el adaptador LoRA sobre el modelo base `Qwen/Qwen3.5-4B`. En float16, el base de 4B requiere del orden de 8-9 GB, aunque el dato exacto de VRAM del base no se detalla en la información disponible.
- GPU recomendadas: la evaluación del autor se ejecutó en una Tesla T4 de 16 GB en float16, por lo que una T4 de 16 GB es un entorno soportado. No se indican otras GPU concretas en la información disponible.
- GPU de consumo: cabe en tarjetas con 16 GB o más (por ejemplo, series con 16 GB de VRAM) ejecutando el base en float16; para 8 GB sería necesaria cuantización del base, no documentada aquí.
- Opciones de despliegue: `transformers` + `peft` con `AutoModelForImageTextToText`, `enable_thinking=False` y `stop_strings=["\n"]` (con `tokenizer=tokenizer` obligatorio). No se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La evaluación fija `max_new_tokens=256` y decodificación greedy.

## Comparativa con modelos similares

| Variante | Parámetros adaptador | JSON | Intent Macro-F1 | Slot Exact F1 | Lang Acc | Exact. funcional | Licencia |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| v1-B (publicada, + `stop="\n"`) | r=32, alpha=64, ~170 MB | 1,0000 | 1,0000 | 0,9771 | 0,9467 | 144/150 | Apache 2.0 |
| v1-A (con `SYSTEM_BLUEPRINT`) | r=32, alpha=64 | 1,0000 | 0,9775 | 0,9695 | 0,6467 | 140/150 | Apache 2.0 |
| v3-B (3.200 filas, r=32) | r=32 | 1,0000 | 1,0000 | 0,9580 | 0,9200 | 139/150 | Apache 2.0 |
| Base `Qwen/Qwen3.5-4B` sin LoRA | no aplica | 1,0000 | 0,9593 | 0,7106 | 0,7067 | 80/150 | Apache 2.0 |

No se dispone en la información proporcionada de modelos comparables de terceros (otros adaptadores LoRA para post-procesado de STT en idiomas indios ni routers de acciones JSON).

## Limitaciones y advertencias

- La salida es JSON de una sola línea y el modelo puede continuar generando tras el `}`; sin `stop_strings=["\n"]` el parseo estricto con `json.loads` cae de 1,0000 a 0,0200 en v1-B. Es obligatorio aplicar la guarda de parada o truncar en el primer salto de línea.
- Debe cargarse con `AutoModelForImageTextToText`, no con `AutoModelForCausalLM`, porque el adaptador se entrenó contra la ruta de módulos del wrapper multimodal.
- El adaptador está especializado en un esquema JSON fijo de 7 intenciones y 4 slots; no es un modelo generalista y su utilidad fuera de ese esquema no está evaluada.
- Los idiomas cubiertos son maratí, hindi e inglés indio (con modos romanizados); no hay evaluación de otros idiomas ni de variedades fuera del dominio IndiA.
- La calidad de limpieza del texto (`clean_text_exact`) es baja en el modo recomendado (0,3400); el modo A mejora a 0,4467 a costa de bajar la exactitud de idioma a 0,6467.
- Riesgo de alucinación de slots no medido de forma específica en la información disponible; el holdout congelado de 150 filas es pequeño para estimar errores raros en producción.
- La evaluación se realizó en una sola T4 y con greedy; rendimiento y estabilidad numérica con cuantización del base no están documentados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene sus propios términos que deben verificarse.
- Sesgos no evaluados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Viraj008/qwen35-4b-indic-stt-action-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Challenge y plataforma: Adaption Labs (Adaptive Data + AutoScientist), Adaptive Intelligence Challenge 2026 (HackCulture x Adaption Labs). No se proporcionan URL concretas en la información disponible.
- Papers, blogs, repos adicionales y demos: no disponibles.
