# samuelolubukun/murivo-tts-21m-english

## Resumen

Murivo-TTS 21M English es un motor de síntesis de voz (text-to-speech) ultraligero desarrollado por el usuario samuelolubukun. Combina un backbone acústico de tipo Diffusion Transformer (DiT) con flow-matching de aproximadamente 20,9 millones de parámetros con el vocoder neuronal VoxCPM2 Causal AudioVAE, que permite sintetizar audio nativamente a 48.000 Hz. El modelo se distribuye como un único fichero de pesos de unos 41,9 MB en FP16 y está pensado para inferencia 100% offline sin dependencias de librerías C ni de espeak-ng en tiempo de ejecución.

El modelo se entrena sobre el corpus LJSpeech (24 horas de audio de un único hablante en estudio) y se inicializa a partir de los pesos preentrenados de la arquitectura Rápido DiT. El frontend de grafema-a-fonema (G2P) utiliza un diccionario fonético IPA offline basado en CMU, con expansión de acrónimos, lo que elimina dependencias externas en producción.

Es relevante por su relación tamaño/capacidad: un modelo de apenas 21M de parámetros que alcanza 48 kHz nativos y velocidades de inferencia de hasta 12,2 veces tiempo real en la suite FLEURS, lo que lo hace adecuado para despliegues en CPU, dispositivos embebidos y entornos con recursos muy limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flow-Matching Diffusion Transformer (DiT) con solver ODE Euler |
| Parámetros totales | ~20,9 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (fichero distribuido); no se documentan otras |
| Idiomas soportados | inglés (en, variante US Studio) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt, ~41,9 MB en FP16) |
| Vocoder | VoxCPM2 Causal AudioVAE |
| Frecuencia de muestreo | 48.000 Hz |
| Frontend G2P | Diccionario IPA CMU offline con expansión de acrónimos |
| Checkpoint | Studio Foundation (paso 12.500) |

## Arquitectura y entrenamiento

La arquitectura es un Diffusion Transformer (DiT) con flow-matching, resuelto mediante un solver ODE de Euler. El modelo se inicializa desde los pesos preentrenados de Rápido DiT y se entrena en dos fases sobre LJSpeech: una primera fase de 1.000 pasos con el backbone congelado para anclar la alineación texto-duración (la pérdida de duración cae un 95,1%, de 0,4866 a 0,0239), y una segunda fase de 11.500 pasos con todos los bloques descongelados para el entrenamiento conjunto completo de flow-matching. La pérdida total final en el paso 12.500 es de 0,8931 (flow loss 0,8744, duration loss 0,0058, una reducción del 98,8% respecto al inicio).

El frontend utiliza un diccionario fonético IPA offline derivado de CMU, con expansión de acrónimos como AI, GPU o LLM, en lugar de depender de espeak-ng en tiempo de ejecución. El vocoder VoxCPM2 Causal AudioVAE genera la forma de onda a 48 kHz nativos. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación por preferencias; el entrenamiento es puramente supervisado sobre el corpus de un único hablante.

## Capacidades

- Síntesis de voz a 48.000 Hz nativos en inglés (variante US Studio) para un único hablante.
- Generación de audio offline sin dependencias de librerías C ni de espeak-ng en tiempo de ejecución.
- Control de velocidad de habla mediante el parámetro `speed` y de guiado mediante el parámetro `guidance` (por defecto 1,8).
- Expansión de acrónimos en el frontend G2P (AI, GPU, LLM) para una pronunciación correcta.
- API Python (`MurivoTTS`) y CLI (`infer.py`) para integración en scripts y pipelines.
- Inferencia en CPU y GPU (`device="cuda"` o `device="cpu"`).
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un motor TTS.

## Casos de uso

- Lectura de artículos y documentos en aplicaciones de accesibilidad: el modelo sintetiza texto en inglés a 48 kHz con una velocidad de hasta 12,2 veces tiempo real, lo que permite convertir documentos largos en audio en segundos y ejecutarse íntegramente en local.
- Asistentes de voz embebidos en dispositivos con recursos limitados: con ~21M de parámetros y un fichero de 41,9 MB en FP16, cabe en memoria de dispositivos de gama baja y funciona sin conexión.
- Generación de audiolibros y pódcast de un único narrador: la calidad de 48 kHz nativos y la evaluación sobre FLEURS (85,0% de precisión de palabra) lo hacen adecuado para narración en inglés con un solo hablante.
- Prototipado rápido de interfaces de voz: la API Python y la CLI permiten integrar síntesis en demos y pruebas de concepto con solo `pip install torch soundfile numpy`.
- Sistemas de anuncios y notificaciones por voz en aplicaciones de escritorio: la inferencia offline y la baja huella de memoria permiten generar avisos en tiempo real sin depender de servicios en la nube.
- Investigación en síntesis de voz: al ser un checkpoint de 12.500 pasos con pérdidas documentadas y licencia Apache 2.0, sirve como base para experimentos de fine-tuning o comparativas de arquitecturas DiT de pequeño tamaño.
- Generación de audio para pruebas automatizadas de pipelines de ASR: permite producir corpus sintéticos de referencia en inglés para validar sistemas de reconocimiento de voz.

