# ronke21/HEntailment-Qwen3.6-27B-lora-hebnli15k

## Resumen

HEntailment-Qwen3.6-27B-lora-hebnli15k es un adaptador LoRA para el modelo base Qwen/Qwen3.6-27B, desarrollado por el autor ronke21 (trabajo de Ron Keinan y Reut Tsarfaty, publicado en EACL 2027). Su proposito es especializar un modelo generativo grande en inferencia de lenguaje natural (NLI) en hebreo, una tarea y un idioma con escasa cobertura en modelos abiertos. El adaptador se entrena sobre HebNLI, un conjunto de 15.000 filas balanceadas por clase procedentes de datos NLI traducidos.

El modelo resuelve la clasificacion de la relacion logica entre dos frases (premisa e hipotesis) en una de tres categorias: implicacion, contradiccion o neutralidad, emitiendo directamente la palabra hebrea correspondiente. Es relevante porque demuestra que el ajuste fino con LoRA sobre un modelo de 27.000 millones de parametros puede alcanzar un macro-F1 de 0,910 en el conjunto de validacion traducido HebNLI, aunque el rendimiento cae de forma marcada en los conjuntos de evaluacion nativos en hebreo.

El adaptador ocupa 0,3 GB e incluye proyecciones MLP ademas de la atencion, lo que lo diferencia de los LoRA convencionales limitados a las capas de atencion. La licencia del adaptador es Apache 2.0, mientras que los pesos del modelo base se rigen por su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only Qwen3.6-27B |
| Parametros totales | 27.000 millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.6-27B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizacion del base segun Qwen) |
| Idiomas soportados | hebreo (he); el modelo base es multilingue |
| Licencia | Apache 2.0 (adaptador); licencia del modelo base aplicable a sus pesos |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango 16, alpha 32 y dropout 0,05, aplicado tanto a las proyecciones de atencion como a las proyecciones MLP del transformer base. El entrenamiento uso tasa de aprendizaje 1e-4, hasta 3 epocas, optimizador paged AdamW de 8 bits, seleccion del mejor checkpoint por perdida de validacion y semilla 42. El conjunto de entrenamiento es HebNLI, con 15.000 filas balanceadas por clase procedentes de NLI traducido.

La inferencia se realiza por generacion greedy con un maximo de 8 tokens nuevos, seguida de una normalizacion de la etiqueta para mapear la salida a implicacion, contradiccion o neutralidad. El autor advierte que el soporte LoRA de vLLM no aplica correctamente el adaptador a esta arquitectura, por lo que la evaluacion debe hacerse con PEFT de Hugging Face. No se detalla el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de las 15.000 filas.

## Capacidades

- Clasificacion NLI en hebreo: determina la relacion logica entre premisa e hipotesis en tres clases (implicacion, contradiccion, neutralidad).
- Generacion de texto conversacional heredada del modelo base Qwen3.6-27B.
- Razonamiento y codigo del modelo base (no especializados por el adaptador).
- Soporte de tool calling y function calling heredado del base (no validado en el adaptador).
- Capacidades multilingues del base, aunque el adaptador esta orientado exclusivamente al hebreo.
- Salida controlada: responde con una unica palabra hebrea de etiqueta, lo que facilita el parseo en pipelines.

## Casos de uso

- Moderacion y verificacion de afirmaciones en hebreo: dado un texto fuente y una afirmacion derivada, el modelo clasifica si la afirmacion se sigue, contradice o es neutral respecto al texto, util para fact-checking automatizado en redacciones.
- Construccion de datasets NLI en hebreo: el adaptador puede etiquetar pares de frases a gran escala para generar corpus de entrenamiento adicionales en un idioma con pocos recursos.
- Busqueda semantica y recuperacion: clasificar si un fragmento recuperado implica la consulta del usuario permite filtrar resultados en un motor de busqueda en hebreo antes de la generacion de respuesta.
- Sistemas de preguntas y respuestas extractivas: validar que la respuesta candidata esta respaldada por el pasaje de contexto mediante la etiqueta de implicacion.
- Deteccion de contradicciones en documentacion legal o medica en hebreo: comparar versiones de un texto o afirmaciones entre documentos para senalar inconsistencias.
- Evaluacion de resumenes automaticos: usar la relacion de implicacion entre el resumen y el documento original como metrica auxiliar de fidelidad en hebreo.
- Investigacion en transferencia entre tareas: el adaptador sirve como punto de partida reproducible (semilla 42) para estudiar el rendimiento cruzado entre benchmarks NLI en hebreo.

