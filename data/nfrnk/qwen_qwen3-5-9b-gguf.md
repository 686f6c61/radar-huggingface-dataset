# nfrnk/Qwen_Qwen3.5-9B-GGUF

## Resumen

Qwen3.5-9B es un modelo multimodal de tipo image-text-to-text desarrollado por Qwen (Alibaba). Esta ficha corresponde a la versión cuantizada en formato GGUF publicada por el usuario nfrnk, que a su vez reutiliza las cuantizaciones generadas por bartowski con llama.cpp. El modelo base cuenta con 9.197.093.888 parámetros y está pensado para tareas de conversación, razonamiento e interpretación de imágenes dentro de un único modelo de tamaño medio.

La relevancia de esta publicación radica en que permite ejecutar un modelo multimodal de casi 9.200 millones de parámetros en hardware de consumo, gracias a la disponibilidad de cuantizaciones que van desde bf16 (18,41 GB) hasta IQ3_XS (alrededor de 4,5 GB). El pipeline declarado es image-text-to-text, lo que indica que el modelo acepta entradas de imagen y texto y genera texto como salida.

La licencia es Apache 2.0, lo que facilita su uso comercial. La model card no proporciona información sobre longitud de contexto, idiomas soportados ni datos de entrenamiento, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text) |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q5_K_L, Q5_K_M, Q4_K_L, Q5_K_S, Q3_K_XL, Q4_1, Q4_K_M, Q4_K_S, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q2_K_L, Q3_K_M, IQ3_M, Q3_K_S, IQ3_XS |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card de esta publicación no detalla la arquitectura interna del modelo base Qwen3.5-9B. Se trata de un modelo multimodal con pipeline image-text-to-text, lo que implica la presencia de un codificador de imagen acoplado a un modelo de lenguaje. No se especifica si emplea atención lineal, mezcla de expertos (MoE) u otras innovaciones, ni el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO.

La información técnica disponible se centra en el proceso de cuantización: las versiones GGUF se generaron con llama.cpp release b9222 usando la opción imatrix con un dataset específico. La model card menciona además la incorporación de capas MTP (multi-token prediction) a partir de la release b9180 de llama.cpp, activables con el parámetro `--spec-type draft-mtp`, lo que sugiere soporte de decodificación especulativa mediante predicción multi-token.

## Capacidades

- Generación de texto conversacional multi-turno, según el formato de prompt ChatML documentado.
- Procesamiento de entradas de imagen junto con texto (pipeline image-text-to-text).
- Modo de razonamiento: el formato de prompt incluye etiquetas think al inicio del turno del asistente, lo que indica soporte de un modo de pensamiento.
- Decodificación especulativa mediante capas MTP con llama.cpp (`--spec-type draft-mtp`).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno mediante el formato ChatML y ejecutarse en herramientas como llama.cpp, LM Studio o Jan AI, lo que permite desplegar un asistente privado sin conexión a servicios externos.
- Análisis de imágenes en local: al ser un modelo image-text-to-text, permite describir, clasificar o extraer información de imágenes dentro de flujos de trabajo que no pueden enviar datos a la nube, por ejemplo en entornos con requisitos de privacidad.
- Prototipado rápido en estaciones de trabajo: las cuantizaciones Q4_K_M (6,17 GB) o IQ4_XS (5,50 GB) caben en GPUs de consumo con 8 GB de VRAM, lo que facilita experimentar con un modelo multimodal sin infraestructura dedicada.
- Razonamiento asistido con modo think: tareas que requieren descomposición de problemas, como resolución de preguntas complejas o análisis de documentos, aprovechando el modo de razonamiento documentado en el formato de prompt.
- Generación asistida en aplicaciones de escritorio: integración en LM Studio, Jan AI o Text Generation Web UI para ofrecer funciones de generación de texto e interpretación de imágenes a usuarios finales en equipos personales.
- Evaluación comparativa de cuantizaciones: el amplio conjunto de cuantizaciones disponibles (desde bf16 hasta IQ3_XS) permite medir el impacto de la compresión en calidad y velocidad dentro de un mismo modelo, útil para investigación sobre cuantización.
- Despliegue en Apple Silicon: las cuantizaciones Q4_1 y Q4_0 incluyen repacking en línea para ARM, lo que las hace adecuadas para inferencia en equipos Mac con memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: bf16 requiere unos 18,41 GB; Q8_0 unos 9,80 GB; Q6_K unos 7,96 GB; Q5_K_M unos 7,11 GB; Q4_K_M unos 6,17 GB; IQ4_XS unos 5,50 GB; IQ3_XS en torno a 4,5 GB.
- GPU recomendadas: para bf16 se necesita una GPU con al menos 20-24 GB de VRAM (RTX 3090, RTX 4090, A100). Para Q4_K_M o inferiores basta con GPUs de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070).
- Cabe en GPU de consumo: sí, con cuantizaciones de Q5_K_M hacia abajo en GPUs de 8 GB o más; las cuantizaciones IQ4_XS y Q4_K_S son las más ajustadas para 8 GB.
- Opciones de despliegue: llama.cpp, ramalama, LM Studio, koboldcpp, Jan AI, Text Generation Web UI, LoLLMs.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Como referencia estructural, el modelo base Qwen3.5-9B podría compararse con otros modelos multimodales de tamaño similar, pero no se aportan datos de rendimiento que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen3.5-9B (este) | 9.197.093.888 | no disponible | apache-2.0 | GGUF, safetensors |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base, por lo que se recomienda evaluar el comportamiento en dominios sensibles antes de usarlo en producción.
- Riesgo de alucinación inherente a los modelos generativos; no se aportan datos específicos de evaluación.
- No se especifica la longitud de contexto máxima, lo que impide planificar aplicaciones que dependan de ventanas largas.
- No se detallan los idiomas soportados; el rendimiento en castellano no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base original en el repositorio de Qwen.
- El repositorio tiene 163,5 GB porque incluye todas las cuantizaciones; descargar solo el archivo GGUF necesario.
- Las cuantizaciones de baja precisión (Q3_K_S, Q2_K_L, IQ3_XS) degradan la calidad de forma notable según la propia model card.
- El soporte de capas MTP requiere versiones recientes de llama.cpp (b9180 o superior) y el parámetro `--spec-type draft-mtp`.
- No hay descargas ni valoraciones registradas en el repositorio, lo que reduce la evidencia comunitaria sobre su funcionamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nfrnk/Qwen_Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b9222: https://github.com/ggml-org/llama.cpp/releases/tag/b9222
- Release de llama.cpp b9180: https://github.com/ggml-org/llama.cpp/releases/tag/b9180
- PR de soporte MTP: https://github.com/ggml-org/llama.cpp/pull/22673
- Dataset imatrix: https://gist.github.com/bartowski1182/82ae9b520227f57d79ba04add13d0d0d
- ramalama: https://github.com/containers/ramalama
- LM Studio: https://lmstudio.ai/
- koboldcpp: https://github.com/LostRuins/koboldcpp
- Jan AI: https://www.jan.ai/
- Text Generation Web UI: https://github.com/oobabooga/text-generation-webui
- LoLLMs: https://github.com/ParisNeo/lollms
