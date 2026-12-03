# QuillBytes/cyclone-mini

## Resumen

Cyclone-mini es un sistema de síntesis de voz (text-to-speech) en inglés desarrollado por QuillBytes, entrenado íntegramente desde cero sobre el corpus LJSpeech. Se compone de dos piezas: un modelo acústico no autorregresivo de estilo FastSpeech (9,36 M de parámetros, dimensión 256, entrada a nivel de carácter) y un vocoder de estilo HiFi-GAN (1,72 M de parámetros), sumando aproximadamente 11,1 M de parámetros en total. Su relevancia radica en que demuestra que es posible construir un pipeline TTS completo sin fonemizador ni alineador externo, con un coste de entrenamiento muy bajo (unos 45 minutos en una sola GPU).

El modelo resuelve el problema de la síntesis de voz en entornos con recursos limitados: al ser extremadamente pequeño y liberarse bajo licencia MIT con pesos en safetensors, puede ejecutarse tanto en CPU como en GPU y desplegarse en dispositivos de borde. No obstante, está restringido a una única hablante femenina en inglés y a una frecuencia de muestreo de 22,05 kHz, lo que acota su ámbito de aplicación a prototipos, demostraciones y sistemas embebidos.

La innovación técnica principal es el alineamiento aprendido de forma conjunta mediante un alineador convolucional con pérdida forward-sum y búsqueda de alineamiento monótono, que elimina la dependencia de Montreal Forced Aligner o de un fonemizador. El modelo se publicó en noviembre de 2026 y, a fecha de la información disponible, cuenta con 15 descargas y 2 «me gusta» en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo acústico FastSpeech no autorregresivo (4+4 bloques FFT, d=256) + vocoder HiFi-GAN (upsampling 256x) |
| Parámetros totales | ~11,1 M (9,36 M acústico + 1,72 M vocoder) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada a nivel de carácter, sin ventana declarada) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT (código y pesos); LJSpeech es de dominio público |
| Formato de pesos | safetensors (`tts.safetensors`, `vocoder.safetensors`, `vocoder_original.safetensors`) |
| Frecuencia de muestreo | 22,05 kHz |
| Espectrograma | log-mel de 80 bins, hop 256 |
| Entrada de texto | caracteres en minúscula con tokens en blanco intercalados |
| Alineamiento | alineador convolucional conjunto (forward-sum + MAS); no se distribuye en los pesos |

## Arquitectura y entrenamiento

El modelo acústico sigue el esquema FastSpeech: un codificador procesa la secuencia de caracteres, un predictor de duraciones asigna un número de tramas a cada token, un regulador de longitud expande la secuencia y un decodificador predice un espectrograma log-mel de 80 bins. La entrada son caracteres en minúscula con tokens en blanco intercalados, sin normalización de texto. Las duraciones provienen de un alineador convolucional entrenado conjuntamente con pérdida forward-sum y búsqueda de alineamiento monótono (MAS), de modo que no se requiere MFA ni fonemizador; el alineador solo se usa en entrenamiento y no se incluye en los pesos publicados.

El entrenamiento se realizó sobre LJSpeech 1.1 (13.000 clips de entrenamiento y 100 de validación, unas 24 horas de audio de una única hablante femenina). El modelo acústico se entrenó durante 50.000 pasos con AdamW en bf16 y EMA de 0,999, optimizando pérdidas L1 de mel, de duración, forward-sum y de binarización. El vocoder HiFi-GAN (upsampling 256x, discriminadores multiperiodo y multiescala) se entrenó 40.000 pasos (primero pérdida de mel, luego GAN) y después se ajustó finamente durante 15.000 pasos sobre los mels predichos por el modelo acústico. Todo el proceso acústico requirió aproximadamente 45 minutos en una sola GPU.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con salida de audio a 22,05 kHz en formato de array numpy float32.
- Generación no autorregresiva, lo que permite latencia baja y determinista en la longitud de salida.
- Inferencia tanto en CPU como en GPU sin dependencias de entrenamiento (solo `torch`, `numpy`, `safetensors`, `soundfile` y `huggingface_hub`).
- Interfaz de línea de comandos (`python inference.py "texto" out.wav`) y API programática mediante `TinyTTSPipeline`.
- Dos variantes de vocoder: una ajustada sobre mels predichos (por defecto) y otra entrenada solo con mels reales.
- No soporta tool calling, function calling, agentes, razonamiento multietapa, visión ni audio de entrada.
- No dispone de control de tono (pitch) ni de energía, ni de selección de hablante.

## Casos de uso

