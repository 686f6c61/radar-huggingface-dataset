# samuelolubukun/murivo-21m-english

## Resumen

Murivo-TTS 21M English es un motor de síntesis de voz (text-to-speech) ultraligero desarrollado por el usuario samuelolubukun, distribuido en Hugging Face bajo licencia Apache 2.0. Combina un backbone acústico de tipo Diffusion Transformer (DiT) con flow-matching de aproximadamente 20,9 millones de parámetros con el vocoder neuronal VoxCPM2 Causal AudioVAE, que permite sintetizar audio nativamente a 48.000 Hz. Se presenta como una alternativa 100% offline que no depende de espeak-ng ni de librerías de sistema externas.

El modelo está entrenado exclusivamente sobre el corpus LJSpeech (24 horas de audio monohablante en inglés estadounidense de estudio) y está especializado en inglés. Su propuesta de valor es el tamaño reducido: el checkpoint en FP16 ocupa unos 41,9 MB, lo que lo hace viable en CPU y en hardware muy modesto. El checkpoint publicado corresponde a una "Studio Foundation" en el paso 12.500 de entrenamiento.

Es relevante para desarrolladores que necesitan TTS embebido, de baja latencia y sin dependencias de red, en escenarios donde un modelo grande de TTS no es viable. La model card reporta velocidades de 5,6x a 12,2x en tiempo real y una tasa de error de palabra (WER) del 15,0 % en Google FLEURS en_us medida con Whisper Large v3 como evaluador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flow-Matching Diffusion Transformer (DiT) con solver ODE Euler + vocoder VoxCPM2 Causal AudioVAE |
| Parámetros totales | ~20,9 M (backbone acústico) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (checkpoint publicado); no se documentan otras |
| Idiomas soportados | inglés (en, variante US Studio) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch), ~41,9 MB en FP16 |
| Frecuencia de muestreo | 48.000 Hz |
| Frontend G2P | diccionario fonético IPA CMU offline con expansión de acrónimos |
| Dependencias | torch, soundfile, numpy |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Rápido DiT con flow-matching, inicializada desde los pesos preentrenados de Rápido. El backbone DiT genera representaciones acústicas mediante integración de una ODE de flujo con solver Euler, y el vocoder VoxCPM2 Causal AudioVAE convierte esas representaciones en波形 de audio a 48 kHz. El frontend de texto a fonemas utiliza un diccionario IPA CMU offline con expansión de acrónimos (AI, GPU, LLM), lo que elimina la dependencia de espeak-ng en tiempo de ejecución.

El entrenamiento se realizó sobre LJSpeech (keithito/lj_speech) durante 12.500 pasos con un currículo de dos fases: una fase 1 de 1.000 pasos con el backbone congelado para anclar la alineación texto-duración (la pérdida de duración cae un 95,1 %), seguida de una fase 2 de 11.500 pasos de entrenamiento conjunto completo con flow-matching. La pérdida total final es 0,8931 (flow 0,8744, duración 0,0058, una reducción del 98,8 % en la pérdida de duración). No se documenta RLHF ni DPO; el ajuste es puramente de reconstrucción acústica supervisada.

## Capacidades

- Síntesis de voz en inglés (US) a 48 kHz nativos con el vocoder VoxCPM2.
- Generación de audio offline sin llamadas de red ni dependencias de sistema.
- Control de velocidad de habla mediante el parámetro `speed`.
- Control de adherencia mediante `guidance` (clasificador libre de guía, valor de ejemplo 1,8).
- Expansión de acrónimos en el frontend G2P (AI, GPU, LLM).
- Inferencia en CPU y GPU (parámetro `device` en la API de Python).
- Interfaz CLI (`infer.py`) y API de Python (`MurivoTTS`).
- No soporta tool calling, agentes, visión, audio de entrada ni modo thinking: es exclusivamente TTS.
- Multilingüismo: no; solo inglés.

## Casos de uso

- Lectura de artículos y documentos en aplicaciones de accesibilidad: el modelo sintetiza texto en inglés a 48 kHz con una RTF de 5,6x a 12,2x, suficiente para lectura en tiempo real en CPU sin GPU dedicada.
- Asistentes de voz embebidos en dispositivos de borde: con 41,9 MB en FP16 y dependencias mínimas (torch, soundfile, numpy), cabe en entornos con memoria limitada y funciona sin conectividad.
- Generación de audiolibros y pódcast de un solo hablante: la voz de estudio de LJSpeech y la salida a 48 kHz permiten producir narración continua con cadencia multi-cláusula, según los ejemplos de la model card.
- Pruebas automatizadas de pipelines de audio: la API de Python permite generar clips deterministas para validar sistemas de ASR, diarización o subtitulado sin depender de servicios externos.
- Prototipado rápido de interfaces de voz: el CLI `infer.py` permite generar un WAV desde una frase en un solo comando, útil para demos y validación de UX.
- Síntesis de avisos y notificaciones en inglés: el modelo maneja frases cortas con buena articulación de plosivas y transiciones fluidas, adecuado para mensajes de sistema.
- Investigación en TTS ligero: al ser un checkpoint pequeño y abierto con currículo documentado, sirve como base para experimentos de flow-matching y vocoders a 48 kHz.

