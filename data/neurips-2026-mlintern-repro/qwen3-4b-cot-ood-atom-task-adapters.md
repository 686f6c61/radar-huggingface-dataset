# Neurips-2026-MLIntern-Repro/qwen3-4b-cot-ood-atom-task-adapters

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino una coleccion de 12 adaptadores LoRA entrenados sobre `Qwen/Qwen3-4B` para reproducir el experimento de la Tabla 1 del articulo *Understanding the Out-of-Distribution Generalization of Chain-of-Thought Reasoning in LLMs* (arXiv 2611.06438). El objetivo es estudiar como la supervision paso a paso (chain-of-thought) afecta a la generalizacion fuera de distribucion (OOD) en tareas aritmeticas de cadena larga, concretamente el Atom-Task con cadenas de operaciones de 3, 5, 7 y 9 pasos.

Los adaptadores se entrenan sobre cadenas de 3 pasos (1.667 problemas) y se evaluan en cadenas mas largas (500 problemas por longitud). Se cubren dos objetivos de entrenamiento (CoT frente a No-CoT), dos funciones de perdida (secuencia completa frente a solo respuesta, Eq. 1 del articulo) y tres semillas (42, 2026, 12345), lo que da la matriz de 12 adaptadores. El veredicto de reproduccion es "inconcluso": la tendencia del articulo se confirma (CoT generaliza, No-CoT colapsa), pero las cifras absolutas quedan por debajo de las publicadas.

