# Xylolabs/bge-reranker-v2-m3-QC

## Resumen

`Xylolabs/bge-reranker-v2-m3-QC` es una versión cuantizada y empaquetada para NPU de Qualcomm del modelo `BAAI/bge-reranker-v2-m3`, un cross-encoder multilingüe de 24 capas destinado a la tarea de reranking de textos (pipeline `text-ranking`). Lo publica el usuario Xylolabs como proyecto comunitario independiente, no afiliado a Qualcomm, y distribuye los pesos como context binaries de QNN para la NPU Hexagon de Qualcomm, con cuantización W8A16 y una longitud de secuencia de 256 tokens.

El problema que resuelve es la segunda etapa de recuperación en pipelines RAG y búsqueda semántica: tras recuperar candidatos con un modelo bi-encoder, este reranker reordena los pares consulta-documento puntuando su relevancia con un cross-encoder completo. La versión QC permite ejecutar esa etapa en hardware móvil o embebido con NPU Hexagon, reduciendo la huella a binarios de 373,9 MB en dos shards y midiendo 224,3 ms por lote (4,46 pares/s) en un QCS6490 DragonWing en modo `burst`.

La relevancia actual del modelo reside en su orientación a despliegue en dispositivo (*on-device*): combina el respaldo multilingüe del modelo base de BAAI con un runtime específico (`onnxruntime-qnn`) para aceleración NPU, lo que lo hace interesante para aplicaciones móviles, automoción o edge computing donde no se puede depender de GPU en servidor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer, 24 capas (modelo base BAAI/bge-reranker-v2-m3) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`seq_len=256`) |
| Tipos de cuantización | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en, ko, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | QNN context binaries (2 shards, 373,9 MB en total); runtime `onnxruntime-qnn` |
| Tamaño del repositorio | 0,9 GB |
| Modelo base | BAAI/bge-reranker-v2-m3 (commit `953dc6f6f85a`) |
| Pipeline | text-ranking |
| Librería | onnxruntime |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de 24 capas derivado de `BAAI/bge-reranker-v2-m3`. A diferencia de un bi-encoder, procesa conjuntamente la consulta y el documento candidato en una única pasada para emitir una puntuación de relevancia, lo que mejora la precisión del ranking a costa de mayor coste computacional por par. La versión QC no modifica la arquitectura: cuantiza los pesos a W8A16 y los compila como context binaries de QNN para ejecutarse en la NPU Hexagon de Qualcomm (HTP v68 en el hardware de referencia).

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados, la composición de los datos ni si hubo etapas de ajuste como RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá de la cuantización W8A16 y el empaquetado en dos shards para QNN. La model card remite a un archivo `BENCHMARKS.md` para el desglose completo de precisión y detalles, pero su contenido no está incluido en la información disponible.

## Capacidades

- Reranking de pares consulta-documento mediante cross-encoder, orientado a la segunda etapa de pipelines de recuperación.
- Puntuación de relevancia multilingüe con soporte declarado para inglés, coreano, chino y multilingüe.
- Ejecución acelerada en NPU Qualcomm Hexagon mediante `onnxruntime-qnn` (context binaries QNN).
- Inferencia en dispositivo con huella reducida (373,9 MB en dos shards) y longitud de secuencia fija de 256 tokens.
- Integración con el ecosistema Hugging Face (`huggingface-hub` para descarga, `tokenizers` para tokenización).
- No se declaran capacidades de generación de texto, tool calling, agentes, visión ni audio: el pipeline es exclusivamente `text-ranking`.

## Casos de uso

