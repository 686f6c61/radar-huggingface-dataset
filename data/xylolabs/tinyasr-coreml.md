# Xylolabs/TinyASR-CoreML

## Resumen
TinyASR-CoreML es una conversión a Core ML del codificador (encoder) de TinyASR, un sistema de reconocimiento automático del habla (ASR) en streaming desarrollado originalmente por TelegramMessenger. Xylolabs publica los paquetes Core ML en precisión int8 de los encoders de coreano e inglés de TinyASR (commit `e536ec4`), diseñados para ejecutarse en la Apple Neural Engine. El runtime de TinyASR conserva la detección de voz, la búsqueda por haz (beam search) y la generación de texto; solo el encoder se delega a Core ML.

La relevancia de esta ficha radica en que ofrece una alternativa de bajo consumo energético para transcripción en tiempo real sobre hardware Apple Silicon (macOS 15 o superior), con una precisión prácticamente idéntica a la del runtime INT4 en CPU del modelo original. Según la model card, el consumo energético del encoder en Neural Engine pasa de 222–223 mJ/s (CPU, 4 hilos) a 60–57 mJ/s en coreano, y de 90–88 mJ/s a 42–42 mJ/s en inglés.

El modelo base, TelegramMessenger/TinyASR, es un sistema ASR basado en arquitectura Zipformer, con soporte para coreano e inglés y modo streaming. El repositorio de TinyASR-CoreML ocupa 0,8 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (encoder convertido a Core ML; runtime con VAD, beam search y decodificador) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (encoder en Core ML int8); el runtime CPU de referencia usa INT4 |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquetes int8); runtime y scripts de conversion incluidos en el repo |

## Arquitectura y entrenamiento
TinyASR-CoreML emplea la arquitectura Zipformer del modelo base TinyASR, un encoder de speech recognition en streaming. En esta conversión, únicamente el encoder se exporta a Core ML en int8 para ejecutarse en la Apple Neural Engine; el resto del pipeline (detección de actividad de voz con Silero VAD, beam search con haz 4 y generación de texto) se mantiene en el runtime nativo de TinyASR. La integración se realiza mediante un parche sobre el repositorio `dkaraush/tinyasr`, junto con scripts de conversión en el directorio `convert/`.

Los modelos originales de TinyASR se entrenaron principalmente con YODAS v3 (ESPnet, CC BY 3.0), un corpus de audio de YouTube con licencias Creative Commons. La detección de voz utiliza Silero VAD (MIT). No se dispone en la información proporcionada de detalles sobre número de tokens de entrenamiento, composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades
- Reconocimiento automático del habla en streaming para coreano e inglés.
- Decodificación con beam search (haz 4) integrada en el runtime de TinyASR.
- Detección de actividad de voz (VAD) mediante Silero VAD.
- Ejecución del encoder en Apple Neural Engine con consumo energético reducido.
- Conversión de audio a texto mediante scripts de ejemplo (`say` para sintetizar voz y `transcribe.sh` para transcribir).
- Soporte de entrada de audio en formato AIFF en los ejemplos de la model card.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso
- Transcripción de reuniones en local sobre Mac: el modelo procesa audio en streaming con VAD integrado y beam search, lo que permite transcribir conversaciones sin enviar datos a la nube y con bajo consumo energético en Neural Engine.
- Dictado por voz en aplicaciones de escritorio macOS: al ejecutarse en Core ML sobre Neural Engine, puede integrarse en apps nativas para convertir voz en texto en tiempo real con una latencia baja y sin depender de GPU.
- Subtitulado de vídeo en coreano e inglés: el modo streaming y la decodificación con haz 4 permiten generar subtítulos incrementales a medida que avanza el audio.
- Transcripción de grabaciones de audio en lote: los scripts `transcribe.sh` permiten procesar ficheros AIFF con el idioma especificado (`ko` o `en`), adecuado para pipelines de archivado de audio.
- Investigación en ASR eficiente: proporciona una referencia reproducible para comparar el consumo energético y la precisión entre CPU (INT4) y Neural Engine (int8) en tareas de reconocimiento de voz.
- Evaluación de modelos Zipformer en hardware Apple: útil para equipos que necesitan medir el rendimiento de arquitecturas ASR en Apple Silicon antes de desplegar en producción.

