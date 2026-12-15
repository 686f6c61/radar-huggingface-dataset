# UnternAI/whisper-large-v3-turbo-LifeMate

## Resumen

LifeMate Whisper Large V3 Turbo v2 es un checkpoint de reconocimiento automático del habla (ASR) obtenido por ajuste fino de `openai/whisper-large-v3-turbo`, desarrollado por el equipo TrustedAI y publicado por UnternAI. Está especializado en peticiones cortas de asistente de voz en vietnamita, incluyendo habla que mezcla vietnamita con nombres y términos en inglés. El modelo forma parte de la solución LifeMate, ganadora del Zalo AI Challenge 2026, donde aporta una de las dos transcripciones que alimentan el esquema Fusion-in-Thought.

El checkpoint tiene 808.878.080 parámetros y se distribuye en formato safetensors (BF16) bajo licencia MIT. Su uso previsto es la transcripción de audio mono a 16 kHz de hasta 30 segundos, con decodificación voraz en vietnamita y un límite de 225 tokens generados. Es relevante porque demuestra una estrategia de ASR en producción basada en complementariedad entre modelos: combinar dos transcripciones reduce el error de palabra del 9,62 % al 3,86 % en la comparación out-of-fold del equipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de hasta 30 segundos) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el runtime usa FP32 en CUDA) |
| Idiomas soportados | vietnamita (vi), con mezcla de términos en inglés en el entrenamiento |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder para ASR. El equipo TrustedAI ajustó todos los parámetros de Whisper durante tres épocas (2.313 pasos), con tasa de aprendizaje `1e-5` y tamaño de lote 16. La receta incluyó enunciados sintéticos con términos en inglés y un 30 % de replay de habla externa en vietnamita, lo que explica su orientación a peticiones cortas de asistente de voz con code-switching vietnamita-inglés.

No se documentan innovaciones arquitectónicas propias: el valor diferencial está en el ajuste fino y en su integración en el esquema Fusion-in-Thought, que conserva ambas transcripciones etiquetadas cuando Whisper y Gipformer discrepan tras la normalización, para que un agente resuelva la diferencia usando el historial de diálogo y los resultados de herramientas.

## Capacidades

- Transcripción de voz a texto en vietnamita para audio mono a 16 kHz de hasta 30 segundos.
- Manejo de habla que mezcla vietnamita con nombres y términos en inglés.
- Decodificación voraz (`num_beams=1`, `do_sample=False`) con `language="vi"`, `task="transcribe"` y `max_new_tokens=225`.
- Salida sin marcas de tiempo (`return_timestamps=False` en el ejemplo de la model card).
- Integración como proveedor de transcripción en un pipeline agente (Fusion-in-Thought) junto a Gipformer y un LoRA sobre Qwen3.5-4B.
- No se documentan capacidades de visión, audio generativo, tool calling directo ni modo de razonamiento extendido.

## Casos de uso

- Asistente de voz para peticiones cortas en vietnamita: el modelo transcribe comandos de hasta 30 segundos con decodificación voraz, adecuado para un runtime de baja latencia que después pasa el texto a un agente.
- Reconocimiento de nombres y términos en inglés dentro de frases vietnamitas: útil en asistentes que deben capturar marcas, contactos o servicios nombrados en inglés.
- Pipeline de ASR con doble transcripción: combinado con Gipformer, permite reducir el WER del 9,62 % al 3,86 % eligiendo o fusionando la transcripción de menor error.
- Resolución de ambigüedades mediante agente: cuando las dos transcripciones discrepan tras normalizar, el agente usa el historial de diálogo y los resultados de herramientas para decidir, un patrón aplicable a atención al cliente por voz.
- Evaluación comparativa de ASR en vietnamita: sirve como referencia de ajuste fino sobre Whisper large-v3-turbo con receta reproducible (3 épocas, 2.313 pasos, LR 1e-5, batch 16).
- Prototipado de interfaces de voz offline: el checkpoint puede cargarse desde un directorio local con `from_pretrained`, útil en entornos sin acceso a red.
- Investigación en code-switching vietnamita-inglés: el uso de enunciados sintéticos con términos en inglés y un 30 % de replay externo lo convierte en un punto de partida para experimentos de adaptación de dominio.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| WER (out-of-fold, equipo) | 9,62 % | Whisper en la comparación interna del equipo |
| WER de Gipformer (referencia) | 5,27 % | Modelo complementario en Fusion-in-Thought |
| WER combinando ambos | 3,86 % | Selección de la transcripción de menor error con transcripción de referencia |

No se han publicado resultados de benchmarks estándar (por ejemplo, conjuntos públicos de ASR en vietnamita) en la información disponible. El autor advierte de que los resultados pueden variar según el dominio del audio y la configuración del runtime.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 808,9 M de parámetros en FP32 (como usa el runtime en CUDA) el peso del modelo ronda los 3,2 GB, a lo que hay que sumar activaciones y el procesador de audio.
- GPU recomendadas: no disponible; el ejemplo de la model card requiere PyTorch con CUDA.
- Cabe en GPU de consumo: no disponible de forma explícita; por tamaño de parámetros es compatible con GPU de consumo con suficiente VRAM para FP32, pero el autor no lo confirma.
- Opciones de despliegue: `transformers` con `WhisperForConditionalGeneration` y `WhisperProcessor`; carga offline desde directorio local; el Hub lo marca como `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnternAI/whisper-large-v3-turbo-LifeMate | 808.878.080 | audio de hasta 30 s | WER 9,62 % (out-of-fold del equipo) | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible en la informacion | audio de hasta 30 s | no disponible | MIT | Hugging Face |
| UnternAI/gipformer-v3-vi-zac2026 | no disponible | no disponible | WER 5,27 % (out-of-fold del equipo) | no disponible | Hugging Face |

La comparación con otros modelos ASR en vietnamita fuera del ecosistema LifeMate no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo se documenta vietnamita como idioma; el soporte multilingüe heredado de Whisper large-v3-turbo no está validado en este checkpoint.
- El audio debe ser mono a 16 kHz y de hasta 30 segundos; el ejemplo de la model card lanza un error si no se cumple.
- Riesgo de alucinación en nombres, números y horas: el autor advierte de que incluso cuando Whisper y Gipformer coinciden, la transcripción puede contener errores en esos campos.
- El WER de 9,62 % es una medida interna out-of-fold del equipo, no un benchmark público; puede no generalizar a otros dominios de audio.
- Los conjuntos de datos de la competición están excluidos del repositorio; es necesario usar entradas propias o contar con acceso autorizado de los organizadores.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base `openai/whisper-large-v3-turbo`.
- El runtime de LifeMate evalúa entradas cortas en vietnamita y delega la interpretación en un agente separado; no está pensado como transcriptor de audio largo.
- No se documentan cuantizaciones oficiales ni formatos GGUF; el uso previsto es FP32 en CUDA con `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnternAI/whisper-large-v3-turbo-LifeMate
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Checkpoint Gipformer: https://huggingface.co/UnternAI/gipformer-v3-vi-zac2026
- LoRA Fusion-in-Thought: https://huggingface.co/UnternAI/Qwen3.5-4B-LifeMate-t3m-LoRA
