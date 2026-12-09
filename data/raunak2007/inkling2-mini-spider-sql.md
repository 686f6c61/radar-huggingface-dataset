# raunak2007/inkling2-mini-spider-sql

## Resumen

inkling2-mini-spider-sql es un adaptador LoRA (rank 32, alpha 64) sobre el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario raunak2007 para la competicion White Circle Halo (pista `ft-inkling`). Su proposito es ensenar al modelo a generar una unica consulta SQLite que responda a una pregunta formulada sobre un esquema de base de datos proporcionado en el propio prompt, operando con esfuerzo de razonamiento "none". El adaptador modifica unicamente la atencion de la torre de texto en las 24 capas; los expertos, el router y la torre de vision permanecen intactos.

El modelo base Inkling-2-Mini es un modelo de Thinking Machines con arquitectura de mezcla de expertos (MoE) y capacidad de vision, distribuido bajo licencia Apache-2.0. El adaptador se entrena sobre la version de revision `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9` y se sirve con vLLM v0.35.0, con un parser de razonamiento especifico (`inkling`) que separa el bloque de pensamiento del contenido final.

La relevancia de esta ficha radica en que documenta un caso de ajuste fino especializado en text-to-SQL sobre un modelo MoE moderno, con metricas de exactitud de ejecucion medidas de forma rigurosa (1.034 preguntas de Spider dev, intervalos de confianza bootstrap) y una mejora reportada de +8,54 puntos porcentuales sobre el modelo base. El adaptador ocupa solo 30,9 MB, lo que lo hace muy ligero de distribuir y desplegar junto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base Inkling-2-Mini) |
| Parametros totales | no disponible (adaptador de 30,9 MB; parametros del base no disponibles) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (configuracion de servicio recomendada) |
| Tipos de cuantizacion | Base servido con expertos NVFP4/MXFP8; adaptador en bf16/safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 (adaptador); sujeto a la Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | safetensors (PEFT; dos variantes: top-level para vLLM y `halo-adapter/` para Halo) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 64 aplicado sobre las proyecciones q, k, v, sesgo de posicion relativa y o de la atencion de la torre de texto, en las 24 capas del modelo base. No se tocan los expertos, el router ni la torre de vision. El entrenamiento se realizo con SFT de Halo sobre 6.929 filas (Spider train menos 71 duplicados cercanos de items de dev), cada una con esfuerzo de razonamiento "none", empaquetadas a 8.192 tokens, durante 2 epocas (528 pasos), con learning rate 1e-4 cosine, sobre una H200 en Modal, partiendo de la release desquantizada a bf16. La receta esta publicada en la rama `ft-inkling` del repositorio de Halo del autor.

Una innovacion tecnica destacable es que el adaptador se entrena sobre expertos en bf16 pero se sirve sobre los expertos NVFP4/MXFP8 de la release, y las puntuaciones reportadas se midieron exactamente en esa configuracion de servicio (vLLM v0.35.0 sobre una H100). El adaptador top-level tiene el escalado LoRA integrado (`lora_alpha` igual a `r`), mientras que la variante `halo-adapter/` conserva r 32 / alpha 64 para continuar entrenando con Halo.

## Capacidades

- Generacion de consultas SQLite unicas a partir de un esquema (`CREATE TABLE`) y una pregunta en lenguaje natural.
- Razonamiento de esfuerzo "none": respuestas directas, con posible bloque corto de pensamiento que el parser `inkling` separa del contenido.
- Ejecucion correcta sobre bases de datos SQLite pequenas (evaluado en Spider dev).
- Capacidad multilingue: solo ingles declarado.
- Soporte de tool calling, agentes, vision o audio: no evaluado tras el entrenamiento (la torre de vision no se modifica pero no se evalua).
- Modo de pensamiento: el adaptador fue entrenado sin pensamiento y "probablemente piensa menos"; otros niveles de esfuerzo no se evaluaron.

## Casos de uso

