# Xylolabs/Qwen3-8B-QC

## Resumen

Qwen3-8B-QC es una version cuantizada de Qwen/Qwen3-8B empaquetada como context binaries de QNN para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime QNN. El modelo lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y mantiene la licencia Apache-2.0 del modelo base.

El paquete esta pensado para desplegar un decoder de 36 capas con atencion GQA (grouped-query attention) en hardware con Hexagon HTP, tipicamente plataformas como QCS6490 DragonWing, con pesos en W4A16, cache KV en UINT8 y una longitud de contexto fija de 1024 tokens. No es un checkpoint estandar de transformers: se distribuye como artefactos ONNX/QNN que se cargan con `onnxruntime-qnn`, lo que lo hace relevante para inferencia en el borde (edge) sobre SoC con acelerador neuronal en lugar de GPU.

El repo ocupa 9.2 GB y acumula unas 299 descargas y 0 likes desde su creacion en diciembre de 2026. El modelo base Qwen3-8B soporta generacion de texto y modos de razonamiento con etiquetas think, aunque la cuantizacion y el contexto reducido condicionan su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 36 capas con GQA (heredada de Qwen3-8B), empaquetada como context binaries QNN |
| Parametros totales | Aproximadamente 8B (modelo base Qwen3-8B); no se detalla en la informacion disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), cache KV en UINT8 |
| Idiomas soportados | Ingles, chino, coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | Context binaries QNN / ONNX (ejecutados con `onnxruntime-qnn`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B es un decoder transformer de 36 capas con atencion GQA; en esta publicacion se ha transformado a grafos ONNX y compilado como context binaries para la NPU Hexagon, con cuantizacion de pesos a 4 bits y activaciones a 16 bits (W4A16). La cache KV se almacena en UINT8 para reducir huella en memoria. La ventana de contexto queda limitada a 1024 tokens en esta configuracion.

No se proporciona informacion sobre el detalle del entrenamiento del modelo base en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO ni fases de razonamiento). El artefacto distribuido es unicamente una reempaquetacion cuantizada, no un modelo entrenado especificamente para Hexagon. El repositorio incluye scripts `run_qnn_llm.py` y `qnn_multipd.py`, que fueron reemplazados el 2026-12-29 sin cambios en los pesos.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y coreano.
- Decoder de 36 capas con atencion GQA, apto para tareas generales de chat y generacion.
- Hereda las capacidades del Qwen3-8B base, incluyendo modo de razonamiento (las etiquetas think del modelo base aplican segun el prompt, si bien la cuantizacion puede degradar la fidelidad).
- No se documenta soporte de tool calling, function calling ni agentes en la informacion disponible.
- No se documenta soporte multimodal (vision, audio) en la informacion disponible.
- Ejecucion en NPU Hexagon mediante ONNX Runtime QNN, con binarios de pesos separados para distintos modos de atencion (`AR=1` y `AR=64`).

## Casos de uso

- Inferencia en el borde sobre plataformas Qualcomm: ejecutar un modelo de 8B en QCS6490 DragonWing u otros SoC con Hexagon HTP, donde no hay GPU integrada con VRAM dedicada. Adecuado porque el paquete ya incluye los context binaries QNN y el script `run_qnn_llm.py`.
- Aplicaciones embebidas de asistente local en ingles, chino o coreano: generacion de respuestas cortas en dispositivos con contexto acotado (1024 tokens), por ejemplo un asistente de voz o de texto en un terminal industrial.
- Prototipado y evaluacion de cuantizacion W4A16 en Hexagon: el repo incluye `BENCHMARKS.md` y los scripts de ejecucion para comparar modos `AR=1` y `AR=64` y medir `pp128` y `tg32` en el SoC de destino.
- Integracion con el modelo zoo de Xylolabs: seguir la guia de ejecucion de Model Zoo para desplegar el modelo en nuevos boards y validar precision frente al modelo base.
- Asistente de documentacion o clasificacion en un dispositivo sin acceso a red: el modelo cabe en 530 MB de RSS en la configuracion medida, lo que permite ejecutarlo en memoria reducida.
- Experimentacion academica sobre privacidad en el borde: mantener las conversaciones en el dispositivo sin salida a servidores externos, con un modelo abierto bajo Apache-2.0.

## Benchmarks y rendimiento

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
|---|---:|---:|---:|---:|---:|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 4.27 GB / 3.66 GB | 57.12 | 2.54 | 530 MB / 52.0 °C |

Mediciones en modo `burst` de Hexagon HTP v68 con `ctx_len=1024`. No se publican resultados de MMLU, HumanEval, GSM8K ni otras evaluaciones de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: no aplica; el modelo se ejecuta en la NPU Hexagon y comparte memoria del SoC. Tamanos de binario medidos: 4.27 GB (`AR=1`) y 3.66 GB (`AR=64`); RSS de 530 MB en ejecucion.
- GPU recomendadas: no aplica; el paquete es especifico para QNN/Hexagon. No se documenta ejecucion en A100, H100, RTX 4090 u otras GPU.
- Compatibilidad con GPU de consumo: no disponible; el artefacto no es un GGUF ni un checkpoint estandar, por lo que no se puede usar directamente con llama.cpp, Ollama ni vLLM.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` + `fastrpc` (1.0.7 en el board), con `sudo apt install fastrpc-dev`. Scripts `run_qnn_llm.py` y `qnn_multipd.py`.
- Latencia y throughput: en QCS6490 DragonWing, `pp128` = 57.12 tokens/s y `tg32` = 2.54 tokens/s, con temperatura de 52.0 °C en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Destino |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3-8B-QC | ~8B | 1024 | ONNX/QNN | Apache-2.0 | NPU Hexagon |
| Qwen/Qwen3-8B | 8B | mayor que 1024 (modelo base) | safetensors | Apache-2.0 | GPU/CPU |
| Modelos Qwen3-8B en GGUF | 8B | heredado del base | GGUF | Apache-2.0 | CPU/GPU |

La comparativa con otras cuantizaciones QNN equivalentes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, lo que restringe tareas que requieran conversaciones largas o documentos extensos.
- La cuantizacion W4A16 y la cache KV UINT8 pueden degradar la calidad respecto a Qwen3-8B en precision completa; no se han publicado metricas de calidad en la informacion disponible.
- Idiomas soportados explicitamente: ingles, chino y coreano; no se garantiza el rendimiento en castellano.
- Ligado a hardware Qualcomm Hexagon: no es portable a GPU estandar y depende de versiones concretas de `onnxruntime-qnn` y `fastrpc`.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm, segun el propio aviso del autor.
- Riesgo de alucinacion y sesgos heradados del modelo base; no se documentan estudios al respecto en la informacion disponible.
- Uso comercial permitido bajo Apache-2.0, con la obligacion de conservar el aviso de licencia y NOTICE.
- El repositorio ocupa 9.2 GB y distribuye binarios por variante de atencion; hay que seleccionar el correcto para el SoC de destino.

## Enlaces

- [Modelo en Hugging Face: Xylolabs/Qwen3-8B-QC](https://huggingface.co/Xylolabs/Qwen3-8B-QC)
- [Modelo base: Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218)
- [Guia de ejecucion en Model Zoo](https://modelzoo.xylolabs.com/m/qwen3-8b-qc/)
- [Repositorio XylolabsInc/npu-benchmarks](https://github.com/XylolabsInc/npu-benchmarks)
- [Repositorio XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
