# sebbed/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión, publicado bajo el identificador `sebbed/Qwen3.8-27B` en Hugging Face. Según la model card, forma parte de la familia Qwen3.8 de Alibaba (generación posterior a Qwen3.5 y Qwen3.6) y se presenta como un modelo denso de 27B parámetros, nativo multimodal (imagen y vídeo), orientado a tareas de codificación, trabajo profesional, investigación y flujos agénticos de largo horizonte. El repositorio contiene pesos y ficheros de configuración en formato Transformers, compatibles con vLLM, SGLang y TokenSpeed.

Arquitectura híbrida: combina capas de atención lineal Gated DeltaNet con capas de atención completa (Gated Attention) en un patrón repetido, más un módulo de predicción multi-token (MTP). El contexto nativo es de 262.144 tokens, extensible hasta 1.000.000, y el modelo incorpora control flexible de razonamiento mediante modo thinking activado por defecto, parámetro `reasoning_effort` y retención de contexto de razonamiento (`preserve_thinking`).

Es relevante porque propone un modelo denso de 27B con ventana de contexto muy amplia, capacidades de visión y control de razonamiento, en un segmento donde la mayoría de alternativas multimodales de ese tamaño recurren a arquitecturas MoE. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque la autoría del repositorio (`sebbed`) no coincide con la organización oficial de Qwen y el modelo no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con Vision Encoder; capas Gated DeltaNet (atención lineal) y Gated Attention; MTP (Multi-Token Prediction) |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativo; extensible hasta 1.000.000 |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); repo de 55,6 GB |
| Dimension oculta | 5.120 |
| Numero de capas | 64 |
| Layout de capas | 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Cabezas de atencion lineal (Gated DeltaNet) | 48 para V y 16 para QK; dimension de cabeza 128 |
| Cabezas de atencion completa (Gated Attention) | 24 para Q y 4 para KV; dimension de cabeza 256; RoPE dim 64 |
| FFN (dimension intermedia) | 17.408 |
| Embedding / salida LM | 248.320 (con padding) |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un transformer causal con codificador de visión integrado. La columna vertebral del lenguaje alterna bloques de atención lineal Gated DeltaNet y bloques de atención completa Gated Attention en una proporción de 3 a 1, repetida 16 veces hasta sumar 64 capas. Las capas DeltaNet usan 48 cabezas para V y 16 para QK con dimensión 128, mientras que las capas de atención completa usan 24 cabezas para Q y 4 para KV con dimensión 256 y RoPE de 64 dimensiones. La FFN tiene dimensión intermedia de 17.408 y el vocabulario (embedding y salida LM) es de 248.320 entradas con padding.

El entrenamiento incluye fase de preentrenamiento y postentrenamiento, e incorpora MTP (Multi-Token Prediction) entrenado con múltiples pasos, técnica que permite decodificación especulativa nativa y mejora el throughput de generación. La model card menciona mejoras en planificación autónoma, manejo de retroalimentación del entorno y compatibilidad con harnesses de desarrollo, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. Tampoco se especifican los datos del codificador de visión ni el rango de duración de vídeo soportado más allá de la mención a "vídeos de escala horaria".

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto, desactivable por petición y ajustable mediante `reasoning_effort`.
- Retención de contexto de razonamiento entre mensajes históricos mediante `preserve_thinking`.
- Codificación y tareas de terminal agéntico (la model card cita Terminal Bench 2.1 / Terminus).
- Comprensión nativa de imágenes y vídeos: diagramas STEM, documentos y vídeos de hasta escala horaria.
- Ejecución agéntica de largo horizonte: planificación autónoma y procesamiento de retroalimentación del entorno.
- Compatibilidad con harnesses y herramientas de desarrollo populares (sin detallar cuáles).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque la orientación agéntica y la mención a "herramientas integradas oficiales" en la versión alojada sugieren capacidad en este sentido.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agente de codificación en terminal: el modelo puede operar sobre entornos de línea de comandos, interpretar la salida de comandos y corregir errores en varios pasos, gracias a su entrenamiento específico en Terminal Bench 2.1 y a la planificación autónoma descrita en la model card.
- Análisis de documentos técnicos largos: con 262.144 tokens de contexto nativo (ampliable a 1M), puede procesar manuales, informes o bases de código completas en una sola pasada sin troceado.
- Comprensión de vídeo de larga duración: útil para resumen automático de reuniones, análisis de grabaciones de vigilancia o extracción de eventos en vídeos de escala horaria, aprovechando el codificador de visión nativo.
- Asistencia en investigación científica: interpretación de diagramas STEM, figuras de papers y tablas, combinada con razonamiento en modo thinking para explicar metodologías o verificar cálculos.
- Automatización de flujos multi-paso con herramientas: integrable en pipelines donde el modelo planifica, invoca herramientas externas y valida resultados, con la ventaja de poder desactivar el razonamiento para reducir latencia en pasos simples.
- Generación de código en producción: compatible con vLLM y SGLang, puede desplegarse como servicio de completado o revisión de código en CI/CD, con decodificación especulativa vía MTP para mejorar el throughput.
- Atención al cliente multimodal: gestión de conversaciones multi-turno con imágenes adjuntas (capturas, fotos de producto) y contexto largo, manteniendo el hilo de razonamiento entre turnos con `preserve_thinking`.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, pero en la información proporcionada solo se ha conservado la cabecera y la primera fila parcial (Agentic terminal coding, Terminal Bench 2.1), sin los valores numéricos. No se han publicado resultados numéricos de benchmarks en la información disponible.

