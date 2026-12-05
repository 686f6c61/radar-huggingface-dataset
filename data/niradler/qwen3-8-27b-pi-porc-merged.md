# niradler/Qwen3.8-27B-pi-porc-merged

## Resumen

Qwen3.8-27B-pi-porc-merged es un modelo multimodal de tipo image-text-to-text publicado por el usuario niradler en Hugging Face. Se trata de la fusión en bf16 del adaptador LoRA Qwen3.8-27B-pi-porc sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por el equipo Qwen de Alibaba. El resultado es un checkpoint de aproximadamente 27.780 millones de parámetros (27,78 B) que conserva intactos el codificador de visión y las capas MTP del modelo original, e incorpora los pesos del adaptador en las capas de lenguaje.

El propósito del modelo es servir como motor de un agente de programación: concretamente, se ha entrenado para funcionar detrás del agente de código pi (de earendil-works) junto con la extensión porc, que conecta pi con el sistema ORC del propio autor. Según la model card, en el benchmark porc-bench (56 tareas, 5 intentos por tarea) la tasa de éxito pasa del 67,1 % con el adaptador pi estándar al 80,7 % con porc. Es relevante ahora porque ofrece un checkpoint fusionado listo para servir con vLLM, sin necesidad de gestionar adaptadores LoRA, y porque el autor publica además versiones GGUF para cuantización.

