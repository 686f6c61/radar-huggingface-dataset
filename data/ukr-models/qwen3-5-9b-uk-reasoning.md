# ukr-models/qwen3.5-9b-uk-reasoning

## Resumen

`ukr-models/qwen3.5-9b-uk-reasoning` es un adaptador LoRA (formato PEFT) sobre el modelo base Qwen/Qwen3.5-9B, publicado por el colectivo ukr-models. Su objetivo es que el modelo razone en ucraniano en lugar de en ingles y que responda preguntas de examenes escolares ucranianos (ZNO / NMT: lengua y literatura ucranianas, historia, geografia y matematicas) con una linea final parseable del tipo `Відповідь: …`.

El adaptador se distribuye junto con el tokenizer y la plantilla de chat empleada en el ajuste fino, que abre un bloque de razonamiento mediante etiquetas think. La propuesta es relevante porque cubre un nicho poco atendido: razonamiento en cadena de pensamiento (chain-of-thought) en ucraniano sobre tareas de examen, con datos especificos del sistema educativo ucraniano y evaluacion reservada en examenes recientes.

El repositorio ocupa 1,7 GB y se publica bajo licencia Apache-2.0, la misma del modelo base. El modelo base tiene 9.000 millones de parametros en formato bf16 (unos 19 GB), por lo que el despliegue completo exige GPU de gama alta o cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA/PEFT |
| Parametros totales | 9B en el modelo base; adaptador LoRA de ~1,6 GB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card menciona contextos de 12K tokens para despliegue comodo) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base en bf16) |
| Idiomas soportados | ucraniano (uk) como idioma principal de razonamiento y respuesta; el base soporta multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en safetensors bf16 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen/Qwen3.5-9B, un transformer de 9.000 millones de parametros. El adaptador se aplica con `PeftModel.from_pretrained` y puede fusionarse con `merge_and_unload()` para acelerar la generacion. La plantilla de chat incluida en el repositorio abre un bloque de razonamiento con etiquetas think, donde el modelo escribe su cadena de pensamiento en ucraniano antes de cerrar el bloque y emitir la respuesta final.

El entrenamiento se realizo sobre tareas de examen ZNO/NMT ucranianas y problemas matematicos de GSM8K traducidos al ucraniano (INSAIT-Institute/gsm8k_ukr), con razonamiento paso a paso en ucraniano. Los datasets citados son NLPForUA/dumy-zno-ukrainian-math-history-geo-r1-o1 y NLPForUA/zno-eval. Los examenes de anos recientes se reservaron como conjunto de evaluacion y no se usaron en entrenamiento. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Razonamiento en cadena de pensamiento en ucraniano: el modelo escribe su razonamiento en ucraniano dentro del bloque think antes de responder.
- Resolucion de preguntas de examen ZNO/NMT: opcion unica, seleccion multiple y respuestas numericas, con una linea final parseable `Відповідь: …`.
- Razonamiento adaptativo: solo razona en preguntas de examen, matematicas y opcion multiple; responde directamente a traduccion, comprension lectora, QA factual breve y resumen.
- Matematicas: problemas de palabras estilo GSM8K en ucraniano.
- Traduccion en ambos sentidos (en↔uk).
- Comprension lectora y QA de hechos breves.
- Instrucciones generales en ucraniano.
- No se menciona soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Practica de examenes ZNO/NMT: el modelo genera razonamiento paso a paso en ucraniano y una respuesta final parseable, adecuado para prototipos de tutoria que necesitan mostrar el desarrollo a estudiantes.
- Correccion automatica de respuestas de opcion multiple: la linea `Відповідь: X` permite extraer la respuesta con un parser simple en pipelines de evaluacion.
- Tutoria de matematicas en ucraniano: resuelve problemas de palabras estilo GSM8K con explicacion intermedia, util para generar explicaciones didacticas.
- Traduccion en↔uk y comprension lectora: el modelo responde directamente sin razonamiento cuando la tarea no lo requiere, lo que reduce latencia en tareas de traduccion o resumen.
- Linea base de investigacion en razonamiento en ucraniano: sirve como referencia para estudiar chain-of-thought y evaluacion en ucraniano.
- Asistente general en ucraniano: QA breve e instrucciones generales con la ventaja de razonar en el idioma del usuario.
- Generacion de datos sinteticos de razonamiento en ucraniano: el bloque think en ucraniano puede usarse para crear datasets de entrenamiento o evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los examenes de anos recientes se reservaron para evaluacion (NLPForUA/zno-eval), pero no se proporcionan cifras.

## Requisitos de hardware

- Adaptador LoRA: ~1,6 GB en disco.
- Modelo base en bf16: ~19 GB. La model card indica que 24 GB de VRAM es ajustado y que 40-48 GB es comodo para contextos de 12K tokens.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs de 48 GB; en consumer, RTX 4090 (24 GB) es ajustado en bf16.
- Opciones de despliegue: transformers + PEFT (fusionar con `merge_and_unload()`), vLLM u otros motores tras fusionar el adaptador y guardar el resultado con el tokenizer del repositorio.
- Latencia y throughput: no disponible. Se recomienda sampling con temperatura 0,6, top-p 0,95 y top-k 20; la decodificacion greedy puede provocar bucles en el razonamiento. Permitir hasta 8K tokens nuevos en preguntas dificiles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ukr-models/qwen3.5-9b-uk-reasoning | 9B (base) + LoRA | no disponible | Apache-2.0 | Razonamiento en ucraniano sobre Qwen3.5-9B |
| ukr-models/lapa-12b-uk-reasoning | 12B (base Gemma-3 adaptado) | no disponible | no disponible | Modelo hermano, misma tarea sobre base Gemma-3 adaptada al ucraniano |
| Qwen/Qwen3.5-9B | 9B | no disponible | Apache-2.0 | Modelo base sin ajuste especifico para ucraniano ni examenes ZNO |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en preguntas factuales de historia, geografia o literatura; el razonamiento visible no garantiza correccion.
- La decodificacion greedy puede provocar bucles en el razonamiento; se recomienda sampling (T 0,6, top-p 0,95, top-k 20).
- El modelo esta especializado en ucraniano; el rendimiento en otros idiomas depende del base y no esta evaluado.
- Requiere cargar el modelo base Qwen/Qwen3.5-9B ademas del adaptador; no es un checkpoint autonomo.
- Los textos de examen pertenecen al Centro Ucraniano de Evaluacion de la Calidad Educativa (UCEQA) y no se redistribuyen con el modelo; posibles restricciones de uso sobre contenido de examen.
- Licencia Apache-2.0 heredada del base y de los datasets; verificar atribucion de los datasets de razonamiento y matematicas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ukr-models/qwen3.5-9b-uk-reasoning
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo hermano: https://huggingface.co/ukr-models/lapa-12b-uk-reasoning
- Dataset de examenes: https://huggingface.co/datasets/NLPForUA/dumy-zno-ukrainian-math-history-geo-r1-o1
- Dataset de evaluacion: https://huggingface.co/datasets/NLPForUA/zno-eval
- Dataset GSM8K en ucraniano: https://huggingface.co/datasets/INSAIT-Institute/gsm8k_ukr