## Benchmarks y rendimiento

Evaluación contra OpenAI Whisper Large v3 congelado sobre 100 frases de Google FLEURS (`en_us`) y LibriSpeech Clean:

| Suite | Muestras | Precisión de carácter (100 - CER) | Precisión de palabra (100 - WER) | WER Murivo | CER Murivo | WER humano nativo | Brecha con paridad humana | RTF |
|---|---|---|---|---|---|---|---|---|
| Google FLEURS (`en_us`) | 100 frases | 92,4% | 85,0% | 15,0% | 7,6% | 4,5% | +10,5% | 12,2× tiempo real |
| LibriSpeech Clean (test) | 15 retenidas | 91,3% | 84,3% | 15,7% | 8,7% | 2,6% | +13,1% | 5,6× tiempo real |

El autor indica que en la suite FLEURS de 100 frases varias oraciones alcanzaron 0,0% de WER y 0,0% de CER (reconstrucción verbatim perfecta frente a Whisper Large v3). No se han publicado resultados de benchmarks adicionales (MOS, similitud de hablante, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero de pesos es de ~41,9 MB en FP16, por lo que el modelo completo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas RTX 3060, RTX 4060, RTX 4090, A100 o H100; el modelo no requiere VRAM significativa.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- CPU: la inferencia en CPU es viable (`device="cpu"`), aunque el rendimiento en tiempo real dependerá del hardware; el autor reporta RTF de hasta 12,2× en la configuración evaluada.
- Opciones de despliegue: inferencia directa con PyTorch mediante la API `MurivoTTS` o el script `infer.py`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (son motores orientados a LLM, no a TTS de este tipo).
- Dependencias: `torch`, `soundfile` y `numpy`; sin librerías C ni espeak-ng.
- Latencia y throughput: RTF de 12,2× en Google FLEURS y 5,6× en LibriSpeech Clean según la evaluación del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Frecuencia de muestreo | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Murivo-TTS 21M English | ~20,9 M | 48 kHz | inglés | Apache 2.0 | PyTorch (.pt) |
| VITS (modelos pequeños tipo LJSpeech) | ~20-30 M típicamente | 22,05 kHz habitualmente | multiidioma según checkpoint | varía (MIT, CC-BY, etc.) | PyTorch, ONNX |
| Piper (voces en_US) | ~5-20 M según voz | 22,05 kHz habitualmente | multiidioma | MIT (motor) / varía por voz | ONNX |
| Kokoro-82M | 82 M | 24 kHz | multiidioma | Apache 2.0 | PyTorch, ONNX |

No se dispone de datos de benchmarks comparativos directos entre Murivo-TTS y estos modelos en la información proporcionada; la comparación se limita a parámetros, frecuencia de muestreo, licencia y formato.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre LJSpeech (un único hablante en estudio), por lo que solo reproduce esa voz y no permite clonación ni selección de hablante.
- Solo soporta inglés (variante US Studio); no hay capacidades multilingües.
- El checkpoint corresponde al paso 12.500 de entrenamiento ("Studio Foundation"), no a un modelo final pulido; la calidad puede ser inferior a la de sistemas TTS comerciales.
- Brecha de paridad humana documentada: +10,5% de WER en FLEURS y +13,1% en LibriSpeech Clean frente al hablante nativo.
- Riesgo de errores de pronunciación en palabras fuera del diccionario IPA CMU, nombres propios, siglas no contempladas o texto con caracteres no ingleses.
- No se documentan evaluaciones de naturalidad subjetiva (MOS) ni de similitud de hablante.
- El modelo se marca con `inference: false` en la model card; el autor proporciona un script `infer.py` propio, por lo que la integración con el pipeline `text-to-speech` de Hugging Face no está garantizada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del corpus LJSpeech y del vocoder VoxCPM2 si se redistribuye el modelo o se usa en producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuelolubukun/murivo-tts-21m-english
- Dataset LJSpeech: https://huggingface.co/datasets/keithito/lj_speech
- Muestras de audio: https://huggingface.co/samuelolubukun/murivo-tts-21m-english/resolve/main/sentence_1.wav, https://huggingface.co/samuelolubukun/murivo-tts-21m-english/resolve/main/sentence_2.wav, https://huggingface.co/samuelolubukun/murivo-tts-21m-english/resolve/main/sentence_3.wav
- Banner del modelo: https://huggingface.co/samuelolubukun/murivo-tts-21m-english/resolve/main/murivo-banner.jpg
