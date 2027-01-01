# Xylolabs/Qwen3-4B-Instruct-2507-QC

## Resumen

Qwen3-4B-Instruct-2507-QC es una conversión cuantizada del modelo Qwen/Qwen3-4B-Instruct-2507 realizada por Xylolabs, empaquetada como binarios de contexto QNN (Qualcomm Neural Network) para ejecución en la NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor de ejecución QNN. El modelo base es un decoder transformer de 36 capas con atención GQA (Grouped Query Attention) de la familia Qwen3, en su variante Instruct-2507.

La versión QC aplica una cuantización W4A16 (pesos en 4 bits, activaciones en 16 bits) con caché KV en UINT8 y una longitud de contexto de 1024 tokens, lo que reduce el tamaño de los binarios a 2,28 GB (AR=1) o 1,91 GB (AR=64) y permite ejecutar el modelo en dispositivos con NPU Hexagon, como el QCS6490 DragonWing (HTP v68). Es relevante porque demuestra la viabilidad de inferencia LLM en hardware de borde con IA acelerada por NPU, sin GPU dedicada.

El proyecto es una iniciatva comunitaria independiente de Xylolabs, no afiliada a Qualcomm, y se distribuye bajo licencia Apache-2.0 heredada del modelo base. Incluye scripts de ejecución (`run_qnn_llm.py`, `qnn_multipd.py`) y benchmarks medidos en hardware específico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder transformer GQA de 36 capas (QNN context binary) |
| Parámetros totales | 4B (modelo base Qwen3-4B-Instruct-2507) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantización | W4A16 (pesos 4 bits, activaciones 16 bits), caché KV UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | QNN context binaries (ONNX/QNN), runner Python (`run_qnn_llm.py`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer decoder de 36 capas con atención GQA, entrenado por Alibaba Qwen como modelo de instrucciones (Instruct). La versión QC no reentrena el modelo: toma los pesos del checkpoint base (`cdbee75f17c0`) y los convierte a binarios de contexto QNN cuantizados para la NPU Hexagon, con W4A16 en pesos y activaciones, y caché KV en UINT8.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable de esta versión es la conversión a formato QNN context binary para ejecución en NPU Hexagon (HTP v68) vía ONNX Runtime QNN, con soporte tanto para autoregresivo `AR=1` como para `AR=64`.

## Capacidades

- Generación de texto en inglés, chino y coreano.
- Instrucciones conversacionales y razonamiento multi-turno (heredadas del modelo base Instruct-2507).
- Generación de código y matemáticas (capacidades del modelo base Qwen3-4B).
- Ejecución en NPU Hexagon mediante ONNX Runtime QNN (no requiere GPU).
- Soporte de dos modos de inferencia: autoregresivo (`AR=1`) y batching (`AR=64`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- No hay modo "thinking" documentado en la información proporcionada.

## Casos de uso

- Inferencia en dispositivos de borde con NPU Hexagon: el modelo ejecuta generación de texto en hardware como QCS6490 DragonWing sin GPU dedicada, con 2,28 GB de binarios y 380 MB de RSS, adecuado para dispositivos empotrados.
- Asistentes locales en dispositivos móviles o industriales: con contexto de 1024 tokens y soporte multilingüe (en, zh, ko), puede gestionar interacciones cortas de asistencia en el dispositivo.
- Prototipado de pipelines QNN: el script `run_qnn_llm.py` permite validar rápidamente la integración de LLM en ONNX Runtime QNN antes de pasar a producción.
- Benchmarking de NPU: sirve como referencia para medir rendimiento (79,59 tokens/s en `pp128`, 4,17 tokens/s en `tg32`) en plataformas Hexagon.
- Aplicaciones de clasificación o resumen de texto corto en el borde, donde 1024 tokens de contexto son suficientes.
- Demos educativas de despliegue de LLM en hardware Qualcomm, dado el quickstart incluido en la model card.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precisión | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 2,28 GB / 1,91 GB | 79,59 | 4,17 | 380 MB / 49,6 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: binarios de 2,28 GB (AR=1) o 1,91 GB (AR=64); RSS medido de 380 MB en ejecución.
- Hardware objetivo: NPU Hexagon de Qualcomm (HTP v68), probado en QCS6490 DragonWing.
- No cabe en GPU consumer en sentido estricto: está diseñado para NPU Hexagon, no para CUDA/ROCm.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn`, scripts `run_qnn_llm.py` y `qnn_multipd.py`; requiere `fastrpc` 1.0.7 en la placa (con `fastrpc-dev` instalado vía apt).
- Latencia y throughput medidos: 79,59 tokens/s en prefill (`pp128`) y 4,17 tokens/s en generación (`tg32`) en QCS6490.
- No se documentan requisitos para vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato QNN).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-QC (este) | 4B | 1024 | QNN context binary | Apache-2.0 | NPU Hexagon (QCS6490) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible en esta ficha | safetensors (original) | Apache-2.0 | GPU/CPU |
| Alternativas cuantizadas para NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros modelos comparables en formato QNN para NPU Hexagon.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada (heredados potencialmente del modelo base Qwen3).
- Riesgo de alucinación: propio de modelos de 4B; no se documentan evaluaciones específicas.
- Contexto limitado a 1024 tokens, considerablemente menor que el contexto nativo del modelo base Qwen3-4B.
- Idiomas limitados a en, zh y ko; no se garantiza castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe consultar NOTICE y la licencia del modelo base.
- Requiere hardware Qualcomm Hexagon y `fastrpc` 1.0.7; no es portable a GPU convencional sin reconversión.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm.
- El changelog indica que los runners fueron reemplazados el 2026-12-29; pueden existir diferencias de comportamiento entre versiones de scripts.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-QC
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
