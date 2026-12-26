# Xylolabs/Qwen3-ASR-1.7B-QC

## Resumen

Qwen3-ASR-1.7B-QC es una version cuantizada de Qwen/Qwen3-ASR-1.7B, el modelo de reconocimiento automatico del habla (ASR) de aproximadamente 1.700 millones de parametros desarrollado por Qwen. La version QC la publica Xylolabs como proyecto comunitario independiente y no esta afiliada a Qualcomm. El problema que resuelve es la ejecucion de un ASR de tamano interesante directamente sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime QNN, sin depender de GPU ni de la CPU principal.

El modelo se distribuye como binarios de contexto QNN (QNN context binaries) preparados para el backend onnxruntime-qnn. Segun la model card, consta de un codificador de audio de 24 capas con ventana de 8 segundos (W8A16) y un decodificador Qwen3 de 28 capas (W8A16, KV en UINT8, `ctx_len=512`). Los pesos ocupan unos 4,2 GB en el repositorio, y la licencia heredada es Apache-2.0.

Su relevancia actual radica en que permite desplegar un ASR de 1,7B en dispositivos con Hexagon NPU (por ejemplo, la plataforma QCS6490 DragonWing), con latencias medidas de 204,2 ms para la ventana de 8 segundos en el codificador y un throughput de unos 7,9 tokens por segundo en el decodificador. Con solo 61 descargas y 0 likes, es un modelo muy reciente cuyas cifras deben tratarse como preliminares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio de 24 capas + decodificador Qwen3 de 28 capas (transformer encoder-decoder), empaquetado como binarios QNN |
| Parametros totales | ~1,7 B (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en el decodificador (`ctx_len=512`); ventana de audio de 8 s en el codificador |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) en codificador y decodificador; KV cache en UINT8; binarios de contexto QNN |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-ASR-1.7B) |
| Formato de pesos | ONNX / binarios de contexto QNN (ONNX Runtime QNN); no disponible en GGUF ni safetensors en este repositorio |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno encoder-decoder propio de Qwen3-ASR, del cual esta publicacion es una version cuantizada y compilada para QNN. El codificador de audio tiene 24 capas y procesa ventanas de 8 segundos en precision W8A16; el decodificador es un Qwen3 de 28 capas en W8A16 con KV cache cuantizada en UINT8 y context length de 512 tokens. La ruta de ejecucion es onnxruntime-qnn sobre Hexagon HTP (medido en HTP v68 en modo `burst`).

No se detalla en la informacion disponible el volumen de horas de audio, la composicion del dataset de entrenamiento, ni si hubo etapas de RLHF, DPO o ajuste con datos sinteticos. Tampoco se describe la tecnica concreta de cuantizacion utilizada por Xylolabs: los tags del repositorio remiten al proyecto tensix-bfp-gptq del autor, pero no se especifica el metodo aplicado a este modelo. Si aparecen en la model card las menciones a etiquetas think del modelo base, no se explica su comportamiento en esta version cuantizada. La fidelidad frente al modelo FP32 se reporta como coseno de 0,9962 en el codificador y coincidencia exacta en clips de KO y EN en el decodificador.

## Capacidades

- Reconocimiento automatico del habla multilingue en ingles, coreano, chino, japones y otros idiomas cubiertos por la ruta "multilingual".
- Transcripcion de audio en ventanas de 8 segundos con latencia baja en NPU (204,2 ms en QCS6490).
- Generacion autorregresiva de transcripciones con throughput de 7,92 tokens/s en KO y 7,83 tokens/s en EN.
- Ejecucion local en hardware Qualcomm Hexagon NPU sin GPU dedicada.
- Integracion con el ecosistema ONNX Runtime y el backend onnxruntime-qnn.
- Script de inferencia listo para usar (`run_qwen3_asr_qc.py`) que toma un WAV como entrada.
- No se documenta vision, audio generativo, tool calling ni modo thinking en esta model card.

## Casos de uso

- Subtitulado y transcripcion en tiempo casi real en dispositivos moviles: con ventanas de 8 segundos y 204 ms de latencia en el codificador, el modelo encaja en interfaces de voz sobre moviles y portatiles con chipset Qualcomm.
- Asistentes de voz en kioscos y terminales: permite transcripcion local sin enviar audio a la nube, reduciendo costes y problemas de privacidad, sobre todo en entornos industriales con conectividad limitada.
- Reconocimiento multilingue en aplicaciones para el mercado coreano, chino, japones o angloparlante: un unico modelo cubre las cuatro lenguas con transcripciones que coinciden exactamente con el modelo base en los clips evaluados.
- Transcripcion offline en camaras, grabadoras y wearable devices basados en QCS6490 u otros sistemas con Hexagon: el formato QNN se integra en el flujo de produccion de aplicaciones Android y Linux embebidos.
- Atencion al cliente con telefonos y voz en dispositivos edge: el throughput de ~7,9 tokens/s es suficiente para conversaciones cortas en turnos de habla, con el decodificador de 28 capas y contexto de 512 tokens.
- Generacion de actas y notas de reuniones: procesado por tandas de 8 segundos que se concatenan para cubrir sesiones largas, siempre que el sistema gestione correctamente los tramos entre ventanas.
- Benchmarking de NPU y seleccion de hardware: el proyecto XylolabsInc/npu-benchmarks usa este modelo como carga de referencia para medir rendimiento de NPU Hexagon frente a CPU y GPU.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Tamano del binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Codificador de audio (8 s) | QCS6490 DragonWing | W8A16 | 371,8 MB | 204,2 ms | 0,9962 cos frente a FP32 |
| Decodificador (AR=1 / AR=64) | QCS6490 DragonWing | W8A16 + UINT8 KV | 1,73 GB / 1,42 GB | 7,92 tokens/s (KO) / 7,83 (EN) | Coincidencia exacta en clips KO y EN |

