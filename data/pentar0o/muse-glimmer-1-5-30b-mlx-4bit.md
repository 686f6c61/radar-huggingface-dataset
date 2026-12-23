# Pentar0o/Muse-Glimmer-1.5-30B-MLX-4bit

## Resumen

Muse Glimmer 1.5 30B MLX 4 bits es una conversión cuantizada del modelo denso Muse-Glimmer-1.5-30B de Meta Superintelligence Labs (diciembre de 2026), publicada por el usuario Pentar0o en Hugging Face para su uso en Apple Silicon mediante el framework MLX. El modelo original es un transformer denso de 29,6 mil millones de parámetros, 52 capas y atención local/global en proporción 3:1, con un contexto anunciado superior al millón de tokens. Esta variante cuantiza el modelo de lenguaje a 4 bits en formato afín con grupos de 64, mientras que el codificador de percepción (ViT-G/14) se mantiene en BF16.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en hardware Apple (Mac Studio M5 Ultra, entre otros) para un modelo de gran tamaño que, de otro modo, requeriría GPUs de centro de datos. La conversión ha sido validada únicamente para texto y tool calling; la entrada de imagen y vídeo no está verificada en este portage. El repositorio ocupa 19,5 GB y se distribuye bajo licencia Apache 2.0, con la política de uso de Meta adjunta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención local/global 3:1, 52 capas |
| Parámetros totales | 29,6 mil millones (modelo base) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | Más de 1 millón de tokens (anunciado por el modelo base) |
| Tipos de cuantización | 4 bits afín MLX, group size 64 (modelo de lenguaje); BF16 para el codificador de imágenes |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md de Meta adjunta) |
| Formato de pesos | MLX safetensors (repositorio de 19,5 GB) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer denso de 29,6 mil millones de parámetros con 52 capas y un esquema de atención local/global en proporción 3:1, lo que permite manejar contextos de más de un millón de tokens. La versión 1.5 incorpora en el codificador de percepción los parámetros `use_ij_pos_encoding` y `video_compression_ratio`, orientados a entrada de imagen y vídeo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Esta conversión concreta no es la cuantización INT4 reentrenada por Meta (QAD), sino una cuantización afín MLX de 4 bits con grupos de 64 aplicada sobre los pesos BF16 de referencia. El codificador de imágenes ViT-G/14, su adaptador y su proyección se mantienen en BF16 sin cuantizar. El tokenizador, la plantilla de chat, la configuración de generación y el procesador se copian sin cambios del repositorio original.

## Capacidades

- Generación de texto y razonamiento (validado en la conversión).
- Tool calling / function calling en formato OpenAI (validado).
- Conversación multi-turno con contexto muy largo (más de 1 millón de tokens anunciado en el modelo base).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Entrada de imagen y vídeo: el modelo base la soporta, pero esta conversión NO la ha validado (el portage Swift no lee aún los nuevos parámetros del codificador).
- Modo de razonamiento y decodificación especulativa mediante un asistente externo opcional (DFlash-2).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de más de un millón de tokens, manteniendo el historial completo del cliente sin truncamiento.
- Generación de código en producción: soporta tool calling en formato OpenAI y puede integrarse en pipelines de CI/CD para generar, revisar o corregir código con llamadas a herramientas externas.
- Asistentes locales en Apple Silicon: despliegue en Mac Studio o MacBook con MLX, sin necesidad de GPU dedicada, para tareas de razonamiento y generación de texto en local.
- Procesamiento de documentos extensos: análisis de contratos, informes o bases de código completas aprovechando el contexto de más de un millón de tokens.
- Agentes multi-paso: el soporte de tool calling y razonamiento permite construir agentes que encadenen llamadas a herramientas y decisiones intermedias.
- Aceleración con decodificación especulativa: en respuestas largas, el uso del asistente DFlash-2 eleva el débito de 52,9 a 84,5 tokens/s en Mac Studio M5 Ultra 96 GB, útil para generación de contenido extenso.
- Investigación y evaluación de modelos: como variante cuantizada de un modelo de Meta, sirve para comparar el impacto de la cuantización 4 bits frente a BF16 en tareas de texto y tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Únicamente se reportan métricas de rendimiento de inferencia medidas el 19/12/2026 en un Mac Studio M5 Ultra de 96 GB, con generación de 800 tokens y lectura de un prompt de 16.300 tokens:

| Configuración | Débito de generación | Memoria |
|---|---|---|
| Sin asistente | 52,9 tokens/s | 16 GB |
| Con asistente DFlash-2 | 84,5 tokens/s | 20 GB |

El autor advierte que el gain del asistente depende del texto: es nulo o negativo en respuestas de pocas decenas de tokens y notable en respuestas largas.

## Requisitos de hardware

- VRAM/memoria estimada: 16 GB en Mac Studio M5 Ultra 96 GB sin asistente; 20 GB con el asistente DFlash-2 (medido por el autor). El repositorio ocupa 19,5 GB en disco.
- GPU recomendadas: Apple Silicon (Mac Studio M5 Ultra 96 GB es la máquina de validación). No se reportan pruebas en GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en Apple Silicon con al menos ~20 GB de memoria unificada disponibles; no se dispone de datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: MLX (formato nativo del repositorio), mlx-swift-lm con el portage Swift de la arquitectura `muse_glimmer`, y Tohru AI Engine (servidor local compatible OpenAI y Anthropic para Mac, con soporte de Muse Glimmer aún no publicado). El autor indica que el carga mediante mlx-lm o mlx-vlm en Python no ha sido verificada.
- Latencia y throughput: 52,9 tokens/s sin asistente y 84,5 tokens/s con asistente DFlash-2 en Mac Studio M5 Ultra 96 GB (prompt de 16.300 tokens, generación de 800 tokens).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada. Como referencia estructural, el propio autor publica variantes alternativas del mismo modelo base:

| Variante | Cuantización | Repositorio |
|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-4bit | 4 bits afín, group size 64 | Este repositorio |
| Muse-Glimmer-1.5-30B-MLX-6bit | 6 bits | Pentar0o/Muse-Glimmer-1.5-30B-MLX-6bit |
| Muse-Glimmer-1.5-30B-MLX-8bit | 8 bits | Pentar0o/Muse-Glimmer-1.5-30B-MLX-8bit |
| Muse-Glimmer-1.5-30B (base) | BF16 | meta-models/Muse-Glimmer-1.5-30B |

No se dispone de comparativas con modelos de otros fabricantes (parámetros, contexto, rendimiento, licencia) en la información disponible.

## Limitaciones y advertencias

- La entrada de imagen y vídeo NO ha sido validada en esta conversión; el portage Swift no lee aún los parámetros `use_ij_pos_encoding` y `video_compression_ratio` añadidos en la versión 1.5.
- La carga mediante mlx-lm o mlx-vlm en Python no ha sido verificada.
- Esta cuantización no es la INT4 reentrenada por Meta (QAD), por lo que puede haber diferencias de calidad frente a la versión oficial cuantizada.
- El soporte de Muse Glimmer en Tohru AI Engine no está disponible en una versión publicada.
- El asistente DFlash-2 puede degradar el rendimiento en respuestas cortas (gain nulo o negativo).
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe.
- Licencia Apache 2.0, pero se adjunta la política de uso de Meta (USAGE_POLICY.md), que puede imponer restricciones adicionales para uso comercial.
- El recuento de parámetros del repositorio no está verificado; no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante 8 bits: https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-MLX-8bit
- Variante 6 bits: https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-MLX-6bit
- Asistente DFlash-2: https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
