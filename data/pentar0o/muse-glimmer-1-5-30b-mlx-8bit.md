# Pentar0o/Muse-Glimmer-1.5-30B-MLX-8bit

## Resumen

Muse Glimmer 1.5 30B MLX 8 bits es una conversión cuantizada del modelo denso `meta-models/Muse-Glimmer-1.5-30B` de Meta Superintelligence Labs (diciembre de 2026), publicada por el usuario Pentar0o para su ejecución en Apple Silicon mediante la librería MLX. El modelo original es un transformer denso de 29,6 mil millones de parámetros con 52 capas, atención local/global en proporción 3:1 y una ventana de contexto anunciada de más de un millón de tokens. Esta variante aplica cuantización afín de 8 bits con grupos de 64 a las capas lineales, embeddings y cabeza de vocabulario, manteniendo el codificador de percepción en BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 30B parámetros en hardware Apple Silicon con un consumo de memoria de aproximadamente 29-33 GB, algo inviable con los pesos BF16 originales. La conversión está validada para generación de texto, razonamiento y tool calling en formato OpenAI; la entrada de imagen y vídeo no ha sido validada en esta variante. El repositorio ocupa 33,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención local/global 3:1, 52 capas |
| Parametros totales | 29,6 mil millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Más de 1 millón de tokens (anunciado por Meta) |
| Tipos de cuantizacion | 8 bits afín MLX, grupo 64; codificador de imagen en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md de Meta adjunta) |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,6 mil millones de parámetros distribuidos en 52 capas, con un esquema de atención que alterna atención local y global en proporción 3:1. Esta combinación permite manejar contextos muy largos (más de un millón de tokens según Meta) sin el coste cuadrático completo de la atención global en todas las capas. La versión 1.5 del modelo añade al codificador de percepción los parámetros `use_ij_pos_encoding` y `video_compression_ratio`, orientados al procesamiento de vídeo.

La conversión de Pentar0o no es la cuantización INT4 reentrenada por Meta (QAD), sino una cuantización afín MLX de 8 bits con grupos de 64 aplicada a partir de los pesos BF16 de referencia. El codificador de imágenes (ViT-G/14, adaptador y proyección) se mantiene en BF16 sin cuantizar. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El portage utiliza la arquitectura `muse_glimmer` de mlx-swift-lm.

## Capacidades

- Generación de texto en formato conversacional (pipeline `text-generation`).
- Razonamiento y resolución de tareas de programación, DevOps y administración de sistemas.
- Tool calling / function calling en formato OpenAI, validado en la conversión.
- Capacidad de procesamiento de imagen y vídeo en el modelo base, aunque no validada en esta variante MLX.
- Modo de razonamiento (mencionado en las pruebas del autor).
- Decodificación especulativa mediante un modelo asistente separado (DFlash-2), que aumenta el throughput.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede generar código y resolver tareas de desarrollo (34/37 tareas superadas en el banco del autor, HumanEval 161/164) ejecutándose íntegramente en un Mac Studio M5 Ultra sin conexión a la nube.
- Automatización de DevOps y administración de sistemas: el modelo aborda tareas de scripting y configuración con tool calling en formato OpenAI, integrándose en flujos de trabajo locales.
- Agentes multi-paso con contexto largo: la ventana de más de un millón de tokens permite mantener conversaciones o documentos extensos en memoria, adecuada para análisis de repositorios o documentación completa.
- Atención al cliente automatizada: la generación conversacional y el soporte de tool calling permiten gestionar diálogos multi-turno con acceso a funciones externas.
- Inferencia privada en Apple Silicon: al ejecutarse en local con MLX, el modelo es adecuado para entornos donde los datos no pueden salir del dispositivo.
- Decodificación acelerada con modelo asistente: el asistente DFlash-2 (4 bits) eleva el throughput de 27,5 a 49,5 tokens/s en respuestas largas, útil para aplicaciones interactivas.
- Procesamiento de documentos extensos: el contexto de más de un millón de tokens permite resumir o consultar corpus largos sin fragmentación.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversión (19/12/2026, Mac Studio M5 Ultra 96 GB, temperatura 0, sin asistente):

| Benchmark | Resultado |
|---|---|
| Tareas de programación, DevOps y administración de sistemas | 34/37 |
| HumanEval | 161/164 |
| Llamadas a herramientas (tool calling) | 86/96 |

Rendimiento de inferencia medido (generación de 800 tokens, prompt de 16.300 tokens):

| Configuración | Débito de generación | Memoria |
|---|---|---|
| Sin asistente | 27,5 tokens/s | 29 GB |
| Con asistente DFlash-2 | 49,5 tokens/s | 33 GB |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 29 GB sin asistente y 33 GB con asistente DFlash-2 (medido en Mac Studio M5 Ultra de 96 GB).
- Hardware recomendado: Apple Silicon con al menos 36-48 GB de memoria unificada para el modelo solo; 64 GB o más para margen con contexto largo.
- No cabe en GPU consumer NVIDIA estándar (RTX 4090 de 24 GB) en esta cuantización de 8 bits, dado el tamaño de 33,5 GB del repositorio.
- Opciones de despliegue: MLX (librería `mlx`), portage Swift `mlx-swift-lm`, y Tohru AI Engine (servidor local compatible con OpenAI y Anthropic para Mac). El autor indica que no se ha verificado el carga con mlx-lm ni mlx-vlm en Python.
- Latencia y throughput: 27,5 tokens/s sin asistente y 49,5 tokens/s con asistente DFlash-2 en Mac Studio M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B MLX 8bit (esta ficha) | 29,6B denso | >1M tokens | Apache 2.0 | MLX safetensors | Cuantización 8 bits para Apple Silicon |
| Muse Glimmer 1.5 30B MLX 6bit | 29,6B denso | >1M tokens | Apache 2.0 | MLX safetensors | Variante 6 bits del mismo autor |
| Muse Glimmer 1.5 30B MLX 4bit | 29,6B denso | >1M tokens | Apache 2.0 | MLX safetensors | Variante 4 bits del mismo autor |
| Muse-Glimmer-1.5-30B (base) | 29,6B denso | >1M tokens | Apache 2.0 | BF16 | Modelo de referencia de Meta |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La entrada de imagen y vídeo no ha sido validada en esta conversión: el portage no lee los nuevos parámetros `use_ij_pos_encoding` y `video_compression_ratio` del codificador.
- El carga mediante mlx-lm o mlx-vlm en Python no ha sido verificado por el autor.
- El modelo puede alucinar; no se dispone de datos sobre sesgos conocidos.
- Idiomas soportados no disponibles en la información proporcionada.
- La licencia es Apache 2.0, pero se adjunta la política de uso de Meta (`USAGE_POLICY.md`), que puede imponer restricciones adicionales para uso comercial.
- El asistente DFlash-2 puede degradar el rendimiento en respuestas cortas (ganancia nula o negativa en respuestas de pocas decenas de tokens).
- El soporte de Muse Glimmer en Tohru AI Engine no está todavía en una versión publicada.
- No se dispone de información sobre la composición del dataset de entrenamiento ni sobre técnicas de alineación (RLHF/DPO).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante 6 bits: https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-MLX-6bit
- Variante 4 bits: https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-MLX-4bit
- Asistente DFlash-2: https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
