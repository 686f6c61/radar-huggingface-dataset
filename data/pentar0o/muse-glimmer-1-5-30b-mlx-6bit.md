# Pentar0o/Muse-Glimmer-1.5-30B-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-6bit es una conversión al formato MLX de 6 bits del modelo Muse-Glimmer-1.5-30B, desarrollado por Meta Superintelligence Labs (diciembre de 2026). Se trata de un modelo denso de 29,6 mil millones de parámetros con 52 capas, atención local/global en proporción 3:1 y una ventana de contexto anunciada de más de un millón de tokens. La conversión, publicada por el usuario Pentar0o, está optimizada para Apple Silicon y mantiene el codificador de percepción (ViT-G/14) en BF16.

El valor de esta ficha radica en que permite ejecutar un modelo de ~30B en hardware Apple con cuantización de 6 bits (afín, grupo de 64), lo que reduce el repositorio a 26,5 GB. La conversión ha sido validada únicamente para texto y tool calling en un Mac Studio M5 Ultra de 96 GB; la entrada de imagen y vídeo no está verificada con esta cuantización. Es relevante para desarrolladores que quieran aprovechar MLX en macOS con un modelo de contexto muy largo.

La licencia es Apache 2.0, igual que el modelo original, aunque se incluye la política de uso de Meta (USAGE_POLICY.md). No se dispone de información sobre idiomas soportados ni sobre benchmarks publicados para esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, atención local/global 3:1 (según model card) |
| Parametros totales | 29,6 mil millones (según model card) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | más de 1 millón de tokens (anunciado) |
| Tipos de cuantizacion | MLX 6 bits afín, grupo de 64 (codificador de imagen en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,6 mil millones de parámetros con 52 capas y un patrón de atención local/global en proporción 3:1, según la model card. La versión 1.5 añade `use_ij_pos_encoding` y `video_compression_ratio` al codificador de percepción, lo que indica soporte multimodal (imagen y vídeo) en el modelo original, aunque esta conversión MLX no los ha validado. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La conversión aplica cuantización afín MLX de 6 bits con grupos de 64 sobre las capas lineales, embeddings y cabeza de vocabulario, partiendo de los pesos BF16 de referencia. No es la cuantización INT4 reentrenada por Meta (QAD). El codificador de imágenes (ViT-G/14, adaptador y proyección) se mantiene en BF16 sin cuantizar. Se incluyen `tokenizer.json`, `chat_template.jinja`, `generation_config.json`, `processor_config.json`, `LICENSE` y `USAGE_POLICY.md` del repositorio original. La conversión se realizó con Tohru AI Engine.

## Capacidades

- Generación de texto y razonamiento (validado en la conversión).
- Tool calling / function calling en formato OpenAI (validado).
- Conversación multi-turno mediante chat template incluida.
- Contexto muy largo (más de 1 millón de tokens anunciado).
- Capacidades multimodales (imagen y vídeo) presentes en el modelo base, pero no validadas en esta conversión MLX.
- No se dispone de información sobre capacidades multilingües específicas.
- No se dispone de información sobre modos de pensamiento (thinking) explícitos.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (más de 1 millón de tokens anunciado), lo que permite mantener historiales extensos de clientes sin truncar.
- Generación de código en producción: soporta tool calling en formato OpenAI, lo que facilita su integración en pipelines de CI/CD y agentes de código.
- Análisis de documentos extensos en local: con 26,5 GB de pesos y contexto de un millón de tokens, es adecuado para resumir o consultar repositorios de documentación en un Mac con suficiente memoria unificada.
- Asistentes locales en Apple Silicon: al estar en formato MLX, se integra en aplicaciones macOS mediante mlx-swift y el port Swift de la arquitectura `muse_glimmer`.
- Razonamiento multi-paso con herramientas: la combinación de tool calling y contexto largo permite encadenar llamadas a APIs y mantener el estado entre pasos.
- Prototipado de agentes conversacionales: el chat template y la configuración de generación (temperature 1.0, top_p 0.95, top_k 64) permiten desplegar un asistente funcional con ajustes por defecto.
- Aceleración con asistente especulativo: con el asistente DFlash-2 convertido a 4 bits se alcanzan 58,8 tokens/s frente a 36,7 tokens/s sin él en respuestas largas, útil para generación interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas proporcionadas son de rendimiento en inferencia:

| Metrica | Sin asistente | Con asistente DFlash-2 |
|---|---|---|
| Debito de generacion | 36,7 tokens/s | 58,8 tokens/s |
| Memoria | 23 GB | 27 GB |

Medidas realizadas el 19/12/2026 en un Mac Studio M5 Ultra de 96 GB, con generación de 800 tokens y lectura de un prompt de 16.300 tokens. El asistente convertido se publica por separado como Muse-Glimmer-1.5-30B-assistant-MLX-4bit. Su ganancia depende del texto: nula o negativa en respuestas de pocas decenas de tokens y notable en respuestas largas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 23 GB en inferencia sin asistente y 27 GB con el asistente DFlash-2 (medido en Mac Studio M5 Ultra de 96 GB).
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (el autor validó en Mac Studio M5 Ultra de 96 GB). No se dispone de datos para GPU NVIDIA.
- Cabe en GPU de consumo: no se dispone de información para GPUs de consumo; el formato MLX está orientado a Apple Silicon.
- Opciones de despliegue: mlx-swift (port Swift de la arquitectura `muse_glimmer` de mlx-swift-lm), Tohru AI Engine (servidor local compatible OpenAI y Anthropic para Mac). El autor indica que no se ha verificado el carga mediante mlx-lm ni mlx-vlm en Python.
- Latencia y throughput: 36,7 tokens/s sin asistente y 58,8 tokens/s con asistente DFlash-2 en las condiciones descritas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio autor publica variantes de la misma conversión que pueden servir de referencia:

| Modelo | Cuantizacion | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-6bit | 6 bits afín | 26,5 GB | Apache 2.0 | Hugging Face (Pentar0o) |
| Muse-Glimmer-1.5-30B-MLX-8bit | 8 bits | no disponible | Apache 2.0 | Hugging Face (Pentar0o) |
| Muse-Glimmer-1.5-30B-MLX-4bit | 4 bits | no disponible | Apache 2.0 | Hugging Face (Pentar0o) |
| Muse-Glimmer-1.5-30B (base) | BF16 | no disponible | Apache 2.0 | Hugging Face (meta-models) |

## Limitaciones y advertencias

- La entrada de imagen y vídeo no está validada en esta conversión: la versión 1.5 añade `use_ij_pos_encoding` y `video_compression_ratio` al codificador, que este portaje todavía no lee.
- No se ha verificado el carga mediante mlx-lm ni mlx-vlm en Python; solo se ha validado con el port Swift de la arquitectura `muse_glimmer` de mlx-swift-lm.
- La cuantización es afín MLX de 6 bits, no la cuantización INT4 reentrenada por Meta (QAD); puede haber diferencias de calidad respecto a la versión original.
- La política de uso de Meta (`USAGE_POLICY.md`) se adjunta al repositorio y debe revisarse antes de uso comercial, aunque la licencia sea Apache 2.0.
- No se dispone de información sobre sesgos, riesgo de alucinación ni idiomas soportados.
- El contexto anunciado de más de un millón de tokens no está verificado en esta conversión; las pruebas se realizaron con prompts de 16.300 tokens.
- El rendimiento del asistente especulativo DFlash-2 es nulo o negativo en respuestas cortas, por lo que su uso debe evaluarse según el caso.
- La conversión se realizó con Tohru AI Engine, cuya soporte de Muse Glimmer no está aún en una versión publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante 8 bits: https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-MLX-4bit
- Asistente DFlash-2 (4 bits): https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
