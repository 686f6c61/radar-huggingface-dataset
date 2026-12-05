# Netra-Lab/karna-base

## Resumen

karna-base es un modelo de reconocimiento automático del habla (ASR) especializado en jemer (khmer) e inglés, desarrollado por Netra-Lab. Se trata de un modelo CTC de 71,26 millones de parámetros que parte de facebook/omniASR-CTC-300M, cuyo encoder ha sido podado estructuralmente hasta una dispersión aproximada del 80 %. La propuesta central es el reconocimiento "nativo de streaming": el modelo codifica cada fragmento de audio (entre 160 ms y 1,28 s, con 640 ms por defecto) contra una caché acotada, de modo que el texto se estabiliza unos 0,46 s después de ser pronunciado, nunca se reescribe y el coste por fragmento se mantiene constante independientemente de la duración de la emisión.

El mismo conjunto de pesos funciona en modo offline con contexto completo, alcanzando un 1,7 % de CER en el conjunto DDD y un 10,0 % de WER en LibriSpeech test-clean. Esto lo convierte en una opción poco habitual: un modelo pequeño que cubre tanto dictado por lotes como subtitulado en vivo sin necesidad de dos artefactos distintos.

Es relevante ahora porque el jemer es un idioma con recursos limitados y pocos modelos ASR abiertos de calidad, y porque la inferencia se ejecuta sobre ONNX Runtime en CPU sin PyTorch, lo que reduce el coste de despliegue. La licencia es Apache 2.0, aunque el autor advierte de que dos de los corpus de entrenamiento tienen términos no resueltos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer CTC (encoder podado estructuralmente de omniASR-CTC-300M) |
| Parámetros totales | 71.261.424 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | contexto izquierdo ilimitado; fragmentos de 160 ms a 1,28 s (640 ms por defecto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | jemer (km), inglés (en) |
| Licencia | Apache 2.0 (con salvedades sobre corpus de entrenamiento) |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un CTC sobre un encoder transformer derivado de Omnilingual ASR `omniASR_CTC_300M`, al que se ha aplicado poda estructural hasta dejar aproximadamente un 80 % de dispersión en el encoder, reduciendo el tamaño hasta los 71 M de parámetros. El entrenamiento emplea "dynamic chunk training", de forma que un único conjunto de pesos aprende a operar tanto con contexto completo como con ventanas de 160, 320, 640 o 1.280 ms. El contexto izquierdo es ilimitado en modo chunk, aunque limitarlo a 2,56 s cuesta alrededor de un 7 % relativo de error y mantiene el estado constante.

Los datos de entrenamiento suman unas 2.200 horas de audio en jemer e inglés con aumentación de ruido, reverberación y condiciones telefónicas. La mezcla incluye corpus como Digital-Divide-Data/khmer-speech-dataset, google/fleurs, openslr/librispeech_asr, NTQAI/nxkmer-tts-450, rinabuoy/khm-asr-open, seanghay/khmer_grkpp_speech, sengtha/iany-khmer-voice, seanghay/km-speech-corpus y OpenSLR. No se menciona RLHF ni DPO (es un modelo CTC supervisado, no generativo). La innovación destacable es la decodificación por fragmentos con caché acotada que garantiza texto estable y coste plano por fragmento.

## Capacidades

- Reconocimiento de voz en jemer e inglés, tanto en modo offline (archivo completo) como en streaming nativo.
- Decodificación CTC codiciosa sin modelo de lenguaje, con opción de beam search y LM de caracteres en modo rescoring.
- Streaming con latencia configurable: el tamaño de fragmento actúa como control de latencia (160 ms a 1,28 s).
- Texto que nunca se reescribe en modo streaming nativo (0 caracteres reescritos por carácter final).
- Modo `final="rescore"`: redecodifica cada enunciado cerrado con contexto completo para mayor precisión.
- Normalización de entrada adaptativa ante cambios de nivel (`norm_tau_s`).
- Ejecución en CPU sobre ONNX Runtime sin dependencia de PyTorch.
- No soporta tool calling, agentes ni visión: es un modelo puramente ASR.

## Casos de uso

- Subtitulado en vivo de emisiones en jemer: el streaming nativo con fragmentos de 640 ms produce texto estable con 0,46 s de retardo, adecuado para retransmisiones donde no se puede reescribir lo ya mostrado.
- Transcripción por lotes de archivos de audio: con contexto completo alcanza 1,7 % de CER en DDD, apropiado para archivos de archivo, actas o entrevistas.
- Atención al cliente telefónica: el modelo está entrenado con aumentación telefónica y reverberación, y su bajo coste de CPU (0,043 s de cómputo por segundo de audio) permite desplegarlo en servidores sin GPU.
- Sistemas de dictado y accesibilidad en jemer: la ejecución en CPU sin PyTorch facilita integrarlo en aplicaciones de escritorio o móviles mediante ONNX Runtime.
- Búsqueda y análisis de contenido audiovisual en inglés y jemer: transcripción de grandes volúmenes con coste plano por fragmento, útil para indexar archivos de audio.
- Asistentes de voz embebidos: el paquete `netra-karna` y la imagen Docker permiten desplegar el modelo como servicio (`karna serve`) con endpoint de streaming `/v1/stream`.
- Investigación en ASR de bajos recursos: punto de partida podado y abierto para experimentar con jemer, con pesos en safetensors y ONNX.

## Benchmarks y rendimiento

Resultados de karna-base (71 M), CTC codicioso sin LM, en % (menor es mejor):

| Conjunto de test | Métrica | Contexto completo | 1.280 ms | 640 ms | 320 ms | 160 ms |
|---|---|---:|---:|---:|---:|---:|
| DDD | CER | 1,7 | 1,8 | 2,0 | 2,4 | 3,0 |
| FLEURS-km | CER | 10,7 | 12,2 | 13,2 | 14,9 | 17,4 |
| km-speech-corpus | CER | 18,3 | 18,9 | 18,4 | 19,3 | 22,4 |
| iany | CER | 9,0 | 8,9 | 11,1 | 12,8 | 15,6 |
| OpenSLR 42 | CER | 6,6 | 5,9 | 7,1 | 8,8 | 10,5 |
| khm-asr-open | CER | 11,2 | 12,8 | 13,9 | 15,3 | 17,8 |
| grkpp | CER | 5,7 | 6,2 | 7,5 | 8,1 | 9,4 |
| nxkmer | CER | 6,3 | 4,7 | 5,0 | 5,7 | 7,2 |
| FLEURS-en | WER | 26,7 | 31,2 | 34,4 | 38,6 | 44,8 |
| LibriSpeech test-clean | WER | 10,0 | 11,8 | 13,7 | 16,8 | 21,4 |
| LibriSpeech test-other | WER | 21,6 | 25,4 | 28,3 | 32,8 | 38,8 |

Benchmark de streaming simulado (sesiones de 10 minutos, CPU 4 hilos):

| Modo | FLEURS-km limpio CER | ruido | lejano | LibriSpeech test-other limpio WER | Retardo estabilizado | Reescritos | Cómputo CPU por s de audio |
|---|---:|---:|---:|---:|---:|---:|---:|
| Streaming nativo (640 ms) | 12,8 | 24,8 | 39,9 | 30,2 | 0,46 s | 0 | 0,043 s |
| Nativo + rescoring por enunciado | 11,4 | 21,3 | 37,1 | 23,8 | 4,5 s | 0,8 | 0,079 s |
| + beam search y LM de caracteres | 10,3 | 18,4 | 34,4 | 17,3 | 4,4 s | 0,8 | 0,085 s |

karna-large (217 M, solo offline, codicioso): DDD 1,33 % CER, FLEURS-km 10,20 % CER, LibriSpeech test-clean 5,44 % WER.

## Requisitos de hardware

- VRAM estimada: el modelo es de 71 M de parámetros (repo de 1,8 GB incluyendo ONNX y safetensors); en fp32 ocupa aproximadamente 285 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060 o superior) sobra para inferencia.
- Cabe en GPU consumer: sí, en todas; también en CPU de 4 hilos con 0,043 s de cómputo por segundo de audio en streaming nativo.
- Opciones de despliegue: ONNX Runtime mediante el paquete `netra-karna` (`pip install "netra-karna[cpu]"`), servidor `karna serve` con endpoint `/v1/stream`, e imagen Docker (que aún no incluye streaming nativo).
- Latencia: 0,46 s de retardo estabilizado en streaming nativo a 640 ms; throughput de 0,043 s de CPU por segundo de audio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / modo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| karna-base | 71 M | streaming nativo + offline, chunks 160 ms–1,28 s | km, en | Apache 2.0 (con salvedades) | HF, PyPI, Docker |
| karna-large | 217 M | solo offline | km, en | no disponible | HF |
| facebook/omniASR-CTC-300M (base) | 300 M | offline | multilingüe | no disponible | HF |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada para establecer una comparación cuantitativa directa.

