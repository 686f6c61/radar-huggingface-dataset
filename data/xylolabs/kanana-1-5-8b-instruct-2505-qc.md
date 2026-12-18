# Xylolabs/kanana-1.5-8b-instruct-2505-QC

## Resumen

kanana-1.5-8b-instruct-2505-QC es una distribucion cuantizada del modelo kakaocorp/kanana-1.5-8b-instruct-2505, publicada por Xylolabs, que empaqueta el modelo como context binaries de QNN para ejecutarse en la NPU Hexagon de Qualcomm. El modelo base es un decoder de 32 capas con atencion GQA y 8.000 millones de parametros, orientado a generacion de texto en coreano e ingles, con licencia Apache-2.0.

La relevancia de esta variante es de despliegue: permite ejecutar un LLM de 8B en hardware Qualcomm (por ejemplo, QCS6490 DragonWing con Hexagon HTP v68) mediante onnxruntime-qnn, con pesos en W4A16, KV cache en UINT8 y una longitud de contexto de 1024 tokens. El repositorio ocupa 8,9 GB e incluye binarios de 4,18 GB (AR=1) y 3,67 GB (AR=64).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 32 capas con atencion GQA (grupos de atencion por consulta) |
| Parametros totales | 8.000 millones (modelo base de 8B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache en UINT8 |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base es un decoder transformer de 32 capas con atencion GQA, disenado para tareas de generacion de texto en coreano e ingles. La variante QC no reentrena el modelo: cuantiza los pesos a W4A16 y la cache KV a UINT8, y los compila como context binaries de QNN para la NPU Hexagon de Qualcomm, ejecutables con onnxruntime-qnn.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base recibio RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones de decodificacion especulativa ni mecanismos de atencion lineal en esta variante.

## Capacidades

- Generacion de texto en coreano e ingles.
- Instrucciones conversacionales (variante instruct del modelo base).
- Razonamiento y generacion de codigo: no documentado en la informacion disponible para esta variante.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a coreano e ingles segun los metadatos.
- Capacidades especiales: ejecucion en NPU Qualcomm Hexagon con onnxruntime-qnn; no se documentan modos de razonamiento extendido ni vision/audio.

## Casos de uso

- Asistentes en coreano en dispositivos empotrados: el modelo puede gestionar conversaciones de generacion de texto en coreano sobre hardware Qualcomm con NPU Hexagon, aprovechando la cuantizacion W4A16 para reducir el consumo de memoria.
- Despliegue en dispositivos IoT y edge con QCS6490: con binarios de 3,67-4,18 GB y un consumo RSS de 580 MB en las pruebas del autor, es adecuado para placas DragonWing con recursos limitados.
- Traduccion y generacion bilingue coreano-ingles: cubre tareas de redaccion y traduccion entre ambos idiomas, que son los soportados por el modelo.
- Prototipado de inferencia en NPU: sirve para evaluar pipelines onnxruntime-qnn y comparar rendimiento entre modos AR=1 y AR=64 antes de pasar a produccion.
- Generacion de texto en entornos sin GPU: al ejecutarse en NPU Hexagon, permite inferencia local en dispositivos que no disponen de acelerador grafico dedicado.
- Sistemas de atencion al cliente con contexto corto: con ctx_len=1024 es viable para turnos breves de preguntas y respuestas en coreano o ingles.

## Benchmarks y rendimiento

Resultados medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 4,18 GB / 3,67 GB | 61,96 | 2,53 | 580 MB / 51,6 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria: los binarios QNN ocupan 4,18 GB (AR=1) y 3,67 GB (AR=64); el RSS medido en inferencia es de 580 MB.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing).
- Compatibilidad con GPU consumer: no disponible; los binarios QNN no estan pensados para GPUs NVIDIA/AMD.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn, numpy, tokenizers y huggingface-hub; script `run_qnn_llm.py` incluido en el repositorio.
- Latencia y throughput: 61,96 tokens/s en prefill (pp128) y 2,53 tokens/s en generacion (tg32) en QCS6490 DragonWing con modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kanana-1.5-8b-instruct-2505-QC | 8B | 1024 | QNN / ONNX | Apache-2.0 | Variante cuantizada para NPU Hexagon |
| kakaocorp/kanana-1.5-8b-instruct-2505 | 8B | no disponible | safetensors (modelo base) | Apache-2.0 | Modelo original sin cuantizar |
| Otros modelos de 8B para edge | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

## Limitaciones y advertencias

- Contexto muy limitado: 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo coreano e ingles: no hay soporte documentado para castellano ni otros idiomas.
- Rendimiento de generacion bajo: 2,53 tokens/s en tg32 en QCS6490, lo que limita su uso interactivo.
- Dependencia de hardware Qualcomm: los binarios QNN solo funcionan en NPU Hexagon compatibles; no son portables a GPU o CPU generica.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni de seguridad del modelo base.
- Sesgos: no se proporciona informacion sobre sesgos conocidos del modelo base.
- Licencia Apache-2.0: permite uso comercial, pero el proyecto es una iniciativa comunitaria no afiliada ni respaldada por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- La cuantizacion W4A16 puede degradar la calidad respecto al modelo base; no se publican metricas comparativas de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/kanana-1.5-8b-instruct-2505-QC
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505
- Revision del modelo base referenciada: https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505/tree/c963a5f4f6496c749f94064a20b33028b0db9f19
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (incluido en el repositorio de Hugging Face)