## Benchmarks y rendimiento

Evaluación contra Whisper Large v3 congelado sobre 100 frases de Google FLEURS (en_us) y 15 frases de LibriSpeech Clean:

| Suite | Muestras | Precisión de carácter (100-CER) | Precisión de palabra (100-WER) | WER Murivo | CER Murivo | WER humano nativo | Brecha con paridad humana | RTF |
|---|---|---|---|---|---|---|---|---|
| Google FLEURS (en_us) | 100 | 92,4 % | 85,0 % | 15,0 % | 7,6 % | 4,5 % | +10,5 % | 12,2x |
| LibriSpeech Clean (test) | 15 | 91,3 % | 84,3 % | 15,7 % | 8,7 % | 2,6 % | +13,1 % | 5,6x |

La model card indica que varias frases del conjunto FLEURS alcanzaron 0,0 % WER y 0,0 % CER frente a Whisper Large v3. No se han publicado resultados de benchmarks subjetivos (MOS) ni comparativas con otros sistemas TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el backbone y el vocoder en FP16; el checkpoint pesa 41,9 MB, por lo que la huella es mínima.
- GPU recomendadas: cualquier GPU con soporte CUDA; no se requiere A100 ni H100. Una RTX 4090 o una GPU integrada moderna son suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con CUDA, e incluso en CPU.
- Opciones de despliegue: inferencia nativa con PyTorch (`infer.py` o la clase `MurivoTTS`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 12,2x en FLEURS y 5,6x en LibriSpeech Clean según la model card; no se especifica el hardware de medición.
- Dependencias: torch, soundfile y numpy; no requiere espeak-ng ni librerías C del sistema.

## Comparativa con modelos similares

| Modelo | Parámetros | Frecuencia de muestreo | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Murivo-TTS 21M English | ~20,9 M | 48 kHz | inglés | Apache 2.0 | `.pt` | Hugging Face |
| Piper TTS | no disponible | 22,05 kHz típico | múltiples | MIT | ONNX | Hugging Face / GitHub |
| VITS (LJSpeech) | ~no disponible | 22,05 kHz | inglés | MIT (implementación) | PyTorch | Repositorios académicos |
| XTTS v2 (Coqui) | no disponible | 24 kHz | multilingüe | Coqui Public Model License | PyTorch | Hugging Face |

No se dispone de datos de benchmarks comparativos directos entre Murivo-TTS y estos sistemas en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad. Piper y VITS son las alternativas más cercanas en tamaño y enfoque offline, mientras que XTTS v2 ofrece multilingüismo y clonación de voz a costa de mayor tamaño y una licencia más restrictiva.

## Limitaciones y advertencias

- Monohablante y monolingüe: entrenado solo con LJSpeech (inglés US, una única voz); no soporta otros idiomas ni cambio de hablante.
- Checkpoint intermedio: la model card lo etiqueta como "Studio Foundation (Step 12.500)", no como versión final; la calidad puede mejorar con checkpoints posteriores.
- WER del 15 % en FLEURS y 15,7 % en LibriSpeech Clean: sustancialmente por encima de la paridad humana (4,5 % y 2,6 %), con riesgo de errores de pronunciación en palabras fuera del diccionario CMU.
- Dependencia del diccionario CMU: las palabras no presentes en el diccionario IPA pueden pronunciarse mal o requerir expansión manual.
- Sin benchmarks subjetivos: no se reportan puntuaciones MOS ni evaluaciones de naturalidad perceptual.
- Riesgo de alucinación acústica: como todo modelo generativo de audio, puede producir artefactos o prosodia incorrecta en frases largas o con puntuación ambigua.
- Licencia Apache 2.0: permite uso comercial, pero el vocoder VoxCPM2 y los pesos preentrenados de Rápido pueden tener condiciones propias que conviene verificar antes de desplegar en producción.
- Sin soporte documentado para vLLM, llama.cpp, Ollama ni TGI: el despliegue está limitado a PyTorch nativo.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/samuelolubukun/murivo-21m-english
- Dataset LJSpeech: https://huggingface.co/datasets/keithito/lj_speech
- Banner del modelo: https://huggingface.co/samuelolubukun/murivo-tts-21m-english/resolve/main/murivo-banner.jpg
- Muestra de audio 1: https://huggingface.co/samuelolubukun/murivo-tts-21m-english/resolve/main/sentence_1.wav
- Muestra de audio 2: https://huggingface.co/samuelolubukun/murivo-tts-21m-english/resolve/main/sentence_2.wav
- Muestra de audio 3: https://huggingface.co/samuelolubukun/murivo-tts-21m-english/resolve/main/sentence_3.wav
