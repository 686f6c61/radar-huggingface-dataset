# Xylolabs/Qwen3.5-4B-Mobilint-ARIES

## Resumen

Qwen3.5-4B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo Qwen/Qwen3.5-4B, preparado por Xylolabs Inc. para ejecutarse en la NPU Mobilint ARIES (MLA100). No es un modelo nuevo: es un artefacto de despliegue que empaqueta los pesos del modelo base en precisión W8A16 con agrupación Global8, compilado con `aries-open-compiler` y pensado para el runtime `aries-open-runtime` sobre el driver `aries-open-driver` en `/dev/aries0`.

El modelo base Qwen3.5-4B es un modelo de lenguaje causal de 4.000 millones de parámetros con arquitectura híbrida: combina Gated DeltaNet (atención lineal) con atención con compuertas y FFN, en un diseño de 32 capas y dimensión oculta de 2560. Su contexto nativo es de 262.144 tokens, extensible hasta 1.010.000, y soporta 201 idiomas y dialectos según la documentación de Qwen.

La relevancia de este paquete es práctica: permite ejecutar un modelo de 4B en hardware NPU de bajo consumo (24,34 W activos, 1,880 J/token medidos) con una calidad muy cercana al FP32 (KL de 0,0016 en WikiText-2 y 98,44 % de coincidencia top-1 en chat), lo que lo hace útil para despliegues en el borde con restricciones energéticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Gated Attention + FFN; 32 capas, layout 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 4B (modelo base) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | W8A16 con agrupación Global8 (formato `.mxqpack`) |
| Idiomas soportados | Inglés, chino, coreano y multilingüe (201 idiomas y dialectos según Qwen) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mxqpack` (bundle para NPU Mobilint ARIES MLA100) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida que alterna bloques de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) con bloques de Gated Attention (16 cabezas para Q, 4 para KV, dimensión de cabeza 256, RoPE de dimensión 64). La dimensión oculta es 2560, la dimensión intermedia del FFN es 9216 y el vocabulario tiene 248.320 entradas (con embeddings atados a la salida). Incluye MTP (multi-token prediction) entrenado con múltiples pasos.

Qwen indica que el entrenamiento combina pre-entrenamiento y post-entrenamiento, con fusión temprana multimodal (visión-lenguaje) y RL escalado en entornos de millones de agentes. No se detallan en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset. El paquete de Xylolabs no reentrena el modelo: solo cuantiza y empaqueta los pesos para la NPU MLA100 usando su compilador `aries-open-compiler`.

## Capacidades

- Generación de texto y razonamiento en el modelo base; el paquete hereda las capacidades del modelo Qwen3.5-4B.
- Capacidades de visión según la documentación del modelo base (encoder de visión con fusión temprana), aunque el paquete está etiquetado como `text-generation`.
- Soporte multilingüe amplio: inglés, chino, coreano y hasta 201 idiomas y dialectos según Qwen.
- Razonamiento multi-paso y agentes (el modelo base se entrenó con RL en entornos de agentes).
- Capacidad de contexto largo: 262.144 tokens nativos, extensible a más de un millón.
- Decodificación greedy y prefill por lotes (Global8, 8 núcleos, M=64) en el runtime de ARIES.
- No se documenta explícitamente soporte de tool calling o function calling en la información disponible.

## Casos de uso

- Inferencia en el borde con NPU de bajo consumo: el paquete está optimizado para la NPU Mobilint MLA100 con 24,34 W activos y 1,880 J/token, adecuado para dispositivos con presupuesto energético limitado.
- Procesamiento de documentos largos: con 262.144 tokens de contexto nativo, puede resumir o analizar contratos, informes o expedientes completos en una sola pasada.
- Asistentes multilingües en inglés, chino y coreano: el modelo base cubre 201 idiomas, útil para atención al cliente o soporte regional.
- Generación de código y tareas de razonamiento en entornos locales: el modelo base Qwen3.5-4B rinde en benchmarks de código y razonamiento según Qwen, y el paquete permite ejecutarlo sin GPU.
- Pipelines de agentes con contexto largo: el entrenamiento con RL en entornos de agentes del modelo base facilita tareas multi-paso, aunque el soporte de tool calling no está documentado en este paquete.
- Evaluación y prototipado de hardware NPU: el bundle incluye métricas de calidad (KL 0,0016) y rendimiento (12,95 tok/s) que permiten validar despliegues en MLA100 antes de producción.
- Despliegue en servidores con CPU + NPU: el ejemplo de uso con `aries-rt pack-llm` muestra un flujo de chat directo sobre `/dev/aries0`.

## Benchmarks y rendimiento

Métricas medidas en Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy, prefill Global8 de 8 núcleos con M=64), evaluadas sobre WikiText-2 de 256 tokens y prompts de chat EN+KO frente a Hugging Face FP32:

| Metrica | Valor |
|---|---|
| Precision | W8A16 (Global8) |
| Tamano del fichero | 5,56 GB |
| DRAM de la NPU | 3,95 GiB |
| Calidad WikiText-2 | KL 0,0016 (97,66 % top-1) |
| Calidad chat | KL 0,0016 (98,44 % top-1) |
| Velocidad | 12,95 tok/s |
| TTFT@12 | 252,6 ms |
| Consumo activo | 24,34 W |
| Energia por token | 1,880 J/tok |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU Mobilint ARIES MLA100 con 3,95 GiB de DRAM ocupados por el bundle.
- Requiere `aries-open-driver` y `aries-rt` de `aries-open-runtime` (>= 6217e32) sobre `/dev/aries0`.
- No es un paquete para GPU consumer: el formato `.mxqpack` está compilado específicamente para la NPU MLA100.
- Despliegue mediante `aries-rt pack-llm` con el fichero `qwen35_4b_w8a16o16_global8.mxqpack`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Rendimiento medido: 12,95 tok/s con TTFT de 252,6 ms y 24,34 W activos en la configuración de prueba indicada.
- El modelo base Qwen3.5-4B en formato Hugging Face Transformers sí es compatible con Transformers, vLLM, SGLang y KTransformers, pero este bundle concreto no.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Mobilint-ARIES | 4B | 262.144 (ext. 1.010.000) | Apache-2.0 | `.mxqpack` (W8A16) | Paquete para NPU MLA100; 12,95 tok/s, 24,34 W |
| Qwen/Qwen3.5-4B | 4B | 262.144 (ext. 1.010.000) | Apache-2.0 | Safetensors (Transformers) | Modelo base; compatible con vLLM, SGLang, KTransformers |
| Otros paquetes cuantizados de Qwen3.5-4B | 4B | 262.144 | Apache-2.0 | GGUF, etc. | No disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos frente a otras alternativas en la información disponible.

## Limitaciones y advertencias

- El paquete está atado al hardware Mobilint MLA100 y al runtime `aries-open-runtime`; no se puede ejecutar en GPU ni en CPU genérica sin el stack de ARIES.
- La cuantización W8A16 introduce una pérdida mínima pero medible: 97,66 % de coincidencia top-1 en WikiText-2 y 98,44 % en chat frente a FP32.
- El paquete está etiquetado como `text-generation`; las capacidades de visión del modelo base pueden no estar disponibles en este bundle.
- No se documenta soporte de tool calling ni function calling en el paquete.
- El modelo base Qwen3.5-4B puede alucinar y presenta sesgos propios de los datos de entrenamiento; no se detallan sesgos específicos en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto es comunitario e independiente, no afiliado ni patrocinado por Mobilint, Inc.; "Mobilint" y "ARIES" son marcas de Mobilint.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente y poco validado por la comunidad.
- El tamaño del repositorio es de 5,6 GB, coherente con el bundle W8A16 de 5,56 GB.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks del proyecto: https://github.com/XylolabsInc/npu-benchmarks
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
