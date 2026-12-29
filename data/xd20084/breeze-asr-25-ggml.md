# xd20084/breeze-asr-25-ggml

## Resumen

Breeze-ASR-25 en formato GGML es una conversión cuantizada del modelo de reconocimiento automático del habla MediaTek-Research/Breeze-ASR-25, un fine-tuning de Whisper-large-v2 (1.550 millones de parámetros) publicado por MediaTek Research y orientado al mandarín de Taiwán y al code-switching mandarín-inglés. El repositorio xd20084/breeze-asr-25-ggml empaqueta ese modelo en el formato `ggml-*.bin` que consumen whisper.cpp, VoiceInk y otras herramientas compatibles con el ecosistema whisper, de modo que pueda ejecutarse en CPU, GPU domésticas y Apple Silicon sin depender de frameworks de Python.

El problema que resuelve es doble: por un lado, Whisper-large-v2 original rinde peor sobre variantes regionales del chino y sobre frases que mezclan mandarín e inglés dentro de la misma oración; por otro, la distribución oficial del modelo en PyTorch no es directamente utilizable en despliegues ligeros. Esta conversión ofrece ocho variantes de cuantización (desde fp16 de 2,9 GB hasta q4_k de 889 MB) más un encoder Core ML para la Neural Engine de Apple, con el objetivo de cubrir desde referencia de calidad hasta dispositivos con poca memoria.

Es relevante ahora porque el modelo base ha sido publicado bajo licencia Apache 2.0, lo que permite uso comercial, y porque el formato GGML habilita la transcripción local de audio en herramientas de dictado y subtitulado sin enviar datos a servicios en la nube. El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse una conversión reciente y poco validada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper-large-v2 encoder-decoder, 32 capas en encoder y 32 en decoder, n_audio_state=1280 |
| Parametros totales | 1.550 millones (modelo base Whisper-large-v2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper trabaja con ventanas de audio de 30 segundos por segmento) |
| Tipos de cuantizacion | fp16, q8_0 (8 bits), q6_k (6 bits K-quant), q5_k y q5_0 (5 bits), q4_k y q4_0 (4 bits), mas encoder Core ML |
| Idiomas soportados | Chino tradicional (zh-TW), ingles, code-switching mandarin-ingles (intra e inter-oracional) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML (`ggml-*.bin`) para whisper.cpp; Core ML (`.mlmodelc`) para el encoder |

## Arquitectura y entrenamiento

El modelo subyacente es un fine-tuning de openai/whisper-large-v2, un transformer encoder-decoder con 32 capas en cada torre y dimensión de estado de audio de 1280. MediaTek Research lo ajustó específicamente para mandarín de Taiwán y para mezcla de mandarín e inglés, preservando la capacidad de transcripción en inglés del modelo original. El paper asociado es "Breeze ASR 25 / Twister" (arXiv 2506.11130), donde se describe el proceso de entrenamiento; los detalles concretos de volumen de tokens, composición del dataset y uso de RLHF o DPO no constan en la información disponible en la model card.

La innovación práctica de este repositorio no está en el entrenamiento sino en la conversión: los pesos se transformaron desde el checkpoint `breeze-asr-25.pt` mediante `whisper.cpp/models/convert-pt-to-ggml.py` y se cuantizaron con `whisper-quantize`. Adicionalmente se ofrece un encoder en Core ML que, emparejado con cualquiera de los `.bin`, permite ejecutar la pasada del encoder en la Apple Neural Engine con una aceleración declarada de 3 a 5 veces frente a CPU. Todas las variantes pasaron una prueba de cordura con una muestra de JFK cuya transcripción coincide con la línea base de Whisper-large-v2.

## Capacidades

- Reconocimiento automático del habla en chino tradicional (variante de Taiwán) e inglés.
- Manejo de code-switching intra-oracional e inter-oracional entre mandarín e inglés.
- Alineación de timestamps precisa, orientada a generación de subtítulos.
- Transcripción offline mediante whisper.cpp, VoiceInk y herramientas que consuman `ggml-*.bin`.
- Aceleración opcional del encoder en Apple Silicon vía Core ML y Neural Engine.
- Selección de idioma automática (`-l auto`) en whisper.cpp.
- No dispone de tool calling, modo de razonamiento, visión, audio generativo ni capacidades de agente: es un modelo puramente ASR.

## Casos de uso

- Subtitulado de vídeo en chino de Taiwán: la alineación de timestamps permite generar ficheros SRT con marcas temporales fiables para contenido en mandarín taiwanés, un caso donde Whisper-large-v2 estándar comete más errores.
- Dictado local en macOS con VoiceInk: se importa el `.bin` en la pestaña de modelos locales y, opcionalmente, se acompaña del encoder Core ML para acelerar la transcripción en la Neural Engine; los datos de voz no salen del equipo.
- Transcripción de reuniones bilingües mandarín-inglés: el modelo está ajustado para frases que alternan idiomas, por lo que reduce los errores típicos de Whisper al cambiar de idioma a mitad de oración.
- Servicio de transcripción en servidor con CPU: la variante q4_k (889 MB) permite desplegar ASR en máquinas sin GPU con una huella de memoria reducida, útil para procesar colas de audio en lote.
- Investigación sobre ASR multilingüe: el par de variantes fp16 y q8_0 permite medir la degradación de WER introducida por la cuantización frente a la referencia sin cuantizar.
- Integración en pipelines de procesamiento de audio con whisper.cpp: la CLI `whisper-cli` acepta rutas de fichero y salida estructurada, lo que facilita encadenarlo con scripts de post-procesado o almacenamiento de transcripciones.
- Transcripción en dispositivos con poca memoria: la variante q4_k o q4_0 es la opción para entornos edge con RAM limitada, según la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona que el modelo base supera a Whisper-large-v2 "por un margen sustancial" en entrada mixta con sabor taiwanés, y que todas las variantes GGML pasan la prueba de cordura de JFK, sin cifras de WER, MMLU ni similares.

