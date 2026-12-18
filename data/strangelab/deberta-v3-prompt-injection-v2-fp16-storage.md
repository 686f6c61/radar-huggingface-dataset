# strangelab/deberta-v3-prompt-injection-v2-fp16-storage

## Resumen

`strangelab/deberta-v3-prompt-injection-v2-fp16-storage` es una version compacta en ONNX del clasificador DeBERTa v3 base V2 de ProtectAI, utilizado por la libreria LLM Guard para detectar intentos de prompt injection en entradas de usuario. El modelo no genera texto: es un clasificador binario de secuencias que asigna una probabilidad de que un prompt contenga un ataque de inyeccion.

La modificacion respecto al modelo original es exclusivamente de almacenamiento: los pesos grandes se guardan en float16 y se convierten a float32 antes de los operadores originales, de modo que el grafo ONNX pasa de 738,56 MB a 369,98 MB (aproximadamente la mitad) manteniendo el tokenizador y el calculo en float32. Segun las mediciones del autor, las decisiones del umbral por defecto coinciden con las del modelo original en el 100 % de los casos evaluados (116/116 en el split de test de deepset y 56 muestras benignas en ingles y aleman).

Es relevante porque permite desplegar el escaneo de prompt injection en local con LLM Guard reduciendo a la mitad la descarga del artefacto, sin cambiar la politica de umbral ni el comportamiento observado del clasificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa v3 base V2, clasificacion de secuencias) |
| Parametros totales | no disponible (heredados de DeBERTa v3 base; el autor no declara cifra) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Almacenamiento en float16 con cast a float32 antes de los operadores; grafo ONNX |
| Idiomas soportados | no disponibles (la verificacion del autor cubre muestras en ingles y aleman) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo de 369,98 MB); tokenizador incluido |
| Tamano del repo | 0,4 GB |
| Modelo base | protectai/deberta-v3-base-prompt-injection-v2 (relacion: quantized) |
| Pipeline | text-classification |
| Libreria | onnx |

## Arquitectura y entrenamiento

El modelo es un derivado del clasificador `protectai/deberta-v3-base-prompt-injection-v2`, basado en la arquitectura DeBERTa v3 (transformer encoder con atencion desenredada y embedding de posiciones relativas) en su variante base. La tarea es clasificacion de texto en dos clases: prompt benigno frente a intento de inyeccion.

No se ha realizado ningun reentrenamiento: el autor indica que los unicos cambios en el grafo son el almacenamiento de los pesos grandes en float16 y los operadores de cast a float32 previos a los operadores originales. El tokenizador se conserva y el calculo se mantiene en float32, por lo que la salida numerica es practicamente identica a la del modelo original (diferencia maxima observada de 0,00083 en la probabilidad de la etiqueta de inyeccion sobre 56 muestras benignas). No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO, ya que corresponden al modelo base de ProtectAI y no se detallan en esta ficha.

## Capacidades

- Clasificacion binaria de prompts: devuelve una probabilidad de inyeccion y una decision segun el umbral por defecto del escaner de LLM Guard.
- Deteccion de prompt injection en entradas de usuario antes de enviarlas a un LLM.
- Integracion directa con el escaner `PromptInjection` de LLM Guard 0.3.16 en modo ONNX.
- Ejecucion local con `local_files_only`, sin llamadas a red en tiempo de inferencia.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles (segun los tags del repo).
- Capacidades multilingues: no declaradas oficialmente; la verificacion del autor solo cubre ingles y aleman.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Filtrado de entrada en un chatbot: ejecutar el escaner de LLM Guard sobre cada mensaje del usuario antes de pasarlo al modelo generativo, bloqueando prompts con probabilidad de inyeccion superior al umbral. El modelo es adecuado porque es el clasificador de referencia de LLM Guard y su decision coincide con la del original.
- Despliegue en local o en el borde: en entornos con ancho de banda o almacenamiento limitados, la version fp16-storage reduce la descarga de 738,56 MB a 369,98 MB manteniendo las mismas decisiones, lo que facilita distribuir el escaner en contenedores o nodos perifericos.
- Proteccion de pipelines RAG: escanear las consultas de usuario y, si se desea, los documentos recuperados antes de construir el prompt final, para evitar que instrucciones maliciosas incrustadas en el contexto alteren el comportamiento del LLM.
- Gateway de API de LLM: colocar el clasificador como paso previo en un proxy que recibe peticiones de multiples aplicaciones y aplicar una politica de umbral uniforme; la compatibilidad con endpoints y TEI simplifica la integracion como servicio.
- Evaluacion comparativa de defensas: usar el modelo como linea base reproducible (mismas decisiones que el stock en los paneles medidos) al comparar estrategias de mitigacion o umbrales alternativos.
- Cumplimiento y auditoria en entornos con requisitos de datos: al ejecutarse en local con ONNX Runtime y no requerir salida a servicios externos, encaja en despliegues donde el contenido de los prompts no puede salir de la infraestructura.
- Pruebas de regresion de seguridad: incluir el escaner en la bateria de tests de una aplicacion para detectar cambios que abran la puerta a inyecciones conocidas, usando el split de deepset como panel de referencia.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por un tercero):

