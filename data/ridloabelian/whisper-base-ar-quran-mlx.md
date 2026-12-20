# ridloabelian/whisper-base-ar-quran-mlx

## Resumen
whisper-base-ar-quran-mlx es un port a MLX (Apple Silicon) del modelo tarteel-ai/whisper-base-ar-quran, una adaptación de Whisper Base (74 millones de parámetros) especializada en reconocimiento automático de voz para recitación del Corán en árabe. Lo publica ridloabelian (Amal Produktif / Yayasan Amal Produktif Indonesia) y su propósito es habilitar ASR offline de recitación coránica en Macs con chip Apple Silicon (M1/M2/M3/M4) mediante la librería mlx-whisper.

El modelo se distribuye en formato fp16 safetensors con un tamaño de 137,0 MB, lo que permite ejecución local en hardware de consumo sin GPU dedicada. Al estar construido sobre Whisper Base, hereda la arquitectura encoder-decoder transformer de OpenAI y el ajuste fino de Tarteel AI para dominio coránico. Es relevante para desarrolladores que necesitan transcripción de audio árabe de bajo coste en entornos de borde (edge), sin conexión a la nube y con privacidad total.

La ficha se basa únicamente en la información disponible en la model card y los metadatos del repositorio; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Base (encoder-decoder transformer) |
| Parametros totales | 74 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estándar de Whisper Base) |
| Tipos de cuantizacion | fp16 (safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | ar (árabe) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp16, 137,0 MB) |
| Libreria / runtime | mlx (mlx-whisper) |
| Modelo base | tarteel-ai/whisper-base-ar-quran |
| Pipeline | automatic-speech-recognition |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento
El modelo es un port directo del checkpoint tarteel-ai/whisper-base-ar-quran, que a su vez es un ajuste fino de Whisper Base de OpenAI (74M parámetros) sobre datos de recitación coránica en árabe. La arquitectura es la de Whisper: un encoder que procesa el espectrograma mel del audio y un decoder autoregresivo que genera tokens de texto, con atención estándar en ambas partes. La conversión a MLX mantiene paridad de parámetros (244/244) y ejecuta el forward pass completo en Metal en fp16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el ajuste fino upstream. La innovación técnica del repositorio es la conversión a MLX para inferencia nativa en Apple Silicon, verificada en un Apple M4 con formas de tensor embed_audio (1, 1500, 512) y logits (1, 4, 51865) en float16.

## Capacidades
- Reconocimiento automático de voz (ASR) en árabe, especializado en recitación del Corán.
- Transcripción offline en Apple Silicon mediante mlx-whisper.
- Ejecución en hardware de consumo (Macs M1/M2/M3/M4) sin GPU dedicada.
- Inferencia en fp16 con bajo uso de memoria (137 MB de pesos).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales (visión, audio más allá del ASR, etc.).
- No se documenta modo de pensamiento (thinking) ni etiquetas think.

## Casos de uso
- Transcripción de recitación coránica en aplicaciones móviles o de escritorio en Mac: el modelo convierte audio de recitación en texto árabe de forma local, sin enviar datos a la nube, gracias a su tamaño de 137 MB y ejecución en MLX.
- Herramientas de estudio del Corán: integración en apps que alinean la recitación del usuario con el texto coránico para seguimiento de versículos, aprovechando el ajuste fino específico en dominio coránico.
- Procesamiento por lotes en Mac: transcripción de grabaciones de recitación almacenadas localmente mediante mlx-whisper, con privacidad total y sin coste de API.
- Prototipado de ASR árabe en entornos de borde: base para experimentos de reconocimiento de voz en dispositivos Apple Silicon con requisitos mínimos de memoria.
- Accesibilidad: generación de subtítulos o transcripciones para contenido de recitación coránica en árabe para usuarios con discapacidad auditiva.
- Investigación en ASR de dominio específico: punto de partida para comparar el rendimiento de Whisper Base ajustado en árabe coránico frente a modelos generalistas, con despliegue reproducible en MLX.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/memoria: los pesos ocupan 137,0 MB en fp16; el uso total de memoria es bajo y adecuado para Apple Silicon de gama de entrada.
- GPU recomendadas: Apple M1, M2, M3 y M4 (verificado en M4 con Metal). No se documenta soporte en GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no aplica a GPU dedicadas convencionales por el runtime MLX.
- Opciones de despliegue: mlx-whisper (pip install mlx-whisper). No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Runtime |
|---|---|---|---|---|---|
| whisper-base-ar-quran-mlx | 74M | no disponible | ar | Apache-2.0 | mlx (Apple Silicon) |
| tarteel-ai/whisper-base-ar-quran | 74M | no disponible | ar | Apache-2.0 | PyTorch/transformers |
| Whisper Base (OpenAI) | 74M | no disponible | multilingüe | MIT | múltiples |

El modelo es funcionalmente equivalente al checkpoint upstream tarteel-ai/whisper-base-ar-quran, diferenciándose únicamente en el formato MLX y el runtime para Apple Silicon. Frente a Whisper Base generalista de OpenAI, está especializado en árabe coránico, aunque no se dispone de métricas comparativas publicadas.

## Limitaciones y advertencias
- Especialización en dominio: el ajuste fino está orientado a recitación coránica; el rendimiento en árabe conversacional general puede ser inferior al de modelos generalistas.
- Riesgo de alucinación: como todo modelo Whisper, puede generar texto plausible no presente en el audio, especialmente con ruido o audio de baja calidad.
- Idioma: solo se documenta árabe; no se garantiza soporte de otros idiomas.
- Licencia: Apache-2.0 permite uso comercial con atribución; se debe preservar la atribución al modelo upstream de Tarteel AI.
- Runtime restringido: requiere Apple Silicon y mlx-whisper; no es desplegable directamente en GPU NVIDIA/AMD ni en servidores Linux convencionales sin conversión adicional.
- Datos de entrenamiento no documentados: no se conoce la composición del dataset ni posibles sesgos derivados.
- Repositorio con muy baja adopción (5 descargas, 0 likes): no hay evidencia comunitaria de robustez en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ridloabelian/whisper-base-ar-quran-mlx
- Modelo base upstream: https://huggingface.co/tarteel-ai/whisper-base-ar-quran
- Perfil del autor: https://huggingface.co/ridloabelian
