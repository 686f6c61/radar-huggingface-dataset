# ronke21/HEntailment-gemma-4-12B-it-lora-hebnli15k

## Resumen

HEntailment-gemma-4-12B-it-lora-hebnli15k es un adaptador LoRA publicado por el usuario ronke21 sobre el modelo base google/gemma-4-12B-it, especializado en inferencia de lenguaje natural (NLI) en hebreo. El adaptador se ha entrenado sobre HebNLI, un conjunto de 15.000 filas equilibradas por clase traducidas para la tarea, y produce como salida una de tres etiquetas en hebreo: היסק (implicación), סתירה (contradicción) o ניטרלי (neutral).

El modelo no es un LLM completo, sino un adaptador PEFT de pequeño tamano (el repositorio ocupa 0,3 GB) que se carga sobre los pesos del modelo base Gemma 4 de 12.000 millones de parámetros. Su relevancia radica en que aborda una laguna concreta: el NLI en hebreo, un idioma con menos recursos que el inglés, y lo hace reutilizando un modelo generativo multilingüe en lugar de entrenar un clasificador específico desde cero.

Forma parte del trabajo de investigación "Lost in Translation, Found in Other Benchmarks: Cross-Task Transfer for Natural Language Inference" (Keinan y Tsarfaty, EACL 2027), que estudia la transferencia entre tareas y benchmarks para NLI en hebreo. El adaptador se distribuye con licencia Apache 2.0, aunque los pesos del modelo base conservan la licencia propia de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 4 12B-it) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones de Gemma) |
| Idiomas soportados | Hebreo (he) |
| Licencia | Apache 2.0 (adaptador); la licencia del modelo base aplica a sus pesos |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango 16, alpha 32 y dropout 0,05, sobre el modelo base Gemma 4 12B-it. El entrenamiento usó una tasa de aprendizaje de 1e-4, hasta 3 épocas, optimizador paged AdamW de 8 bits, selección del mejor checkpoint por pérdida de validación y semilla 42. Los datos de entrenamiento son HebNLI, 15.000 filas equilibradas por clase procedentes de NLI traducido.

La innovación metodológica no está en la arquitectura del adaptador, sino en el enfoque de evaluación: el modelo se evalúa mediante generación greedy de 8 tokens nuevos seguida de normalización de la etiqueta, envolviendo el prompt en la plantilla de chat del modelo. Esto permite reutilizar un modelo generativo conversacional como clasificador de NLI sin cabeza de clasificación dedicada, y el paper estudia cómo se transfiere el rendimiento entre distintos benchmarks de hebreo.

## Capacidades

- Clasificación de inferencia de lenguaje natural en hebreo en tres clases: implicación, contradicción y neutral.
- Generación de texto conversacional heredada del modelo base Gemma 4 12B-it.
- Evaluación mediante generación greedy con normalización de etiqueta.
- Soporte de la plantilla de chat del modelo base para formatear las entradas.
- Capacidades multilingües del modelo base (aunque el adaptador está afinado específicamente para hebreo).
- No se documentan capacidades de tool calling, agentes, visión ni audio en el adaptador.

## Casos de uso

- Clasificación de pares premisa-hipótesis en hebreo: el adaptador recibe dos frases y devuelve una de las tres etiquetas de NLI, adecuado para pipelines de evaluación de consistencia textual.
- Detección de contradicciones en documentación: útil para verificar si dos afirmaciones de un corpus hebreo son compatibles, contradictorias o neutrales.
- Filtrado de pares en datasets de entrenamiento: permite descartar pares con relación lógica inconsistente antes de usarlos en fine-tuning.
- Evaluación de sistemas de resumen en hebreo: comparando el resumen con el texto fuente mediante NLI para detectar contradicciones.
- Investigación en transferencia entre tareas: sirve como punto de partida reproducible para estudiar cross-task transfer en NLI hebreo, dado que el paper publica medias y desviaciones por semilla.
- Prototipado de asistentes de verificación factual en hebreo: integrado en un pipeline que comprueba si una respuesta generada se sigue lógicamente de una fuente.
- Benchmarking de modelos base: el adaptador permite medir cómo un LLM generativo se comporta como clasificador NLI tras un fine-tuning ligero.

## Benchmarks y rendimiento

Resultados de macro-F1 en el conjunto de test (semilla 42) frente a la media ± desviación estándar del paper sobre las semillas 42/43/44:

| Conjunto de test | Este modelo (seed 42) | Paper: media ± SD |
|---|---:|---:|
| HeQ | 0,533 | 0,578 ± 0,068 |
| QASem | 0,600 | 0,651 ± 0,045 |
| HeSum | 0,361 | 0,364 ± 0,040 |
| HebSummaries | 0,227 | 0,220 ± 0,006 |
| Hebrew-Paraphrase | 0,477 | 0,466 ± 0,034 |
| HebNLI (traducido) | 0,907 | 0,898 ± 0,011 |
| LCHAIM (traducido) | 0,631 | 0,634 ± 0,007 |

HebNLI y LCHAIM son benchmarks traducidos; los otros cinco son conjuntos de test propios de HEntailment. El rendimiento es alto en los conjuntos traducidos (0,907 en HebNLI) y notablemente más bajo en HebSummaries (0,227), lo que sugiere dificultad para transferir a resúmenes nativos.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB; el modelo base Gemma 4 12B-it requiere aproximadamente 24 GB en bfloat16.
- GPU recomendadas: A100 40/80 GB, H100, o RTX 4090 (24 GB) para el base en bfloat16; con cuantización de 8 bits cabe en GPUs de 16 GB.
- Cabe en GPU de consumo (RTX 4090, 3090) usando el base cuantizado; el adaptador en sí es ligero.
- Despliegue: transformers + peft (según el ejemplo de la model card), y potencialmente vLLM o TGI con soporte de adaptadores LoRA, aunque no se documenta explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (HEntailment gemma-4-12B LoRA) | LoRA sobre 12B | No disponible | NLI hebreo vía generación | Apache 2.0 (adaptador) | Hugging Face |
| Modelos NLI hebreos específicos (p. ej. basados en encoder) | No disponible | No disponible | Clasificación supervisada | No disponible | No disponible |
| Gemma 4 12B-it (base) | 12B | No disponible | LLM generativo multilingüe | Licencia de Google | Hugging Face |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está afinado exclusivamente para hebreo; su uso en otros idiomas no está validado.
- El rendimiento en HebSummaries es bajo (0,227), lo que indica limitaciones para tareas de resumen.
- La evaluación depende de generación greedy y normalización de etiqueta; respuestas fuera del vocabulario esperado pueden producir etiquetas nulas.
- No se documentan sesgos específicos, pero hereda los del modelo base y de los datos traducidos de HebNLI.
- Riesgo de alucinación inherente al modelo generativo base.
- La licencia Apache 2.0 cubre el adaptador, pero el uso comercial debe respetar la licencia del modelo base Gemma.
- El adaptador requiere cargar el modelo base completo, con el coste de memoria asociado.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/HEntailment-gemma-4-12B-it-lora-hebnli15k
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Paper: https://arxiv.org/abs/2611.37176
- Repositorio GitHub: https://github.com/Ronke21/HEntailment-Hebrew-NLI-Repurposing
- Dataset: https://huggingface.co/datasets/ronke21/HEntailment