La arquitectura subyacente es la del modelo Qwen3.8-27B (familia qwen3_5 según los tags), con capacidades multimodales y de razonamiento. La información disponible no detalla la composición exacta del transformer ni la longitud de contexto nativa del modelo base, aunque la receta de despliegue del autor fija `--max-model-len 131072`, lo que sugiere una ventana de contexto de al menos 131.072 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia qwen3_5), con codificador de visión y capas MTP; detalles completos no disponibles |
| Parametros totales | 27.781.427.952 (27,78 B, dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; la receta de vLLM usa `--max-model-len 131072` |
| Tipos de cuantizacion | bf16 en el repo principal; GGUF en el repo Qwen3.8-27B-pi-porc-GGUF (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 55,6 GB); GGUF en repo separado |
| Tipo de pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.8-27B |
| Metodo de fusion | LoRA fusionado como W + (alpha / r) · B · A, alpha 192, r 96, computado en fp32 y almacenado en bf16 |
| Fecha de publicacion | 2026-12-04 |

## Arquitectura y entrenamiento

El checkpoint es el resultado de fusionar un adaptador LoRA sobre el modelo base Qwen3.8-27B. La fusión se realizó por pares LoRA, plegando cada par en su peso base mediante la fórmula W + (alpha / r) · B · A con alpha = 192 y r = 96, calculada en fp32 y almacenada en bf16. Todos los demás pesos, incluidos el codificador de visión y las capas MTP (multi-token prediction), se mantienen sin cambios respecto al modelo base. No se dispone de información sobre la composición del dataset de entrenamiento del adaptador, el número de tokens utilizados ni si hubo etapas de RLHF o DPO; la model card remite a la ficha del adaptador para la receta de entrenamiento completa.

La innovación principal no está en la arquitectura, sino en el ajuste fino orientado a agentes: el modelo se entrena y evalúa con el modo de razonamiento desactivado (thinking off) y con la API Chat Completions, que es el régimen de uso con el que se obtuvieron los resultados de porc-bench. El despliegue recomendado con vLLM emplea `--language-model-only`, caché de prefijos, `--mamba-cache-mode align`, parser de tool calls `qwen3_xml`, parser de razonamiento `qwen3` y `enable_thinking: false` por defecto.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a tareas de agente.
- Comprensión de imagen y texto (pipeline image-text-to-text), gracias al codificador de visión heredado del modelo base.
- Soporte de tool calling / function calling, con parser específico `qwen3_xml` en vLLM y `--enable-auto-tool-choice`.
- Razonamiento multi-paso y uso como motor de agentes de código (integación con pi y porc/ORC).
- Razonamiento explícito opcional mediante etiquetas think, gestionado por el parser `qwen3` de vLLM (desactivado por defecto en la configuración recomendada).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de código: el modelo se evalúa en porc-bench, un benchmark de tareas de programación dentro de un repositorio.

## Casos de uso

- Agente de programación local: el modelo se sirve con vLLM y se conecta al agente pi mediante la extensión porc, permitiendo que el agente navegue por un repositorio, seleccione un proyecto ORC y ejecute tareas de edición de código con una tasa de éxito medida del 80,7 % en porc-bench.
- Automatización de tareas de mantenimiento en repositorios: con 131.072 tokens de contexto en la configuración recomendada, puede cargar fragmentos amplios de código y documentación para tareas de refactorización o corrección de errores.
- Asistente de desarrollo con tool calling: la integración con el parser `qwen3_xml` y `--enable-auto-tool-choice` permite invocar herramientas externas (ejecución de tests, búsqueda en el repo, llamadas a APIs) dentro de un pipeline de CI/CD.
- Procesamiento de documentación técnica con imágenes: al ser image-text-to-text, puede analizar diagramas, capturas de pantalla o documentación escaneada junto con texto para generar explicaciones o código asociado.
- Despliegue en infraestructura propia sin gestión de adaptadores: al ser un checkpoint fusionado en bf16, se puede servir directamente con vLLM sin cargar LoRA por separado, lo que simplifica la operación en producción.
- Base para cuantizaciones propias: el autor indica que el checkpoint sirve como fuente para generar cuantizaciones; los usuarios pueden producir versiones GGUF o de menor precisión adaptadas a su hardware.
- Evaluación comparativa de agentes: el modelo y su benchmark porc-bench permiten reproducir experimentos sobre la influencia de adaptadores específicos en tareas de agente de código.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| porc-bench (56 tareas, 5 intentos por tarea) | Adaptador pi estándar | 67,1 % de tasa de éxito |
| porc-bench (56 tareas, 5 intentos por tarea) | Con extensión porc | 80,7 % de tasa de éxito |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para este checkpoint fusionado.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55,6 GB solo para los pesos, más overhead de caché KV y activaciones; se recomienda al menos 80 GB de VRAM para servir con contexto largo.
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB o GPUs con 80 GB o más de memoria. Con contexto de 131.072 tokens la caché KV puede requerir memoria adicional significativa.
- GPUs de consumo: el checkpoint bf16 no cabe en GPUs de consumo típicas (RTX 4090 con 24 GB); para estas sería necesario recurrir a las versiones GGUF cuantizadas del repo Qwen3.8-27B-pi-porc-GGUF.
- Opciones de despliegue: vLLM es la opción documentada por el autor, con los flags `--language-model-only`, `--enable-prefix-caching`, `--mamba-cache-mode align`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml`, `--reasoning-parser qwen3` y `--max-model-len 131072`. Para GGUF se puede usar llama.cpp u Ollama, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.
- Cliente del agente: pi-coding-agent 1.7.0 vía npm, con la extensión `@orc/pi`, apuntando a un endpoint compatible con OpenAI Chat Completions.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-pi-porc-merged | 27,78 B | 131.072 en la receta de vLLM | apache-2.0 | Checkpoint fusionado con adaptador para agente pi/porc; 80,7 % en porc-bench |
| Qwen/Qwen3.8-27B (base) | 27,78 B | no disponible | apache-2.0 | Modelo base sin el ajuste para agente; resultados en porc-bench no disponibles |
| niradler/Qwen3.8-27B-pi-porc (adaptador) | 27,78 B (base + LoRA) | no disponible | apache-2.0 | Adaptador LoRA sin fusionar; 67,1 % en porc-bench con el adaptador pi estándar |

No se dispone de datos de benchmarks estándar que permitan comparar este modelo con alternativas de otros desarrolladores de la misma categoría.

## Limitaciones y advertencias

- El modelo está ajustado específicamente para el agente pi y la extensión porc; su rendimiento fuera de ese ecosistema no está documentado y podría degradarse.
- La evaluación se realizó con thinking desactivado y con la API Chat Completions; usar otros regímenes (por ejemplo, modo razonamiento activado o la API Responses) puede alterar los resultados.
- No hay información sobre sesgos, datos de entrenamiento ni composición del dataset del adaptador, lo que dificulta evaluar riesgos de sesgo.
- Riesgo de alucinación inherente a los modelos de lenguaje; en tareas de código puede generar APIs o funciones inexistentes.
- No se documentan los idiomas soportados; el soporte multilingüe no está garantizado.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y el adaptador deben verificarse por separado; el autor no detalla restricciones adicionales.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del checkpoint.
- El contexto máximo real del modelo base no se confirma en la model card; los 131.072 tokens son el valor configurado en la receta de vLLM, no una especificación verificada.
- El despliegue en bf16 requiere hardware de gama alta (80 GB de VRAM o más); en GPUs de consumo es necesario usar cuantizaciones GGUF, cuyos niveles no se detallan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niradler/Qwen3.8-27B-pi-porc-merged
- Adaptador LoRA original: https://huggingface.co/niradler/Qwen3.8-27B-pi-porc
- Versiones GGUF: https://huggingface.co/niradler/Qwen3.8-27B-pi-porc-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Agente pi: https://github.com/earendil-works/pi
- Extensión porc para pi: https://github.com/niradler/orc/tree/master/packages/pi
- Sistema ORC: https://github.com/niradler/orc
