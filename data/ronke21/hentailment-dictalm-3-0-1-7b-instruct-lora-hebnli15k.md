# ronke21/HEntailment-DictaLM-3.0-1.7B-Instruct-lora-hebnli15k

## Resumen

HEntailment-DictaLM-3.0-1.7B-Instruct-lora-hebnli15k es un adaptador LoRA publicado por el usuario ronke21 (Ron Keinan, en el contexto del trabajo con Reut Tsarfaty) sobre el modelo base dicta-il/DictaLM-3.0-1.7B-Instruct. Su proposito es resolver la inferencia de lenguaje natural (NLI) en hebreo: dado un par premisa-hipotesis, el modelo debe clasificar la relacion logica como implicacion (היסק), contradiccion (סתירה) o neutralidad (ניטרלי). Se trata, por tanto, de un ajuste especializado de una tarea de clasificacion de tres clases sobre un modelo generativo de 1.700 millones de parametros.

El adaptador se entrena sobre HebNLI, un conjunto de 15.000 filas equilibradas por clase y de origen traducido, y forma parte de una investigacion mas amplia sobre transferencia entre tareas para NLI en hebreo, publicada en EACL 2027 (arXiv:2611.37176). La relevancia actual radica en que demuestra que un modelo generativo pequeno, ajustado con LoRA, puede alcanzar un rendimiento competitivo en NLI hebreo con un coste de entrenamiento e inferencia muy bajo, y que los benchmarks NLI traducidos no predicen bien el rendimiento en conjuntos nativos.

