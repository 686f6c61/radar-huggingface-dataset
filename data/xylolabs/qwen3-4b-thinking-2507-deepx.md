# Xylolabs/Qwen3-4B-Thinking-2507-DEEPX

## Resumen

Xylolabs/Qwen3-4B-Thinking-2507-DEEPX es una compilación cuantizada del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, empaquetada como grafos DXNN de precisión mixta (6 y 8 bits) para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. El modelo base es un transformer causal de 4.000 millones de parámetros (3.600 millones sin embeddings) con 36 capas, atención GQA (32 cabezas Q, 8 KV) y una ventana de contexto nativa de 262.144 tokens. Su propósito original es el razonamiento profundo: matemáticas, lógica, ciencia y código.

La relevancia de esta variante radica en que demuestra la viabilidad de ejecutar un modelo de razonamiento de 4B en hardware de borde (edge NPU) con 3,35 GiB de DRAM de NPU y sin intercambio de bancos de memoria, alcanzando cerca de 10 tokens por segundo en una tarjeta DX-M1 M.2 sobre PCIe 3.0 x4. Los 56 grafos (capa QKV inicial, 36 bloques transformer fusionados y 19 fragmentos de LM-head) permanecen residentes en memoria. Es un proyecto comunitario independiente, no afiliado a DEEPX Co., Ltd., distribuido bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), 36 capas, GQA 32Q/8KV |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos en el modelo base; 2.176 tokens configurados en el ejemplo de ejecución (`--ctx 2176`) |
| Tipos de cuantizacion | Grafos DXNN de precisión mixta 6 y 8 bits; KV cache en FP32 o int8 |
| Idiomas soportados | no disponible (el modelo base Qwen3 es multilingüe; la prueba de thinking cubre EN/KO) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (56 grafos) + tokenizer.json en `pack/`; no safetensors ni GGUF |
| Tamano del repo | 4,4 GB |
| Libreria | dxrt (dx-open-runtime) |
| Hardware objetivo | NPU DEEPX DX-M1 (M.2, PCIe 3.0 x4) |
| Huella en NPU | 3,35 GiB (56 grafos, carga en 2,18-2,26 s) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal denso de 36 capas con atención de consulta agrupada (32 cabezas de consulta y 8 de clave/valor), 4.000 millones de parámetros totales y 3.600 millones sin contar embeddings, entrenado en dos fases (pretraining y post-training) por Alibaba Qwen. La versión 2507 refuerza la capacidad de razonamiento con una longitud de pensamiento ampliada y mejoras en seguimiento de instrucciones, uso de herramientas y comprensión de contexto largo de 256K tokens. El modelo opera exclusivamente en modo thinking: la plantilla de chat incluye por defecto la etiqueta think de apertura, por lo que la salida puede contener únicamente la etiqueta de cierre.

La variante DEEPX no reentrena el modelo: lo compila a grafos DXNN de precisión mixta (6 y 8 bits) mediante un pipeline de cuantización GPTQ (referenciado en el repositorio tensix-bfp-gptq de Xylolabs) para la NPU DX-M1. La compilación divide el modelo en 56 grafos: un grafo `l00_qkv`, 36 bloques transformer fusionados y 19 fragmentos de LM-head, todos residentes simultáneamente en 3,35 GiB de DRAM de NPU. El runtime dx-open-runtime (Rust, binario `dx_open_llm`) gestiona la inferencia con opciones como `--fast`, `--spin-us`, `--async-reap` y `--kv-dtype int8`. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Generación de texto con razonamiento explícito en modo thinking obligatorio (sin modo instructivo directo).
- Razonamiento lógico, matemáticas, ciencia y benchmarks académicos de nivel experto, con longitud de pensamiento ampliada respecto a Qwen3-4B-Thinking original.
- Generación y comprensión de código (LiveCodeBench v6, CFEval).
- Seguimiento de instrucciones y uso de herramientas (tool calling) mejorados en la versión 2507.
- Comprensión de contexto largo de hasta 262.144 tokens en el modelo base.
- Capacidades multilingües heredadas de Qwen3 (la prueba de thinking del empaquetado cubre inglés y coreano).
- Ejecución en NPU de borde DEEPX DX-M1 con grafos residentes en memoria, sin intercambio de bancos.
- KV cache configurable en FP32 o int8 para ajustar precisión y velocidad.

## Casos de uso