La relevancia de este repositorio es metodologica: permite a investigadores comparar el efecto de la supervision CoT y de la funcion de perdida sin gastar GPU en fine-tuning, y ofrece todos los artefactos de reproduccion (configuraciones, logs, resultados por semilla) para auditar la variabilidad entre semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B |
| Parametros totales | no disponible (adaptadores LoRA; el modelo base Qwen3-4B tiene ~4.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens de entrenamiento (max length); evaluacion con hasta 2.048 tokens nuevos |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite cuantizacion estandar de Qwen3) |
| Idiomas soportados | no disponibles (los prompts y datos de entrenamiento son en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA con rango 16 y alpha 32, dropout 0.1, aplicado a las proyecciones q, k, v, o, gate, up y down del modelo base `Qwen/Qwen3-4B` (revision `1cfa9a7`). El entrenamiento usa 3 epocas, learning rate 5e-5, 100 pasos de warmup, batch por dispositivo 2 con acumulacion de gradiente 4 (batch efectivo 8, como en el articulo), longitud maxima 1.024 y precision fp16. Se empleo el codigo de los autores en el commit `8139423` con varios parches: D1 (compatibilidad con Python 3.6 o superior), D3 (propagacion de la semilla al entrenador CoT), D4 (evaluacion de modelos CoT con el prompt CoT) y D13 (perdida solo sobre los tokens de respuesta, Eq. 1 del articulo) para los adaptadores answer-only.

La innovacion metodologica es la separacion limpia de dos ejes experimentales: el formato de supervision (CoT con una linea por paso intermedio y `Final Answer: [...]`, frente a No-CoT con solo `Final Answer: [...]`) y la funcion de perdida (secuencia completa frente a solo respuesta). Los adaptadores se entrenaron en una GPU por ejecucion: seis en Hugging Face Jobs `a10g-large` (NVIDIA A10G, 24 GB) y seis en Modal (NVIDIA A10, 24 GB), mientras que el articulo original uso una RTX 4090 (24 GB). Solo se cubre la fila de 3 pasos de la Tabla 1; el articulo tambien entrena con cadenas de 1 paso y mixtas de 3+5 pasos.

## Capacidades

- Razonamiento aritmetico de cadena larga sobre el Atom-Task: ejecucion de cadenas de operaciones de 3 a 9 pasos con respuesta final en formato `Final Answer: [...]`.
- Generacion de trazas de razonamiento paso a paso (adaptadores CoT) o respuesta directa (adaptadores No-CoT).
- Generalizacion OOD controlada: los adaptadores CoT mantienen precision al pasar de 3 a 9 pasos, mientras que los No-CoT colapsan.
- Comparacion de objetivos de entrenamiento: permite aislar el efecto de la perdida sobre la secuencia completa frente a solo la respuesta.
- Estudio de variabilidad entre semillas: tres semillas por configuracion permiten medir la dispersion de resultados.
- Capacidades multilingues: no disponibles (entrenamiento y evaluacion en ingles).
- Tool calling, agentes y vision: no disponibles; el adaptador solo cubre la tarea Atom-Task.
- Modo thinking: no aplica; los adaptadores CoT generan trazas explicitas, no etiquetas think.

## Casos de uso

- Reproduccion y auditoria de resultados: cargar los 12 adaptadores y replicar la Tabla 1 del articulo con el scorer de los autores (`gen_response_vllm.py` y `eval_accuracy.py`) para verificar las cifras publicadas sin reentrenar.
- Investigacion sobre generalizacion OOD: comparar la precision CoT frente a No-CoT en cadenas de 5, 7 y 9 pasos para estudiar como la supervision paso a paso afecta a la extrapolacion de longitud.
- Estudio de funciones de perdida: contrastar los adaptadores de secuencia completa con los answer-only (Eq. 1) para medir el impacto de enmascarar los tokens intermedios en la perdida.
- Analisis de variabilidad entre semillas: usar las tres semillas por configuracion para estimar la dispersion de la precision y evaluar la robustez de las conclusiones del articulo.
- Docencia y formacion: emplear los adaptadores como ejemplo practico de fine-tuning LoRA con PEFT sobre Qwen3-4B, con configuracion, logs y resultados incluidos.
- Desarrollo de metodologia de evaluacion: reutilizar los prompts y el pipeline de evaluacion (vLLM 0.10.1.1, greedy, hasta 2.048 tokens nuevos) como base para nuevos experimentos de razonamiento.
- Baseline para nuevas tecnicas: partir de estos adaptadores como referencia al probar variantes de supervision CoT, destilacion o curriculum de longitudes.

## Benchmarks y rendimiento

Precision exact match (%), media de 3 semillas, con el codigo liberado (perdida sobre la secuencia completa):

| Configuracion | 3 pasos | 5 pasos | 7 pasos | 9 pasos |
|---|---|---|---|---|
| CoT, reproduccion | 97,2 | 90,3 | 82,9 | 65,9 |
| CoT, articulo | 99,3 | 95,7 | 88,9 | 79,3 |
| No-CoT, reproduccion | 67,1 | 24,7 | 9,9 | 2,7 |
| No-CoT, articulo | 75,9 | 30,2 | 11,0 | 5,1 |

Perdida solo sobre la respuesta (Eq. 1 del articulo, parche D13):

| Configuracion | 3 pasos | 5 pasos | 7 pasos | 9 pasos |
|---|---|---|---|---|
| CoT, reproduccion | 97,5 | 90,3 | 81,0 | 72,7 |
| CoT, articulo | 99,3 | 95,7 | 88,9 | 79,3 |
| No-CoT, reproduccion | 78,3 | 31,7 | 13,8 | 4,1 |
| No-CoT, articulo | 75,9 | 30,2 | 11,0 | 5,1 |

Resultados por adaptador (CoT evaluado con el prompt CoT, No-CoT con el prompt de evaluacion liberado):

| Adaptador | Perdida | Semilla | 3 | 5 | 7 | 9 | GPU |
|---|---|---|---|---|---|---|---|
| `t2_cot_train3step_seed42` | answer-only | 42 | 97,0 | 89,2 | 78,0 | 70,6 | A10 |
| `t2_cot_train3step_seed2026` | answer-only | 2026 | 98,0 | 90,4 | 83,0 | 72,2 | A10 |
| `t2_cot_train3step_seed12345` | answer-only | 12345 | 97,6 | 91,4 | 82,0 | 75,4 | A10G |
| `t2_nocot_train3step_seed42` | answer-only | 42 | 77,4 | 32,0 | 12,8 | 3,6 | A10 |
| `t2_nocot_train3step_seed2026` | answer-only | 2026 | 79,2 | 32,4 | 14,2 | 3,6 | A10 |
| `t2_nocot_train3step_seed12345` | answer-only | 12345 | 78,2 | 30,8 | 14,4 | 5,0 | A10 |
| `cot_train3step_seed42` | full sequence | 42 | 97,0 | 90,4 | 83,0 | 67,4 | A10G |
| `cot_train3step_seed2026` | full sequence | 2026 | 97,2 | 90,6 | 82,6 | 68,0 | A10G |
| `cot_train3step_seed12345` | full sequence | 12345 | 97,4 | 90,0 | 83,0 | 62,4 | A10G |
| `nocot_train3step_seed42` | full sequence | 42 | 67,4 | 25,8 | 10,0 | 2,8 | A10G |
| `nocot_train3step_seed2026` | full sequence | 2026 | 66,8 | 23,8 | 10,2 | 2,4 | A10G |
| `nocot_train3step_seed12345` | full sequence | 12345 | 67,2 | 24,6 | 9,6 | 2,8 | A10G |

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-4B en bfloat16 ocupa aproximadamente 8 GB de pesos; con el adaptador fusionado (`merge_and_unload`) se mantiene en ese orden. En cuantizacion de 4 bits cabria en GPUs de 6-8 GB.
- GPU recomendadas: NVIDIA A10G o A10 de 24 GB (las usadas en el entrenamiento), RTX 4090 de 24 GB (la del articulo original), A100 o H100 para mayor throughput.
- GPU de consumo: si, cabe en RTX 3090, RTX 4090 y tarjetas con 8 GB o mas en cuantizacion de 4 bits.
- Despliegue: vLLM 0.10.1.1 (usado en la evaluacion oficial, decodificacion greedy, hasta 2.048 tokens nuevos), transformers 4.56.0 con peft 0.17.1, y llama.cpp u Ollama tras convertir el modelo fusionado a GGUF.
- Entrenamiento: una sola GPU de 24 GB por ejecucion con batch 2 y acumulacion 4; el articulo uso una RTX 4090.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (LoRA sobre Qwen3-4B) | ~4.000 M (base) | 1.024 en entrenamiento | Adaptadores de investigacion para Atom-Task CoT/No-CoT | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B | ~4.000 M | no disponible en la informacion | Modelo base generalista con modo thinking | apache-2.0 | Hugging Face |
| Adaptadores del articulo original (repo `maxliang114514/CoT-OOD`) | ~4.000 M (base) | no disponible | Implementacion de referencia del articulo | no disponible | Repositorio de codigo de los autores |

No se dispone de datos de benchmarks de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El veredicto de reproduccion es "inconcluso": las cifras de CoT a 9 pasos quedan por debajo del articulo (65,9 y 72,7 frente a 79,3), por lo que no deben tomarse como validacion exacta del resultado original.
- Solo se cubre la fila de 3 pasos de la Tabla 1; no se reproducen los entrenamientos con cadenas de 1 paso ni mixtas de 3+5 pasos.
- Los adaptadores estan especializados exclusivamente en el Atom-Task; no son adecuados como modelo generalista de razonamiento ni de codigo.
- El entrenamiento y la evaluacion son en ingles; no hay datos sobre comportamiento multilingue.
- La evaluacion usa decodificacion greedy y el scorer de los autores; cambios en el prompt o en el scoring pueden alterar las cifras.
- Riesgo de alucinacion en la generacion de pasos intermedios fuera de la distribucion de entrenamiento; los resultados muestran degradacion clara al aumentar la longitud de la cadena.
- La licencia apache-2.0 permite uso comercial, pero el valor practico del adaptador fuera de investigacion es limitado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente por parte de la comunidad.
- Los adaptadores se entrenaron con parches propios (D1, D3, D4, D13) sobre el codigo de los autores; la reproducibilidad depende de aplicar los mismos parches.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/qwen3-4b-cot-ood-atom-task-adapters
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Articulo de referencia: arXiv 2611.06438, *Understanding the Out-of-Distribution Generalization of Chain-of-Thought Reasoning in LLMs*
- Codigo de los autores: repositorio `maxliang114514/CoT-OOD`, carpeta `atom-task` (prompts `src/prompts/prompt_cot_atom.txt` y `src/finetune_qwen_atom_nocot.py`; evaluacion `gen_response_vllm.py` y `eval_accuracy.py`)
- PEFT: https://github.com/huggingface/peft
- vLLM: https://github.com/vllm-project/vllm
