# Xylolabs/Qwen3-ASR-0.6B-QC

## Resumen

Qwen3-ASR-0.6B-QC es una distribucion cuantizada del modelo de reconocimiento automatico del habla Qwen3-ASR-0.6B de Qwen, publicada por Xylolabs. El paquete contiene binarios de contexto QNN (Qualcomm Neural Network) listos para ejecutarse sobre la NPU Hexagon de Qualcomm, en lugar de pesos convencionales en safetensors o GGUF. La arquitectura combina un codificador de audio de 18 capas con un decodificador de voz basado en Qwen3-0.6B de 28 capas, cuantizado en W8A16 con longitud de contexto de 512.

El modelo resuelve la transcripcion de voz multilingue (ingles, coreano, chino, japones) en dispositivos edge con aceleracion NPU de Qualcomm, un escenario donde las alternativas en FP16 no caben o no alcanzan velocidad util. Su relevancia radica en que ofrece un pipeline ASR completo y ejecutable en hardware movil/embebido (plataforma QCS6490 DragonWing, Hexagon HTP v68) con metricas de latencia medidas, algo poco comun en distribuciones cuantizadas para NPU.

La licencia es Apache-2.0, heredada del modelo base, y el repositorio ocupa 1.6 GB. Es un proyecto comunitario independiente, no afiliado a Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio (18 capas) + decodificador Qwen3-0.6B (28 capas) para ASR |
| Parametros totales | no disponible (modelo base de 0,6B en decodificador; total exacto no indicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (ctx_len=512) |
| Tipos de cuantizacion | W8A16 (codificador y decodificador) + KV cache UINT8 |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (Qualcomm Hexagon NPU), via onnxruntime-qnn |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder tipico de ASR: un codificador de audio de 18 capas procesa la senal de entrada y un decodificador de 28 capas basado en Qwen3-0.6B genera la transcripcion. La distribucion concreta es una cuantizacion W8A16 del modelo base Qwen/Qwen3-ASR-0.6B (commit 5eb144179a02), con la KV cache en UINT8 y una ventana de contexto fijada en 512 tokens.

Los binarios estan compilados para el HTP (Hexagon Tensor Processor) v68 de Qualcomm y se ejecutan mediante onnxruntime-qnn. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). La innovacion principal de esta publicacion es la propia cuantizacion y empaquetado para NPU, no cambios en el entrenamiento: se reporta una paridad de 0,9913 en similitud coseno frente a FP32 en el codificador.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto).
- Soporte multilingue: ingles, coreano, chino, japones y configuracion multilingue.
- Ejecucion en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- Inferencia en tiempo real: factor de tiempo real de 0,23-0,26 segun las metricas publicadas.
- Decodificador autoregresivo con KV cache cuantizada en UINT8.
- No se indica soporte de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion en dispositivos moviles o embebidos: al ejecutarse sobre la NPU Hexagon, permite dictado y transcripcion local sin depender de la nube, con un factor de tiempo real de 0,23-0,26.
- Subtitulado en tiempo real en hardware edge: el decodificador a 17,3 tokens por segundo sobre QCS6490 permite generar subtitulos con latencia baja en dispositivos con recursos limitados.
- Asistentes de voz en coreano, chino, japones e ingles: el soporte multilingue cubre los principales mercados asiaticos y el ingles en un unico modelo.
- Procesamiento de audio en camaras, wearables o equipos industriales basados en plataformas Qualcomm: la integracion via onnxruntime-qnn evita GPU dedicada.
- Pipelines de transcripcion por lotes en edge: el codificador procesa 10 segundos de audio en 153,5 ms, adecuado para procesar grabaciones cortas en local.
- Prototipado de ASR en plataformas QCS6490 DragonWing: los benchmarks publicados y el script de ejemplo permiten validar rapidamente el rendimiento antes de integrar en producto.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Codificador de audio (10 s) | QCS6490 DragonWing | W8A16 | 218,7 MB | 153,5 ms | 0,9913 cos vs FP32 |
| Decodificador (2 shards + head) | QCS6490 DragonWing | W8A16 + UINT8 KV | 603,4 MB (AR=1) | 17,3 tps (57,9 ms) | factor de tiempo real 0,23-0,26 |

No se han publicado resultados de benchmarks estandar (WER, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon HTP v68 de Qualcomm (plataforma QCS6490 DragonWing).
- Tamano de los binarios: 218,7 MB (codificador) + 603,4 MB (decodificador, AR=1), aproximadamente 822 MB en total; el repo completo ocupa 1.6 GB.
- No esta disenado para GPU consumer (RTX 4090, etc.); la ejecucion es via onnxruntime-qnn sobre NPU Qualcomm.
- Despliegue: onnxruntime + onnxruntime-qnn + numpy + tokenizers + huggingface-hub; script incluido `run_qwen3_asr_qc.py`.
- Latencia medida: 153,5 ms para 10 s de audio en el codificador; 57,9 ms por token en el decodificador (17,3 tps).
- No se dispone de datos de VRAM para GPU ni de soporte en vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-QC | 0,6B (decodificador) | 512 | NPU Hexagon (QNN) | Apache-2.0 | Hugging Face (Xylolabs) |
| Qwen/Qwen3-ASR-0.6B (base) | 0,6B | no disponible | GPU/CPU generico | Apache-2.0 | Hugging Face (Qwen) |
| Alternativas ASR edge | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de informacion sobre otros modelos ASR comparables en la busqueda proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: solo funciona en NPU Hexagon de Qualcomm con onnxruntime-qnn; no es portable a GPU o CPU sin reconversion.
- Contexto limitado a 512 tokens, lo que restringe la duracion de audio procesable por pasada.
- Cobertura de idiomas limitada a en, ko, zh, ja y multilingue; no se indica soporte de espanol.
- Riesgo de alucinacion y errores de transcripcion propio de modelos ASR, especialmente en audio ruidoso o acentos no representados.
- No se han publicado metricas de calidad (WER) en la informacion disponible, solo metricas de latencia y paridad numerica.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Licencia Apache-2.0 permisiva para uso comercial, sujeta a las condiciones del modelo base Qwen3-ASR-0.6B.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-ASR-0.6B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B (commit 5eb144179a02acc5e5ba31e748d22b0cf3e303b0)
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
- Repositorio de assets: https://github.com/XylolabsInc/tensix-bfp-gptq
