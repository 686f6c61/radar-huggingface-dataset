# pashoktond1/qwen3.5-0.8b-kirin9030-npu-2026-12-03-s1-compiles

## Resumen

El repositorio `pashoktond1/qwen3.5-0.8b-kirin9030-npu-2026-12-03-s1-compiles` no contiene un modelo entrenado, sino un artefacto de ingeniería: la compilación validada de un grafo ONNX de un solo paso (S=1) del modelo Qwen3.5-0.8B para su ejecución íntegra en la NPU Kirin 9030. El autor, pashoktond1, documenta el primer hito de un proceso de bring-up ("puesta en marcha") del modelo sobre hardware NPU, con fecha de diciembre de 2026.

El trabajo consiste en construir a mano un grafo ONNX de decodificación token a token (54 entradas, 24 capas), validarlo numéricamente contra la referencia dorada de PyTorch en fp16 y compilarlo con la herramienta `omg` a un modelo offline `.omc` de 1,51 GB con particionado `NPU:1, CPU:0` y cero fallos de tiling. Se trata, por tanto, de un repositorio de compilación y validación, no de pesos listos para inferencia general.

Su relevancia es acotada pero técnica: demuestra que un transformer de 0,8B con atención completa en 6 capas y capas lineales en las 18 restantes puede mapearse a una NPU móvil, documentando dos trampas concretas del compilador (broadcast Mul que expande rango y fusión Transpose→MatMul) y sus soluciones. No se publican pesos, licencia, idiomas ni benchmarks de calidad del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 6 capas de atención completa (3, 7, 11, 15, 19, 23) y 18 capas lineales; grafo ONNX de un solo paso (S=1) |
| Parametros totales | no disponible (el nombre del repositorio sugiere ~0,8B, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (fijada por la forma del KV cache: `[1,2,2048,256]` y máscara `[1,1,1,2048]`) |
| Tipos de cuantizacion | no disponible; el grafo opera en fp16 (entradas y estados), con logits de salida en f32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | grafo ONNX de paso único y modelo compilado `.omc` (1,51 GB); no se publican safetensors ni GGUF |
| Cabezas de atención | 2 (dimensión de cabeza 256, rotary_dim 64) |
| Dimensión oculta | 1024 (`inputs_embeds` f16[1,1,1024]) |
| Tamaño de vocabulario | 248320 (forma de logits f32[1,1,248320]) |
| Estado de compilación | `qwen35_s1_kv2048.omc`, partición `NPU:1, CPU:0`, cero fallos de tiling |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida en la que solo 6 de las 24 capas usan atención completa con KV cache (`past_key_i`/`past_val_i` de forma `[1,2,2048,256]`), mientras que las 18 restantes son capas lineales con estado de convolución (`conv_i` f16[1,6144,3]) y estado delta (`delta_i` f16[1,16,128,128]). El grafo exportado incluye dos operadores personalizados: `MsRmsNorm`, con pesos preplegados como `1+w`, y `MsTransRopeScatterNDUpdate`, que aplica RoPE con headDim 256 y rotary_dim 64 escribiendo el KV en su sitio.

No hay información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada. Lo que sí se documenta es el proceso de exportación y compilación: el autor construyó manualmente el grafo ONNX, lo validó contra la referencia de PyTorch con onnxruntime en fp16 y encontró dos problemas del compilador `omg`. El primero, que el producto externo `k⊗δ` expresado como Mul con broadcast que expande rango es rechazado por el front-end de la NPU, fragmentando el grafo más allá de 9 particiones y provocando la caída completa a CPU; se resolvió reformulándolo como un MatMul por lotes con K=1. El segundo, que un Transpose alimentando un MatMul es absorbido por la pasada `transpose_cube_fusion`, que elimina un ancla de entrada y hace fallar el tiling; se resolvió calculando las puntuaciones de atención en orientación transpuesta mediante un Reshape puro, con softmax manual con resta de máximo y P@V como Mul con broadcast final más ReduceSum.

La validación numérica reportada alcanza coseno de similitud de logits frente a la referencia dorada de 0,99999785 (prompt de 5 tokens), 0,99999571 (195 tokens) y 0,99999458 (1198 tokens), con coincidencia de argmax en los tres casos y coseno del estado delta de 0,99999666, 0,99999493 y 0,99997401 respectivamente. El umbral de aceptación fijado era cos ≥ 0,9999, y se concluye que el estado delta en fp16 es viable sin necesidad de fp32 en este grafo.

## Capacidades

- Generación de texto autorregresiva token a token mediante un grafo de paso único, apto para decodificación greedy.
- Razonamiento y conocimiento general heredados del modelo base Qwen3.5-0.8B (no evaluados en la información disponible).
- Ejecución íntegra en NPU Kirin 9030 con partición `NPU:1, CPU:0`, sin fallback a CPU.
- Soporte de contexto de hasta 2048 tokens con KV cache persistente entre pasos.
- Gestión de máscara de atención con codificación concreta (0 = atender, -65504 = enmascarado) para fp16.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue de un LLM de ~0,8B en dispositivos con NPU Kirin 9030: el artefacto `.omc` permite ejecutar decodificación token a token en la NPU sin depender de CPU, adecuado para asistentes locales con requisitos estrictos de eficiencia energética.
- Investigación en compilación de transformers para NPUs: los scripts `qwen35_export.py`, `probe_attn.py` y `probe_attn2.py` sirven como referencia reproducible de cómo evitar las trampas de `omg` (broadcast Mul con expansión de rango y fusión Transpose→MatMul) en grafos de atención.
- Validación numérica de exportaciones ONNX: el flujo `run_onnx.py` y `dump_step.py` permite comparar paso a paso la salida de onnxruntime contra la referencia de PyTorch con umbral de coseno, útil en pipelines de portabilidad de modelos.
- Generación de texto offline en el dispositivo: con contexto de 2048 tokens y vocabulario de 248320 entradas, puede emplearse para resumen o respuesta a preguntas local sin conexión, siempre que se valide previamente la coherencia greedy en dispositivo (pendiente según la model card).
- Prototipado de asistentes de voz o texto embebidos: el tamaño de 1,51 GB del `.omc` encaja en el presupuesto de memoria de un SoC móvil de gama alta, lo que permite integrar el modelo en aplicaciones nativas.
- Base para decodificación especulativa o paso por lotes: al estar el grafo fijado a S=1, sirve como bloque de construcción para experimentos de decodificación con draft models en NPU, aunque requeriría grafos adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. La única métrica reportada es la validación numérica del grafo:

| Prompt | Tokens | Coseno de logits vs referencia torch | Argmax | Coseno del estado delta |
|---|---|---|---|---|
| p1 | 5 | 0,99999785 | 11751 (correcto) | 0,99999666 |
| p2 | 195 | 0,99999571 | 271 (correcto) | 0,99999493 |
| p3 | 1198 | 0,99999458 | 271 (correcto) | 0,99997401 |

Umbral de aceptación: cos ≥ 0,9999. No se reportan latencia ni throughput en NPU; la comprobación en dispositivo (cos ≥ 0,9995 frente a ONNX) figura como siguiente paso pendiente.

## Requisitos de hardware

- NPU Kirin 9030: hardware objetivo del artefacto `.omc`, con partición `NPU:1, CPU:0`.
- Memoria: el modelo compilado ocupa 1,51 GB; el grafo ONNX requiere además el KV cache (`[1,2,2048,256]` por capa de atención completa) y los estados lineales (`conv` y `delta` por capa lineal), no cuantificados en la información disponible.
- GPU de consumo: no aplica; el artefacto está compilado para NPU, no para CUDA. Para ejecutar el modelo base en GPU haría falta disponer de los pesos originales, que no se publican en este repositorio.
- Opciones de despliegue: `model_run_tool` para volcar entradas de un solo paso al dispositivo; onnxruntime para la variante de framework en fp16; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (LLM de ~0,8B con despliegue en NPU móvil), ni se publican parámetros, contexto o rendimiento de alternativas. El propio autor señala que el contrato del grafo mantiene el mismo número de slots que el modelo Qwen2.5, pero no se aportan cifras comparativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo ni un pipeline de inferencia estándar; es un artefacto de compilación para un hardware concreto (Kirin 9030) y no es reutilizable en otras plataformas sin recompilar.
- La licencia no está declarada, lo que impide determinar si el uso comercial es posible; debe consultarse al autor antes de cualquier despliegue en producción.
- El grafo está fijado a un solo token por paso (S=1) y a un contexto máximo de 2048 tokens; no admite procesamiento por lotes ni secuencias más largas sin un nuevo grafo.
- El estado delta en fp16 se valida con coseno ≥ 0,9999 frente a la referencia, pero no se ha comprobado la coherencia greedy en dispositivo (figura como siguiente paso), por lo que la calidad de generación real en NPU no está verificada.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe del modelo base; al tratarse de un modelo de 0,8B, es razonable esperar menor robustez que modelos mayores, pero no se aportan datos.
- Las entradas deben respetar el contrato exacto del grafo (54 entradas, incluida la máscara con codificación -65504 para enmascarar); un uso incorrecto produce salidas inválidas sin aviso explícito.
- El proyecto se encuentra en fase de bring-up: la model card indica que falta la comprobación en dispositivo y la subida de los pesos validados, por lo que el artefacto puede cambiar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pashoktond1/qwen3.5-0.8b-kirin9030-npu-2026-12-03-s1-compiles
