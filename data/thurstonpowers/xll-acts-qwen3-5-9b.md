# thurstonpowers/xll-acts-qwen3.5-9b

## Resumen

XLL Acts Qwen3.5-9B es un ajuste fino completo (full fine-tune) del modelo Qwen/Qwen3.5-9B, publicado por el usuario thurstonpowers, especializado en la extraccion de la jerarquia estructural de leyes federales y estatales de Estados Unidos. El modelo no genera texto legal nuevo: dado un texto fuente indexado sin perdidas, devuelve spans anidados (arbol de estructura) sobre el transcript original, y el renderer copia el texto legal directamente del origen. La tarea concreta es predecir la estructura jerarquica completa de un Act (titulos, secciones, subsecciones, parrafos numerados) a partir del texto.

El checkpoint corresponde a la release "standard-tree" con contrato `xll-indexed-structure-v1`, que sustituye al contrato anterior de chat sobre el Act completo. El modelo tiene 9.409.813.744 parametros, se distribuye en formato safetensors con licencia Apache 2.0, y esta entrenado sobre el dataset `thurstonpowers/xll-acts-structure-indexed`. Su relevancia actual radica en que aborda un problema de extraccion estructurada de documentos legales largos con un enfoque verificable: los resultados se evaluan contra arboles de referencia derivados del editor y se conservan todas las trazas de evaluacion.

El modelo esta orientado a un nicho muy concreto (procesamiento de legislacion estadounidense) y su rendimiento medido es util pero no completo: 36/100 de coincidencia exacta de arbol en casos federales retenidos, con F1 de nodos del 88,21% y F1 de aristas del 84,98%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en evaluacion (limite total, incluyendo hasta 8.192 tokens generados) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-9B (revision c202236235762e1c871ad0ccb60c8ee5ba337b9a) |
| Tipo de ajuste | full fine-tune |
| Pipeline | text-generation |
| Tamano del repositorio | 112.9 GB |
| Dataset de entrenamiento | thurstonpowers/xll-acts-structure-indexed |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de aproximadamente 9.400 millones de parametros, y se somete a un ajuste fino completo (no LoRA ni adaptadores) sobre el dataset `thurstonpowers/xll-acts-structure-indexed`. La tarea de entrenamiento es la prediccion de estructura indexada: el modelo recibe texto fuente con indices sin perdidas y debe emitir spans anidados que representan la jerarquia del Act, de modo que el renderer posterior reconstruye el documento copiando el texto del origen en lugar de regenerarlo. Esta separacion entre prediccion de estructura y copia literal del texto reduce el riesgo de alteracion del contenido legal.

El conjunto de entrenamiento cubre diez estados de EE. UU. y leyes federales; Connecticut esta ausente de los diez estados de entrenamiento, lo que permite usarlo como jurisdiccion no vista en la evaluacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion se realizo con decodificacion greedy en BF16, SDPA, left padding, batches de hasta 16, un presupuesto de prompt de 65.536 tokens con padding, un guardia de repeticion, un deadline de 1.200 segundos por batch y un contexto total de 32.768 tokens con un maximo de 8.192 tokens generados.

## Capacidades

- Prediccion de la jerarquia estructural completa de un Act federal o estatal de EE. UU. a partir de texto fuente indexado.
- Generacion de spans anidados con offsets sobre el transcript original, verificables mediante readback XML.
- Salida en JSON con arbol de estructura (nodos y aristas padre-hijo) y rutas numeradas de ancestros.
- Procesamiento de documentos largos: entradas de hasta 32.768 tokens en la evaluacion publicada.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Capacidad de vision heredada del modelo base (tag image-text-to-text), aunque no se documenta su uso en esta tarea.
- No se documenta soporte de tool calling, function calling, modo de razonamiento ni capacidades de audio.

## Casos de uso

