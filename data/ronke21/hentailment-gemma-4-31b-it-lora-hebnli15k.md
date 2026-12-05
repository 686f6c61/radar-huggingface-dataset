# ronke21/HEntailment-gemma-4-31B-it-lora-hebnli15k

## Resumen

HEntailment-gemma-4-31B-it-lora-hebnli15k es un adaptador LoRA desarrollado por el investigador Ron Keinan (usuario ronke21) sobre el modelo base google/gemma-4-31B-it. Su proposito es resolver la inferencia de lenguaje natural (NLI) en hebreo, clasificando un par premisa-hipotesis en una de tres categorias: implicacion (היסק), contradiccion (סתירה) o neutralidad (ניטרלי). Forma parte del trabajo de investigacion HEntailment, presentado en EACL 2027, que estudia la transferencia entre tareas para NLI en hebreo.

El adaptador se entrena sobre HebNLI, un conjunto de 15.000 filas equilibradas por clase derivadas de NLI traducido. Al ser un adaptador PEFT, no contiene los pesos completos del modelo base: el repositorio ocupa 0,6 GB frente a las decenas de gigabytes que requeriria el modelo de 31.000 millones de parametros. Esto lo hace especialmente atractivo para experimentacion academica y para reutilizar una unica instancia del modelo base con multiples adaptadores.

