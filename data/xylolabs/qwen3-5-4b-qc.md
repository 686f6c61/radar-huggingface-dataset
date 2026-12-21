# Xylolabs/Qwen3.5-4B-QC

## Resumen

Qwen3.5-4B-QC es una compilación cuantizada para NPU Qualcomm Hexagon del modelo Qwen3.5-4B de Qwen (Alibaba), publicada por Xylolabs. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: los pesos originales de Qwen3.5-4B se han convertido a binarios de contexto QNN ejecutables en aceleradores Hexagon mediante `onnxruntime-qnn`, con cuantización GPTQ W4A16.

El modelo base es un transformer híbrido de 4.000 millones de parámetros con 32 capas que combina 24 capas de Gated DeltaNet (atención lineal con estado recurrente) y 8 capas de Gated Attention con Partial-RoPE y GQA. El contexto nativo de Qwen3.5-4B es de 262.144 tokens, extensible hasta 1.010.000, aunque esta compilación concreta fija `ctx_len=1024` en sus binarios.

Su relevancia es práctica: permite ejecutar un LLM de 4B en hardware de borde con NPU Hexagon (por ejemplo, QCS6490 DragonWing) sin GPU dedicada, con un consumo de memoria RSS de 666 MB y temperaturas de 49,3 °C en las pruebas del autor. Es un proyecto comunitario independiente, no afiliado a Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas Gated DeltaNet + 8 capas Gated Attention (Partial-RoPE GQA) |
| Parametros totales | 4B (modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no se indica que sea MoE en esta variante) |
| Longitud de contexto | 262.144 tokens nativos en el modelo base, extensible a 1.010.000; `ctx_len=1024` en los binarios QNN de esta compilación |
| Tipos de cuantizacion | GPTQ W4A16 con protección W8 per-channel en proyecciones sensibles; LM head W8A16 en dos partes; estado recurrente UINT16 y KV cache UINT8 |
| Idiomas soportados | en, zh, ko, multilingual (el modelo base declara 201 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN para onnxruntime-qnn (4 binarios weight-shared AR=8/AR=1 en 5 dominios FastRPC) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida: 8 bloques compuestos por 3 capas de Gated DeltaNet seguidas de 1 capa de Gated Attention, con FFN intermedio de dimensión 9216 y dimensión oculta de 2560. Las capas DeltaNet usan 32 cabezas lineales para V y 16 para QK con dimensión de cabeza 128; las capas de atención usan 16 cabezas Q y 4 KV con dimensión 256 y RoPE parcial de 64 dimensiones. El vocabulario es de 248.320 tokens (padded) y el LM head está atado a los embeddings. Incluye MTP (multi-token prediction) entrenado con múltiples pasos.

Según la documentación de Qwen3.5, el entrenamiento combina pre-entrenamiento y post-entrenamiento con fusión temprana multimodal (visión-lenguaje), RL escalado a entornos de millones de agentes y una infraestructura de entrenamiento multimodal con cerca del 100 % de eficiencia respecto a texto puro. No se detallan en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset.

La compilación de Xylolabs aplica GPTQ W4A16 sobre las proyecciones del decoder, con protección W8 per-channel en proyecciones sensibles, y divide el LM head en dos partes W8A16. Los binarios se reparten en 5 dominios de protección FastRPC con pesos compartidos en configuraciones AR=8 y AR=1.

## Capacidades

- Generación de texto causal en inglés, chino, coreano y multilingüe (el modelo base declara cobertura de 201 idiomas y dialectos).
- Razonamiento, código, matemáticas y comprensión visual según las capacidades declaradas del modelo base Qwen3.5-4B (que incluye encoder de visión en su versión original; esta compilación QNN es de text-generation).
- Modo de razonamiento con etiquetas think (heredado del modelo base).
- Capacidad de predicción multi-token (MTP) en el modelo base.
- Soporte de agentes y razonamiento multi-paso según las mejoras de RL del modelo base.
- Tool calling / function calling: no disponible en la información proporcionada para esta compilación.
- Capacidades multimodales (visión): presentes en el modelo base, no confirmadas en esta compilación QNN.

## Casos de uso

- Inferencia en dispositivos de borde con NPU Hexagon: el modelo está compilado específicamente para `onnxruntime-qnn` y se ejecuta en SoCs como QCS6490 DragonWing, lo que permite LLM local en hardware sin GPU dedicada con 666 MB de RSS.
- Asistentes embebidos en dispositivos IoT o industriales: con 4B de parámetros y cuantización W4A16, cabe en memoria de sistemas con recursos limitados y ofrece generación de texto en inglés, chino y coreano.
- Prototipado de pipelines de texto en Windows on ARM o plataformas Qualcomm: la integración con `onnxruntime-qnn` permite desplegar sin depender de CUDA ni de servidores en la nube.
- Evaluación de cuantización GPTQ W4A16 en producción: útil para investigadores que quieran medir la degradación de calidad de un modelo de 4B cuantizado a 4 bits en tareas de generación.
- Aplicaciones multilingües ligeras: el modelo base cubre 201 idiomas y dialectos, adecuado para traducción o generación en entornos con restricciones de memoria.
- Benchmarking de NPUs Qualcomm: el repositorio incluye scripts de benchmark (`run_qwen3_5_qcs6490.py --bench`) para medir prefill y decode en hardware Hexagon.

## Benchmarks y rendimiento

Datos medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `pp128` / `tg32`, `ctx_len=1024`, 5-PD weight-shared AR=8/AR=1):

