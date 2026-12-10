# trymirai/Qwen4-35B-A3B-S

## Resumen

Mirai Qwen4-35B-A3B-S es una cuantización de alta calidad del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba y cuantizado por Mirai Labs (usuario `trymirai`). El objetivo es reducir el peso del modelo para permitir inferencia local eficiente en Apple silicon, manteniendo una fidelidad alta respecto al modelo original en BF16. Se distribuye bajo licencia Apache 2.0 y está empaquetado en formato safetensors para su uso con la librería `uzu`, junto con una CLI propia de Mirai.

El modelo base es un transformer con arquitectura MoE (Mixture of Experts) de 35B parámetros totales, del que esta versión conserva aproximadamente 22.900 millones de parámetros en el checkpoint cuantizado (dato real de safetensors). El pipeline declarado es image-text-to-text, por lo que hereda capacidades multimodales de visión y texto del modelo original. La cuantización emplea una técnica de trellis-coded quantization de estilo QTIP, con rotaciones de Hadamard para reducir valores atípicos en los pesos.

La relevancia de esta ficha radica en que documenta una alternativa práctica para desplegar un modelo multimodal de gran tamaño en hardware de consumo, con métricas de fidelidad publicadas (KL FP32 y acuerdo top-1) y resultados de benchmarks de agentes que permiten comparar el impacto de la cuantización frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hereda la del modelo base Qwen4-35B-A3B) |
| Parametros totales | 22.932.888.611 (checkpoint cuantizado); modelo base declarado como 35B-A3B |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit (tag), 8-bit (tag), 4-bit en tabla de embeddings n-gram, QTIP-style trellis-coded quantization |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria uzu) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales, según la nomenclatura del autor original. Esta versión cuantizada conserva la topología del modelo base pero reduce la precisión de los pesos mediante una cuantización post-entrenamiento seguida de destilación con conciencia de cuantización (quantization-aware distillation). La técnica concreta es trellis-coded quantization de estilo QTIP, en la que el número de bits asignado a cada experto se elige midiendo el impacto en KL dentro del modelo ya cuantizado. Se aplican rotaciones de Hadamard aleatorias para mitigar los valores atípicos de los pesos, y la tabla de embeddings n-gram se almacena como filas enteras de 4 bits.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no se detallan en la información proporcionada; la model card remite a la ficha del modelo original para esos detalles. La innovación técnica destacable de esta versión es la asignación adaptativa de bits por experto guiada por KL, junto con la destilación posterior a la cuantización, que busca preservar el comportamiento del modelo BF16 con un tamaño de repositorio de 97 GB.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text: acepta imágenes y texto como entrada, según el pipeline declarado.
- Soporte de tool calling y function calling: implícito en los benchmarks de agentes publicados (AppWorld, DABstep, Terminal-Bench).
- Razonamiento multi-paso y uso de agentes en entornos de terminal y APIs, evidenciado por los resultados en Terminal-Bench 2.1 y AppWorld.
- Capacidades de código y matemáticas: no se detallan explícitamente en la información disponible, pero son esperables en un modelo de esta familia; se indica como no disponible la confirmación concreta.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple silicon: el modelo está empaquetado para la CLI de Mirai y la librería `uzu`, con un tamaño de repo de 97 GB y cuantización de 2/8 bits, lo que permite ejecutarlo en equipos Mac con memoria unificada suficiente sin depender de GPUs dedicadas.
- Automatización de tareas de agente en terminal: los resultados en Terminal-Bench 2.1 (71% en la versión S previa) lo hacen adecuado para flujos que ejecutan comandos, interpretan salidas y corrigen errores en entornos de línea de comandos.
- Integración con APIs y flujos de trabajo: la puntuación en AppWorld (52%) y DABstep (71%) indica utilidad para agentes que llaman a APIs y resuelven tareas de datos estructurados.
- Asistentes multimodales de escritorio: al ser image-text-to-text, puede procesar capturas de pantalla o imágenes junto con instrucciones de texto en aplicaciones locales de productividad.
- Prototipado e investigación en cuantización: sirve como referencia para estudiar el impacto de QTIP y la asignación adaptativa de bits por experto, con métricas KL y acuerdo top-1 publicadas.
- Despliegue en entornos con restricciones de memoria: la reducción a 2 bits en expertos y 4 bits en embeddings permite ejecutar un modelo de escala 35B en hardware donde la versión BF16 no cabría, manteniendo un 90,04% de acuerdo top-1.
- Evaluación comparativa de fidelidad: útil para equipos que necesitan medir la degradación de un modelo cuantizado frente a su versión BF16 antes de adoptarlo en producción.

