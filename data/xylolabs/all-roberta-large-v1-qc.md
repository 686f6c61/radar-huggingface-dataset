# Xylolabs/all-roberta-large-v1-QC

## Resumen

`Xylolabs/all-roberta-large-v1-QC` es una version cuantizada y compilada para aceleracion NPU de Qualcomm del encoder de frases `sentence-transformers/all-roberta-large-v1`. El modelo original es un RoBERTa-large de 24 capas que genera embeddings de frases de 1024 dimensiones mediante mean pooling; esta variante lo empaqueta como binarios de contexto QNN (Qualcomm Neural Network) en precision W8A16, divididos en 2 shards, para ejecutarse sobre el Hexagon NPU de chips como el QCS6490 DragonWing.

El proposito del modelo no es generar texto, sino producir embeddings de frases en ingles para tareas de similitud semantica, recuperacion de informacion y busqueda vectorial, pero ejecutandose en hardware de bajo consumo en lugar de GPU o CPU. Es relevante para desarrolladores que despliegan pipelines de RAG o busqueda semantica en dispositivos edge con SoC de Qualcomm, donde el consumo energetico y la latencia importan mas que la flexibilidad de un modelo generativo.

El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto muy reciente o poco difundido. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-large (encoder transformer, 24 capas) |
| Parametros totales | no disponible (modelo base RoBERTa-large, ~355M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`seq_len=256`) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | binarios de contexto QNN (ONNX/QNN), 2 shards, 372.8 MB totales |

## Arquitectura y entrenamiento

La arquitectura subyacente es un encoder transformer RoBERTa-large de 24 capas, tomado de `sentence-transformers/all-roberta-large-v1` (revision `cf74d8acd4f1`). El modelo original se entreno con el objetivo de sentence embeddings y produce representaciones de 1024 dimensiones mediante mean pooling sobre la salida del encoder. Esta variante no reentrena el modelo: lo cuantiza a W8A16 y lo compila en binarios de contexto QNN divididos en 2 shards para ejecucion en Hexagon NPU.

No se dispone de informacion sobre el proceso de cuantizacion (calibracion, dataset de calibracion, perdida de precision por capa) ni sobre el entrenamiento original mas alla de lo que indica el modelo base. La innovacion tecnica destacable es la compilacion especifica para Hexagon HTP v68 con modo `burst`, que permite ejecutar el encoder en la NPU de un SoC movil/edge.

## Capacidades

- Generacion de embeddings de frases en ingles (feature-extraction), con representaciones de 1024 dimensiones.
- Similitud semantica entre textos y busqueda vectorial.
- Recuperacion de informacion y RAG (retrieval-augmented generation) sobre corpus en ingles.
- Clasificacion de texto y clustering mediante embeddings.
- Ejecucion en NPU de Qualcomm (Hexagon) via `onnxruntime-qnn`.
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales.
- Ventana de contexto limitada a 256 tokens, suficiente para frases y parrafos cortos, no para documentos largos.

## Casos de uso

- Busqueda semantica en dispositivos edge: el modelo genera embeddings de consultas y documentos en ingles directamente en la NPU de un SoC Qualcomm, permitiendo busqueda local sin conexion a la nube y con bajo consumo energetico.
- RAG en dispositivos moviles: integrado en un pipeline de recuperacion, indexa fragmentos de hasta 256 tokens y recupera los mas relevantes para un LLM generativo que se ejecute en el mismo dispositivo o en servidor.
- Clasificacion de texto en produccion: los embeddings de 1024 dimensiones alimentan un clasificador ligero (regresion logistica o MLP) para tareas como moderacion de contenido o enrutamiento de tickets, con inferencia a 4.37 embeddings por segundo en QCS6490.
- Deduplicacion y clustering de documentos: agrupa articulos, correos o registros por similitud semantica en lotes, aprovechando la cuantizacion W8A16 para reducir el tamano del modelo a 372.8 MB.
- Sistemas de recomendacion basados en contenido: calcula similitud entre descripciones de productos o articulos y el perfil del usuario, con latencia de ~229 ms por lote de 256 tokens.
- Deteccion de duplicados en pipelines de ingesta: compara embeddings de nuevos documentos contra un indice existente antes de almacenarlos, evitando redundancia en bases vectoriales.
- Filtrado previo en pipelines de IA: como etapa de recuperacion barata en NPU antes de invocar un modelo generativo mas costoso, reduciendo el numero de llamadas al LLM.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (`seq=256`, 2 shards) | QCS6490 DragonWing | W8A16 | 372.8 MB | 228.78 ms (4.37 emb/s) | cos 0.9921 |

La paridad coseno de 0.9921 frente al modelo original indica una perdida de precision pequena tras la cuantizacion W8A16. No se han publicado resultados de benchmarks estandar (MMLU, GLUE, MTEB) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm con Hexagon NPU, probado en QCS6490 DragonWing (HTP v68).
- VRAM/RAM: el binario ocupa 372.8 MB en 2 shards; requiere memoria suficiente para cargar ambos shards y las activaciones en la NPU.
- No esta pensado para GPU (A100, H100, RTX 4090) ni para ejecucion en CPU convencional; el formato es especifico de QNN.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con script de ejemplo `run_bge_m3_qc.py` incluido en el repo.
- Latencia medida: 228.78 ms por inferencia de 256 tokens, equivalente a 4.37 embeddings por segundo en QCS6490.
- No cabe en GPU consumer en el sentido habitual porque el artefacto no es un checkpoint estandar de PyTorch/safetensors, sino binarios QNN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/all-roberta-large-v1-QC | ~355M (RoBERTa-large) | 256 tokens | QNN (W8A16) | Apache-2.0 | Hugging Face, 0 descargas |
| sentence-transformers/all-roberta-large-v1 | ~355M | 512 tokens (original) | PyTorch/safetensors | Apache-2.0 | Hugging Face, muy popular |
| sentence-transformers/all-MiniLM-L6-v2 | ~22M | 256 tokens | PyTorch/ONNX | Apache-2.0 | Hugging Face, muy popular |
| BAAI/bge-m3 | ~568M | 8192 tokens | PyTorch/safetensors | MIT | Hugging Face, popular |

La ventaja diferencial de esta variante es la ejecucion en NPU Qualcomm con cuantizacion W8A16; el modelo base ofrece mayor contexto (512 tokens) y ejecucion en GPU/CPU, mientras que MiniLM es mucho mas ligero pero de menor calidad de embedding. No se dispone de comparativas de rendimiento MTEB en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para corpus en castellano u otros idiomas.
- Contexto limitado a 256 tokens; textos mas largos deben truncarse o dividirse en fragmentos.
- No es un modelo generativo: no produce texto, solo embeddings.
- La cuantizacion W8A16 introduce una perdida de paridad coseno de ~0.008 frente al modelo original (cos 0.9921); puede afectar a tareas de recuperacion muy sensibles.
- El artefacto es especifico de QNN/Hexagon: no se puede cargar con `transformers` ni con llama.cpp/Ollama/vLLM de forma directa.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- 0 descargas y 0 likes: ecosistema de usuarios muy reducido, lo que implica menos validacion comunitaria y soporte.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio por si incluye atribuciones adicionales.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero los embeddings pueden producir falsos positivos en similitud si los textos son muy cortos o ambiguos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/all-roberta-large-v1-QC
- Modelo base: https://huggingface.co/sentence-transformers/all-roberta-large-v1
- Repositorio de assets/scripts del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks: BENCHMARKS.md (referenciado en la model card, dentro del repo de Hugging Face)
- Documentacion de onnxruntime-qnn: no disponible en la informacion proporcionada
