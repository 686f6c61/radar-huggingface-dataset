# Xylolabs/Qwen3.5-2B-QC

## Resumen

Xylolabs/Qwen3.5-2B-QC es una distribucion cuantizada de Qwen/Qwen3.5-2B preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime con el backend QNN (onnxruntime-qnn). El modelo base es un decoder causal de 2B parametros con arquitectura hibrida: 18 capas de Gated DeltaNet (atencion lineal) y 6 capas de Gated Attention con Partial-RoPE y GQA, organizadas en 24 capas totales con dimension oculta de 2048.

El paquete no contiene pesos en formato Transformers, sino context binaries QNN precompilados para Hexagon HTP: dos binarios con pesos compartidos en configuraciones AR=8 y AR=1, cuantizados con GPTQ en esquema W4A16 con proteccion W8 por canal en proyecciones sensibles, estado recurrente en UINT16 y cache KV en UINT8, mas una LM head W8A16 en dos partes y tres dominios de proteccion FastRPC. La longitud de contexto de los binarios es 1024 tokens, frente a los 262144 tokens nativos del modelo base.

Su relevancia es practica: permite ejecutar un modelo de 2B con atencion lineal hibrida en hardware movil y embebido Qualcomm (probado en QCS6490 DragonWing, HTP v68) sin GPU dedicada, con un footprint de binarios de 1220.5 MB y un RSS de 484 MB. Es un proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder causal hibrido: 18 capas Gated DeltaNet (atencion lineal) + 6 capas Gated Attention (Partial-RoPE, GQA) sobre 24 capas; FFN con dimension intermedia 6144; hidden 2048 |
| Parametros totales | 2B (modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 1024 tokens en los context binaries QNN (262144 tokens nativos en el modelo base) |
| Tipos de cuantizacion | GPTQ W4A16 con proteccion W8 por canal en proyecciones sensibles; LM head W8A16; estado recurrente UINT16; cache KV UINT8 |
| Idiomas soportados | Ingles, chino, coreano y multilingue (el modelo base declara soporte para 201 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Context binaries QNN para Hexagon HTP (libreria onnxruntime / onnxruntime-qnn), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea un layout hibrido de 6 bloques, cada uno compuesto por 3 sub-bloques de (Gated DeltaNet seguido de FFN) y 1 sub-bloque de (Gated Attention seguido de FFN), lo que da 24 capas en total. Las capas Gated DeltaNet usan atencion lineal con 16 cabezas para V y 16 para QK, con dimension de cabeza 128. Las capas Gated Attention usan GQA con 8 cabezas de consulta y 2 de clave/valor, dimension de cabeza 256 y dimension de Rotary Position Embedding de 64 (Partial-RoPE). El token embedding tiene 248320 entradas (con padding) y esta atado a la salida de la LM head. El modelo se entreno con MTP (multi-token prediction) multi-paso.

Segun la documentacion del modelo base, Qwen3.5 se entreno con fusion temprana de tokens multimodales (base vision-lenguaje unificada), con RL escalado en entornos de millones de agentes y distribuciones de tareas progresivamente complejas. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. La cuantizacion de Xylolabs es posterior al entrenamiento: GPTQ W4A16 con proteccion W8 por canal en las proyecciones identificadas como sensibles, y compilacion a context binaries QNN con pesos compartidos entre las variantes AR=8 y AR=1 para reducir el tamano total.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino, coreano y otros idiomas (el modelo base declara cobertura de 201 idiomas y dialectos).
- Razonamiento y resolucion de tareas de lenguaje natural, segun las capacidades declaradas para la familia Qwen3.5.
- Generacion de codigo y tareas de programacion, heredadas del modelo base.
- Capacidades de agentes y razonamiento multi-paso, con soporte de RL para entornos de agentes en el modelo base.
- Capacidades multimodales (vision) en el modelo base Qwen3.5-2B; los binarios QNN publicados en este repo estan etiquetados como text-generation y no documentan ejecucion del encoder de vision.
- Multi-token prediction (MTP) entrenado en el modelo base.
- Ejecucion en NPU Hexagon via ONNX Runtime QNN con decodificacion especulativa por lotes (AR=8) y modo autoregresivo (AR=1).

## Casos de uso

- Asistentes embebidos en dispositivos moviles y edge con SoC Qualcomm (QCS6490 y similares): el modelo corre en la NPU Hexagon sin GPU dedicada, con 484 MB de RSS, lo que permite integrarlo en aplicaciones Android o Linux embebido con presupuesto de memoria reducido.
- Clasificacion y resumen de texto en el dispositivo: con 1024 tokens de contexto y 7.27 tok/s de decodificacion, es adecuado para tareas de resumen corto, extraccion de entidades o etiquetado que no requieren baja latencia estricta ni contexto largo.
- Prefill por lotes en pipelines de procesamiento offline: el modo AR=8 alcanza 43.22 tok/s de prefill en pp128, util para procesar lotes de prompts cortos en dispositivos con NPU y sin conexion a la nube.
- Prototipado de aplicaciones de agentes en hardware edge: el modelo base soporta razonamiento multi-paso y tool calling en la familia Qwen3.5; en este paquete hay que validar el soporte de plantillas de herramientas, ya que la model card no lo documenta para los binarios QNN.
- Evaluacion de cuantizacion y despliegue QNN: el repo sirve como referencia reproducible (script run_qwen3_5_qcs6490.py con modo --bench) para medir el impacto de GPTQ W4A16 y de la comparticion de pesos AR=8/AR=1 en un modelo hibrido de atencion lineal.
- Investigacion sobre atencion lineal en hardware especializado: las 18 capas Gated DeltaNet con estado recurrente UINT16 permiten estudiar el comportamiento de modelos hibridos en NPU de bajo consumo y comparar con implementaciones en GPU.
- Fine-tuning y experimentacion en el modelo base: aunque este repo solo distribuye binarios QNN, la model card del base indica que su uso previsto incluye prototipado, fine-tuning especifico de tarea e investigacion.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `pp128` / `tg32`, `ctx_len=1024`, 3-PD con pesos compartidos AR=8/AR=1):

| Hardware | Precision | Binarios (shards+cabeza) | Prefill (pp128) | Decode (tg32) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + W8 head | 1220.5 MB | 9.40 tok/s (AR=1) / 43.22 tok/s (AR=8) | 7.27 tok/s | 484 MB / 50.4 C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible para esta distribucion cuantizada. El modelo base Qwen3.5-2B incluye tablas de benchmark en su model card, pero no se han transcrito en la informacion proporcionada.

## Requisitos de hardware

- VRAM/NPU: no aplica VRAM; el modelo se ejecuta en la NPU Hexagon HTP. Los binarios ocupan 1220.5 MB en disco y el pico de RSS medido es de 484 MB.
- GPU recomendadas: no aplica; el paquete esta compilado para Hexagon HTP v68. No hay pesos en safetensors ni GGUF en este repo para ejecutar en GPU.
- Consumer GPU: no cabe ni esta soportado en este formato; para ejecutar Qwen3.5-2B en GPU habria que usar el modelo base en formato Transformers.
- Opciones de despliegue: ONNX Runtime con el backend QNN (onnxruntime-qnn) sobre dispositivos Qualcomm; el script incluido run_qwen3_5_qcs6490.py sirve de referencia. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con estos binarios.
- Latencia y throughput medidos: prefill 9.40 tok/s en AR=1 y 43.22 tok/s en AR=8; decode 7.27 tok/s. Temperatura del dispositivo: 50.4 C en la prueba citada.
- Dependencias: onnxruntime, onnxruntime-qnn, numpy, tokenizers<1 y huggingface-hub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-QC | 2B | 1024 tokens (binarios QNN); 262144 nativos en el base | Context binaries QNN | NPU Hexagon HTP | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B | 2B | 262144 tokens | safetensors (Transformers) | GPU y CPU, vLLM, SGLang, KTransformers | Apache 2.0 | Hugging Face |
| Distribuciones QNN equivalentes de otros modelos de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de calidad ni de rendimiento frente a otras distribuciones QNN en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto efectivo limitado a 1024 tokens en los binarios QNN, pese a los 262144 tokens nativos del modelo base; esto descarta casos de uso que requieran ventanas largas.
- Es una cuantizacion W4A16 con GPTQ: la perdida de calidad acumulada frente al modelo base no esta cuantificada con benchmarks en la informacion disponible.
- No se ha documentado el soporte de tool calling, plantillas de chat ni modo de pensamiento en los binarios QNN, aunque el modelo base pueda soportarlos; hay que validarlo antes de usarlos en produccion.
- Las capacidades de vision del modelo base no estan documentadas como activas en este paquete, etiquetado como text-generation.
- Dependencia fuerte de hardware Qualcomm: solo ejecutable en NPU Hexagon con el backend QNN; no hay ruta de ejecucion en GPU ni en CPU documentada.
- Requiere la version especifica de tokenizers (<1) y controlar revisiones de los pesos del modelo base (commit 15852e8c1636) para reproducibilidad.
- Riesgo de alucinacion y sesgos: no hay evaluacion especifica para esta distribucion; se heredan las limitaciones del modelo base, no detalladas en la informacion proporcionada.
- Licencia Apache 2.0 permisiva para uso comercial, pero el proyecto es comunitario e independiente y no esta afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni historial de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B (revision 15852e8c1636: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c1636)
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-5-2b-qc/
- Repositorio de benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
