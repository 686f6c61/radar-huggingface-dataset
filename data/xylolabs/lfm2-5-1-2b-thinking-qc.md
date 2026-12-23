# Xylolabs/LFM2.5-1.2B-Thinking-QC

## Resumen

LFM2.5-1.2B-Thinking-QC es una cuantizacion del modelo LiquidAI/LFM2.5-1.2B-Thinking publicada por Xylolabs, orientada especificamente a la NPU Hexagon de Qualcomm. Se distribuye como context binaries QNN (ONNX Runtime con el execution provider `onnxruntime-qnn`) en precision W4A16 con KV cache en UINT8 y una longitud de contexto de 1024 tokens.

El modelo base es un decoder hibrido de razonamiento de 16 capas y 1.2B parametros de LiquidAI, con capacidad de modo "thinking" (etiquetas think) y soporte multilingue para ingles, coreano, chino, japones y otros idiomas. Esta variante no es un checkpoint de pesos en safetensors ni GGUF: es un paquete de binarios precompilados para el Hexagon Tensor Processor, pensado para ejecucion local en dispositivos con SoC Qualcomm.

Su relevancia radica en que permite ejecutar un modelo de razonamiento de 1.2B en hardware movil o embebido sin GPU dedicada, con un consumo de memoria RSS de 126 MB y un throughput medido de 19.33 tokens/s en generacion en un QCS6490 DragonWing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder hibrido de 16 capas con razonamiento (etiquetas think); arquitectura detallada del modelo base no disponible en la informacion proporcionada |
| Parametros totales | 1.2B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 con KV cache UINT8 |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN EP); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base LFM2.5-1.2B-Thinking es un decoder de 16 capas con modo de razonamiento explicito (etiquetas think), desarrollado por LiquidAI. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

La variante QC realizada por Xylolabs consiste en la compilacion y cuantizacion de los pesos a W4A16 (pesos de 4 bits, activaciones de 16 bits) con KV cache en UINT8, empaquetados como context binaries QNN para el Hexagon HTP v68 de Qualcomm. Se ofrecen dos variantes de binario segun el tamano de batch autoregresivo: `AR=1` (658 MB) y `AR=64` (526 MB). El modelo se ejecuta en modo `burst` sobre la NPU.

## Capacidades

- Generacion de texto en ingles, coreano, chino, japones y otros idiomas multilingues.
- Modo de razonamiento con etiquetas think, heredado del modelo base Thinking.
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime con el execution provider QNN.
- Inferencia local en dispositivos con SoC Qualcomm (QCS6490 DragonWing verificado).
- Soporte de dos configuraciones de batch autoregresivo (`AR=1` y `AR=64`).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes locales en dispositivos moviles o embebidos: el modelo cabe en 126 MB de RSS y se ejecuta en la NPU Hexagon de un QCS6490, lo que permite integrar generacion de texto y razonamiento en dispositivos sin GPU dedicada.
- Aplicaciones de borde con requisitos de privacidad: al ejecutarse localmente en la NPU del dispositivo, los datos no salen del hardware, adecuado para escenarios con datos sensibles.
- Chatbots multilingues en ingles, coreano, chino y japones: el modelo base soporta estos idiomas, util para productos dirigidos a mercados asiaticos y angloparlantes.
- Prototipado de razonamiento en hardware Qualcomm: los binarios QNN permiten validar flujos de inferencia con modo thinking en plataformas DragonWing antes de desplegar en produccion.
- Procesamiento de texto en tiempo real con latencia controlada: con 456.47 tokens/s en prefill (`pp128`) y 19.33 tokens/s en generacion (`tg32`), es adecuado para respuestas cortas interactivas.
- Integracion en pipelines ONNX Runtime existentes: al usar `onnxruntime-qnn`, se puede encajar en aplicaciones que ya utilizan ONNX Runtime para despliegue en dispositivos Qualcomm.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 658 MB / 526 MB | 456.47 | 19.33 | 126 MB / 51.9 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (verificado en QCS6490 DragonWing). No se documenta ejecucion en GPU ni CPU.
- Memoria: RSS de 126 MB durante la inferencia; tamano de binario de 658 MB (`AR=1`) o 526 MB (`AR=64`).
- No cabe en GPU consumer (RTX 4090, etc.) porque el formato es un context binary QNN para NPU Hexagon, no un checkpoint estandar.
- Despliegue: ONNX Runtime con `onnxruntime-qnn`, junto con `numpy`, `tokenizers<1` y `huggingface-hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 456.47 tokens/s en prefill (`pp128`) y 19.33 tokens/s en generacion (`tg32`) en QCS6490 DragonWing.
- Temperatura observada: 51.9 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking-QC (este) | 1.2B | 1024 | Binarios QNN (W4A16, KV UINT8) | lfm1.0 | NPU Qualcomm Hexagon |
| LiquidAI/LFM2.5-1.2B-Thinking (base) | 1.2B | no disponible | Pesos estandar (no disponible en detalle) | lfm1.0 | GPU/CPU generico |
| Otras cuantizaciones QNN de modelos ~1B | no disponible | no disponible | Binarios QNN | variable | NPU Qualcomm Hexagon |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, insuficiente para tareas que requieran ventanas largas.
- Formato especifico para NPU Qualcomm Hexagon: no es portable a GPU, CPU ni otras NPUs sin recompilacion.
- Riesgo de alucinacion inherente a modelos de 1.2B; el modo thinking puede mitigarlo parcialmente pero no lo elimina.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- Licencia lfm1.0 (LFM Open License v1.0): revisar las restricciones de uso comercial en el archivo LICENSE y NOTICE antes de desplegar en produccion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated.
- Solo se ha verificado en QCS6490 DragonWing; el rendimiento en otros SoC Qualcomm no esta documentado.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Thinking-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/lfm2.5-1.2b-thinking-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
