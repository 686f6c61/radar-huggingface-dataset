# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text

## Resumen
El modelo `netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text` es una cuantización MLX de 2,5 bits (texto únicamente) de `meta-models/Muse-Glimmer-1.5-30B`, un transformer denso de 30.000 millones de parámetros del que la model card indica que está orientado a código y flujos de trabajo con agentes, con esfuerzo de razonamiento ajustable y límite de contexto de 1 millón de tokens. Está publicado por `netprojects` para ejecutarse en equipos con Apple Silicon mediante `mlx-lm` (y `oMLX`, activando Trust Remote Code), y omite el codificador de visión de la build original.

Su relevancia técnica reside en la cuantización Terry-coded (TCQ), un esquema de cuantización en trellis en más de un nivel que permite codificar pesos conjuntamente y conservar mayor fidelidad que la cuantización bit a bit a un tamaño de descarga de 9,1 GB (10,7 GB de pico de memoria en pruebas con prompts de 4.096 tokens en un MacBook Pro M5 Max de 128 GB). Con esa reducción de memoria, el modelo cabe en ordenadores personales Apple Silicon de gama alta y permite mantener llamadas a herramientas (tool calling), condición clave para agentes y desarrollo asistido.

Según las medidas publicadas por el autor el 21 de diciembre de 2026 frente a la versión BF16 en MLX, coincide en el 89,0 % de los tokens siguientes en las respuestas propias del modelo (5.142 tokens de 32 prompts de chat), el 81,3 % en documentos (13.845 posiciones de prosa, código y matemáticas), obtiene KL de 0,131 y 0,207 respectivamente y 192/200 en GSM8K.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (variante `muse_glimmer`, con código personalizado) |
| Parámetros totales | 30.000 millones (según el nombre y la model card; recuento en el repo sin verificar) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 de tokens (límite declarado por la model card para el modelo base) |
| Tipos de cuantización | 2,5 bits efectivos, cuantización TCQ (trellis-coded quantization) con LayerFit; pesos STQ/trellis |
| Idiomas soportados | No disponibles en la model card (no se enumera listado) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato propio de MLX), biblioteca `mlx`; se recomienda GGUF para NVIDIA/AMD y LM Studio/Ollama/llama.cpp |
| Tamaño de descarga | 9,1 GB |
| Pico de memoria medido | 10,7 GB (prompt de 4.096 tokens en `mlx-lm`) |
| Razonamiento ajustable | Sí (`reasoning_effort` en la plantilla de chat: p. ej. `"low"`) |
| Visión incluida | No (build solo texto; el codificador de visión es un complemento opcional) |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de 30.000 millones de parámetros con nombre de arquitectura `muse_glimmer`; la cuantización usa código personalizado (`custom_code`), que exige cargar con `trust_remote_code=True`. La model card no detalla el número de tokens de preentrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO, por lo que esos datos son no disponibles. Sí indica que el modelo está optimizado para tareas de código y agentes y que admite esfuerzo de razonamiento ajustable en la plantilla de chat.

La innovación principal de esta build es la cuantización de 2,5 bits con TCQ (cuantización codificada en trellis) y LayerFit: el autor describe que los pesos se codifican de forma conjunta en lugar de uno a uno, de modo que una build pequeña se mantiene más cerca del modelo original. La build omite el codificador de visión y conserva los mismos pesos de texto que la versión `2.5-bit LayerFit TCQ` completa; las métricas de fidelidad solo dependen de esos pesos de texto.

## Capacidades
- Generación de texto conversacional en inglés y otras lenguas (idiomas no enumerados explícitamente).
- Generación de código y tareas de desarrollo asistido, según la model card.
- Llamada a herramientas (tool calling) funcional; se verificó con prompts de tool-call en `mlx-lm`.
- Razonamiento ajustable mediante `reasoning_effort` (p. ej. `low`), diseñado para flujos de agentes.
- Ventana de contexto nominal de 1M tokens en el modelo base.
- Contexto de agentes: soporte de prompts conversacionales con plantilla de chat (`add_generation_prompt=True`).
- Integración en pipelines MLX para macOS con Apple Silicon.
- Encoder de visión no incluido en esta build: requiere la build completa o un complemento opcional.

