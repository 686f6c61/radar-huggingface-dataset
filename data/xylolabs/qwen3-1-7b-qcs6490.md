# Xylolabs/Qwen3-1.7B-QCS6490

## Resumen

Qwen3-1.7B-QCS6490 es una compilación cuantizada en formato QNN (Qualcomm Neural Network) del modelo base Qwen/Qwen3-1.7B, publicada por Xylolabs para ejecutarse sobre la NPU Hexagon de los SoC Qualcomm QCS6490, integrados en plataformas como DragonWing. El modelo se distribuye como context binaries de QNN para ONNX Runtime con el execution provider `onnxruntime-qnn`, con un decodificador GQA de 28 capas en precisión W4A16 (pesos de 4 bits, activaciones de 16 bits) y KV cache en UINT8.

El problema que resuelve es la inferencia local de un LLM de 1.700 millones de parámetros dentro de un presupuesto de memoria y cómputo propio de un SoC de borde: el binario AR=1 ocupa 1,09 GB y el AR=64 781,5 MB, con un RSS de 207 MB en ejecución. Es relevante porque demuestra que un modelo de la familia Qwen3 puede correr fuera de GPU de escritorio, con 6,73 tokens/s de generación y 190,69 tokens/s de prefill en una placa QCS6490 a 50,4 °C, una ventana de contexto de 1024 tokens y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer GQA de 28 capas (base Qwen3-1.7B), compilado a context binaries QNN para Hexagon HTP v68 |
| Parametros totales | 1.700 millones (modelo base Qwen/Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) con KV cache UINT8; artefacto AR=1 de 1,09 GB y AR=64 de 781,5 MB |
| Idiomas soportados | Inglés, chino, coreano, japonés (los tags de la ficha incluyen en, zh, ko; la card añade ja) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-1.7B) |
| Formato de pesos | Context binaries QNN para ONNX Runtime (`onnxruntime-qnn`), acompañados de `run_qnn_llm.py`; tamaño del repo 2,5 GB |
| Modelo base | Qwen/Qwen3-1.7B (commit `70d244cc86cc`) |
| Relación con el modelo base | Cuantizado (`base_model_relation: quantized`) |
| Librería | `onnxruntime` |
| Hardware objetivo | Qualcomm QCS6490 (Hexagon HTP v68, modos `burst`) |

## Arquitectura y entrenamiento

El artefacto es una compilación del modelo Qwen3-1.7B, un transformer decoder-only con atención de query agrupada (GQA) de 28 capas. No se ha reentrenado: el autor solo cuantiza y compila los pesos originales del checkpoint `70d244cc86cc` de Qwen a context binaries de QNN para la NPU Hexagon HTP v68. La precisión final combina pesos en 4 bits (W4) con activaciones en 16 bits (A16) y KV cache en UINT8, con dos variantes de binario según la longitud de autoregresión (AR=1 y AR=64). No se documentan en la información disponible los detalles de dataset de entrenamiento, número de tokens, ni si el modelo base empleó RLHF o DPO.

La innovación destacable es la propia cadena de compilación para NPU de borde: empaquetado como context binaries QNN, integración con ONNX Runtime QNN, y un runner Python (`run_qnn_llm.py`) que gestiona la carga de los binarios. El changelog de 2026-12-29 indica que el runner se reemplazó para que, si la NPU rechaza un archivo de pesos, termine con error en lugar de colgar la placa, y que se reporta explícitamente qué archivos se omiten cuando falta alguno; los pesos no cambiaron.

## Capacidades

- Generación de texto autoregresiva en inglés, chino, coreano y japonés.
- Razonamiento y respuesta a preguntas: el autor reporta 79 aciertos de 92 preguntas de test, frente a 82 del modelo original, con 4 de 96 preguntas excluidas porque sus contenidos aparecían en los prompts de calibración.
- Instrucciones en lenguaje natural mediante prompt de texto plano en el runner incluido.
- Ejecución local en SoC Qualcomm QCS6490 aprovechando la NPU Hexagon.
- No se documenta en la información disponible soporte de tool calling, function calling, modo agente, visión, audio ni modo de razonamiento extendido específico.

## Casos de uso

