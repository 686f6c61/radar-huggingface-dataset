# xeditai/laiaric-24b-GGUF

## Resumen

Laiaric-24B es un modelo de lenguaje especializado en extraccion estructurada de texto a JSON, desarrollado por xeditai. Su funcion principal es convertir texto no estructurado (trazas de pila, tickets de SDK, especificaciones de servicios, configuraciones de agentes) en JSON que cumple un esquema proporcionado por el usuario. Cada campo extraido incluye un `value` y un `evidence` que referencia el fragmento de origen, lo que permite auditar la procedencia de cada dato. La version aqui descrita es la cuantizacion GGUF Q4_K_S, publicada para su uso con llama.cpp y con el adaptador LoRA ya fusionado.

El modelo parte de Mistral Small 24B como base, sobre el que se ha aplicado un ajuste fino supervisado orientado a extraccion con esquema. Segun la model card, el ajuste eleva el F1 exacto de campo del 92,59% al 99,17% en una muestra balanceada de 30 filas, con mejoras especialmente marcadas en tickets de SDK (+22,78 pp) y esquemas no vistos (+15,00 pp). El paquete GGUF pesa 13,55 GB y esta pensado para despliegue local en una o dos GPU de consumo.

La relevancia actual del modelo reside en su enfoque: no compite por conocimiento general, sino que se posiciona como un paso de extraccion determinista antes de un planificador o una herramienta. Su licencia Apache 2.0 y su formato GGUF lo hacen directamente integrable en pipelines de agentes que necesitan datos estructurados y verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral Small 24B) con ajuste fino LoRA |
| Parametros totales | 19.660.800 (segun safetensors del repo; el nombre comercial indica 24B, discrepancia no aclarada en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_S (GGUF); el adaptador LoRA se distribuye tambien en F16 GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador PEFT LoRA en el repo base |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only correspondiente a Mistral Small 24B, sobre el que se ha aplicado un ajuste fino mediante LoRA. El repositorio GGUF contiene dos variantes: un fichero Q4_K_S de 13,55 GB con el adaptador fusionado (standalone) y un adaptador F16 GGUF de 39,34 MB que se aplica sobre un GGUF compatible de Mistral Small 24B. El repositorio base (xeditai/laiaric-24b) distribuye los pesos del adaptador PEFT junto con los ficheros del tokenizador y la base de entrenamiento cuantizada a 4 bits.

El entrenamiento se orienta a una tarea concreta: dada una entrada de texto y un esquema JSON, generar un objeto que cumpla el esquema, con campos `value` y `evidence` y valores nulos cuando el esquema lo permite. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion se realizo sobre un subconjunto de 30 filas de un conjunto mayor de 300 filas (S2), balanceado en seis dominios, con un sobre de respuesta restringido por esquema. No se documentan innovaciones arquitectonicas propias mas alla del ajuste fino y del uso de restricciones de decodificacion por esquema.

## Capacidades

- Extraccion de texto a JSON con esquema: genera objetos JSON que respetan un esquema proporcionado, con validacion de campos y tipos.
- Trazabilidad por campo: cada valor extraido incluye un span de `evidence` que referencia el texto de origen.
- Manejo de valores ausentes: produce `null` cuando el esquema lo permite y el dato no aparece en la fuente; la model card reporta precision y recall de nulos de 1,0000 en la muestra evaluada.
- Extraccion en dominios tecnicos: especificaciones de aplicacion, triaje de fallos, configuraciones candidatas de agentes, propuestas de hillclimb para RL, tickets de bugs de SDK y esquemas no vistos.
- Integracion con decodificacion restringida: funciona con restricciones de esquema en el decodificador (grammar-constrained decoding), lo que eleva la validez de esquema del 20,97% al 94,28% en JSONSchemaBench GitHub Easy.
- Soporte de reintentos con realimentacion de error: el modelo puede corregir su salida si se le pasa el error del validador en un reintento.
- Generacion de texto general: al estar basado en Mistral Small, conserva capacidades de generacion, aunque la model card no las evalua.
- Tool calling y function calling: no documentado explicitamente en la informacion disponible.
- Capacidades multimodales o de audio: no disponibles.
- Modo de razonamiento explicito: no disponible.

## Casos de uso

- Extraccion de datos de tickets de soporte: el modelo convierte tickets de SDK en JSON con campos como componente afectado, version, mensaje de error y pasos de reproduccion. Es adecuado porque la model card reporta F1 de 1,0000 en tickets de SDK, frente a 0,7722 del modelo base.
- Triaje automatizado de fallos: a partir de trazas de pila y logs, genera un objeto estructurado con excepcion, modulo y causa probable, listo para alimentar un sistema de enrutado de incidencias.
- Preprocesado para agentes: se usa como paso previo a un planificador que consume JSON; la salida con `evidence` permite que el agente verifique la procedencia antes de actuar.
- Conversion de especificaciones de servicio a esquemas: transforma documentacion no estructurada en objetos JSON que cumplen un esquema de configuracion, util para generar manifiestos o validar despliegues.
- Generacion de configuraciones candidatas de agentes: extrae parametros de configuracion desde texto libre y los devuelve en el formato que espera un orquestador; la model card reporta F1 de 0,9500 en este dominio.
- Propuestas de hillclimb para RL: estructura propuestas de hiperparametros y variantes de entrenamiento desde notas o descripciones, con F1 de 1,0000 en la muestra evaluada.
- Validacion de esquemas en pipelines de CI: con decodificacion restringida y hasta dos reintentos, alcanza 96,36% de respuestas que pasan la comprobacion de esquema en JSONSchemaBench GitHub Easy, lo que permite integrarlo como paso de validacion con reintento automatico.
- Extraccion sobre esquemas no vistos: la mejora de +15,00 pp frente al base en esquemas generales no vistos sugiere uso en dominios nuevos sin reentrenamiento, siempre con validacion posterior.

## Benchmarks y rendimiento

Resultados de la muestra balanceada de 30 filas (S2), segun la model card:

| Metrica | Mistral Small Q4_K_S | Base + F16 LoRA | Standalone Q4_K_S |
|---|---:|---:|---:|
| Field exact F1 | 0,9259 | 0,9917 | 0,9917 |
| Validez de esquema | 1,0000 | 1,0000 | 1,0000 |
| Precision de evidencia | 1,0000 | 1,0000 | 1,0000 |
| Precision de nulos | 0,9070 | 1,0000 | 1,0000 |
| Recall de nulos | 0,9512 | 1,0000 | 1,0000 |
| F1 de nulos | 0,9286 | 1,0000 | 1,0000 |
| Error de calibracion esperado (menor es mejor) | 0,0390 | 0,0127 | 0,0099 |
| Throughput (tok/s) | 21,80 | 19,36 | 20,68 |

Field exact F1 por dominio (cinco ejemplos por dominio):

| Dominio | Mistral | Base + LoRA | Standalone | Delta standalone |
|---|---:|---:|---:|---:|
| Especificaciones de aplicacion | 1,0000 | 1,0000 | 1,0000 | 0,00 pp |
| Triaje de fallos | 1,0000 | 1,0000 | 1,0000 | 0,00 pp |
| Configuraciones candidatas de agentes | 1,0000 | 0,9500 | 0,9500 | -5,00 pp |
| Propuestas de hillclimb RL | 0,9333 | 1,0000 | 1,0000 | +6,67 pp |
| Tickets de bugs de SDK | 0,7722 | 1,0000 | 1,0000 | +22,78 pp |
| Esquemas generales no vistos | 0,8500 | 1,0000 | 1,0000 | +15,00 pp |

JSONSchemaBench GitHub Easy (577 casos, `laiaric-24b-Q4_K_S.gguf`):

| Configuracion | JSON valido | Respuestas que pasan el esquema |
|---|---:|---:|
| Chat sin restricciones de esquema | 492/577 (85,27%) | 121/577 (20,97%) |
| Chat con dos ejemplos y sin restricciones | 503/577 (87,18%) | 128/577 (22,18%) |
| Chat con restricciones de esquema | 566/577 (98,09%) | 544/577 (94,28%) |
| Chat con restricciones y hasta dos reintentos | 575/577 (99,65%) | 556/577 (96,36%) |

En la ejecucion sin restricciones, 371 respuestas eran JSON valido pero fallaban el esquema; de ellas, 348 usaban un envoltorio `fields` en el nivel superior, que el benchmark no espera. La recuperacion por reintento resolvio 12 de 33 fallos, con 60 peticiones de generacion adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: el perfil compacto del standalone alcanzo un pico de 13.691 MiB por encima de la linea base en dos GPU. El fichero Q4_K_S pesa 13,55 GB.
- GPU recomendadas: la model card indica que el standalone se evaluo en dos RTX 3060. Para una sola GPU, se necesita al menos 16 GB de VRAM para el Q4_K_S, aunque no se documenta una medicion en una unica tarjeta.
- Cabe en GPU de consumo: si, en configuracion de dos RTX 3060 segun la model card; en una sola GPU de 16 GB o mas es plausible pero no esta verificado en la informacion disponible.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), con soporte de decodificacion restringida por esquema. El adaptador PEFT permite despliegue en Transformers. No se documenta soporte de vLLM, TGI u Ollama.
- Latencia y throughput: 20,68 tok/s en el standalone Q4_K_S y 19,36 tok/s en la variante base + LoRA F16, medidos en el perfil de servicio descrito. La model card advierte que el throughput depende del perfil de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laiaric-24B (Q4_K_S) | 24B nominales (19.660.800 segun safetensors) | no disponible | Extraccion texto a JSON con evidencia | Apache 2.0 | GGUF y PEFT en Hugging Face |
| Mistral Small 24B (base) | 24B | no disponible | Generacion general | Apache 2.0 | Multiples formatos |
| Laiaric-open 4.3B | 4,3B | no disponible | Extraccion texto a JSON | no disponible | Q8_0 en Hugging Face |

