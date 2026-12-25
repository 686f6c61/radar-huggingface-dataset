# zeroweight-ai/ZeroTTS

## Resumen
ZeroTTS es un modelo de síntesis de voz (text-to-speech) zero-shot optimizado para vietnamita y distribuido en formato ONNX por zeroweight-ai. Resuelve el problema de generar voz natural en vietnamita con clonación de voz a partir de pocos segundos de audio de referencia, sin necesidad de fine-tuning ni de entrenamiento por hablante. El modelo está diseñado para inferencia en CPU sin GPU, con capacidad de streaming en tiempo real y un tamaño de repositorio de 1,7 GB.

La propuesta se centra en tres ejes: precisión (el autor declara un WER del 0,16 % en vietnamita monolingüe), naturalidad (2,91 de UTMOSv2 según la model card) y velocidad (RTF de 0,5× en CPU, con primer fragmento de audio en unos 70 ms). La clonación de voz funciona con una representación latente pequeña que se obtiene a partir de entre 3 y 30 segundos de audio de referencia.

La arquitectura concreta, el número de parámetros y los datos de entrenamiento no se detallan en la información disponible; la model card se limita a describir el formato ONNX, el pipeline text-to-speech y el soporte del idioma vietnamita, además de una referencia a un artículo con identificador arXiv:2602.10934.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de text-to-speech zero-shot; detalles de arquitectura no publicados en la información disponible) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos distribuidos en ONNX; no se detallan variantes de cuantización) |
| Idiomas soportados | Vietnamita (vi); con capacidad de code-switching vietnamita/inglés y prompt de voz cross-lingual según la model card |
| Licencia | MIT |
| Formato de pesos | ONNX (librería `onnx`, runtime ONNX Runtime) |

## Arquitectura y entrenamiento
La información disponible no especifica la arquitectura interna del modelo (tipo de red, componentes de codificación de texto o de audio, vocoder, etc.). Se trata de un sistema de TTS zero-shot: la model card indica que la voz se representa como un array latente pequeño que se inyecta en el modelo para que hable con esa voz, obtenido de entre 3 y 30 segundos de audio de referencia, sin fine-tuning ni entrenamiento por hablante.

Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. La model card destaca dos innovaciones prácticas: el streaming con baja latencia (primer fragmento en aproximadamente 70 ms) y la capacidad de leer expresiones como fechas (`31/12/2025`) y siglas (`ZeroTTS`) sin un normalizador de texto externo. El artículo asociado tiene el identificador arXiv:2602.10934, aunque su contenido no está incluido en la información proporcionada.

## Capacidades
- Síntesis de voz (text-to-speech) en vietnamita con marcado de tonos.
- Clonación de voz zero-shot a partir de audio de referencia de 3 a 30 segundos, sin fine-tuning.
- Inferencia en streaming con salida de audio por fragmentos y baja latencia inicial.
- Ejecución en CPU con ONNX Runtime, sin requerir GPU (RTF declarado de 0,5×, es decir, aproximadamente 2× más rápido que tiempo real).
- Soporte de code-switching vietnamita/inglés en la síntesis.
- Soporte de prompt de voz cross-lingual (referencia en vietnamita, salida en inglés, según los ejemplos de la model card).
- Manejo de acrónimos, fechas y números sin normalizador de texto.
- Muestreo de audio a 48 kHz en el ejemplo de streaming (chunks en `float32`).
- Interfaz de uso mediante el paquete `zerotts` (`ZeroTTS.from_pretrained`, `synthesize`, `synthesize_stream`, `save_audio`).
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá del prompt de voz.

## Casos de uso
- Atención al cliente en vietnamita: el modelo puede generar respuestas habladas naturales con voz clonada de un locutor de referencia, usando entre 3 y 30 segundos de audio para fijar la identidad vocal y streaming para reducir la latencia percibida en conversaciones.
- Audiolibros y narración de contenido largo: la model card incluye una muestra de narración de formato largo; el modelo es adecuado porque sintetiza en CPU y mantiene una voz consistente a partir de un único latent de voz.
- Noticias y boletines con términos en inglés: el soporte de code-switching vietnamita/inglés permite leer titulares y nombres propios en inglés dentro de un texto vietnamita sin cambiar de modelo.
- Asistentes de voz embebidos en dispositivos sin GPU: al ejecutarse con ONNX Runtime en CPU y a RTF 0,5×, encaja en portátiles, mini-PC o dispositivos de borde que no disponen de acelerador gráfico.
- Generación de avisos y locuciones dinámicas: la lectura de fechas (`31/12/2025`) y números sin normalizador externo simplifica la síntesis de mensajes con datos variables (recordatorios, confirmaciones, avisos de envío).
- Doblaje y localización de contenido: con el prompt de voz cross-lingual documentado (referencia en vietnamita, salida en inglés), puede emplearse para preservar la identidad vocal de un hablante entre idiomas en piezas de vídeo o formación.
- Prototipado de interfaces conversacionales: la API de streaming con chunks de audio facilita integrar la síntesis en aplicaciones de voz en tiempo real (por ejemplo, con `sounddevice` como en el ejemplo de la model card).

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), medidos sobre el dataset ZeroBench-TTS (split `test`):