- Reranking en pipelines RAG en dispositivo: tras recuperar candidatos con un bi-encoder, el modelo reordena los documentos por relevancia en hardware móvil o embebido con NPU Hexagon, evitando enviar consultas a un servidor.
- Búsqueda semántica en aplicaciones móviles: integrado en apps Android o Linux embebido con SoC Qualcomm, permite reordenar resultados localmente con latencias de ~224 ms por lote en QCS6490.
- Asistentes offline en automoción o IoT: en entornos sin conectividad fiable, el reranker filtra y ordena respuestas candidatas generadas por un LLM local antes de mostrarlas al usuario.
- Filtrado de documentos en edge computing: en gateways o dispositivos industriales con NPU Qualcomm, se usa para priorizar alertas o documentos relevantes antes de transmitirlos a la nube.
- Sistemas de recomendación de contenido multilingüe: puntúa pares consulta-elemento en inglés, coreano y chino en un mismo despliegue, útil para catálogos multilingües en dispositivos.
- Evaluación de calidad de recuperación en campo: al ejecutarse en el propio dispositivo, permite medir y depurar la relevancia de resultados sin depender de infraestructura de servidor.
- Prototipado de búsqueda híbrida en SoC Qualcomm: combinado con un bi-encoder también compilado para QNN, forma un pipeline completo de recuperación en dos etapas dentro del mismo dispositivo.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precisión | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Reranker (2 shards) | QCS6490 DragonWing | W8A16 | 373,9 MB | 224,3 ms (4,46 pares/s) | 0,9994 vs 0,0006 EN/KO |

La model card indica que el desglose completo de benchmarks y precisión está en `BENCHMARKS.md`, no incluido en la información disponible. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB u otros) para este modelo.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68 en el QCS6490 DragonWing de referencia); requiere `onnxruntime-qnn`.
- VRAM/RAM estimada: no disponible; el binario ocupa 373,9 MB en dos shards y el repositorio completo 0,9 GB.
- GPU recomendadas: no aplica; el modelo está empaquetado para NPU Hexagon, no para GPU convencional.
- Compatibilidad con GPU de consumo: no disponible; el formato QNN no está pensado para RTX 4090 ni GPUs de consumo.
- Opciones de despliegue: `onnxruntime` con `onnxruntime-qnn`, `huggingface-hub` para descarga y el script `run_bge_reranker_qc.py --bench` incluido en el repositorio.
- Latencia y throughput: 224,3 ms por lote y 4,46 pares/s en QCS6490 DragonWing con W8A16 y modo `burst`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/bge-reranker-v2-m3-QC | no disponible (24 capas) | 256 tokens | QNN context binaries, NPU Hexagon | Apache-2.0 | Hugging Face |
| BAAI/bge-reranker-v2-m3 | no disponible | no disponible | safetensors/ONNX (modelo base original) | Apache-2.0 | Hugging Face |
| Otros rerankers multilingües de la familia BGE | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y a su versión cuantizada; no se dispone de datos de otros rerankers comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: no aplica de forma directa al ser un reranker (no genera texto), pero la puntuación de relevancia puede ser imprecisa en dominios fuera de distribución.
- Limitación de contexto: `seq_len=256` tokens, insuficiente para documentos largos; los pares más extensos deben truncarse o dividirse.
- Restricción de hardware: los context binaries QNN solo se ejecutan en NPU Qualcomm Hexagon compatibles; no son portables a GPU ni a CPU sin conversión adicional.
- Licencia: Apache-2.0 heredada del modelo base; se recomienda revisar el archivo `NOTICE` del repositorio para obligaciones de atribución.
- Proyecto comunitario: no está afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Madurez: repositorio con 0 descargas y 1 like en el momento de la consulta; creado y actualizado el 2026-12-15, lo que sugiere un proyecto reciente y poco validado por la comunidad.
- Precisión: la cuantización W8A16 introduce una degradación respecto al modelo base; la model card reporta paridad de 0,9994 frente a 0,0006 EN/KO, pero no se detalla el método de medición en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/bge-reranker-v2-m3-QC
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3/tree/953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e
- Repositorio de assets y herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio de Hugging Face (no incluido en la información disponible)
- Aviso de licencia: `NOTICE` en el repositorio de Hugging Face (no incluido en la información disponible)
