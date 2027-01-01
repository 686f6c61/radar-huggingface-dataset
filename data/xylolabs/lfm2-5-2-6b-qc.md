# Xylolabs/LFM2.5-2.6B-QC

## Resumen

LFM2.5-2.6B-QC es una cuantización de LFM2.5-2.6B de LiquidAI preparada por Xylolabs en forma de context binaries QNN para la NPU Hexagon de Qualcomm. No es un modelo nuevo entrenado desde cero, sino el mismo checkpoint base (revision `7141b56cd465`) convertido a binarios ejecutables con ONNX Runtime QNN, pensados para ejecutarse en placas con acelerador Hexagon HTP (por ejemplo, QCS6490 DragonWing).

El modelo base es un decoder híbrido de 30 capas que combina convoluciones cortas con atención GQA, con 2,6 mil millones de parámetros. La versión QC aplica cuantización W4A16 (pesos en 4 bits, activaciones en 16 bits) y KV cache en UINT8, con una longitud de contexto configurada de 1024 tokens. Es relevante ahora porque permite llevar un LLM multilingüe (inglés, coreano, chino y japonés) a hardware de placa, sin GPU, con un consumo de memoria RSS de 237 MB y temperaturas en torno a 53,5 °C en el dispositivo de referencia.

El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Qualcomm. Se distribuye bajo la LFM Open License v1.0 heredada del modelo base, y su caso de uso principal es la inferencia en el borde (edge) sobre NPU, no en servidores con GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder híbrido de 30 capas: convolución corta + atención GQA (heredada de LFM2.5-2.6B) |
| Parámetros totales | 2,6 mil millones (2.6B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en la configuración QNN) |
| Tipos de cuantización | W4A16 (pesos 4 bits, activaciones 16 bits) con KV cache en UINT8 |
| Idiomas soportados | Inglés, coreano, chino, japonés y multilingüe |
| Licencia | LFM Open License v1.0 (`lfm1.0`, categoría `other`) |
| Formato de pesos | Context binaries QNN para Qualcomm Hexagon NPU, ejecutables con ONNX Runtime QNN (repo de 3,3 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base LiquidAI/LFM2.5-2.6B: un decoder de 30 capas que alterna convoluciones cortas con bloques de atención con Query Grouped Attention (GQA). Esta combinación busca reducir el coste de atención en secuencias y facilitar el despliegue en hardware con presupuesto de memoria limitado, a cambio de una ventana de contexto más corta que la de transformers estándar.

Esta versión concreta no es un modelo reentrenado: es una cuantización post-entrenamiento (W4A16) con KV cache en UINT8, compilada a context binaries QNN para la NPU Hexagon de Qualcomm. El proceso de cuantización y compilación lo realiza Xylolabs a partir del checkpoint `7141b56cd465` de LiquidAI. No se dispone en la información proporcionada de datos sobre el corpus de entrenamiento del modelo base, el número de tokens vistos, ni si hubo fases de RLHF o DPO. La conversión emplea la librería `onnxruntime` con el ejecutor `onnxruntime-qnn`, y el repositorio incluye un script (`run_lfm25_qc.py`) para lanzar la inferencia en placa.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`).
- Multilingüe: inglés, coreano, chino y japonés, con etiqueta `multilingual`.
- Ejecución en NPU Hexagon HTP vía ONNX Runtime QNN, con modo `burst` disponible.
- Inferencia en placa sin GPU, con bajo consumo de memoria (RSS de 237 MB y temperatura de 53,5 °C medidos en QCS6490 DragonWing).
- Soporte de dos modos de inferencia medidos: `AR=1` (prefill incremental en la nomenclatura del benchmark) y `AR=64`.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, visión, audio, modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Asistentes de voz o texto en dispositivos de borde: el modelo corre íntegramente en la NPU Hexagon de una placa QCS6490, lo que permite integrar un asistente conversacional local sin conexión a la nube y con contexto de 1024 tokens, suficiente para consultas y comandos de una sola ronda.
- Generación de texto en embebidos y robótica: con 237 MB de RSS y una temperatura de 53,5 °C en el dispositivo de referencia, cabe en placas con presupuesto térmico y de memoria estricto, donde un modelo de 2,6B en punto flotante no cabría.
- Procesamiento de texto multilingüe en el borde para mercados asiáticos: el soporte de coreano, chino y japonés permite resúmenes, clasificación y extracción de información en inglés y en esos idiomas sobre hardware Qualcomm.
- Prototipado de aplicaciones con ONNX Runtime: al estar empaquetado como context binaries QNN y acompañado de `run_lfm25_qc.py`, sirve para validar pipelines de inferencia ONNX Runtime QNN antes de portarlos a producción en placas Hexagon.
- Investigación sobre cuantización W4A16 en NPU: el repositorio y el benchmark publicado (pp128 de 238,74 tokens/s y tg32 de 9,60 tokens/s en QCS6490) sirven como referencia reproducible para comparar técnicas de cuantización en aceleradores Hexagon.
- Despliegue en entornos sin GPU ni red: al no requerir GPU y funcionar con ONNX Runtime QNN, es adecuado para aplicaciones de campo, vehículos o dispositivos industriales con conectividad intermitente.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precisión | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1,49 GB / 1,23 GB | 238,74 | 9,60 | 237 MB / 53,5 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/VRAM equivalente: no aplica; el modelo está orientado a NPU Hexagon, con un tamaño de binario de 1,49 GB (`AR=1`) o 1,23 GB (`AR=64`) y un RSS medido de 237 MB en QCS6490 DragonWing.
- GPU recomendadas: no aplica para esta distribución QNN; el hardware objetivo es una NPU Qualcomm Hexagon HTP (por ejemplo, HTP v68 en QCS6490). No hay datos de ejecución en A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? No se documenta; el formato de pesos es específico de QNN/Hexagon, no GGUF ni safetensors estándar.
- Opciones de despliegue: ONNX Runtime QNN (`onnxruntime` + `onnxruntime-qnn`), con el script `run_lfm25_qc.py`. En placa se indica instalar `fastrpc-dev` si se usa `fastrpc` 1.0.7. No se documenta vLLM, llama.cpp, Ollama ni TGI para esta distribución.
- Latencia y throughput: pp128 de 238,74 tokens/s y tg32 de 9,60 tokens/s en QCS6490 DragonWing en modo `burst` con `ctx_len=1024`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-QC (este) | 2,6B | 1024 | Context binaries QNN para NPU Hexagon | LFM Open License v1.0 | Hugging Face, 327 descargas |
| LiquidAI/LFM2.5-2.6B (base) | 2,6B | No disponible en la información | Pesos del modelo base | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| Otras cuantizaciones de 2-3B para entornos de borde | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoría para una comparativa cuantitativa.

## Limitaciones y advertencias

- Contexto muy limitado: `ctx_len=1024` tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Específico de hardware: los context binaries QNN solo funcionan en NPU Qualcomm Hexagon compatibles; no son portables a GPU ni a CPU genérica.
- Rendimiento de generación bajo: 9,60 tokens/s en `tg32` sobre QCS6490, adecuado para respuestas cortas pero no para generación extensa en tiempo real.
- Licencia: LFM Open License v1.0 (categoría `other`), con condiciones que deben revisarse en el archivo LICENSE y NOTICE antes de uso comercial.
- Proyecto comunitario: no está afiliado, respaldado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son de Qualcomm Incorporated.
- Cambio reciente en el runner: el 2026-12-29 se sustituyó `run_lfm25_qc.py`; si la NPU rechaza un archivo de pesos, la versión nueva termina con error en lugar de bloquear la placa. Los pesos no cambiaron.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de fiabilidad en la información disponible.
- Idiomas: no se documenta soporte de español; los idiomas listados son inglés, coreano, chino y japonés.
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-2.6B-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B/tree/7141b56cd4650af95c7c7b86983443aed050c96a
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/lfm2.5-2.6b-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantización (referenciado en el README): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE y NOTICE dentro del repositorio de Hugging Face