- Asistentes de voz o texto embebidos en dispositivos de borde: el modelo cabe en 207 MB de RSS y 781,5–1.090 MB de binario, por lo que se puede desplegar en placas con QCS6490 sin GPU dedicada ni conexión a la nube.
- Atención al cliente local en idiomas asiáticos e inglés: al soportar en, zh, ko y ja, permite respuestas multilingües en terminales, kioscos o dispositivos industriales, con la limitación de 1024 tokens de contexto.
- Generación de resúmenes y clasificación de texto en cámaras inteligentes o pasarelas IoT: la tasa de prefill de 190,69 tokens/s permite procesar prompts de hasta 128 tokens en menos de un segundo antes de generar la respuesta.
- Automatización de documentación técnica en entornos sin conectividad: el modelo se integra mediante un runner Python de pocas líneas (`run_qnn_llm.py`), lo que facilita incluirlo en scripts de procesamiento por lotes.
- Pruebas de concepto de LLM en robótica y drones con QCS6490: el reducido consumo de memoria deja margen para el resto de procesos del sistema y la temperatura medida de 50,4 °C indica un margen térmico razonable.
- Benchmarking y validación de cuantización W4A16 en NPU: el repositorio `XylolabsInc/npu-benchmarks` y la guía del Model Zoo permiten reproducir las mediciones y comparar configuraciones AR=1 y AR=64.

## Benchmarks y rendimiento

Resultados medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precisión | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
| --- | --- | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1,09 GB / 781,5 MB | 190,69 | 6,73 | 207 MB / 50,4 °C |

Evaluación de calidad reportada en la model card: 79 respuestas correctas de 92 preguntas de test frente a 82 del modelo sin cuantizar; 4 preguntas de 96 se excluyeron porque su contenido figuraba en los prompts de calibración. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS6490 con NPU Hexagon HTP v68; no se documenta soporte para GPU convencionales ni CPU de escritorio.
- Memoria: 1,09 GB de binario en AR=1 o 781,5 MB en AR=64, con un RSS de 207 MB durante la inferencia medida.
- No cabe en consumer GPU ni en GPU de centro de datos: el formato QNN está compilado para la NPU Hexagon, no para CUDA o ROCm.
- Software: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`.
- Despliegue: descarga con `hf download` y ejecución con `run_qnn_llm.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 190,69 tokens/s de prefill (`pp128`) y 6,73 tokens/s de generación (`tg32`) en QCS6490 DragonWing en modo `burst`.
- Térmica: 50,4 °C en la medición de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Observaciones |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-QCS6490 | 1,7 B (W4A16) | 1024 | QNN / Hexagon NPU QCS6490 | Apache-2.0 | 79/92 en el test del autor; 6,73 tok/s generación |
| Qwen/Qwen3-1.7B | 1,7 B (BF16) | Mayor que 1024 según el modelo base (dato no disponible en esta ficha) | safetensors / GPU o CPU | Apache-2.0 | 82/92 en el test del autor; no ejecuta en NPU Hexagon sin compilación |
| Otras compilaciones QNN de Qwen3-1.7B | 1,7 B | No disponible | QNN / Hexagon | Apache-2.0 | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Contexto muy reducido: 1024 tokens, insuficiente para conversaciones largas, documentos extensos o agentes multi-paso.
- Calidad degradada por cuantización: la card reporta 79 aciertos frente a 82 del modelo original, además de 4 preguntas excluidas de la evaluación por contaminación de los prompts de calibración.
- Hardware exclusivo: los context binaries QNN solo funcionan en NPU Hexagon HTP v68 (QCS6490); no son portables a GPU, CPU ni a otras NPU sin recompilación.
- Idiomas: la licencia y los idiomas declarados son en, zh, ko y ja; no hay garantía documentada de rendimiento en castellano.
- Riesgo de alucinación heredado del modelo base de 1,7 B parámetros, agravado por la cuantización W4.
- Restricciones de licencia: Apache-2.0 permite uso comercial; deben conservarse LICENSE y NOTICE del repositorio.
- Advertencia de marcas: proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- Estabilidad del runtime: el runner anterior podía colgar la placa si la NPU rechazaba un archivo de pesos; se recomienda usar la versión de `run_qnn_llm.py` del changelog de 2026-12-29.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de ellas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-QCS6490
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de referencia mencionado en la card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks del repositorio: BENCHMARKS.md (ruta dentro del repositorio de Hugging Face)
- Licencia: LICENSE y NOTICE dentro del repositorio de Hugging Face
