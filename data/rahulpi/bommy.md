# RahulPi/Bommy

## Resumen

Bommy es un modelo ligero de síntesis de voz (text-to-speech) desarrollado por RahulPi que genera audio en una voz femenina natural de inglés indio. Se distribuye como un paquete de grafos ONNX autocontenido de 148,07 MB que no depende de PyTorch ni de la librería transformers en tiempo de inferencia, lo que facilita su despliegue en entornos restringidos.

La arquitectura combina Matcha-TTS con un backbone lingüístico ALBERT-base-v2 (capas con pesos compartidos), un codificador de texto con 6 capas Transformer con RoPE, predictores de duración y prosodia basados en Conv1d y BiLSTM, un decodificador de flujo 1D U-Net en dos etapas y un vocoder Vocos congelado a 24 kHz. El modelo tiene 38,11 millones de parámetros desplegados (24,58 M acústicos y 13,53 M del vocoder congelado) y está pensado para ejecutarse completamente offline en CPU.

Su relevancia radica en cubrir un nicho poco servido: TTS de calidad aceptable para inglés indio con pronunciación específica para nombres indios, ciudades, acrónimos locales (UPI, OTP, GST) y expresiones en Hinglish, sin necesidad de GPU. El lexicón de 1.747 sustituciones IPA para inglés indio es su principal diferencial técnico respecto a modelos genéricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-ALBERT-Vocos V3 (text-to-speech con decodificación por flow matching) |
| Parametros totales | 38,11 M en ONNX (24,58 M acústicos + 13,53 M vocoder Vocos congelado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el paquete se ofrece en FP32) |
| Idiomas soportados | inglés (variante inglés indio; soporta expresiones Hinglish de forma parcial) |
| Licencia | MITNC-1.1 (MIT + No Capture License) |
| Formato de pesos | ONNX (opset 17), más `speaker_embeddings.npy`, tokenizador JSON y metadatos JSON |

## Arquitectura y entrenamiento

Bommy sigue el patrón Matcha-TTS, adaptado con un backbone lingüístico ALBERT-base-v2 de 12 capas con pesos compartidos (d=768, 12 cabezas, FFN de 3072). Sobre ese backbone, el codificador de texto tiene 6 capas Transformer con RoPE (d=256, 4 cabezas, FFN 1024) y una compuerta de fusión con valor σ(g)=0,538. El modelo incorpora un predictor de duración (dos Conv1d con kernel 3 y un BiLSTM de 256 dimensiones) y un predictor de prosodia con la misma estructura que emite log F0, UV y energía.

La síntesis se realiza con un decodificador de flujo en dos etapas de 1D U-Net (canales 256/256, con cuello de botella RoPE), 24 evaluaciones de función (NFE=24) y guiado libre de clasificador con escala s=1,30. El vocoder es un Vocos-24kHz congelado de 8 bloques ConvNeXt (d=512) más iSTFT, sin capas ConvTranspose1d. El formato de audio es 24 kHz, mel de 100 bins, n_fft=1024 y hop=256.

