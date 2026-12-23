# vanch007/mlx-pocket-tts

## Resumen

MLX Pocket TTS es una conversión de los pesos del modelo de síntesis de voz Pocket TTS de Kyutai (`kyutai/pocket-tts`) al framework MLX de Apple, preparada por el desarrollador independiente vanch007 para su ejecución local en Macs con Apple Silicon. El artefacto publica el modelo listo para usar, con el módulo generativo FlowLM cuantizado dinámicamente a 8 bits (group size 64) y el códec de audio Mimi mantenido en su precisión original.

El modelo resuelve el problema de la síntesis de voz con clonación de voz en local sobre hardware de consumo Apple Silicon, sin depender de servicios en la nube. Incluye 26 embeddings de voz predefinidos y permite clonación a partir de audio de referencia arbitrario mediante la implementación MLX complementaria. Su relevancia radica en que el repositorio ocupa solo 0,3 GB y la verificación del autor en un M3 Max reporta un factor de tiempo real de 0,338 y un pico de memoria de 0,355 GB.

La ficha se basa exclusivamente en la información pública del repositorio de Hugging Face y de la model card; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FlowLM (generación) + Mimi (códec de audio); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit dinámica con group size 64 en FlowLM; Mimi en precisión original |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 (metadatos de Hugging Face); implementación MLX bajo MIT en GitHub |
| Formato de pesos | safetensors (MLX); tokenizer SentencePiece |

## Arquitectura y entrenamiento

El modelo se compone de dos módulos diferenciados: FlowLM, responsable de la generación, y Mimi, el códec de audio. La conversión publicada aplica cuantización dinámica a 8 bits con group size 64 únicamente sobre FlowLM, mientras que Mimi se conserva en la precisión del modelo fuente. El artefacto incluye `model.safetensors` con carga estricta, `config.json`, `tokenizer.model` (SentencePiece), `quantization.json` como manifiesto reproducible de cuantización y 26 estados de voz predefinidos en `embeddings/*.safetensors`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El modelo deriva de la revisión `492522650173a0653b7575cdc25ae09810e5d741` de `kyutai/pocket-tts`. La verificación del autor sobre un M3 Max reporta una auditoría estricta de pesos superada (316 grupos de parámetros, sin tensores faltantes, extra o desajustados), una onda de audio finita a 24 kHz de 3,52 segundos, un factor de tiempo real de 0,338, un pico de memoria de 0,355 GB y un WER de 0,0 en la reproducción con Whisper.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a 24 kHz.
- Clonación de voz mediante audio de referencia (`--ref-audio reference.wav`).
- 26 embeddings de voz predefinidos incluidos en el artefacto (por ejemplo, la voz `alba`).
- Generación incremental mediante streaming (`--stream`).
- Servidor con interfaz web y API HTTP de streaming (`mlx-pocket-tts serve`).
- Exportación reutilizable de voces, conversión, entrenamiento, checkpointing y destilación según la documentación del repositorio de GitHub.
- No se documentan capacidades de razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Narración local en Mac: generar audio a partir de texto en un Mac con Apple Silicon sin conexión a servicios externos, con un factor de tiempo real de 0,338 y un pico de memoria de 0,355 GB, adecuado para prototipos y producción ligera.
- Clonación de voz con autorización: crear una voz personalizada a partir de un audio de referencia para podcasts, audiolibros o contenido propio, siempre con consentimiento explícito del hablante.
- Integración en aplicaciones de escritorio: usar la API HTTP de streaming del servidor `mlx-pocket-tts serve` para dotar de voz a asistentes o herramientas locales en macOS.
- Generación incremental en tiempo real: emplear `--stream` para reproducir audio mientras se genera, útil en interfaces conversacionales o lectores de pantalla.
- Automatización de pruebas de audio: reproducir voces predefinidas con el WER verificado (0,0 con Whisper) para validar pipelines de reconocimiento de voz o de calidad de audio.
- Investigación en TTS: usar los checkpoints, la destilación y las herramientas de conversión del repositorio para experimentar con cuantización y entrenamiento sobre el modelo base.

## Benchmarks y rendimiento

| Comprobación | Resultado |
|---|---|
| Auditoría estricta de pesos | superada: 316 grupos de parámetros; sin tensores faltantes, extra o desajustados |
| Audio generado | correcto: onda finita a 24 kHz de 3,52 segundos |
| Factor de tiempo real | 0,338 |
| Pico de memoria | 0,355 GB |
| Reproducción con Whisper | WER 0,0 |

Estas métricas son comprobaciones de publicación en una sola máquina (M3 Max) y no constituyen afirmaciones universales de calidad. No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Requiere un Mac con Apple Silicon y Python 3.10 o superior.
- Pico de memoria medido: 0,355 GB en un M3 Max, lo que permite ejecutarlo en equipos Apple Silicon de gama de entrada.
- No se dispone de datos de VRAM para GPUs NVIDIA u otras plataformas; el artefacto está orientado a MLX.
- Despliegue: CLI `mlx-pocket-tts generate`, servidor `mlx-pocket-tts serve` (interfaz web y API HTTP de streaming) y API de Python documentada en el repositorio de GitHub.
- Factor de tiempo real medido de 0,338 (más rápido que tiempo real); no se publican cifras de throughput absoluto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vanch007/mlx-pocket-tts | no disponible | no disponible | RTF 0,338; WER 0,0 (Whisper) en M3 Max | CC BY 4.0 | Hugging Face, solo Apple Silicon |
| kyutai/pocket-tts | no disponible | no disponible | no disponible | según términos upstream | Hugging Face (modelo base) |
| Otros modelos TTS comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros sistemas TTS en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan otros idiomas.
- Riesgo de alucinación en el audio no evaluado de forma sistemática; las métricas publicadas son comprobaciones puntuales de una sola máquina.
- La clonación de voz debe usarse únicamente con autorización explícita del hablante; la model card prohíbe su uso para suplantación, engaño, fraude, acoso, violación de privacidad y actividades ilícitas.
- Licencia CC BY 4.0: requiere atribución a Kyutai y al proyecto Pocket TTS al redistribuir o publicar resultados; los pesos, el tokenizer y las voces incluidas se rigen por los términos upstream.
- La implementación MLX es MIT, con una licencia distinta a la de los pesos.
- Ejecución limitada a Apple Silicon con MLX; no hay soporte documentado para CUDA u otras plataformas.
- El tamaño de parámetros no está verificado y no debe inferirse a partir del tamaño del repositorio (0,3 GB).
- Las métricas de rendimiento son específicas de un M3 Max y no garantizan los mismos resultados en otros equipos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/mlx-pocket-tts
- Repositorio de código y guía de uso: https://github.com/vanch007/mlx-pocket-tts
- Código upstream: https://github.com/kyutai-labs/pocket-tts
- Pesos upstream: https://huggingface.co/kyutai/pocket-tts
- Procedencia de las voces: https://huggingface.co/kyutai/tts-voices
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- Perfil del autor en X: https://x.com/vanchYe
