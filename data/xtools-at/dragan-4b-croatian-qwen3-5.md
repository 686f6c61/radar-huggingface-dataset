# xtools-at/Dragan-4B-Croatian-Qwen3.5

## Resumen
Dragan 4B Croatian Qwen3.5 es un ajuste fino supervisado (SFT) orientado al croata, desarrollado por el usuario de Hugging Face `xtools-at` sobre el modelo base `Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic`, que emplea la arquitectura Qwen3.5-4B. Resuelve un problema concreto: los modelos Qwen conocen algo de croata de serie, pero suelen caer en calcos rígidos del inglés, orden de clíticos incorrecto, derivas hacia vocabulario ekaviano/serbio y una pérdida de calidad de razonamiento cuando se les pide pensar en croata. Dragan se entrena con trazas de razonamiento nativas en croata para conversar, razonar y usar herramientas directamente en croata estándar.

El modelo se distribuye bajo librería `transformers` con pesos en safetensors, con pipeline declarada `image-text-to-text` y etiquetas que indican soporte de razonamiento, código, uso de herramientas, conversación, destilación y una variante "heretic"/"uncensored". La ficha del autor la marca como versión preliminar experimental en evaluación interna. El repositorio ocupa 9,4 GB y acumula 153 descargas y 3 likes en el momento de la consulta.

Su relevancia radica en cubrir un hueco poco atendido: ajustes finos de calidad para croata estándar con trazas de razonamiento propias, validación de entradas ruidosas (sin diacríticos, dialectos kajkavski y čakavski, code-switching croata-inglés en contextos TI) y flujos agénticos multi-paso con recuperación de errores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-4B (según model card) |
| Parametros totales | No disponible (el nombre indica 4B; el recuento de parámetros de la ficha de HF es sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explícita; el entrenamiento usó `max_seq_len=8192` |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF) |
| Idiomas soportados | hr, en, zh, es, ru, ja |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de la arquitectura Qwen3.5-4B a través del checkpoint base `xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic`, un merge SLERP 2x de pesos con ajuste "heretic" (variante que el autor etiqueta como decensored/uncensored). Sobre esa base se aplicó un SFT con LoRA en `bf16` y enmascarado de pérdida solo en el turno del asistente. Hiperparámetros declarados: r=16, alpha=32, tasa de aprendizaje 2e-4, 1,3 épocas y longitud máxima de secuencia 8192. La pérdida de entrenamiento fue 0,699 y la de evaluación 0,787 sobre un holdout proporcional del 5 %.

El conjunto de entrenamiento suma 7.500 entradas. La parte principal es un dataset sintético propio de 2.100 entradas con trazas de razonamiento nativas en croata (`reasoning_content`, etiquetas think) orientado a redacción práctica, lektura (corrección), extracción, contexto croata, STEM, RAG, dialectos, descodificación legal y administrativa, tutoría, localización de UI, antisicofancia y uso agéntico de herramientas. Se complementa con subconjuntos filtrados de la colección croata `croguana` (charla multi-turno y tool calling, QA anclado en Wikipedia, NER y extracción estructurada, aritmética) y con cuatro búferes de replay en inglés (destilados de DeepSeek-V4 y trazas reconstruidas de Claude Opus 4.6 y 4.7, más trazas agénticas de Hermes) de 500 entradas cada uno, con el objetivo de preservar capacidades generales durante el ajuste en croata. No se documenta RLHF ni DPO.

## Capacidades
- Generación de texto y conversación multi-turno en croata estándar, con corrección de estilo (lektura), declinaciones, uso de č/ć e ije/je y colocación de clíticos.
- Razonamiento paso a paso en croata mediante trazas nativas (etiquetas think / campo `reasoning_content`).
- Programación y depuración de código, con flujos de trabajo de terminal y recuperación ante fallos.
- Uso de herramientas (tool calling / function calling), incluida búsqueda web multi-paso.
- Comportamiento agéntico en varios pasos, con trazas de agentes incorporadas al entrenamiento.
- Comprensión de entradas ruidosas: prompts sin diacríticos, dialectos kajkavski y čakavski y code-switching croata-inglés propio de entornos TI.
- Extracción estructurada y reconocimiento de entidades nombradas en croata.
- Razonamiento cuantitativo y matemático paso a paso en croata.
- Diálogo anclado en fuentes (RAG) y resistencia a la sicofancia.
- Capacidades multilingües limitadas a los idiomas declarados: croata, inglés, chino, español, ruso y japonés.
- La ficha declara pipeline `image-text-to-text`; no se detallan en la model card capacidades concretas de visión.