## Limitaciones y advertencias

- El inglés es claramente más débil que el jemer: 26,7 % WER en FLEURS-en y 10,0 % en LibriSpeech test-clean, con degradación notable en streaming (13,7 % a 640 ms).
- El rendimiento en condiciones de ruido y campo lejano cae con fuerza: 24,8 % CER en ruido y 39,9 % en lejano sobre FLEURS-km.
- Algunos conjuntos de test son in-domain (sus splits de entrenamiento están en la mezcla), por lo que las cifras pueden ser optimistas.
- Licencia: dos corpus de entrenamiento tienen términos no resueltos (khm-asr-open sin licencia declarada y grkpp solo para investigación); el autor advierte de que se usaron bajo riesgo de los mantenedores y recomienda verificar antes de uso comercial.
- Riesgo de alucinación: al ser un modelo CTC no generativo, el riesgo es menor, pero puede producir errores de segmentación y confusiones en audio degradado.
- Solo cubre jemer e inglés; no hay soporte multilingüe general.
- La imagen Docker no incluye todavía el streaming nativo.
- El modo rescoring reescribe líneas al cerrar el enunciado (0,8 caracteres reescritos por carácter final), lo que puede no ser aceptable en todos los flujos.

## Enlaces

- Hugging Face: https://huggingface.co/Netra-Lab/karna-base
- GitHub: https://github.com/netra-ai-lab/Karna
- PyPI: https://pypi.org/project/netra-karna/
- Imagen Docker: https://github.com/netra-ai-lab/Karna/pkgs/container/karna
- karna-large: https://huggingface.co/Netra-Lab/karna-large
- Modelo base: https://huggingface.co/facebook/omniASR-CTC-300M
