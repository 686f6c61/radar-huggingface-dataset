# opencerebral/Annabelle

## Resumen

Annabelle es un modelo de síntesis de voz (text-to-speech) en inglés americano, de una sola voz, desarrollado por OpenCerebral. Con 10,19 millones de parámetros, es un modelo compacto entrenado desde cero que destila el comportamiento de Kokoro-82M (voz `af_bella`) sobre audio sintético filtrado. Genera audio a 24 kHz a partir de texto y está pensado para entornos con recursos limitados, ya que puede ejecutarse tanto en GPU como en CPU.

Su relevancia radica en la relación calidad/tamaño: con una octava parte de los parámetros de su profesor (10,2M frente a 82M), obtiene métricas automáticas de calidad (UTMOS, SCOREQ, DNSMOS y WER con Whisper) iguales o superiores en el conjunto de evaluación publicado por el autor. El modelo se publica con licencia Apache 2.0 y pesos safetensors en float32 con código personalizado de PyTorch, lo que facilita su integración y su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (predictor acústico) + vocoder iSTFTNet |
| Parametros totales | 10,19 M (40,8 MB en safetensors float32) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo TTS; cada inferencia procesa texto por frases) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | inglés (americano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32), con código personalizado de PyTorch |

## Arquitectura y entrenamiento

Annabelle combina un codificador de texto de 3 capas Conv1d más BiLSTM (dimensión oculta 192, sin ALBERT), un predictor acústico StyleTTS2 con acondicionamiento de voz mediante un vector de estilo constante aprendido de 128 dimensiones (64 para decoder y 64 para prosodia) y un decoder con 3 bloques residuales AdaIN (dimensión oculta 256) que alimenta un vocoder iSTFTNet de dos etapas (`gen_channels` 128, tasas de sobremuestreo [10, 6], `n_fft` 20, hop 5). La salida es audio a 24 kHz, con 600 muestras por trama de duración. La fonemización utiliza IPA de inglés americano mediante `misaki` y `espeak-ng`, con un vocabulario de 178 tokens. El vocoder y los bloques AdaIN están adaptados de Kokoro-82M (Apache 2.0) y StyleTTS2 (MIT), pero todos los pesos se entrenaron desde cero.

El entrenamiento partió de 19.231 clips sintéticos (53,9 horas) generados con Kokoro-82M sobre texto de FineWeb en velocidades {0.9, 1.0, 1.1}, filtrados con CER de Whisper-small sin espacios ≤ 2% y UTMOS22 ≥ 4,2 (≥ 4,4 en etapas posteriores). Se ejecutó en una NVIDIA RTX 3060 de 12 GB y una V100 de 32 GB con AdamW y decaimiento coseno, usando pérdidas mel L1, MR-STFT, BCE de duración, F0 L1, N L1, GAN MPD/MRD, feature matching y WavLM feature matching. El proceso constó de cuatro etapas (`run1` a `run5`) y un ajuste final en el espacio de pesos de 10 pasos iterativos restringido a los sesgos `fc.bias` de AdaIN del decoder (13.584 parámetros, 0,133% del modelo), calculado con UTMOS22 y SCOREQ diferenciables sobre conjuntos disjuntos de desarrollo y validación.

## Capacidades

- Síntesis de voz en inglés americano a 24 kHz desde texto, con velocidad configurable (por defecto 1.0).
- Fonemización IPA de inglés americano mediante `misaki` y `espeak-ng`.
- Voz única fija: no realiza clonación de voz ni cambio de hablante.
- Generación de audio acelerada por control de duración por trama (600 muestras por trama).
- Ejecución en GPU o CPU con PyTorch en float32.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multimodales: es un modelo estrictamente de text-to-speech.

## Casos de uso

- Lectura automática de artículos y boletines: el modelo convierte texto plano en audio a 24 kHz para podcasts o newsletters, dividiendo el texto en frases para aprovechar su calidad de prosodia en segmentos cortos.
- Asistentes de voz locales en dispositivos con recursos limitados: con 10,2M de parámetros y 40,8 MB en float32, puede ejecutarse en CPU o GPU de gama media, lo que permite integrarlo en aplicaciones de escritorio o sistemas embebidos sin depender de la nube.
- Audiolibros y narración de contenido largo: su rendimiento de WER del 2,54% en el conjunto de evaluación indica inteligibilidad alta, adecuada para narrar documentos extensos procesados frase a frase.
- Sistemas de accesibilidad para lectura de pantalla: el modelo puede generar avisos y notificaciones en inglés americano con baja latencia al ejecutarse en hardware modesto.
- Generación de audio para prototipos de videojuegos o aplicaciones: al ser de voz única y licencia Apache 2.0, sirve para crear diálogos de un personaje narrador sin restricciones comerciales.
- Investigación en destilación de modelos TTS: sirve como referencia reproducible de entrenamiento desde cero y de edición en el espacio de pesos sobre un profesor de mayor tamaño (Kokoro-82M).
- Pruebas de pipelines de evaluación TTS: el autor publica el arnés de métricas (UTMOS22, SCOREQ, DNSMOS, WER con Whisper-small), útil para validar otras implementaciones contra sus resultados.

