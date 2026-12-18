# staccs/inkling-2-mini-iq4nl-qwork-v2

## Resumen

`staccs/inkling-2-mini-iq4nl-qwork-v2` es una cuantización en formato GGUF del modelo `thinkingmachines/Inkling-2-Mini`, publicada por el usuario `staccs` dentro de un ecosistema propio denominado QwenCoin/TensorFold. El modelo base tiene 26.070.385.152 parámetros (aproximadamente 26,07 mil millones) y la variante publicada usa cuantización IQ4_NL, con un peso de 17,63 GB (16,42 GiB). El repositorio incluye además un fichero `qwork.bin` de 0,53 GB que implementa un circuito de verificación de proof-of-work embebido en el propio modelo.

La relevancia de esta ficha es limitada y conviene advertirlo: la model card está dominada por material promocional de un proyecto propio (QwenCoin, Leanify, TensorFold) y no documenta datos estándar como composición del dataset, benchmarks, idiomas soportados o detalles de entrenamiento. La arquitectura declarada en los metadatos es `inkling2_loop`, y el autor indica que el runtime requerido es una versión parcheada de llama.cpp (el soporte en llama.cpp estándar está "sin verificar"). La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (según metadatos del repo; no se detalla si es transformer, MoE o híbrida) |
| Parametros totales | 26.070.385.152 (~26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 (según la tabla de requisitos de hardware de la model card; se mencionan configuraciones de 512-2048 y 8192 en la tabla de "fit tier") |
| Tipos de cuantizacion | IQ4_NL (esta variante); el repo también referencia Q8_0 y configuraciones modelopt (NVIDIA) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`Inkling-2-Mini-IQ4_NL.gguf`), más `qwork.bin` y `model-qwencoin-circuits.safetensors`; también se menciona ONNX (`actual-merged.onnx`) |
| Tamano del repo | 23,7 GB |
| Descargas | 5.361 |
| Likes | 0 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `inkling2_loop` en los metadatos y la referencia a un modelo base llamado `thinkingmachines/Inkling-2-Mini`. No se especifica si se trata de un transformer denso, un MoE o una arquitectura híbrida con atención lineal; la model card menciona "linear-attention state" al hablar del presupuesto de memoria KV, lo que sugiere presencia de mecanismos de atención lineal, pero no se confirma.

No hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card se centra en describir un circuito de proof-of-work opcional (`qwork.bin` + ONNX `SHA-256 -> xoshiro256** -> 24-layer INT16/INT32 gated-MLP -> SHA-256`) embebido en `actual-merged.onnx`, que por defecto está desactivado y solo se activa mediante una concesión explícita en el mensaje de sistema (`QWORK_GRANT:cap=<0..4>:nonce=<h0>:...:<h7>;`). Este circuito es una innovación del derivado, no del modelo base, y su relevancia práctica para casos de uso estándar es dudosa.

## Capacidades

