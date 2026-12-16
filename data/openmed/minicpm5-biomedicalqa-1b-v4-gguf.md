# OpenMed/MiniCPM5-BiomedicalQA-1B-v4-GGUF

## Resumen

OpenMed/MiniCPM5-BiomedicalQA-1B-v4-GGUF es la version cuantizada en formato GGUF del modelo OpenMed/MiniCPM5-BiomedicalQA-1B-v4, un ajuste fino de MiniCPM5-1B (OpenBMB) especializado en responder preguntas de investigacion biomedica a partir de un abstract cientifico. La tarea es de clasificacion en tres clases: dado un abstract estilo PubMedQA (sin su conclusion) y la pregunta de investigacion que aborda, el modelo devuelve "yes", "no" o "maybe" leyendo el logit del primer token.

El modelo tiene 1.080.632.832 parametros (aproximadamente 1,08 mil millones) y se distribuye en tres ficheros GGUF (Q8_0, F16 y Q4_K_M) para su uso con llama.cpp y aplicaciones derivadas. Su relevancia practica radica en que un modelo de ~1B cuantizado a 1,15 GB (Q8_0) alcanza 0,555 de macro F1 en las 500 preguntas oficiales de test de PubMedQA, frente a 0,561 del modelo completo, coincidiendo con la respuesta del modelo sin cuantizar en 489 de 500 casos.

