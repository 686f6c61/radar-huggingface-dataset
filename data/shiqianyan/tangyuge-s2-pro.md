# shiqianyan/TangYuGe-S2-Pro

## Resumen

TangYuGe-S2-Pro es un modelo de síntesis de voz (text-to-speech) en chino mandarín especializado en la clonación de una única voz de personaje: Tang Yuge (唐语歌), de la novela visual *Sparkling Memories* (夏日花火). Lo desarrolla el usuario shiqianyan como un ajuste fino (fine-tune) del modelo base `fishaudio/s2-pro` de FishAudio, mediante LoRA de rango 32 sobre 275 pasos y posterior fusión de pesos con un factor de escala de 0,8. El repositorio constituye la "versión maestra" a precisión completa, pensada como punto de partida para seguir ajustando o cuantizando.

El modelo se distribuye autocontenido: incluye los pesos fusionados (`model.pth`, 16,06 GiB), el códec DAC (`codec.pth`, 1,74 GiB), el tokenizador, la configuración, cinco clips de referencia para clonación, un script mínimo de inferencia y el pipeline completo de entrenamiento. Su relevancia es acotada: no es un modelo generalista, sino una herramienta de nicho para creadores de contenido derivado (fan art, mods de juegos, bots de personaje) que necesiten generar diálogos en chino con una voz concreta y consistente.

La arquitectura subyacente es la de FishAudio S2 Pro, un modelo de texto a voz con códec neuronal; el repositorio no detalla la topología interna más allá de indicar que las capas lineales se almacenan en fp32 y las de embedding y normalización en bf16. La licencia es la Fish Audio Research License, restringida a investigación y uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FishAudio S2 Pro (text-to-speech con códec DAC); topología interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 nativo (repo hermano, `model.pth` 4,73 GiB) e INT4 nativo con QAT (repo hermano, `model.pth` 2,96 GiB); el repo principal es precisión completa (fp32 en lineales, bf16 en embeddings y normalización) |
| Idiomas soportados | Chino mandarín únicamente |
| Licencia | Fish Audio Research License (investigación y uso no comercial) |
| Formato de pesos | `.pth` (PyTorch); códec DAC en `codec.pth`; tokenizador en JSON |
| Tamano del repositorio | 17,83 GiB (`model.pth` 16,06 GiB + `codec.pth` 1,74 GiB + resto) |
| Frecuencia de salida | 44,1 kHz, mono, WAV |
| Modelo base | `fishaudio/s2-pro` |
| Libreria | fish-speech |

## Arquitectura y entrenamiento

El modelo parte de FishAudio S2 Pro, un sistema de clonación de voz por few-shot que combina un modelo de lenguaje sobre tokens de audio con un códec neuronal DAC para la síntesis de la forma de onda. El ajuste fino se realizó con LoRA de rango 32 durante 275 pasos (AdamW, tasa de aprendizaje 1e-4, batch size 8, longitud de secuencia 4096, schedule sampling desactivado), con parada temprana a los 400 pasos tras observar el mínimo de pérdida de validación en el paso 100. La búsqueda fina cubrió el rango 100-400 pasos, con una zona óptima entre 225 y 275. Los pesos LoRA se fusionaron con un factor de escala de 0,8, opción elegida frente al LoRA completo, al promedio de pesos (soup) y a la escala 1,2 por ofrecer mayor estabilidad de timbre y menos silencios internos.

Los datos de entrenamiento proceden de 702 clips de voz del personaje extraídos del juego (aproximadamente 48,8 minutos), depurados hasta 694 clips (45,2 minutos) tras eliminar duplicados y fragmentos sin contenido, con los silencios internos superiores a 0,6 segundos recortados a 0,35. Se añadieron 87 clips con etiqueta de risa (verificados automáticamente, no escuchados uno a uno) y 170 muestras de AISHELL-3 (25 hablantes, unos 12 minutos, el 19,4 % de la duración total) para preservar la inteligibilidad general. El conjunto final se dividió en 904 muestras de entrenamiento y 47 de validación. La fusión se realizó elevando las capas lineales a fp32, lo que duplica el tamaño del archivo respecto a una versión bf16, aunque la inferencia carga en bf16.

## Capacidades

- Síntesis de voz en chino mandarín a 44,1 kHz en formato WAV mono.
- Clonación de voz por few-shot: el timbre se controla mediante clips de referencia de 10-30 segundos; el contenido lo determina el texto de entrada.
- Reproducción del timbre del personaje Tang Yuge con alta consistencia (similitud de voz de 0,7932 según ECAPA-TDNN).
- Etiquetas de expresión: escribir `[laughing]` en el texto activa risas suspiradas o ligeras (no debe combinarse con onomatopeyas como 噗, 噗嗤 o 哈哈哈).
- Control de la generación mediante parámetros de muestreo: `top_p=0.8`, `top_k=5`, `temperature=0.7`, `max_new_tokens=1200`.
- Compresión automática de silencios internos superiores a 0,8 segundos hasta 0,3 segundos (desactivable con `--no-trim`).
- No soporta otros idiomas, visión, audio de entrada más allá de la referencia, tool calling ni razonamiento multi-paso.

## Casos de uso