Frente a Mistral Small 24B, el ajuste mejora el F1 exacto de campo en 6,57 pp y reduce el error de calibracion esperado de 0,0390 a 0,0099. Laiaric-open 4,3B es una alternativa de menor coste computacional: la model card reporta 0,9739 de F1 de campo y 45,97 tok/s en su informe de 60 filas, con muestra y configuracion de servicio distintas, por lo que no es una comparacion directa.

## Limitaciones y advertencias

- Los resultados de la muestra principal se basan en 30 filas de un conjunto de 300; son resultados de vista previa y no una evaluacion completa.
- El modelo tiende a envolver la salida en un objeto `fields` en el nivel superior cuando no se le restringe; esto provoca fallos de esquema en benchmarks que esperan el valor en la raiz (348 de 371 fallos en la ejecucion sin restricciones).
- Sin restricciones de decodificacion, la tasa de respuestas que pasan el esquema cae al 20,97%; el uso en produccion requiere decodificacion restringida o validacion y reintento.
- La model card advierte explicitamente de validar el esquema y la evidencia contra la fuente antes de usar la salida para desencadenar acciones.
- El rendimiento en configuraciones candidatas de agentes empeora 5,00 pp respecto al base en la muestra evaluada.
- No se documentan sesgos conocidos, cobertura de idiomas ni comportamiento fuera del dominio de extraccion.
- Existe una discrepancia entre el nombre comercial (24B) y el recuento de parametros en safetensors (19.660.800); no se aclara en la informacion disponible.
- No se documenta la longitud de contexto soportada, lo que impide planificar entradas largas con garantias.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/xeditai/laiaric-24b-GGUF
- Repositorio PEFT base: https://huggingface.co/xeditai/laiaric-24b
- Modelo Laiaric-open 4.3B: https://huggingface.co/xeditai/laiaric-open
- Benchmark base (Mistral): https://huggingface.co/xeditai/laiaric-24b-GGUF/blob/main/benchmark-mistral-baseline.json
- Benchmark LoRA: https://huggingface.co/xeditai/laiaric-24b-GGUF/blob/main/benchmark-lora.json
- Benchmark standalone: https://huggingface.co/xeditai/laiaric-24b-GGUF/blob/main/benchmark-standalone.json
- Dataset JSONSchemaBench (split GitHub Easy, revision fijada): https://huggingface.co/datasets/epfl-dlab/JSONSchemaBench/tree/83df923/Github_easy
