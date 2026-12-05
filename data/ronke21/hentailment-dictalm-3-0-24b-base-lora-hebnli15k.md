# ronke21/HEntailment-DictaLM-3.0-24B-Base-lora-hebnli15k

## Resumen

HEntailment-DictaLM-3.0-24B-Base-lora-hebnli15k es un adaptador LoRA para el modelo base dicta-il/DictaLM-3.0-24B-Base, desarrollado por el investigador Ron Keinan (repositorio Ronke21) en el marco de un trabajo académico con Reut Tsarfaty presentado en EACL 2027. El adaptador especializa un modelo de lenguaje causal de gran tamano (24B parametros) en inferencia de lenguaje natural (NLI) para hebreo, una tarea que consiste en determinar la relacion logica entre dos frases: implicacion (entailment), contradiccion o neutralidad.

El problema que aborda es la escasez de recursos NLI nativos en hebreo. El autor entrena sobre HebNLI, un conjunto de 15.000 filas balanceadas por clase procedentes de datos NLI traducidos, y evalua la transferencia cruzada contra cinco benchmarks de hebreo (HeQ, QASem, HeSum, HebSummaries, Hebrew-Paraphrase) ademas de los conjuntos traducidos HebNLI y LCHAIM. El resultado relevante es que un adaptador entrenado solo con datos traducidos generaliza de forma desigual: rinde muy bien en el dominio de origen (0,894 de macro-F1 en HebNLI) pero cae en tareas de resumen (0,298 en HebSummaries), lo que convierte a este modelo en una pieza util para estudiar la transferencia entre tareas en lenguas de bajos recursos.

El adaptador es ligero (0,4 GB en el repositorio) y se aplica sobre los pesos del modelo base, que conserva su propia licencia. La salida del modelo no es una etiqueta numerica sino una palabra hebrea generada de forma greedy (היסק, סתירה o ניטרלי), que despues se normaliza a la etiqueta correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base DictaLM-3.0-24B-Base) con adaptador LoRA |
| Parametros totales | 24B en el modelo base; el adaptador LoRA es un subconjunto (rango 16, repo de 0,4 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se sirve en safetensors; el base admite las cuantizaciones habituales de transformers/PEFT) |
| Idiomas soportados | hebreo (he) |
| Licencia | apache-2.0 (adaptador); se aplica ademas la licencia del modelo base |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA sobre el modelo causal DictaLM-3.0-24B-Base. La configuracion concreta es rango 16, alpha 32 y dropout 0,05, con tasa de aprendizaje 1e-4, hasta 3 epocas, optimizador paged AdamW de 8 bits y semilla 42; se selecciona el mejor checkpoint por perdida de validacion. El conjunto de entrenamiento es HebNLI con 15.000 filas balanceadas por clase, procedente de NLI traducido. La tarea se formula como generacion: el prompt pide una unica palabra hebrea como etiqueta y la evaluacion usa generacion greedy con 8 tokens nuevos seguida de normalizacion de la etiqueta. No se mencionan fases de RLHF o DPO en la informacion disponible.

La innovacion metodologica no esta en la arquitectura sino en el diseno experimental: el trabajo mide la transferencia cruzada de un adaptador NLI entrenado con datos traducidos hacia benchmarks nativos de hebreo de tareas distintas. Los resultados publicados en la model card comparan una unica semilla (42) con la media y desviacion tipica sobre las semillas 42, 43 y 44 del articulo, lo que permite valorar la variabilidad del entrenamiento.

## Capacidades

- Clasificacion NLI en hebreo: dado un par premisa-hipotesis, devuelve una de tres etiquetas (implicacion, contradiccion, neutralidad) como palabra hebrea.
- Generacion de texto causal heredada del modelo base DictaLM-3.0-24B-Base, aunque el adaptador esta especializado en la tarea NLI.
- Seguimiento de instrucciones en formato de prompt fijo con salida restringida a una palabra.
- Capacidad multilingue limitada: el adaptador esta entrenado y evaluado solo en hebreo.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- No se documenta el uso de etiquetas think en la model card.

## Casos de uso

