# Synapsr/komz-pro-v2

## Resumen

Komz Pro v0.2 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón (`br`), con soporte secundario de francés (`fr`), desarrollado por Synapsr. Está construido a partir del checkpoint NVIDIA Parakeet-TDT de 0,6b parámetros (`nvidia/parakeet-tdt-0.6b-v3`) y se distribuye en formato ONNX listo para usar con el runtime `sherpa-onnx` en móvil, escritorio y servidor CPU.

El modelo resuelve la transcripción de audio en bretón, un idioma de bajos recursos con poca cobertura en los sistemas ASR comerciales. El paquete INT8 ocupa 670,6 MB y funciona a unas 18,8 veces el tiempo real en CPU con 4 hilos, lo que permite integrarlo en aplicaciones sin GPU. El entrenamiento se realizó sobre 208 horas de audio (167 h de radio bretona de 4 emisoras, 29,2 h de bretón Gold humano y 12 h de radio francesa).

Esta versión está marcada por el autor como legacy y archivada por reproducibilidad: la familia recomienda `Synapsr/komz-pro-v0.3` o `Synapsr/komz-pro-v1` para proyectos nuevos, con mejoras sustanciales de WER.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA Parakeet-TDT (transducer TDT, encoder-decoder-joiner) |
| Parametros totales | 627 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz mono PCM, `feature_dim=128`) |
| Tipos de cuantizacion | INT8 (paquete sherpa-onnx de 670,6 MB) y BF16 (checkpoint NeMo) |
| Idiomas soportados | bretón (`br`) y francés (`fr`); tokenizador multilingüe de 25 lenguas europeas + bretón (8.192 tokens SentencePiece) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`, `tokens.txt`, `config.json`); también checkpoint NeMo en BF16 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Parakeet-TDT de NVIDIA, un transducer de tipo Token-and-Duration Transducer (TDT) con 627 millones de parámetros, derivado de `nvidia/parakeet-tdt-0.6b-v3`. El tokenizador es un SentencePiece de 8.192 tokens que cubre 25 lenguas europeas más bretón. La entrada de audio es PCM mono a 16 kHz con `feature_dim=128`.

El ajuste se realizó sobre 208 horas de audio: 167 horas de radio bretona procedente de 4 emisoras, 29,2 horas de bretón Gold anotado por humanos y 12 horas de radio francesa. La model card no detalla la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. La evaluación se hizo con tres conjuntos de test de bretón estrictamente separados, sin solapamiento de hablantes ni episodios con el entrenamiento.

## Capacidades

- Transcripción de voz a texto en bretón con soporte de francés y cambios de código entre ambos idiomas.
- Reconocimiento offline sobre audio de 16 kHz mono PCM mediante `sherpa-onnx`.
- Ejecución en CPU con cuantización INT8 (18,8× tiempo real con 4 hilos) y en GPU con BF16 (234,6× tiempo real).
- Cero bucles de repetición en las pruebas declaradas por el autor.
- Robustez frente a silencio y música: 100 % de aprobado en los tests de estrés con Silero VAD (sin alucinaciones).
- Prueba de estrés de code-switching francés sobre 20 clips de radio: 11,66 % WER.
- No dispone de capacidades de generación de texto, razonamiento, visión, tool calling ni agentes: es exclusivamente un modelo ASR.

## Casos de uso

- Subtitulado de emisiones de radio y televisión en bretón: el modelo transcribe audio de 16 kHz en CPU a 18,8× tiempo real, suficiente para procesar un programa de una hora en unos pocos minutos en un servidor sin GPU.
- Aplicaciones móviles de transcripción offline: el paquete INT8 de 670,6 MB y el runtime `sherpa-onnx` permiten integrar ASR en iOS y Android sin conexión a servicios en la nube.
- Archivado y búsqueda de fondos radiofónicos bretones: la salida de transcripción permite indexar grabaciones históricas de las 4 emisoras usadas en el entrenamiento y hacerlas consultables por texto.
- Accesibilidad para hablantes de bretón: generación de subtítulos en directo o diferidos para contenidos en bretón, con soporte de fragmentos en francés gracias al code-switching.
- Investigación lingüística y corpus: transcripción automática de entrevistas y grabaciones de campo en bretón para construir corpus anotados, con la advertencia de que el WER en Common Voice 22 es del 45,12 %.
- Evaluación comparativa de sistemas ASR para lenguas de bajos recursos: el modelo sirve como referencia reproducible (versión archivada) en experimentos sobre bretón frente a Whisper u otros sistemas.
- Transcripción de reuniones o audio mixto bretón-francés: el 11,66 % de WER en el test de code-switching lo hace utilizable en entornos bilingües, aunque con revisión humana recomendada.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER) | Public Gold Dev (WER) | Common Voice 22 Test (WER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Pro v0.2 (CPU INT8) | 670,6 MB | 18,8× RT CPU (4 hilos) | 29,48 % | 56,32 % | 45,12 % | 0 |
| Komz Pro v0.2 (GPU BF16) | NeMo | 234,6× RT GPU | 26,60 % | no disponible | no disponible | 0 |
| `Synapsr/bretagne-whisper-ct2` (referencia) | 1.620 MB | 2,6× CPU / 54,9× GPU | 15,10 % | 52,21 % | 17,14 % | 1 |

Otros resultados declarados: 11,66 % WER en el test de code-switching francés (20 clips de radio) y 100 % de aprobado en tests de silencio y música con Silero VAD.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete INT8 de 670,6 MB cabe en CPU y en cualquier GPU con más de ~1 GB de memoria libre. El checkpoint BF16 NeMo requiere más memoria, no cuantificada en la model card.
- GPU recomendadas: no se especifican modelos concretos; el autor reporta 234,6× tiempo real en GPU con BF16 y 18,8× en CPU con 4 hilos.
- Cabe en GPU de consumo: sí, dado el tamaño del paquete INT8; no se indican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: `sherpa-onnx` (móvil, escritorio y servidor CPU) con los ficheros `encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`, `tokens.txt` y `config.json`; checkpoint NeMo para inferencia en GPU.
- Latencia y throughput: 18,8× tiempo real en CPU (4 hilos, INT8) y 234,6× tiempo real en GPU (BF16); el modelo de referencia Whisper reporta 2,6× CPU y 54,9× GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | WER Selaou | WER CV22 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Komz Pro v0.2 | 627 M | Audio 16 kHz, `feature_dim=128` | 29,48 % (INT8) / 26,60 % (BF16) | 45,12 % | CC-BY-4.0 | Hugging Face, sherpa-onnx |
| `Synapsr/bretagne-whisper-ct2` | no disponible (1.620 MB) | Audio Whisper | 15,10 % | 17,14 % | no disponible | Hugging Face |
| `Synapsr/komz-pro-v0.3` | 627 M (Parakeet-TDT) | Audio 16 kHz | -5,49 pts respecto a v0.2 | -18,79 pts respecto a v0.2 | no disponible | Hugging Face |
| `Synapsr/komz-pro-v1` | no disponible | Audio 16 kHz | 16,11 % | no disponible (Vannetais 12,73 %, Public Gold 40,41 %) | no disponible | Hugging Face |

El modelo de referencia Whisper obtiene mejor WER en Selaou y Common Voice, pero es más pesado (1.620 MB) y mucho más lento en CPU (2,6× frente a 18,8×). Las versiones posteriores de Komz Pro mejoran el WER de forma significativa.

## Limitaciones y advertencias

- Versión legacy: el autor recomienda `Synapsr/komz-pro-v0.3` o `Synapsr/komz-pro-v1` para proyectos nuevos; v0.2 se mantiene solo por reproducibilidad.
- WER elevado en Common Voice 22 (45,12 %) y en Public Gold Dev (56,32 %), lo que limita su uso en audio fuera del dominio radiofónico.
- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento está dominado por radio bretona (167 de 208 horas), lo que puede degradar el rendimiento en otros acentos o registros.
- Riesgo de alucinación: el autor reporta 0 bucles de repetición y 100 % de aprobado en tests de silencio y música con Silero VAD, pero no hay verificación independiente.
- Limitaciones de idioma: solo bretón y francés; el tokenizador cubre 25 lenguas europeas, pero no se declara rendimiento en otras.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; debe respetarse la atribución al autor y al modelo base NVIDIA Parakeet-TDT.
- Caveat de producción: los benchmarks están declarados por el autor y marcados como no verificados; conviene validar con datos propios antes de desplegar.
- No se especifican requisitos de memoria para el checkpoint BF16 NeMo ni el hardware mínimo exacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-pro-v2
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Versión recomendada v1: https://huggingface.co/Synapsr/komz-pro-v1
- Versión recomendada v0.3: https://huggingface.co/Synapsr/komz-pro-v0.3
- Komz Mini v0.3: https://huggingface.co/Synapsr/komz-mini-v0.3
- Colección Komz: https://huggingface.co/collections/Synapsr/komz-breton-speech-to-text-6b12d00fc342c49b1d325f03
- Sitio del proyecto: https://komz.synapsr.io
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo de referencia Whisper: https://huggingface.co/Synapsr/bretagne-whisper-ct2