## Benchmarks y rendimiento

El autor evalúa con el mismo arnés sobre 300 frases retenidas de FineWeb (ajustes por defecto, velocidad 1.0, salida de 24 kHz remuestreada a 16 kHz para la puntuación). La calidad sigue el índice Klein TTS con pesos `0,40 * (100 - WER%) + 0,25 * S(UTMOS) + 0,20 * S(SCOREQ) + 0,15 * S(DNSMOS)`, con `S(v) = 25 * (v - 1)`.

| Modelo | Parametros | UTMOS | SCOREQ | DNSMOS | WER | Calidad |
|---|---:|---:|---:|---:|---:|---:|
| Klein-TTS-X1.5-Pro | 13,1M | 4,455 | 4,761 | 3,431 | 3,04% | 88,30 |
| **Annabelle** | **10,2M** | **4,448** | **4,751** | **3,381** | **2,54%** | **88,22** |
| Annabelle (pre-edit `run5`) | 10,2M | 4,336 | 4,648 | 3,372 | 2,67% | 86,92 |
| Kokoro-82M (`af_bella`, profesor) | 82,0M | 4,362 | 4,689 | 3,375 | 2,93% | 87,19 |
| Klein-TTS-X1.5-Flash | 1,7M | 4,358 | 4,625 | 3,402 | 2,92% | 86,95 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU o HumanEval) en la información disponible, al no ser aplicables a un modelo de síntesis de voz.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para los pesos (40,8 MB), más el consumo de activaciones, que depende de la longitud del texto de entrada.
- GPU recomendadas: cualquier GPU con soporte CUDA; el propio autor entrenó con una RTX 3060 de 12 GB y una V100 de 32 GB, pero la inferencia es mucho más ligera.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con CUDA, incluso en modelos muy antiguos; también funciona en CPU.
- Opciones de despliegue: PyTorch con `transformers` (`AutoModel.from_pretrained` con `trust_remote_code=True`) y código personalizado; no se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Dependencias del entorno: `torch`, `transformers`, `soundfile`, `safetensors`, `misaki[en]` y `espeak-ng` como dependencia del sistema.

## Comparativa con modelos similares

| Modelo | Parametros | UTMOS | WER | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Annabelle | 10,2M | 4,448 | 2,54% | Apache 2.0 | Hugging Face (opencerebral/Annabelle) |
| Kokoro-82M (`af_bella`) | 82,0M | 4,362 | 2,93% | Apache 2.0 | Hugging Face (hexgrad/Kokoro-82M) |
| Klein-TTS-X1.5-Pro | 13,1M | 4,455 | 3,04% | no disponible | no disponible |
| Klein-TTS-X1.5-Flash | 1,7M | 4,358 | 2,92% | no disponible | no disponible |

En la comparación publicada por el autor, Annabelle queda por encima de su profesor Kokoro-82M en las cuatro métricas automáticas y prácticamente iguala al modelo más grande Klein-TTS-X1.5-Pro, con menor cantidad de parámetros y mejor WER.

## Limitaciones y advertencias

- Solo habla inglés americano y en una única voz fija: no admite clonación de voz, cambio de hablante ni otros idiomas.
- Depende de `misaki` y `espeak-ng` para la fonemización; siglas poco habituales, URL o números deben normalizarse antes de la síntesis.
- Funciona mejor cuando el texto largo se divide en frases; el rendimiento puede degradarse en entradas muy extensas.
- Riesgo de alucinación acústica o artefactos en texto atípico no cubierto por el entrenamiento (procedente de FineWeb y audio sintético del profesor).
- Sesgos potenciales heredados del corpus de texto de FineWeb y del profesor Kokoro-82M; no se documentan análisis específicos de sesgo en la información disponible.
- Requiere `trust_remote_code=True` al cargar con `transformers`, lo que implica ejecutar código personalizado del autor y debe revisarse en entornos de producción.
- Los resultados de calidad provienen de métricas automáticas (UTMOS22, SCOREQ, DNSMOS, WER) y de un conjunto de 300 frases; no se incluye validación humana publicada.
- Licencia Apache 2.0: permite uso comercial con atribución, sin restricciones adicionales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opencerebral/Annabelle
- Perfil del autor en Hugging Face: https://huggingface.co/opencerebral
- Web de OpenCerebral: https://oc.kunix.org/
- Wiki del proyecto: https://wiki.kunix.org/
- Licencia: https://huggingface.co/opencerebral/Annabelle/blob/main/LICENSE
- Kokoro-82M (profesor y referencia de vocoder/AdaIN): https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio StyleTTS2: https://github.com/yl4579/StyleTTS2