- Clasificacion de pares de frases en hebreo: el adaptador recibe una premisa y una hipotesis y devuelve la relacion logica, util para sistemas de verificacion de afirmaciones en hebreo.
- Deteccion de contradicciones en bases de conocimiento: comparar hechos extraidos de documentos con afirmaciones de usuario para marcar inconsistencias, aprovechando el macro-F1 de 0,894 en HebNLI.
- Filtrado de datos de entrenamiento: identificar pares de frases con implicacion o contradiccion para limpiar corpus o construir conjuntos de datos NLI adicionales.
- Investigacion en transferencia entre tareas: usar el adaptador como linea base reproducible (semilla 42) para estudiar como generaliza un modelo NLI a tareas de resumen o parafrasis en hebreo.
- Evaluacion de sistemas de QA en hebreo: comprobar si una respuesta generada implica la pregunta o el contexto de referencia, como metrica auxiliar de fidelidad.
- Moderacion y coherencia de contenido: detectar afirmaciones que contradicen un texto de referencia en flujos de atencion al cliente en hebreo, con la salvedad de que la salida requiere normalizacion de etiqueta.

## Benchmarks y rendimiento

Macro-F1 en test, comparando el checkpoint de la semilla 42 con la media y desviacion tipica del articulo sobre las semillas 42, 43 y 44:

| Conjunto de test | Este modelo (semilla 42) | Articulo: media ± SD |
|---|---:|---:|
| HeQ | 0,604 | 0,629 ± 0,027 |
| QASem | 0,657 | 0,676 ± 0,024 |
| HeSum | 0,480 | 0,510 ± 0,041 |
| HebSummaries | 0,298 | 0,303 ± 0,025 |
| Hebrew-Paraphrase | 0,620 | 0,582 ± 0,040 |
| HebNLI (traducido) | 0,894 | 0,900 ± 0,007 |
| LCHAIM (traducido) | 0,546 | 0,551 ± 0,064 |

HebNLI y LCHAIM son benchmarks traducidos; los otros cinco son conjuntos de test de HEntailment. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB, pero la inferencia requiere cargar el modelo base de 24B parametros.
- En bfloat16, el modelo base necesita aproximadamente 48 GB de VRAM solo para pesos, mas memoria para el contexto y el estado de generacion; se recomienda A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) sin cuantizacion agresiva; con cuantizacion de 4 bits podria intentarse en 24 GB, aunque no se documenta en la informacion disponible.
- Despliegue mediante transformers y PEFT (patron mostrado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (HEntailment + DictaLM-3.0-24B-Base) | 24B base + LoRA | no disponible | NLI en hebreo | apache-2.0 (adaptador) | Hugging Face, 18 descargas |
| dicta-il/DictaLM-3.0-24B-Base | 24B | no disponible | Generacion de texto en hebreo | la del modelo base | Hugging Face |
| Alternativas NLI en hebreo | no disponible | no disponible | NLI | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado solo con datos NLI traducidos; su rendimiento cae de forma marcada en tareas de resumen (0,298 en HebSummaries) y es moderado en LCHAIM (0,546).
- La evaluacion se basa en una unica semilla (42) frente a la media de tres semillas del articulo; la variabilidad entre semillas es apreciable en varios conjuntos (por ejemplo, ±0,064 en LCHAIM).
- La salida es una palabra hebrea generada y requiere normalizacion posterior; respuestas fuera del vocabulario de etiquetas deben tratarse como fallo.
- Riesgo de alucinacion y de sesgos heredado del modelo base y de los datos NLI traducidos; no se documentan analisis de sesgo.
- Uso comercial permitido por la licencia apache-2.0 del adaptador, pero sujeto a la licencia del modelo base DictaLM-3.0-24B-Base, que debe verificarse por separado.
- Solo soporta hebreo; no se recomienda su uso en otras lenguas.
- El repositorio tiene un volumen de descargas muy bajo (18) y ninguna valoracion, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/HEntailment-DictaLM-3.0-24B-Base-lora-hebnli15k
- Modelo base: https://huggingface.co/dicta-il/DictaLM-3.0-24B-Base
- Articulo: https://arxiv.org/abs/2611.37176
- Repositorio del proyecto: https://github.com/Ronke21/HEntailment-Hebrew-NLI-Repurposing
- Dataset: https://huggingface.co/datasets/ronke21/HEntailment