La licencia es Apache-2.0 y el modelo esta pensado para investigacion sobre literatura biomedica, no para decisiones clinicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base MiniCPM5-1B de OpenBMB); detalles internos no disponibles |
| Parametros totales | 1.080.632.832 (~1,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa `-c 8192` |
| Tipos de cuantizacion | Q8_0 (1,15 GB), F16 (2,17 GB), Q4_K_M (0,69 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de MiniCPM5-1B, un transformer decoder-only de OpenBMB con licencia Apache-2.0. La model card no detalla la arquitectura interna (numero de capas, dimensiones, atencion, etc.), ni el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. El dataset citado es `qiaojin/PubMedQA`, y la tarea se formula como una clasificacion de tres clases (yes/no/maybe) leyendo la distribucion del primer token generado.

Un detalle tecnico relevante: el modelo se entrena y evalua con el modo de razonamiento desactivado ("thinking stays off, as in training"), y la inferencia recomendada solicita un unico token con `top_logprobs=20` para sumar las probabilidades de las distintas grafias de cada respuesta ("yes", "Yes", " yes", " Yes") y normalizar. Esta es una innovacion de uso practico: convierte un modelo generativo en un clasificador calibrado de tres clases sin cambiar los pesos.

## Capacidades

- Clasificacion de preguntas de investigacion biomedica en tres clases: yes, no, maybe, a partir de un abstract estilo PubMedQA.
- Generacion de texto en ingles (pipeline `text-generation`), con plantilla de chat propia (`--jinja` en llama.cpp).
- Modo conversacional con system prompt para fijar la tarea.
- Razonamiento desactivable mediante `chat_template_kwargs: {"enable_thinking": False}`.
- Salida probabilistica: la distribucion del primer token permite obtener puntuaciones normalizadas por clase.
- No dispone de tool calling, agentes, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Revision sistematica de literatura: dado un conjunto de abstracts de PubMed, el modelo clasifica cada pregunta de investigacion como yes/no/maybe, acelerando el cribado inicial de estudios.
- Extraccion de evidencia para revisiones narrativas: se alimenta el abstract y la pregunta y se obtiene una etiqueta de direccion del efecto, util como primera pasada antes de la lectura humana.
- Construccion de datasets etiquetados: el modelo puede etiquetar abstracts no anotados para ampliar corpus de entrenamiento o validacion en tareas de QA biomedico.
- Filtrado de candidatos en pipelines de busqueda: integrar el modelo en un pipeline que descarte abstracts irrelevantes o inconcluyentes antes de un analisis mas costoso.
- Demo o prototipo local de QA biomedico: con llama-server y API compatible con OpenAI, se puede levantar un servicio local en CPU o GPU de consumo con el fichero Q8_0 (1,15 GB).
- Benchmarking de tecnicas de cuantizacion: al publicar resultados por fichero (F16 0,562, Q8_0 0,555, Q4_K_M 0,492), sirve como caso de estudio de degradacion por cuantizacion en tareas de clasificacion.
- Educacion e investigacion metodologica: permite estudiar calibracion de modelos pequenos en clasificacion de tres clases mediante logprobs del primer token.

## Benchmarks y rendimiento

Evaluacion sobre las 500 preguntas oficiales de test de PubMedQA, cada fichero servido por separado:

| Fichero | Cuantizacion | Tamano | Macro F1 |
|---|---|---|---|
| F16 | F16 | 2,17 GB | 0,562 |
| Q8_0 | Q8_0 | 1,15 GB | 0,555 |
| Q4_K_M | Q4_K_M | 0,69 GB | 0,492 |
| Modelo completo (referencia) | sin cuantizar | no disponible | 0,561 |

Ademas, el Q8_0 coincide con la respuesta del modelo completo en 489 de 500 preguntas. El Q4_K_M nunca responde "maybe", lo que explica su caida de F1. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,7 GB con Q4_K_M, ~1,2 GB con Q8_0, ~2,2 GB con F16 (mas overhead de contexto; con `-c 8192` el consumo de KV cache es adicional).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090, etc.) es sobrada; tambien cabe en GPUs de 4 GB o menos con Q4_K_M o Q8_0.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con 2 GB o mas de VRAM; el ejemplo de la model card se ejecuta en CPU.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), aplicaciones basadas en llama.cpp; el repo incluye ejemplo con API compatible con OpenAI y cliente Python (`requests` + `datasets`).
- Latencia y throughput estimados: no disponibles; la model card indica ejecucion en CPU sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento PubMedQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMed/MiniCPM5-BiomedicalQA-1B-v4-GGUF (Q8_0) | ~1,08B | no disponible | Macro F1 0,555 | Apache-2.0 | GGUF en HF |
| OpenMed/MiniCPM5-BiomedicalQA-1B-v4 (modelo base) | ~1,08B | no disponible | Macro F1 0,561 | Apache-2.0 | pesos completos en HF |
| MiniCPM5-1B (OpenBMB, base sin ajuste) | ~1B | no disponible | no disponible | Apache-2.0 | HF |
| Modelos PubMedQA de mayor tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con otros modelos especializados en PubMedQA en la informacion proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigacion sobre literatura biomedica; la model card advierte explicitamente que no es apto para decisiones clinicas.
- Solo soporta ingles; no hay capacidades multilingues.
- La cuantizacion Q4_K_M degrada el rendimiento (0,492 frente a 0,561 del modelo completo) y elimina la clase "maybe"; se recomienda Q8_0 como opcion por defecto.
- El modelo esta disenado para clasificacion de un token con logprobs; usarlo como generador libre de texto no esta validado.
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser un clasificador de tres clases el riesgo es acotado, pero las etiquetas pueden ser erroneas en abstracts ambiguos.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre PubMedQA hereda los sesgos del corpus.
- Requiere plantilla de chat propia (`--jinja`) y desactivar el modo thinking para reproducir los resultados publicados.
- El repositorio tiene pocas descargas (8) y 0 likes en el momento de la consulta; madurez de uso limitada.

## Enlaces

- Modelo GGUF: https://huggingface.co/OpenMed/MiniCPM5-BiomedicalQA-1B-v4-GGUF
- Modelo base (pesos completos): https://huggingface.co/OpenMed/MiniCPM5-BiomedicalQA-1B-v4
- MiniCPM5-1B (OpenBMB): https://huggingface.co/openbmb/MiniCPM5-1B
- Organizacion OpenMed: https://huggingface.co/OpenMed
- OpenMed SDK (GitHub): https://github.com/maziyarpanahi/openmed
- Dataset PubMedQA: https://huggingface.co/datasets/qiaojin/PubMedQA
- OpenMed en X: https://x.com/OpenMed_AI