## Benchmarks y rendimiento

Macro-F1 en test, comparando el checkpoint de semilla 42 con la media y desviacion tipica del paper sobre las semillas 42/43/44:

| Conjunto de test | Este modelo (semilla 42) | Paper (media ± SD) |
|---|---:|---:|
| HeQ | 0,610 | 0,646 ± 0,126 |
| QASem | 0,654 | 0,687 ± 0,082 |
| HeSum | 0,395 | 0,417 ± 0,062 |
| HebSummaries | 0,182 | 0,204 ± 0,019 |
| Hebrew-Paraphrase | 0,437 | 0,436 ± 0,067 |
| HebNLI (traducido) | 0,910 | 0,912 ± 0,008 |
| LCHAIM (traducido) | 0,660 | 0,663 ± 0,007 |

## Requisitos de hardware

- El adaptador en si ocupa 0,3 GB; el modelo base de 27.000 millones de parametros requiere memoria significativa.
- En bfloat16, el modelo base necesita aproximadamente 54 GB de VRAM solo para pesos, mas memoria para activaciones y cache KV; se recomienda A100 80 GB o H100.
- Con cuantizacion de 8 bits el base baja a unos 27 GB, viable en una RTX 4090 (24 GB) solo con cuantizacion de 4 bits (unos 14-16 GB) y margen limitado para contexto.
- Despliegue recomendado con Hugging Face Transformers + PEFT; vLLM no aplica correctamente el LoRA a esta arquitectura segun el autor.
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3.6-27B + LoRA) | 27.000 M (base) | no disponible | NLI hebreo via LoRA | Apache 2.0 (adaptador) | Hugging Face |
| Modelo base Qwen3.6-27B sin adaptar | 27.000 M | no disponible | Generacion general multilingue | licencia Qwen | Hugging Face |
| Adaptadores NLI especializados de menor tamano | no disponible | no disponible | NLI multilingue | variable | no disponible |

No se dispone de datos publicados que permitan una comparacion cuantitativa directa con alternativas especificas de NLI en hebreo en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy desigual entre conjuntos: 0,910 en HebNLI traducido frente a 0,182 en HebSummaries y 0,395 en HeSum, lo que indica escasa generalizacion a dominios nativos.
- El adaptador se entrena sobre NLI traducido, no sobre datos nativos en hebreo; los benchmarks traducidos pueden sobreestimar la calidad real.
- vLLM no aplica el LoRA correctamente a esta arquitectura; el despliegue en produccion con ese motor no es fiable.
- La salida depende de la generacion greedy y de la normalizacion de etiquetas; variaciones en el prompt pueden alterar la clasificacion.
- Riesgo de alucinacion heredado del modelo base si se usa fuera de la tarea NLI.
- Idiomas: el adaptador esta orientado solo al hebreo; su uso en otros idiomas no esta validado.
- La licencia Apache 2.0 cubre el adaptador, pero los pesos del base Qwen3.6-27B se rigen por su propia licencia, que debe revisarse para uso comercial.
- Con solo 21 descargas y 0 likes, el modelo tiene validacion comunitaria practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/HEntailment-Qwen3.6-27B-lora-hebnli15k
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Paper: https://arxiv.org/abs/2611.37176
- Repositorio GitHub: https://github.com/Ronke21/HEntailment-Hebrew-NLI-Repurposing
- Dataset: https://huggingface.co/datasets/ronke21/HEntailment