El modelo trabaja con vocabularios de entrada de 55 fonemas IPA, 4 marcas de acento, 5 marcas de límite de palabra y 30.000 subpalabras de ALBERT. Incluye un lexicon de 1.747 sustituciones IPA para inglés indio en el archivo `indian_overrides.json`, que cubre nombres propios y términos como "bommy", "live", "hello", "status" o "invalid". No se detalla en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de voz a partir de texto (speech synthesis) en inglés indio con voz femenina.
- Manejo de nombres propios indios, ciudades, acrónimos locales (UPI, OTP, GST) y expresiones Hinglish cotidianas.
- Pronunciación ajustada mediante lexicon IPA de 1.747 entradas específicas para inglés indio.
- Inferencia completamente offline y ejecución en CPU sin GPU.
- Control de prosodia mediante parámetros de inferencia ajustables: `length_scale`, `pause_scale`, `f0_scale`, `energy_scale`, `temperature`.
- Efecto de voz configurable mediante una tabla de embeddings de hablante (2 × 64).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Atención al cliente automatizada en telecomunicaciones y banca india: el modelo puede leer respuestas de IVR o resúmenes de conversación con nombres y acrónimos locales (UPI, OTP, GST) pronunciados correctamente gracias al lexicon de inglés indio.
- Lectura de notificaciones en aplicaciones móviles: la inferencia en CPU con un RTF de 0,1587 (6,3 veces más rápido que tiempo real) permite integrar Bommy en apps Android o de escritorio sin dependencia de servicios en la nube.
- Audiolibros o podcasting de bajo coste: el paquete de 148,07 MB y una carga de 0,425 s permiten generar grandes volúmenes de audio en servidores modestos con múltiples hilos de CPU.
- Accesibilidad en dispositivos sin GPU: la combinación de ejecución offline, bajo consumo de memoria (RSS pico de 424,2 MB) y ausencia de dependencias de PyTorch encaja en entornos educativos, sanitarios o kioscos con hardware limitado.
- Sistemas de anuncios en comercios y transporte público: la baja latencia y la capacidad de generar frases sueltas en tiempo real en CPU permiten emitir avisos como anuncios de parada o mensajes promocionales con pronunciación local.
- Prototipado de asistentes de voz para el mercado indio: el modelo sirve para generar datasets sintéticos de inglés indio o para probar pipelines de reconocimiento y diarización sin depender de APIs externas.
- Locución de vídeos corporativos y tutoriales para público indio: la variante de inglés indio con voz femenina reduce la necesidad de grabación humana en contenidos de formación interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica una medición de rendimiento en CPU con 20 frases no vistas, usando el preset `D_expressive_brisk` (NFE=24, cfg_scale=1,30, length_scale=0,84, pause_scale=0,70, min_vowel_frames=4, f0_scale=1,35, energy_scale=1,15, temperature=0,62):

| Metrica | Valor |
|---|---|
| Mean RTF | 0,1587 (6,3× tiempo real) |
| RTF p95 | 0,1750 |
| RTF maximo | 0,1874 |
| Tiempo de carga del modelo | 0,425 s |
| RSS pico | 424,2 MB |
| Tamano en disco del paquete | 148,07 MB |
| Audio generado / tiempo de proceso | 115,84 s generados en 18,23 s |
| Hilos de CPU | 4 |

## Requisitos de hardware

- VRAM estimada: no se requiere GPU; la inferencia medida es en CPU.
- GPU recomendadas: no aplica; el modelo está orientado a CPU.
- Cabe en consumer GPU: sí, aunque no es el objetivo; el paquete ONNX FP32 de 148 MB cabe en cualquier GPU con más de 1 GB de VRAM.
- Memoria RAM recomendada: entorno de 0,5 GB de RSS en la medición del autor; se recomienda al menos 1 GB libre para margen.
- Opciones de despliegue: paquete ONNX con `onnxruntime` (opsets 17), más el repositorio CLI/TUI en GitHub. No se ofrecen versiones oficiales GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput: RTF medio de 0,1587 con 4 hilos de CPU; carga del modelo en 0,425 s.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Vocoder | Licencia | Ejecucion en CPU |
|---|---|---|---|---|---|
| Bommy | 38,11 M (ONNX) | Matcha + ALBERT + flow matching | Vocos congelado | MITNC-1.1 | Sí (RTF 0,1587) |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de dominio: el lexicon y los datos están específicamente orientados a inglés indio; el modelo no está destinado a otras variantes del inglés ni a otros idiomas.
- Soporte de Hinglish parcial: la model card menciona manejo de expresiones Hinglish cotidianas, pero no se documentan métricas de calidad para este uso.
- Riesgo de alucinación o mala pronunciación en nombres propios fuera del lexicon: las entradas no cubiertas por los 1.747 overrides pueden pronunicarse de forma inesperada.
- Licencia: MITNC-1.1 («No Capture»); incluye restricciones adicionales sobre la captura y uso de la salida que deben revisarse en el archivo LICENSE antes de integrarla en producción comercial.
- No se han publicado benchmarks perceptuales (MOS) ni evaluaciones comparativas en la información disponible.
- El modelo ha sido publicado en diciembre de 2026 con 0 descargas y 0 likes; no existe todavía evidencia de uso en producción ni comunidad que lo valide.
- Longitud de contexto y límites de texto por inferencia no están documentados.
- No se documenta soporte de marcas de control como etiquetas de expresividad; la model card solo indica `strip_expressive_tags=True` como opción del preset.

## Enlaces

- Hugging Face: https://huggingface.co/RahulPi/Bommy
- Repositorio GitHub (CLI/TUI): https://github.com/RahulGPi/Bommy