## Benchmarks y rendimiento

| Benchmark | Mirai S (release previa) | Qwen4-35B-A3B (BF16) |
|---|---|---|
| AppWorld | 52% | 52% |
| DABstep | 71% | 74% |
| Terminal-Bench 2.1 | 71% | 79% |

| Metrica de fidelidad | Valor |
|---|---|
| FP32 KL (romakl, 20 conversaciones) | 0,11313 |
| Acuerdo top-1 frente a BF16 | 90,04% |

Los datos de benchmarks corresponden a la release previa "Mirai S" según la model card; no se especifica si los valores aplican exactamente a este checkpoint. No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño del repositorio es de 97 GB, por lo que se requiere al menos esa cantidad de memoria unificada o VRAM para cargar los pesos completos.
- GPU recomendadas: el modelo está optimizado para Apple silicon (macOS 27 o posterior) mediante la CLI de Mirai; no se indican GPU NVIDIA o AMD recomendadas.
- Cabe en consumer GPU: no se confirma para GPUs de consumo con 24 GB; el tamaño de 97 GB excede la VRAM de tarjetas como la RTX 4090. En Apple silicon, requiere equipos con memoria unificada igual o superior al tamaño del checkpoint.
- Opciones de despliegue: CLI de Mirai (`brew install --cask mirai`), librería `uzu` (compilable desde el repositorio de GitHub de trymirai). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| trymirai/Qwen4-35B-A3B-S | 22,9B en checkpoint (base 35B-A3B) | no disponible | apache-2.0 | safetensors (uzu) | Cuantizacion 2/8-bit para Apple silicon |
| Qwen/Qwen4-35B-A3B | 35B totales (MoE) | no disponible | no disponible en esta ficha | safetensors | Modelo base BF16; referencia de calidad |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

La comparación directa con alternativas de la misma categoría (otras cuantizaciones de Qwen4-35B-A3B o modelos MoE multimodales de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: 0,11313 de KL FP32 y 90,04% de acuerdo top-1 frente a BF16, lo que implica un 9,96% de desacuerdo en la predicción top-1.
- En benchmarks de agentes, la release previa S mostraba caídas frente al modelo original: DABstep 71% vs 74% y Terminal-Bench 2.1 71% vs 79%; AppWorld se mantiene en 52%.
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan los del modelo base, no documentados aquí.
- Riesgo de alucinación: no cuantificado en la información disponible; es esperable en modelos de esta familia, pero no se aportan datos.
- Limitaciones de contexto e idioma: no disponibles; la model card no especifica ventana de contexto ni lista de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B, que no se detalla en esta ficha.
- Dependencia de plataforma: el flujo principal está pensado para Apple silicon con macOS 27 o posterior y la CLI propietaria de Mirai; el soporte en otras plataformas no está documentado.
- Los benchmarks publicados corresponden a una release previa ("Mirai S") y no necesariamente a este checkpoint exacto; deben tomarse como orientativos.

## Enlaces

- Hugging Face: https://huggingface.co/trymirai/Qwen4-35B-A3B-S
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model card del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/README.md
- Blog de cuantización de Mirai: https://trymirai.com/blog/quantization
- Repositorio Uzu (instrucciones de desarrollo): https://github.com/trymirai/uzu#development
- Logo de Mirai Labs: https://assets.trymirai.com/images/logo/ml_small_logo.svg