Su relevancia actual radica en que demuestra que el ajuste fino ligero sobre un modelo grande multilingue puede igualar o superar el rendimiento medio del paper en varios conjuntos de prueba en hebreo (HeQ, QASem, Hebrew-Paraphrase), con una macro-F1 de 0,921 en HebNLI traducido. Es, por tanto, una pieza util para quien necesite NLI en hebreo sin entrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only google/gemma-4-31B-it |
| Parametros totales | No disponible (adaptador LoRA: rango 16, alpha 32; el modelo base tiene 31B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada en la informacion) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones de Gemma) |
| Idiomas soportados | Hebreo (he) para la tarea NLI; el base es multilingue |
| Licencia | Apache 2.0 (se aplica tambien la licencia del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango 16, alpha 32 y dropout 0,05, aplicado sobre el modelo base google/gemma-4-31B-it, un transformer decoder-only de 31.000 millones de parametros. El entrenamiento uso paged AdamW de 8 bits, tasa de aprendizaje 1e-4, hasta 3 epocas, seleccion del mejor checkpoint por perdida de validacion y semilla 42. Los datos de entrenamiento son HebNLI, 15.000 filas equilibradas por clase procedentes de NLI traducido.

La innovacion metodologica no esta en la arquitectura sino en el enfoque experimental: el paper estudia la transferencia entre tareas (cross-task transfer) para NLI en hebreo, evaluando el adaptador en cinco conjuntos de prueba propios de HEntailment (HeQ, QASem, HeSum, HebSummaries, Hebrew-Paraphrase) y en dos traducidos (HebNLI y LCHAIM). La evaluacion se realiza por generacion greedy de 8 tokens nuevos seguida de normalizacion de la etiqueta, con el prompt envuelto en la plantilla de chat del modelo. No se menciona uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Clasificacion NLI en hebreo: dado un par premisa-hipotesis, devuelve una de tres etiquetas en hebreo (היסק, סתירה, ניטרלי).
- Generacion de texto conversacional heredada del modelo base Gemma 4 31B-it (chat template).
- Razonamiento y comprension lectora multilingue del modelo base, aunque el adaptador esta especializado en hebreo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para el adaptador (depende del base).
- Capacidades de agente y razonamiento multi-paso: no validadas para este adaptador.
- Capacidades multilingues: el adaptador esta entrenado solo en hebreo; el base es multilingue.
- No se documentan capacidades de vision, audio ni modo thinking especifico para el adaptador.

## Casos de uso

- Moderacion y verificacion de afirmaciones en hebreo: dado un texto fuente y una afirmacion, el modelo determina si la afirmacion se sigue (implicacion), la contradice o es neutral, util para pipelines de fact-checking en medios hebreos.
- Enriquecimiento de bases de conocimiento: clasificar pares de frases extraidas de articulos para detectar duplicados, contradicciones o relaciones de inferencia antes de indexar.
- Evaluacion de resumenes automaticos en hebreo: usar NLI para comprobar si cada frase del resumen esta implicada por el documento original, penalizando alucinaciones.
- Busqueda semantica y reranking: puntuar pares consulta-documento con la etiqueta de implicacion como senal de relevancia en motores de busqueda en hebreo.
- Investigacion academica en PLN semitico: servir de baseline reproducible (semilla 42, hiperparametros documentados) para comparar tecnicas de transferencia entre tareas.
- Sistemas de dialogo con verificacion de consistencia: detectar cuando una respuesta del asistente contradice el contexto previo de la conversacion en hebreo.
- Preprocesado para QA extractivo: filtrar candidatos de respuesta que no esten implicados por el pasaje de contexto.

## Benchmarks y rendimiento

Macro-F1 en el conjunto de prueba (semilla 42) frente a la media del paper sobre semillas 42/43/44:

| Conjunto de prueba | Este modelo (semilla 42) | Paper (media ± SD) |
|---|---:|---:|
| HeQ | 0,783 | 0,739 ± 0,063 |
| QASem | 0,816 | 0,763 ± 0,048 |
| HeSum | 0,410 | 0,426 ± 0,052 |
| HebSummaries | 0,185 | 0,185 ± 0,020 |
| Hebrew-Paraphrase | 0,692 | 0,643 ± 0,069 |
| HebNLI (traducido) | 0,921 | 0,917 ± 0,003 |
| LCHAIM (traducido) | 0,650 | 0,673 ± 0,020 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,6 GB en disco; los requisitos de VRAM vienen determinados por el modelo base de 31B.
- Inferencia del base en bfloat16: aproximadamente 62 GB de VRAM, lo que exige GPU de clase A100 80 GB o H100 80 GB.
- Cuantizacion del base a 8 bits: aproximadamente 31-35 GB, viable en A100 40 GB o en configuraciones multi-GPU consumer.
- Cuantizacion a 4 bits: aproximadamente 16-20 GB, puede caber en una RTX 4090 (24 GB) o RTX 3090 (24 GB) con margen limitado.
- Despliegue: transformers + peft (referencia del autor); vLLM y TGI admiten adaptadores LoRA dinamicos sobre el base; llama.cpp/Ollama requeririan fusionar el adaptador con el base antes de cuantizar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HEntailment-gemma-4-31B-it-lora-hebnli15k | 31B (base) + LoRA | No disponible | NLI hebreo (LoRA) | Apache 2.0 | Hugging Face, 21 descargas |
| Modelo base google/gemma-4-31B-it | 31B | No disponible | Proposito general multilingue | Licencia Gemma | Hugging Face |
| Adaptadores HEntailment del paper (otras semillas) | 31B (base) + LoRA | No disponible | NLI hebreo | Apache 2.0 | Repositorio del autor |

No se dispone de datos de otros adaptadores NLI en hebreo comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo esta entrenado para hebreo; su uso en otros idiomas no esta validado.
- Rendimiento bajo en tareas de resumen (HebSummaries 0,185; HeSum 0,410), lo que sugiere que no debe usarse como evaluador de resumenes sin calibracion adicional.
- La evaluacion se basa en generacion greedy de 8 tokens y normalizacion de etiqueta; cambios en el prompt o en el numero de tokens pueden alterar el resultado.
- Riesgo de alucinacion heredado del modelo base: el adaptador no elimina la generacion de texto libre, solo sesga hacia las etiquetas.
- La licencia Apache 2.0 del adaptador no sustituye a la licencia del modelo base Gemma, que debe respetarse para uso comercial.
- Sesgos: al entrenarse sobre NLI traducido, puede arrastrar artefactos de traduccion y sesgos de los corpus originales en ingles.
- Repositorio con muy pocas descargas (21) y sin likes: no hay validacion comunitaria independiente.
- No se documentan limites de contexto especificos ni comportamiento con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/HEntailment-gemma-4-31B-it-lora-hebnli15k
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Paper (arXiv): https://arxiv.org/abs/2611.37176
- Repositorio GitHub: https://github.com/Ronke21/HEntailment-Hebrew-NLI-Repurposing
- Dataset de entrenamiento: https://huggingface.co/datasets/ronke21/HEntailment
