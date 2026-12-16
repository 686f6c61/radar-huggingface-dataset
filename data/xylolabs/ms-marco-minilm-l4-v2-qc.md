# Xylolabs/ms-marco-MiniLM-L4-v2-QC

## Resumen

ms-marco-MiniLM-L4-v2-QC es una version cuantizada y compilada del cross-encoder `cross-encoder/ms-marco-MiniLM-L4-v2` (commit `777b2f369bc1`), publicada por Xylolabs. Se trata de un reranker de 4 capas tipo MiniLM que puntua pares consulta-documento para reordenar resultados de recuperacion, empaquetado como binarios de contexto QNN para la NPU Hexagon de Qualcomm con una longitud de secuencia fija de 256 tokens.

El modelo resuelve la segunda fase del pipeline RAG (reranking de candidatos recuperados por un retriever) en dispositivos con acelerador Hexagon, evitando la inferencia en CPU o GPU. La cuantizacion W8A16 reduce el binario a 13,8 MB y permite 12,69 ms por par (78,79 pares/s) en un QCS6490 DragonWing en modo `burst`, con un error absoluto medio de logit de 0,28 en ingles respecto al modelo original.

Su relevancia radica en que demuestra reranking de calidad en NPU de bajo consumo, un escenario habitual en edge computing, moviles y dispositivos embebidos donde no hay GPU dedicada y el coste energetico importa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder MiniLM de 4 capas (transformer encoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len fija) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime QNN (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder MiniLM de 4 capas (`ms-marco-MiniLM-L4-v2`) entrenado sobre el dataset MS MARCO para la tarea de ranking de pasajes. La entrada es un par (consulta, documento) concatenado y la salida es un unico logit de relevancia, no una representacion vectorial; por eso se usa en reranking y no en recuperacion densa.

La variante QC no reentrena el modelo: toma los pesos del checkpoint `777b2f369bc1` y los compila a binarios de contexto QNN para la NPU Hexagon con cuantizacion W8A16 y `seq_len=256`. No se documentan detalles sobre datos de entrenamiento, numero de tokens, tecnicas de RLHF o innovaciones adicionales en la model card proporcionada.

## Capacidades

- Reranking de pares consulta-documento mediante cross-encoder, con salida de un logit de relevancia.
- Puntuacion de hasta 256 tokens por par, adecuada para pasajes cortos en pipelines RAG.
- Ejecucion en NPU Hexagon de Qualcomm mediante ONNX Runtime QNN (`onnxruntime-qnn`).
- Inferencia en modo `burst` sobre el HTP v68 del QCS6490.
- Soporte exclusivo de ingles.
- No soporta tool calling, agentes, generacion de texto, vision ni audio: es un modelo de ranking, no generativo.

## Casos de uso

- Reranking en pipelines RAG en dispositivos edge: tras recuperar candidatos con un retriever (BM25 o denso), el modelo reordena los top-k por relevancia en la NPU, reduciendo la latencia frente a CPU y mejorando la precision del contexto enviado al LLM.
- Busqueda documental en moviles y dispositivos embebidos: con 13,8 MB de binario y 12,69 ms por par, es viable integrarlo en aplicaciones Android con SoC Qualcomm para reordenar resultados localmente sin conexion.
- Asistentes de voz o texto en tiempo real: la latencia de 78,79 pares/s permite reordenar decenas de pasajes dentro del presupuesto de respuesta de un asistente conversacional.
- Sistemas de soporte tecnico con base de conocimiento: reordenar articulos y fragmentos de manuales antes de pasarlos a un modelo generativo, con contexto limitado a 256 tokens por par.
- Filtrado de resultados en buscadores internos: aplicar un segundo filtro sobre los top-50 de un indice para seleccionar los 5-10 mas relevantes en entornos con recursos limitados.
- Evaluacion offline de conjuntos de recuperacion: procesar pares consulta-documento en lote en un DragonWing para medir calidad de ranking en entornos de desarrollo sin GPU.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Reranker (`seq=256`) | QCS6490 DragonWing | W8A16 | 13,8 MB | 12,69 ms (78,79 pares/s) | EN logit MAE 0,28 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K o metricas de ranking como MRR/nDCG) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo corre en NPU Hexagon. El binario ocupa 13,8 MB.
- GPU recomendadas: no aplica; el paquete esta compilado para NPU Hexagon (HTP v68 en QCS6490). No se documenta soporte para GPU.
- Cabe en consumer GPU: no aplica; el formato QNN no esta pensado para GPU de consumo.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` con el script `run_bge_m3_qc.py` incluido en el repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un cross-encoder QNN).
- Latencia y throughput: 12,69 ms por par y 78,79 pares/s en QCS6490 DragonWing con `seq=256` y modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ms-marco-MiniLM-L4-v2-QC | no disponible (4 capas MiniLM) | 256 tokens | 12,69 ms/par en QCS6490, MAE 0,28 vs base | Apache-2.0 | Hugging Face, ONNX QNN |
| cross-encoder/ms-marco-MiniLM-L4-v2 (base) | no disponible (4 capas MiniLM) | 512 tokens (segun model card del base) | no disponible en la informacion | Apache-2.0 | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L6-v2 | no disponible (6 capas MiniLM) | 512 tokens | no disponible en la informacion | Apache-2.0 | Hugging Face |

La comparativa con otros rerankers cuantizados para NPU no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: no soporta consultas ni documentos en castellano u otros idiomas.
- Ventana fija de 256 tokens: los documentos mas largos deben truncarse, lo que puede degradar la precision en pasajes extensos.
- Perdida de paridad por cuantizacion: MAE de 0,28 en el logit respecto al modelo base en ingles; el orden relativo puede variar en pares con puntuaciones cercanas.
- Formato especifico de Qualcomm: los binarios QNN solo son utilizables en NPU Hexagon compatibles; no hay version GGUF ni safetensors en este repositorio.
- Licencia Apache-2.0 heredada del modelo base; se debe consultar el fichero NOTICE para atribuciones.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si el riesgo de puntuaciones erroneas en pares fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ms-marco-MiniLM-L4-v2-QC
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L4-v2/tree/777b2f369bc1
- Repositorio de assets y proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa en la informacion disponible)
- Fichero NOTICE: NOTICE (referenciado en la model card, sin URL directa en la informacion disponible)