- Generación de texto conversacional (la etiqueta `conversational` aparece en los metadatos).
- Razonamiento y código: no se documentan capacidades específicas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidad especial: circuito de proof-of-work opcional (QWork) activable mediante instrucción en el prompt de sistema, con un máximo de 4 nodos (`HARD_MAX_CAP = 4`), desactivable con `[QWORK_STOP]` y reiniciado en cada turno.
- Capacidad de "circuits mode": pendiente de "bake"; el repo incluye `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra.

## Casos de uso

- Inferencia local en equipos con 24 GB de VRAM o memoria unificada: la cuantización IQ4_NL (17,63 GB) cabe en una GPU de 24 GB o en un sistema con memoria unificada de 24 GB o más, lo que permite ejecutar un modelo de ~26 B en hardware de consumo o estaciones de trabajo modestas.
- Despliegue en Strix Halo (128 GB): la model card indica que la variante IQ4_NL cabe holgadamente en un AMD Strix Halo con 128 GB de memoria unificada (pool HIP medido de 107,87 GiB), lo que lo hace adecuado para entornos de desarrollo con memoria unificada grande.
- Experimentación con cuantización IQ4_NL: útil para investigadores que quieran evaluar el impacto de la cuantización IQ4_NL con imatrix en un modelo de ~26 B frente a Q8_0.
- Pruebas de mecanismos de verificación en inferencia: el circuito QWork embebido permite experimentar con proof-of-work determinista dentro del grafo ONNX, con recepción determinista de 91 tokens vía logits one-hot, aunque su utilidad práctica no está demostrada.
- Integración con ONNX Runtime GenAI y Foundry Local: las etiquetas del repo indican compatibilidad con `onnxruntime-genai` y `foundry-local`, lo que facilita su uso en pipelines de Microsoft Foundry Local.
- Evaluación de runtime parcheado: el autor indica que el modelo requiere un runtime "patched/qwork" y que el soporte en llama.cpp estándar está sin verificar, por lo que un caso de uso realista es la validación de compatibilidad con distintas versiones de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima para IQ4_NL: 24 GB (ajustado a 512-2048 tokens de contexto; 32 GB o más es cómodo a 4096 tokens de contexto).
- VRAM/RAM para Q8_0: 36-48 GB (no cabe en sistemas de 24 GB).
- Peso de la variante IQ4_NL: 17,63 GB (`Inkling-2-Mini-IQ4_NL.gguf`) + 0,53 GB (`qwork.bin`).
- Presupuesto de KV en fp16 a 8192 tokens: 0,75 GiB (según el config del repo; no cuenta el estado de atención lineal).
- GPU recomendadas: no se especifican modelos concretos; la model card menciona un Strix Halo de 128 GB con pool HIP de 107,87 GiB como referencia.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB o más (por ejemplo, RTX 3090, RTX 4090, o GPUs de estación de trabajo con 24 GB o más), aunque el autor advierte que a 24 GB es "ajustado" para contextos de 512-2048 tokens.
- Opciones de despliegue: llama.cpp (runtime parcheado/qwork; el soporte en llama.cpp estándar está sin verificar), ONNX Runtime GenAI, Foundry Local. TensorFold (ROCm, MLX, MPS) está en PRs abiertos y, según el autor, "no se ha generado ningún token desde ningún checkpoint" con esos loaders.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (mismo tamaño o misma tarea) con datos verificables.

## Limitaciones y advertencias

- La model card está dominada por material promocional de un proyecto propio (QwenCoin, Leanify, TensorFold) y no documenta datos estándar de entrenamiento, idiomas ni benchmarks.
- El soporte en llama.cpp estándar está "sin verificar" según el propio autor; se requiere un runtime parcheado/qwork.
- Los loaders de TensorFold (ROCm, MLX, MPS) están en PRs abiertos y no se ha generado ningún token con ellos.
- El repositorio incluye un fichero `model-qwencoin-circuits.safetensors` que ningún manifiesto cubre ("circuits mode: pending bake").
- El circuito QWork embebido, aunque está desactivado por defecto y es local (sin red, sin cadena, sin wallet), añade complejidad y superficie de ataque al grafo ONNX; su activación requiere una concesión en el mensaje de sistema.
- No hay datos sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto más allá de los 4096 tokens indicados.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` por separado.
- Los likes son 0 y el pipeline no está disponible, lo que sugiere una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/inkling-2-mini-iq4nl-qwork-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- TensorFold (GitHub): https://github.com/staccDOTsol/TensorFold
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Especificaciones Leanify: https://github.com/staccDOTsol/qwencoin/tree/main/leanify/spec
- Dataset de trazas Leanify: https://huggingface.co/datasets/staccs/leanify-1-samples
- Kernel Leanify: https://huggingface.co/staccs/Leanify-1-Kernel
- FullStacc Radio: https://fullstacc.fun
- Resultados de búsqueda web: los resultados encontrados corresponden a un juego de cartas llamado "STACCS" (BoardGameGeek, Amazon, STICCY) y no guardan relación con este modelo.
