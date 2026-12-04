# OrbitLabsCo/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje y visión de tipo denso (27.000 millones de parámetros) publicado por OrbitLabsCo bajo licencia Apache 2.0 y distribuido en formato nativo de Hugging Face Transformers. Según la model card, se presenta como la generación más reciente de la familia Qwen de modelos abiertos, construida sobre la base arquitectónica de Qwen3.5 y orientada a tareas de programación, trabajo profesional, investigación y flujos agénticos de largo horizonte. El repositorio, sin embargo, aparece vacío en el momento de la consulta (0,0 GB, 0 descargas, 0 likes), por lo que los pesos no están efectivamente disponibles.

El modelo combina un codificador visual con un transformer causal que alterna capas de atención lineal (Gated DeltaNet) y atención completa con compuertas (Gated Attention) en un patrón de 16 bloques de 4 capas. Declara una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.000.000, y un vocabulario de 248.320 entradas. Incorpora control flexible de razonamiento mediante modo thinking activable por petición, un parámetro `reasoning_effort` para ajustar la profundidad y `preserve_thinking` para conservar el contexto de razonamiento entre turnos.

La relevancia del modelo radica en su propuesta de modelo denso compacto con capacidades nativas de visión y vídeo, pensado para despliegues sin infraestructura masiva y para integración en herramientas de desarrollo. No obstante, conviene tratar la ficha con cautela: la información procede exclusivamente de la model card del autor y no hay verificación independiente ni artefactos publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador visual; híbrido de Gated DeltaNet (atención lineal) y Gated Attention |
| Parámetros totales | 27B |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (Transformers); compatible con vLLM, SGLang y TokenSpeed según la model card |
| Dimensión oculta | 5.120 |
| Número de capas | 64 |
| Layout de capas | 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Cabezas de atención lineal | 48 para V, 16 para QK; dimensión 128 |
| Cabezas de atención completa | 24 para Q, 4 para KV; dimensión 256 |
| Dimensión RoPE | 64 |
| Dimensión intermedia FFN | 17.408 |
| Vocabulario | 248.320 (con padding) |
| MTP (Multi-Token Prediction) | Entrenado con múltiples pasos |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con codificador visual que intercala dos tipos de capas: Gated DeltaNet, una forma de atención lineal con 48 cabezas para V y 16 para QK con dimensión 128, y Gated Attention convencional con 24 cabezas de consulta y 4 de clave-valor con dimensión 256. El patrón se repite 16 veces en bloques de tres capas lineales seguidas de una capa de atención completa, lo que sugiere un diseño orientado a reducir el coste computacional en contextos largos manteniendo capacidad de atención global periódica. La dimensión oculta es de 5.120 y la FFN intermedia de 17.408.

El entrenamiento se describe en dos fases, preentrenamiento y postentrenamiento, sin que la model card detalle el número de tokens, la composición del dataset ni si se emplearon RLHF o DPO. Se menciona el uso de Multi-Token Prediction (MTP) entrenado con múltiples pasos, una técnica que permite predecir varios tokens por paso y que habitualmente se asocia a decodificación especulativa para acelerar la inferencia. También se declara control flexible de razonamiento mediante modo thinking, `reasoning_effort` y `preserve_thinking`. No hay información sobre innovaciones adicionales ni sobre la metodología de alineación.

## Capacidades

