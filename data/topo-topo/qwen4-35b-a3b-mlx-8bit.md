# ToPo-ToPo/Qwen4-35B-A3B-mlx-8bit

## Resumen

Qwen4-35B-A3B-mlx-8bit es una conversión cuantizada a 8 bits del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario ToPo-ToPo para su ejecución en Apple Silicon mediante la librería MLX (concretamente mlx-vlm). El modelo original lo desarrolla el equipo Qwen de Alibaba y combina un transformer MoE (Mixture of Experts) con una torre de visión, lo que le permite procesar entradas de imagen y texto y generar respuestas conversacionales. Esta conversión mantiene la torre de visión en bf16 sin cuantizar y aplica cuantización afina de 8 bits a todas las capas lineales, incluidos los expertos enrutados y las tablas de embeddings PLE.

El interés de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo MoE de gran tamaño (56.000 millones de parámetros totales según los pesos safetensors) en hardware Apple Silicon con un peso en disco de unos 56 GB y una velocidad de generación de aproximadamente 53 tokens por segundo en pruebas internas del autor. La licencia Apache 2.0 facilita su uso comercial y la integración en flujos de trabajo de investigación y desarrollo.

La información disponible sobre el modelo base es limitada: la model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni los resultados de benchmarks estándar, por lo que muchos apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de visión (qwen4_moe), capas de atención, Gated DeltaNet, hyper-connection y PLE n-gram embeddings |
| Parametros totales | 55.964.637.075 (según safetensors); el nombre del modelo indica 35B-A3B, con aproximadamente 3B activos por token |
| Parametros activos | Aproximadamente 3B (según la nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits afina con group size 64 (8.560 bits/peso efectivos); existe versión 4 bits (e4o8) y bf16 sin cuantizar |
| Idiomas soportados | No disponible en la model card; las pruebas del autor cubren japonés e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con atención transformer, complementada con capas Gated DeltaNet, mecanismos de hyper-connection y tablas de embeddings PLE (n-gram) que, según la model card, suman aproximadamente 20.000 millones de parámetros. Incorpora además una torre de visión que permite el procesamiento de imágenes y un cabezal de predicción multi-token (MTP) en los pesos originales, aunque esta conversión no incluye dichos pesos MTP.

La conversión se realizó con mlx-vlm 0.8.3 y mlx 0.32.5, aplicando cuantización afina de 8 bits con group size 64 a todas las capas lineales: expertos enrutados, tablas PLE, lm_head, embed_tokens, proyecciones de atención y Gated DeltaNet, proyecciones de hyper-connection y PLE, experto compartido y routers. La torre de visión se mantiene en bf16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo "thinking" (etiquetas think) activable y desactivable.
- Procesamiento de imágenes y texto (image-text-to-text): descripción de imágenes y respuestas basadas en contenido visual.
- Tool calling / function calling, validado por el autor en japonés e inglés, tanto con thinking activado como desactivado.
- Capacidades multilingües: las pruebas del autor cubren japonés e inglés; el resto de idiomas no está documentado.
- Generación de código y matemáticas: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.

## Casos de uso

- Asistente conversacional multimodal en local para macOS: el modelo puede gestionar conversaciones multi-turno con entrada de imagen y texto directamente en Apple Silicon, sin depender de servicios en la nube, gracias a su formato MLX y su peso de 56 GB en disco.
- Descripción y análisis de imágenes en flujos de accesibilidad: la torre de visión en bf16 permite generar descripciones detalladas de imágenes, útil para herramientas de lectura de pantalla o etiquetado automático.
- Automatización de tool calling en asistentes personales: los resultados del autor (98,3 % en tool calling en japonés con thinking desactivado) indican que el modelo es adecuado para orquestar llamadas a funciones en asistentes de escritorio.
- Prototipado de agentes con razonamiento explícito: el modo thinking permite separar el razonamiento interno de la respuesta final, útil en tareas de planificación y depuración de agentes.
- Investigación en eficiencia de cuantización: al existir versiones 4 bits, 8 bits y bf16 del mismo modelo, sirve como banco de pruebas para estudiar el impacto de la cuantización en calidad y velocidad.
- Generación de texto en japonés e inglés en producción local: la velocidad medida de 53,4 tok/s en respuestas de más de 500 tokens permite su uso interactivo en aplicaciones de escritorio.
- Evaluación de modelos MoE multimodales en hardware de consumo: útil para investigadores que necesitan comparar el comportamiento de un MoE de 56B parámetros en un Mac sin GPU dedicada.

## Benchmarks y rendimiento

La model card incluye una evaluación interna del autor (no benchmarks estándar como MMLU o HumanEval) comparando las conversiones 4 bits, 8 bits y bf16 en un Mac Apple Silicon con mlx_vlm.server, con 3 muestras por caso: 34 sondas cortas en japonés/inglés y 20 escenarios de tool calling por idioma.

| Métrica | 4bit (e4o8) | 8bit | bf16 |
|---|---|---|---|
| Tamaño en disco | 31 GB | 56 GB | 104 GB |
| Precisión en sondas (thinking off) | 92,8 % | 91,3 % | 95,7 % |
| Tool calling en japonés, thinking off | 91,7 % | 98,3 % | 100 % |
| Tool calling en inglés, thinking off | 90,0 % | 93,3 % | 91,7 % |
| Tool calling en japonés, thinking on | 96,7 % | 96,7 % | 96,7 % |
| Tool calling en inglés, thinking on | 100 % | 96,7 % | 96,7 % |
| Prosa japonesa con otros idiomas mezclados (thinking off, temperatura 0,7) | 27/32 | 28/32 | 27/32 |
| Velocidad de generación (mediana, respuestas > 500 tokens) | 56,8 tok/s | 53,4 tok/s | 45,8 tok/s |

El autor advierte que la suite es pequeña y no cubre tareas agénticas de larga duración. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/espacio en disco: aproximadamente 56 GB para la versión 8 bits; 31 GB para la 4 bits; 104 GB para bf16.
- Hardware objetivo: Apple Silicon (Mac con chip M-series); requiere mlx-vlm >= 0.8.3, la primera versión con soporte para qwen4_moe.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato es MLX para Apple Silicon; para GPU NVIDIA habría que usar los pesos originales o conversiones GGUF/safetensors estándar.
- Cabe en GPU de consumo: no en el formato MLX; en el ecosistema Apple, requiere un Mac con memoria unificada suficiente (el autor reporta ejecución con 56 GB en disco, lo que implica al menos 64 GB de memoria unificada recomendable).
- Opciones de despliegue: mlx-vlm (load/generate y mlx_vlm.server); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: 53,4 tok/s de mediana en respuestas de más de 500 tokens (8 bits), 56,8 tok/s (4 bits) y 45,8 tok/s (bf16), medidos en un Mac Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ToPo-ToPo/Qwen4-35B-A3B-mlx-8bit | 55,96B totales, ~3B activos | No disponible | 8 bits MLX | Apache 2.0 | Hugging Face (MLX) |
| ToPo-ToPo/Qwen4-35B-A3B-mlx-4bit | 55,96B totales, ~3B activos | No disponible | 4 bits MLX | Apache 2.0 | Hugging Face (MLX) |
| ToPo-ToPo/Qwen4-35B-A3B-mlx-bf16 | 55,96B totales, ~3B activos | No disponible | bf16 | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen4-35B-A3B (original) | 55,96B totales, ~3B activos | No disponible | bf16 | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de razonamiento largo.
- Mezcla de idiomas: el autor señala que la mezcla de palabras en inglés y caracteres chinos en prosa japonesa ocurre también en bf16, por lo que proviene del modelo base y no de la cuantización (discusión #45 y QwenLM/Qwen4#15).
- La cuantización a 8 bits reduce ligeramente la precisión frente a bf16 en algunas métricas (91,3 % frente a 95,7 % en sondas), aunque mejora el tool calling en japonés sin thinking (98,3 % frente a 100 % en bf16).
- La suite de evaluación es pequeña (34 sondas y 20 escenarios por idioma) y no cubre tareas agénticas de larga duración, por lo que los resultados deben tomarse con cautela.
- No incluye los pesos MTP del modelo original, lo que puede afectar a funcionalidades de decodificación especulativa.
- Requiere mlx-vlm >= 0.8.3; versiones anteriores no cargarán el modelo.
- El tokenizer personalizado del modelo original se sustituye por el tokenizer estándar de Hugging Face con la misma vocabulario; puede haber diferencias sutiles en la tokenización respecto al original.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base y las obligaciones de atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ToPo-ToPo/Qwen4-35B-A3B-mlx-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión 4 bits: https://huggingface.co/ToPo-ToPo/Qwen4-35B-A3B-mlx-4bit
- Versión bf16: https://huggingface.co/ToPo-ToPo/Qwen4-35B-A3B-mlx-bf16
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Discusión sobre mezcla de idiomas: https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/45
- Issue sobre mezcla de idiomas: https://github.com/QwenLM/Qwen4/issues/15
