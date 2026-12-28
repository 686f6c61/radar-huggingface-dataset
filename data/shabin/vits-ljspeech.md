# Shabin/vits-ljspeech

## Resumen

Shabin/vits-ljspeech es un modelo text-to-speech (TTS) de un solo hablante para inglés, entrenado con la arquitectura VITS mediante el framework Coqui TTS. Lo ha desarrollado el usuario Shabin como experimento de entrenamiento desde inicialización aleatoria sobre el dataset LJSpeech 1.1, y convierte texto en audio a 22.050 Hz sin vocoder separado. Es relevante porque sirve como caso práctico de entrenamiento reproducible de TTS con recursos modestos: una sola NVIDIA Tesla T4 en Kaggle durante 11 horas.

El modelo no completó su convergencia: el entrenamiento se detuvo en el paso 27.746 (unos 68 epochs) por un límite temporal de 11 horas. Se publican dos checkpoints, uno con la menor pérdida de evaluación (paso 24.360) y otro al final del run (paso 27.746), ambos con estado del optimizador para permitir reanudar el entrenamiento. El repositorio ocupa 2,1 GB e incluye configuración, muestras de audio y logs de TensorBoard.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end, generador y discriminador) |
| Parámetros totales | 83,1 M (36,3 M generador, 46,7 M discriminador) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto por fonemas, sin ventana declarada) |
| Tipos de cuantización | no disponible (checkpoints en PyTorch fp16/pickle) |
| Idiomas soportados | inglés (fonemas eSpeak NG `en-us`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pth` (pickle), más `config.json` |

## Arquitectura y entrenamiento

VITS es una arquitectura TTS condicional end-to-end que combina un codificador de texto, un prior normalizado con muestreo variacional, un decodificador de audio y un discriminador adversarial, generando directamente la forma de onda sin vocoder independiente. En este caso el texto se transforma en fonemas con eSpeak NG 1.51 (`english_cleaners`, `en-us`) y el audio de salida tiene una frecuencia de muestreo de 22.050 Hz, con 80 bandas mel, FFT y ventana de 1024 y hop de 256.

El entrenamiento se realizó desde inicialización aleatoria sobre LJSpeech 1.1 (12.969 clips de entrenamiento y 131 de evaluación), con batch size 32, optimizador AdamW (learning rate 2e-4, betas 0.8 y 0.99, weight decay 0.01), decaimiento exponencial con gamma 0.999875 por epoch y precisión mixta fp16. El run duró 11 horas en una NVIDIA Tesla T4 de Kaggle y se detuvo en el paso 27.746 (≈68 epochs) por límite de tiempo, no por convergencia. En evaluación, la pérdida mel reconstrucción bajó de 35,39 en el paso 406 a 20,81 en el paso 24.360 y 21,30 en el paso 27.608; la pérdida total del generador pasó de 43,91 a 29,33 y 29,96 respectivamente.

## Capacidades

- Síntesis de voz en inglés a partir de texto, en un solo hablante.
- Generación directa de forma de onda a 22.050 Hz sin vocoder externo.
- Fonemización automática mediante eSpeak NG (`en-us`).
- Muestreo con semilla aleatoria configurable (las muestras publicadas usan la misma semilla y ajustes por defecto).
- No dispone de tool calling, capacidades de agente, visión, audio de entrada ni razonamiento multi-paso.
- No es multilingüe: únicamente inglés.

## Casos de uso

- Audiolibros y narración de contenidos en inglés: el modelo convierte párrafos en audio 22.050 Hz; para textos largos conviene dividir en frases por la ausencia de ventana de contexto declarada.
- Generación de avisos y locuciones para aplicaciones: integración vía Coqui TTS (`tts_to_file`) para producir mensajes cortos en inglés en pipelines de software.
- Prototipado de asistentes de voz: útil como voz base para pruebas de interacción por voz antes de sustituirla por una solución comercial.
- Investigación y docencia en TTS: el repositorio incluye notebook, logs de TensorBoard, muestras comparativas y checkpoints con estado del optimizador, lo que facilita reproducir y continuar el entrenamiento.
- Evaluación comparativa de checkpoints: las muestras y transcripciones con `whisper-base.en` permiten medir inteligibilidad y comparar `best` frente a `latest` en tareas de control de calidad.
- Automatización de pruebas de accesibilidad: generar audio de prueba en inglés para validar lectores de pantalla o sistemas de reconocimiento de voz en entornos de desarrollo.
- Benchmark interno de voces: servir como línea base de un solo hablante frente a modelos VITS más entrenados en tareas de comparación de calidad percibida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La evaluación disponible se limita a pérdidas de entrenamiento/validación y a una comprobación aproximada de inteligibilidad transcribiendo 12 muestras con `whisper-base.en`:

| Checkpoint | Palabras erróneas | Frases con errores |
|---|---|---|
| Best (paso 24.360) | 4 de 61 (7 %) | errores como «below, this is my own...» y «of your voice, not an apple» |
| Latest (paso 27.746) | 3 de 61 (5 %) | error como «below is his my own...» |

El propio autor advierte que la diferencia de una palabra es demasiado pequeña para concluir qué checkpoint es mejor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo fue entrenado en una NVIDIA Tesla T4, lo que indica que la inferencia cabe holgadamente en GPUs de 16 GB o menos. Con 36,3 M parámetros de generador, la inferencia en fp16 debería ocupar menos de 1 GB de VRAM, aunque no se ha publicado una medición directa.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (la referencia de entrenamiento es Tesla T4); también admite CPU, según el código de ejemplo (`cuda` si está disponible, `cpu` en caso contrario).
- ¿Cabe en GPU de consumo? Sí, previsiblemente en cualquier GPU de consumo con CUDA (p. ej. RTX 3060 o superiores), aunque no se aportan medidas específicas.
- Opciones de despliegue: Coqui TTS (`TTS.api.TTS`), con soporte de `hf_hub_download` para cargar checkpoints; no hay soporte declarado de vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM).
- Latencia y throughput: no disponible.
- Software necesario: eSpeak NG (1.51 en entrenamiento) y `coqui-tts[codec]`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shabin/vits-ljspeech | 83,1 M (36,3 M generador) | no disponible | pérdida generador 29,33 (best); 4/61 palabras erróneas en transcripción | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| VITS (paper, Kim et al., 2021) | no disponible en la información | no disponible | no disponible | no disponible | arXiv 2106.06103 |
| Otros modelos Coqui TTS / LJSpeech | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Modelo experimental y no convergido: el entrenamiento se detuvo por límite de tiempo (paso 27.746, ≈68 epochs) y el autor indica que puede mejorar con más entrenamiento.
- Un solo hablante y solo inglés: no admite cambio de voz ni otros idiomas.
- Inteligibilidad imperfecta: un 5–7 % de palabras erróneas en la comprobación con `whisper-base.en` sobre 12 muestras, con errores como «below» por «hello» o «apple» por «echo».
- Riesgo de artefactos y pronunciación incorrecta en textos fuera del dominio de LJSpeech (por ejemplo, nombres propios o terminología técnica).
- La métrica de evaluación disponible es pérdida mel/KL/duration; no hay MOS ni métricas perceptuales publicadas.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un modelo experimental no se garantiza calidad de producción.
- Los checkpoints están en formato pickle de PyTorch (`torch.load`), con riesgos de seguridad habituales de este formato si se cargan archivos de fuentes no confiables.
- Requiere eSpeak NG instalado para la fonemización; sin él la inferencia falla.
- El repositorio pesa 2,1 GB principalmente por los checkpoints con estado del optimizador y discriminador (≈1 GB cada uno), innecesario para inferencia.
- Descargas y likes en Hugging Face: 0, lo que sugiere ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Shabin/vits-ljspeech
- Repositorio GitHub del autor (notebook, logs y métricas): https://github.com/Shabin2003/vits-ljspeech
- Paper VITS: https://arxiv.org/abs/2106.06103
- Dataset LJSpeech: https://keithito.com/LJ-Speech-Dataset/
- Coqui TTS: https://github.com/idiap/coqui-ai-TTS
- eSpeak NG: https://github.com/espeak-ng/espeak-ng
- Whisper (usado en la evaluación): https://huggingface.co/openai/whisper-base.en
