# teru00801/hawks-qwen3_5-35b-a3b-mlx-4bit-1203

## Resumen

Hawks-qwen3_5-35b-a3b-mlx-4bit-1203 es una conversión a formato MLX de 4 bits de un modelo de lenguaje basado en la arquitectura Qwen3.5 MoE, publicada por el usuario teru00801 en Hugging Face. El identificador del modelo sugiere una arquitectura de mezcla de expertos con aproximadamente 35.000 millones de parámetros totales y alrededor de 3.000 millones de parámetros activos por token, aunque los pesos reales en safetensors suman 34.660.608.768 parámetros. El modelo está pensado para inferencia en hardware Apple Silicon mediante la librería mlx-lm, no para GPU convencionales.

El modelo se distribuye como un artefacto de cuantización (4 bits, formato MLX) más que como un modelo original con model card técnica detallada. No se documentan en la información disponible los datos de entrenamiento, el proceso de alineación, la longitud exacta de contexto ni la licencia aplicable. Esta ficha se limita a lo que puede verificarse a partir de los metadatos y del contenido del repositorio.

Su relevancia es acotada: se trata de un artefacto derivado, sin descargas ni interacciones registradas en el momento de la consulta, orientado a desarrolladores que quieran ejecutar un modelo MoE de gran tamaño en un Mac con memoria unificada. Para evaluación en producción conviene remitirse al modelo base original de Qwen, del que no se aportan referencias en este repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (tag `qwen3_5_moe`) |
| Parámetros totales | 34.660.608.768 (según safetensors) |
| Parámetros activos | no disponible (el identificador sugiere ~3B, sin confirmación en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (formato MLX) |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), librería `mlx` |
| Tamaño del repositorio | 19,5 GB |
| Pipeline | text-generation |
| Fecha de creación | 2026-12-03 |

## Arquitectura y entrenamiento

La etiqueta `qwen3_5_moe` indica una arquitectura de mezcla de expertos (MoE) dentro de la familia Qwen3.5, con un total de 34.660 millones de parámetros. El sufijo "a3b" del identificador apunta a un diseño con aproximadamente 3.000 millones de parámetros activos por token, patrón habitual en los modelos MoE de Qwen (activación dispersa sobre un subconjunto de expertos). No obstante, la model card no confirma este dato ni detalla el número de expertos, el mecanismo de enrutamiento ni el tipo de atención empleado.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otra alineación. Tampoco se documenta ninguna innovación técnica específica más allá de la propia arquitectura MoE. El repositorio es una conversión a 4 bits realizada con herramientas MLX (probablemente `mlx_lm.convert`), por lo que las características de entrenamiento corresponden al modelo base original, no descrito aquí.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat (`chat_template`) aplicable mediante el tokenizer.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen3.5 MoE, aunque no verificadas en este artefacto.
- Soporte de conversaciones multi-turno mediante `apply_chat_template`.
- Ejecución en Apple Silicon a través de `mlx-lm`, con carga directa del repositorio.
- Capacidades multilingües: limitadas a inglés según los metadatos (`language: en`).
- Tool calling, function calling, agentes y modo thinking: no disponibles en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Prototipado local en Mac: cargar el modelo con `mlx-lm` para experimentar con un MoE de ~35B en memoria unificada, aprovechando la cuantización a 4 bits para reducir la huella a ~19,5 GB.
- Asistentes conversacionales en inglés sobre hardware Apple: integrar el modelo en una aplicación de escritorio o CLI que requiera generación de texto sin depender de la nube.
- Evaluación comparativa de cuantizaciones: usar este artefacto como referencia para medir la degradación de calidad frente a pesos en precisión completa del modelo base.
- Generación de texto en pipelines de investigación: experimentar con prompts y plantillas de chat para estudiar el comportamiento de un MoE disperso en inferencia local.
- Desarrollo de herramientas de línea de comandos: aprovechar la API de `mlx_lm.generate` para tareas de redacción, resumen o reescritura en inglés.
- Docencia y demostraciones: ilustrar el funcionamiento de un modelo MoE cuantizado en un entorno controlado sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~19,5 GB para los pesos en 4 bits, más overhead de contexto y caché KV; se recomienda al menos 24-32 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (series M1/M2/M3/M4, especialmente variantes Pro, Max y Ultra). No está pensado para GPU NVIDIA.
- GPU consumer: no aplica en el sentido habitual; el equivalente sería un Mac con memoria unificada suficiente. En GPUs convencionales requeriría conversión a otro formato (GGUF, safetensors estándar) no incluida en el repositorio.
- Opciones de despliegue: `mlx-lm` (librería declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hawks-qwen3_5-35b-a3b-mlx-4bit-1203 | 34,66B totales (activos no confirmados) | no disponible | no disponible | MLX 4-bit | Hugging Face (0 descargas) |
| Modelo base Qwen3.5 MoE (original) | ~35B (según identificador) | no disponible | no disponible en esta ficha | safetensors | no disponible en la información |
| Otras conversiones MLX de Qwen MoE | variable | variable | variable | MLX | no disponible en la información |

No se dispone de datos de rendimiento ni de especificaciones verificadas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros y formato.

## Limitaciones y advertencias

- Artefacto derivado sin model card técnica: no se documentan datos de entrenamiento, alineación ni evaluación.
- Licencia no especificada: no puede asumirse uso comercial; es imprescindible verificar la licencia del modelo base Qwen original antes de cualquier despliegue en producción.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Contexto: longitud no documentada, lo que impide planificar aplicaciones con ventanas largas.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluaciones que lo cuantifiquen en este artefacto.
- Cuantización a 4 bits: puede degradar la calidad frente a los pesos originales; no se aportan métricas de degradación.
- Sesgos: no documentados; se heredan los del modelo base, desconocidos en esta ficha.
- Repositorio sin tracción (0 descargas, 0 likes): no hay evidencia de uso ni validación por la comunidad.
- Compatibilidad limitada a MLX: no utilizable directamente en ecosistemas CUDA sin conversión adicional.

## Enlaces

- Hugging Face: https://huggingface.co/teru00801/hawks-qwen3_5-35b-a3b-mlx-4bit-1203
- Librería MLX-LM: no disponible en la información proporcionada (referenciada en la model card como `mlx-lm`).
- Paper, blog o repositorio del modelo base Qwen3.5 MoE: no disponible en la información proporcionada.