- Extraccion de estructura de leyes federales para bases de datos juridicas: el modelo devuelve un arbol de secciones y subsecciones con offsets sobre el texto original, lo que permite indexar legislacion en un motor de busqueda o en un sistema de citas sin reescribir el texto legal.
- Normalizacion de legislacion estatal heterogenea: al predecir spans anidados sobre el transcript, se pueden unificar documentos de distintos estados en un esquema comun de titulos, secciones y parrafos, facilitando comparativas entre jurisdicciones.
- Alimentacion de pipelines de analisis legal automatizado: la salida JSON con rutas numeradas de ancestros (por ejemplo, "Title 42 > Section 1983") se puede consumir directamente por sistemas de recuperacion aumentada o por herramientas de compliance.
- Verificacion de integridad documental: como el renderer copia el texto del origen en lugar de regenerarlo, el modelo sirve para comprobar que la estructura extraida cubre exactamente el documento fuente, con validacion de contencion, orden y readback XML.
- Procesamiento de Public Laws y Actas legislativas en lote: con un contexto de 32.768 tokens y evaluacion en batches de hasta 16, es viable procesar colecciones de leyes de forma masiva para construir corpus estructurados.
- Investigacion academica sobre estructura documental: el dataset, los pares de test y el benchmark estan publicados, lo que permite reproducir la evaluacion y comparar variantes de extraccion de estructura legal.
- Generacion de resumenes estructurales para revision humana: el arbol de nodos y aristas permite a un revisor navegar rapidamente por la jerarquia de un Act sin leer el texto completo.

## Benchmarks y rendimiento

Evaluacion sobre 200 prompts de Act completo (100 leyes federales retenidas con arboles de referencia derivados del editor y 100 Actas de Connecticut de 2025 sin arboles de referencia cualificados). Todos los casos registrados permanecen en el denominador de 200.

| Cohorte | Casos | Resultados | Exacto | Block match | Rutas numeradas | Node F1 | Edge F1 |
|---|---:|---|---:|---:|---:|---:|---:|
| Federal retenido, con arboles de referencia | 100 | 94 validos, 2 invalidos, 2 context hold, 1 cap, 1 repeticion | 36/100 | 36/100 | 59/93 | 88,2% | 85,0% |
| Connecticut retenido, sin arboles de referencia | 100 | 84 span-valid / XML hold, 10 invalidos, 5 context hold, 1 cap | n/a | n/a | n/a | n/a | n/a |
| Todos los casos registrados | 200 | 94 validos, 84 span-valid / XML hold, 12 invalidos, 7 context hold, 2 cap, 1 repeticion | 36/100 | 36/100 | 59/93 | 88,2% | 85,0% |

Notas de la evaluacion:

