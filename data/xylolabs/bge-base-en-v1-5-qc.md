# Xylolabs/bge-base-en-v1.5-QC

## Resumen

bge-base-en-v1.5-QC es una versión cuantizada en formato QNN (Qualcomm Neural Network) del modelo de embeddings de texto BAAI/bge-base-en-v1.5, publicada por Xylolabs. Se trata de un encoder BERT de 12 capas en inglés que produce representaciones vectoriales de 768 dimensiones mediante CLS pooling, con una longitud de secuencia fija de 256 tokens. El modelo está empaquetado como context binaries para la NPU Hexagon de Qualcomm (HTP v68) y se ejecuta a través de onnxruntime-qnn.

Su relevancia radica en que permite desplegar un modelo de embeddings ampliamente utilizado en dispositivos con aceleración NPU de Qualcomm (por ejemplo, plataformas Dragonwing como QCS6490) con cuantización W8A16, manteniendo una paridad de 0,9848 en similitud coseno frente a la versión FP32 original. El binario ocupa 126,6 MB y alcanza 70,8 ms por lote de 256 tokens (14,12 embeddings por segundo) en el hardware de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT de 12 capas (encoder transformer) para extracción de características |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len=256) |
| Tipos de cuantizacion | W8A16 (pesos de 8 bits, activaciones de 16 bits) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | QNN context binaries para Hexagon NPU, ejecutables con onnxruntime-qnn |

## Arquitectura y entrenamiento

El modelo base BAAI/bge-base-en-v1.5 es un encoder BERT de 12 capas que genera embeddings de 768 dimensiones mediante CLS pooling. Esta versión QC no reentrena el modelo: aplica cuantización W8A16 y lo compila a context binaries específicos para la NPU Hexagon de Qualcomm (HTP v68), ejecutables mediante el proveedor QNN de ONNX Runtime. La model card no detalla el proceso de calibración de la cuantización ni los datos de entrenamiento originales del modelo base.

La innovación técnica principal es el empaquetado para aceleración NPU en dispositivos edge, con una paridad de 0,9848 en similitud coseno respecto a la versión FP32 y un binario de 126,6 MB. El repositorio incluye un script de ejecución (`run_bge_en_qc.py`) con modo de benchmark.

## Capacidades

- Generación de embeddings de texto en inglés para tareas de recuperación y similitud semántica.
- Extracción de características (pipeline feature-extraction) con vectores de 768 dimensiones.
- Codificación de secuencias de hasta 256 tokens con CLS pooling.
- Ejecución acelerada en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de embeddings.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Búsqueda semántica en dispositivos edge: el modelo puede indexar y consultar documentos en inglés directamente en hardware con NPU Qualcomm, con 14,12 embeddings por segundo, lo que permite búsqueda local sin conexión en aplicaciones móviles o embebidas.
- Recuperación aumentada (RAG) en local: genera embeddings de chunks de hasta 256 tokens para alimentar un índice vectorial en un dispositivo Dragonwing, reduciendo la dependencia de la nube en entornos con privacidad estricta.
- Clasificación de textos por similitud: compara la similitud coseno entre el embedding de una consulta y prototipos de clase para tareas de enrutamiento o etiquetado en inglés.
- Deduplicación de contenido: calcula embeddings de registros o documentos para detectar duplicados o casi duplicados mediante umbrales de similitud coseno.
- Sistemas de recomendación basados en contenido: representa ítems y preferencias de usuario como vectores de 768 dimensiones para recuperar candidatos similares en el dispositivo.
- Filtrado y moderación de contenido: compara embeddings de mensajes contra vectores de referencia de categorías para señalar contenido relevante en pipelines de bajo consumo.

## Benchmarks y rendimiento

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| BGE-base (seq=256) | QCS6490 DragonWing (Hexagon HTP v68, modo burst) | W8A16 | 126,6 MB | 70,8 ms (14,12 emb/s) | 0,9848 cos vs FP32 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el binario ocupa 126,6 MB; el consumo de memoria en ejecución no está detallado en la información disponible.
- Hardware objetivo: NPU Hexagon de Qualcomm con HTP v68 (por ejemplo, QCS6490 DragonWing, modo burst).
- No está pensado para GPU convencionales (A100, H100, RTX 4090); el formato QNN es específico de Qualcomm.
- Despliegue: onnxruntime con el proveedor onnxruntime-qnn, más numpy, tokenizers y huggingface-hub para la descarga y ejecución del script incluido.
- Latencia y throughput medidos: 70,8 ms por lote de 256 tokens, equivalente a 14,12 embeddings por segundo en QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/bge-base-en-v1.5-QC | no disponible | 256 tokens | 0,9848 cos vs FP32; 14,12 emb/s en QCS6490 | MIT | Hugging Face (formato QNN) |
| BAAI/bge-base-en-v1.5 | no disponible | 512 tokens (modelo base) | Referencia FP32 del modelo base | MIT | Hugging Face |
| Otros modelos de embeddings en inglés (p. ej. familia BGE) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base original, ya que la información disponible no incluye datos de otros modelos comparables en formato QNN.

## Limitaciones y advertencias

- Solo admite inglés; no es adecuado para textos en castellano u otros idiomas.
- La longitud de secuencia está fijada en 256 tokens, inferior a la del modelo base (512), por lo que textos más largos deben truncarse o dividirse.
- La cuantización W8A16 introduce una pequeña pérdida de fidelidad (paridad de 0,9848 en similitud coseno frente a FP32).
- Es un modelo de embeddings, no de generación: no debe usarse para tareas de chat, razonamiento o generación de código.
- Depende de hardware Qualcomm Hexagon HTP v68; no es portable a GPU o CPU convencionales sin reconversión.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- La licencia MIT proviene del modelo base BAAI/bge-base-en-v1.5; debe consultarse el archivo NOTICE del repositorio.
- No se han publicado detalles sobre sesgos del modelo base ni sobre el proceso de calibración de la cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/bge-base-en-v1.5-QC
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Repositorio del proyecto (assets y referencia): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (incluido en el repositorio del modelo)
- Licencia y avisos: NOTICE (incluido en el repositorio del modelo)
