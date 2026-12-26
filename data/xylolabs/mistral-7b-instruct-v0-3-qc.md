# Xylolabs/Mistral-7B-Instruct-v0.3-QC

## Resumen

Mistral-7B-Instruct-v0.3-QC es una distribucion cuantizada de Mistral-7B-Instruct-v0.3 preparada por Xylolabs para ejecutarse sobre la NPU Qualcomm Hexagon mediante ONNX Runtime QNN. El modelo mantiene la arquitectura original de Mistral (decoder de 32 capas con atencion GQA) y empaqueta los pesos en binarios de contexto QNN con cuantizacion W4A16 y cache KV en UINT8, con una longitud de contexto de 1024 tokens. El repositorio ocupa 7,6 GB y se distribuye bajo la misma licencia Apache-2.0 del modelo base.

La relevancia de este paquete es que traslada un modelo de 7.000 millones de parametros a hardware de borde como el SoC QCS6490 DragonWing, permitiendo inferencia local sin GPU dedicada. En las mediciones publicadas por el autor en ese SoC se obtienen 66,26 tokens/s de prefill (`pp128`) y 2,73 tokens/s de generacion (`tg32`), con un consumo de memoria RSS de 391 MB y 53,2 °C de temperatura.

No obstante, el autor documenta un problema conocido a 23 de diciembre de 2026: en la plataforma QCS6490 el paquete suele producir cifras incorrectas y puede perder el hilo de la conversacion; en una comprobacion con 8 preguntas cortas acerto 4, frente a las 8 del modelo original. El proyecto es comunitario e independiente, sin afiliacion con Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder, 32 capas, atencion GQA (heredada de Mistral-7B-Instruct-v0.3) |
| Parametros totales | No disponible de forma explicita (base Mistral-7B: ~7.240 millones) |
| Parametros activos | No disponible |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits); cache KV en UINT8 |
| Idiomas soportados | Ingles, frances, aleman, coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime QNN; scripts e interfaz en ONNX Runtime |
| Libreria | onnxruntime, onnxruntime-qnn |
| Tarea | Text generation |
| Tamano del repositorio | 7,6 GB |
| Hardware objetivo | NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing, modo `burst`) |
| Descargas / likes | 104 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint `c170c708c41d` de `mistralai/Mistral-7B-Instruct-v0.3`. La arquitectura subyacente es un decoder tipo transformer de 32 capas con Grouped Query Attention, de la familia Mistral-7B, afinada para instrucciones. Sobre esa base, Xylolabs genera binarios de contexto QNN compatibles con la QNN Execution Provider de ONNX Runtime, aplicando cuantizacion de pesos a 4 bits con activaciones en 16 bits (W4A16) y cache KV en UINT8.

No se documenta en la informacion disponible ningun entrenamiento adicional, ajuste fino ni proceso de RLHF/DPO propio de Xylolabs: el trabajo del publicador se limita a la conversion, cuantizacion y empaquetado para Hexagon. Las innovaciones de la pipeline original de Mistral v0.3 (por ejemplo, la ampliacion del vocabulario de 32.000 a 32.768 tokens, que anade soporte de coreano) se heredan sin cambios. El repositorio incluye un script `run_qnn_llm.py` para ejecucion directa y documentos `BENCHMARKS.md` y `NOTICE`.

## Capacidades

- Generacion de texto autoregresiva en modelos de instrucciones, con respuestas a preguntas factuales y tareas de chat de un solo turno o multi-turno dentro de 1024 tokens.
- Razonamiento basico y seguimiento de instrucciones en ingles, frances, aleman y coreano.
- Generacion de codigo y respuestas tecnicas (capacidad heredada de Mistral-7B-Instruct-v0.3, no verificada especificamente en el paquete QNN).
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime QNN, con binarios separados para `AR=1` (3,73 GB) y `AR=64` (3,61 GB).
- No se documenta soporte de tool calling, function calling, modo de razonamiento extendido (etiquetas think), vision ni audio en la informacion disponible.
- La ventana de contexto queda recortada a 1024 tokens frente a los 32.000 del modelo base, lo que limita tareas de contexto largo.

## Casos de uso

