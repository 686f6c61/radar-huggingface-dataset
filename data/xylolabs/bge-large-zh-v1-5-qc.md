# Xylolabs/bge-large-zh-v1.5-QC

## Resumen

Xylolabs/bge-large-zh-v1.5-QC es una distribucion cuantizada del encoder de embeddings BAAI/bge-large-zh-v1.5, empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El autor es Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y la publicacion se centra en llevar un modelo de recuperacion de texto en chino a hardware de borde con aceleracion NPU.

El modelo mantiene la arquitectura del original: un encoder transformer denso de 24 capas con dimension oculta de 1024, pooling por token CLS y una longitud de secuencia de 256 tokens. La cuantizacion aplicada es W8A16 (pesos en 8 bits, activaciones en 16 bits), lo que reduce el binario del encoder a 372,8 MB. El repositorio completo ocupa 0,4 GB.

Su relevancia actual es practica: permite ejecutar busqueda semantica y recuperacion de documentos en chino sobre dispositivos con SoC Qualcomm (por ejemplo, QCS6490 DragonWing) sin depender de GPU ni de la nube, con una latencia medida de 225,7 ms por lote de 256 tokens (4,43 embeddings por segundo) y una paridad de coseno de 0,9850 frente al modelo en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder denso, 24 capas, hidden=1024, pooling CLS |
| Parametros totales | no disponible (modelo base BAAI/bge-large-zh-v1.5; tamano del binario cuantizado: 372,8 MB) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (seq_len del binario QNN) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | binarios de contexto QNN (ONNX Runtime QNN), empaquetado en repositorio de 0,4 GB |

## Arquitectura y entrenamiento

El modelo es una version cuantizada de BAAI/bge-large-zh-v1.5, un encoder transformer denso de 24 capas con dimension oculta 1024 disenado para generar embeddings de texto en chino. La variante QC no reentrena el modelo: toma los pesos del checkpoint original (revision `79e7739b6ab9`) y los compila a binarios de contexto QNN para ejecutarse en la NPU Hexagon (HTP v68) mediante `onnxruntime-qnn`.

La innovacion tecnica principal es el despliegue: el binario cuantizado W8A16 ocupa 372,8 MB y se ejecuta en modo `burst` sobre QCS6490 DragonWing. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens vistos ni si hubo tecnicas de ajuste adicionales; esos datos corresponden al modelo base y no se detallan en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de texto en chino para tareas de recuperacion y similitud semantica (pipeline `feature-extraction`).
- Pooling por token CLS, adecuado para representaciones de frase y documento.
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime con el proveedor QNN.
- Inferencia en dispositivos de borde con SoC Qualcomm (QCS6490 DragonWing verificado).
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un encoder de embeddings.
- Capacidad multilingue limitada al chino (etiqueta de idioma `zh`).

## Casos de uso

- Busqueda semantica en chino en dispositivos de borde: el modelo genera embeddings de consultas y documentos en la NPU Hexagon, permitiendo recuperacion local sin conexion en kioscos, terminales industriales o dispositivos IoT con SoC Qualcomm.
- RAG (retrieval-augmented generation) en local: como recuperador en pipelines donde el LLM generador corre en la nube o en otro dispositivo, el encoder indexa y consulta corpus en chino con 256 tokens por fragmento.
- Clasificacion y agrupamiento de textos en chino: los embeddings CLS permiten clustering de tickets, resenas o documentos mediante similitud coseno, con un coste de 4,43 embeddings por segundo en QCS6490.
- Deduplicacion de documentos: comparar embeddings de fragmentos de 256 tokens para detectar contenido duplicado o casi duplicado en repositorios documentales en chino.
- Filtrado de contenido y moderacion: calcular similitud frente a prototipos de categorias para enrutar o descartar textos en tiempo casi real en el dispositivo.
- Sistemas de recomendacion basados en contenido: representar articulos o consultas en chino y recuperar los mas similares sin infraestructura de servidor, aprovechando la latencia de 225,7 ms por lote.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (seq=256) | QCS6490 DragonWing | W8A16 | 372,8 MB | 225,7 ms (4,43 emb/s) | 0,9850 cos vs FP32 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, MTEB, etc.) en la informacion disponible. La model card remite a un archivo BENCHMARKS.md para el desglose completo de precisiones y detalles.

## Requisitos de hardware

- VRAM/RAM estimada: el binario del encoder ocupa 372,8 MB en W8A16; el repositorio completo, 0,4 GB.
- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing, verificado). No se indica compatibilidad con otras NPU ni con GPU.
- GPU consumer: no aplica; el artefacto esta compilado para QNN y no se documenta ejecucion en GPU NVIDIA/AMD ni en CPU.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con `numpy`, `tokenizers` y `huggingface-hub` para descarga y tokenizacion. El repositorio incluye el script `run_bge_qc.py` con opcion `--bench`.
- Latencia y throughput: 225,7 ms por lote de secuencia 256 (4,43 embeddings/s) en QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/bge-large-zh-v1.5-QC | no disponible (binario 372,8 MB, W8A16) | 256 tokens | QNN, NPU Hexagon | MIT | Hugging Face, 0 descargas |
| BAAI/bge-large-zh-v1.5 (base) | no disponible en la informacion | no disponible en la informacion | pesos originales (FP32/FP16) | MIT | Hugging Face |
| Otras variantes cuantizadas de bge-large-zh-v1.5 | no disponible | no disponible | no disponible | MIT (heredada) | no disponible |

La comparativa se limita al modelo base y a la variante QC; no se dispone de datos de rendimiento de terceros para contrastar en la informacion proporcionada.

## Limitaciones y advertencias

- Solo chino: la etiqueta de idioma es `zh`; no hay soporte documentado para otros idiomas.
- Contexto corto: la secuencia maxima del binario es de 256 tokens, inferior a la del modelo base original; fragmentos mas largos deben trocearse.
- Perdida de precision: la paridad de coseno frente a FP32 es 0,9850, no identica; en tareas sensibles a similitudes muy finas puede haber degradacion.
- Dependencia de hardware: los binarios QNN estan compilados para Hexagon HTP v68; no se documenta portabilidad a otras NPU, GPU o CPU.
- Sin datos de entrenamiento ni evaluacion estandar: no hay benchmarks MTEB ni comparativas publicadas en la informacion disponible.
- Proyecto comunitario: no afiliado, respaldado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; madurez y mantenimiento no verificables.
- Licencia MIT heredada del modelo base; se recomienda revisar el archivo NOTICE incluido en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/bge-large-zh-v1.5-QC
- Modelo base: https://huggingface.co/BAAI/bge-large-zh-v1.5
- Revision del checkpoint base: https://huggingface.co/BAAI/bge-large-zh-v1.5/tree/79e7739b6ab944e86d6171e44d24c997fc1e0116
- Repositorio del autor (assets y referencia): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
- Aviso de licencia: NOTICE dentro del repositorio de Hugging Face