## Benchmarks y rendimiento
La model card proporciona resultados de precisión (beam 4, todos los clips de cada conjunto; CER para coreano, WER para inglés; la columna CPU corresponde al runtime INT4 propio de TinyASR) y de consumo energético del encoder en un Mac mini con M4.

| Conjunto de prueba | Clips | CPU (INT4) | Neural Engine (int8) |
|---|---:|---:|---:|
| FLEURS ko_kr | 382 | 5,29 % | 5,36 % |
| Zeroth-Korean | 457 | 5,67 % | 5,68 % |
| FLEURS en_us | 647 | 8,17 % | 8,15 % |
| LibriSpeech test-clean | 2.620 | 4,60 % | 4,62 % |

| Encoder en | Coreano | Ingles |
|---|---:|---:|
| CPU, 4 hilos | 222 y 223 mJ | 90 y 88 mJ |
| Neural Engine | 60 y 57 mJ | 42 y 42 mJ |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible (el modelo se ejecuta en Apple Silicon mediante Core ML; no se especifican requisitos de memoria unificada).
- GPU recomendadas: no aplica; el destino es la Apple Neural Engine. La model card indica Apple silicon con macOS 15 o posterior.
- Hardware utilizado en las mediciones: Mac mini con chip M4.
- Cabe en consumer GPU: no aplica; el despliegue está orientado a Apple Neural Engine y CPU.
- Opciones de despliegue: Core ML (paquetes int8) con el runtime de TinyASR; descarga mediante `huggingface_hub` (`hf download Xylolabs/TinyASR-CoreML --local-dir TinyASR-CoreML`) y ejecución con `build.sh` y `transcribe.sh`. Requiere Xcode, Rust y `uv`.
- Latencia y throughput estimados: no disponibles; la model card solo reporta consumo energético (mJ por segundo de audio).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR-CoreML (este modelo) | no disponible | no disponible | FLEURS ko_kr 5,36 %; FLEURS en_us 8,15 %; LibriSpeech test-clean 4,62 % (CER/WER, Neural Engine) | Apache-2.0 | Hugging Face (Core ML, int8) |
| TelegramMessenger/TinyASR | no disponible | no disponible | FLEURS ko_kr 5,29 %; FLEURS en_us 8,17 %; LibriSpeech test-clean 4,60 % (CPU INT4) | Apache-2.0 | Hugging Face (modelo base) |
| Silero VAD | no disponible | no disponible | No es un ASR completo; se usa como módulo de detección de voz | MIT | GitHub |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de modelos ASR alternativos con los que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias
- Solo cubre coreano e inglés; no se documenta soporte para otros idiomas.
- La conversión afecta únicamente al encoder; el resto del pipeline (VAD, beam search, texto) debe ejecutarse con el runtime de TinyASR y el parche proporcionado.
- Requiere Apple Silicon con macOS 15 o posterior, Xcode, Rust y `uv`; no es desplegable en GPU NVIDIA ni en entornos Linux estándar.
- No se dispone de información sobre sesgos del modelo, tasas de alucinación ni comportamiento fuera de los conjuntos de evaluación reportados.
- La precisión en Neural Engine es ligeramente inferior en coreano (5,36 % frente a 5,29 % en FLEURS ko_kr; 5,68 % frente a 5,67 % en Zeroth-Korean) y prácticamente idéntica en inglés.
- La licencia Apache-2.0 permite uso comercial, pero el corpus de entrenamiento YODAS v3 está sujeto a CC BY 3.0 y requiere atribución por fuente; Silero VAD es MIT.
- El parche y los scripts de conversión tienen copyright de Jiyong Youn (hletrd) y Xylolabs Inc. (2026); conviene revisar sus términos antes de redistribuir.
- No se documentan requisitos de memoria unificada ni latencias, por lo que el rendimiento en producción debe medirse en el hardware objetivo.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/TinyASR-CoreML
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Silero VAD: https://github.com/snakers4/silero-vad
- Repositorio tinyasr: https://github.com/dkaraush/tinyasr
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
