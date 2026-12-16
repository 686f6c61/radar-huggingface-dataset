# Xylolabs/all-distilroberta-v1-QC

## Resumen

`Xylolabs/all-distilroberta-v1-QC` es una compilación cuantizada en binarios de contexto QNN del modelo de embeddings de frases `sentence-transformers/all-distilroberta-v1`, preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm. Se trata de un encoder DistilRoBERTa de 6 capas que produce embeddings de 768 dimensiones mediante mean pooling, con una longitud de secuencia fija de 256 tokens y precisión W8A16.

El modelo no genera texto: su tarea es la extracción de características (`feature-extraction`), es decir, convertir frases en vectores densos utilizables para búsqueda semántica, recuperación aumentada (RAG), clustering o deduplicación. Su relevancia radica en que permite desplegar recuperación semántica en dispositivos con acelerador Hexagon (por ejemplo, plataformas DragonWing/QCS6490) sin depender de la nube, con un binario de 63,4 MB y una latencia medida de 36,52 ms por secuencia de 256 tokens.

El repositorio tiene un tamaño de 0,1 GB, está etiquetado con `onnxruntime`, `onnx`, `qualcomm`, `hexagon`, `qnn` y `onnxruntime-qnn`, y se distribuye bajo licencia Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilRoBERTa (transformer encoder de 6 capas) |
| Parametros totales | no disponible (modelo base DistilRoBERTa; el repo empaqueta binarios QNN de 63,4 MB en W8A16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len fija) |
| Tipos de cuantizacion | W8A16 (pesos de 8 bits, activaciones de 16 bits) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | binarios de contexto QNN (Qualcomm Hexagon) para onnxruntime-qnn; no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base es `sentence-transformers/all-distilroberta-v1`, un encoder DistilRoBERTa de 6 capas derivado de RoBERTa mediante destilación, entrenado para producir representaciones de frases mediante mean pooling sobre la salida del encoder. La variante QC no reentrena el modelo: recompila el grafo en binarios de contexto QNN para la NPU Hexagon en precisión W8A16, con una ventana de secuencia fija de 256 tokens y una dimensión de embedding de 768.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; en cualquier caso, se trata de un modelo de embeddings, no de un modelo generativo, por lo que esos procedimientos no aplican en el sentido habitual. La innovación técnica relevante es el empaquetado para aceleración en NPU: el binario de 63,4 MB se ejecuta sobre Hexagon HTP v68 en modo `burst`, con una paridad coseno de 0,9808 frente al modelo original.

## Capacidades

- Extracción de características: genera embeddings de 768 dimensiones por frase con mean pooling.
- Búsqueda semántica y recuperación de información sobre textos en inglés.
- Similitud semántica entre pares de frases y deduplicación de documentos.
- Clasificación y clustering no supervisado a partir de los vectores generados.
- Ejecución en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`.
- Procesamiento de secuencias de hasta 256 tokens.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes multi-paso: es exclusivamente un encoder de embeddings.
- Capacidad multilingüe: limitada al inglés.

## Casos de uso

- Búsqueda semántica local en dispositivos: indexar y consultar un corpus en inglés directamente en un dispositivo con NPU Hexagon, usando los embeddings de 768 dimensiones para recuperar documentos por similitud coseno sin conexión a la nube.
- RAG en el borde: como recuperador en pipelines de generación aumentada ejecutados en hardware Qualcomm, con 36,52 ms por secuencia de 256 tokens y 27,38 embeddings por segundo, suficiente para consultas interactivas.
- Deduplicación de contenidos: calcular embeddings de titulares o descripciones y agrupar duplicados por umbral de similitud en aplicaciones de moderación o catálogos.
- Clustering de reseñas o tickets: agrupar automáticamente feedback en inglés para detectar temas recurrentes sin etiquetas previas.
- Filtrado previo en pipelines de clasificación: usar los embeddings como entrada de un clasificador ligero (regresión logística, SVM) entrenado sobre las representaciones del encoder.
- Detección de similitud en sistemas de recomendación de contenido: comparar la consulta del usuario con un catálogo precalculado de embeddings para sugerir artículos relacionados.
- Verificación de paridad en migraciones: el script incluido (`run_bge_m3_qc.py --bench --iters 30`) permite medir latencia y paridad coseno antes de sustituir el modelo original por la versión QNN en producción.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---:|---|---:|
| Encoder (`seq=256`) | QCS6490 DragonWing | W8A16 | 63,4 MB | 36,52 ms (27,38 emb/s) | cos 0,9808 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing); el modelo está compilado específicamente para QNN, por lo que no se ejecuta en GPU convencional sin reconvertir.
- Tamaño en disco: binario de 63,4 MB en W8A16; repositorio completo de 0,1 GB.
- VRAM estimada: no aplica en el sentido habitual; el consumo es de memoria del subsistema Hexagon y del host, no cuantificado en la información disponible.
- GPU recomendadas: no aplica; no hay soporte documentado para A100, H100 ni RTX 4090.
- Cabe en hardware de consumo: sí, en dispositivos con NPU Hexagon compatibles (plataformas DragonWing/QCS6490); no en GPUs de consumo estándar.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` con `numpy`, `tokenizers` y `huggingface-hub`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 36,52 ms por secuencia de 256 tokens y 27,38 embeddings por segundo en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/all-distilroberta-v1-QC | no disponible (base DistilRoBERTa de 6 capas) | 256 tokens | Binarios QNN para Hexagon | Apache-2.0 | Hugging Face |
| sentence-transformers/all-distilroberta-v1 | no disponible (base DistilRoBERTa de 6 capas) | 512 tokens en el modelo base | PyTorch / sentence-transformers | Apache-2.0 | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | no disponible | 256 tokens | PyTorch / ONNX | Apache-2.0 | Hugging Face |

La comparativa se limita a datos estructurales: no hay resultados de benchmarks del modelo QC frente a alternativas en la información disponible, salvo la paridad coseno de 0,9808 respecto a su modelo base.

## Limitaciones y advertencias

- Solo inglés: no se ha validado para otros idiomas.
- Ventana de contexto fija de 256 tokens: los textos más largos deben truncarse o dividirse, con pérdida de información.
- Cuantización W8A16 con paridad coseno de 0,9808: existe una degradación medible frente al modelo original que conviene evaluar en la tarea concreta.
- No es un modelo generativo: no puede responder preguntas ni producir texto, solo embeddings.
- Dependencia de hardware: los binarios QNN están compilados para Hexagon HTP v68; en otras plataformas habrá que recompilar o usar el modelo base.
- Riesgo de alucinación: no aplica en sentido generativo, pero los embeddings pueden producir recuperaciones poco relevantes si el dominio se aleja del corpus de entrenamiento.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes; se recomienda revisar el archivo NOTICE.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios muy reducido, sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/all-distilroberta-v1-QC
- Modelo base: https://huggingface.co/sentence-transformers/all-distilroberta-v1
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y NOTICE: referenciados en la model card dentro del repositorio de Hugging Face (no se proporciona URL directa en la información disponible).
