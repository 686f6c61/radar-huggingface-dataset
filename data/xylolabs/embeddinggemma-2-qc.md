# Xylolabs/embeddinggemma-2-QC

## Resumen
`embeddinggemma-2-QC` es una build cuantizada de `google/embeddinggemma-2`, un modelo de embeddings desarrollado por Google DeepMind que proyecta texto (incluido codigo), imagenes, video y audio en un unico espacio vectorial de 768 dimensiones. Este repositorio concreto, publicado por Xylolabs, empaqueta un contexto binario QNN para la NPU Qualcomm Hexagon y solo cubre la rama de texto: un encoder bidireccional de 24 capas en precision W8A16 con `seq_len=512` y salida pooled de 768 dimensiones.

El interes practico de esta ficha es que permite ejecutar busqueda semantica y RAG completamente en dispositivo sobre hardware Snapdragon/Dragonwing, sin GPU y con 344 MB de RSS. El modelo base suma 740M parametros totales (130M de backbone transformer, 140M de embedder, 170M de vision y 300M de audio), mientras que este artefacto QNN incluye unicamente el encoder de texto cuantizado (~176 MB de binario).

El modelo base destaca por multimodalidad nativa en un mismo espacio de 768d, soporte de 100+ idiomas, 8K tokens de contexto y Matryoshka Representation Learning (truncado a 128/256/512/768d), lo que reduce hasta 6 veces el coste de almacenamiento vectorial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (encoder de texto), 24 capas, GQA/MQA, atencion local:global 5:1, FFN con GELU |
| Parametros totales | 740M (modelo base completo): 130M backbone + 140M embedder + 170M vision + 300M audio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens en el modelo base; 512 tokens en este binario QNN |
| Tipos de cuantizacion | W8A16 en el contexto QNN; lookup de embeddings FP16 en host |
| Idiomas soportados | en, ko, zh, ja, de, fr, es (tags del repo); 100+ idiomas en el modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX / ONNX Runtime QNN (contexto binario para Hexagon HTP) y FP16 en host para embeddings |

Datos adicionales de arquitectura del modelo base: dimension de modelo 512, dimension oculta 2048, ventana deslizante de 1024 tokens, vocabulario de 262.144 tokens, 4 cabezas de atencion, 2/1 cabezas KV (local/global), pooling por media y proyeccion 512→768.

## Arquitectura y entrenamiento
El modelo base es un encoder transformer bidireccional con normalizacion por pooling y proyeccion final a 768 dimensiones. El backbone de texto combina atencion con ventana deslizante de 1024 tokens y atencion global en proporcion 5:1, con atencion GQA/MQA (4 cabezas de query, 2 KV heads locales y 1 global) y capas FFN con activacion GELU. La arquitectura modular permite cargar unicamente los codificadores de modalidad necesarios, de modo que el proyecto de Xylolabs extrae solo el encoder de texto cuantizado.

`embeddinggemma-2-QC` no es reentrenado: es una conversion del checkpoint `google/embeddinggemma-2` (commit `f9972ac22e69`) al formato de contexto QNN, cuantizando pesos a 8 bits y manteniendo activaciones en 16 bits (W8A16), con el lookup de embeddings en FP16 mapeado en memoria del host. El repositorio 0.5 GB incluye el script de ejecucion `run_embeddinggemma2_qcs6490.py` y los binarios QNN.

No se dispone en la informacion proporcionada de detalles sobre la composicion exacta del dataset, numero de tokens de entrenamiento ni si se aplico RLHF o DPO en el modelo base. La model card menciona mejoras de ~14% en tareas de codigo respecto al predecesor y un espacio vectorial compartido entre modalidades.

## Capacidades
- Generacion de embeddings de texto con pooling por media y salida de 768 dimensiones (truncable a 512, 256 y 128 via Matryoshka).
- Multimodalidad nativa en el modelo base: texto, imagenes, video y audio en un mismo espacio vectorial; esta build QNN cubre solo texto.
- Procesamiento de codigo en el mismo espacio de embeddings que lenguaje natural.
- Soporte de 100+ idiomas en el modelo base; los tags de este repo declaran en, ko, zh, ja, de, fr y es.
- Embeddings guiados por tarea mediante prefijos de instruccion (busqueda, clasificacion, clustering, similaridad semantica).
- Ventana de contexto de 8192 tokens en el modelo base, reducida a 512 en el binario QNN.
- Ejecucion en NPU Qualcomm Hexagon HTP mediante ONNX Runtime QNN (tags qualcomm, hexagon, qnn).
- No es un modelo generativo: no tiene tool calling, agentes ni modo de razonamiento de multiples pasos.