- Generación de texto, razonamiento y tareas de conocimiento general y profesional.
- Programación: la model card destaca mejoras en coding y en tareas agénticas de terminal (Terminal Bench 2.1).
- Razonamiento matemático y científico, con soporte de diagramas STEM según la descripción de visión.
- Comprensión nativa de imágenes y vídeo, incluyendo documentos y vídeos de hasta una hora de duración.
- Modo thinking activado por defecto, desactivable por petición, con profundidad de razonamiento ajustable mediante `reasoning_effort`.
- Retención de contexto de razonamiento entre mensajes históricos mediante `preserve_thinking`.
- Ejecución agéntica: planificación autónoma y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Compatibilidad con harnesses y herramientas de desarrollo populares, según la model card.
- Soporte de tool calling y function calling: no se detalla explícitamente en la información disponible, aunque la orientación agéntica y la mención de herramientas integradas en la versión alojada sugieren capacidad en este sentido; no confirmado.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de tareas de terminal y CI/CD: el modelo está entrenado para Terminal Bench 2.1 y puede integrarse en pipelines para interpretar salidas de comandos, corregir errores y ejecutar pasos de compilación o despliegue de forma autónoma.
- Asistencia a programadores en IDE: con 262.144 tokens de contexto nativo puede cargar repositorios completos o varios ficheros y razonar sobre dependencias entre módulos sin truncar.
- Análisis de documentos técnicos con imágenes: el codificador visual permite procesar diagramas de arquitectura, gráficas y tablas escaneadas junto al texto, útil en ingeniería y documentación técnica.
- Procesamiento de vídeo de larga duración: la ventana extensible hasta 1.000.000 de tokens y el soporte de vídeos de hasta una hora permiten resumir reuniones, clases o grabaciones de incidencias.
- Agentes autónomos de investigación: el modo thinking y `preserve_thinking` permiten cadenas de razonamiento multi-paso con memoria del contexto previo, adecuado para tareas de búsqueda y síntesis de información.
- Atención al cliente con contexto largo: la ventana de 262.000 tokens permite gestionar conversaciones multi-turno con historial extenso y documentación adjunta sin perder coherencia.
- Generación de código en producción: la compatibilidad declarada con vLLM, SGLang y TokenSpeed facilita el despliegue en servicios de inferencia con throughput alto.
- Análisis de vídeo para control de calidad industrial: la comprensión de vídeo nativa permite detectar anomalías en grabaciones de procesos sin pipelines externos de visión.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, organizada por categorías (Coding, etc.). Sin embargo, en la información proporcionada solo aparece la cabecera y la primera fila (Agentic terminal coding, Terminal Bench 2.1) sin valores numéricos visibles. No se dispone de cifras verificables para MMLU, HumanEval, GSM8K ni el resto de benchmarks mencionados.

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo denso de 27B, en FP16 serían necesarios aproximadamente 54 GB solo para pesos, y en cuantización de 8 bits unos 27 GB; estas cifras son estimaciones generales, no datos del autor.
- GPU recomendadas: no especificadas. Por tamaño, un modelo de 27B en precisión completa requiere GPUs de clase A100 80 GB o H100; en cuantización podría ejecutarse en una RTX 4090 de 24 GB, aunque no hay confirmación del autor.
- ¿Cabe en GPU de consumo? No confirmado. Dependerá de la cuantización disponible, que no se detalla.
- Opciones de despliegue: la model card menciona compatibilidad con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponibles.
- Existe una versión alojada en Qwen Cloud con contexto de 1M por defecto y herramientas integradas, según la model card, pero el servicio figura como "coming soon".

## Comparativa con modelos similares

La model card incluye una tabla comparativa con los siguientes modelos, aunque sin valores numéricos visibles en la información disponible:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B | 27B denso | 262.144 (ext. 1M) | Apache 2.0 | Repositorio vacío en HF |
| Qwen3.6-27B | 27B (según nombre) | No disponible | No disponible | No disponible |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | No disponible |
| Muse Glimmer-30B | 30B (según nombre) | No disponible | No disponible | No disponible |
| Opus4.6 Max | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo verificables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face aparece con 0,0 GB y sin descargas ni likes: los pesos podrían no estar realmente publicados o el repositorio estar incompleto. Verificar antes de cualquier uso en producción.
- La model card está redactada en un tono promocional y remite a un servicio en la nube propio; parte de la información (benchmarks, disponibilidad) no es verificable de forma independiente.
- No se detallan los datos de entrenamiento, la composición del dataset ni el proceso de alineación, lo que impide evaluar sesgos conocidos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Idiomas soportados no declarados: no hay garantía de calidad multilingüe más allá del inglés.
- Aunque la licencia es Apache 2.0, conviene revisar los términos de los componentes preentrenados y del codificador visual antes de uso comercial.
- El modo thinking activado por defecto incrementa el coste de inferencia y la latencia; en producción puede requerir desactivación selectiva.
- No hay información sobre cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.
- El contexto extensible a 1.000.000 de tokens se anuncia para la versión alojada; la extensión en local no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/OrbitLabsCo/Qwen3.8-27B
- Qwen Cloud (servicio alojado, según model card): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