## Casos de uso
- Corrección de textos en croata (lektura) en producción editorial: el modelo se entrenó explícitamente en lektura, declinaciones y colocación de clíticos, por lo que puede aplicarse a validación de textos antes de publicación en sitios, contratos o interfaces.
- Atención al cliente en croata: gestiona conversaciones multi-turno en croata estándar aunque el usuario escriba sin diacríticos o con dialecto, y mantiene registro formal consistente.
- Asistente de código con uso de herramientas: su entrenamiento incluye depuración en terminal y recuperación de errores, lo que permite integrarlo en entornos de desarrollo como copiloto que invoca comandos y analiza salida.
- Flujos agénticos con búsqueda web: las trazas incluidas (Hermes y dataset propio) cubren razonamiento multi-paso con `web_search`, útil para tareas de investigación asistida en croata.
- Extracción de entidades y estructuras en documentos croatas: los subconjuntos `hr-ner-chat` y `hr-wiki-instruct` lo capacitan para NER y QA anclado en fuentes en contextos administrativos y legales.
- Tutoría y explicaciones educativas en croata: las trazas de razonamiento paso a paso permiten generar explicaciones STEM y matemáticas en croata sin traducir mentalmente del inglés.
- Localización de interfaces y textos de producto: el entrenamiento en localización de UI aporta correcciones directas sobre cadenas cortas y terminología.
- RAG en croata: el modelo se entrenó con diálogos anclados y antisicofancia, lo que reduce respuestas inventadas cuando se le suministra contexto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos numéricos reportados por el autor son las pérdidas de entrenamiento (0,699) y de validación (0,787), sin comparaciones frente a otros modelos en tareas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial. Como referencia estructural, el nombre y el base model apuntan a un tamaño 4B; en `bf16` el peso aproximado sería de 8 GB, y en cuantizaciones de 8 y 4 bits de aproximadamente 4 y 2 GB respectivamente. El repo ocupa 9,4 GB.
- GPU recomendadas: no indicadas por el autor. Por tamaño, encaja en GPUs de consumo con 8–12 GB de VRAM en cuantización de 8 bits, y de forma holgada en GPUs de 16–24 GB (RTX 4080/4090) en `bf16`.
- Cabe en GPU de consumo: previsiblemente sí en cuantización de 8 y 4 bits; no hay cifras verificadas.
- Opciones de despliegue: `transformers` (soporte documentado en la model card con `AutoModelForCausalLM` y `torch.bfloat16`). No se publican variantes GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dragan 4B Croatian Qwen3.5 | no disponible (nombre 4B) | no disponible (training 8192) | sin benchmarks publicados | other | safetensors en HF |
| xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic | no disponible | no disponible | no disponible | no disponible (presumiblemente other) | safetensors en HF (modelo base) |
| Qwen3.5-4B (referencia de arquitectura) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |
| croguana/* datasets (no son modelos) | no aplica | no aplica | no aplica | varias (Apache-2.0, CC BY/CC BY-SA, Tencent Hy) | datasets en HF |

No hay datos suficientes para comparar rendimiento con alternativas croatas de la misma categoría.

## Limitaciones y advertencias
- El autor la marca como versión preliminar experimental bajo evaluación interna: no es una versión estable para producción sin validación previa.
- Los benchmarks están ausentes, por lo que no hay medida objetiva de calidad frente a la base Qwen o a modelos croatas existentes.
- El modelo hereda sesgos del base Wukong-heretic (variante "uncensored"/"decensored"), lo que puede reducir las salvaguardas frente a contenido sensible.
- Riesgo de alucinación propio de un modelo de 4B con SFT sobre trazas sintéticas; conviene verificar en contextos legales, médicos o administrativos.
- La licencia es "other": no se aclara en la ficha si permite uso comercial, por lo que debe consultarse antes de producción.
- La ficha lista `image-text-to-text` en el pipeline, pero la model card no documenta soporte de visión; no debe asumirse capacidad multimodal sin pruebas.
- Las trazas de razonamiento se entrenan con etiquetas think; la longitud de esas trazas afecta al uso de contexto efectivo.
- El repositorio de 9,4 GB puede indicar pesos múltiples o bf16; no hay documentación explícita de cuantizaciones listas para desplegar.
- El entrenamiento solo usa 7.500 entradas, lo que limita la robustez frente a dominios no cubiertos por los datasets (p. ej., derecho específico, medicina).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/xtools-at/Dragan-4B-Croatian-Qwen3.5
- Repositorio del autor: https://huggingface.co/xtools-at
- Modelo base: https://huggingface.co/xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic
- Dataset propio: https://huggingface.co/datasets/xtools-at/Dragan-HR-Croatian-Synthetic-Reasoning-Gemini4-Neon-2200x
- Colección croata de datasets: https://huggingface.co/croguana (incluye `hy4-croatian-synthetic-v1`, `hr-wiki-instruct`, `hr-ner-chat`, `hr-arithmetic`)
- Dataset de destilación: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x
- Dataset de trazas (Opus 4.6): https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x
- Dataset de trazas (Opus 4.7): https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x
- Dataset de trazas agénticas: https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