- Exact, block match, rutas numeradas, Node F1 y Edge F1 se calculan solo sobre los 100 casos federales con arboles de referencia.
- Los 84 casos de Connecticut marcados `span_valid_xml_hold` pasaron solo validacion de spans sobre un sustituto XML-safe de igual longitud, porque todas las fuentes de Connecticut contienen caracteres form-feed rechazados por XML; no cuentan como XML valido ni como verificacion semantica.
- Los 16 casos restantes de Connecticut son 10 invalidos, 5 context holds (entrada igual o superior al limite de 32.768 tokens) y un limite de finalizacion.
- En federal, 94/100 salidas pasaron validacion de vocabulario, raiz, contencion/orden y readback XML. Los dos invalidos fallaron el parseo JSON; dos entradas excedieron el contexto, una alcanzo el limite de 8.192 tokens de generacion y una activo el guardia de repeticion.
- En Connecticut, 81/99 fuentes evaluables coincidieron en todas las posiciones de encabezados de seccion y 58/99 en las posiciones del lector existente; son comprobaciones de formato/geometria, no puntuaciones contra arbol de referencia.
- Todos los grupos de fuentes y hashes normalizados de las 200 familias estan disjuntos del entrenamiento.
- No hay comparacion pareada de exactitud con las releases anteriores (`acts-20261118`, `acts-8000-20261202`) porque los contratos de entrada y salida difieren.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19 GB solo para pesos (9.409.813.744 parametros), mas overhead de activaciones y KV cache para contexto de hasta 32.768 tokens; no se publica una cifra oficial.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo en BF16 requiere GPUs de al menos 24 GB (por ejemplo, RTX 4090) o profesionales tipo A100/H100 para mayor margen de contexto y batch.
- Cabe en GPU de consumo en cuantizacion reducida (por ejemplo, 4-8 bits), aunque no se documentan formatos de cuantizacion soportados.
- Opciones de despliegue: la model card indica transformers como libreria; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluacion uso greedy BF16, SDPA, batches de hasta 16 y un deadline de 1.200 segundos por batch.
- Tamano del repositorio: 112.9 GB, lo que sugiere la presencia de multiples ficheros de pesos o artefactos adicionales.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La tarea (extraccion de estructura legal indexada) es de nicho y la model card no incluye comparaciones con alternativas. Como referencia de categoria, el modelo base Qwen/Qwen3.5-9B comparte arquitectura y tamano, pero no se publican resultados comparativos en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| thurstonpowers/xll-acts-qwen3.5-9b | 9.409.813.744 | 32.768 tokens (evaluacion) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (modelo base) | ~9.400 millones | no disponible | no disponible | Hugging Face |
| Alternativas de extraccion de estructura legal | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Coincidencia exacta de arbol limitada: 36/100 en casos federales retenidos. Entre los 58 desajustes federales parseables, todos usaron la misma secuencia de etiquetas de nivel superior que la referencia, 22 tenian el mismo multiconjunto de etiquetas de nodo y 15 tenian forma de arbol identica con diferencias solo en offsets.
- Problemas de completitud de salida: 2 salidas JSON malformadas, 2 context holds por entradas iguales o superiores a 32.768 tokens, 1 fallo por limite de finalizacion y 1 parada por guardia de repeticion en el conjunto federal.
- Limite de contexto: las entradas de 32.768 tokens o mas se registran como context hold sin generacion; no hay truncado ni reparacion de salidas.
- Connecticut sin arboles de referencia cualificados: la evaluacion en esa jurisdiccion solo cubre validez estructural y geometria de fuente, no correccion semantica.
- Problema de readback XML: todas las fuentes de Connecticut contienen form-feed, por lo que 84 salidas solo se aceptaron como `span_valid_xml_hold` sobre un sustituto XML-safe, no como XML valido.
- El modelo no esta cualificado para source-only splitter, ensamblado multi-documento ni verificacion de correccion semantica.
- Idioma: solo ingles; no se documenta soporte multilingue.
- Sesgos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: mitigado parcialmente porque el renderer copia el texto del origen, pero la estructura predicha (spans y jerarquia) puede ser incorrecta.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, segun los terminos estandar de la licencia.
- Cambio incompatible: el contrato `xll-indexed-structure-v1` sustituye al contrato anterior de chat sobre el Act completo; las releases antiguas permanecen fijadas pero sus entradas y salidas difieren.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thurstonpowers/xll-acts-qwen3.5-9b
- Dataset de entrenamiento y benchmark: https://huggingface.co/datasets/thurstonpowers/xll-acts-structure-indexed/tree/acts-standard-tree-20261222
- Benchmark completo (200 casos): https://huggingface.co/datasets/thurstonpowers/xll-acts-structure-indexed/resolve/acts-standard-tree-20261222/benchmark200.jsonl
- Puntuaciones por caso: https://huggingface.co/datasets/thurstonpowers/xll-acts-structure-indexed/blob/acts-standard-tree-20261222/scores.json
- Release anterior acts-20261118: https://huggingface.co/thurstonpowers/xll-acts-qwen3.5-9b/tree/acts-20261118
- Release anterior acts-8000-20261202: https://huggingface.co/thurstonpowers/xll-acts-qwen3.5-9b/tree/acts-8000-20261202
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