No se han publicado resultados de benchmarks estandar de ASR, como WER en LibriSpeech, FLEURS o Common Voice, ni comparativas con whisper u otros modelos en la informacion disponible. La latencia y el throughput solo estan medidos en la plataforma citada y no se extrapolan a otros chips.

## Requisitos de hardware

- NPU Hexagon de Qualcomm obligatoria para la ruta QNN: el modelo esta empaquetado como binarios de contexto QNN, por lo que no se espera ejecucion funcional en CPU x86 o GPU generica mediante este repositorio.
- Plataforma medida: QCS6490 DragonWing con Hexagon HTP v68, en modo `burst`.
- Tamanos de binarios: 371,8 MB (codificador), 1,73 GB (decodificador en AR=1) y 1,42 GB (AR=64); el repositorio completo ocupa unos 4,2 GB.
- Opciones de despliegue: ONNX Runtime con el paquete `onnxruntime-qnn`, `tokenizers<1`, `huggingface-hub` y `numpy`. No se disponen versiones GGUF, llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput medidos: 204,2 ms por ventana de 8 s en el codificador y ~7,9 tokens/s en el decodificador; no hay datos de consumo energetico ni de rendimiento en otros chips.
- No cabe en GPUs de consumo en el sentido convencional (RTX 4090, A100, H100): el despliegue objetivo es la NPU de Qualcomm, no CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-ASR-1.7B-QC | ~1,7 B | Decodificador 512 tokens, ventana de audio de 8 s | QNN / ONNX Runtime QNN | Apache-2.0 | Version cuantizada W8A16 para Hexagon NPU; cifras medidas en QCS6490 |
| Qwen/Qwen3-ASR-1.7B | ~1,7 B | no disponible en la informacion proporcionada | safetensors (modelo base) | Apache-2.0 | Modelo base FP; referencia para paridad y destino de ejecucion en GPU/CPU |
| Whisper large-v3 (OpenAI) | ~1,55 B | ventana de audio de 30 s | safetensors, GGUF, ONNX | MIT | No comparado en la model card; util como referencia de ASR multilingue en ecosistema abierto |
| Distil-Whisper large-v3 | ~756 M | ventana de audio de 30 s | safetensors, GGUF, ONNX | MIT | Alternativa mas ligera en ingles; sin datos de comparacion en la model card |

Los valores de Whisper large-v3 y Distil-Whisper son referencias conocidas del ecosistema y no proceden de benchmarks publicados por Xylolabs; para una evaluacion cuantitativa habria que medir WER en un corpus comun, dato no disponible aqui.

## Limitaciones y advertencias

- Binarios atados a QNN y a la arquitectura Hexagon: no se garantiza su funcionamiento en GPUs CUDA, CPU generalista ni en NPU de otros fabricantes.
- Contexto del decodificador limitado a 512 tokens y ventana de audio de 8 segundos: las grabaciones largas requieren segmentacion externa y gestion de solapamientos, con riesgo de errores en los bordes.
- Paridad reportada con FP32 solo en un subconjunto de clips (KO y EN); no hay mediciones de WER en otros idiomas ni en audio ruidoso.
- Cuantizacion W8A16 y KV en UINT8: pueden degradar nombres propios, numeros, terminologia tecnica y audios de baja calidad; solo se reporta un coseno de 0,9962 en el codificador.
- Riesgo de alucinacion tipico de modelos generativos de ASR, especialmente en silencios, ruido o habla superpuesta; el modelo base Qwen3-ASR puede presentar etiquetas think, aunque su comportamiento tras la cuantizacion no esta documentado.
- Licencia Apache-2.0: permite uso comercial con atribucion y manteniendo el NOTICE del proyecto; conviene revisar el NOTICE incluido por Xylolabs y el del modelo base.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon se citan a titulo informativo.
- Repositorio muy reciente (creado el 15 de diciembre de 2026, 61 descargas y 0 likes): el soporte, la documentacion y la estabilidad de la API del script de inferencia no estan consolidados.
- Requisito de versiones concretas de dependencias (`tokenizers<1`, `onnxruntime-qnn`) que puede complicar la integracion en entornos existentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-ASR-1.7B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Revision del modelo base referenciada: https://huggingface.co/Qwen/Qwen3-ASR-1.7B/tree/7278e1e70fe206f11671096ffdd38061171dd6e5
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-asr-1.7b-qc/
- Benchmarks de NPU de Xylolabs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-ASR-1.7B-QC/blob/main/BENCHMARKS.md
- NOTICE: https://huggingface.co/Xylolabs/Qwen3-ASR-1.7B-QC/blob/main/NOTICE
