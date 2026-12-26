# phungthanhtu/semeval2027-task3-wic-mdeberta-6lang

## Resumen

`semeval2027-task3-wic-mdeberta-6lang` es un modelo de clasificacion de texto basado en `microsoft/mdeberta-v3-base` afinado como cross-encoder binario para la tarea Word-in-Context (WiC), es decir, decidir si una misma palabra usada en dos frases distintas tiene el mismo sentido o sentidos diferentes. Lo publica el usuario `phungthanhtu` como componente del sistema presentado a la tarea 3 de SemEval-2027.

El modelo se ha entrenado sobre una combinacion de datos WiC en seis idiomas (MCL-WiC, XL-WiC, SweWiC y Spanish WiC) y expone dos etiquetas: 0 para sentido distinto y 1 para el mismo sentido. Su role dentro del sistema de competicion es doble: sirve de modelo base para un adaptador LoRA con informacion de definiciones (`semeval2027-task3-wic-mdeberta-def-aug2`) y actua como componente cross-encoder del ensemble de respaldo de la subtarea 2.

Es relevante ahora por su caracter de artefacto de investigacion reproducible para tareas de desambiguacion lexica y cambio semantico, con licencia MIT y pesos en safetensors, lo que facilita su reutilizacion y adaptacion. No obstante, el propio autor lo declara como modelo de investigacion, no apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DebertaV2ForSequenceClassification (transformer encoder, DeBERTa-v2/v3) |
| Parametros totales | 278.810.882 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_length usado en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 6 idiomas segun el autor (datos de MCL-WiC, XL-WiC, SweWiC y Spanish WiC); lista exacta no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo es un `DebertaV2ForSequenceClassification` derivado de `microsoft/mdeberta-v3-base`, con una cabeza de clasificacion de dos etiquetas (0 = sentido diferente, 1 = mismo sentido). Se usa como cross-encoder: la entrada es la concatenacion `"<sentence1> [SEP] <sentence2>"`, de modo que el par de frases se codifica conjuntamente y la prediccion se obtiene de los logits de la cabeza de clasificacion, aplicando softmax para obtener la probabilidad de la etiqueta 1.

El entrenamiento se realizo con el script `tasks/fine_tune_wic_6lang.py`, durante 3 epocas y con una longitud maxima de 256 tokens, sobre datos WiC combinados de seis idiomas procedentes de MCL-WiC, XL-WiC, SweWiC y Spanish WiC. No se documenta en la informacion disponible el numero de ejemplos, la composicion exacta del dataset por idioma, ni si se aplicaron tecnicas de ajuste adicionales como RLHF o DPO. Tampoco se menciona ninguna innovacion tecnica especifica mas alla del uso de DeBERTa-v3 como encoder y de la estrategia de entrenamiento multilingue combinada.

## Capacidades

- Clasificacion binaria de pares de frases para decidir si una palabra comparte sentido (word-in-context, tarea *same-sense*).
- Procesamiento de pares de frases mediante cross-encoder con separador `[SEP]`.
- Cobertura multilingue declarada sobre seis idiomas, derivada de los corpus WiC combinados (MCL-WiC, XL-WiC, SweWiC y Spanish WiC).
- Salida probabilistica: probabilidad de la etiqueta 1 (mismo sentido) tras softmax sobre los logits.
- Uso como modelo base para adaptadores LoRA (existe el adaptador `semeval2027-task3-wic-mdeberta-def-aug2`).
- Uso como componente cross-encoder dentro de un ensemble de recuperacion/clasificacion (subtarea 2 de SemEval-2027 Task 3).
- No se documentan capacidades de generacion, tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Desambiguacion lexica en investigacion: dado un par de frases con una palabra polisemica, el modelo devuelve la probabilidad de que el sentido sea el mismo; es util para construir corpus anotados de sentidos o evaluar recursos lexicos.
- Deteccion de cambio semantico (lexical semantic change): comparar usos de una palabra en corpus de distintas epocas o dominios y medir la proporcion de pares con sentido divergente.
- Componente de re-ranking en sistemas de recuperacion semantica: actuar como cross-encoder en un ensemble que puntua pares de frases candidatas generadas por un retriever previo.
- Base para adaptacion con LoRA: partir de este checkpoint para entrenar adaptadores especificos de dominio o con informacion de definiciones, como hace el adaptador `def-aug2` publicado por el mismo autor.
- Evaluacion comparativa de modelos multilingues: servir de linea base en experimentos sobre MCL-WiC, XL-WiC y otros conjuntos WiC para medir la calidad de representaciones contextuales.
- Anotacion asistida de datos: pre-etiquetar pares de frases en tareas de construccion de recursos lexicos y reducir el coste de anotacion humana, revisando posteriormente los casos de baja confianza.
- Investigacion sobre ensamblados y estrategias de respaldo: reproducir el ensemble de la subtarea 2 de SemEval-2027 Task 3 y estudiar el peso del componente cross-encoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 278,8 millones de parametros, en precision completa (fp32) el peso ronda los 1,1 GB, por lo que la inferencia cabe comodamente en GPU de consumo. Las cifras concretas de VRAM en fp16/bf16 o cuantizado no estan documentadas.
- GPU recomendadas: no disponible; por tamano, cualquier GPU con al menos unos pocos GB de VRAM es suficiente, incluidas GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4-6 GB de VRAM o mas, aunque no hay mediciones publicadas.
- Opciones de despliegue: transformers (libreria declarada), text-embeddings-inference (tag `text-embeddings-inference` y `endpoints_compatible`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `phungthanhtu/semeval2027-task3-wic-mdeberta-6lang` | 278,8 M | 256 tokens | WiC binario (cross-encoder) | MIT | Hugging Face |
| `microsoft/mdeberta-v3-base` | no disponible en la informacion proporcionada | no disponible | Modelo base multilingue | MIT | Hugging Face |
| `phungthanhtu/semeval2027-task3-wic-mdeberta-def-aug2` | adaptador LoRA sobre el modelo base de esta ficha | no disponible | WiC con aumento por definiciones | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de resultados de rendimiento que permitan comparar la calidad de estos modelos entre si.

## Limitaciones y advertencias

- Modelo declarado por el autor como de investigacion para Word-in-Context y cambio semantico lexico, no destinado a produccion.
- Entrenado con datos WiC anotados mediante crowdsourcing, por lo que puede heredar sesgos de anotacion y de los corpus de origen.
- Riesgo de alucinacion no aplica en sentido generativo (es un clasificador), pero si existe riesgo de clasificaciones erroneas en pares ambiguos o fuera de dominio.
- Longitud maxima de 256 tokens: frases o contexto mas largos se truncan, lo que puede degradar la precision en contextos extensos.
- La lista exacta de idiomas soportados no esta documentada; solo se indica que se combinaron datos de seis idiomas.
- Licencia MIT: permite uso comercial y modificacion, pero el autor desaconseja explicitamente el uso en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion por terceros.
- Los metadatos de idiomas del Hub aparecen como no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phungthanhtu/semeval2027-task3-wic-mdeberta-6lang
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Adaptador relacionado: https://huggingface.co/phungthanhtu/semeval2027-task3-wic-mdeberta-def-aug2
