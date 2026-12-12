# qqjz/TextPro-SLM-7B-Global

## Resumen

TextPro-SLM-7B-Global es un modelo de lenguaje de habla (speech LLM) desarrollado por el autor qqjz que combina un encoder de audio WhisperPro (derivado de Whisper large-v3) con un backbone de texto Qwen2.5-7B-Instruct afinado por completo. Su propuesta central es reducir la brecha modalidad-habla/texto desde el lado de la entrada: en lugar de alimentar al LLM con una secuencia densa de tokens acústicos, el modelo fusiona los tokens de transcripcion con un unico embedding global de prosodia, acercando asi la entrada hablada al formato nativo de un LLM de texto.

El modelo resuelve el problema de preservar las capacidades semanticas del LLM base mientras se aprende comprension paralinguistica (prosodia, tono, emocion implicita). La arquitectura es un transformer de 7B parametros con contexto de 32.768 tokens, un proyector de prosodia de 1280 a 3584 dimensiones y una etapa de fusion que antepone un embedding global de prosodia a los tokens de transcripcion. La ventana de audio original esta limitada a 30 segundos por clip.

Es relevante ahora porque propone una factorizacion de entrada poco habitual en speech LLMs, publicada en NeurIPS 2026, y porque libera el checkpoint original de la etapa 2 (step 1272) con licencia Apache-2.0, lo que facilita su evaluacion y reproduccion. No obstante, el repositorio contiene unicamente artefactos de checkpoint y documentacion; el codigo de inferencia se distribuye por separado en el proyecto de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-7B-Instruct) con encoder de audio WhisperPro y proyector de prosodia |
| Parametros totales | 7B (backbone de texto) + proyector de prosodia (1280 → 3584 → 3584) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (LLM); audio de entrada de hasta 30 segundos por clip |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (llm/ y projector.safetensors), configuracion en JSON |

## Arquitectura y entrenamiento

El modelo sigue un diseno de speech LLM con factorizacion en la entrada. El encoder WhisperPro (derivado de Whisper large-v3) procesa audio mono a 16 kHz y produce representaciones acusticas. Un proyector compacto de prosodia (1280 → 3584 → 3584, activacion GELU, precision BF16) transforma esas representaciones en un unico embedding global de prosodia. Ese embedding se antepone a los tokens de transcripcion antes de introducirlos en el backbone Qwen2.5-7B-Instruct, que ha sido afinado por completo. La idea es que los tokens de transcripcion aporten el contenido linguistico y el embedding global aporte la informacion acustica complementaria.

El paper asociado estudia como reducir el desajuste habla-texto desde la entrada para preservar capacidades semanticas mientras se aprende comprension paralinguistica, usando aproximadamente 1.000 horas de audio de entrenamiento del LLM para los modelos del paper. El checkpoint liberado corresponde a la etapa 2 (global-prepending) en el step 1272. No se documentan en la model card detalles sobre RLHF, DPO ni la composicion exacta del dataset. El tokenizer conserva el marcador de prosodia `<|repo_name|>` (ID 151663) empleado durante el entrenamiento.

## Capacidades

- Comprension de audio y generacion de texto: recibe audio (hasta 30 segundos por clip) y devuelve una respuesta textual.
- Comprension paralinguistica: el embedding global de prosodia aporta informacion acustica complementaria al contenido transcrito.
- Razonamiento y generacion de texto heredados del backbone Qwen2.5-7B-Instruct afinado.
- Capacidades multilingues limitadas al ingles segun la model card.
- No sintetiza voz: la salida es exclusivamente texto.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Modo thinking o vision: no disponible.

## Casos de uso