- Doblaje de fan art y vídeos derivados: generar líneas de diálogo del personaje con el timbre original a partir de guiones de texto, usando el clip de referencia combinado de 25 segundos para mantener la coherencia entre escenas.
- Mods de juegos y novelas visuales: sustituir o ampliar el banco de voces de un personaje en proyectos amateur, ya que el modelo produce WAV a 44,1 kHz directamente integrable en motores como Ren'Py o Unity.
- Bots de personaje conversacionales: encadenar un LLM que genere el texto y este modelo para la locución, con latencia aceptable en GPU de gama alta y consistencia de timbre entre turnos.
- Producción de audiolibros o ficción sonora amateur: narrar textos largos en chino con una única voz de personaje, aprovechando la compresión de silencios para un ritmo natural.
- Investigación en clonación de voz: servir de base para estudiar el efecto de la escala de LoRA, la cuantización FP8/INT4 o el ajuste con datos de un solo hablante, dado que el repositorio incluye el pipeline completo de entrenamiento y evaluación.
- Generación de muestras para evaluación subjetiva: los 38 archivos de muestra incluidos (19 frases × 2 semillas) permiten comparar variantes cuantizadas frente a la versión completa antes de desplegar.
- Creación de contenido para comunidades de fans: producir frases cortas para memes, avatares virtuales o vídeos de TikTok, siempre con etiquetado de contenido sintético.

## Benchmarks y rendimiento

La model card incluye una evaluación propia sobre 19 frases fijas × 2 semillas (38 muestras), con similitud de voz medida por ECAPA-TDNN de SpeechBrain, tasa de error de caracteres (CER) con Paraformer-large-zh, calidad con pDNSMOS y tasa de descontrol (cola de silencio superior a 3 segundos).

| Version | Similitud de voz | Calidad (pDNSMOS) | CER | Descontrol | Silencios internos >= 1 s |
|---|---|---|---|---|---|
| Este repositorio (escala 0,8, precisión completa) | 0,7932 | 3,7190 | 0,0403 | 0/38 | 4 |
| Búsqueda fina, 275 pasos | 0,7889 | 3,6704 | 0,0591 | no disponible en el extracto | no disponible en el extracto |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo de síntesis de voz. La comparación con el modelo base `fishaudio/s2-pro` no está incluida en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,1 GB solo para los pesos en bf16; alrededor de 15,4 GB en total incluyendo el códec y las activaciones (dato medido por el autor).
- GPU recomendadas: el autor validó en una RTX PRO 6000 Blackwell de 96 GB (Google Colab G4). Por el consumo medido, una RTX 4090 (24 GB) o una A100 (40/80 GB) deberían ser suficientes para inferencia; no se han publicado mediciones en estas tarjetas.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 16 GB o más de VRAM; las variantes cuantizadas FP8 (4,73 GiB de pesos) e INT4 (2,96 GiB) reducen el requisito y son las recomendadas para uso diario.
- Opciones de despliegue: Fish Speech (repositorio oficial) con el script `scripts/inference.py` incluido; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que en principio no soportan este formato de pesos.
- Latencia y throughput: no disponibles. El entorno de referencia es Python 3.12, PyTorch 2.8.0 con CUDA 12.8 y Transformers 4.57.3.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Contexto / referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TangYuGe-S2-Pro | TTS con clonación, ajuste de personaje | Chino | Referencia de 10-30 s | Fish Audio Research License (no comercial) | Hugging Face, 74 descargas |
| fishaudio/s2-pro (base) | TTS con clonación few-shot | Multilingüe (no detallado) | Referencia few-shot | no disponible en la información | Hugging Face (FishAudio) |
| TangYuGe-S2-Pro-FP8 | Variante cuantizada del mismo modelo | Chino | Igual | Fish Audio Research License | Hugging Face (shiqianyan) |
| TangYuGe-S2-Pro-Int4 | Variante cuantizada del mismo modelo | Chino | Igual | Fish Audio Research License | Hugging Face (shiqianyan) |

No se dispone de datos de benchmarks comparativos con otros sistemas TTS (por ejemplo, XTTS, CosyVoice o F5-TTS) en la información proporcionada.

## Limitaciones y advertencias

- Solo admite chino mandarín; cualquier texto en otro idioma producirá resultados degradados o incorrectos.
- El timbre está fuertemente anclado al personaje Tang Yuge: para clonar otras voces hay que usar el modelo base o reducir la escala del LoRA a aproximadamente 0,5, con pérdida de la identidad original.
- Licencia Fish Audio Research License: prohíbe el uso comercial; cualquier despliegue en producto o servicio de pago requiere autorización expresa.
- Riesgo de uso indebido: la model card prohíbe explícitamente suplantar a personas reales, engañar o incurrir en usos ilegales, y recomienda etiquetar el contenido como generado por IA.
- Riesgo de alucinación acústica: pueden aparecer artefactos, silencios internos (4 casos de 38 con pausas de 1 segundo o más) o colas de audio anómalas, aunque la tasa de descontrol medida fue de 0/38.
- Los clips de risa se validaron automáticamente y no se revisaron uno a uno, por lo que la calidad de esa expresión puede ser irregular.
- El repositorio pesa 17,83 GiB y el archivo `model.pth` está en fp32 en las capas lineales, lo que encarece el almacenamiento y la descarga; para producción conviene usar las variantes FP8 o INT4.
- No se documentan sesgos demográficos ni de género más allá de la naturaleza del personaje; el conjunto de datos incluye un 19,4 % de AISHELL-3 con 25 hablantes, lo que puede introducir trazas de esas voces.
- La fecha de creación del repositorio (2026-11-28) y la de actualización (2026-12-12) figuran en los metadatos de Hugging Face tal cual; conviene verificarlas antes de citarlas.

## Enlaces

- Repositorio principal: https://huggingface.co/shiqianyan/TangYuGe-S2-Pro
- Variante FP8: https://huggingface.co/shiqianyan/TangYuGe-S2-Pro-FP8
- Variante INT4: https://huggingface.co/shiqianyan/TangYuGe-S2-Pro-Int4
- Modelo base: https://huggingface.co/fishaudio/s2-pro
- Repositorio Fish Speech: https://github.com/fishaudio/fish-speech
