# Xylolabs/Qwen3-4B-Thinking-2507-GGUF

## Resumen

Qwen3-4B-Thinking-2507-GGUF es un paquete de cuantizaciones GGUF del modelo Qwen/Qwen3-4B-Thinking-2507, publicado por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de 4.022.468.096 parametros (aproximadamente 4.000 millones) desarrollado por Qwen (Alibaba), orientado a generacion de texto con modo de razonamiento extendido ("thinking"), y la contribucion de Xylolabs es un conjunto de ficheros GGUF calibrados con matriz de importancia (imatrix) que cubren desde IQ1_S (1,06 GB) hasta Q8_0 (4,28 GB).

El problema que resuelve este repositorio es el de llevar un modelo de 4.000 millones de parametros a hardware de consumo: las cuantizaciones de 2 a 4 bits permiten ejecutar el modelo en GPU de 8-12 GB o incluso en CPU, manteniendo una fidelidad medible frente a la referencia BF16. La model card documenta, para cada cuantizacion, la divergencia KL media y la tasa de coincidencia top-1 medida sobre WikiText-2 y texto prose de validacion, lo que permite elegir el nivel de compresion con criterio cuantitativo en lugar de a ciegas.

Es relevante ahora porque el repositorio acumula 26.598 descargas y 1 like, con actualizacion en diciembre de 2026, y ofrece un flujo de arranque minimo (`llama-cli -hf`) compatible con endpoints y con agentes de codigo, ademas de una licencia Apache 2.0 que facilita el uso comercial. La model card no documenta la arquitectura o el entrenamiento del modelo base; los apartados correspondientes se basan en los metadatos del Hub y en lo que el autor documenta explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se documenta detalle en la model card; modelo base Qwen/Qwen3-4B-Thinking-2507) |
| Parametros totales | 4.022.468.096 (aproximadamente 4.000 millones) |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | No indicada en la model card; el autor afirma que Q8_0 cabe en una GPU de 12 GB con 32K de contexto |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado de cero, sino cuantizaciones del checkpoint Qwen/Qwen3-4B-Thinking-2507 en la revision `768f209d`. La model card no describe la arquitectura interna del modelo base ni el dataset, el numero de tokens o el proceso de alineacion (RLHF/DPO), por lo que esos datos deben consultarse en la ficha original de Qwen y no estan disponibles en esta informacion.

La innovacion tecnica del repositorio es el proceso de cuantizacion en si: las conversiones se han calibrado con una matriz de importancia (archivo `Qwen3-4B-Thinking-2507-imat.imatrix`) y el autor publica metricas de fidelidad frente a la referencia GGUF BF16, con divergencia KL media y coincidencia top-1 sobre WikiText-2 y texto prose reservado. Estas metricas permiten cuantificar la perdida de calidad por bit y comparar formatos a igual tamano: por ejemplo, IQ3_XXS (1,67 GB) y Q2_K (1,67 GB) ocupan lo mismo, pero el primero obtiene 0,2154 frente a 0,3092 de KL en WikiText-2 y 80,41% frente a 76,69% de coincidencia top-1, lo que justifica la recomendacion de la card de preferir IQ3_XXS a Q2_K.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Modo de razonamiento extendido: el modelo base pertenece a la familia "Thinking", que emite etiquetas think durante la inferencia; la model card no detalla el funcionamiento.
- Razonamiento multi-paso derivado del modo thinking del modelo base, sin cuantificacion publicada de su rendimiento en tareas de agente.
- Compatibilidad con las herramientas y formato de llama.cpp: `llama-cli`, `llama-server` y delegacion directa desde el Hub con `llama-cli -hf`.
- Uso desde agentes de codigo mediante prompt de arranque y guia "Slowstart for humans".
- Compatibilidad con endpoints (`endpoints_compatible` segun los tags del repositorio).
- Capacidades de codigo, matematicas o funcion calling especificas: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento local en portatil: ejecutar IQ3_XXS (1,67 GB) o Q4_K_M (2,50 GB) con llama.cpp en una maquina sin GPU, aprovechando la calibracion imatrix para conservar la estructura del modelo base en poco espacio.
- Prototipado rapido de un asistente conversacional: `llama-cli -hf Xylolabs/Qwen3-4B-Thinking-2507-GGUF:Q4_K_M` arranca el modelo en una sola orden, sin descargar pesos BF16 de 8 GB, lo que reduce el tiempo de puesta en marcha.
- Integracion en un pipeline de codigo para agentes: la card incluye un prompt de arranque para agentes de programacion, lo que permite que el propio agente descargue el GGUF y lo sirva con llama.cpp como backend de pruebas.
- Servicio local con ventana de 32K: segun el autor, Q8_0 (4,28 GB) cabe en una GPU de 12 GB con 32K de contexto, lo que permite conversaciones largas sin depender de un proveedor externo.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 de la card permiten seleccionar el nivel de cuantizacion en funcion del presupuesto de memoria y de la calidad tolerada, sin entrenar ni evaluar de nuevo.
- Despliegue en una GPU de 8 GB: Q4_K_M (2,50 GB) o Q5_K_M (2,89 GB) dejan margen para cache KV y un contexto razonable en tarjetas de gama media.
- Pruebas de reproducibilidad: el repo incluye la matriz de importancia y las curvas de precision, util para auditar el efecto de cada cuantizacion en un entorno de investigacion.
- Ejecucion desde CPU en un servidor sin acelerador: las variantes de 1 a 2 GB permiten servir el modelo con llama.cpp en servidores modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica tabla publicada mide fidelidad de la cuantizacion frente a la referencia GGUF BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,06 GB | 3,025038 | 29,41% | 3,620272 | 19,70% |
| IQ1_M | 1,13 GB | 1,808929 | 45,38% | 2,151873 | 37,33% |
| IQ2_XXS | 1,25 GB | 1,013193 | 58,86% | 1,240838 | 53,58% |
| IQ2_XS | 1,35 GB | 0,604004 | 67,97% | 0,717815 | 64,81% |
| IQ2_S | 1,42 GB | 0,495976 | 70,41% | 0,586079 | 68,02% |
| IQ2_M | 1,51 GB | 0,379102 | 74,21% | 0,429158 | 73,43% |
| Q2_K | 1,67 GB | 0,309184 | 76,69% | 0,376487 | 74,98% |
| IQ3_XXS | 1,67 GB | 0,215395 | 80,41% | 0,241915 | 79,84% |
| IQ3_S | 1,90 GB | 0,108463 | 85,86% | 0,118483 | 85,27% |
| IQ3_M | 1,96 GB | 0,105451 | 86,15% | 0,111910 | 85,51% |
| Q3_K_M | 2,08 GB | 0,098871 | 86,38% | 0,111466 | 86,72% |
| IQ4_XS | 2,27 GB | 0,034857 | 91,54% | 0,036137 | 91,71% |
| IQ4_NL | 2,38 GB | 0,034554 | 91,66% | 0,035632 | 91,82% |
| Q4_K_S | 2,38 GB | 0,034398 | 91,89% | 0,035464 | 91,90% |
| Q4_K_M | 2,50 GB | 0,029217 | 92,47% | 0,031708 | 92,19% |
| Q5_K_M | 2,89 GB | 0,010457 | 95,20% | 0,012350 | 95,46% |
| Q6_K | 3,31 GB | 0,004391 | 96,83% | 0,005375 | 96,82% |
| Q8_0 | 4,28 GB | 0,001171 | 98,28% | 0,001327 | 98,22% |