- Razonamiento matemático y científico en dispositivos de borde: el modelo puede resolver problemas de competición (AIME25, HMMT25) localmente en una NPU DX-M1 sin conexión a la nube, útil en entornos con requisitos de privacidad o sin conectividad.
- Asistente de código en estaciones de trabajo con NPU dedicada: con 55,2 en LiveCodeBench v6, puede generar y revisar fragmentos de código en local, integrándose en editores o pipelines de revisión con latencia de ~100 ms por token.
- Automatización de agentes con tool calling en hardware embebido: el modelo base soporta uso de herramientas y razonamiento multi-paso, lo que permite orquestar acciones sobre APIs locales en dispositivos industriales o de robótica.
- Análisis de documentos largos en el borde: aunque el ejemplo de ejecución usa 2.176 tokens de contexto, el modelo base admite hasta 262.144 tokens, adecuado para resumir o razonar sobre informes extensos en equipos con NPU.
- Evaluación y prototipado de cuantización en NPU: investigadores pueden comparar la fidelidad de los grafos 6/8 bits frente a PyTorch FP32 (KL 0,0147, coseno 0,9642, top-1 8/8 en 8 prompts) para estudiar el impacto de la cuantización en modelos de razonamiento.
- Despliegue en entornos con restricciones de consumo energético: una NPU M.2 de bajo consumo ejecutando un modelo de 4B a ~10 tok/s es adecuada para kioscos, vehículos o equipos médicos donde no cabe una GPU.
- Investigación en decodificación especulativa y optimización de runtime: las opciones `--async-reap` (bit-exacta frente a KV FP32) y `--kv-dtype int8` sirven como banco de pruebas para técnicas de aceleración en NPU.

## Benchmarks y rendimiento

Rendimiento del empaquetado DEEPX medido en tarjeta DX-M1 M.2 (PCIe 3.0 x4), host Ryzen 5 9600X, prompt WikiText-2 de 128 tokens y 128 tokens greedy, mediana de 3 ejecuciones en frío a 59-61 °C:

| Metrica | Valor |
|---|---|
| Decode (`--fast --spin-us 2000`, KV FP32) | 9,77 tok/s (102,3 ms/tok) |
| Decode (`--async-reap`, bit-exacto vs KV FP32) | 9,92 tok/s (100,8 ms/tok) |
| Decode (`--kv-dtype int8`) | 10,14 tok/s (98,7 ms/tok) |
| Huella en NPU | 3,35 GiB (56 grafos, carga 2,18-2,26 s) |
| KL / coseno / top-1 en silicio (8 prompts) | 0,0147 / 0,9642 / 8/8 |
| Prueba de thinking (7 items, EN/KO) | 6/7 (el séptimo se cortó por límite de tiempo; FP32: 6/7) |

Benchmarks del modelo base Qwen3-4B-Thinking-2507 frente a Qwen3-4B-Thinking y Qwen3-30B-A3B Thinking:

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 (25.02-25.05) | 57,4 | 48,4 | 55,2 |

La tabla de benchmarks del modelo base está truncada en la model card en la fila CFEval, por lo que no se dispone del resto de valores.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato M.2 con PCIe 3.0 x4; huella de 3,35 GiB de DRAM de NPU para los 56 grafos residentes.
- No es ejecutable en GPU convencional ni en CPU con llama.cpp/Ollama: los pesos están en formato de grafos DXNN, no en safetensors ni GGUF.
- Requiere Linux con el driver dxm1-open y el runtime dx-open-runtime (Rust, commit d4af7ab3 o posterior) compilado con `cargo build --release`.
- Host de referencia en las mediciones: Ryzen 5 9600X; el host solo orquesta, el cómputo ocurre en la NPU.
- Throughput medido: 9,77-10,14 tok/s según configuración de KV cache; latencia de ~99-102 ms por token.
- Tiempo de carga de los grafos: 2,18-2,26 s.
- No se dispone de datos de VRAM para GPU ni de soporte en vLLM, TGI u otros servidores de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-DEEPX | 4,0B | 262.144 nativos (2.176 en ejemplo) | Grafos DXNN para NPU DX-M1 | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| Qwen/Qwen3-4B-Thinking-2507 | 4,0B | 262.144 | Safetensors, GPU/CPU | Apache 2.0 | Hugging Face, ampliamente disponible |
| Qwen3-4B-Thinking (versión previa) | 4,0B | 262.144 | Safetensors, GPU/CPU | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B Thinking | 30B totales (MoE) | 262.144 | Safetensors, GPU | Apache 2.0 | Hugging Face |

Frente al modelo base, la variante DEEPX sacrifica portabilidad (solo NPU DX-M1) a cambio de ejecución en hardware de borde de bajo consumo; la fidelidad numérica frente a FP32 es alta (coseno 0,9642, KL 0,0147). No se dispone de comparativas con otros empaquetados para NPU de la competencia.

## Limitaciones y advertencias

- Solo funciona en NPU DEEPX DX-M1 con el runtime dx-open-runtime y el driver dxm1-open; no hay soporte para GPU, CPU ni otros aceleradores.
- El modelo base solo admite modo thinking: no existe modo instructivo directo y la salida incluye razonamiento extenso, lo que incrementa el consumo de tokens y la latencia percibida.
- La cuantización mixta 6/8 bits introduce una desviación numérica respecto a FP32 (KL 0,0147 en 8 prompts); en tareas sensibles puede degradar la precisión.
- El ejemplo de ejecución limita el contexto a 2.176 tokens, muy por debajo de los 262.144 nativos del modelo base; usar contextos largos en la NPU requeriría verificar la memoria disponible.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en conocimiento factual fuera de los benchmarks publicados.
- Los idiomas soportados no están documentados en la ficha; la prueba de thinking solo cubre inglés y coreano.
- Proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.; el soporte y mantenimiento dependen de Xylolabs.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica una adopción muy limitada y poca validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso NOTICE y la atribución a Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper referenciado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
