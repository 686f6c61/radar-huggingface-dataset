# Xylolabs/Qwen3-4B-QC

## Resumen

Xylolabs/Qwen3-4B-QC es una versión cuantizada de Qwen/Qwen3-4B distribuida como binarios de contexto QNN para la NPU Hexagon de Qualcomm. La publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y está pensada para ejecutar inferencia de generación de texto sobre hardware Qualcomm (en concreto el SoC QCS6490 DragonWing con Hexagon HTP v68).

El modelo conserva la arquitectura del base: un decodificador de 36 capas con atención GQA. Se distribuye en formato W4A16 con caché KV en UINT8 y una longitud de contexto fijada en 1024 tokens. La relevancia inmediata es que cubre un hueco poco atendido: llevar un LLM de 4B a NPUs Hexagon mediante ONNX Runtime QNN, con un runner listo para usar y benchmarks medidos sobre el propio dispositivo.

El repositorio ocupa 5.0 GB, tiene licencia Apache-2.0 heredada de Qwen y soporta, según los metadatos, inglés, chino y coreano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 36 capas con GQA |
| Parámetros totales | 4B (modelo base Qwen3-4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | W4A16 (pesos 4 bits), caché KV UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN); librería onnxruntime |

## Arquitectura y entrenamiento

El modelo es una conversión directa de Qwen/Qwen3-4B (commit `1cfa9a720891`) a binarios de contexto QNN para la NPU Hexagon. Mantiene el decodificador de 36 capas con atención de query agrupada (GQA), pero la inferencia queda restringida a los grafos compilados para QNN, con cuantización W4A16 y caché KV en UINT8. No se ha realizado entrenamiento adicional: es un proceso de cuantización del modelo base.

No hay información disponible en la model card sobre el dataset de entrenamiento original del base, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas del proceso de conversión aparte de la cuantización W4A16 y el cuantizado de la caché KV a UINT8.

## Capacidades

- Generación de texto con pipeline `text-generation`.
- Razonamiento y comprensión en inglés, chino y coreano.
- Ejecución optimizada en NPUs Qualcomm Hexagon mediante ONNX Runtime QNN.
- Soporte de two-phase decoding con dos configuraciones de binario (`AR=1` y `AR=64`) para prefill y generación.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Inferencia local en dispositivos edge con NPU Qualcomm: introducir un LLM de 4B en SoCs como el QCS6490 para asistentes de voz o texto sin GPU dedicada, aprovechando la cuantización W4A16 y una huella de memoria reducida (379 MB RSS en el benchmark).
- Asistentes embebidos en automoción o robótica industrial: la ejecución sobre Hexagon HTP permite procesar prompts cortos con un consumo térmico contenido (51.2 °C en la prueba) en dispositivos con presupuesto térmico limitado.
- Prototipos de chat multi-turno corto: con `ctx_len=1024`, resulta adecuado para diálogos acotados o tareas de extracción de información en las que el contexto no supera mil tokens.
- Evaluación de pipelines QNN y bancos de pruebas de NPU: el repo incluye `run_qnn_llm.py` y `qnn_multipd.py` y se referencia un repositorio de benchmarks de NPU, útil para validar el rendimiento de inferencia en Hexagon.
- Aplicaciones multilingües europeas y asiáticas: el soporte en, zh, ko permite deploys en inglés y chino/coreano sobre hardware Qualcomm sin necesidad de reentrenar.
- Integración en sistemas de automatización de código o documentación en entornos embebidos: aunque no documenta tool calling, su tamaño de 4B permite ejecutarlo en paralelo con otras cargas en un dispositivo de borde.

## Benchmarks y rendimiento

Los únicos benchmarks publicados en la model card son los medidos en QCS6490 DragonWing (Hexagon HTP v68, `burst`, `ctx_len=1024`):

| Hardware | Precisión | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
| --- | --- | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W4A16 + UINT8 KV | 2.27 GB / 1.89 GB | 79.00 | 4.25 | 379 MB / 51.2 °C |

Se indica que hay desglose completo de benchmarks y precisión en `BENCHMARKS.md` del repositorio. No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (probado en QCS6490 DragonWing, Hexagon HTP v68).
- Tamaño de binarios: 2.27 GB (`AR=1`) y 1.89 GB (`AR=64`).
- Memoria RSS en el benchmark: 379 MB.
- No está pensado para GPU convencionales ni consumer GPU: el formato QNN está orientado a la NPU Hexagon.
- Despliegue mediante ONNX Runtime con el paquete `onnxruntime-qnn` y los scripts `run_qnn_llm.py` y `qnn_multipd.py` incluidos en el repo.
- Dependencias del quickstart: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `huggingface-hub`.
- Rendimiento medido: 79.00 tokens/s en prefill de 128 tokens (`pp128`) y 4.25 tokens/s en generación de 32 tokens (`tg32`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-QC | 4B | 1024 | Binarios QNN (ONNX Runtime) | Apache-2.0 | HF, 110 descargas |
| Qwen/Qwen3-4B (base) | 4B | mayor, no especificado en esta ficha | safetensors (modelo original) | Apache-2.0 | HF |
| Otras conversiones QNN de Qwen3-4B | 4B | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos sobre alternativas comparables en formato QNN o en rendimiento sobre NPU Hexagon.

## Limitaciones y advertencias

- El contexto está limitado a 1024 tokens, mucho menor que el del modelo base; no sirve para tareas que requieran ventanas largas.
- La cuantización W4A16 y la caché KV UINT8 introducen pérdida de precisión respecto al modelo original; no se documenta el impacto en calidad.
- No se documentan capacidades de tool calling, agentes o visión; asumir que solo genera texto.
- La librería y formato (QNN) ligan el uso a NPUs Qualcomm; no es desplegable en GPU o CPU estándar con el mismo flujo.
- El proyecto es de la comunidad y no está afiliado ni respaldado por Qualcomm; los nombres Dragonwing, Hexagon y Qualcomm son marcas registradas de Qualcomm Incorporated.
- El changelog de 2026-12-29 indica que `run_qnn_llm.py` y `qnn_multipd.py` fueron reemplazados: si la NPU rechaza un archivo de pesos, ahora terminan con error en lugar de colgarse; los pesos no cambiaron.
- Posible riesgo de alucinación heredado del modelo base; no se dispone de datos específicos sobre sesgos en esta ficha.
- Verificar la licencia Apache-2.0 y el archivo NOTICE antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio relacionado: https://github.com/XylolabsInc/tensix-bfp-gptq
