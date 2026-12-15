# Xylolabs/bge-reranker-large-QC

## Resumen

Xylolabs/bge-reranker-large-QC es una version cuantizada y empaquetada para la NPU Hexagon de Qualcomm del modelo BAAI/bge-reranker-large, un cross-encoder de 24 capas disenado para tareas de re-ranking de texto (pipeline `text-ranking`). El modelo original, desarrollado por el Beijing Academy of Artificial Intelligence (BAAI), puntua pares consulta-documento para ordenar resultados de recuperacion en sistemas RAG y motores de busqueda. Esta variante ha sido convertida a binarios de contexto QNN para ejecutarse sobre la NPU Hexagon (HTP v68) mediante `onnxruntime-qnn`.

El interes de esta ficha reside en que demuestra la viabilidad de ejecutar un re-ranker de calidad en hardware de borde con aceleracion NPU, algo relevante para despliegues on-device con restricciones de latencia y consumo. La cuantizacion W8A16 y el particionado en dos shards permiten un tamano binario de 373,9 MB y una latencia de 225,9 ms (4,43 pares por segundo) en un QCS6490 DragonWing, con una paridad de 0,9996 frente al modelo original en pruebas EN/KO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer de 24 capas (base: BAAI/bge-reranker-large) |
| Parametros totales | No disponible en la informacion proporcionada (modelo base: BAAI/bge-reranker-large) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`seq_len=256`) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (2 shards, 373,9 MB) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de 24 capas derivado de BAAI/bge-reranker-large. A diferencia de un bi-encoder que genera embeddings independientes de consulta y documento, un cross-encoder procesa conjuntamente el par (consulta, documento) y produce una puntuacion de relevancia, lo que ofrece mayor precision a costa de mayor coste computacional por par. La longitud de secuencia fijada en esta version es de 256 tokens.

La variante QC no aporta entrenamiento nuevo: es una conversion del checkpoint original (`55611d7bca2a`) a formato QNN con cuantizacion W8A16, dividida en dos shards para su despliegue en la NPU Hexagon. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Re-ranking de pares consulta-documento mediante puntuacion de relevancia (cross-encoder).
- Ordenacion de resultados de recuperacion en pipelines RAG y motores de busqueda.
- Soporte multilingue, con enfasis en ingles y chino.
- Ejecucion acelerada en NPU Qualcomm Hexagon (HTP v68) via `onnxruntime-qnn`.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Re-ranking en pipelines RAG on-device: el modelo puntua los documentos recuperados por un retriever y reordena los resultados antes de pasarlos al LLM generador, ejecutandose en la NPU del dispositivo con una latencia de 225,9 ms por lote de dos shards.
- Busqueda semantica en dispositivos de borde: en escenarios sin conectividad o con requisitos de privacidad, el re-ranker puede ejecutarse localmente en un QCS6490 para ordenar resultados de busqueda sin enviar datos a la nube.
- Asistentes de atencion al cliente embebidos: al reordenar respuestas candidatas de una base de conocimiento, mejora la precision de las respuestas finales en sistemas con recursos limitados.
- Sistemas de recomendacion de contenido textual: puntuacion de relevancia entre la consulta del usuario y un catalogo de articulos o documentos para ordenar la presentacion.
- Filtrado de contexto en aplicaciones moviles de lectura: seleccion de los parrafos mas relevantes de un documento largo antes de mostrarlos o resumirlos.
- Evaluacion de calidad de recuperacion en entornos de desarrollo: uso como componente de validacion para medir y comparar la relevancia de distintos retrievers en pruebas locales.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Reranker (2 shards) | QCS6490 DragonWing | W8A16 | 373,9 MB | 225,9 ms (4,43 pares/s) | 0,9996 vs 0,0001 EN/KO |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM/RAM estimada: el binario cuantizado ocupa 373,9 MB (2 shards en W8A16); el repo completo pesa 0,9 GB.
- GPU recomendadas: no aplica; el modelo esta orientado a NPU Qualcomm Hexagon (HTP v68). No se han documentado ejecuciones en GPU.
- Compatibilidad con GPU consumer: no disponible; el formato QNN no es directamente ejecutable en GPUs NVIDIA/AMD.
- Opciones de despliegue: `onnxruntime` junto con `onnxruntime-qnn` para la ejecucion en NPU; el script `run_bge_reranker_qc.py` incluido en el repo permite ejecutar y medir el rendimiento (`--bench`).
- Latencia y throughput: 225,9 ms y 4,43 pares por segundo en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/bge-reranker-large-QC | No disponible | 256 tokens | QNN (2 shards, W8A16) | MIT | NPU Hexagon (QCS6490) |
| BAAI/bge-reranker-large | No disponible en la informacion | No disponible | PyTorch/safetensors (original) | MIT | GPU/CPU |
| BAAI/bge-reranker-base | No disponible en la informacion | No disponible | PyTorch/safetensors | MIT | GPU/CPU |

No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La longitud de contexto esta limitada a 256 tokens, lo que restringe el tamano de los pares consulta-documento que pueden evaluarse.
- Al ser una cuantizacion W8A16, existe una perdida minima de precision frente al modelo original (paridad de 0,9996 en las pruebas EN/KO reportadas).
- El formato QNN limita el despliegue a hardware Qualcomm Hexagon; no es portable a GPUs ni a CPUs sin reconversion.
- No es un modelo generativo: no puede usarse para tareas de generacion de texto, razonamiento o agentes.
- Riesgo de sesgos heredados del modelo base BAAI/bge-reranker-large, no documentados en la informacion disponible.
- La licencia MIT permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Qualcomm Incorporated.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/bge-reranker-large-QC
- Modelo base: https://huggingface.co/BAAI/bge-reranker-large
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks: BENCHMARKS.md (en el repositorio del modelo)
- Archivo de licencia: NOTICE (en el repositorio del modelo)
