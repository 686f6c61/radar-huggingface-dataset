# Xylolabs/Qwen3.5-2B-Mobilint-ARIES

## Resumen

Qwen3.5-2B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo Qwen/Qwen3.5-2B, compilado y empaquetado por Xylolabs Inc. para su ejecución sobre la NPU Mobilint ARIES (MLA100). El objetivo es llevar un modelo de lenguaje de 2.000 millones de parámetros a hardware de aceleración específica con una huella de memoria reducida y un consumo energético bajo, manteniendo una calidad cercana al modelo original en precisión FP32.

El modelo base Qwen3.5-2B emplea una arquitectura híbrida que combina Gated DeltaNet (atención lineal) con atención con compuertas, e incorpora un codificador de visión, con una longitud de contexto nativa de 262.144 tokens. La versión empaquetada para ARIES se distribuye en precisión W8A16 con agrupación Global8, ocupa 2,94 GB en disco y requiere 1,77 GiB de DRAM en la NPU.

Su relevancia radica en que demuestra la viabilidad de desplegar modelos de lenguaje modernos en aceleradores NPU de borde con métricas verificadas de rendimiento (26,68 tok/s, 19,17 W, 0,719 J/tok) y una degradación de calidad medida (KL 0,0017 en WikiText-2, 95,70% top-1). Es un proyecto comunitario independiente, no afiliado a Mobilint, Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Gated Attention, con codificador de visión |
| Parametros totales | 2B (modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | W8A16 con agrupación Global8 (formato `.mxqpack`) |
| Idiomas soportados | Inglés, chino, coreano y multilingüe (el modelo base declara 201 idiomas y dialectos) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mxqpack` (bundle para NPU Mobilint ARIES / MLA100) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B es un modelo de lenguaje causal con codificador de visión. Su arquitectura híbrida se organiza en 24 capas con un layout de 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)). La Gated DeltaNet utiliza 16 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; la Gated Attention emplea 8 cabezas para Q y 2 para KV con dimensión de cabeza 256 y dimensión de RoPE de 64. La dimensión oculta es 2048, la dimensión intermedia del FFN es 6144 y el embedding de tokens es de 248.320 (con padding, atado a la salida LM). El modelo fue entrenado con MTP (multi-token prediction) en múltiples pasos.

El entrenamiento del modelo base incluye pre-entrenamiento y post-entrenamiento, con fusión temprana de tokens multimodales (visión-lenguaje) y escalado de aprendizaje por refuerzo en entornos de millones de agentes. La versión ARIES no reentrena el modelo: aplica cuantización W8A16 con agrupación Global8 y lo compila con `aries-open-compiler` para el runtime y driver de Mobilint. La evaluación de calidad frente a FP32 de Hugging Face reporta una divergencia KL de 0,0017 en WikiText-2 (95,70% top-1) y 0,0015 en prompts de chat EN+KO (96,48% top-1).

## Capacidades

- Generación de texto en inglés, chino, coreano y multilingüe (el modelo base declara cobertura de 201 idiomas y dialectos).
- Razonamiento, código, matemáticas y comprensión visual heredados del modelo base Qwen3.5-2B (que integra codificador de visión).
- Capacidad multimodal de visión-lenguaje en el modelo base; el bundle ARIES se etiqueta como `text-generation`.
- Soporte de tool calling y function calling según las capacidades del modelo base Qwen3.5.
- Razonamiento multi-paso y uso en agentes, respaldado por el entrenamiento con RL a escala de millones de agentes del modelo base.
- Contexto largo de 262.144 tokens nativos, adecuado para documentos extensos y conversaciones multi-turno.
- Ejecución en NPU Mobilint MLA100 mediante `aries-rt` y `aries-open-driver` sobre `/dev/aries0`.

## Casos de uso

- Inferencia de borde en NPU: despliegue de un LLM de 2B en hardware Mobilint ARIES (MLA100) con 1,77 GiB de DRAM y 19,17 W de consumo, adecuado para dispositivos con restricciones térmicas y energéticas.
- Asistentes conversacionales multilingües: atención al cliente en inglés, chino y coreano gracias al soporte multilingüe del modelo base y a su ventana de 262.144 tokens para conversaciones multi-turno con historial extenso.
- Procesamiento de documentos largos: resumen y extracción de información sobre contratos o informes que superen decenas de miles de tokens, aprovechando el contexto nativo de 262.144 tokens.
- Prototipado y fine-tuning de tareas específicas: el modelo base está orientado a prototipado e investigación; el bundle permite validar pipelines en NPU antes de escalar a modelos mayores.
- Pipelines de agentes con tool calling: integración en flujos multi-paso donde el modelo invoca funciones externas, apoyándose en las capacidades de agentes del Qwen3.5 base.
- Evaluación de cuantización en producción: uso del bundle como referencia para medir la degradación de calidad (KL 0,0017) y el rendimiento (26,68 tok/s) frente a FP32 en un acelerador concreto.
- Generación de código asistida en entornos embebidos: el modelo base cubre código y razonamiento; el bundle permite ejecutarlo en NPU con baja latencia (TTFT@128 de 342 ms).

## Benchmarks y rendimiento

Métricas del bundle ARIES medidas en Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy, prefill por lotes Global8 de 8 núcleos con M=64), evaluadas sobre WikiText-2 de 256 tokens y prompts de chat EN+KO frente a FP32 de Hugging Face:

| Metrica | Valor |
|---|---|
| Precision | W8A16 (Global8) |
| Tamano en disco | 2,94 GB |
| DRAM en NPU | 1,77 GiB |
| WikiText-2 KL | 0,0017 (95,70% top-1) |
| Chat EN+KO KL | 0,0015 (96,48% top-1) |
| Throughput | 26,68 tok/s |
| TTFT @128 | 342 ms |
| Consumo | 19,17 W |
| Eficiencia | 0,719 J/tok |

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible; la model card del modelo base menciona una tabla de benchmarks de lenguaje que no aparece completa en los datos proporcionados.

## Requisitos de hardware

- VRAM/DRAM: 1,77 GiB de DRAM en la NPU MLA100 para el bundle W8A16 Global8; 2,94 GB en disco.
- GPU/NPU recomendadas: Mobilint ARIES (MLA100) con PCIe 4.0 x8 y firmware 1.2.8 o superior. No se documenta ejecución en GPU convencional para este bundle.
- Cabe en hardware de consumo: no es un bundle para GPU de consumo; está compilado específicamente para NPU MLA100. El modelo base Qwen3.5-2B en FP32 o cuantizaciones GGUF podría ejecutarse en GPU de consumo, pero no es el formato distribuido aquí.
- Opciones de despliegue: `aries-open-driver` y `aries-rt` desde `aries-open-runtime` sobre `/dev/aries0`; comando `aries-rt pack-llm` con el archivo `.mxqpack`. El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput: 26,68 tok/s, TTFT@128 de 342 ms, 19,17 W y 0,719 J/tok en la configuración medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Mobilint-ARIES | 2B | 262.144 | Apache-2.0 | Bundle `.mxqpack` para NPU MLA100 | W8A16 Global8, 26,68 tok/s en MLA100 |
| Qwen/Qwen3.5-2B (base) | 2B | 262.144 | Apache-2.0 | Pesos Transformers, vLLM, SGLang | FP32/BF16, incluye visión |
| Qwen3-1.7B / Qwen3-4B | 1,7B / 4B | no disponible en esta ficha | Apache-2.0 | Pesos Transformers, GGUF | Generación anterior de la familia Qwen |
| Llama 3.2 1B / 3B | 1,2B / 3,2B | 128.000 | Llama Community License | Pesos Transformers, GGUF | Licencia con restricciones comerciales |

La comparativa se limita a modelos de la misma categoría (LLM de 1-4B); no se dispone de datos de benchmarks comparativos publicados en la información proporcionada para establecer diferencias de rendimiento entre ellos.

## Limitaciones y advertencias

- El bundle está compilado exclusivamente para la NPU Mobilint ARIES (MLA100) con el runtime y driver de Xylolabs; no es portable a GPU convencional sin reconvertir el modelo base.
- La cuantización W8A16 introduce una degradación medible de calidad (KL 0,0017 en WikiText-2), aceptable para muchas tareas pero no despreciable en aplicaciones sensibles.
- El modelo base Qwen3.5-2B está orientado a prototipado, fine-tuning y desarrollo; no se recomienda como modelo de producción de alta exigencia sin validación adicional.
- Riesgo de alucinación inherente a los LLM de 2B parámetros; el tamaño reducido limita la fiabilidad en tareas de razonamiento complejo.
- Aunque el modelo base declara 201 idiomas, el bundle ARIES etiqueta solo inglés, chino, coreano y multilingüe; el rendimiento en otros idiomas no está verificado en la información disponible.
- El proyecto es comunitario e independiente, no afiliado ni respaldado por Mobilint, Inc.; "Mobilint" y "ARIES" son marcas registradas de Mobilint.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el archivo NOTICE con la atribución a Qwen y a Xylolabs.
- No se han publicado métricas de benchmarks estándar (MMLU, HumanEval, GSM8K) para este bundle en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del compilador: https://github.com/XylolabsInc/aries-open-compiler
- Repositorio del runtime: https://github.com/XylolabsInc/aries-open-runtime
- Repositorio del driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks del proyecto: https://github.com/XylolabsInc/npu-benchmarks
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