## Casos de uso
- Busqueda semantica local en aplicaciones moviles: el encoder W8A16 con 512 tokens de contexto permite indexar y recuperar documentos en un smartphone Snapdragon sin conexion a la nube, con consumo de 344 MB de RSS.
- RAG en dispositivo sobre hardware Dragonwing QCS6490: la latencia medida de 870,46 ms por embedding (a `seq_len=512`) es compatible con escenarios de recuperacion asincrona en asistentes embebidos donde no es viable enviar datos a un servidor.
- Deduplicacion y clustering de contenidos en el edge: usa la salida truncada a 128/256d para reducir almacenamiento hasta 6 veces en indices vectoriales sobre dispositivos con poca memoria.
- Clasificacion semantica de textos en dispositivos industriales o de campo: con prefijos de instruccion adaptados a clasificacion y el encoder de solo texto, se integra en pipelines de inspeccion donde el hardware objetivo es una NPU Qualcomm.
- Motor de similaridad para herramientas de accesibilidad: embeddings multilingues (en, es, fr, de, ja, ko, zh) ejecutados localmente permiten busqueda por concepto en aplicaciones on-device sin exponer contenido del usuario.
- Evaluacion del pipeline QNN en prototipado: sirve como referencia para medir throughput y temperatura en HTP v68 antes de portar el encoder de texto completo a produccion.

## Benchmarks y rendimiento
La model card de este repositorio incluye una tabla de rendimiento en hardware:
QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `seq_len=512`, 20 ejecuciones tras 3 de calentamiento):

| Hardware | Precision | Binario | Latencia mediana | Throughput | RSS / Temperatura |
|---|---:|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A16 | 176,31 MB | 870,46 ms | 1,15 emb/s | 344 MB / 45,7 °C |

No se han publicado resultados de benchmarks de calidad (MTEB y similares) en la informacion disponible. La model card remite a `BENCHMARKS.md` y al repositorio `XylolabsInc/npu-benchmarks` para la verificacion completa de precision.

## Requisitos de hardware
- Hardware objetivo principal: NPU Qualcomm Hexagon HTP v68 sobre SoC QCS6490 DragonWing; no se garantiza funcionamiento en GPU o CPU convencionales por el formato de contexto QNN.
- VRAM/VRAM equivalente: el binario QNN ocupa 176,31 MB y el proceso completo usa 344 MB de RSS; el repo completo pesa ~0,5 GB.
- GPU recomendadas: no procede; se requiere un dispositivo con NPU Qualcomm compatible con QNN (tag `onnxruntime-qnn`).
- No cabe en consumer GPU por diseño; es un artefacto para SoC arm con Hexagon.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` + `numpy` + `tokenizers<1` + `huggingface-hub`, con el script `run_embeddinggemma2_qcs6490.py` incluido en el repo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 870,46 ms y 1,15 embeddings/segundo en QCS6490 a `seq_len=512`; temperatura de operacion 45,7 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso de hardware |
|---|---:|---:|---|---|---|
| embeddinggemma-2-QC (esta build) | 740M totales; texto cuantizado | 512 tokens en el binario; 8192 en el modelo base | ONNX Runtime QNN | Apache 2.0 | NPU Qualcomm Hexagon |
| google/embeddinggemma-2 | 740M totales (texto, vision, audio) | 8192 tokens | Pesos originales de Google (no especificado en la informacion) | Apache 2.0 | GPU/CPU generica |
| Predecesor EmbeddingGemma | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos suficientes para comparar con otros modelos de embeddings de la misma categoria (por ejemplo E5 o BGE).

## Limitaciones y advertencias
- Esta build no es un modelo completo: solo codifica texto; vision, video y audio no estan incluidos en el binario QNN.
- Contexto limitado a 512 tokens en el script de ejecucion; el modelo base soporta 8192, por lo que documentos largos deben trocearse.
- El rendimiento de 1,15 embeddings por segundo es bajo para cargas de indexacion masiva; es apto para consultas interactivas de baja frecuencia, no para pipelines de ingest de alto volumen.
- No se han publicado datos de calidad (MTEB) en la informacion disponible; la verificacion de precision remite a `BENCHMARKS.md`.
- Riesgo de sesgo y alucinacion semantica heredado del modelo base; no se documentan evaluaciones de sesgo en la informacion disponible.
- Dependencia especifica de hardware: solo funciona en dispositivos con QNN y drivers Qualcomm compatibles; no es portable a x86 ni a GPU NVIDIA/AMD.
- Licencia Apache 2.0 compatible con uso comercial, pero el modelo base pertenece a Google y tiene su propio aviso de licencia (NOTICE incluido en el repo); revisar las condiciones del modelo base antes de redistribuir.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ausencia de validacion comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/embeddinggemma-2-QC
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Run guide (Model Zoo): https://modelzoo.xylolabs.com/m/embeddinggemma-2-qc/
- Benchmarks (repositorio): https://github.com/XylolabsInc/npu-benchmarks
- GitHub Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2
- Documentacion: https://ai.google.dev/gemma/docs/embeddinggemma
- Technical report: https://arxiv.org/abs/2610.37364
- Licencia del modelo base: https://ai.google.dev/gemma/docs/gemma_4_license