## Requisitos de hardware

- VRAM/RAM según variante: fp16 ≈ 2,9 GB; q8_0 ≈ 1,7 GB; q6_k ≈ 1,3 GB; q5_k y q5_0 ≈ 1,1 GB; q4_k y q4_0 ≈ 889 MB. El encoder Core ML ocupa 1,2 GB adicionales.
- GPU recomendadas: no hay recomendaciones específicas en la información disponible; el modelo cabe en cualquier GPU con al menos 3 GB de VRAM para fp16 y en torno a 1 GB para q4_k.
- Consumer GPU: sí, cabe en tarjetas como RTX 4090, RTX 3090, RTX 3060 e incluso GPUs de gama baja por el tamaño reducido de las cuantizaciones.
- Apple Silicon: soporte de Metal en whisper.cpp y aceleración del encoder con Core ML sobre la Neural Engine, declarada de 3 a 5 veces más rápida que CPU.
- Opciones de despliegue: whisper.cpp (CLI `whisper-cli`), VoiceInk en macOS; para faster-whisper y CTranslate2 existe el repositorio complementario shdennlin/breeze-asr-25-ct2.
- Latencia y throughput: no disponibles; la única referencia cuantitativa es la aceleración del encoder en ANE (3-5x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xd20084/breeze-asr-25-ggml (este) | 1.550 M | no disponible (ventanas de 30 s) | zh-TW, en, code-switching | Apache 2.0 | GGML para whisper.cpp, Core ML |
| openai/whisper-large-v2 | 1.550 M | no disponible (ventanas de 30 s) | multilingüe amplio | MIT | PyTorch, GGML comunitario |
| MediaTek-Research/Breeze-ASR-25 | 1.550 M | no disponible (ventanas de 30 s) | zh-TW, en, code-switching | Apache 2.0 | PyTorch |
| shdennlin/breeze-asr-25-ct2 | 1.550 M | no disponible (ventanas de 30 s) | zh-TW, en, code-switching | Apache 2.0 | CTranslate2 / faster-whisper |

Frente a Whisper-large-v2, este modelo añade el ajuste específico para mandarín de Taiwán y code-switching con licencia Apache 2.0 en lugar de MIT, pero no dispone de benchmarks públicos comparativos en la información proporcionada. Frente al checkpoint original de MediaTek, la diferencia es el formato: GGML cuantizado para inferencia local ligera, mientras el original es PyTorch. Frente a la variante CT2, cambia el ecosistema de inferencia (whisper.cpp frente a faster-whisper/CTranslate2).

## Limitaciones y advertencias

- Riesgo de alucinación típico de la familia Whisper en segmentos de silencio, ruido o audio de baja calidad.
- Sesgos conocidos de Whisper-large-v2 heredados en acentos, vocabulario técnico y dominios especializados; no hay evaluación independiente del fine-tuning en la información disponible.
- Cobertura idiomática limitada a chino tradicional (Taiwán), inglés y mezcla de ambos; no está orientado a otros dialectos chinos ni a otros idiomas.
- La longitud de contexto efectiva de Whisper se limita a segmentos de 30 segundos, por lo que audios largos requieren segmentación.
- Licencia Apache 2.0 permitida para uso comercial, pero conviene verificar los términos del repositorio original MediaTek-Research/Breeze-ASR-25.
- El repositorio tiene 0 descargas y 0 likes: la conversión está recién publicada y carece de validación comunitaria amplia.
- No se han publicado métricas de WER por variante de cuantización; la afirmación de "pérdida casi nula en q8_0" es del autor y no está respaldada por datos en la información disponible.
- Los nombres de cuantización siguen la convención de whisper.cpp (`q4_k`, `q5_k`), distinta de la de llama.cpp (`Q4_K_M`, `Q5_K_M`); mezclarlas causa errores.
- El ejemplo de descarga de la model card apunta a `shdennlin/breeze-asr-25-ggml`, no a `xd20084/breeze-asr-25-ggml`, lo que puede confundir a la hora de descargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xd20084/breeze-asr-25-ggml
- Modelo base: https://huggingface.co/MediaTek-Research/Breeze-ASR-25
- Paper: https://arxiv.org/pdf/2506.11130
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- OpenAI Whisper: https://github.com/openai/whisper
- VoiceInk: https://tryvoiceink.com
- Repositorio complementario CT2: https://huggingface.co/shdennlin/breeze-asr-25-ct2
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- MediaTek Research: https://github.com/mtkresearch
