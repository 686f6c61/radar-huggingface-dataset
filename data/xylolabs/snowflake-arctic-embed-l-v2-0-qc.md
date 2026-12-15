# Xylolabs/snowflake-arctic-embed-l-v2.0-QC

## Resumen

Xylolabs/snowflake-arctic-embed-l-v2.0-QC es una cuantizacion a W8A16 del modelo de embeddings de texto Snowflake/snowflake-arctic-embed-l-v2.0, empaquetada como binarios de contexto QNN para ejecutarse sobre la NPU Hexagon de Qualcomm. El modelo base es un encoder XLM-RoBERTa de 24 capas con dimension oculta de 1024, pooling por token CLS y una longitud de secuencia de 256 tokens, orientado a extraccion de caracteristicas y recuperacion semantica multilingue.

La relevancia de esta publicacion reside en que traslada un encoder de embeddings de alto rendimiento a hardware de borde con aceleracion NPU, manteniendo una paridad de 0.9868 de similitud coseno frente al modelo en FP32. Segun la model card, en un QCS6490 DragonWing (Hexagon HTP v68, modo burst) el encoder procesa secuencias de 256 tokens en 226.6 ms, lo que equivale a 4.41 embeddings por segundo, con un binario de 372.8 MB.

El repositorio tiene un tamano total de 0.9 GB, se distribuye bajo licencia Apache-2.0 y esta pensado para integraciones con onnxruntime-qnn, no para inferencia generica en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa encoder, 24 capas, hidden=1024, pooling CLS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len del binario QNN) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para Hexagon NPU; libreria onnxruntime |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder de tipo XLM-RoBERTa con 24 capas y dimension oculta de 1024, entrenado para generar representaciones densas de texto mediante pooling del token CLS. La variante QC no reentrena el modelo: cuantiza los pesos a 8 bits y las activaciones a 16 bits (W8A16) y compila el grafo a binarios de contexto QNN dirigidos a la NPU Hexagon de Qualcomm.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste fino con RLHF o DPO, ya que se trata de una cuantizacion derivada del modelo de Snowflake. La innovacion tecnica principal es la compilacion a QNN con cuantizacion W8A16, que reduce el binario a 372.8 MB y mantiene una similitud coseno de 0.9868 respecto a FP32 en el hardware de referencia.

## Capacidades

- Generacion de embeddings de texto densos para busqueda semantica y recuperacion de informacion.
- Extraccion de caracteristicas (pipeline feature-extraction) con pooling CLS.
- Soporte multilingue declarado para ingles, coreano, chino, japones y otros idiomas.
- Ejecucion acelerada en NPU Hexagon mediante onnxruntime-qnn.
- No es un modelo generativo: no produce texto, codigo ni razonamiento.
- No dispone de tool calling, soporte de agentes ni modo de razonamiento extendido.
- No incluye capacidades de vision ni audio.

## Casos de uso

- Busqueda semantica en dispositivos de borde: el modelo genera embeddings de consultas y documentos localmente en la NPU Hexagon, lo que permite recuperacion offline sin enviar texto a la nube.
- Clasificacion y agrupamiento de textos multilingues: los vectores CLS de 1024 dimensiones sirven para clustering, deduplicacion y etiquetado en ingles, coreano, chino y japones.
- Sistemas RAG embebidos: integrado en pipelines de recuperacion en equipos con QCS6490 u otras plataformas Qualcomm, reduce la latencia y el consumo frente a ejecutar el encoder en CPU.
- Filtrado y moderacion de contenido en el dispositivo: comparando embeddings de mensajes contra prototipos precalculados se detectan categorias sin salir del terminal.
- Recomendacion de contenido: similitud coseno entre embeddings de articulos o productos para sugerencias en aplicaciones moviles o IoT.
- Deteccion de duplicados en ingesta documental: el encoder procesa lotes de 256 tokens a 4.41 embeddings por segundo en el hardware de referencia, suficiente para flujos de ingesta moderados en borde.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (seq=256) | QCS6490 DragonWing | W8A16 | 372.8 MB | 226.6 ms (4.41 emb/s) | 0.9868 cos vs FP32 |

No se han publicado resultados de benchmarks estandar (MTEB, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon de Qualcomm con soporte QNN, probado en QCS6490 DragonWing (Hexagon HTP v68).
- VRAM/RAM estimada: el binario ocupa 372.8 MB; el repo completo pesa 0.9 GB.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU Hexagon, no para CUDA ni ROCm.
- Compatibilidad con GPU de consumo: no disponible en el formato QNN distribuido.
- Despliegue: onnxruntime con onnxruntime-qnn, numpy, tokenizers y huggingface-hub; el script run_arctic_embed_qc.py incluye modo --bench.
- Latencia y throughput: 226.6 ms por embedding de 256 tokens y 4.41 embeddings por segundo en el QCS6490 de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/snowflake-arctic-embed-l-v2.0-QC | no disponible | 256 tokens | QNN (W8A16) | Apache-2.0 | Hugging Face |
| Snowflake/snowflake-arctic-embed-l-v2.0 | no disponible | no disponible en esta ficha | safetensors (modelo base) | Apache-2.0 | Hugging Face |
| Otros encoders multilingues de embeddings | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva esta cuantizacion; no se dispone de datos de benchmarks comparativos frente a otros encoders en la informacion proporcionada.

## Limitaciones y advertencias

- La longitud de contexto del binario QNN es de 256 tokens; textos mas largos requieren truncado o fragmentacion.
- La paridad de 0.9868 de similitud coseno frente a FP32 implica una perdida pequena pero no nula en la calidad de los embeddings.
- El formato QNN solo es ejecutable en NPU Hexagon de Qualcomm; no es portable a GPU NVIDIA, AMD ni CPU generica sin reconversion.
- No es un modelo generativo: no debe usarse para tareas de generacion, razonamiento ni codigo.
- La model card no documenta sesgos del modelo base ni evaluaciones de robustez; se heredan los sesgos del encoder XLM-RoBERTa original.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Snowflake y el archivo NOTICE incluido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/snowflake-arctic-embed-l-v2.0-QC
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-l-v2.0
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, dentro del repositorio)
- Aviso de licencia y marcas: NOTICE (referenciado en la model card, dentro del repositorio)