- Asistentes de voz y chat en dispositivos de borde con SoC QCS6490: el modelo cabe en el presupuesto de memoria del SoC (391 MB RSS) y corre sobre la NPU sin depender de la nube, aunque la calidad actual en esa plataforma presenta incidencias documentadas.
- Clasificacion y respuesta a preguntas de baja latencia en aplicaciones embebidas: con 66,26 tokens/s de prefill y una ventana corta de 1024 tokens, es adecuado para prompts breves y respuestas de pocos cientos de tokens.
- Extraccion de informacion estructurada de textos cortos (formularios, correos, notas) en ingles, frances, aleman o coreano, en escenarios donde no hay conectividad.
- Prototipado de inferencia on-device para desarrolladores de IA open source que quieran evaluar la ruta ONNX Runtime QNN + Hexagon antes de llevar un modelo a produccion.
- Generacion de codigo asistida offline en portatiles ARM o dispositivos con NPU Qualcomm, para completar fragmentos o explicar funciones breves, siempre con revision humana.
- Filtrado y etiquetado de texto en tiempo casi real en dispositivos autonomos (robots, gateways industriales) donde el throughput de 2,73 tokens/s en generacion es suficiente para salidas cortas.
- Benchmarking y comparacion de cuantizacion: util como referencia para medir el impacto de W4A16 + UINT8 KV frente al modelo original en tareas de respuesta factual.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 3,73 GB / 3,61 GB | 66,26 | 2,73 | 391 MB / 53,2 °C |

Resultados de calidad documentados por el autor (23-12-2026): en una comprobacion de 8 preguntas cortas en QCS6490, el paquete acerto 4 y el modelo original 8.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM no disponible para GPU: el paquete esta orientado a la NPU Qualcomm Hexagon y no incluye datos de ejecucion en CUDA.
- Tamanos de binario en disco: 3,73 GB con `AR=1` y 3,61 GB con `AR=64`; repositorio completo de 7,6 GB.
- Hardware de referencia: QCS6490 DragonWing con Hexagon HTP v68; la model card menciona ademas `onnxruntime-qnn` como requisito.
- Memoria residente medida: 391 MB RSS y 53,2 °C en el SoC de referencia.
- Rendimiento medido: 66,26 tokens/s (`pp128`) y 2,73 tokens/s (`tg32`).
- Opciones de despliegue: Python con `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`, ejecutando `run_qnn_llm.py`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- No cabe en GPU de consumo por la ruta de ejecucion: los binarios son especificos de QNN/Hexagon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Formato | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-QC | ~7B (W4A16) | 1024 | NPU Qualcomm Hexagon | QNN context binaries | Apache-2.0 |
| mistralai/Mistral-7B-Instruct-v0.3 | ~7B | 32.000 | GPU/CPU generica | safetensors | Apache-2.0 |
| Mistral-7B-Instruct-v0.3 cuantizado GGUF (comunidad) | ~7B (4-8 bits) | 32.000 | CPU/GPU via llama.cpp | GGUF | Apache-2.0 (segun derivado) |

Frente al modelo base, este paquete reduce el contexto de 32.000 a 1024 tokens y restringe la ejecucion a hardware Qualcomm, a cambio de un binario de ~3,7 GB y ejecucion en NPU de bajo consumo. Las comparativas de rendimiento con otras cuantizaciones no estan disponibles en la informacion suministrada.

## Limitaciones y advertencias

- Problema conocido (23-12-2026): en QCS6490 el paquete suele dar cifras incorrectas y puede perder el hilo; en la prueba de 8 preguntas acerto solo 4 frente a 8 del modelo original. El autor indica que esta investigando la causa.
- Contexto limitado a 1024 tokens: no apto para documentos largos, historiales extensos ni razonamiento multi-paso prolongado.
- Idiomas limitados a ingles, frances, aleman y coreano; no se documenta espanol.
- Riesgo de alucinacion y de perdida de coherencia derivado de la cuantizacion W4A16 y del recorte de contexto, agravado por la incidencia en QCS6490.
- Restriccion de licencia: Apache-2.0 permite uso comercial, pero el paquete hereda las condiciones y el NOTICE del modelo base; conviene conservar atribuciones.
- Dependencia de software especifico: `onnxruntime-qnn`, `tokenizers<1` y binarios ligados a la version de QNN/HTP; no hay ruta documentada para GPU o CPU generica.
- Proyecto comunitario e independiente: no afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Solo 104 descargas y 0 likes: adopcion muy limitada y poca validacion externa.
- No se documenta soporte de tool calling, agentes, vision ni modo de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-QC
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3 (checkpoint `c170c708c41d`)
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md incluido en el repositorio
- Licencia y avisos: LICENSE y NOTICE incluidos en el repositorio