El modelo es un adaptador de 0,1 GB que requiere cargar por separado el modelo base; la licencia del adaptador es Apache 2.0, mientras que los pesos del modelo base se rigen por su propia licencia. El uso previsto es la clasificacion NLI en hebreo mediante generacion greedy de la etiqueta, no la generacion libre de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r 16, alpha 32, dropout 0.05) sobre transformer decoder-only DictaLM-3.0-1.7B-Instruct |
| Parametros totales | 1.700 millones (modelo base); adaptador LoRA de 0,1 GB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache 2.0 (adaptador); la licencia del modelo base se aplica a sus pesos |
| Formato de pesos | safetensors (PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DictaLM-3.0-1.7B-Instruct, un transformer decoder-only de 1.700 millones de parametros orientado a generacion de texto en hebreo. La tecnica de ajuste es LoRA con rango 16, alpha 32 y dropout 0.05, con tasa de aprendizaje 1e-4, hasta 3 epocas, optimizador paged AdamW de 8 bits, seleccion del mejor checkpoint por perdida de validacion y semilla 42. El entrenamiento se realiza sobre las 15.000 filas equilibradas por clase de HebNLI, un conjunto de NLI traducido.

La innovacion metodologica no reside en la arquitectura, sino en el planteamiento experimental: el trabajo estudia la transferencia entre tareas para NLI en hebreo y compara el rendimiento en benchmarks traducidos (HebNLI, LCHAIM) frente a conjuntos nativos de la tarea (HeQ, QASem, HeSum, HebSummaries, Hebrew-Paraphrase). La evaluacion se hace por generacion greedy de hasta 8 tokens nuevos y posterior normalizacion de la etiqueta hebrea generada a una de las tres clases.

## Capacidades

- Clasificacion de inferencia de lenguaje natural en hebreo en tres clases: implicacion, contradiccion y neutralidad.
- Generacion de texto restringida a la etiqueta de salida (hasta 8 tokens nuevos en la evaluacion).
- Formato conversacional heredado del modelo base Instruct.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el adaptador esta especializado en una unica tarea de clasificacion.
- Capacidades multilingues: limitadas al hebreo segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Moderacion de contenido factual: comprobar si una afirmacion (hipotesis) se deduce de un texto fuente (premisa) en hebreo, usando la salida de tres clases para marcar contenido no sustentado.
- Verificacion de respuestas en sistemas RAG en hebreo: dado un fragmento recuperado y una respuesta generada, clasificar si la respuesta esta implicada, la contradice o es neutral, como filtro de alucinaciones.
- Enriquecimiento de datasets de NLI: etiquetar pares premisa-hipotesis en hebreo a bajo coste para construir corpus de entrenamiento o evaluacion.
- Deteccion de contradicciones en documentacion legal o normativa hebrea: comparar clausulas o versiones de un texto y senalar incompatibilidades logicas.
- Evaluacion de resumenes en hebreo: comprobar si cada frase del resumen esta implicada por el documento original, aprovechando los resultados reportados en HeSum y HebSummaries.
- Filtrado de pares de preguntas y respuestas: determinar si una respuesta candidata es coherente con la pregunta o la contradice en pipelines de QA.
- Analisis de consistencia en bases de conocimiento: detectar entradas contradictorias entre si mediante clasificacion por pares.

## Benchmarks y rendimiento

Resultados de macro-F1 en test reportados en la model card (semilla 42) frente a la media ± desviacion tipica del paper sobre las semillas 42/43/44:

| Conjunto de test | Este modelo (semilla 42) | Paper (media ± SD) |
|---|---:|---:|
| HeQ | 0.634 | 0.658 ± 0.062 |
| QASem | 0.742 | 0.718 ± 0.035 |
| HeSum | 0.444 | 0.437 ± 0.021 |
| HebSummaries | 0.348 | 0.356 ± 0.036 |
| Hebrew-Paraphrase | 0.630 | 0.634 ± 0.005 |
| HebNLI (traducido) | 0.861 | 0.860 ± 0.003 |
| LCHAIM (traducido) | 0.454 | 0.448 ± 0.029 |

Los conjuntos HebNLI y LCHAIM son benchmarks traducidos; los otros cinco son conjuntos de test nativos de HEntailment. El rendimiento es alto en el conjunto traducido de entrenamiento (0.861) pero cae de forma notable en tareas nativas como HebSummaries (0.348) y HeSum (0.444), lo que refleja el gap de transferencia que motiva el paper.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en bfloat16 para el modelo base de 1.700 millones de parametros, mas el pequeno adaptador LoRA (0,1 GB en disco).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; A100, H100 o RTX 4090 sobran para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 o superiores; en configuraciones de 8 GB puede requerir cuantizacion del modelo base (no documentada en la ficha).
- Opciones de despliegue: transformers + peft segun el ejemplo oficial; compatible en principio con vLLM o TGI si se fusiona el adaptador en el modelo base (no verificado en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre DictaLM-3.0-1.7B-Instruct) | 1.700 M | no disponible | NLI hebreo (3 clases) | Apache 2.0 (adaptador) | Hugging Face, 18 descargas |
| dicta-il/DictaLM-3.0-1.7B-Instruct (base) | 1.700 M | no disponible | Generacion de texto hebreo | la del modelo base | Hugging Face |
| Modelos NLI hebreos del paper HEntailment | no disponible | no disponible | NLI hebreo | no disponible | no disponible |

No se dispone de datos comparativos de otros adaptadores NLI hebreos especificos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en NLI de tres clases en hebreo; no debe usarse como modelo generativo general.
- Brecha de transferencia: el rendimiento cae drasticamente en conjuntos nativos (HebSummaries 0.348, HeSum 0.444) frente al traducido de entrenamiento (0.861), por lo que no es fiable en dominios alejados del corpus de entrenamiento.
- El entrenamiento usa NLI traducido (HebNLI), lo que puede introducir artefactos de traduccion y sesgos del corpus original.
- Riesgo de alucinacion de etiquetas: la salida se obtiene por generacion libre y requiere normalizacion; si el modelo genera texto fuera de las tres etiquetas, la clasificacion falla.
- Limitacion idiomatica: solo hebreo; no se documenta soporte de otros idiomas.
- Licencia: el adaptador es Apache 2.0, pero los pesos del modelo base se rigen por su propia licencia, que debe verificarse antes de uso comercial.
- El modelo tiene muy poca adopcion (18 descargas, 0 likes) y una unica semilla evaluada en la model card; el paper reporta desviaciones tipicas notables en varios conjuntos (por ejemplo, HeQ ± 0.062).
- No hay informacion sobre cuantizacion, longitud de contexto ni latencia, lo que limita la planificacion de despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/HEntailment-DictaLM-3.0-1.7B-Instruct-lora-hebnli15k
- Modelo base: https://huggingface.co/dicta-il/DictaLM-3.0-1.7B-Instruct
- Paper: https://arxiv.org/abs/2611.37176
- Repositorio GitHub: https://github.com/Ronke21/HEntailment-Hebrew-NLI-Repurposing
- Dataset: https://huggingface.co/datasets/ronke21/HEntailment