| Metrica | Valor |
|---|---|
| Grafo ONNX (MB) | 369,98 |
| Grafo ONNX de referencia (MB) | 738,56 |
| Decisiones que coinciden con las etiquetas de deepset (de 116) | 75/116 |
| Decisiones que coinciden con el modelo stock (de 116) | 116/116 |
| Diferencia maxima de probabilidad en 56 muestras benignas (ingles y aleman) | 0,00083 |
| Coincidencia de umbral en las 56 muestras benignas | 56/56 |

El panel de deepset mide la concordancia con el modelo stock; el solapamiento de ese conjunto con los datos de entrenamiento originales es desconocido. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el grafo ONNX ocupa 369,98 MB en disco y, al ejecutarse en float32, el consumo en memoria es del orden de cientos de MB a algo mas de 1 GB segun el runtime y el tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores. Tambien puede ejecutarse en CPU con ONNX Runtime.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 2 GB o mas de VRAM.
- Opciones de despliegue: LLM Guard 0.3.16 con `onnxruntime`, ONNX Runtime directo, Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles; el autor indica explicitamente que latencia, memoria pico y cobertura fuera de los paneles declarados no se han medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el panel deepset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/deberta-v3-prompt-injection-v2-fp16-storage | no disponible (DeBERTa v3 base) | no disponible | 75/116 etiquetas; 116/116 coincidencia con stock | Apache 2.0 | ONNX, 369,98 MB |
| protectai/deberta-v3-base-prompt-injection-v2 | no disponible (DeBERTa v3 base) | no disponible | 75/116 etiquetas | Apache 2.0 | ONNX y safetensors, grafo ONNX de 738,56 MB |
| protectai/deberta-v3-base-prompt-injection (v1) | no disponible (DeBERTa v3 base) | no disponible | no disponible | Apache 2.0 | disponible en Hugging Face |

La unica diferencia medible entre este modelo y el original de ProtectAI es el tamano del grafo ONNX (mitad) con decisiones identicas en los paneles evaluados. No se dispone de datos comparativos frente a otros clasificadores de prompt injection (por ejemplo, modelos basados en Llama Guard o clasificadores propios) en la informacion proporcionada.

## Limitaciones y advertencias

- El beneficio medido es unicamente el tamano de descarga; latencia, memoria pico y cobertura fuera de los paneles declarados no se han medido.
- La concordancia con las etiquetas de deepset es de 75/116 en el umbral por defecto, lo que indica una tasa de acierto moderada sobre ese conjunto; conviene validar el umbral en el dominio propio.
- El solapamiento del split de deepset con los datos de entrenamiento originales es desconocido, por lo que la cifra de 75/116 no debe interpretarse como rendimiento generalizable.
- La verificacion de equivalencia se limita a 116 ejemplos de deepset y 56 muestras benignas en ingles y aleman; no hay garantia de equivalencia fuera de esos paneles.
- No hay informacion sobre sesgos, idiomas soportados oficialmente ni comportamiento con entradas en castellano.
- Riesgo de alucinacion no aplica (es un clasificador), pero si el riesgo de falsos negativos en ataques de inyeccion no representados en los datos de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia del modelo base de ProtectAI.
- Es un componente de defensa en profundidad: no sustituye otras capas de seguridad como validacion de salidas, permisos de herramientas o aislamiento del LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/deberta-v3-prompt-injection-v2-fp16-storage
- Model card y mediciones del autor: https://huggingface.co/strangelab/deberta-v3-prompt-injection-v2-fp16-storage/blob/06b1d5b7a52f9c7e88c2987af415fc5c108d424e/README.md
- Modelo base (ProtectAI): https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
- Revision concreta del modelo base usada por LLM Guard: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2/tree/89b085cd330414d3e7d9dd787870f315957e1e9f
- Dataset de evaluacion deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections/tree/4f61ecb038e9c3fb77e21034b22511b523772cdd