| Hardware | Precision | Binarios (shards+head) | Prefill (`pp128`, AR=1) | Decode (`tg32`) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + W8 head | 2.473,6 MB | 3,93 tok/s | 3,42 tok/s | 666 MB / 49,3 °C |

No se han publicado en la información disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para esta compilación cuantizada ni para el modelo base Qwen3.5-4B en el texto proporcionado.

## Requisitos de hardware

- VRAM/RAM: los binarios QNN ocupan 2.473,6 MB en disco; el RSS medido en ejecución es de 666 MB.
- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing). No está pensado para GPU NVIDIA ni para ejecución en CPU convencional.
- GPU recomendadas: no aplica; el artefacto es específico para NPU Qualcomm. Para el modelo base Qwen3.5-4B en formato Transformers se recomendarían GPUs con al menos 8-16 GB de VRAM según cuantización, pero no se proporcionan datos concretos.
- Cabe en consumer GPU: no aplica a esta compilación (destino NPU). El modelo base de 4B sí cabría en GPUs de consumo con cuantización adecuada, sin datos específicos disponibles.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` con el script `run_qwen3_5_qcs6490.py`; el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput: 3,93 tok/s en prefill (pp128, AR=1) y 3,42 tok/s en decode (tg32) en QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-QC (esta ficha) | 4B | 1.024 en binarios QNN (262.144 nativos en base) | 3,42 tok/s decode en QCS6490 | Apache 2.0 | Hugging Face, formato QNN |
| Qwen3.5-4B (base) | 4B | 262.144 nativos, extensible a 1.010.000 | no disponible en la información | Apache 2.0 | Hugging Face, Transformers/vLLM/SGLang |
| Otros modelos de 4B para NPU Qualcomm | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de comparativas con modelos equivalentes compilados para NPU Hexagon.

## Limitaciones y advertencias

- El contexto efectivo de esta compilación está limitado a `ctx_len=1024` tokens en los binarios QNN, muy por debajo de los 262.144 tokens nativos del modelo base.
- La cuantización GPTQ W4A16 introduce degradación de calidad respecto al modelo en precisión completa; no se publican métricas de evaluación de calidad en la información disponible.
- El artefacto es específico de NPU Qualcomm Hexagon; no es portable a GPU NVIDIA, AMD ni CPU sin reconversión.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- Riesgo de alucinación inherente a modelos de 4B, agravado por la cuantización a 4 bits.
- Licencia Apache 2.0: permite uso comercial, pero se deben respetar las condiciones de la licencia y el NOTICE del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicación reciente (diciembre de 2026) sin validación comunitaria extensa.
- No se confirma en esta compilación el soporte de tool calling, agentes ni visión del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-5-4b-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
