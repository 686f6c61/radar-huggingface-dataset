# Xylolabs/gemma-4-12B-it-QC

## Resumen

`Xylolabs/gemma-4-12B-it-QC` es una cuantizacion especifica para NPU Qualcomm Hexagon del modelo `google/gemma-4-12B-it`, un modelo multimodal de 12B parametros de la familia Gemma 4 desarrollada por Google DeepMind. El modelo base procesa texto, imagen, audio y video de forma nativa (sin codificadores separados) y genera texto, con capacidades de razonamiento configurable.

El paquete distribuido por Xylolabs no contiene pesos en formato ONNX convencional, sino binarios de contexto QNN (`W4A16` en el decodificador, cache KV `UINT8` y cabecera LM `W8A16`) para ejecutarse en la NPU Hexagon de la placa QCS6490 DragonWing mediante `onnxruntime-qnn` y FastRPC. Este empaquetado es relevante porque demuestra inferencia de un modelo de 12B en un SoC de borde con unos 627 MB de RSS tras la carga en tiempo de ejecucion, a costa de una ventana de contexto limitada a `ctx_len=1024`.

El repositorio pesa 9.0 GB y esta pensado para despliegues en dispositivo (edge/mobile) con hardware Qualcomm, no para GPU de servidor. Su licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma 4), 48 capas, multimodal unificada sin codificadores externos |
| Parametros totales | 12B (modelo base google/gemma-4-12B-it) |
| Parametros activos | No disponible (variante densa; la familia Gemma 4 tambien incluye variantes MoE de otros tamanos) |
| Longitud de contexto | 256K tokens en el modelo base; 1024 tokens (`ctx_len=1024`) en estos binarios QNN |
| Tipos de cuantizacion | Decodificador W4A16, cabecera LM W8A16, cache KV UINT8 |
| Idiomas soportados | Ingles y coreano declarados en la model card; modelo base con soporte multilingue en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN (Qualcomm Hexagon NPU) para `onnxruntime-qnn`, con particionado en 16 binarios de pesos compartidos `AR=64`/`AR=1` y cabecera LM en 3 partes; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-12B-it` es un decoder transformer de 12B parametros de la familia Gemma 4. Gemma 4 incorpora razonamiento con modos de pensamiento configurables y multimodalidad nativa de texto, imagen, video y audio en los modelos E2B, E4B y 12B. Google describe estos modelos como "encoder-free": las modalidades se procesan sin codificadores separados, lo que reduce el coste de despliegue en dispositivos de consumo.

El paquete de Xylolabs no entrena el modelo, sino que parte de la revision `43c9d014b231` de `google/gemma-4-12B-it` y la particiona en 16 binarios de contexto con pesos compartidos (`AR=64` y `AR=1`) distribuidos en 5 dominios de proteccion FastRPC, con cuantizacion W4A16 para el decodificador y W8A16 para la cabecera LM, y cache KV en UINT8. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada; la model card enlaza un informe tecnico (`arxiv:2607.02770`) que no hemos podido consultar.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think) en el modelo base.
- Comprension de imagen con soporte de relacion de aspecto y resolucion variables (modelo base).
- Procesamiento de audio y video de forma nativa en el modelo base 12B, sin codificadores separados.
- Capacidades de programacion y resolucion de problemas matematicos atribuidas a la familia Gemma 4.
- Soporte multilingue amplio (mas de 140 idiomas en el modelo base; la model card de esta cuantizacion lista en, ko y multilingual).
- Capacidades de agente y codigo parcialmente referenciadas en la model card del base; no se detalla tool calling en el paquete QNN.
- Prompt de arranque rapido pensado para agentes de programacion, que autoguian la ejecucion en ONNX Runtime QNN.

## Casos de uso

- Asistentes en dispositivo para placas QCS6490 DragonWing: ejecucion local de un modelo de 12B en la NPU Hexagon sin GPU dedicada, con un consumo en tiempo de ejecucion de unos 627 MB de RSS y temperatura de 49.6 C.
- Prototipado de IA en el borde para investigacion de NPU: medir rendimiento real (31.06 tok/s de prefill, 1.16 tok/s de decodificado) en `pp128`/`tg32` con una ventana de 1024 tokens.
- Aplicaciones industriales o embebidas con requisitos de privacidad: el modelo corre localmente en el dispositivo, evitando el envio de texto a la nube.
- Evaluacion de cuantizacion W4A16 y W8A16 sobre hexagon: comparar calidad frente al modelo base en tareas de generacion de texto corto.
- Automatizacion de prompts breves en coreano o ingles que quepan en 1024 tokens, por ejemplo resumen de mensajes, clasificacion o extraccion de campos.
- Validacion de pipelines QNN con `onnxruntime-qnn`, FastRPC y dominios de proteccion, incluyendo el script `run_gemma4_qcs6490.py` y los prompts de verificacion del repositorio.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `pp128`/`tg32`, `ctx_len=1024`, 5 PD con pesos compartidos `AR=64`/`AR=1`):

| Hardware | Precision | Binarios (AR1+head) | Prefill (pp128) | Decode (tg32) | RSS / Temp |
| --- | --- | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W4A16 + W8 head | 6,899.2 MB | 31.06 tok/s | 1.16 tok/s | 627 MB / 49.6 C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 en la placa QCS6490 DragonWing; no esta orientado a GPU.
- VRAM equivalente: los binarios AR1 mas cabecera ocupan 6,899.2 MB en almacenamiento; el uso en tiempo de ejecucion es de 627 MB de RSS.
- No cabe estrictamente en el sentido de GPU consumer: no hay soporte declarado para RTX 4090, A100 o H100; esta construido para un SoC concreto.
- Software: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `huggingface-hub`; en la placa se requiere `fastrpc` 1.0.7 y `sudo apt install fastrpc-dev`.
- Despliegue: scripts `run_gemma4_qcs6490.py` y `qnn_multipd.py` incluidos en el repositorio; no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 31.06 tok/s en prefill (`pp128`) y 1.16 tok/s en decodificado (`tg32`), valores medidos en la placa de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-QC | 12B (cuantizado W4A16) | 1024 en QNN | QCS6490 Hexagon NPU | Apache 2.0 | Hugging Face, repo Xylolabs |
| google/gemma-4-12B-it | 12B | 256K | GPU/servidor, multimodal completa | Apache 2.0 | Hugging Face |
| Gemma 4 E4B | 4B | 128K | Dispositivos de consumo | Apache 2.0 | Hugging Face |

No se han identificado en la busqueda otros empaquetados QNN comparables para Hexagon; las alternativas son el modelo base sin cuantizar o los modelos mas pequenos de la familia (E2B, E4B) diseanados para dispositivos de consumo.

## Limitaciones y advertencias

- Ventana de contexto reducida a 1024 tokens en esta build, muy por debajo del maximo de 256K del modelo base; no apto para tareas que requieran razonamiento de contexto largo.
- Filas de `ctx_len` y `AR` son fijas; no hay informacion sobre configuraciones con mayor contexto en QNN.
- Destinado solo a Qualcomm Hexagon con `onnxruntime-qnn`; no funciona en GPU ni en la nube sin adaptacion.
- Riesgo de alucinacion heredado del modelo base y posiblemente amplificado por la cuantizacion W4A16/W8A16; no se publican metrics de calidad.
- Sesgos: no se describen en la informacion disponible; el modelo base de Google no detalla su composicion de entrenamiento en esta ficha.
- Idiomas listados en la model card limitados a en, ko y multilingual; no se garantiza calidad en castellano con esta cuantizacion.
- Licencia Apache 2.0 del modelo base; el aviso de marcas aclara que es un proyecto comunitario independiente y no esta afiliado a Qualcomm.
- Changelog del 2026-12-29: se reemplazaron scripts que podian colgar la placa; confirmar versiones actuales antes de produccion.
- Sin soporte declarado para tool calling, function calling, agentes multi-paso ni despliegues en vLLM/Ollama.

## Enlaces

- [Hugging Face: Xylolabs/gemma-4-12B-it-QC](https://huggingface.co/Xylolabs/gemma-4-12B-it-QC)
- [Modelo base: google/gemma-4-12B-it](https://huggingface.co/google/gemma-4-12B-it)
- [Repositorio de benchmarks de NPU](https://github.com/XylolabsInc/npu-benchmarks)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/gemma-4-12b-it-qc/)
- [Informe tecnico Gemma 4 (arxiv:2607.02770)](https://arxiv.org/abs/2607.02770)
- [Blog de lanzamiento de Gemma 4](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/)
- [Documentacion de Gemma](https://ai.google.dev/gemma/docs/core)
- [Licencia Gemma 4](https://ai.google.dev/gemma/docs/gemma_4_license)
- [Coleccion Gemma 4 en Hugging Face](https://huggingface.co/collections/google/gemma-4)
- [Repositorio Google Gemma en GitHub](https://github.com/google-gemma)
- [Pagina de Google DeepMind Gemma](https://deepmind.google/models/gemma/)
