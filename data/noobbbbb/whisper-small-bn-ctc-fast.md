# Noobbbbb/whisper-small-bn-ctc-fast

## Resumen

Whisper-Small Bangla CTC Fast es un modelo de reconocimiento automático del habla (ASR) especializado en bengalí (bangla), desarrollado por el usuario Noobbbbb. Se trata de una variante optimizada de `Noobbbbb/whisper-small-bn-ctc` que reutiliza el encoder de Whisper-small (congelado, 88,2M de parámetros) y sustituye el decodificador de Whisper por una cabeza CTC propia (14,2M de parámetros), eliminando por completo el decodificador autorregresivo.

La innovación principal es que el encoder procesa únicamente los frames que contienen audio real, en lugar de rellenar siempre la entrada a una ventana fija de 30 segundos como hace Whisper. Esto reduce drásticamente el coste computacional en clips cortos: según el autor, es 6,6 veces más rápido en CPU que el modelo base para un clip de 5 segundos (224 ms frente a 1.485 ms con 4 hilos). La cabeza CTC se reentrenó durante 2 épocas sobre entrada recortada para adaptarse a este régimen.

El modelo suma 102,4M de parámetros (200 MB en fp16) y está pensado para inferencia en CPU y GPU de consumo. Incluye opcionalmente un modelo de lenguaje de trigramas de palabras (Kneser-Ney interpolado, 63.791 palabras y 611.692 trigramas, 4,6 MB) para decodificación por beam search, que mejora notablemente la precisión (WER de 36,71% a 25,90% en FLEURS bn_in). La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Whisper-small (congelado) + cabeza CTC (layer norm, 2 capas transformer, ancho 768, 8 cabezas, FFN 3072, GELU, pre-norm, capa lineal); sin decodificador |
| Parametros totales | 102,4M (encoder 88,2M + cabeza CTC 14,2M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de hasta 30 s por ventana; entrada recortada a la duración real del audio (redondeada al segundo superior) |
| Tipos de cuantizacion | Pesos en fp16 cargados como fp32; no se documentan otras cuantizaciones |
| Idiomas soportados | Bengalí (bn) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (módulo personalizado, no es un modelo estándar de `transformers`); repositorio de 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un sistema híbrido encoder-CTC. El encoder es el de Whisper-small procedente de `Noobbbbb/whisper-small-bn-v2`, congelado durante el entrenamiento de la cabeza. La cabeza CTC consta de layer norm, dos capas transformer (ancho 768, 8 cabezas, FFN 3072, activación GELU, pre-norm) y una capa lineal final que produce 61 símbolos: blank CTC, espacio y 59 caracteres bengalíes. La entrada es audio mono a 16 kHz convertido a espectrograma log-mel de 80 bins.

La diferencia clave frente a Whisper estándar es que no se rellena la entrada a 30 segundos: se pasan solo los frames con audio (más padding hasta el siguiente segundo completo) y se usa únicamente la parte correspondiente de los embeddings posicionales. Como la cabeza original perdía 0,8 puntos de WER con este régimen en FLEURS, se reentrenó durante 2 épocas sobre entrada recortada. Los datos de entrenamiento provienen de `Noobbbbb/bengali-ai-asr-80k`; FLEURS no se usó para entrenamiento, selección de checkpoints ni ajuste del modelo de lenguaje. La decodificación puede ser greedy o beam search de anchura 32 con un modelo de trigramas de palabras (Kneser-Ney interpolado) almacenado como conteos en texto plano.

## Capacidades

- Reconocimiento automático del habla en bengalí (transcripción de audio a texto).
- Salida a nivel de carácter (59 caracteres bengalíes más espacio), sin puntuación ni mayúsculas.
- Decodificación greedy CTC de baja latencia o beam search con modelo de lenguaje de trigramas para mayor precisión.
- Inferencia en CPU y en GPU de consumo, con requisitos de memoria reducidos.
- Procesamiento eficiente de clips cortos gracias al recorte de entrada al audio real.
- No soporta tool calling, agentes, visión, audio generation ni razonamiento multi-paso; es un modelo puramente ASR.
- Capacidad multilingüe limitada exclusivamente al bengalí.

## Casos de uso

- Transcripción de notas de voz en aplicaciones móviles: el modelo cabe en CPU (unos 0,8 GB de RAM) y procesa clips cortos con latencia de milisegundos, lo que permite transcripción casi instantánea en el dispositivo sin conexión.
- Subtitulado de vídeos y pódcasts en bengalí: con beam search y el modelo de trigramas se obtiene un WER de 25,9% en FLEURS, adecuado para generar subtítulos que después se revisan manualmente.
- Asistentes de voz para atención al cliente en bengalí: la baja latencia (17x a 22x más rápido que tiempo real en CPU de portátil) permite integrar el reconocimiento en un pipeline de diálogo por turnos.
- Búsqueda por voz en aplicaciones locales: al ejecutarse en CPU sin GPU dedicada, se puede desplegar en servidores modestos o en el propio dispositivo para indexar y buscar contenido hablado.
- Documentación clínica o de campo con dictado: transcripción de grabaciones de entrevistas o informes en bengalí, con el modelo de lenguaje corrigiendo errores de ortografía y límites de palabra.
- Procesamiento por lotes de archivos de audio largos: dividiendo el audio en ventanas de hasta 30 segundos, el modelo permite transcribir grandes volúmenes en CPU con un coste computacional muy inferior al de Whisper-small completo.
- Sistemas de accesibilidad: conversión de voz a texto en tiempo real en dispositivos de gama baja para personas con discapacidad auditiva en entornos de habla bengalí.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en FLEURS bn_in, split de test, 920 clips:

| Modelo | Decodificacion | WER | CER |
|---|---|---:|---:|
| Este modelo | beam search + LM trigramas | 25,90% | 7,86% |
| Este modelo | greedy | 36,71% | 10,36% |
| `whisper-small-bn-ctc` (padding 30 s) | greedy | 37,77% | 10,56% |
| `whisper-small-bn-ctc` (padding 30 s) | beam search + LM trigramas | 26,07% | 8,13% |
| Whisper-small-bn-v2 completo | greedy, 444 tokens | 32,44% | 12,71% |

Resultados en la partición de validación de `bengali-ai-asr-80k` (primeros 500 clips):

| Modelo | Decodificacion | WER | CER |
|---|---|---:|---:|
| Este modelo | beam search + LM trigramas | 19,95% | 5,70% |
| Este modelo | greedy | 36,32% | 8,77% |
| `whisper-small-bn-ctc` | greedy | 35,24% | 8,62% |
| Whisper-small-bn-v2 completo | greedy, 444 tokens | 28,57% | 8,29% |

Diferencias pareadas en los mismos clips (FLEURS): este modelo con LM frente a Whisper completo, -6,54 WER y -4,85 CER; este modelo greedy frente a `whisper-small-bn-ctc` greedy, -1,05 WER y -0,20 CER. El autor advierte que el 12% de las frases de la partición de validación de `bengali-ai-asr-80k` (550 de 4.588) también aparecen en las transcripciones de entrenamiento, por lo que esos resultados están parcialmente contaminados.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,7 GB de memoria GPU en inferencia.
- RAM en CPU: aproximadamente 0,8 GB.
- GPU recomendadas: cualquier GPU de consumo con al menos 1 GB de VRAM; el autor reporta unas 230x más rápido que tiempo real en una GPU de portátil.
- Cabe en GPU de consumo: sí, en cualquier modelo con más de 1 GB de VRAM (por ejemplo, GTX 1650, RTX 3060, RTX 4090).
- Despliegue: módulo PyTorch personalizado; no es un modelo estándar de `transformers`, por lo que no se integra directamente con vLLM, TGI ni llama.cpp. La decodificación con LM usa `pyctcdecode`.
- Latencia: 224 ms para un clip de 5 segundos en CPU con 4 hilos (frente a 1.485 ms del modelo base), es decir, 6,6x más rápido. Entre 17x y 22x más rápido que tiempo real en CPU de portátil.
- Throughput: no disponible más allá de los ratios de velocidad indicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER FLEURS bn_in | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este modelo | 102,4M | Hasta 30 s, recortado al audio | 25,90% (con LM) | Apache-2.0 | Hugging Face |
| `whisper-small-bn-ctc` | ~102M + decodificador | 30 s fijos | 26,07% (con LM) | Apache-2.0 | Hugging Face |
| Whisper-small-bn-v2 completo | ~242M | 30 s fijos | 32,44% (greedy) | Apache-2.0 | Hugging Face |
| Whisper-small original (multilingüe) | ~242M | 30 s fijos | no disponible para bn_in | MIT | OpenAI / Hugging Face |

La ventaja de este modelo frente a `whisper-small-bn-ctc` es la velocidad en clips cortos con precisión equivalente o ligeramente superior; frente al Whisper completo, menor tamaño (58% menos parámetros) y mejor WER con el modelo de lenguaje.

## Limitaciones y advertencias

- Solo reconoce bengalí; no es multilingüe ni traduce.
- Salida sin puntuación ni mayúsculas: solo caracteres bengalíes, dígitos bengalíes y espacios.
- El WER greedy (36,71% en FLEURS) es notablemente peor que con el modelo de trigramas; para producción conviene usar beam search con LM.
- El modelo de lenguaje de trigramas está entrenado sobre un corpus limitado (63.791 palabras), por lo que puede introducir sesgos hacia vocabulario frecuente y fallar en dominios especializados.
- Riesgo de alucinación y errores de ortografía o límites de palabra en la decodificación greedy.
- Los resultados en la validación de `bengali-ai-asr-80k` están parcialmente contaminados (12% de frases presentes en entrenamiento).
- Los benchmarks son declarados por el autor y no están verificados.
- Es un módulo PyTorch personalizado, no un modelo estándar de `transformers`, lo que complica su integración en pipelines existentes.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones de los datos de entrenamiento subyacentes.
- No se documentan cuantizaciones más allá de fp16/fp32, lo que limita optimizaciones adicionales en hardware muy restringido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Noobbbbb/whisper-small-bn-ctc-fast
- Modelo base: https://huggingface.co/Noobbbbb/whisper-small-bn-ctc
- Encoder de origen: https://huggingface.co/Noobbbbb/whisper-small-bn-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/Noobbbbb/bengali-ai-asr-80k
- Dataset de evaluación FLEURS: https://huggingface.co/datasets/google/fleurs
- Paper de Whisper (arXiv 2212.04356): https://arxiv.org/abs/2212.04356
- Paper de pyctcdecode / decodificación CTC con LM (arXiv 2205.12454): https://arxiv.org/abs/2205.12454
- Paper de referencia sobre ASR (arXiv 2402.12654): https://arxiv.org/abs/2402.12654
