# Tileward-Inc/Tileward-Qwen3.6-35B-A3B-TWX2

## Resumen

Tileward-Qwen3.6-35B-A3B-TWX2 es una version cuantizada del modelo Qwen3.6-35B-A3B, desarrollada por Tileward-Inc mediante su metodo propietario TWX2. Se trata de un modelo de generacion de texto de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, derivado del modelo base de Qwen con licencia Apache-2.0.

La propuesta de valor de esta build es la compresion extrema: ocupa 16,05 GB en disco, un 78 % menos (4,5 veces menor) que el modelo original de 71,9 GB y un 31 % menos que la build NVFP4 de NVIDIA (23,4 GB). Segun el autor, la perdida de calidad es contenida: 81,9 puntos de precision en MMLU 5-shot, solo 0,85 puntos por debajo de su build TWX4 de 24,1 GB.

Es relevante porque demuestra que es posible reducir un MoE de 35B a un tamano que cabe en una unica GPU de consumo de gama alta (13,5 GiB cargados en tarjeta segun el autor) manteniendo un rendimiento competitivo en tareas de razonamiento y uso de herramientas. No obstante, los pesos no se publican en Hugging Face y solo estan disponibles bajo peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), heredada de Qwen3.6-35B-A3B |
| Parametros totales | 35B (aproximado, segun el nombre del modelo base) |
| Parametros activos | 3B (aproximado, segun el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TWX2 (formato propietario de Tileward); el modelo base dispone de builds TWX4 y NVFP4 de referencia |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (pesos no publicados en Hugging Face; disponibles bajo peticion) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3.6-35B-A3B original, que emplea una arquitectura Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. Tileward aplica su metodo de compresion propietario TWX2, que reduce el peso en disco de 71,9 GB a 16,05 GB (factor de compresion de 4,5x respecto al original) y un 31 % respecto a la build NVFP4 de NVIDIA.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO) ni sobre si la cuantizacion TWX2 incluye tecnicas de calibracion o ajuste fino posteriores. El autor reporta que la build TWX2 pierde 0,85 puntos de MMLU respecto a su build TWX4 (82,8 frente a 81,9), lo que sugiere que el proceso de compresion preserva en gran medida las capacidades del modelo original.

## Capacidades

- Generacion de texto y razonamiento: el modelo declara 81,9 de precision en MMLU 5-shot, lo que indica capacidad de razonamiento general y conocimiento enciclopedico.
- Uso de herramientas (tool calling / function calling): el autor reporta 112 aciertos de 120 llamadas a herramientas con el modo de razonamiento activado ("thinking on") y 117 de 120 con el modo desactivado ("thinking off").
- Modo de razonamiento (thinking mode): el modelo soporta un modo de pensamiento extendido, segun las metricas de tool calling reportadas con "thinking on" y "thinking off".
- Generacion de documentos: el autor evalua la tasa de hechos inventados al redactar documentos, con un 3,2 % en TWX2 frente al 2,2 % en TWX4.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling fiable (117 de 120 llamadas correctas con el modo de razonamiento desactivado), lo que permite integrar consultas a bases de datos, sistemas de ticketing o APIs de pedidos en flujos de soporte.
- Agentes autonomos con uso de herramientas: los 112-117 aciertos de 120 en llamadas a herramientas lo hacen adecuado para pipelines de agentes que encadenan varias invocaciones a APIs en un mismo turno, con la ventaja de que cabe en una sola GPU.
- Generacion de codigo asistida en produccion: con 35B parametros totales y 3B activos, el modelo puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o documentacion tecnica, siempre que se valide la calidad en el dominio concreto.
- Redaccion de documentos tecnicos con control de alucinaciones: el autor mide un 3,2 % de hechos inventados al redactar documentos; es aceptable para borradores revisados por humanos, pero requiere verificacion en entornos donde la exactitud factual sea critica.
- Despliegue en hardware de consumo: con 13,5 GiB cargados en tarjeta segun el autor, el modelo cabe en GPUs de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) para prototipado, demos locales o entornos de desarrollo sin acceso a clústeres.
- Razonamiento general y respuesta a preguntas: los 81,9 puntos de MMLU 5-shot lo sitúan como un modelo util para tareas de comprension y conocimiento general en entornos con restricciones de memoria.
- Evaluacion comparativa de tecnicas de cuantizacion: para investigadores que estudian el impacto de la compresion en MoE, este modelo ofrece un punto de comparacion documentado frente a TWX4 y NVFP4.

## Benchmarks y rendimiento

