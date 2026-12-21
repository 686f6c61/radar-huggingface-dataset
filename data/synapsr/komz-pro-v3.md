# Synapsr/komz-pro-v3

## Resumen

Komz Pro v0.3 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón (`br`) con soporte secundario de francés, desarrollado por Synapsr. Se construye sobre el checkpoint `nvidia/parakeet-tdt-0.6b-v3` (arquitectura Parakeet-TDT de 627 millones de parámetros, combinación de FastConformer y un transducer Token-and-Duration) y se distribuye empaquetado para `sherpa-onnx` en formato ONNX, con un tamaño de 670,6 MB en cuantización INT8.

El modelo resuelve un problema concreto: la transcripción de audio en bretón, un idioma de bajos recursos con escasa cobertura en sistemas ASR comerciales. Fue entrenado con 544,7 horas de audio curado (452 h de radio en bretón de seis emisoras mediante consenso de doble arquitectura, 29,2 h de bretón Gold anotado por humanos y 14,2 h de radio en francés) en un esquema de entrenamiento en dos etapas.

Es relevante ahora porque el autor lo marca explícitamente como versión heredada (legacy) y recomienda migrar a `Synapsr/komz-pro-v1` o a la familia v0.4, que reportan mejoras sustanciales en WER y velocidad. Aun así, el repositorio se mantiene por reproducibilidad y como referencia histórica de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA Parakeet-TDT (FastConformer + Token-and-Duration Transducer) |
| Parametros totales | 627M |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible (entrada de audio a 16 kHz mono PCM, `feature_dim=128`) |
| Tipos de cuantizacion | INT8 (ONNX, 670,6 MB) y BF16 (checkpoint NeMo) |
| Idiomas soportados | Bretón (`br`) y francés (`fr`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (para `sherpa-onnx`) y NeMo (`.nemo`) |

Datos adicionales: tokenizador SentencePiece multilingüe de 8.192 tokens (25 idiomas europeos más bretón), modelo base `nvidia/parakeet-tdt-0.6b-v3`, tamaño del repositorio 3,9 GB, biblioteca `sherpa-onnx`, pipeline `automatic-speech-recognition`.

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Parakeet-TDT de NVIDIA: un codificador FastConformer seguido de un transducer Token-and-Duration (TDT), que predice conjuntamente tokens y duraciones, lo que permite decodificación no autorregresiva por bloques y reduce el número de pasos de decodificación. El checkpoint base es `nvidia/parakeet-tdt-0.6b-v3`, con 627 millones de parámetros y un vocabulario de 8.192 tokens SentencePiece que cubre 25 idiomas europeos más bretón.

El entrenamiento se realizó en dos etapas sobre 544,7 horas de audio: 452 horas de radio en bretón de seis emisoras etiquetadas mediante consenso de doble arquitectura, 29,2 horas de bretón Gold anotado por humanos y 14,2 horas de radio en francés. La model card no detalla el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO (no aplicables de forma habitual en ASR). Se destaca que el modelo no presenta bucles de repetición en BF16, un problema frecuente en modelos ASR con decodificación autorregresiva.

## Capacidades

- Transcripción de voz a texto (ASR) en bretón y francés, con entrada de audio a 16 kHz mono PCM.
- Manejo de audio de radio real (condiciones de emisión, ruido de fondo y variabilidad de locutores) gracias al corpus de entrenamiento de seis emisoras.
- Código de cambio de idioma (code-switching) bretón-francés, según la model card.
- Decodificación TDT sin bucles de repetición en BF16.
- Ejecución en CPU mediante `sherpa-onnx` (25,2× tiempo real en INT8 con 4 hilos) y en GPU (539,8× tiempo real en BF16).
- No dispone de capacidades de generación de texto, razonamiento, tool calling, agentes, visión ni audio generativo: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de emisiones de radio en bretón: el modelo se entrenó con 452 horas de radio de seis emisoras, por lo que es adecuado para archivar y buscar contenido de radios bretonas con un rendimiento de 21,11 % WER en BF16 sobre el conjunto Selaou Gold Radio.
- Subtitulado y accesibilidad de contenido audiovisual en bretón: permite generar subtítulos automáticos para vídeos y programas en bretón, con la ventaja de que el modelo INT8 cabe en 670,6 MB y puede desplegarse en servidores modestos.
- Aplicaciones móviles y de escritorio sin conexión: el paquete `sherpa-onnx` en INT8 permite integrar transcripción local en dispositivos con CPU, a 25,2× tiempo real con 4 hilos, sin depender de servicios en la nube.
- Investigación lingüística y corpus orales: la salida de transcripciones con marcas de tiempo (según el formato de salida de `sherpa-onnx`) facilita la anotación de corpus de bretón para estudios fonéticos y sociolingüísticos.
- Asistentes de voz para hablantes de bretón: el modelo puede servir como componente ASR en un pipeline de asistente por voz, con detección de cambio de idioma bretón-francés para usuarios bilingües.
- Evaluación comparativa de ASR de bajos recursos: al estar publicado con benchmarks sobre tres conjuntos de test estrictamente retenidos (Selaou Gold, Public Gold Dev y Common Voice 22), sirve como línea base reproducible para comparar futuros modelos de bretón.
- Transcripción de reuniones y entrevistas bilingües: con soporte de francés y bretón, puede transcribir conversaciones mixtas en contextos administrativos o asociativos de Bretaña.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre tres conjuntos de test sin solapamiento de hablantes ni episodios con el entrenamiento:

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Pro v0.3 (CPU INT8) | 670,6 MB | 25,2× RT CPU (4 hilos) | 23,69 % / 12,02 % | 54,26 % / 29,78 % | 35,97 % / 17,11 % | 0 |
| Komz Pro v0.3 (GPU BF16) | NeMo | 539,8× RT GPU | 21,11 % / 10,47 % | 47,14 % / 24,14 % | 26,33 % / 10,74 % | 0 |
| `Synapsr/bretagne-whisper-ct2` (referencia) | 1.620 MB | 2,6× CPU / 54,9× GPU | 15,10 % / 8,51 % | 52,21 % / 29,79 % | 17,14 % / 11,79 % | 1 |

Notas del autor: la cuantización INT8 degrada la precisión del joiner TDT de 8.192 tokens (21,11 % → 23,69 % en Selaou); para CPU y móvil recomienda `Synapsr/komz-mini-v0.3`, y para GPU BF16 el checkpoint NeMo incluido. El modelo también reporta una mejora de -5,49 puntos en Selaou y -18,79 puntos en Common Voice 22 respecto a Komz Pro v0.2.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete INT8 ocupa 670,6 MB y puede ejecutarse en CPU; en GPU BF16 el checkpoint NeMo requiere aproximadamente 1,3-2 GB de VRAM (estimación a partir de 627M parámetros en BF16, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 2 GB de VRAM para BF16; el autor reporta 539,8× tiempo real en GPU sin especificar el modelo exacto.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores para BF16; en CPU funciona sin GPU.
- Opciones de despliegue: `sherpa-onnx` (principal, con paquete INT8 listo para usar), NeMo (checkpoint `.nemo` para GPU BF16). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR de este tipo.
- Latencia y throughput: 25,2× tiempo real en CPU INT8 con 4 hilos y 539,8× tiempo real en GPU BF16, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (Selaou WER) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Komz Pro v0.3 (BF16) | 627M | Audio 16 kHz mono | 21,11 % | CC-BY-4.0 | Hugging Face, `sherpa-onnx` y NeMo |
| `Synapsr/bretagne-whisper-ct2` | No disponible (1.620 MB en disco) | Audio 16 kHz mono | 15,10 % | No disponible en la informacion | Hugging Face |
| `Synapsr/komz-pro-v1` | No disponible | Audio 16 kHz mono | 16,11 % (según el aviso de la model card) | No disponible en la informacion | Hugging Face |
| `Synapsr/komz-pro-v0.4` | 627M (Parakeet-TDT BPE-2048) | Audio 16 kHz mono | No disponible en la informacion | No disponible en la informacion | Hugging Face |

Comparativa cualitativa: frente a `bretagne-whisper-ct2`, Komz Pro v0.3 obtiene peor WER en Selaou (21,11 % frente a 15,10 %) pero mejor CER en Public Gold Dev (24,14 % frente a 29,79 %) y mejor WER en Common Voice 22 en BF16 (26,33 % frente a 17,14 % en contra, es decir, peor en CV22). La ventaja de Komz Pro v0.3 es la ausencia de bucles de repetición y un tamaño de paquete INT8 mucho menor (670,6 MB frente a 1.620 MB). Las versiones posteriores de la familia Komz reportan mejoras adicionales: `komz-pro-v1` con 16,11 % en Selaou y `komz-pro-v0.4` descrito como el mejor modelo no-Whisper de la familia.

## Limitaciones y advertencias

- Versión heredada: el autor indica explícitamente que v0.3 no es la última versión y recomienda `Synapsr/komz-pro-v1` o la familia v0.4 para proyectos nuevos; el repositorio se conserva solo por reproducibilidad.
- La cuantización INT8 degrada la precisión del joiner TDT de 8.192 tokens (de 21,11 % a 23,69 % WER en Selaou); para CPU y móvil el autor sugiere usar `komz-mini-v0.3`.
- El WER en Public Gold Dev es alto (47,14 % en BF16 y 54,26 % en INT8), lo que indica un rendimiento limitado en audio fuera del dominio de radio.
- El rendimiento en Common Voice 22 (26,33 % WER en BF16) es sustancialmente peor que el de `bretagne-whisper-ct2` (17,14 %), por lo que no es la mejor opción para audio de hablantes no radiofónicos.
- Los benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); no hay validación independiente publicada en la información disponible.
- Solo cubre bretón y francés; no es multilingüe más allá de esos dos idiomas en la práctica, pese a que el tokenizador base cubra 25 idiomas europeos.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero es necesario citar al autor y la licencia en productos derivados.
- Riesgo de alucinación y errores de transcripción en audio ruidoso o con acentos no representados en el corpus de entrenamiento; no se han publicado análisis de sesgos por género, edad o dialecto.
- No dispone de puntuación ni mayúsculas garantizadas (no se menciona en la model card), lo que puede requerir postprocesado en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-pro-v3
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Versión recomendada (aviso de la model card): https://huggingface.co/Synapsr/komz-pro-v1
- Versión Komz Mini v0.4: https://huggingface.co/Synapsr/komz-mini-v0.4
- Versión Komz Pro v0.4: https://huggingface.co/Synapsr/komz-pro-v0.4
- Versión Komz Max v0.4: https://huggingface.co/Synapsr/komz-max-v0.4
- Versión Komz Mini v0.3: https://huggingface.co/Synapsr/komz-mini-v0.3
- Colección Komz — Breton Speech-to-Text: https://huggingface.co/collections/Synapsr/komz-breton-speech-to-text-6b12d00fc342c49b1d325f03
- Sitio del proyecto Komz: https://komz.synapsr.io
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo de referencia `bretagne-whisper-ct2`: https://huggingface.co/Synapsr/bretagne-whisper-ct2
- Dataset Common Voice 22.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_22_0