- **Prototipado rápido de asistentes de voz**: al ejecutarse en CPU y ocupar unos pocos megabytes, permite validar flujos de conversación en inglés sin infraestructura GPU antes de migrar a un TTS de mayor calidad.
- **Sistemas embebidos y de borde**: con ~11 M de parámetros y pesos safetensors de pequeño tamaño, es viable en dispositivos con memoria limitada donde un modelo TTS convencional no cabría.
- **Generación de avisos y locuciones cortas**: frases como «Hello, how are you today?» o mensajes de estado pueden sintetizarse en tiempo real para interfaces de línea de comandos o lectores de pantalla simples.
- **Investigación y docencia en TTS**: al entrenarse desde cero en 45 minutos y liberarse con código de inferencia independiente, sirve como base reproducible para experimentar con alineadores conjuntos y vocoders ligeros.
- **Pruebas de regresión en pipelines de audio**: su naturaleza determinista y su bajo coste permiten usarlo como generador de audio sintético en tests automatizados de sistemas de reconocimiento de voz.
- **Demostraciones y material docente interactivo**: la licencia MIT y la ausencia de dependencias de fonemizador facilitan su integración en cuadernos y tutoriales sin restricciones de uso comercial.
- **Generación de datos sintéticos controlados**: útil para aumentar corpus de una única hablante en inglés en experimentos de aumento de datos, siempre que se acepte la prosodia plana del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas internas de entrenamiento: pérdida L1 de mel de validación ~0,33 frente a ~0,25 en entrenamiento (sobreajuste leve), y una subestimación sistemática de las duraciones predichas de aproximadamente el 10 %, corregida con un factor global `speed` de ~0,90 almacenado en `config.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~11 M de parámetros en float32 los pesos ocupan del orden de decenas de megabytes, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente. El autor indica que corre en CPU o GPU.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.), sin requisitos relevantes de memoria.
- Opciones de despliegue: el repositorio incluye `inference.py` autónomo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput estimados: no disponibles. El entrenamiento del modelo acústico requirió ~45 minutos en una sola GPU, pero no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyclone-mini (QuillBytes) | ~11,1 M | Carácter, sin fonemizador | Inglés | MIT | Hugging Face, safetensors |
| Tacotron 2 + WaveNet/HiFi-GAN | ~28 M + vocoder | Carácter/fonema, requiere alineador | Inglés (original) | Varía según implementación | Múltiples repositorios |
| FastSpeech 2 + HiFi-GAN | ~20-30 M (según variante) | Fonema, requiere alineador externo | Multilingüe en variantes | Varía | Implementaciones comunitarias |
| VITS (modelos pequeños) | ~20-40 M | Carácter/fonema, extremo a extremo | Según entrenamiento | MIT en implementación original | Repositorios comunitarios |

No se dispone de datos de benchmarks comparativos publicados para Cyclone-mini, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Una única hablante (femenina) y solo inglés; no admite cambio de voz ni multilingüismo.
- Entrada a nivel de carácter sin normalización de texto: los números y abreviaturas deben escribirse como palabras («twenty twenty four», no «2024»); los caracteres desconocidos se mapean a `<unk>`.
- Prosodia plana y sobresuavizada, con artefactos esperables dado el tamaño del modelo.
- Sobreajuste leve del modelo acústico (mel L1 de validación ~0,33 frente a ~0,25 de entrenamiento); los pesos liberados son el checkpoint EMA final, no el de mejor validación.
- Las duraciones predichas son sistemáticamente ~10 % cortas; se aplica una corrección global `speed` (~0,90) por defecto.
- Sin control de tono ni de energía.
- Frecuencia de muestreo limitada a 22,05 kHz, inferior a la de sistemas de producción modernos (24 kHz o 48 kHz).
- Riesgo de alucinación acústica y de pronunciación incorrecta en palabras fuera del vocabulario de LJSpeech; no se documentan sesgos específicos más allá de los inherentes al corpus.
- Licencia MIT para código y pesos, y LJSpeech de dominio público, por lo que el uso comercial está permitido; aun así, conviene verificar las condiciones de la voz sintetizada en el contexto de aplicación.
- El alineador no se distribuye, de modo que no es posible reentrenar el alineamiento con los pesos publicados sin reimplementarlo.

## Enlaces

- Hugging Face: https://huggingface.co/QuillBytes/cyclone-mini
- Muestras de audio: https://huggingface.co/QuillBytes/cyclone-mini/resolve/main/samples/sample_0.wav (y sample_1.wav, sample_2.wav, sample_3.wav)
- Dataset LJSpeech: https://huggingface.co/datasets/keithito/lj_speech
- Pesos acústicos: https://huggingface.co/QuillBytes/cyclone-mini/resolve/main/tts.safetensors
- Vocoder por defecto: https://huggingface.co/QuillBytes/cyclone-mini/resolve/main/vocoder.safetensors
- Vocoder original: https://huggingface.co/QuillBytes/cyclone-mini/resolve/main/vocoder_original.safetensors
- Configuración: https://huggingface.co/QuillBytes/cyclone-mini/resolve/main/config.json
- Código de inferencia: https://huggingface.co/QuillBytes/cyclone-mini/resolve/main/inference.py