| Benchmark | Qwen3.8-27B | Qwen3.6-27B | Qwen3.7-Plus | Muse Glimmer-30B | Opus4.6 Max |
|---|---|---|---|---|---|
| Terminal Bench 2.1 (Terminus) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Resto de benchmarks | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y caché KV; requiere al menos 80 GB en una sola GPU o reparto en varias.
- Cuantización: no se especifican tipos soportados en la información disponible; en Q8 el peso rondaría 28 GB y en Q4 unos 14-16 GB, pero estos valores son estimaciones por tamaño, no datos confirmados.
- GPU recomendadas: H100 80 GB o A100 80 GB para BF16 en una sola tarjeta; multi-GPU (2× A100/H100) para mayor margen de contexto.
- Consumer GPU: no cabe en BF16 en tarjetas de 24 GB (RTX 4090); requeriría cuantización agresiva y aun así el contexto de 262K sería inviable. Posible en RTX 4090/5090 solo con cuantización de 4-8 bits y contexto reducido, sujeto a confirmación.
- Despliegue: Transformers, vLLM, SGLang y TokenSpeed según la model card; llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles. El uso de MTP sugiere decodificación especulativa nativa, que típicamente mejora el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B | 27,78B denso | 262K nativo / 1M extensible | Texto + imagen + vídeo | Apache 2.0 | Hugging Face (repo `sebbed`) |
| Qwen3.6-27B | 27B (no confirmado) | no disponible | no disponible | no disponible | Citado en la model card |
| Qwen3.7-Plus | no disponible | no disponible | no disponible | no disponible | Citado en la model card (posiblemente API) |
| Muse Glimmer-30B | 30B (por nombre) | no disponible | no disponible | no disponible | Citado en la model card |

No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas de las alternativas en la información proporcionada, por lo que la comparación se limita a parámetros y contexto.

## Limitaciones y advertencias

- El repositorio pertenece al usuario `sebbed`, no a la organización oficial de Qwen; conviene verificar la procedencia y autenticidad de los pesos antes de usarlos en producción.
- No registra descargas ni likes en el momento de la consulta, lo que impide validar su adopción por la comunidad.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en modo thinking sin verificación.
- Idiomas soportados: no declarados; no se puede garantizar calidad fuera de los idiomas principales de Qwen.
- Contexto extensible a 1M: la extensión más allá de 262.144 tokens requiere técnicas adicionales y puede degradar la calidad; no se detalla el método.
- Licencia Apache 2.0: permite uso comercial, pero el titular del copyright y la cadena de procedencia de los pesos no están claros en la información disponible.
- La versión alojada en Qwen Cloud con 1M de contexto por defecto y herramientas integradas está anunciada como "coming soon", por lo que las capacidades en local pueden diferir de las del servicio.
- No se especifican requisitos de cuantización ni formatos GGUF, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sebbed/Qwen3.8-27B
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
- Servicio Qwen Cloud: https://www.qwencloud.com
