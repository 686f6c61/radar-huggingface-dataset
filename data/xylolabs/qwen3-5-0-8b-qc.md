# Xylolabs/Qwen3.5-0.8B-QC

## Resumen
Qwen3.5-0.8B-QC es una cuantización en formato de context binaries para la NPU Hexagon de Qualcomm del modelo base Qwen/Qwen3.5-0.8B, publicada por Xylolabs. No es un modelo entrenado desde cero: es un artefacto de despliegue que empaqueta los pesos del modelo de 0,8B en binarios QNN (`W8A16`) ejecutables mediante `onnxruntime-qnn` sobre aceleradores HTP v68, con estado recurrente en `UINT16` y caché KV en `UINT8`.

El interés de esta ficha radica en que combina dos cosas poco habituales en el ecosistema open source: por un lado, la arquitectura híbrida Gated DeltaNet de Qwen3.5 (18 capas de atención lineal y 6 capas de Gated Attention con Partial-RoPE y GQA), y por otro, una ruta de despliegue en NPU de bajo consumo orientada a dispositivos edge como la plataforma QCS6490 DragonWing. El modelo base declara 262.144 tokens de contexto nativo y soporte para 201 idiomas y dialectos.

El repositorio ocupa 3,8 GB e incluye dos context binaries con pesos compartidos (`AR=8` y `AR=1`) más una cabeza LM, repartidos entre dos dominios de protección FastRPC y con una ventana de contexto de 1.024 tokens en la configuración medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder híbrido: 24 capas, 6 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)); Gated DeltaNet con 16 cabezas lineales para V y 16 para QK, dimensión de cabeza 128; Gated Attention con 8 cabezas Q y 2 KV, dimensión 256, RoPE parcial de dimensión 64; FFN con dimensión intermedia 3584; MTP entrenado con varios pasos |
| Parametros totales | 0,8B (modelo base); dimensión oculta 1024; embedding de tokens 248.320 (con padding) |
| Parametros activos | no disponible (la model card no describe configuración MoE para esta variante) |
| Longitud de contexto | 262.144 tokens nativos en el modelo base; 1.024 tokens (`ctx_len=1024`) en los context binaries QNN publicados |
| Tipos de cuantizacion | `W8A16` en los context binaries QNN; estado recurrente `UINT16`; caché KV `UINT8` |
| Idiomas soportados | en, zh, ko y multilingüe (la model card del base cita 201 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX / context binaries QNN para `onnxruntime-qnn` (no safetensors ni GGUF en este repo) |

## Arquitectura y entrenamiento
La arquitectura del modelo base es un transformer causal híbrido que alterna capas de Gated DeltaNet (atención lineal con estado recurrente, 18 de las 24 capas) con capas de Gated Attention clásica (6 capas) que emplean GQA y RoPE parcial de 64 dimensiones sobre cabezas de 256. El FFN tiene dimensión intermedia 3584 y la salida LM está atada al embedding de tokens. El modelo se entrenó con multi-token prediction (MTP) en varios pasos, y la model card del base menciona entrenamiento multimodal con fusión temprana (un codificador de visión en el modelo completo) y escalado de RL sobre entornos multiagente.

Sobre el proceso de cuantización de esta variante concreta no hay detalle en la información disponible: la model card indica que los binarios se particionaron en dos context binaries con pesos compartidos (`AR=8` y `AR=1`), repartidos en dos dominios de protección FastRPC, con una cabeza LM `W8A16`. No se documentan tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generación de texto autoregresiva con decodificación en NPU Hexagon vía `onnxruntime-qnn`.
- Razonamiento, código y matemáticas heredados del modelo base Qwen3.5-0.8B.
- Capacidades de visión declaradas en el modelo base (codificador de visión con fusión temprana); no se especifica si la ruta QNN las expone.
- Soporte multilingüe: inglés, chino, coreano y cobertura multilingüe amplia según la model card del base.
- Ejecución con dos context binaries complementarios: `AR=8` para prefill y `AR=1` para decodificación, con pesos compartidos.
- No se documenta en la información disponible soporte de tool calling, function calling ni modo de razonamiento explícito con etiquetas think.

## Casos de uso
- Inferencia en dispositivos edge con NPU Qualcomm: el modelo está empaquetado para ejecutarse sobre Hexagon HTP v68 con `onnxruntime-qnn`, lo que permite desplegar generación de texto en hardware embebido sin GPU dedicada y con un consumo medido de 394 MB de RSS.
- Asistentes locales de bajo consumo en dispositivos DragonWing (QCS6490): con 9,31 tok/s de decodificación y 48,1 °C de temperatura, es adecuado para asistentes de voz o texto en dispositivos con restricciones térmicas y de memoria.
- Prototipado de pipelines de cuantización QNN: el repositorio sirve como referencia reproducible para particionar un modelo híbrido DeltaNet en context binaries `AR=8`/`AR=1` con pesos compartidos y dos dominios FastRPC.
- Evaluación de arquitecturas híbridas en hardware real: permite medir el comportamiento de Gated DeltaNet frente a Gated Attention en términos de throughput de prefill (10,88 tok/s con `AR=1` y 47,94 tok/s con `AR=8`) y decodificación.
- Generación de texto multilingüe en inglés, chino y coreano en aplicaciones embebidas con contexto corto (1.024 tokens), como resúmenes, respuestas a consultas o clasificación.
- Base para fine-tuning específico de tarea: al derivar de un modelo de 0,8B con licencia Apache 2.0, puede adaptarse antes de re-cuantizar a QNN para dominios concretos.
- Benchmarking de NPU: el repositorio `XylolabsInc/npu-benchmarks` y el script `run_qwen3_5_qcs6490.py --bench` permiten reproducir las cifras publicadas en QCS6490.

## Benchmarks y rendimiento

| Hardware | Precisión | Binarios (shards+cabeza) | Prefill (`pp128`) | Decode (`tg32`) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing (Hexagon HTP v68, modo `burst`) | W8A16 | 774,1 MB | 10,88 tok/s (`AR=1`) / 47,94 tok/s (`AR=8`) | 9,31 tok/s | 394 MB / 48,1 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible para esta variante cuantizada.

## Requisitos de hardware
- VRAM/RAM: los binarios QNN ocupan 774,1 MB (shards más cabeza) y el proceso consume 394 MB de RSS en la configuración medida; el repositorio completo pesa 3,8 GB.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68, probado en QCS6490 DragonWing en modo `burst`.
- GPU: no aplica; el artefacto está orientado a `onnxruntime-qnn`, no a CUDA ni a GPU de consumo.
- Despliegue: `onnxruntime` + `onnxruntime-qnn` + `numpy` + `tokenizers` + `huggingface-hub`; script de referencia `run_qwen3_5_qcs6490.py`. Para el modelo base en formato Transformers se citan vLLM, SGLang y KTransformers, pero no para estos binarios QNN.
- Latencia y throughput: prefill de 10,88 tok/s (`AR=1`) y 47,94 tok/s (`AR=8`) con `pp128`; decodificación de 9,31 tok/s con `tg32`; temperatura de 48,1 °C.
- Contexto efectivo en esta variante: 1.024 tokens, muy por debajo de los 262.144 nativos del modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-QC | 0,8B | 1.024 tokens en QNN (262.144 nativos en el base) | Context binaries QNN para Hexagon NPU | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-0.8B | 0,8B | 262.144 tokens nativos | Safetensors / Transformers, vLLM, SGLang, KTransformers | Apache 2.0 | Hugging Face (modelo base oficial) |
| Otras cuantizaciones de Qwen3.5-0.8B (GGUF, ONNX genérico) | 0,8B | Según configuración | GGUF / ONNX CPU-GPU | Apache 2.0 (heredada) | no disponible en la información proporcionada |

La comparativa se limita al modelo base y a formatos de cuantización genéricos, ya que la información disponible no incluye otros artefactos QNN comparables.

## Limitaciones y advertencias
- Contexto efectivo reducido a 1.024 tokens en los binarios publicados, frente a los 262.144 nativos del modelo base; no sirve para tareas de contexto largo sin recompilar con otro `ctx_len`.
- El modelo base declara explícitamente que, por su escala de 0,8B, está pensado para prototipado, fine-tuning específico de tarea e investigación, no para producción de alta exigencia.
- Riesgo de alucinación propio de un modelo de 0,8B; no hay benchmarks de calidad publicados para esta variante que permitan acotarlo.
- Dependencia fuerte de hardware Qualcomm Hexagon HTP v68 y de `onnxruntime-qnn`; no es portable a GPU NVIDIA/AMD ni a CPU sin reconvertir.
- La cuantización `W8A16` con estado recurrente `UINT16` y caché KV `UINT8` puede degradar la precisión respecto al modelo base; no se documenta la pérdida medida.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio por si hay avisos adicionales.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explícito en esta variante.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-5-0-8b-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantización Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