- Analisis de llamadas de atencion al cliente: el modelo puede procesar clips de audio de hasta 30 segundos y generar resumenes o clasificaciones que incorporen tanto el contenido linguistico como el tono del cliente, gracias al embedding de prosodia.
- Moderacion de contenido en audio: deteccion de tono agresivo o emocionalmente alterado en fragmentos cortos de audio, combinando transcripcion y senal prosodica en una sola pasada.
- Transcripcion enriquecida con contexto paralinguistico: generacion de transcripciones anotadas donde se infiere el estado emocional o el enfasis del hablante a partir del embedding global.
- Investigacion en speech LLMs: evaluacion de la factorizacion de entrada propuesta en el paper, comparando el rendimiento semantico frente a arquitecturas con tokens acusticos densos.
- Asistentes de voz para dominios acotados: integracion en pipelines donde el audio se segmenta en clips de hasta 30 segundos y el modelo devuelve respuestas textuales contextualizadas.
- Analisis de entrevistas o reuniones cortas: procesamiento por segmentos de 30 segundos para extraer informacion semantica y prosodica de cada intervencion.
- Prototipado de sistemas de comprension emocional: uso del checkpoint original para reproducir los experimentos del paper con el encoder WhisperPro emparejado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que documenta el artefacto liberado y no introduce nuevas mediciones de benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 15,3 GB en safetensors (backbone de 7B en BF16 mas proyector). En BF16 se requiere aproximadamente 15-16 GB de VRAM solo para pesos, mas overhead de activaciones y del encoder de audio.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en BF16 con margen. Para consumer, RTX 4090 (24 GB) puede alojar los pesos en BF16, aunque con holgura limitada.
- Cabe en consumer GPU: si, en GPUs de 24 GB o mas en BF16; en GPUs de 16 GB requeriria cuantizacion, que no esta documentada oficialmente.
- Opciones de despliegue: el codigo de inferencia no esta incluido en el checkpoint y se distribuye por separado en el proyecto de GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TextPro-SLM-7B-Global | 7B + proyector | 32.768 tokens; audio ≤30 s | Audio + texto | Apache-2.0 | Hugging Face (checkpoint) |
| Qwen2.5-7B-Instruct (base) | 7B | 32.768 tokens | Solo texto | Apache-2.0 | Hugging Face |
| Whisper large-v3 (encoder base) | no disponible | audio ≤30 s | Solo audio | MIT (OpenAI) | Hugging Face |

La comparacion con otros speech LLMs de la misma categoria (por ejemplo, modelos que concatenan tokens acusticos densos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Las respuestas pueden contener errores de transcripcion o alucinaciones.
- El rendimiento varia segun idioma, condiciones de grabacion, caracteristicas del hablante y dominio; solo se declara soporte de ingles.
- El pooling global comprime la prosodia variable en el tiempo, lo que puede perder informacion dinamica.
- El modelo devuelve texto; no sintetiza voz.
- La interfaz original admite clips de audio de 30 segundos como maximo; la extension de audio largo requiere el release 30Plus.
- El repositorio contiene solo artefactos de checkpoint y documentacion; la inferencia consciente de prosodia requiere la implementacion del proyecto de GitHub, no basta con cargar el backbone de texto.
- Licencia Apache-2.0, que permite uso comercial, pero se debe consultar LICENSE y NOTICE por las atribuciones derivadas de Qwen2.5-7B-Instruct y Whisper large-v3.
- No se documentan cuantizaciones oficiales ni benchmarks, lo que dificulta estimar el rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/qqjz/TextPro-SLM-7B-Global
- Paper: https://huggingface.co/papers/2605.05927
- OpenReview: https://openreview.net/forum?id=Jsjmo8eX29
- GitHub del proyecto: https://github.com/dreamtheater123/TextPro-SLM
- Checkpoint emparejado WhisperPro: https://huggingface.co/qqjz/WhisperPro
- WhisperPro-30Plus: https://huggingface.co/qqjz/WhisperPro-30Plus
- TextPro-SLM-7B-30Plus: https://huggingface.co/qqjz/TextPro-SLM-7B-30Plus
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
