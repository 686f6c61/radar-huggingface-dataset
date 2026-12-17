# sunnyadn/qwen3-4b-tz-genshift-worked-B_s1

## Resumen

`sunnyadn/qwen3-4b-tz-genshift-worked-B_s1` es un adaptador LoRA de rango 32 entrenado sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`, desarrollado por el usuario sunnyadn para la competicion White Circle Halo (pista de post-entrenamiento `ft-hf`). El adaptador esta especializado en una tarea muy concreta: resolver problemas de programacion de reuniones con zonas horarias, recorriendo cada calendario paso a paso y devolviendo la hora de reunion mas temprana en formato JSON (o `null` si ninguna encaja).

El entrenamiento se realizo con Halo 1.3.0 sobre una instancia H100 en Modal, usando 1.980 filas de entrenamiento (de un total de 2.000, con 20 reservadas) del dataset `sunnyadn/tz-meeting-genshift` (generador B, semilla 1), durante 570 pasos de optimizador y 3 epocas. El resultado es un adaptador ligero (repo de 0,1 GB) que mejora la precision en la tarea objetivo del 13,65% al 69,10%, a costa de degradar otras capacidades del modelo base.

Su relevancia radica en que documenta de forma transparente el intercambio entre especializacion y regresion: el adaptador gana 1.109 respuestas correctas en la tarea de zonas horarias, pero pierde rendimiento en GSM8K, IFEval y tool calling (BFCL). Es un caso de estudio util para quien evalue tecnicas de fine-tuning selectivo sobre modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA sobre base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limite de generacion configurado en 2.048 tokens nuevos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 acoplado a `Qwen/Qwen3-4B-Instruct-2507`, un transformer denso de 4.000 millones de parametros. No se modifica la arquitectura base: el adaptador anade matrices de bajo rango en las capas del modelo para especializarlo en la tarea de programacion con zonas horarias.

El entrenamiento se ejecuto con Halo 1.3.0 sobre una H100, con 570 pasos de optimizador y 3 epocas sobre 1.980 filas de `sft_worked/B_s1.jsonl` (generador B, semilla 1) del dataset `sunnyadn/tz-meeting-genshift`. El autor indica que es un reentrenamiento del run B_s1 del estudio con la receta actualizada en `competition/gen_shift/train_worked.sh`, y que los pesos difieren del run original. No se documentan tecnicas de RLHF ni DPO. La innovacion destacable es metodologica: el adaptador se entrena con trazas paso a paso generadas por un solver ("worked" solutions) para forzar razonamiento explicito antes de emitir el JSON final.

## Capacidades

- Generacion de texto y razonamiento paso a paso orientado a tareas de calendario y zonas horarias.
- Resolucion de problemas de programacion de reuniones: recorre cada calendario, compara offsets UTC y devuelve la hora mas temprana en JSON o `null`.
- Salida estructurada en JSON.
- Capacidades heredadas del modelo base Qwen3-4B-Instruct-2507 (generacion general, codigo, matematicas, multilingue), aunque degradadas por el fine-tuning.
- Soporte de tool calling: presente en el modelo base, pero reducido tras el entrenamiento (23 errores mas que el base en 640 preguntas BFCL).
- No dispone de vision, audio ni modo thinking especifico documentado.

## Casos de uso

- Programacion automatica de reuniones entre participantes en distintas zonas horarias: el adaptador recorre los calendarios y devuelve la franja mas temprana compatible en JSON, listo para insertar en un sistema de agenda.
- Integracion en asistentes de calendario: como componente especializado que recibe disponibilidades y devuelve una propuesta de hora, delegando el resto de la conversacion al modelo base o a otro componente.
- Automatizacion de coordinacion de equipos distribuidos: en pipelines que procesan solicitudes de reunion por lotes y necesitan una respuesta determinista (el autor verifico que las respuestas coinciden entre semillas de decodificacion 0, 1 y 2).
- Evaluacion de tecnicas de fine-tuning selectivo: caso de estudio reproducible para medir el intercambio entre especializacion y regresion en tareas no objetivo.
- Generacion de datos sinteticos de razonamiento: las trazas paso a paso del adaptador pueden servir como ejemplos para destilar en modelos mayores.
- Pruebas de robustez de agentes: util para validar como un modelo pequeno especializado se comporta como sub-agente dentro de un sistema mayor con tool calling.

## Benchmarks y rendimiento

| Benchmark | Base (Qwen3-4B-Instruct-2507) | Adaptador B_s1 |
|---|---|---|
| Tarea tz (2.000 preguntas) | 273/2.000 (13,65%) | 1.382/2.000 (69,10%) |
| Tarea tz, subconjunto H (407 preguntas resolubles con >=2 offsets UTC) | 2 correctas | 266 correctas |
| BFCL tool-use (640 preguntas) | referencia | 23 errores mas que el base |
| IFEval prompt-strict | 84,1% | 79,3% |
| GSM8K 8-shot strict | 92,8% | 85,3% |
| GSM8K zero-shot (boxed answer) | 93,6% | 57,2% |
| GSM8K zero-shot (last number) | 80,8% | 78,8% |
| MMLU | no finalizado | no finalizado |

Nota del autor: de la ganancia neta de 1.109 respuestas correctas, 1.040 corresponden a preguntas en las que el modelo base agotaba el presupuesto de tokens. En el 34,6% de las respuestas del adaptador no se encontro un numero en caja parseable para el scorer de GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al ser un adaptador LoRA sobre un modelo de 4B, los requisitos son los del modelo base (tipicamente 8-16 GB en funcion de la cuantizacion).
- GPU recomendadas: no especificadas; el entrenamiento se realizo en una H100.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; un modelo de 4B suele caber en RTX 3090/4090 con cuantizacion, pero no hay datos verificados para este adaptador.
- Opciones de despliegue: el autor documenta el flujo con Halo 1.3.0 (`competition/gen_shift/eval.sh --skill tz_worked`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El presupuesto de generacion por defecto es de 2.048 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea tz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sunnyadn/qwen3-4b-tz-genshift-worked-B_s1 | LoRA r32 sobre 4B | no disponible | 69,10% | Apache 2.0 | Hugging Face (42 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 13,65% | Apache 2.0 | Hugging Face |
| Otros adaptadores de la competicion Halo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Regresion en capacidades generales: GSM8K zero-shot cae del 93,6% al 57,2% al puntuar la respuesta en caja, e IFEval prompt-strict baja del 84,1% al 79,3%.
- Peor rendimiento en tool calling: 23 errores mas que el modelo base en 640 preguntas BFCL, lo que desaconseja su uso como agente general.
- El 34,6% de las respuestas no contienen un numero en caja parseable para el scorer de GSM8K, lo que indica problemas de formato en tareas matematicas.
- Gran parte de la mejora en la tarea objetivo proviene de preguntas donde el modelo base agotaba el presupuesto de tokens; la ganancia real de razonamiento es menor de lo que sugiere el salto bruto.
- MMLU no se completo, por lo que no hay evaluacion de conocimiento general.
- El adaptador esta especializado en una unica tarea (programacion con zonas horarias) y no debe usarse como modelo generalista.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las limitaciones del modelo base Qwen3-4B-Instruct-2507.
- El adaptador se distribuye como pesos PEFT/LoRA: requiere cargar el modelo base para su uso.

## Enlaces

- Hugging Face: https://huggingface.co/sunnyadn/qwen3-4b-tz-genshift-worked-B_s1
- Dataset: https://huggingface.co/datasets/sunnyadn/tz-meeting-genshift
- Write-up: https://huggingface.co/spaces/sunnyadn/generator-shift-writeup
- Repositorio Halo (rama ft-genshift): https://github.com/sunnyadn/halo/tree/ft-genshift
- Respuestas guardadas: https://github.com/sunnyadn/halo/tree/ft-genshift/competition/gen_shift/measurements/worked
- Codigo de scoring: https://github.com/sunnyadn/halo/blob/ft-genshift/competition/gen_shift/worked_score.py
