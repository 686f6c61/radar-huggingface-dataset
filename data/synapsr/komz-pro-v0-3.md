# Synapsr/komz-pro-v0.3

## Resumen

Komz Pro v0.3 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón (`br`), con soporte secundario de francés (`fr`), desarrollado por Synapsr. Se trata de un ajuste fino del checkpoint NVIDIA Parakeet-TDT 0.6B v3, una arquitectura no-Whisper basada en FastConformer con decodificador Token-and-Duration Transducer (TDT) y 627 millones de parámetros. El modelo se distribuye empaquetado para `sherpa-onnx` en formato ONNX, con una versión INT8 de 670,6 MB pensada para despliegue en CPU y dispositivos móviles.

El problema que aborda es la falta de sistemas ASR de calidad para bretón, una lengua celta minorizada con recursos limitados. El autor entrenó el modelo sobre 544,7 horas de audio en bretón y bilingüe (452 h de radio bretona de seis emisoras con consenso dual-arquitectura, 29,2 h de oro humano y 14,2 h de radio francesa) en un esquema de entrenamiento en dos etapas.

Es relevante ahora porque el propio autor lo marca como versión legacy: recomienda `Synapsr/komz-pro-v1` (y la familia v0.4) para proyectos nuevos, y mantiene v0.3 únicamente por reproducibilidad y benchmarking histórico. Aun así, ofrece un rendimiento competitivo frente a alternativas Whisper en bretón, con cero bucles de repetición en BF16 y velocidades de 25,2× tiempo real en CPU y 539,8× en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA Parakeet-TDT (FastConformer + Token-and-Duration Transducer) |
| Parametros totales | 627 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR, ventana de audio dependiente del runtime) |
| Tipos de cuantizacion | INT8 (paquete sherpa-onnx de 670,6 MB), BF16 (checkpoint NeMo) |
| Idiomas soportados | Bretón (`br`), francés (`fr`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (sherpa-onnx), NeMo (`.nemo`) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/parakeet-tdt-0.6b-v3` y conserva su arquitectura Parakeet-TDT: un encoder FastConformer seguido de un decodificador Token-and-Duration Transducer, que predice conjuntamente tokens y duraciones, lo que reduce el número de pasos de decodificación frente a un CTC o un transducer clásico. El tokenizador es un SentencePiece multilingüe de 8.192 tokens que cubre 25 lenguas europeas más bretón. La entrada de audio es PCM mono a 16 kHz con `feature_dim=128`.

El ajuste se realizó sobre 544,7 horas de audio en bretón y bilingüe: 452 h procedentes de radio bretona de seis emisoras etiquetadas mediante consenso de dos arquitecturas, 29,2 h de transcripciones humanas de referencia (Gold Breton) y 14,2 h de radio francesa. El entrenamiento se estructuró en dos etapas. El autor advierte que el joiner TDT de 8.192 tokens pierde precisión bajo cuantización INT8 (el WER en Selaou pasa de 21,11 % a 23,69 %), por lo que recomienda BF16 en GPU y, para CPU o móvil, el modelo `komz-mini-v0.3` en lugar de esta versión.

## Capacidades

- Transcripción de voz a texto en bretón y francés, con entrada de audio PCM mono a 16 kHz.
- Token-and-Duration Transducer con cero bucles de repetición en BF16 según el autor.
- Manejo de audio de radio real (seis emisoras bretonas) y de habla bilingüe bretón-francés.
- Inferencia en CPU mediante `sherpa-onnx` (25,2× tiempo real con 4 hilos, INT8) y en GPU con NeMo BF16 (539,8× tiempo real).
- Empaquetado plug-and-play para aplicaciones y dispositivos móviles vía sherpa-onnx.
- No dispone de capacidades de generación de texto, razonamiento, código, visión ni tool calling: es un modelo ASR puro.

## Casos de uso

- Transcripción de archivos de radio bretona: el modelo se entrenó específicamente sobre 452 h de radio de seis emisoras, por lo que es adecuado para archivar y buscar contenido de emisoras bretonas con un WER de 21,11 % en BF16 sobre el conjunto Selaou.
- Subtitulado de vídeo en bretón: con 539,8× tiempo real en GPU BF16, se pueden procesar horas de material audiovisual en minutos, generando subtítulos en bretón para plataformas de contenido regional.
- Aplicaciones móviles de dictado en bretón: el paquete INT8 de 670,6 MB con sherpa-onnx permite integrar transcripción offline en dispositivos con CPU, a 25,2× tiempo real con 4 hilos.
- Documentación de patrimonio oral: transcripción de grabaciones de hablantes nativos para proyectos de preservación lingüística, aprovechando el soporte de bretón y francés en habla bilingüe.
- Atención al público bilingüe: transcripción de llamadas o mostradores donde el usuario alterna bretón y francés, con el tokenizador multilingüe de 8.192 tokens.
- Investigación en ASR de lenguas minorizadas: el modelo sirve como referencia reproducible (el autor lo mantiene por benchmarking histórico) para comparar enfoques no-Whisper frente a Whisper en bretón.
- Evaluación de pipelines ASR: al estar empaquetado en ONNX y sherpa-onnx, se puede desplegar como componente de un pipeline de reconocimiento en producción sin dependencias de GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre tres conjuntos de test estrictamente reservados, sin solapamiento de hablantes ni episodios con el entrenamiento:

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Pro v0.3 (CPU INT8) | 670,6 MB | 25,2× RT CPU (4t) | 23,69 % / 12,02 % | 54,26 % / 29,78 % | 35,97 % / 17,11 % | 0 |
| Komz Pro v0.3 (GPU BF16) | NeMo | 539,8× RT GPU | 21,11 % / 10,47 % | 47,14 % / 24,14 % | 26,33 % / 10,74 % | 0 |
| `Synapsr/bretagne-whisper-ct2` (ref.) | 1.620 MB | 2,6× CPU / 54,9× GPU | 15,10 % / 8,51 % | 52,21 % / 29,79 % | 17,14 % / 11,79 % | 1 |

El autor destaca que Komz Pro v0.3 obtiene el mejor CER en Public Gold entre los modelos v3 (24,14 % en BF16), 5,65 puntos por debajo de `bretagne-whisper-ct2` (29,79 %), y una mejora de 5,49 puntos en Selaou y 18,79 puntos en Common Voice 22 respecto a Komz Pro v0.2. En cambio, `bretagne-whisper-ct2` obtiene mejor WER en Selaou (15,10 % frente a 21,11 %) y en Common Voice 22 (17,14 % frente a 26,33 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El checkpoint BF16 en NeMo tiene 627 M de parámetros, lo que supone aproximadamente 1,3 GB de pesos en BF16 más memoria de activaciones; el paquete INT8 ocupa 670,6 MB en disco.
- GPU recomendadas: no especificadas por el autor. El modelo se evaluó en GPU con NeMo BF16 a 539,8× tiempo real; por tamaño, cabe en cualquier GPU con al menos 2-4 GB de VRAM (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, por el tamaño de 627 M de parámetros; el autor no detalla modelos concretos.
- Opciones de despliegue: `sherpa-onnx` (ONNX, CPU y móvil, INT8), NeMo (GPU, BF16 con el checkpoint `.nemo` incluido).
- Latencia y throughput: 25,2× tiempo real en CPU con 4 hilos (INT8) y 539,8× tiempo real en GPU (BF16), según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Selaou WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Komz Pro v0.3 | 627 M | No disponible | 21,11 % (BF16) / 23,69 % (INT8) | CC-BY-4.0 | Hugging Face, sherpa-onnx, NeMo |
| `Synapsr/bretagne-whisper-ct2` | No disponible (1.620 MB en disco) | No disponible | 15,10 % | No disponible en la informacion | Hugging Face |
| `Synapsr/komz-pro-v1` | No disponible | No disponible | 16,11 % (Selaou) | No disponible en la informacion | Hugging Face |
| `Synapsr/komz-pro-v0.4` | 627 M (Parakeet-TDT BPE-2048) | No disponible | No disponible en la informacion | No disponible en la informacion | Hugging Face |

El autor recomienda `komz-pro-v1` (Vannetais 12,73 %, Public Gold 40,41 %, Selaou 16,11 %, 65-85× RT CPU) y la familia v0.4 (`komz-mini-v0.4`, `komz-pro-v0.4`, `komz-max-v0.4`) para proyectos nuevos.

## Limitaciones y advertencias

- Versión legacy: el autor indica explícitamente que v0.3 no es la última release y recomienda `komz-pro-v1` o la familia v0.4 para producción.
- La cuantización INT8 degrada la precisión del joiner TDT (Selaou pasa de 21,11 % a 23,69 % de WER); para CPU o móvil el autor sugiere `komz-mini-v0.3`.
- El WER en Public Gold Dev es alto (47,14 % en BF16), lo que indica margen de mejora en ese dominio.
- Los resultados de benchmarks están declarados por el autor con `verified: false`; no han sido verificados de forma independiente.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el autor reporta cero bucles de repetición en BF16, pero no hay datos sobre alucinaciones en otros dominios.
- Limitaciones de idioma: solo bretón y francés; el tokenizador cubre 25 lenguas europeas, pero el ajuste se centró en bretón y francés.
- Licencia CC-BY-4.0: permite uso comercial con atribución; no hay restricciones adicionales indicadas.
- El repositorio ocupa 3,9 GB, aunque el paquete INT8 es de 670,6 MB.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/komz-pro-v0.3
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Versión recomendada: https://huggingface.co/Synapsr/komz-pro-v1
- Komz Mini v0.4: https://huggingface.co/Synapsr/komz-mini-v0.4
- Komz Pro v0.4: https://huggingface.co/Synapsr/komz-pro-v0.4
- Komz Max v0.4: https://huggingface.co/Synapsr/komz-max-v0.4
- Komz Mini v0.3: https://huggingface.co/Synapsr/komz-mini-v0.3
- Referencia Whisper: https://huggingface.co/Synapsr/bretagne-whisper-ct2
- Colección Komz: https://huggingface.co/collections/Synapsr/komz-breton-speech-to-text-6b12d00fc342c49b1d325f03
- Sitio del proyecto: https://komz.synapsr.io
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
