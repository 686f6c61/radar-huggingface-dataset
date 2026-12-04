# tablinum/Moon-Beam-2-8B-A1B-NVFP4

## Resumen

Moon-Beam 2 · 8B-A1B · NVFP4 es una cuantización en formato GGUF del modelo Moon-Beam 2, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por el usuario tablinum. Con 7.893.392.800 parámetros totales y aproximadamente 1.000 millones de parámetros activos por token, el modelo emplea una estrategia de activación dispersa que reduce el coste computacional de la inferencia manteniendo una capacidad de representación propia de un modelo de 8B. Esta versión concreta es una cuantización NVFP4 de un solo paso (single-pass) generada a partir del checkpoint final de la Stage 3 del modelo original.

La relevancia de esta ficha radica en que se trata de una cuantización mixta que combina NVFP4 para los tensores de expertos enrutados, Q8_0 para la mayoría de tensores, F32 para 215 tensores y Q6_K para los embeddings de tokens. El resultado es un archivo GGUF de 5,48 GB que busca preservar la fidelidad de la distribución de referencia en BF16, con una divergencia KL media de 0,024176 en evaluación mixta y un acuerdo de token superior del 96,457%.

El modelo está pensado para generación de texto en inglés y se distribuye bajo licencia MIT, lo que facilita su uso comercial. Su formato GGUF y su compatibilidad con llama.cpp lo orientan a despliegues en GPU con soporte NVFP4, aunque el autor no publica datos de benchmarks de tareas estándar en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; no se detalla la configuración interna de capas |
| Parametros totales | 7.893.392.800 |
| Parametros activos | Aproximadamente 1.000 millones por token |
| Longitud de contexto | 32.768 tokens (según el ejemplo de arranque con `-c 32768`); no se confirma un máximo oficial distinto |
| Tipos de cuantizacion | NVFP4 (57 tensores de expertos enrutados), Q8_0 (253 tensores), F32 (215 tensores), Q6_K (embeddings de tokens) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo único de 5,48 GB); el modelo base ofrece safetensors y otras variantes |

## Arquitectura y entrenamiento

Moon-Beam 2 es un modelo MoE con 8B parámetros totales y aproximadamente 1B activos por token. La arquitectura dispersa implica que, en cada paso de inferencia, solo se activa una fracción de los expertos, lo que reduce el coste de cómputo y memoria respecto a un modelo denso del mismo tamaño total. La model card no detalla el número de capas, la dimensión oculta, el número de expertos ni la estrategia de enrutamiento, por lo que esos datos no están disponibles.

El modelo base se publica como un checkpoint final de la Stage 3, y la release incluye una implementación de bucle de dos pasos (two-pass loop) en el repositorio fuente. Esta cuantización NVFP4 se genera en un solo paso y se valida frente a la distribución de referencia en BF16 del checkpoint Stage 3, con métricas de divergencia KL y acuerdo de token superior. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta release es la cuantización mixta: NVFP4 para los expertos enrutados, Q8_0 para la mayoría de tensores, F32 para tensores sensibles y Q6_K para los embeddings. El autor indica que se debe usar una build de llama.cpp con soporte NVFP4 y que la validación CUDA se realizó con el runtime Moon-Beam sobre una NVIDIA L40S.

## Capacidades

- Generación de texto conversacional en inglés, según la pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento y generación de contenido general, aunque no se documentan capacidades específicas de matemáticas o código.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que sugiere integración en servicios de inferencia.
- Soporte de cuantización NVFP4 para despliegue eficiente en GPU compatibles.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Generación de texto conversacional en inglés: el modelo puede gestionar diálogos multi-turno dentro de una ventana de 32.768 tokens, adecuado para asistentes y chatbots.
- Despliegue en GPU con soporte NVFP4: al ser una cuantización de 5,48 GB, permite servir el modelo en entornos con memoria limitada usando llama.cpp con `-ngl 99`.
- Prototipado rápido de aplicaciones de texto: la licencia MIT y el formato GGUF facilitan pruebas locales sin restricciones comerciales.
- Evaluación de cuantizaciones: sirve como referencia para comparar la fidelidad de NVFP4 frente a BF16 mediante las métricas de KL y acuerdo de token publicadas.
- Integración en pipelines de generación de contenido en inglés: adecuado para resúmenes, redacción y respuestas automatizadas donde no se requiera multilingüismo.
- Investigación sobre modelos MoE de activación dispersa: permite estudiar el comportamiento de un modelo 8B-A1B en entornos con recursos moderados.
- Servicio de inferencia compatible con endpoints: puede desplegarse detrás de APIs compatibles con llama.cpp para aplicaciones de texto.

## Benchmarks y rendimiento

La información disponible incluye métricas de validación de la cuantización frente a la referencia BF16, no benchmarks de tareas estándar.

| Evaluación | Divergencia KL media | Acuerdo de token superior |
|---|---:|---:|
| Evaluación mixta | 0,024176 | 96,457% |
| WikiText | 0,020390 | 93,854% |

Cada evaluación usó 16 ventanas de 2.048 tokens. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 5,48 GB; con overhead de contexto y runtime, se recomienda al menos 8-10 GB de VRAM para contextos moderados.
- GPU recomendadas: NVIDIA L40S (usada en la validación CUDA del autor) y GPU con soporte NVFP4; no se confirma compatibilidad con otras familias.
- Cabe en GPU de consumo con soporte NVFP4 y al menos 8-10 GB de VRAM; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp con build compatible con NVFP4; el autor menciona el runtime Moon-Beam para la validación CUDA.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparativa con alternativas de la misma categoría (MoE de ~8B totales y ~1B activos) no está disponible.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No se publican benchmarks de tareas, por lo que el rendimiento real en razonamiento, código o matemáticas es desconocido.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación.
- La cuantización NVFP4 introduce una divergencia respecto a BF16 (KL de 0,024176 en evaluación mixta), lo que puede afectar a tareas sensibles a la precisión.
- Requiere una build de llama.cpp con soporte NVFP4; no funcionará en runtimes estándar sin esa capacidad.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No se documentan sesgos conocidos ni limitaciones específicas de contexto más allá de la ventana indicada.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4
- Modelo base (pesos completos): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- GGUF y builds de bucle: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- MLX 4-bit mix: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX
- MLX 8-bit: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit
- Runtime Moon-Beam para llama.cpp: https://github.com/chadstthomas-svg/llama.cpp/releases/tag/mbloop-b2
- Checkpoint fuente (árbol del repositorio): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B/tree/0c0fc64b54a4cf5430807dc71f9b2300bba76128
