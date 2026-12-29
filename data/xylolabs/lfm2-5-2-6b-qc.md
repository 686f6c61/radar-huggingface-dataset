# Xylolabs/LFM2.5-2.6B-QC

## Resumen

LFM2.5-2.6B-QC es una cuantización del modelo LiquidAI/LFM2.5-2.6B preparada por Xylolabs en forma de binarios de contexto QNN para la NPU Hexagon de Qualcomm. El objetivo no es ofrecer una versión genérica del modelo, sino una compilación lista para ejecutarse sobre aceleradores Hexagon HTP mediante ONNX Runtime con el proveedor QNN, lo que permite inferencia local en placas embebidas con un consumo de memoria bajo.

El modelo base es un decoder de 30 capas con una arquitectura híbrida de convolución corta y atención GQA, de aproximadamente 2.6 mil millones de parámetros. La versión QC mantiene los pesos en formato W4A16 (pesos de 4 bits, activaciones de 16 bits) con caché KV en UINT8 y una ventana de contexto de 1024 tokens, lo que reduce la huella a 1.49 GB (o 1.23 GB con `AR=64`).

Es relevante ahora porque demuestra que un modelo de 2.6B puede ejecutarse en hardware NPU de gama industrial con un rendimiento medido de 238.74 tokens/s en prefill (`pp128`) y 9.60 tokens/s en generación (`tg32`) sobre un QCS6490 DragonWing, con solo 237 MB de RSS y 53.5 °C. Es una pieza útil para quienes despliegan LLMs en dispositivos edge con SoC Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder híbrido de 30 capas con convolución corta y atención GQA |
| Parametros totales | ~2.6B (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 con caché KV en UINT8 |
| Idiomas soportados | Inglés, coreano, chino, japonés y multilingüe |
| Licencia | LFM Open License v1.0 (`lfm1.0`) |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (ONNX/QNN) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM2.5-2.6B emplea un decoder de 30 capas que combina convoluciones cortas con atención de tipo GQA (Grouped Query Attention). Esta mezcla busca reducir el coste computacional de la atención completa manteniendo la capacidad de modelar dependencias locales y de medio alcance, algo adecuado para ventanas de contexto moderadas como la de 1024 tokens que fija esta cuantización.

La versión QC no modifica la arquitectura: Xylolabs compila los pesos del checkpoint `7141b56cd465` a binarios de contexto QNN ejecutables en la NPU Hexagon. La cuantización aplica W4A16 a los pesos y UINT8 a la caché KV, lo que permite cargar el modelo en 1.49 GB (o 1.23 GB con `AR=64`) y ejecutarlo con un RSS de 237 MB. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés, coreano, chino y japonés, con soporte multilingüe declarado.
- Razonamiento y respuestas a preguntas generales dentro de una ventana de 1024 tokens.
- Ejecución en NPU Hexagon mediante ONNX Runtime con el proveedor QNN (`onnxruntime-qnn`).
- Inferencia local en placas embebidas con SoC Qualcomm (por ejemplo, QCS6490 DragonWing).
- Modo de ejecución con `AR=1` y `AR=64` para ajustar el equilibrio entre memoria y rendimiento.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistentes de voz en dispositivos empotrados: el modelo cabe en 1.49 GB y corre sobre la NPU Hexagon con 9.60 tokens/s de generación, suficiente para respuestas conversacionales cortas en placas con SoC Qualcomm.
- Clasificación y resumen de texto en el borde: con 238.74 tokens/s en prefill (`pp128`), procesa prompts de hasta 1024 tokens en milisegundos para tareas de etiquetado o resumen en local.
- Traducción y atención multilingüe en dispositivos: el soporte de inglés, coreano, chino y japonés permite atender consultas en esos idiomas sin depender de la nube.
- Automatización industrial en placas QCS6490: el consumo de 237 MB de RSS y 53.5 °C de temperatura lo hace viable en entornos con restricciones térmicas y de memoria.
- Prototipado de pipelines ONNX Runtime QNN: sirve como referencia para validar la integración de modelos cuantizados W4A16 en el proveedor QNN antes de portar modelos mayores.
- Generación de texto offline en equipos de campo: al no requerir conectividad, se usa en escenarios de inspección o mantenimiento donde la latencia de red no es aceptable.
- Evaluación de cuantización y benchmarks en NPU: el repositorio incluye `BENCHMARKS.md` y el runner `run_lfm25_qc.py`, útiles para reproducir métricas de `pp128` y `tg32` en hardware Hexagon.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1.49 GB / 1.23 GB | 238.74 | 9.60 | 237 MB / 53.5 °C |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP (probado en HTP v68 sobre QCS6490 DragonWing).
- Memoria: 1.49 GB para el binario con `AR=1` y 1.23 GB con `AR=64`; RSS medido de 237 MB en ejecución.
- No está pensado para GPU convencional: la distribución son binarios de contexto QNN, no pesos en safetensors ni GGUF.
- Despliegue mediante ONNX Runtime con `onnxruntime-qnn`; el runner incluido es `run_lfm25_qc.py`.
- Rendimiento medido: 238.74 tokens/s en prefill (`pp128`) y 9.60 tokens/s en generación (`tg32`) en modo `burst`.
- Latencia y throughput en otras plataformas no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-2.6B-QC | ~2.6B | 1024 | Binarios QNN (W4A16, KV UINT8) | LFM Open License v1.0 | Cuantización para NPU Hexagon |
| LiquidAI/LFM2.5-2.6B | ~2.6B | no disponible | no disponible | LFM Open License v1.0 | Modelo base sin cuantizar |
| Otros modelos de ~2-3B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información |

## Limitaciones y advertencias

- La ventana de contexto está limitada a 1024 tokens, lo que restringe tareas que requieran contexto largo.
- La cuantización W4A16 y la caché KV en UINT8 pueden degradar la calidad respecto al modelo base; no se publican métricas de degradación.
- Los binarios son específicos de la NPU Hexagon de Qualcomm; no son portables a GPU ni a CPU genérica sin reconversión.
- La licencia LFM Open License v1.0 impone condiciones de uso comercial que deben revisarse en el fichero `LICENSE` y en `NOTICE`.
- Riesgo de alucinación inherente a modelos de 2.6B; no se documentan evaluaciones de fidelidad.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Qualcomm.
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no deben asumirse.
- El changelog del 2026-12-29 indica que el runner anterior podía colgar la placa si la NPU rechazaba un fichero de pesos; es necesario usar la versión actual de `run_lfm25_qc.py`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-2.6B-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Guía de ejecución: https://modelzoo.xylolabs.com/m/lfm2.5-2.6b-qc/
- Benchmarks en NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
