# Xylolabs/bge-reranker-base-QC

## Resumen

bge-reranker-base-QC es una version cuantizada del reranker cross-encoder BAAI/bge-reranker-base, distribuida por Xylolabs en forma de context binaries de QNN para la NPU Hexagon de Qualcomm. El modelo original es un cross-encoder de 12 capas que puntua pares consulta-documento para reordenar resultados de recuperacion; esta variante lo convierte a un grafo ONNX ejecutable con onnxruntime-qnn en precision W8A16 y una longitud de secuencia fija de 256 tokens.

El problema que resuelve es el despliegue de reranking en dispositivos con acelerador Qualcomm (por ejemplo, la plataforma QCS6490 DragonWing con Hexagon HTP v68), donde no hay GPU dedicada y el modelo debe caber en memoria y ejecutarse con baja latencia. Segun la model card, el binario ocupa 127,2 MB y alcanza 70,6 ms por lote (14,16 pares por segundo) en modo burst, con una paridad de 0,9997 frente a la referencia.

Es relevante ahora porque permite integrar una etapa de reranking de calidad en pipelines RAG o busqueda semantica que corren en hardware edge con NPU, sin depender de servidores GPU. El repositorio ocupa 0,5 GB y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer de 12 capas (base: BAAI/bge-reranker-base) |
| Parametros totales | no disponible (el modelo base BGE-reranker-base tiene ~278 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len fijado en la exportacion) |
| Tipos de cuantizacion | W8A16 (pesos int8, activaciones int16) para QNN |
| Idiomas soportados | en, zh, multilingual |
| Licencia | MIT |
| Formato de pesos | Context binaries QNN para Hexagon NPU; runtime onnxruntime-qnn; repositorio de 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de 12 capas derivado de BAAI/bge-reranker-base, pensado para la tarea text-ranking: recibe un par (consulta, pasaje) y devuelve una puntuacion de relevancia. La variante QC no reentrena el modelo, sino que lo exporta y cuantiza a W8A16 para ejecutarse sobre la NPU Hexagon mediante el backend QNN de ONNX Runtime. La secuencia se fija en 256 tokens, lo que limita el coste computacional y hace viable la inferencia en dispositivos edge.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens, ni si el modelo base utilizo RLHF o DPO. La innovacion tecnica de esta release es la compilacion a context binaries QNN especificos para Hexagon HTP v68, con cuantizacion W8A16 y un binario de 127,2 MB que mantiene una paridad de 0,9997 respecto a la referencia en la plataforma QCS6490 DragonWing.

## Capacidades

- Reranking de pares consulta-documento (pipeline text-ranking).
- Puntuacion de relevancia para reordenar resultados de busqueda o recuperacion.
- Soporte multilingue segun los idiomas declarados: ingles, chino y multilingue.
- Ejecucion en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- Inferencia por lotes con una latencia medida de 70,6 ms para seq_len=256 (14,16 pares/s) en QCS6490 DragonWing.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Reranking en pipelines RAG en edge: el modelo reordena los documentos recuperados por un retriever antes de pasarlos a un LLM, ejecutandose en la NPU de un dispositivo Qualcomm sin GPU dedicada.
- Busqueda semantica en dispositivos moviles o embebidos: al caber en 127,2 MB y ejecutarse a 14,16 pares/s, es adecuado para reordenar resultados en aplicaciones locales con presupuesto de memoria reducido.
- Sistemas de atencion al cliente con recuperacion de conocimiento: se usa como segunda etapa de ranking sobre una base documental para mejorar la precision de las respuestas.
- Filtrado de candidatos en motores de busqueda internos: puntua pares consulta-pasaje para descartar resultados poco relevantes antes de la presentacion.
- Clasificacion de relevancia en pipelines de datos: asigna puntuaciones a pares para curar o priorizar contenidos en procesos automatizados.
- Evaluacion de calidad de recuperacion en entornos de desarrollo: permite medir y comparar recuperadores ejecutando el reranker localmente en hardware Qualcomm.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Reranker (seq=256) | QCS6490 DragonWing | W8A16 | 127,2 MB | 70,6 ms (14,16 pares/s) | 0,9997 vs 0,0037 EN |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, etc.) en la informacion disponible; los datos anteriores son de latencia y paridad numerica, no de metricas de tarea.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing); no se indica soporte para otras NPU o GPU en la informacion disponible.
- Memoria: el binario cuantizado ocupa 127,2 MB; el repositorio completo ocupa 0,5 GB.
- No cabe ni esta pensado para GPU consumer (RTX 4090, etc.); el formato es un context binary QNN, no un checkpoint estandar.
- Despliegue: onnxruntime con el paquete onnxruntime-qnn, mas numpy, tokenizers y huggingface-hub. El repositorio incluye el script run_bge_reranker_qc.py con opcion --bench.
- Latencia medida: 70,6 ms por lote de seq_len=256 en QCS6490 DragonWing, equivalente a 14,16 pares por segundo.
- No se dispone de datos de throughput en otros aceleradores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/bge-reranker-base-QC | no disponible (base ~278 M, no confirmado) | 256 tokens | Context binary QNN / Hexagon NPU | MIT | Hugging Face |
| BAAI/bge-reranker-base | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Pesos originales (no QNN) | MIT | Hugging Face |
| Otros rerankers cross-encoder | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se proporcionan datos de alternativas en la informacion disponible. Frente a BAAI/bge-reranker-base, la variante QC anade cuantizacion W8A16 y compilacion para NPU Hexagon, a cambio de fijar la secuencia en 256 tokens y restringir el despliegue a hardware Qualcomm.

## Limitaciones y advertencias

- La longitud de contexto esta fijada en 256 tokens; pares consulta-pasaje mas largos se truncaran.
- Es un modelo de ranking, no generativo: no produce texto ni soporta tool calling, agentes o razonamiento multi-paso.
- El despliegue requiere hardware Qualcomm Hexagon compatible y onnxruntime-qnn; no es portable a GPU o CPU sin reconversion.
- Los benchmarks publicados son de latencia y paridad numerica en QCS6490 DragonWing; no hay metricas de calidad de ranking en la informacion disponible.
- Riesgo de sesgos y alucinacion no evaluado en la informacion proporcionada; al ser un reranker, el riesgo se limita a puntuaciones de relevancia sesgadas segun los datos del modelo base.
- La licencia MIT proviene de BAAI/bge-reranker-base; el repositorio incluye un fichero NOTICE que conviene revisar.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/bge-reranker-base-QC
- Modelo base: https://huggingface.co/BAAI/bge-reranker-base
- Revision del modelo base citada: https://huggingface.co/BAAI/bge-reranker-base/tree/2cfc18c9415c912f9d8155881c133215df768a70
- BENCHMARKS.md (referenciado en la model card, ruta relativa del repositorio): https://huggingface.co/Xylolabs/bge-reranker-base-QC/blob/main/BENCHMARKS.md
- NOTICE (referenciado en la model card, ruta relativa del repositorio): https://huggingface.co/Xylolabs/bge-reranker-base-QC/blob/main/NOTICE
- Script de ejecucion (referenciado en la model card, ruta relativa del repositorio): https://huggingface.co/Xylolabs/bge-reranker-base-QC/blob/main/run_bge_reranker_qc.py
