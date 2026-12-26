# Xylolabs/Llama-3.2-3B-Instruct-QC

## Resumen

Llama-3.2-3B-Instruct-QC es una conversión cuantizada del modelo meta-llama/Llama-3.2-3B-Instruct preparada por Xylolabs para ejecutarse en la NPU Hexagon de Qualcomm mediante ONNX Runtime QNN. Se distribuye como binarios de contexto QNN y un script de inferencia (`run_qnn_llm.py`) que permite ejecutar el modelo en hardware Qualcomm como el QCS6490 DragonWing (Hexagon HTP v68).

El modelo conserva el decodificador de 28 capas con atención GQA del Llama 3.2 3B Instruct original, pero lo cuantiza en W4A16 con caché KV en UINT8 y una longitud de contexto limitada a 1024 tokens. El repositorio ocupa 4,1 GB, aunque los binarios de ejecución medidos son de 1,83 GB (AR=1) y 1,44 GB (AR=64).

Es relevante ahora porque permite desplegar un modelo instructivo de 3B parámetros en dispositivos de borde con NPU Qualcomm, con un consumo medido de 263 MB de RSS y 52 °C en el dispositivo de prueba, y porque el autor publica benchmarks reproducibles y un flujo de inicio rápido orientado tanto a humanos como a agentes de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, 28 capas |
| Parametros totales | 3B (modelo base Llama-3.2-3B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 para pesos, KV cache en UINT8 |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN), no safetensors/GGUF |

## Arquitectura y entrenamiento

El modelo es un decodificador Llama 3.2 de 3B parámetros con 28 capas y Grouped Query Attention, convertido a binarios de contexto QNN para Qualcomm Hexagon. La inferencia se hace con ONNX Runtime y el ejecutor QNN (`onnxruntime-qnn`). No se ha entrenado de nuevo: los pesos derivan del checkpoint `meta-llama/Llama-3.2-3B-Instruct` en la revisión `0cb88a4f764b`.

La cuantización aplica pesos en W4A16 y caché KV en UINT8, lo que reduce la huella en el dispositivo (binarios de 1,83 GB con AR=1 y 1,44 GB con AR=64). El contexto se trunca a 1024 tokens. La model card no detalla la composición del dataset de entrenamiento ni si hubo RLHF o DPO, ya que el autor solo publica la cuantización y el paquete de ejecución.

## Capacidades

- Generación de texto en modo instructivo, heredada del modelo base Llama 3.2 3B Instruct.
- Soporte multilingüe en inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- Ejecución en NPU Qualcomm Hexagon mediante ONNX Runtime QNN.
- Inferencia autorregresiva con dos modos de ejecución: AR=1 y AR=64.
- Script de linea de comandos (`run_qnn_llm.py`) para consultas directas.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la model card.

## Casos de uso

- Asistente conversacional en dispositivos de borde: el modelo puede responder preguntas cortas en la NPU de un dispositivo Qualcomm con un contexto de 1024 tokens, suficiente para diálogos acotados y tareas de consulta.
- Generación de texto en aplicaciones embebidas: con 1,44-1,83 GB de binarios y 263 MB de RSS medidos, encaja en dispositivos con memoria limitada donde no cabe un modelo de mayor tamaño.
- Prototipado de aplicaciones QNN: sirve como referencia para validar pipelines de ONNX Runtime QNN antes de pasar a modelos más grandes.
- Traducción y resúmenes multilingües breves: los ocho idiomas soportados permiten tareas de traducción de frases o párrafos cortos en el dispositivo.
- Automatización de consultas en tiempo real: con 139,48 tokens/s de prefill (`pp128`) y 5,73 tokens/s de generación (`tg32`) en QCS6490, es adecuado para respuestas de menos de un centenar de tokens.
- Demostraciones y evaluación de NPU: los benchmarks publicados y el script de inicio rápido permiten reproducir mediciones de rendimiento en hardware Qualcomm concreto.

## Benchmarks y rendimiento

Medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1,83 GB / 1,44 GB | 139,48 | 5,73 | 263 MB / 52,0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (probado en QCS6490 DragonWing con Hexagon HTP v68).
- VRAM/RAM: binarios de 1,83 GB (AR=1) o 1,44 GB (AR=64); RSS medido de 263 MB en ejecución.
- GPU consumer: no aplica; el paquete está orientado a NPU Qualcomm, no a CUDA ni a GPU de consumo.
- Despliegue: ONNX Runtime con el backend `onnxruntime-qnn` y el script `run_qnn_llm.py` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 139,48 tokens/s en prefill (`pp128`) y 5,73 tokens/s en generación (`tg32`) en el dispositivo de prueba, con temperatura de 52,0 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-QC (este) | 3B | 1024 tokens | Binarios QNN | llama3.2 | Hugging Face, 260 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128K tokens (modelo base) | Safetensors | llama3.2 | Hugging Face |
| Otros cuantizados de Llama 3.2 3B para NPU | no disponible | no disponible | no disponible | llama3.2 | no disponible |

El modelo base ofrece un contexto mucho mayor (128K tokens frente a 1024) y formatos estándar, pero no está optimizado para NPU Qualcomm. La versión QC sacrifica contexto y portabilidad a cambio de ejecución en Hexagon con cuantización W4A16.

## Limitaciones y advertencias

- Contexto muy limitado: 1024 tokens, insuficiente para documentos largos, conversaciones extensas o razonamiento multi-paso prolongado.
- Solo funciona en hardware Qualcomm Hexagon con ONNX Runtime QNN; no es portable a GPU o CPU estándar sin reconversión.
- La cuantización W4A16 y la caché KV en UINT8 pueden degradar la calidad respecto al modelo base; no se publican evaluaciones de calidad.
- Riesgo de alucinación propio de un modelo de 3B parámetros, sin datos de mitigación específicos.
- Licencia Llama 3.2 Community License con Acceptable Use Policy: hay restricciones de uso comercial y obligaciones de atribución; revisar `LICENSE.txt` y `USE_POLICY.md`.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-QC
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Guía de ejecución: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-qc/
- Benchmarks del autor: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
