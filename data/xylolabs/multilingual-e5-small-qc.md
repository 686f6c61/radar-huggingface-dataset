# Xylolabs/multilingual-e5-small-QC

## Resumen

`Xylolabs/multilingual-e5-small-QC` es una version cuantizada y empaquetada para NPU de Qualcomm del conocido modelo de embeddings `intfloat/multilingual-e5-small`. El autor, Xylolabs, distribuye los binarios de contexto QNN (Qualcomm Neural Network) listos para ejecutarse sobre el Hexagon NPU de los SoC de Qualcomm, en lugar de pesos en formato generico. Se trata de un encoder transformer de 12 capas con dimension oculta de 384, orientado a extraccion de caracteristicas (generacion de representaciones vectoriales de texto) con pooling por media.

El problema que resuelve es la inferencia eficiente de embeddings multilingues en dispositivos con acelerador NPU de Qualcomm (por ejemplo, QCS6490 DragonWing con Hexagon HTP v68), donde ejecutar el modelo en CPU resulta poco eficiente. Al estar cuantizado en W8A16 y empaquetado como binarios QNN, permite obtener embeddings a baja latencia y con un consumo reducido, lo que lo hace relevante para aplicaciones de busqueda semantica, RAG o clasificacion en el borde (edge).

La longitud de contexto del encoder es de 256 tokens y el paquete ocupa aproximadamente 0,3 GB en el repositorio, con un binario del encoder de 40,9 MB. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (12 capas, hidden=384), pooling por media |
| Parametros totales | no disponible (modelo base e5-small, del orden de 118M segun el modelo original, no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN (Qualcomm Hexagon NPU), libreria onnxruntime-qnn |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 12 capas con dimension oculta de 384, derivado de `intfloat/multilingual-e5-small` (commit `614241f622f5`). La tarea es feature-extraction: produce embeddings de texto mediante pooling por media sobre la secuencia de salida. La ventana de entrada esta limitada a 256 tokens. La cuantizacion aplicada es W8A16, es decir, pesos en 8 bits y activaciones en 16 bits, lo que reduce el tamano del binario del encoder a 40,9 MB.

No se proporcionan en la informacion disponible detalles sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo tecnicas de alineacion como RLHF o DPO. Tampoco se detalla el proceso de calibracion de la cuantizacion. La innovacion principal de este paquete no es arquitectonica sino de despliegue: los binarios de contexto QNN permiten ejecutar el encoder sobre el Hexagon NPU en modo `burst`, con una paridad de 0,9911 de similitud coseno frente a FP32.

## Capacidades

- Generacion de embeddings de texto para busqueda semantica, similitud y recuperacion.
- Extraccion de caracteristicas (feature-extraction) con pooling por media.
- Soporte multilingue: ingles, coreano, chino, japones y cobertura multilingue general.
- Ejecucion acelerada en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es un encoder de embeddings, no un modelo generativo.
- No incluye vision, audio ni modo de razonamiento (thinking).

## Casos de uso

- Busqueda semantica en dispositivo: el encoder genera embeddings de consultas y documentos en el propio terminal con NPU, permitiendo recuperacion local sin enviar datos a la nube gracias a su baja latencia (39,5 ms por secuencia de 256 tokens).
- RAG en el borde: indexar y recuperar fragmentos de documentacion en dispositivos con SoC Qualcomm, usando los embeddings para la fase de recuperacion previa a un LLM.
- Clasificacion de texto y enrutamiento: usar los embeddings como entrada a clasificadores ligeros para detectar intenciones o categorias en aplicaciones moviles.
- Deduplicacion y agrupamiento de contenido: calcular similitud coseno entre textos para agrupar noticias, tickets o comentarios en coreano, chino, japones o ingles.
- Sistemas de recomendacion basados en contenido: representar items textuales y comparar con el perfil del usuario en el dispositivo.
- Filtrado de spam o moderacion local: embeddings de mensajes para clasificacion rapida sin salida de red, aprovechando la ejecucion en Hexagon NPU.
- Cache semantica para asistentes: detectar consultas repetidas o equivalentes comparando embeddings antes de invocar un modelo mayor.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`).

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (seq=256) | QCS6490 DragonWing | W8A16 | 40,9 MB | 39,5 ms (25,33 emb/s) | 0,9911 cos vs FP32 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, MTEB, etc.) para este paquete cuantizado.

## Requisitos de hardware

- VRAM/RAM estimada: el binario del encoder es de 40,9 MB en W8A16; el repositorio completo ocupa 0,3 GB.
- Hardware objetivo: NPU Qualcomm Hexagon (probado en QCS6490 DragonWing, HTP v68).
- No esta pensado para GPU consumer (RTX 4090, etc.) ni para A100/H100; el formato de pesos es especifico de QNN.
- Despliegue: onnxruntime con el proveedor `onnxruntime-qnn`, librerias `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers` y `huggingface-hub`.
- Latencia y throughput: 39,5 ms por secuencia de 256 tokens, 25,33 embeddings por segundo en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / acelerador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/multilingual-e5-small-QC | no disponible (base e5-small) | 256 tokens | QNN / Hexagon NPU | MIT | Hugging Face |
| intfloat/multilingual-e5-small | no disponible en la informacion | no disponible en la informacion | safetensors / generico | MIT | Hugging Face |
| Otros paquetes QNN de embeddings | no disponible | no disponible | QNN / Hexagon NPU | no disponible | no disponible |

La comparativa detallada con alternativas cuantizadas para NPU no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un encoder de embeddings, no un modelo generativo: no produce texto ni responde preguntas directamente.
- Ventana de contexto limitada a 256 tokens; textos mas largos deben truncarse o dividirse en fragmentos.
- La cuantizacion W8A16 introduce una perdida de paridad de 0,9911 de similitud coseno frente a FP32, aceptable para recuperacion pero no identica al modelo original.
- Dependencia fuerte del hardware Qualcomm Hexagon; no es portable a GPU o CPU sin reconversion.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- Sesgos y riesgos de alucinacion del modelo base no estan documentados en la informacion disponible; al ser un encoder, el riesgo de alucinacion se traslada a los sistemas que consumen sus embeddings.
- Licencia MIT heredada del modelo base; se recomienda revisar el archivo NOTICE del repositorio.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm Incorporated.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/multilingual-e5-small-QC
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small/tree/614241f622f53c4eeff9890bdc4f31cfecc418b3
- Repositorio del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en el repositorio de Hugging Face)
- Script de ejecucion: multilingual-e5-small-qc/run_e5_qc.py (incluido en el repositorio)
