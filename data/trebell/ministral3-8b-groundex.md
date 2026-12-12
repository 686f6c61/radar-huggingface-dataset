# trebell/ministral3-8b-groundex

## Resumen

Ministral 3 8B Groundex es un ajuste fino del modelo Mistralai/Ministral-3-8B-Instruct-2512-BF16, desarrollado por el usuario trebell para la competicion Halo de White Circle (pista `ft-mistral`). El modelo esta especializado en extraccion de informacion con anclaje documental (grounded extraction): dado un documento y una lista de campos con nombre, tipo y descripcion, devuelve un unico objeto JSON en el que cada campo contiene un valor y una cita literal (evidence) extraida del propio documento, o `null` cuando el documento no declara ese campo. Esta disenado para que toda respuesta sea verificable contra el texto fuente y para eliminar las respuestas inventadas en campos ausentes.

El modelo parte de la arquitectura Mistral 3 del modelo base (transformer denso, licencia Apache 2.0, idioma ingles) y se ha afinado mediante LoRA r32 sobre las proyecciones del modelo de lenguaje, con los adaptadores fusionados en los pesos finales. Cuenta con 8.918.026.240 parametros totales y un repositorio de 17,9 GB en formato safetensors. Su relevancia practica reside en que supera de forma clara a su modelo base en exactitud documental (0,927 frente a 0,543 en el conjunto generado de evaluacion) sin degradar de forma significativa capacidades generales como GSM8K o MMLU.

El modelo esta pensado para pipelines de extraccion estructurada sobre documentos reales (formularios, nominas, recibos, informes) donde la trazabilidad de cada dato es un requisito. Su licencia Apache 2.0 permite uso comercial, y su tamano de 8B lo hace desplegable en una unica GPU de 24 GB, como demuestra la demo publica del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral 3), ajuste fino con LoRA r32 fusionado |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el autor sirve con `--max-model-len 16384`) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors BF16; el autor no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del Mistral 3 8B Instruct (variante 2512, en BF16). El entrenamiento se realizo con la herramienta Halo 1.3.0 del autor, aplicando LoRA con rango 32 sobre las proyecciones del modelo de lenguaje y fusionando despues los adaptadores en los pesos del modelo base. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; la model card unicamente indica que el ajuste se hizo para la competicion Halo (pista `ft-mistral`) y que el codigo, la receta de entrenamiento y los registros de ejecucion estan en el repositorio del autor.

La innovacion principal no es arquitectonica sino de comportamiento: el modelo aprende a emitir, para cada campo solicitado, un objeto `{"value": ..., "evidence": "..."}` donde la evidencia es el pasaje literal mas corto del documento que respalda el valor, o `null` si el documento no declara el campo. El prompt de sistema y el turno de usuario son fijos (definidos en `groundex/prompt.py`): instrucciones de formato, lista de campos con tipo y descripcion, y el documento entre triples comillas. Segun los resultados publicados, este enfoque supera alternativas como el uso de ejemplos resueltos en el prompt (0,624 de exactitud documental) o la decodificacion restringida por esquema (0,550), frente al 0,932 del modelo afinado.

## Capacidades

- Extraccion de informacion estructurada: recibe un documento y una lista de campos tipados y devuelve un objeto JSON con valor y evidencia literal por campo.
- Anclaje documental (grounding): cada valor va acompanado de una cita verbatim verificable; los campos no declarados se devuelven como `null` en lugar de inventarse.
- Cumplimiento estricto de formato: responde exactamente con las claves solicitadas, en orden, con formatos definidos para fechas, numeros y enumerados.
- Razonamiento y matematicas basicas: conserva capacidades generales del modelo base, con resultados en GSM8K de 0,9363 y MMLU de 0,71 en la evaluacion del autor.
- Seguimiento de instrucciones: 0,597 en IFEval en la comprobacion general del autor.
- Tool calling / function calling: 0,87 en BFCL simple, heredado del modelo base.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Extraccion de datos de nominas y documentos fiscales: el modelo lee tablas y columnas (por ejemplo, distingue la columna CURRENT de la ADJUSTED en una declaracion de ingresos) y devuelve cada importe con la fila literal como evidencia, lo que permite auditar cada cifra extraida.
- Procesamiento de recibos y facturas: en el benchmark SROIE obtiene un F1 de valor de 0,9123 y un 70,65% de recibos con todos los valores correctos, por lo que es adecuado para digitalizar tickets en pipelines contables con verificacion humana de las citas.
- Digitalizacion de formularios administrativos: sobre 22 documentos publicos federales de EE. UU. alcanza un F1 estricto de 0,882, util para extraer campos de formularios gubernamentales manteniendo la trazabilidad al texto original.
- Verificacion y auditoria documental: al devolver la cita verbatim de cada valor, un sistema posterior puede comprobar automaticamente que la evidencia aparece en el documento y descartar o marcar los campos sin respaldo.
- Extraccion con esquemas variables: el modelo acepta nombres y descripciones de campos arbitrarios en el prompt; segun el autor, con campos reformulados mantiene 0,902 de exactitud documental en el conjunto generado, lo que permite reutilizar un mismo despliegue para distintos tipos de documento sin reentrenar.
- Enriquecimiento de bases de datos y busqueda: integrado con vLLM detras de una API compatible con OpenAI, puede alimentar procesos batch de extraccion sobre corpus documentales, devolviendo JSON listo para insertar en una base de datos con la evidencia como campo de auditoria.
- Control de calidad de datos extraidos: los campos ausentes se devuelven como `null` (solo un 0,3-1,4% de respuestas inventadas en el conjunto generado, frente al 2,7-5,1% del base), lo que reduce la contaminacion en pipelines que no pueden permitirse valores alucinados.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (conjuntos generados de evaluacion, documentos reales y benchmarks generales):