## Casos de uso
- Desarrollo asistido por código en local: un desarrollador puede cargar los 9,1 GB en un MacBook con Apple Silicon y usar `mlx-lm` o `oMLX` para generación y completado de código sin enviar el proyecto a la nube, gracias al soporte de tool calling.
- Agentes autónomos en estaciones de trabajo macOS: el soporte de tool calling y el modo de razonamiento ajustable permiten ejecutar bucles de agente (leer, decidir, ejecutar herramientas) con un modelo local de 30B sin conexión a servicios externos.
- Generación de documentación técnica: con el contexto nominal de 1M tokens del modelo base se pueden resumir archivos, especificaciones o repositorios completos en una sola inferencia, aunque en esta build conviene acotar prompts por el pico de memoria.
- Automatización de tareas ligeras en entornos macOS: un asistente local que responde preguntas, resume correos o transcribe contenido en notas, con un pico de memoria de ~10,7 GB que cabe en Macs de 32 GB o más.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de fidelidad (coincidencia de siguiente token, KL y GSM8K) frente a BF16 y frente a builds de 3, 4 y 8 bits, lo que permite al investigador cuantificar el impacto de reducir bits en tareas de código y matemáticas.
- Prototipado de IA en investigación sin GPU NVIDIA: investigadores con Apple Silicon pueden reproducir experimentos de tool calling y razonamiento de un modelo de 30B sin depender de servidores CUDA.
- Privacidad en procesamiento local de datos sensibles: al ejecutarse íntegramente en el Mac del usuario, no se envían prompts a terceros, lo que encaja en análisis de documentos internos de oficinas jurídicas o financieras.

## Benchmarks y rendimiento

| Métrica (frente a BF16) | Resultado de esta build |
|---|---|
| Coincidencia de siguiente token, respuestas propias (5.142 tokens de 32 prompts) | 89,0 % |
| Coincidencia de siguiente token, documentos (13.845 posiciones de prosa, código y matemáticas) | 81,3 % |
| KL divergencia, respuestas propias | 0,131 |
| KL divergencia, documentos | 0,207 |
| GSM8K (200 preguntas, greedy, sin razonamiento privado) | 192 / 200 |
| Pico de memoria (prompt 4.096 tokens, mlx-lm) | 10,7 GB |

Para contextualizar, la model card comparte la comparativa del autor entre builds (misma metodología, MacBook Pro M5 Max de 128 GB, 21 de diciembre de 2026):

| Build | Descarga | Siguiente token (propias) | Siguiente token (docs) | KL (propias) | KL (docs) | GSM8K | Pico de memoria |
|---|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1 % | 97,1 % | 0,001 | 0,011 | 193/200 | 34,6 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0 % | 91,3 % | 0,019 | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit TCQ | 12,7 GB | 92,5 % | 85,6 % | 0,066 | 0,129 | 192/200 | 14,2 GB |
| 2,5-bit LayerFit TCQ | 10,8 GB | 89,0 % | 81,3 % | 0,131 | 0,207 | 192/200 | 12,1 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5 % | 76,6 % | 0,260 | 0,322 | 187/200 | 10,6 GB |
| 2,5-bit LayerFit TCQ texto | 9,1 GB | 89,0 % | 81,3 % | 0,131 | 0,207 | 192/200 | 10,7 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K externo) en la información disponible, aparte del GSM8K de 200 preguntas descrito.