## Requisitos de hardware

- VRAM estimada: segun el tamano de cada cuantizacion, desde aproximadamente 1 GB (IQ1_S, 1,06 GB de pesos) hasta aproximadamente 4,3 GB (Q8_0, 4,28 GB), mas la cache KV correspondiente al contexto elegido.
- Q8_0: el autor indica que cabe en una GPU de 12 GB con 32K de contexto.
- GPU de 8 GB: Q4_K_M (2,50 GB) o Q5_K_M (2,89 GB) son opciones razonables con margen para cache KV; las variantes de 1 a 2 GB (IQ2, IQ3, Q2_K) caben con holgura.
- GPU de 4 GB: viable con IQ1_M, IQ2_XXS o IQ2_XS, a costa de una fidelidad claramente inferior (top-1 del 37% al 65% en held-out).
- GPU recommendadas: no las especifica el autor; por tamano, encajan tarjetas consumer de 8-12 GB (gama RTX 30/40) y cualquier A100, H100 o L4 para las variantes mayores.
- CPU: las variantes IQ1_S a IQ3_XXS son aptas para ejecucion en CPU con llama.cpp por su tamano de 1 a 1,7 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) es el destino documentado; la compatibility con endpoints se indica en los tags. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-GGUF (Xylolabs) | 4.022.468.096 | No indicado (el autor menciona 32K en GPU de 12 GB con Q8_0) | Metricas de cuantizacion KL/top-1 frente a BF16 | Apache-2.0 | GGUF en llama.cpp |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4.022.468.096 | No disponible en esta informacion | No disponible en esta informacion | Apache-2.0 | Pesos originales en el Hub |
| Otras cuantizaciones GGUF del mismo modelo base | 4.022.468.096 | No disponibles | No disponibles | Apache-2.0 | GGUF en llama.cpp |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la informacion proporcionada; la comparativa se limita al modelo base y a otras cuantizaciones del mismo checkpoint, cuya calidad relativa no se puede evaluar sin sus propias metricas KL y top-1.

## Limitaciones y advertencias

- Las cuantizaciones de menos de 2 bits degradan gravemente la fidelidad: IQ1_S alcanza solo el 19,70% de coincidencia top-1 en held-out y IQ1_M el 37,33%, por lo que no son adecuadas para tareas que dependan de razonamiento fiable.
- El modo thinking puede generar respuestas mas largas y tardar mas; la card no documenta el control del presupuesto de razonamiento.
- La divergencia KL y la coincidencia top-1 miden fidelidad frente al BF16, no calidad de la tarea; no sustituyen a una evaluacion funcional de codigo, matematicas o agentes.
- No hay informacion sobre sesgos del modelo base en el repositorio; deben consultarse las advertencias de la ficha original de Qwen.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de 4.000 millones de parametros y no mitigado por la cuantizacion; la card no aporta datos.
- Idiomas soportados: no disponibles en esta informacion, por lo que no se puede garantizar cobertura de castellano u otros idiomas.
- Contexto: la model card no declara la longitud maxima de contexto del modelo base; el dato de 32K aparece solo como ejemplo de encaje de Q8_0 en 12 GB y no como especificacion oficial.
- Licencia Apache-2.0 aplicada al repositorio de cuantizaciones; el autor indica que el modelo base es Apache-2.0, pero conviene verificar la licencia del checkpoint Qwen original antes de producir.
- El repositorio pesa 37,0 GB en total (suma de todas las cuantizaciones); descargar la biblioteca completa consume mucho mas espacio que un solo fichero.
- No se publican latency ni throughput, por lo que no hay garantia de rendimiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Guia de ejecucion (model zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de importancia: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-GGUF/blob/main/Qwen3-4B-Thinking-2507-imat.imatrix
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-GGUF/blob/main/BENCHMARKS.md
