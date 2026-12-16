# Xylolabs/bge-large-en-QC

## Resumen

`Xylolabs/bge-large-en-QC` es una versión cuantizada y compilada del modelo de embeddings `BAAI/bge-large-en` de BAAI, orientada a la ejecución sobre la NPU Hexagon (HTP) de plataformas Qualcomm mediante el proveedor QNN de ONNX Runtime. El modelo mantiene la arquitectura original de un encoder BERT de 24 capas con salida de embedding denso de 1024 dimensiones (vector CLS) y una longitud de secuencia fija de 256 tokens, pero se distribuye como binarios de contexto QNN en precisión W8A16 repartidos en dos shards.

La relevancia de esta ficha radica en que permite ejecutar inferencia de embeddings en hardware Qualcomm de borde (por ejemplo, la plataforma QCS6490 DragonWing con HTP v68) sin necesidad de GPU dedicada, lo que abre la puerta a búsqueda semántica, RAG y clasificación en dispositivos con recursos limitados. El autor reporta una latencia de 229 ms por lote de 256 tokens (4,37 embeddings por segundo) con una paridad de coseno de 0,9877 frente al modelo original.

Al tratarse de una conversión de comunidad y no de un modelo entrenado desde cero, no introduce cambios en los datos de entrenamiento ni en la arquitectura respecto a `BAAI/bge-large-en`; su aportación es exclusivamente de despliegue y cuantización para el stack QNN de Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder de 24 capas (transformer bidireccional) para feature extraction |
| Parametros totales | no disponible (modelo base `BAAI/bge-large-en`, tamano del repo 0,4 GB en binarios QNN) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`seq_len=256`) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits), compilado como binarios de contexto QNN |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | binarios de contexto QNN para ONNX Runtime QNN (2 shards, 372,8 MB en total) |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada de `BAAI/bge-large-en` (commit `abe7d9d814b7`), un encoder BERT de 24 capas entrenado por BAAI para generar embeddings densos de frases en inglés con vector CLS de 1024 dimensiones. La arquitectura subyacente es un transformer bidireccional estándar con atención completa; no incorpora mecanismos MoE, SSM ni atención lineal.

La contribución de Xylolabs consiste en compilar el encoder a binarios de contexto QNN con cuantización W8A16 y dividirlo en dos shards para su ejecución en la NPU Hexagon HTP v68 de la plataforma QCS6490 DragonWing en modo `burst`. No se dispone de información sobre el proceso de cuantización (calibración, dataset utilizado) ni sobre si se aplicó algún ajuste posterior; la model card remite a un archivo `BENCHMARKS.md` para el desglose de precisión. El entrenamiento original de `BAAI/bge-large-en` (datos, tokens, uso de RLHF o DPO) no se detalla en la información proporcionada.

## Capacidades

- Generación de embeddings densos de frases en inglés (vector CLS de 1024 dimensiones) para similitud semántica.
- Extracción de características (`pipeline_tag: feature-extraction`) orientada a tareas de recuperación y ranking.
- Ejecución en NPU Hexagon mediante ONNX Runtime con el proveedor QNN (`onnxruntime-qnn`).
- Soporte de secuencias de hasta 256 tokens.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think): es exclusivamente un encoder de embeddings.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Búsqueda semántica en dispositivos de borde: el modelo genera embeddings de 1024 dimensiones en 229 ms por lote de 256 tokens sobre QCS6490, lo que permite indexar y consultar catálogos locales sin conexión a la nube.
- RAG en hardware Qualcomm: integrar el encoder en pipelines de recuperación aumentada ejecutados íntegramente en la NPU Hexagon, reduciendo la dependencia de GPU y mejorando la privacidad al no enviar documentos a servidores externos.
- Clasificación de texto y enrutamiento de consultas: usar los embeddings como entrada de clasificadores ligeros (regresión logística, kNN) en aplicaciones de atención al cliente o triaje de tickets en inglés.
- Deduplicación y agrupamiento de documentos: calcular similitud coseno entre embeddings para detectar contenido duplicado o agrupar noticias y registros en sistemas embebidos.
- Recomendación de contenidos: generar embeddings de ítems y usuarios para recuperación top-k en aplicaciones de borde con latencia controlada.
- Filtrado de spam o moderación previa: combinar el embedding con un clasificador para descartar contenido irrelevante antes de enviarlo a un LLM más costoso.
- Evaluación de similitud en pipelines de CI: ejecutar pruebas de regresión semántica en máquinas con NPU Qualcomm sin GPU dedicada.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---:|---:|
| Encoder (`seq=256`, 2 shards) | QCS6490 DragonWing | W8A16 | 372,8 MB | 229,00 ms (4,37 emb/s) | cos 0,9877 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible. La model card remite a `BENCHMARKS.md` para el desglose completo de precisión, que no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para ejecutarse en la NPU Hexagon (HTP) de SoCs Qualcomm, no en GPU.
- GPU recomendadas: no disponible; el formato de pesos son binarios de contexto QNN, no compatibles con CUDA.
- Hardware objetivo: QCS6490 DragonWing con Hexagon HTP v68 (modo `burst`), según los benchmarks del autor.
- Cabe en hardware de borde Qualcomm; no se indica compatibilidad con otras plataformas.
- Opciones de despliegue: ONNX Runtime con el proveedor QNN (`onnxruntime-qnn`), junto con `onnxruntime`, `numpy`, `tokenizers` y `huggingface-hub`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 229 ms por lote de 256 tokens (4,37 embeddings por segundo) en QCS6490 DragonWing con W8A16 y 2 shards.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/bge-large-en-QC | no disponible (base bge-large-en) | 256 tokens | Binarios QNN (W8A16) | MIT | Hugging Face |
| BAAI/bge-large-en | no disponible en la informacion | no disponible en la informacion | safetensors (original) | MIT | Hugging Face |
| BAAI/bge-m3 | no disponible en la informacion | no disponible en la informacion | no disponible | MIT | Hugging Face |

La comparativa se limita al modelo base y a `BAAI/bge-m3` como referencia de la familia BGE; no se dispone de datos de parámetros, contexto ni rendimiento de los alternativas en la información proporcionada. La diferencia clave de esta versión QC es el formato de despliegue (binarios QNN para NPU Hexagon) y la cuantización W8A16, no la arquitectura.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, lo que limita su uso en aplicaciones multilingües.
- Longitud de contexto fija de 256 tokens: textos más largos deben truncarse o dividirse, con pérdida de información.
- Es un encoder de embeddings, no un modelo generativo: no puede responder preguntas ni generar texto.
- Riesgo de alucinación no aplica en el sentido generativo, pero la cuantización W8A16 introduce una pérdida de paridad (coseno 0,9877) que puede afectar a tareas de recuperación sensibles a pequeñas diferencias.
- Dependencia de hardware Qualcomm Hexagon: los binarios QNN no son portables a GPU NVIDIA/AMD ni a CPU genérica sin reconversión.
- Proyecto de comunidad no afiliado a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- Licencia MIT heredada de `BAAI/bge-large-en`; se recomienda revisar el archivo `NOTICE` para condiciones adicionales.
- No se documenta el proceso de calibración de la cuantización ni el dataset utilizado, lo que dificulta evaluar su robustez fuera del dominio de calibración.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/bge-large-en-QC
- Modelo base: https://huggingface.co/BAAI/bge-large-en/tree/abe7d9d814b7
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciado en la model card): `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Aviso de licencia (referenciado en la model card): `NOTICE` dentro del repositorio de Hugging Face