## Requisitos de hardware
- VRAM/memoria unificada estimada para inferencia: ~10,7 GB de pico con prompt de 4.096 tokens en `mlx-lm`; el tamaño de descarga es 9,1 GB.
- GPU/plataforma recomendada: Apple Silicon exclusivamente (MLX). El autor lo probó en un MacBook Pro M5 Max de 128 GB; el pico de 10,7 GB lo sitúa al alcance de Macs con 16 GB o más de memoria unificada, aunque los modelos de 32 GB y superiores ofrecen mayor holgura.
- Cabe en GPU de consumo: sí, en Apple Silicon de gama alta. En NVIDIA/AMD no se recomienda usar esta build: el autor remite a los archivos GGUF para GPU NVIDIA/AMD y para LM Studio, Ollama o llama.cpp.
- Opciones de despliegue: `mlx-lm` con `--trust-remote-code`, `oMLX` (activando Trust Remote Code) y `MLX-VLM` solo si se añade el codificador de visión.
- Latencia y throughput: no se han publicado cifras concretas de tokens por segundo en la información disponible; las pruebas del autor son de calidad y memoria, no de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este build (Muse Glimmer 1.5 30B, 2,5-bit texto) | 30B densos | 1M tokens (base) | Apache 2.0 | MLX / Apple Silicon | 9,1 GB, 89 % coincidencia con BF16, 192/200 GSM8K |
| Muse-Glimmer-1.5-30B (BF16 original) | 30B densos | 1M tokens | Apache 2.0 | MLX / Apple Silicon | Referencia de fidelidad; requiere mucha más memoria |
| Build 4-bit LayerFit TCQ del mismo modelo | 30B densos | 1M tokens (base) | Apache 2.0 | MLX / Apple Silicon | 16,2 GB, 96,0 % coincidencia, 194/200 GSM8K |
| Build 8-bit del mismo modelo | 30B densos | 1M tokens (base) | Apache 2.0 | MLX / Apple Silicon | 33,4 GB, 99,1 % coincidencia, 193/200 GSM8K |
| Familia GGUF del mismo modelo (NVIDIA/AMD) | 30B densos | 1M tokens (base) | Apache 2.0 | GGUF / llama.cpp, Ollama, LM Studio | Alternativa multiplataforma |

No se dispone en la información proporcionada de modelos comparables de otros autores con los que contrastar directamente; la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias
- Requiere código personalizado: hay que cargar con `trust_remote_code=True`, lo que implica ejecutar código Python del repositorio y supone un riesgo en producción si no se audita.
- Exclusivo de Apple Silicon: no funciona en GPU NVIDIA/AMD ni en LM Studio, Ollama o llama.cpp; esos entornos deben usar los GGUF alternativos del autor.
- Sin visión: esta build omite el codificador de visión; las tareas de imagen requieren la build completa de 2,5 bits o un complemento opcional.
- Degradación de fidelidad medible: la coincidencia con BF16 cae al 89,0 % en respuestas propias y al 81,3 % en documentos, con KL de 0,131 y 0,207; es plausible que aparezcan errores más frecuentes que en la versión BF16, especialmente en código y matemáticas.
- Riesgo de alucinación: los modelos de lenguaje generativos pueden inventar hechos o APIs; con una cuantización de 2,5 bits, el riesgo aumenta en prompts largos o poco estructurados.
- Idioma: la model card no enumera idiomas soportados; no hay garantía de calidad en castellano u otros idiomas distinto del inglés.
- Sesgos: no se han publicado evaluaciones de sesgo en la información disponible; conviene aplicar filtros en aplicaciones de cara a usuarios.
- Contexto de 1M: aunque el límite declarado del base es de 1M tokens, el pico de memoria de 10,7 GB se midió con prompt de 4.096 tokens; prompts muy largos requieren validar el consumo real y pueden degradar la calidad.
- Licencia: Apache 2.0 permite uso comercial, pero es imprescindible verificar que las dependencias del código personalizado no introduzcan obligaciones adicionales.
- Documentación limitada: no hay datos de entrenamiento, idiomas ni throughput; en producción hay que medir el rendimiento real en el hardware objetivo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Artículos sobre LayerFit y TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Builds GGUF para NVIDIA/AMD y LM Studio/Ollama/llama.cpp: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 4,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4.5bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build 3,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3.5bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Build 2-bit LayerFit TCQ texto: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Build 4-bit INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
