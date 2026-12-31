# Xylolabs/Qwen3.5-9B-Mobilint-ARIES

## Resumen

Xylolabs/Qwen3.5-9B-Mobilint-ARIES es una compilación del decodificador de texto del modelo Qwen/Qwen3.5-9B (revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) preparada por Xylolabs para su ejecución en tarjetas NPU PCIe mediante el compilador `xylo-npu-compiler`. No es un modelo entrenado desde cero: mantiene los pesos del modelo base de Qwen (9.000 millones de parámetros, arquitectura híbrida Gated DeltaNet + atención con compuertas, contexto nativo de 262.144 tokens extensible hasta 1.010.000) pero los empaqueta en el formato propietario `n40pack` con cuantizaciones específicas para NPU (W8A16, W6A16 y W4A16 con Hadamard y GPTQ).

El repositorio pesa 26,2 GB y contiene tres artefactos compilados de distintos tamaños (10,07 GB, 8,10 GB y 7,98 GB), orientados a despliegue en hardware NPU en lugar de GPU. La model card advierte de que los ficheros conservan el formato de contenedor anterior, por lo que `npu40-rt` solo podrá cargarlos después de que se sustituyan por copias convertidas en este mismo repositorio.

Su relevancia es principalmente de nicho: permite ejecutar un modelo Qwen3.5 de 9B en aceleradores NPU en lugar de GPU, a costa de una licencia propietaria (Xylolabs Proprietary License 1.0) sobre los ficheros compilados, frente al modelo base original, que sigue bajo Apache 2.0. En el momento de la consulta la ficha registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Gated Attention, con FFN; 32 capas en disposición 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 9B |
| Parametros activos | no disponible (la model card del modelo base no indica que sea MoE pese a citar "sparse Mixture-of-Experts" en las notas generales de Qwen3.5) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | W8A16 (Global8); W6A16 Hadamard+GPTQ (Global8); W4A16 mixed-W8 Hadamard+GPTQ (Global8) |
| Idiomas soportados | en, zh, ko, multilingüe (el modelo base declara cobertura de 201 idiomas y dialectos) |
| Licencia | xylolabs-proprietary-1.0 (ficheros compilados y textos); el modelo base Qwen/Qwen3.5-9B permanece bajo Apache 2.0 |
| Formato de pesos | `.n40pack` (formato propietario de Xylolabs para NPU); el modelo base se distribuye en formato Hugging Face Transformers (compatible con vLLM, SGLang y KTransformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un modelo de lenguaje causal con codificador de visión y una arquitectura híbrida que combina Gated DeltaNet (atención lineal con 32 cabezas V y 16 cabezas QK, dimensión de cabeza 128) con Gated Attention clásica (16 cabezas Q, 4 cabezas KV, dimensión 256, RoPE de dimensión 64). La dimensión oculta es 4096, la dimensión intermedia de la FFN es 12288 y el vocabulario de embeddings de tokens es 248.320 (con padding). Incluye MTP (multi-token prediction) entrenado con múltiples pasos. Según la model card del base, se entrenó con fusión temprana sobre tokens multimodales y un pipeline de post-entrenamiento con RL a escala de "millones de agentes"; no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso concreto de RLHF o DPO.

La aportación de Xylolabs no altera la arquitectura: recompila el decodificador de texto para una tarjeta NPU PCIe con `xylo-npu-compiler` y aplica cuantización de pesos a 8, 6 y 4 bits con activaciones en 16 bits, usando en las variantes de menor precisión transformadas de Hadamard y GPTQ, además de un esquema "Global8" cuyos detalles técnicos no se especifican en la información proporcionada. No se documentan en la ficha datos sobre el proceso de cuantización (calibración, conjunto de datos, pérdida de precisión medida).

## Capacidades

- Generación de texto en inglés, chino, coreano y multilingüe (cobertura declarada de 201 idiomas en el modelo base).
- Razonamiento, código, matemáticas y comprensión visual heredados del modelo base (el repositorio solo contiene el decodificador de texto compilado; no se indica que incluya el codificador de visión para NPU).
- Contexto muy largo: 262.144 tokens nativos, extensible hasta 1.010.000 tokens.
- Multi-token prediction (MTP) entrenado con múltiples pasos en el modelo base.
- Soporte de tool calling / function calling y flujos de agente: no se detalla de forma específica en la información proporcionada para esta compilación.
- Ejecución en NPU PCIe mediante el runtime `npu40-rt` y el formato `n40pack`.
- Modo thinking: no disponible en la información proporcionada para esta compilación.

## Casos de uso

- Procesamiento de documentos largos en local: con 262.144 tokens de contexto nativo (hasta 1.010.000 extensibles), el modelo puede analizar libros, expedientes o bases de código extensas en un nodo con tarjeta NPU sin segmentar el texto.
- Asistentes multilingües para inglés, chino y coreano: el soporte declarado de esos tres idiomas y la cobertura multilingüe del base lo hacen adecuado para atención al cliente o traducción asistida en esos mercados.
- Despliegue en hardware NPU en el borde o en servidores sin GPU: las tres variantes cuantizadas (10,07 GB, 8,10 GB y 7,98 GB) permiten escoger el equilibrio entre huella de memoria y precisión (W8A16 frente a W4A16) en una tarjeta PCIe NPU.
- Generación de código y asistencia a programadores en entornos con NPU: el modelo base está orientado a código y agentes; en esta compilación el decodificador de texto es el único componente empaquetado.
- Razonamiento con cadenas largas y agentes multi-paso: la arquitectura híbrida (Gated DeltaNet + atención) reduce el coste de inferencia con contextos largos, útil para pipelines de agentes con historial extenso.
- Evaluación e investigación de cuantización: la disponibilidad de tres variantes con precisiones distintas (W8, W6, W4 con Hadamard+GPTQ) permite comparar degradación de precisión en el mismo modelo base.
- Rellenado y resumen de informes en lote: el coste por token reducido de la atención lineal y la cuantización a 4/6 bits lo hacen viable para procesado por lotes en NPU.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados comparativos del modelo base Qwen3.5-9B frente a GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking y Qwen3-30BA3B-Thinking-2507, pero los valores numéricos de esa tabla no están disponibles en la información proporcionada (solo el encabezado y la imagen `qwen3.5_small_size_score.png`).

No se han publicado resultados de benchmarks en la información disponible para esta compilación cuantizada de Xylolabs (no hay medidas de perplejidad ni de pérdida de precisión de las variantes W8/W6/W4).

## Requisitos de hardware

- Hardware objetivo: tarjeta NPU PCIe compatible con el formato `npu40`/`n40pack` y el runtime `npu40-rt`; no se especifica modelo de tarjeta ni capacidad de memoria en la información disponible.
- Huella de los pesos: 10,07 GB (W8A16), 8,10 GB (W6A16 Hadamard+GPTQ) y 7,98 GB (W4A16 mixed-W8 Hadamard+GPTQ); el repositorio completo ocupa 26,2 GB.
- VRAM/GPU recomendadas: no disponible para este formato; los ficheros `n40pack` no son cargables directamente por vLLM, llama.cpp, Ollama o TGI. El modelo base Qwen/Qwen3.5-9B sí es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers.
- Estado de los ficheros: la model card advierte de que conservan el diseño de contenedor anterior y que `npu40-rt` solo podrá cargarlos tras sustituirlos por copias convertidas en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Mobilint-ARIES | 9B | 262.144 (ext. 1.010.000) | Xylolabs Proprietary 1.0 sobre los compilados | `n40pack` para NPU; 0 descargas |
| Qwen/Qwen3.5-9B (base) | 9B | 262.144 (ext. 1.010.000) | Apache 2.0 | Transformers, vLLM, SGLang, KTransformers |
| GPT-OSS-20B | no disponible en la información | no disponible | no disponible | citado en la tabla de benchmarks del base |
| Qwen3-30BA3B-Thinking-2507 | 30B (A3B activos) | no disponible | no disponible | citado en la tabla de benchmarks del base |

Rendimiento comparado: los datos numéricos de la tabla de benchmarks del modelo base no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sin datos publicados de calidad tras cuantizar: no hay medición de la degradación de W8/W6/W4 frente al base.
- Los ficheros actuales no son cargables por `npu40-rt` sin conversión previa según la propia model card; verificar el estado del repositorio antes de descargar 26,2 GB.
- Licencia propietaria sobre los ficheros compilados (Xylolabs Proprietary License 1.0): revisar el fichero LICENSE antes de cualquier uso comercial; el modelo base es Apache 2.0, pero eso no cubre los artefactos compilados.
- Solo se incluye el decodificador de texto: las capacidades de visión del modelo base no están garantizadas en esta compilación.
- Riesgo de alucinación y sesgos: herencia del modelo base; no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- Idiomas: la ficha del repositorio declara en, zh, ko y multilingüe; no hay validación específica publicada para español.
- Ausencia de tracción: 0 descargas y 0 likes, lo que reduce la probabilidad de que los problemas de integración con el runtime hayan sido contrastados por terceros.
- Hardware muy específico: no es desplegable en GPU convencional en este formato; requiere el stack de Xylolabs (compilador y runtime).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revisión concreta del base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Compilador NPU de Xylolabs: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio de assets/compilación: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Imagen de benchmarks del base: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