- Generacion de SQL en asistentes de analitica: el modelo recibe el esquema de la base de datos y la pregunta del usuario y devuelve una consulta SQLite ejecutable, adecuado por su exactitud de ejecucion del 79,98 % en Spider dev.
- Automatizacion de informes internos: integrado en un pipeline que traduce preguntas de negocio a consultas sobre bases SQLite pequenas, con salida de una sola consulta por pregunta.
- Evaluacion y benchmarking de text-to-SQL: util como referencia de adaptador ligero (30,9 MB) para comparar estrategias de ajuste fino sobre modelos MoE.
- Prototipado rapido con vLLM: el adaptador se carga con `--enable-lora` y `--lora-modules`, lo que permite servir el modelo base y el adaptador especializado en el mismo despliegue.
- Educacion y formacion en SQL: el modelo puede generar consultas de ejemplo a partir de esquemas docentes, con la advertencia de que solo se ha validado en Spider dev.
- Investigacion en ajuste fino eficiente: la receta publicada (LoRA r 32, 528 pasos, una H200) sirve como plantilla reproducible para adaptar modelos MoE a tareas estructuradas.

## Benchmarks y rendimiento

| Eval set | Preguntas | Base | Seed 0 (este adaptador) | Media de 3 seeds | Delta |
|---|---|---|---|---|---|
| Spider dev (20 bases sin filas de entrenamiento), esfuerzo none | 1.034 | 71,47 | 79,98 | 80,01 | +8,54 |

Exactitud de ejecucion: el SQL de la respuesta se ejecuta en modo solo lectura sobre la base de la pregunta y es correcto cuando sus filas coinciden con las de la consulta gold (como multiconjunto, o en orden si la gold tiene `ORDER BY`). Decodificacion greedy, maximo 1.024 tokens nuevos. Seed 0 frente al base, emparejado por pregunta: +8,51 pt, IC bootstrap 95 % [+5,80, +11,22]; 148 preguntas corregidas, 60 rotas. En las 1.009 preguntas donde el base escribio SQL (73,24 % correctas), el adaptador alcanza 80,38 % (+7,14 pt, IC 95 % [+4,46, +9,81]); acierta 16 de las 25 preguntas sin consulta del base (1,55 pt).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo base; el adaptador anade solo 30,9 MB.
- GPU recomendadas: H100 (medicion oficial con vLLM v0.35.0); H200 para entrenamiento (Modal).
- Cabe en GPU consumer: no disponible (depende del modelo base Inkling-2-Mini, no documentado aqui).
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 64 --lora-target-modules qkvr wo_ud --lora-modules spider=inkling_adapter --reasoning-parser inkling --max-model-len 8192 --limit-mm-per-prompt.image 0`; tambien compatible con Halo para reentrenamiento.
- Latencia y throughput: no disponibles; se empleo decodificacion greedy con maximo 1.024 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Spider dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inkling2-mini-spider-sql (este) | LoRA r 32 sobre Inkling-2-Mini | 8.192 | 79,98 % exactitud de ejecucion | Apache-2.0 | Hugging Face |
| Inkling-2-Mini (base) | no disponible | no disponible | 71,47 % exactitud de ejecucion | Apache-2.0 | Hugging Face |
| Otros adaptadores text-to-SQL sobre Spider | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con otros modelos text-to-SQL en la informacion proporcionada.

## Limitaciones y advertencias

- Solo evaluado en Spider dev: preguntas en ingles, bases SQLite pequenas, una consulta por pregunta.
- Spider dev es publico desde 2018; el modelo base podria haberlo visto, lo que puede inflar las metricas.
- Medido unicamente con esfuerzo de razonamiento "none"; el adaptador fue entrenado sin pensamiento y probablemente piensa menos. Otros esfuerzos, chat general, uso de herramientas y entrada de imagen no se evaluaron tras el entrenamiento.
- Riesgo de alucinacion de esquemas o columnas inexistentes no cuantificado.
- Restricciones de licencia: Apache-2.0 para el adaptador, pero la Model Acceptable Use Policy de Thinking Machines cubre el modelo y cualquier version modificada, incluido este adaptador; leerla antes de usar.
- Los datos de entrenamiento (Spider 1.0 train) estan bajo CC BY-SA 4.0, lo que puede condicionar la redistribucion de derivados.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/raunak2007/inkling2-mini-spider-sql
- Dataset de entrenamiento: https://huggingface.co/datasets/raunak2007/inkling2-mini-spider-sql-data
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio Halo: https://github.com/whitecircle/halo
- Receta de entrenamiento (rama ft-inkling): https://github.com/raunak2007/halo
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- vLLM: https://github.com/vllm-project/vllm
