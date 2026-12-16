# Yvthyvq/Liujgoj-Cantonese-Qwen3-8B-SFT-V2

## Resumen

Liujgoj-Cantonese-Qwen3-8B-SFT-V2 es un modelo de generacion de texto derivado de Qwen3-8B, desarrollado por el usuario Yvthyvq, especializado en el manejo de la romanizacion Liujgoj del cantonés (yue). Se trata de un fine-tuning supervisado (SFT) mediante LoRA sobre el checkpoint base `Yvthyvq/Liujgoj-Cantonese-Qwen3-8B-Base-CPT-V2`, que a su vez parte de Qwen3-8B. Su objetivo principal es cubrir tres tareas: traduccion bidireccional entre romanizacion Liujgoj y caracteres chinos, traduccion bidireccional entre Liujgoj e ingles, y correccion de errores en oraciones romanizadas.

El modelo resuelve un nicho muy concreto: el procesamiento de cantonés escrito en el sistema de romanizacion Liujgoj, un formato poco representado en los LLM generalistas. Con 8.000 millones de parametros (heredados de Qwen3-8B) y un contexto de entrenamiento de 2048 tokens, esta pensado para aplicaciones de traduccion, transcripcion y normalizacion de texto cantonés. Su licencia Apache 2.0 facilita su uso comercial y su integracion en pipelines de transformers o TGI.

La relevancia actual radica en que la mayoria de modelos multilingues cubren chino mandarin (zh) y cantonés en caracteres, pero no la romanizacion Liujgoj, lo que limita el acceso a corpus y aplicaciones en ese formato. Este modelo cubre esa laguna con un conjunto de datos curado de 188.274 pares de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B), fine-tuning LoRA |
| Parametros totales | 8B (heredados de Qwen3-8B; recuento sin verificar en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens (cutoff de entrenamiento); contexto nativo de Qwen3-8B no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors, bfloat16) |
| Idiomas soportados | yue (cantonés), zh (chino), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso de 8.000 millones de parametros, y aplica un fine-tuning supervisado con LoRA (rank 8, alpha 16, target modules all-linear) sobre el checkpoint `Yvthyvq/Liujgoj-Cantonese-Qwen3-8B-Base-CPT-V2`. El entrenamiento se realizo con LLaMA-Factory 0.9.6.dev0, tasa de aprendizaje 1e-4 con scheduler cosine y warmup 0.1, batch efectivo de 16 (4 x acumulacion de gradiente 4), 1 epoca, precision bfloat16 y una GPU NVIDIA A800 de 80 GB. El tiempo de entrenamiento fue de 5 horas y 1 minuto.

El conjunto de datos consta de 188.274 ejemplos divididos en train (178.861, 95%) y validacion (9.413, 5%). Se compone de tres subconjuntos: `dataset_rom_han.jsonl` con 136.842 pares (72,7%) para traduccion romanizacion-hanzi, `dataset_rom_en.jsonl` con 40.894 pares (21,7%) para romanizacion-ingles y `correction_dataset.jsonl` con 10.538 pares (5,6%) para correccion. Cada par genera muestras bidireccionales en formato `messages` con plantilla ChatML de Qwen3. Los datos provienen de corpus propios del autor (ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj, ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj, ZoengjYvthgaaij-SaamjgwokYinryih-Liujgoj, ZoengjYvthgaaij-Lukhdingrgei-Liujgoj, HKCanCor-Liujgoj), un corpus de dialogos cantonés de peliculas y fineweb-edu.

Los resultados de entrenamiento muestran una perdida de train de 1,3457 y de evaluacion de 1,2539, con una trayectoria descendente de la perdida de evaluacion (1,423 en el step 2500, 1,311 en el step 5500, 1,254 final), sin signos de sobreajuste.

## Capacidades

- Traduccion bidireccional entre romanizacion Liujgoj y caracteres chinos (hanzi), con buen rendimiento segun la evaluacion manual del autor.
- Traduccion de romanizacion Liujgoj a ingles con calidad valorada como buena.
- Traduccion de ingles a romanizacion Liujgoj con calidad valorada como regular, especialmente en frases largas.
- Correccion de errores en oraciones romanizadas: capacidad presente en el entrenamiento pero con rendimiento bajo segun la evaluacion manual.
- Generacion de texto conversacional en formato chat (ChatML de Qwen3).
- Soporte multilingue limitado a yue, zh y en.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Traduccion de textos cantoness romanizados a caracteres chinos: el modelo convierte oraciones en Liujgoj a hanzi, util para digitalizar corpus o normalizar transcripciones en aplicaciones de procesamiento de lengua cantonesa.
- Traduccion de caracteres chinos a romanizacion Liujgoj: permite generar transcripciones romanizadas de textos en hanzi, util en herramientas de aprendizaje de cantonés o en sistemas de lectura asistida.
- Traduccion de Liujgoj a ingles: facilita la comprension de contenido cantonés romanizado por parte de hablantes de ingles, por ejemplo en subtitulado o en interfaces multilingues.
- Normalizacion de transcripciones: aunque la tarea de correccion tiene bajo rendimiento, puede usarse como paso previo en pipelines de limpieza de texto romanizado combinado con reglas heurísticas.
- Generacion de datos sinteticos de entrenamiento: el modelo puede producir pares romanizacion-hanzi para aumentar corpus de entrenamiento de otros sistemas de procesamiento de cantonés.
- Asistencia en investigacion linguistica: permite explorar correspondencias entre la romanizacion Liujgoj y el hanzi en corpus academicos, con validacion humana posterior.
- Integracion en aplicaciones de chat en cantonés: con la plantilla ChatML correcta, puede servir como backend conversacional para usuarios que escriben en Liujgoj.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye una evaluacion manual cualitativa:

