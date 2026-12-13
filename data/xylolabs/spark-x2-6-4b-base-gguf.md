# Xylolabs/Spark-X2.6-4B-Base-GGUF

## Resumen

Spark-X2.6-4B-Base-GGUF es la distribucion en formato GGUF del modelo base Spark-X2.6-4B-Base, publicado por Xylolabs (repositorio XHToken) para su uso con llama.cpp. El modelo original cuenta con 4.112.079.360 parametros (aproximadamente 4,1 mil millones) y esta liberado bajo licencia Apache 2.0. Esta publicacion no es un modelo nuevo, sino una escalera de cuantizaciones calibradas con imatrix que va desde Q2_K hasta Q8_0, ademas de variantes propias de Xylolabs con cuantizaciones IQ de muy baja precision.

El interes practico de esta ficha reside en que permite ejecutar un modelo de 4B en hardware de consumo con perdidas de calidad medibles y documentadas: el autor publica la divergencia KL y el acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que facilita elegir el nivel de cuantizacion en funcion de la memoria disponible. La model card tambien incluye una tabla de hardware que situa Q8_0 con 32K de contexto en GPUs desde 24 GB.

La informacion disponible sobre el modelo base es escasa: no se detallan la arquitectura interna, la composicion del dataset de entrenamiento, la longitud de contexto nativa del modelo original ni los idiomas soportados. Todo lo que sigue se limita a lo que la model card y los metadatos de Hugging Face permiten afirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, sin detalle en la model card) |
| Parametros totales | 4.112.079.360 (aprox. 4,1B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card (contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; variantes Xylolabs: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base se distribuye en safetensors |
| Calibracion | imatrix |
| Referencia de evaluacion | GGUF BF16 sobre WikiText-2 y prosa reservada |
| Tamano del repo | 39,0 GB |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Spark-X2.6-4B-Base (XHToken) mas alla de su naturaleza de modelo de generacion de texto con 4,1 mil millones de parametros. La model card de esta publicacion GGUF no describe el tipo de transformer, la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica documentada en esta publicacion es el proceso de cuantizacion: las cuantizaciones estan calibradas con imatrix (importance matrix), una tecnica que estima la importancia de cada peso a partir de activaciones sobre datos de calibracion para minimizar la degradacion. El autor publica ademas una evaluacion de fidelidad frente a la referencia BF16 en terminos de divergencia KL media y acuerdo top-1, lo que permite cuantificar la perdida de calidad de cada nivel. Las variantes IQ de Xylolabs (por debajo de 4,5 bits por peso) estan marcadas como "pending" en la model card, es decir, su evaluacion aun no estaba publicada en el momento de la ultima actualizacion.

## Capacidades

- Generacion de texto autoregresiva, al tratarse de un modelo base (no ajustado para instrucciones ni chat).
- Conversacional: la etiqueta "conversational" aparece en los metadatos del repositorio, aunque al ser un modelo base no incorpora plantilla de chat especifica documentada.
- Compatible con endpoints: la etiqueta "endpoints_compatible" indica que puede servirse a traves de infraestructura de inferencia estandar.
- Ejecucion en llama.cpp: soporta CLI, servidor y bindings de llama.cpp en CPU y GPU.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se documentan idiomas soportados.

## Casos de uso

- Prototipado local de generacion de texto: con Q4_K_M (2,60 GB) el modelo cabe en GPUs de consumo de 8 GB o menos, lo que permite iterar en un portatil sin depender de servicios externos.
- Fine-tuning sobre modelo base: al ser un modelo base con licencia Apache 2.0, sirve como punto de partida para ajuste supervisado en dominios concretos (legal, sanitario, tecnico) antes de cuantizar de nuevo.
- Evaluacion de cuantizaciones: la tabla de divergencia KL y acuerdo top-1 permite usar este repositorio como caso de estudio para medir el impacto de Q4_K_M frente a Q8_0 en una tarea concreta antes de desplegar.
- Despliegue en entornos con memoria limitada: las variantes IQ1_S (1,220 GB) e IQ2_S (1,551 GB) permiten ejecutar el modelo en dispositivos con menos de 2 GB de VRAM o en CPU, aceptando la perdida de calidad documentada.
- Generacion de texto por lotes en servidor: con Q8_0 (4,38 GB) y 32K de contexto segun la tabla de hardware, se puede servir en una RTX 4090 o H100 mediante llama.cpp server para tareas de resumen o extraccion sobre documentos largos.
- Base para pipelines de datos sinteticos: un modelo de 4B con licencia permisiva y cuantizaciones ligeras es adecuado para generar grandes volumenes de texto de forma economica en pipelines offline.
- Experimentacion educativa: el escalon completo de cuantizaciones con metricas de fidelidad publicadas lo convierte en un recurso didactico para explicar el compromiso entre tamano, velocidad y calidad en modelos cuantizados.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Lo que si publica es una evaluacion de fidelidad de las cuantizaciones frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL prosa reservada | Top-1 prosa reservada |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,79 GB | 0,342462 | 73,60% | 0,327963 | 72,89% |
| Q3_K_M | 2,17 GB | 0,086883 | 86,20% | 0,073539 | 86,87% |
| IQ4_XS | 2,38 GB | 0,039405 | 90,56% | 0,031179 | 91,35% |
| Q4_K_S | 2,43 GB | 0,037025 | 90,67% | 0,031269 | 91,32% |
| Q4_K_M | 2,60 GB | 0,032443 | 91,21% | 0,026768 | 92,02% |
| Q5_K_M | 2,98 GB | 0,010625 | 94,84% | 0,007802 | 95,36% |
| Q6_K | 3,38 GB | 0,005166 | 96,63% | 0,002594 | 97,25% |
| Q8_0 | 4,38 GB | 0,001883 | 98,44% | 0,000674 | 98,93% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,2 GB (IQ1_S) y 4,4 GB (Q8_0) solo para los pesos; hay que sumar la cache KV, que con 32K de contexto incrementa el uso de memoria de forma notable.
- GPU recomendadas segun la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB) y Mac Studio M5 Max (128 GB), todas con Q8_0 y 32K de contexto.
- Cabe en GPU de consumo: si; Q4_K_M (2,60 GB) y Q5_K_M (2,98 GB) son adecuadas para GPUs de 8-12 GB, y las variantes IQ1/IQ2 permiten incluso ejecucion en CPU o GPUs de 4 GB.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama y cualquier runtime compatible con GGUF; la etiqueta endpoints_compatible sugiere compatibilidad con infraestructura de endpoints estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base Spark-X2.6-4B-Base ni de la identidad de sus competidores directos en la informacion proporcionada, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoria. A modo de referencia estructural, un modelo denso de 4B en Q4_K_M ocupa en torno a 2,5 GB, un orden de magnitud similar al de otros modelos de 3-4B cuantizados a 4 bits, pero sin datos de benchmarks publicados no se puede afirmar nada sobre su calidad relativa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Spark-X2.6-4B-Base-GGUF | 4,1B | 32K (segun model card) | Apache 2.0 | GGUF |
| Alternativas de 3-4B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base: no esta ajustado para seguir instrucciones ni para conversacion, por lo que su uso directo en productos de chat requiere fine-tuning o prompting cuidadoso.
- La model card no documenta sesgos, composicion del dataset ni filtros de seguridad; se desconoce el riesgo de contenido toxico o sesgado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas de factualidad.
- No se documentan los idiomas soportados, por lo que el rendimiento en castellano es desconocido.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, IQ4_NL) estan marcadas como "pending" y no tienen evaluacion de fidelidad publicada; su calidad es incierta.
- La perdida de calidad en Q2_K es notable (73,60% de acuerdo top-1 en WikiText-2), por lo que no se recomienda para produccion.
- Aunque la licencia es Apache 2.0, el modelo base subyacente (XHToken/Spark-X2.6-4B-Base) deberia verificarse por separado para confirmar que sus terminos coinciden.
- El contexto de 32K aparece en la tabla de hardware, pero no se confirma como contexto nativo del modelo base; conviene validarlo antes de disenar aplicaciones con documentos largos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Repositorio de la herramienta de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
