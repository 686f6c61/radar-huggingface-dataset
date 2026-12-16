# Xylolabs/paraphrase-multilingual-MiniLM-L12-v2-QC

## Resumen

`Xylolabs/paraphrase-multilingual-MiniLM-L12-v2-QC` es una versión cuantizada para NPU Qualcomm Hexagon del encoder multilingüe de frases `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`. El modelo original es un transformer de 12 capas con dimensión oculta de 384 que produce embeddings de frase mediante mean pooling sobre una secuencia de hasta 256 tokens. Xylolabs redistribuye los context binaries QNN (formato de ejecución de ONNX Runtime QNN) en precisión W8A16, pensados para ejecutarse en el acelerador Hexagon HTP de plataformas Snapdragon.

La relevancia práctica de esta ficha es acotada pero concreta: permite ejecutar búsqueda semántica, deduplicación y clustering de textos multilingües en dispositivos con NPU Qualcomm, sin GPU dedicada. El encoder cuantizado ocupa 40,9 MB y reporta una latencia de 38,5 ms por lote de secuencia 256 (25,96 embeddings/s) en un QCS6490 DragonWing en modo `burst`, con una paridad de 0,9960 de similitud coseno frente a FP32. No es un modelo generativo: no hay chat, razonamiento ni tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM, 12 capas, hidden=384), mean pooling |
| Parametros totales | no disponible (el repo ocupa 0,3 GB en total; el binario del encoder W8A16 son 40,9 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens de secuencia de entrada |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) para QNN |
| Idiomas soportados | en, ko, zh, ja, multilingual (etiquetas del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | Context binaries QNN para ONNX Runtime QNN (librería `onnxruntime`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un encoder tipo transformer de 12 capas con dimensión oculta 384, derivado de la familia MiniLM y entrenado por Sentence Transformers para generar embeddings de frase mediante mean pooling sobre la salida de la última capa. La versión `-QC` no reentrena el modelo: cuantiza los pesos a W8A16 y los compila a context binaries QNN específicos para el Hexagon Tensor Processor (HTP) de Qualcomm, lo que permite delegar la inferencia completa en la NPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación (RLHF/DPO) del modelo base en la documentación proporcionada. La innovación técnica relevante de esta variante es exclusivamente de despliegue: empaquetado en formato QNN con precisión W8A16 y una pérdida de fidelidad medida de 0,9960 en similitud coseno respecto a FP32.

## Capacidades

- Generación de embeddings de frase multilingües (feature-extraction) con vectores de dimensión 384.
- Similitud semántica y búsqueda por vecino más cercano sobre textos en inglés, coreano, chino, japonés y otros idiomas cubiertos por el modelo base multilingüe.
- Detección de paráfrasis y duplicados semánticos.
- Clustering y clasificación de textos no supervisada a partir de embeddings.
- Ejecución acelerada en NPU Qualcomm Hexagon HTP mediante ONNX Runtime QNN.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica en aplicaciones móviles Snapdragon: indexar documentos o notas del usuario y recuperar los pasajes más similares ejecutando el encoder en la NPU, con 38,5 ms por lote de 256 tokens y sin consumo de GPU.
- Deduplicación de contenidos en el dispositivo: comparar embeddings de titulares, mensajes o registros para eliminar duplicados semánticos antes de sincronizar con el servidor.
- Clustering de reseñas o tickets de soporte en local: agrupar quejas por temática usando similitud coseno sobre los embeddings generados, preservando la privacidad al no enviar texto a la nube.
- Enrutado de consultas en asistentes de voz: clasificar la intención del usuario comparando el embedding de la transcripción con prototipos precalculados de cada intent.
- Filtrado de spam o contenido tóxico en dispositivos IoT: calcular la similitud frente a un conjunto de ejemplos etiquetados y aplicar un umbral, con un modelo de 40,9 MB apto para memoria limitada.
- Sistemas de recomendación ligeros en el borde: generar embeddings de ítems y usuarios en la NPU para recuperación aproximada con un índice vectorial local.
- Evaluación de calidad de traducción o paráfrasis en pipelines offline: medir similitud semántica entre original y traducción sin depender de servicios externos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (`seq=256`) | QCS6490 DragonWing | W8A16 | 40,9 MB | 38,5 ms (25,96 emb/s) | 0,9960 cos vs FP32 |

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP (el autor reporta HTP v68 en QCS6490 DragonWing). No se garantiza funcionamiento en otras NPU o GPU.
- VRAM/RAM: el binario del encoder W8A16 ocupa 40,9 MB; el repo completo ocupa 0,3 GB. No se especifica el consumo de memoria en tiempo de ejecución.
- GPU consumer: no aplica; el formato QNN está orientado a NPU Qualcomm, no a CUDA ni a GPUs de consumo.
- Despliegue: `onnxruntime` y `onnxruntime-qnn`, con el script `run_minilm_qc.py` incluido en el repo. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 38,5 ms por lote de secuencia 256 y 25,96 embeddings/s en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia |
|---|---|---|---|---|
| Xylolabs/paraphrase-multilingual-MiniLM-L12-v2-QC | no disponible (encoder W8A16 de 40,9 MB) | 256 tokens | QNN / NPU Qualcomm Hexagon | Apache-2.0 |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | no disponible en la informacion | 128 tokens en la version original (256 en esta variante según el autor) | PyTorch / safetensors, CPU y GPU | Apache-2.0 |
| Otros encoders multilingües tipo LaBSE o multilingual-E5 | no disponible en la informacion | no disponible | PyTorch / ONNX | variable |

La comparativa se limita al modelo base y a alternativas genéricas de la misma categoría; no se dispone de datos de rendimiento de terceros en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- La ventana de 256 tokens trunca documentos largos; para pasajes mayores hay que trocear y agregar embeddings.
- La cuantización W8A16 introduce una pérdida de fidelidad de 0,0040 en similitud coseno frente a FP32, relevante en tareas de umbral muy ajustado.
- El formato QNN está atado a NPU Qualcomm Hexagon; no es portable a CUDA, ROCm ni CPU sin reconvertir el modelo base.
- No se han publicado evaluaciones de sesgo, alucinación (no aplica en embeddings) ni cobertura lingüística detallada más allá de las etiquetas del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE del repo.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/paraphrase-multilingual-MiniLM-L12-v2-QC
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa en la información disponible)
- Licencia y avisos: NOTICE (referenciado en la model card, sin URL directa en la información disponible)
