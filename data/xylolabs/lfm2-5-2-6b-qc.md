# Xylolabs/LFM2.5-2.6B-QC

## Resumen

LFM2.5-2.6B-QC es una distribucion cuantizada del modelo LiquidAI/LFM2.5-2.6B publicada por Xylolabs en formato de contextos binarios QNN para la NPU Qualcomm Hexagon. No es un modelo nuevo, sino una conversion del checkpoint original a ONNX Runtime con el backend `onnxruntime-qnn`, pensada para ejecutar inferencia local sobre aceleradores Hexagon HTP (por ejemplo, QCS6490 DragonWing con HTP v68).

El modelo subyacente es un decoder hibrido de 30 capas que combina convolucion corta y atencion GQA, con cuantizacion W4A16 y KV cache en UINT8. La distribucion fija `ctx_len=1024`, lo que limita la ventana de contexto a 1024 tokens en esta variante. Su relevancia radica en que permite desplegar un LLM de ~2.6B parametros en hardware de borde Qualcomm con un footprint de memoria muy reducido (binarios de 1.49 GB con AR=1 y 1.23 GB con AR=64).

El repo ocupa 3.3 GB, soporta ingles, coreano, chino, japones y multilingue, y se distribuye bajo la LFM Open License v1.0. La model card incluye benchmarks medidos en QCS6490 que reportan 238.74 tokens/s en prefill (`pp128`) y 9.60 tokens/s en generacion (`tg32`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder hibrido de 30 capas (convolucion corta + atencion GQA) |
| Parametros totales | 2.6B (modelo base LFM2.5-2.6B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en esta variante QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | LFM Open License v1.0 (`lfm1.0`, etiqueta `license: other`) |
| Formato de pesos | ONNX / QNN context binaries (via `onnxruntime-qnn`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un decoder de 30 capas que alterna o combina convolucion corta con atencion de grupo de consultas (GQA). Este diseno hibrido reduce el coste de atencion frente a un transformer puramente atencional y encaja bien con aceleradores de borde. La variante QC mantiene esa estructura, pero la compila a contextos binarios QNN para Hexagon HTP y aplica cuantizacion W4A16 con KV cache en UINT8.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. Tampoco se documentan innovaciones de decodificacion especulativa en esta variante. El checkpoint base referenciado corresponde al commit `7141b56cd465` de LiquidAI/LFM2.5-2.6B.

## Capacidades

- Generacion de texto autoregresiva en ingles, coreano, chino, japones y multilingue.
- Razonamiento y generacion de codigo heredados del modelo base LFM2.5-2.6B (no se detallan capacidades especificas en la model card).
- Ejecucion en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`, con modos `AR=1` y `AR=64`.
- Inferencia local de borde con bajo consumo de memoria (RSS de 237 MB medido en QCS6490).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistentes locales en dispositivos de borde con NPU Qualcomm: el modelo se ejecuta via `onnxruntime-qnn` sobre Hexagon HTP, con 237 MB de RSS, lo que permite integrarlo en dispositivos con memoria limitada.
- Generacion de texto en ingles y lenguas asiaticas (ko, zh, ja): util para interfaces multilingues en hardware embebido donde no hay conectividad a la nube.
- Prototipado de pipelines QNN: el repo incluye `run_lfm25_qc.py` y enlaces a `npu-benchmarks`, lo que facilita validar el flujo de compilacion y despliegue en HTP v68.
- Evaluacion de rendimiento en plataformas DragonWing: los benchmarks publicados (pp128 238.74 tok/s, tg32 9.60 tok/s) sirven como referencia para comparar configuraciones de cuantizacion y modos AR.
- Aplicaciones de contexto corto: con `ctx_len=1024`, encaja en tareas de respuesta unica, clasificacion o resumen de fragmentos breves.
- Integracion en demos y pruebas de concepto de IA en el borde: al ser un proyecto comunitario con script de ejecucion incluido, es adecuado para validar la viabilidad de LLM en NPU antes de pasar a produccion.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1.49 GB / 1.23 GB | 238.74 | 9.60 | 237 MB / 53.5 °C |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante cuantizada.

## Requisitos de hardware

- VRAM/RAM: binarios QNN de 1.49 GB (AR=1) y 1.23 GB (AR=64); RSS medido de 237 MB en QCS6490.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing). No se documenta soporte para GPU NVIDIA, AMD ni Apple.
- No cabe en GPU consumer estandar porque el formato es especifico de QNN/Hexagon; para ejecucion en GPU habria que usar el modelo base LiquidAI/LFM2.5-2.6B en otro formato.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_lfm25_qc.py` incluido en el repo.
- Latencia y throughput: 238.74 tokens/s en prefill (`pp128`) y 9.60 tokens/s en generacion (`tg32`) en QCS6490 con modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-2.6B-QC | 2.6B | 1024 | ONNX/QNN (Hexagon) | LFM Open License v1.0 | Hugging Face (52 descargas) |
| LiquidAI/LFM2.5-2.6B | 2.6B | no disponible en esta ficha | safetensors (modelo base) | LFM Open License v1.0 | Hugging Face |
| Otras variantes cuantizadas del mismo base | 2.6B | no disponible | no disponible | LFM Open License v1.0 | no disponible |

La comparativa se limita al modelo base y a esta variante; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto fija de 1024 tokens: insuficiente para conversaciones largas o documentos extensos.
- Formato exclusivo para NPU Qualcomm Hexagon: no es portable a GPU o CPU sin reconvertir el modelo base.
- Cuantizacion W4A16 y KV en UINT8: puede degradar la calidad respecto al checkpoint original en tareas sensibles a precision.
- Licencia LFM Open License v1.0: es necesario revisar `NOTICE` y los terminos de la licencia antes de uso comercial.
- Proyecto comunitario no afiliado a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- Solo 52 descargas y 0 likes en el momento de la consulta: ecosistema y soporte limitados.
- Riesgo de alucinacion inherente a modelos de 2.6B; no se documentan mitigaciones especificas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-2.6B-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B/tree/7141b56cd4650af95c7c7b86983443aed050c96a
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/lfm2.5-2.6b-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
