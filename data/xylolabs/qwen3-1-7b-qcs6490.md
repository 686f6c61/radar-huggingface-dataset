# Xylolabs/Qwen3-1.7B-QCS6490

## Resumen

`Xylolabs/Qwen3-1.7B-QCS6490` es una compilación de contexto QNN (Qualcomm Neural Network) del modelo base `Qwen/Qwen3-1.7B`, preparada por Xylolabs para ejecutarse sobre la NPU Hexagon (HTP v68) de la plataforma Qualcomm QCS6490 DragonWing. El objetivo es llevar un modelo de lenguaje de 1,7 mil millones de parámetros a un chip de borde mediante ONNX Runtime con el execution provider `onnxruntime-qnn`, sin depender de GPU dedicada.

La build aplica cuantización de pesos W4A16 con caché KV en UINT8 y una longitud de contexto fijada en 1024 tokens. Según la model card, el modelo responde correctamente 79 de 92 preguntas de una prueba propia (frente a 82 del modelo original), quedando cuatro preguntas de 96 excluidas porque sus enunciados aparecían en los prompts de calibración. El repositorio ocupa 2,5 GB e incluye un script de ejecución (`run_qnn_llm.py`).

Es relevante ahora porque el soporte de LLM vía `onnxruntime-qnn` en NPUs Hexagon permite desplegar generación de texto con tooling estándar (ONNX Runtime + `tokenizers`) en dispositivos de borde, un nicho donde las alternativas son cuantizaciones GGUF para CPU o modelos propietarios del fabricante. La licencia Apache-2.0 heredada del modelo base facilita su redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 28 capas con GQA (derivada de Qwen3-1.7B) |
| Parametros totales | 1,7 mil millones (modelo base Qwen/Qwen3-1.7B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | Pesos W4A16, caché KV UINT8, binarios de contexto QNN (precisión nominal de la build: W4A16 + UINT8 KV) |
| Idiomas soportados | en, zh, ko (tag del repo: también ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para Hexagon NPU + ONNX, con runner `onnxruntime-qnn` |

## Arquitectura y entrenamiento

La build conserva la arquitectura del decodificador Qwen3-1.7B: 28 capas con atención de consulta agrupada (GQA). La adaptación para NPU consiste en exportar y cuantizar el modelo a binarios de contexto QNN específicos para Hexagon HTP v68, con pesos en W4A16 y caché KV en UINT8. No se añaden mecanismos propios de decodificación especulativa ni atención lineal; el contexto se limita a 1024 tokens, muy por debajo de la ventana del modelo base.

No hay información disponible sobre el proceso de cuantización (algoritmo exacto, hiperparámetros, dataset de calibración), sobre datos de entrenamiento, ni sobre ajustes de RLHF/DPO. La model card indica únicamente que cuatro de las 96 preguntas de su prueba quedaron excluidas por aparecer en los prompts de calibración, lo que sugiere un calibrado con prompts en dominio general. La cuantización provoca una caída de 82 a 79 aciertos en esa prueba interna.

## Capacidades

- Generación de texto en inglés, chino y coreano, con tag adicional de japonés en el repositorio.
- Razonamiento y generación de código heredados de Qwen3-1.7B.
- Conversación multi-turno limitada a la ventana efectiva de 1024 tokens.
- Etiquetas think del modelo base Qwen3 (el modo de razonamiento puede consumir parte del presupuesto de contexto).
- Ejecución de inferencia autónoma en NPU Hexagon vía ONNX Runtime (`onnxruntime-qnn`), sin GPU dedicada.
- Soporte para prompts de longitud moderada: en el benchmark `pp128` se midieron 190,69 tokens/s de prefill.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni visión.

## Casos de uso

- Asistentes de voz o texto en dispositivos de borde con SoC Qualcomm: emplear el modelo en NPU Hexagon permite inferencia offline de 6,73 tokens/s en un paquete de generación de 32 tokens, útil para respuestas cortas en robótica, wearables o electrodomésticos conectados.
- Automatización de consultas cortas en atención al cliente: el contexto de 1024 tokens y el prefill de 190,69 tokens/s permiten respuestas rápidas a preguntas de FAQ sin salir del dispositivo, evitando latencia de red y exposición de datos.
- Clasificación y resumen en pipelines de producción en el borde: ejecutar el modelo sobre QCS6490 libera la CPU para otras tareas y consume 207 MB de RSS en el benchmark, adecuado para gateways industriales.
- Prototipado de aplicaciones de lenguaje con ONNX Runtime: el repositorio incluye `run_qnn_llm.py`, que permite verificar la calidad de la build antes de integrarla en un sistema mayor.
- Evaluación interna de cuantizaciones W4A16 sobre NPU: comparar la calidad de esta build (79 aciertos de 92 en la prueba del autor) con el modelo original (82) para calibrar compromisos de precisión y rendimiento.
- Generación de contenido en idiomas asiáticos en entornos sin conectividad: los idiomas chino y coreano permiten resúmenes o respuestas locales en despliegues de Asia oriental.
- Despliegue de razonamiento ligero en dispositivos con restricciones térmicas: la medición del autor registra 50,4 °C en `burst`, lo que ayuda a decidir si el chip soporta cargas continuas frente a ráfagas.

## Benchmarks y rendimiento

Prueba interna del autor (sin detalles del dataset):

| Modelo | Aciertos | Preguntas evaluadas |
|---|---|---|
| Qwen/Qwen3-1.7B (original) | 82 | 92 |
| Xylolabs/Qwen3-1.7B-QCS6490 | 79 | 92 |

La model card aclara que cuatro de 96 preguntas se excluyeron porque sus enunciados figuraban en los prompts de calibración.

Benchmark de hardware del autor (QCS6490 DragonWing, Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precisión | Tamaño de binario (AR=1 / AR=64) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temperatura |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1,09 GB / 781,5 MB | 190,69 | 6,73 | 207 MB / 50,4 °C |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/espacio de memoria: el modelo cuantizado requiere unos 781,5 MB en modo `AR=64` y 1,09 GB en `AR=1`, con un RSS medido de 207 MB durante la ejecución.
- GPU/dispositivo recomendado: QCS6490 DragonWing con NPU Hexagon HTP v68; no es un binario para GPU de sobremesa ni para CPU genérica.
- Consumer GPU: no procede; el modelo está compilado para el backend QNN, no para CUDA ni ROCm.
- Despliegue: `onnxruntime` + `onnxruntime-qnn` (necesita `fastrpc` 1.0.7 en la placa y el paquete `fastrpc-dev`), cargando los binarios de contexto QNN. El runner oficial es `run_qnn_llm.py` incluido en el repo.
- Latencia y throughput: aproximadamente 190,69 tokens/s en prefill (`pp128`) y 6,73 tokens/s en generación (`tg32`), medidos en modo `burst` y con contexto de 1024.
- Nota de la model card: con la versión anterior de `run_qnn_llm.py`, si la NPU rechazaba un fichero de pesos el proceso podía colgar la placa; la versión de 2026-12-29 evita ese bloqueo y avisa de los ficheros omitidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Naturaleza / backend | Datos de rendimiento |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-QCS6490 | 1,7B | 1024 | Apache-2.0 | Cuantizado para NPU Hexagon (QNN) | 79/92 en prueba del autor; 6,73 tok/s en QCS6490 |
| Qwen/Qwen3-1.7B | 1,7B | No disponible en la información | Apache-2.0 | Modelo base en safetensors/GGUF estándar | 82/92 en la prueba del autor |
| Otras builds Qwen3-1.7B cuantizadas (GGUF/ONNX) | 1,7B | Variable | Apache-2.0 | Pensadas para CPU/GPU | no disponible |

La comparativa directa con alternativas de la misma clase (por ejemplo, cuantizaciones GGUF para llama.cpp) no está disponible en la información proporcionada. Lo único contrastable es la pérdida de calidad de esta build respecto al modelo base: tres aciertos menos en 92 preguntas.

## Limitaciones y advertencias

- La cuantización W4A16 reduce la calidad respecto al modelo original: 79 aciertos frente a 82 en la prueba del autor, con datos de calibración que solapan enunciados de la propia evaluación.
- El contexto útil se limita a 1024 tokens, muy por debajo de la ventana de Qwen3-1.7B, lo que impide conversaciones o documentos largos.
- El rendimiento de generación (6,73 tokens/s) es bajo para aplicaciones interactivas que requieran respuestas extensas.
- El modelo está ligado a una única plataforma (QCS6490 / Hexagon HTP v68); no es portable a otras NPUs ni a GPU sin recompilación.
- Riesgo de alucinación inherente a modelos de 1,7B, agravado por la cuantización.
- La model card advierte de que una versión antigua del runner podía colgar la placa al rechazar la NPU un fichero de pesos; es necesario usar la versión de 2026-12-29 o posterior.
- El proyecto es comunitario e independiente; no está afiliado a Qualcomm. Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- Licencia Apache-2.0 heredada de Qwen3-1.7B; se debe consultar el fichero NOTICE del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-QCS6490
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-qc/
- Repositorio de benchmarks en NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del método de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
