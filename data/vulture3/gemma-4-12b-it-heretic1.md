# vulture3/gemma-4-12B-it-heretic1

## Resumen

Gemma 4 12B Unified es un modelo multimodal de Google DeepMind, parte de la familia Gemma 4, publicado bajo licencia Apache 2.0. Esta ficha describe la variante `vulture3/gemma-4-12B-it-heretic1`, una versión "decensored" del modelo instructivo oficial `google/gemma-4-12B-it`, generada con la herramienta Heretic v2.1.0 mediante una técnica de ablación de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) que reduce la tasa de rechazos del modelo original. El autor del ajuste es el usuario de Hugging Face `vulture3`.

El modelo base tiene 11.959.730.176 parámetros (aproximadamente 11,95 mil millones), 48 capas y una ventana de contexto de 256K tokens. Emplea una arquitectura transformer densa con atención híbrida que intercala atención local de ventana deslizante (1024 tokens) con atención global, y utiliza claves y valores unificados junto con Proportional RoPE (p-RoPE) en las capas globales para optimizar el consumo de memoria en contextos largos. Es un modelo "encoder-free": procesa texto, imagen y audio de forma nativa sin codificadores separados.

La relevancia de esta variante concreta radica en que modifica el comportamiento de rechazo del modelo original: según la model card, pasa de 99 rechazos sobre 100 en el modelo base a 18 sobre 100 en esta versión, con una divergencia KL de 0,0492 respecto al original. Es un modelo orientado a investigación sobre alineación y edición de comportamiento, no a producción convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window local + atención global), sin codificadores separados |
| Parametros totales | 11.959.730.176 (~11,95B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada (repo en safetensors, sin GGUF publicado) |
| Idiomas soportados | Más de 140 idiomas según la model card del modelo base; lista concreta no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia específica de Gemma 4) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 12B Unified es un transformer denso de 48 capas con vocabulario de 262K tokens y ventana deslizante de 1024 tokens. La innovación arquitectónica principal es la atención híbrida: intercala capas de atención local con capas de atención global, garantizando que la última capa sea siempre global. Las capas globales comparten claves y valores y aplican Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos de hasta 256K tokens. El modelo es nativo multimodal sin codificadores externos: procesa texto, imagen y audio directamente, lo que reduce el tamaño de despliegue y facilita la ejecución local. Dispone de modos de razonamiento (thinking) configurables y soporte nativo del rol `system`.

Sobre el entrenamiento del modelo base no se detallan en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La variante heretic1 se obtiene mediante Heretic v2.1.0 aplicando ARA sobre las capas 1 a 46, con los parámetros: `preserve_good_behavior_weight` 0,0539, `steer_bad_behavior_weight` 0,0001, `overcorrect_relative_weight` 0,7029 y `neighbor_count` 13. El proceso es reproducible según el autor, que incluye un directorio `reproduce` con instrucciones; la propia model card advierte que la versión temporal no debe usarse.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento (thinking) configurables mediante etiquetas think.
- Comprensión de imagen con soporte de relación de aspecto y resolución variables.
- Comprensión de audio nativa (sin codificador separado) en el modelo 12B.
- Procesamiento de vídeo como entrada multimodal según la familia Gemma 4.
- Generación de código y capacidades agénticas mejoradas respecto a versiones anteriores.
- Soporte nativo de function calling / tool calling.
- Soporte del rol `system` para conversaciones estructuradas.
- Multilingüe en más de 140 idiomas.
- Comportamiento de rechazo reducido respecto al modelo original (18/100 frente a 99/100 según la model card).

## Casos de uso

- Investigación sobre alineación y edición de comportamiento: comparar las respuestas del modelo original y de esta variante permite estudiar cómo la ablación ARA afecta a la tasa de rechazos y a la calidad general, usando la divergencia KL reportada como métrica de deriva.
- Evaluación de robustez de filtros de seguridad: desplegar esta variante en un entorno controlado para probar clasificadores y guardrails propios frente a un modelo con menor tasa de rechazo.
- Análisis multimodal local: procesar documentos con texto e imágenes (facturas, capturas, diagramas) en un equipo de sobremesa gracias a los 256K tokens de contexto y a la ausencia de codificadores separados.
- Transcripción y análisis de audio en local: el soporte nativo de audio del 12B permite pipelines de resumen de reuniones o extracción de información de grabaciones sin servicios externos.
- Asistencia a la programación con tool calling: integrar el modelo en un agente que invoque herramientas (ejecución de tests, consultas a APIs) aprovechando el soporte nativo de function calling y el contexto largo para repositorios completos.
- Procesamiento de corpus multilingües: con más de 140 idiomas, es adecuado para clasificación, traducción asistida o extracción de información en lotes de documentos heterogéneos.
- Prototipado de agentes multi-paso: el modo thinking configurable y el contexto de 256K permiten cadenas de razonamiento largas con historial extenso, útil para investigación en agentes autónomos.

## Benchmarks y rendimiento

La model card solo publica métricas comparativas del proceso de decensurado, no benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Métrica | Este modelo | Modelo original (google/gemma-4-12B-it) |
|---|---|---|
| Rechazos | 18/100 | 99/100 |
| Divergencia KL | 0,0492 | 0 (por definición) |

No se han publicado resultados de benchmarks de tareas (razonamiento, código, matemáticas) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16): en torno a 24 GB solo para pesos, más memoria para caché KV; el repo ocupa 24,0 GB.
- En cuantización de 8 bits: aproximadamente 12-13 GB de VRAM; en 4 bits: aproximadamente 7-8 GB, aunque no se publican pesos cuantizados en el repo.
- GPU recomendadas para bf16: A100 40/80 GB, H100, L40S o RTX 6000 Ada; para cuantización 4/8 bits, RTX 4090 (24 GB) o RTX 3090.
- Cabe en GPU de consumo (RTX 4090, 3090) si se cuantiza a 8 o 4 bits; en bf16 no cabe en 24 GB con contexto largo.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para servicio, llama.cpp/Ollama solo si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-4-12B-it-heretic1 (este) | ~11,95B | 256K | Texto, imagen, audio | Apache 2.0 | Variante decensored, 18/100 rechazos |
| google/gemma-4-12B-it | ~11,95B | 256K | Texto, imagen, audio | Apache 2.0 | Modelo base, 99/100 rechazos |
| Gemma 4 31B Dense | 30,7B | 256K | Texto, imagen | Apache 2.0 | Mayor tamaño, sin audio |
| Gemma 4 26B A4B | No disponible | 256K | No disponible | Apache 2.0 | Variante MoE de la familia |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El proceso de decensurado elimina buena parte de los rechazos, lo que implica que el modelo puede generar contenido dañino, ofensivo o inapropiado; no es apto para aplicaciones de cara al público sin guardrails adicionales.
- La model card advierte explícitamente que la versión temporal no debe usarse ("Temporal Version !!Do Not USE!!").
- La divergencia KL de 0,0492 indica deriva respecto al modelo original; puede haber degradación en capacidades no medidas.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Los sesgos del modelo base no se documentan ni se mitigan en esta variante.
- Aunque la licencia declarada es Apache 2.0, el enlace apunta a la licencia específica de Gemma 4; conviene revisar sus términos para uso comercial.
- El repo tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día; no hay validación de la comunidad.
- No se publican pesos cuantizados ni datos de rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vulture3/gemma-4-12B-it-heretic1
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Heretic: https://heretic-project.org
- Página de Gemma en DeepMind: https://deepmind.google/models/gemma/
