# unsloth/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por el equipo Qwen de Alibaba, distribuido en el repositorio de Unsloth en Hugging Face. Forma parte de la serie abierta Qwen4, que hereda la arquitectura del modelo insignia Qwen4-Max, un diseño ultra-disperso (ultra-sparse) orientado a aplicaciones agénticas de largo horizonte. El modelo combina atención lineal con atención dispersa para reducir drásticamente la huella de caché y habilitar una ventana de contexto nativa de 1.048.576 tokens.

La arquitectura es un transformer híbrido con mezcla de expertos (MoE): 35.000 millones de parámetros totales con solo 3.000 millones activos por token, a los que se suman 20.000 millones de parámetros en embeddings n-gram y 2.000 millones en un módulo MTP (multi-token prediction). Incorpora un codificador de visión, lo que lo sitúa en la categoría image-text-to-text. El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

La relevancia actual reside en su eficiencia: al activar solo una fracción de los parámetros y emplear atención híbrida, ofrece inferencia rápida con contexto de un millón de tokens, apta para despliegues autoalojados. El modelo está pensado para tareas de productividad sostenida, desarrollo de código, generación visual y flujos agénticos de varios pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido (Gated DeltaNet + Qwen Sparse Attention) con MoE y codificador de visión |
| Parametros totales | 56.823.261.843 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido de 40 capas con un patrón repetido 10 veces: tres bloques de Gated DeltaNet (atención lineal) seguidos de un bloque de Qwen Sparse Attention. La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida; el presupuesto de atención dispersa es de 512 bloques o 2048 tokens. La dimensión oculta es 2048 y el vocabulario está acolchado a 248.320 tokens.

La capa MoE contiene 256 expertos con dimensión intermedia 512, de los que se activan 8 enrutados más 1 compartido. Incorpora un residual con compuerta de 4 ramas y rango de cuello de botella 256. Los embeddings n-gram (bigramas y trigramas, 10 millones de entradas en la capa 2) mejoran la calidad sin coste computacional adicional. El módulo MTP de una capa, entrenado con múltiples pasos, habilita decodificación especulativa. El modelo pasó por preentrenamiento y postentrenamiento; la model card no detalla el volumen de tokens ni la composición del dataset, ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos con modo de pensamiento (etiquetas think) y niveles de esfuerzo diferenciados.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante codificador de visión.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas y flujos de trabajo de conocimiento.
- Soporte de tool calling y function calling (integrado en la API de Qwen Cloud).
- Razonamiento matemático y tareas de productividad profesional.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más conciso.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia agéntica de largo horizonte: el modelo puede mantener tareas de varios pasos durante sesiones prolongadas gracias a su contexto de 1.048.576 tokens y a su entrenamiento orientado a flujos de trabajo profesionales.
- Análisis de documentos extensos y bases de código completas: la ventana de un millón de tokens permite procesar repositorios o expedientes enteros sin fragmentación, con menor huella de caché por la atención lineal.
- Desarrollo de código en producción: su soporte de tool calling y su capacidad para frontend, 3D y videojuegos lo hacen adecuado para pipelines de CI/CD y generación asistida de código.
- Automatización de atención al cliente: conversaciones multi-turno con contexto largo y modo de pensamiento configurable para equilibrar latencia y calidad.
- Procesamiento de imágenes con texto (image-text-to-text): descripción, extracción de información y razonamiento sobre capturas, gráficos o documentos escaneados.
- Despliegue autoalojado eficiente: con solo 3B parámetros activos, es viable en infraestructura propia con SGLang, vLLM o TokenSpeed, reduciendo coste por token frente a modelos densos equivalentes.
- Investigación y prototipado con fine-tuning: al estar en formato transformers y licencia Apache 2.0, se puede ajustar y redistribuir sin restricciones comerciales.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en el texto proporcionado. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 113,7 GB en safetensors, por lo que en precisión completa requiere varios aceleradores. Con cuantización de 4 bits podría situarse en torno a 30-35 GB, aunque no hay cifras confirmadas.
- GPU recomendadas: no disponible en la información; por tamaño, se orienta a A100/H100 o GPUs de 48 GB o más para pesos sin cuantizar.
- ¿Cabe en GPU de consumo? No disponible de forma confirmada; con cuantización agresiva podría ser posible en GPUs de 24 GB, pero no hay datos oficiales.
- Opciones de despliegue: SGLang, vLLM, TokenSpeed y Hugging Face Transformers; también es compatible con endpoints compatibles.
- Latencia y throughput: no disponibles; la model card indica que varían significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el propio ecosistema Qwen4 incluye Qwen4-Max (modelo insignia ultra-disperso para aplicaciones agénticas) y Qwen3.8-Flash-Next (generación anterior de la arquitectura), pero no se aportan parámetros, contexto ni rendimiento de estos para una comparación rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos generativos; no se aportan tasas ni evaluaciones específicas.
- Limitaciones de contexto o idioma: aunque el contexto es de 1.048.576 tokens, el rendimiento efectivo en contextos muy largos no está documentado; los idiomas soportados no se especifican.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribución, pero conviene revisar las condiciones del modelo base (Qwen/Qwen4-35B-A3B) y de los componentes opcionales de Unsloth.
- Caveats para producción: la eficiencia y el throughput dependen fuertemente del framework de inferencia; se recomienda SGLang, vLLM o TokenSpeed en lugar de transformers para cargas altas. El tamaño del repositorio (113,7 GB) exige planificación de almacenamiento y ancho de banda.
- La model card está en inglés y no documenta el proceso de alineación (RLHF/DPO) ni la composición del dataset, lo que limita la evaluación de riesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unsloth/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Recipe de vLLM: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- SGLang: https://www.sglang.io/
- vLLM: https://vllm.ai/
- Unsloth: https://unsloth.ai/
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth
- Documentación de Unsloth Desktop: https://unsloth.ai/docs/desktop
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