| Tarea / configuración | Métrica | Valor |
|---|---|---|
| Zero-Shot Text-to-Speech (general) | WER (%) — raw text | 1,03 |
| Zero-Shot Text-to-Speech (general) | UTMOSv2 naturalness MOS | 2,91 |
| Zero-Shot Text-to-Speech (general) | Speaker similarity (WavLM-SV cosine) | 0,936 |
| Zero-Shot Text-to-Speech (general) | Excess silence (s) | 0,029 |
| Monolingual vietnamese | WER (%) — raw text | 0,16 |
| Vietnamese/English code-switching | WER (%) — raw text | 0,97 |
| Cross-lingual voice prompt | WER (%) — raw text | 1,42 |
| Acronyms, dates, numbers (challenging) | WER (%) — raw text | 1,75 |

No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos concretos; la model card afirma que el modelo tiene «4× fewer word errors than the next best model» y «2.91 UTMOS above every other open Vietnamese system», pero sin identificar los sistemas de referencia ni sus cifras.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el modelo está orientado a ejecución en CPU mediante ONNX Runtime y la model card indica explícitamente que no requiere GPU.
- GPU recomendadas: no disponibles; no se documenta un perfil de GPU concreto.
- Compatibilidad con GPU de consumo: no disponible; el caso de uso declarado es CPU (portátil convencional).
- Tamaño en disco: 1,7 GB de repositorio.
- Opciones de despliegue: paquete `zerotts` sobre ONNX Runtime (`ZeroTTS.from_pretrained("zeroweight-ai/ZeroTTS")`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de TTS ONNX).
- Latencia: primer fragmento de audio en aproximadamente 70 ms según la model card.
- Throughput: RTF de 0,5× en CPU (aproximadamente 2× más rápido que tiempo real).
- Frecuencia de muestreo de salida en el ejemplo de streaming: 48 kHz, mono, `float32`.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la información proporcionada. La model card menciona de forma genérica «the next best model» y «every other open Vietnamese system», pero no identifica qué sistemas son ni incluye sus métricas, por lo que no es posible construir una comparativa con cifras verificables.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZeroTTS | No disponible | No disponible | WER 0,16 % (vi monolingüe); UTMOSv2 2,91; similitud de hablante 0,936 | MIT | Hugging Face (`zeroweight-ai/ZeroTTS`) |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Los benchmarks declarados están marcados como no verificados (`verified: false`) y proceden del propio autor sobre su dataset ZeroBench-TTS; la comparación con «el siguiente mejor modelo» no incluye cifras ni nombres de los sistemas comparados.
- El soporte de idiomas documentado se limita al vietnamita; el inglés aparece únicamente en contextos de code-switching y de prompt de voz cross-lingual, no como idioma principal.
- La clonación de voz plantea riesgos de uso indebido (suplantación de identidad, deepfakes de audio); la licencia MIT no impone restricciones de uso ético, por lo que cualquier salvaguarda debe implementarse en el producto.
- La ventana de audio de referencia está acotada a 3-30 segundos según la model card; fuera de ese rango el comportamiento no está documentado.
- No se detallan sesgos conocidos, tasas de alucinación ni comportamiento ante entradas fuera de dominio (texto no vietnamita, caracteres especiales, etc.).
- No hay información sobre cuantizaciones alternativas ni sobre el impacto de cuantizar los pesos ONNX en calidad o latencia.
- Para producción en tiempo real conviene validar el RTF de 0,5× en el hardware objetivo: es una cifra declarada por el autor y depende de la CPU concreta.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zeroweight-ai/ZeroTTS
- Código, ejemplos y demo en navegador: https://github.com/zeroweight-ai/ZeroTTS
- Dataset de benchmarks ZeroBench-TTS: https://huggingface.co/datasets/zeroweight-ai/ZeroBench-TTS
- Blogpost: https://zeroweight.ai/blog/zero-tts
- Artículo (identificador): arXiv:2602.10934
- Muestras de audio: https://huggingface.co/zeroweight-ai/ZeroTTS/resolve/main/samples/conversation.mp3, https://huggingface.co/zeroweight-ai/ZeroTTS/resolve/main/samples/storytelling.mp3, https://huggingface.co/zeroweight-ai/ZeroTTS/resolve/main/samples/news-code-switch.mp3, https://huggingface.co/zeroweight-ai/ZeroTTS/resolve/main/samples/cross-lingual-reference-vi.mp3, https://huggingface.co/zeroweight-ai/ZeroTTS/resolve/main/samples/cross-lingual-english.mp3