| Tarea | Valoracion del autor | Notas |
|---|---|---|
| Romanizacion a hanzi | Buena | Alta precision, con desviaciones puntuales en la ortografia |
| Hanzi a romanizacion | Buena | Completamente correcta |
| Romanizacion a ingles | Buena | Semantica basicamente correcta |
| Ingles a romanizacion | Regular | Desviacion semantica en frases largas; datos escasos (21,7%) |
| Correccion de romanizacion | Baja | El modelo no aprendio la accion de correccion |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB para los pesos de 8B, mas memoria para el contexto y overhead de la libreria (estimacion orientativa; no confirmada en la model card).
- En cuantizacion de 4 bits, la huella de pesos se reduce a unos 4-5 GB, aunque no se documentan cuantizaciones oficiales del modelo.
- GPU recomendadas: NVIDIA A800 80GB fue la usada en entrenamiento; para inferencia son adecuadas A100, H100, L40S o GPUs consumer de gama alta con 24 GB o mas (RTX 4090, RTX 3090).
- Cabe en GPU consumer de 24 GB en bfloat16 con margen limitado; en cuantizacion de 4 bits cabe en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` presentes), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no documentado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Liujgoj-Cantonese-Qwen3-8B-SFT-V2 | 8B | 2048 (entrenamiento) | yue, zh, en | Apache 2.0 | Romanizacion Liujgoj de cantonés |
| Qwen3-8B (base) | 8B | No disponible | Multilingue (incluye zh, en) | Apache 2.0 | Proposito general, sin Liujgoj |
| Modelos cantoness en hanzi (p. ej. variantes de Qwen ajustadas a yue) | Variable | Variable | yue, zh, en | Variable | Cantonés en caracteres, sin romanizacion Liujgoj |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada. El diferenciador principal frente a Qwen3-8B base es la especializacion en la romanizacion Liujgoj, ausente en el modelo original.

## Limitaciones y advertencias

- Senal de parada inestable: el modelo puede continuar generando contenido irrelevante tras la respuesta correcta; se recomienda usar una lista de `eos_token_id` y truncado posterior.
- Traduccion de ingles a romanizacion en frases largas: la calidad cae por el escaso volumen de datos (40.894 pares, 21,7%).
- Tarea de correccion: el modelo tiende a repetir la oracion original en lugar de corregirla, porque las diferencias entre original y revision en el dataset eran demasiado sutiles (espacios, mayusculas, letras sueltas).
- Plantilla de chat: el checkpoint base trae una `chat_template.jinja` de estilo Mistral que debe sobrescribirse por el formato ChatML de Qwen3 antes de la inferencia.
- Contexto limitado a 2048 tokens en entrenamiento; no se documenta el contexto nativo de Qwen3-8B en esta ficha.
- Sesgos y riesgo de alucinacion: no documentados en la informacion proporcionada; al ser un modelo de 8B ajustado con datos limitados, cabe esperar alucinaciones en traducciones fuera del dominio.
- Recuento de parametros sin verificar: el tamano de 8B se infiere del nombre del modelo base, no de un recuento verificado en la model card.
- Uso comercial: permitido bajo Apache 2.0, pero conviene revisar las licencias de los datasets de origen (HKCanCor, fineweb-edu, corpus de peliculas) por si imponen restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yvthyvq/Liujgoj-Cantonese-Qwen3-8B-SFT-V2
- Modelo base: https://huggingface.co/Yvthyvq/Liujgoj-Cantonese-Qwen3-8B-Base-CPT-V2
- Dataset ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj: https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj
- Dataset ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj: https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj
- Dataset ZoengjYvthgaaij-SaamjgwokYinryih-Liujgoj: https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-SaamjgwokYinryih-Liujgoj
- Dataset ZoengjYvthgaaij-Lukhdingrgei-Liujgoj: https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-Lukhdingrgei-Liujgoj
- Dataset HKCanCor-Liujgoj: https://huggingface.co/datasets/Yvthyvq/HKCanCor-Liujgoj
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