| Conjunto | Metrica | Base | Este modelo |
|---|---|---|---|
| Eval generada, semillas 1-3 x 500 items | document exact (media) | 0,543 | 0,927 |
| Eval generada, semillas 1-3 x 500 items | strict field F1 (media) | 0,9255 | 0,9937 |
| Eval generada, semillas 1-3 x 500 items | respuestas en campos ausentes | 2,7-5,1% | 0,3-1,4% |
| Eval generada, semilla 4 (500 items) | document exact / strict field F1 | 0,510 / 0,9229 | 0,932 / 0,9932 |
| 22 documentos publicos reales | strict F1 / document exact | 0,639 / 0,18 | 0,882 / 0,45 |
| 22 documentos publicos reales (post-hoc) | value F1 / documentos con todos los valores correctos | 0,880 / 7 de 22 | 0,929 / 14 de 22 |
| Eval generada, semillas 5 y 6 | document exact | 0,524 / 0,528 | 0,926 / 0,932 |
| Semilla 4, alternativas | document exact | base con 3 ejemplos: 0,624; decodificacion restringida: 0,550; Ministral 3 14B zero-shot: 0,634 | 0,932 |
| Nombres y descripciones de campos reformulados | document exact, semilla 4 / 22 documentos reales | 0,526 / 0,1818 | 0,902 / 0,2727 |
| 14 documentos publicos nuevos, 168 campos juzgados a ciegas | proporcion de campos correctos | 0,7202 | 0,9702 |
| 27 documentos publicos nuevos, 324 campos juzgados a ciegas | proporcion de campos totalmente correctos (mayoria de jueces) | 0,7276 | 0,8978 |
| SROIE (712 imagenes de recibos) | value F1 / recibos con todos los valores correctos / strict F1 | 0,8558 / 0,559 / 0,6931 | 0,9123 / 0,7065 / 0,797 |
| NuExtract 2.0 8B (valores solo) | documentos con todos los valores correctos: SROIE / semilla 4 / 22 documentos reales | 0,7458 / 0,5 / 0,1818 | 0,7065 / 0,95 / 0,6364 |
| Comprobacion general (2026-12-07) | GSM8K / MMLU / IFEval / BFCL simple | 0,9409 / 0,71 / 0,5767 / 0,8625 | 0,9363 / 0,71 / 0,597 / 0,87 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan aproximadamente 17,9 GB, por lo que se necesita una GPU de 24 GB o superior para servir el modelo sin cuantizar con contexto moderado; el autor indica que la demo publica funciona en una unica GPU de 24 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para BF16; para GPUs con menos memoria seria necesario cuantizar, aunque el autor no publica pesos GGUF ni cuantizaciones oficiales.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) segun la demo del autor, siempre que se limite la longitud de contexto.
- Opciones de despliegue: el autor documenta vLLM con `vllm serve trebell/ministral3-8b-groundex --max-model-len 16384 --config-format hf --load-format hf --tokenizer-mode hf`. No se documentan otras opciones (llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en extraccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 8B Groundex | 8,9B | no disponible | document exact 0,932 (semilla 4); strict F1 0,882 en 22 documentos reales | Apache 2.0 | Hugging Face |
| Mistralai/Ministral-3-8B-Instruct-2512-BF16 (base) | 8,9B | no disponible | document exact 0,510 (semilla 4); strict F1 0,639 en 22 documentos reales | Apache 2.0 (segun el modelo base referenciado) | Hugging Face |
| Ministral 3 14B (zero-shot) | no disponible | no disponible | document exact 0,634 (semilla 4) | no disponible | Hugging Face |
| NuExtract 2.0 8B | no disponible | no disponible | documentos con todos los valores correctos: 0,7458 en SROIE, 0,5 en semilla 4, 0,1818 en 22 documentos reales | no disponible | Hugging Face |

## Limitaciones y advertencias

- Idiomas: la model card solo declara ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Dependencia del prompt: el modelo espera el formato exacto del sistema y del turno de usuario definidos en `groundex/prompt.py`; desviarse de ese formato puede degradar la calidad de la extraccion.
- Alucinacion residual: aunque el modelo reduce las respuestas en campos ausentes al 0,3-1,4% en el conjunto generado, en documentos reales con campos reformulados la exactitud documental cae a 0,2727, lo que indica sensibilidad a la redaccion de los campos.
- Tablas y maquetacion: la verificacion de evidencia puede fallar si se ignora el marcado de tablas (strict F1 baja de 0,882 a 0,777 en ese escenario); conviene validar la evidencia con normalizacion de tablas.
- Evaluaciones sin etiquetas de referencia: parte de los resultados (documentos juzgados a ciegas por modelos) no cuentan con gold labels y deben interpretarse con cautela.
- Contexto: no se documenta la longitud de contexto nativa del modelo; el autor sirve con 16.384 tokens, por lo que documentos muy largos pueden requerir troceado.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo; conviene mantener validacion humana en produccion dada la naturaleza de la extraccion.
- Sin cuantizaciones oficiales publicadas: desplegar en GPUs de menos de 24 GB requerira cuantizar por cuenta propia, con posible perdida de calidad no evaluada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trebell/ministral3-8b-groundex
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio de codigo y receta de entrenamiento: https://github.com/tanishqbaweja/halo/tree/work/groundex
- Herramienta Halo: https://github.com/whitecircle/halo
- Writeup del autor: https://huggingface.co/spaces/trebell/groundex
- Demo en vivo: https://huggingface.co/spaces/trebell/groundex-demo