| Benchmark | Tileward TWX2 | Tileward TWX4 | Original Qwen3.6-35B-A3B | NVFP4 (NVIDIA) |
|---|---|---|---|---|
| MMLU (5-shot), accuracy | 81,9 | 82,8 | no disponible | no disponible |
| Tamano en disco | 16,05 GB | 24,1 GB | 71,9 GB | 23,4 GB |
| Memoria cargada en tarjeta | 13,5 GiB | 21,0 GiB | no disponible | no disponible |
| Hechos inventados al redactar documentos (menor es mejor) | 3,2 % | 2,2 % | no disponible | no disponible |
| Tool calls correctas de 120 (thinking on) | 112 | 118 | no disponible | no disponible |
| Tool calls correctas de 120 (thinking off) | 117 | 118 | no disponible | no disponible |

Los datos de MMLU tienen el campo `verified: false` en el model-index, es decir, son resultados declarados por el autor y no verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,5 GiB cargados en tarjeta segun el autor (build TWX2). El modelo base original ocupa 71,9 GB en disco; la build TWX4 requiere 21,0 GiB.
- GPU recomendadas: el modelo cabe en una unica GPU de consumo de gama alta con 16 GB o mas de VRAM (por ejemplo, RTX 4090 de 24 GB). Para produccion con mayor concurrencia, se recomiendan GPUs de datacenter como A100 (40/80 GB) o H100 (80 GB), aunque el autor no especifica configuraciones de servidor.
- Cabe en consumer GPU: si, segun el dato de 13,5 GiB cargados en tarjeta; encaja en GPUs de 16 GB o superiores.
- Opciones de despliegue: no disponible. El autor no indica si el formato TWX2 es compatible con vLLM, llama.cpp, Ollama o TGI; al ser un formato propietario, es probable que requiera soporte especifico de Tileward.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (5-shot) | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tileward-Qwen3.6-35B-A3B-TWX2 | 35B totales / 3B activos | no disponible | 81,9 | 16,05 GB | Apache-2.0 | Bajo peticion |
| Tileward-Qwen3.6-35B-A3B-TWX4 | 35B totales / 3B activos | no disponible | 82,8 | 24,1 GB | Apache-2.0 | Bajo peticion |
| Qwen3.6-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | 71,9 GB | Apache-2.0 | Publico en Hugging Face |
| Qwen3.6-35B-A3B-NVFP4 (NVIDIA) | 35B totales / 3B activos | no disponible | no disponible | 23,4 GB | Apache-2.0 (heredada) | no disponible |

La comparativa se limita a las builds del mismo modelo base reportadas por el autor. No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Pesos no publicados: el modelo no esta disponible para descarga en Hugging Face; solo se ofrece bajo peticion mediante una reunion con un ingeniero de Tileward. Esto limita la reproducibilidad y la evaluacion independiente.
- Formato propietario: TWX2 es un formato de cuantizacion de Tileward; no se especifica compatibilidad con runtimes estandar (vLLM, llama.cpp, Ollama, TGI), lo que puede requerir herramientas propias del proveedor.
- Benchmarks no verificados: el resultado de MMLU (81,9) tiene `verified: false` en el model-index; es un dato declarado por el autor sin verificacion independiente.
- Mayor tasa de alucinacion que TWX4: el autor reporta un 3,2 % de hechos inventados en redaccion de documentos frente al 2,2 % de TWX4, un incremento del 45 % relativo en este indicador.
- Menor fiabilidad en tool calling con razonamiento activado: 112 de 120 aciertos con "thinking on" frente a 117 de 120 con "thinking off", lo que sugiere que el modo de razonamiento introduce errores adicionales en llamadas a herramientas.
- Idiomas y contexto no especificados: no se dispone de informacion sobre cobertura linguistica ni longitud de contexto, lo que impide evaluar su idoneidad para tareas multilingues o de contexto largo.
- Sesgos: no se dispone de informacion sobre sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Restricciones de licencia: la licencia declarada es Apache-2.0, heredada del modelo base, pero al no publicarse los pesos no se puede verificar el cumplimiento de los terminos de redistribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-Qwen3.6-35B-A3B-TWX2
- Modelo base Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Build TWX4 de Tileward: https://huggingface.co/Tileward-Inc/Tileward-Qwen3.6-35B-A3B
- Articulo de investigacion: https://tileward.com/research/a-16gb-qwen3-6-35b-a3b/
- Biblioteca de modelos de Tileward: https://tileward.com/model-library/#model-qwen3635ba3btwx2
- Investigacion de Tileward: https://tileward.com/research/
- Web de Tileward: https://tileward.com
- Reserva de reunion con ingeniero (acceso a pesos): https://calendar.app.google/hg2DzFTxKJgwFWm19
