# qvac/TranscribePsy-250M-EU-sub

## Resumen

TranscribePsy-250M-EU-sub es un modelo de reconocimiento automático del habla (ASR) de 254 millones de parámetros desarrollado por qvac. Se trata de un destilado y ajuste fino del modelo NVIDIA Parakeet-TDT-0.6B-v3, optimizado para despliegue en dispositivo (on-device) y en el borde (edge). Cubre ocho lenguas europeas seleccionadas por el corpus Multilingual LibriSpeech (MLS): neerlandés, inglés, francés, alemán, italiano, polaco, portugués y español.

Su relevancia radica en la relación entre precisión y tamaño: concentra el mismo presupuesto de parámetros en menos lenguas que su hermano mayor TranscribePsy-250M-EU (25 lenguas), lo que le permite obtener un WER de 7,50 en el Open ASR Leaderboard y 5,87 en Multilingual LibriSpeech, superando a modelos tres y cuatro veces más grandes como Qwen3-ASR-0.6B, omniASR-CTC-1B-v2 y Whisper-Medium en MLS.

El modelo emplea una arquitectura FastConformer con decodificación transducer (TDT) y se distribuye bajo licencia Apache 2.0. Está disponible en formato PyTorch (NeMo), GGUF para el motor qvac-fabric-speech.cpp y Core ML para el Apple Neural Engine, lo que facilita su integración en aplicaciones móviles y sistemas embebidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador transducer (TDT) |
| Parámetros totales | 253.954.838 (254M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (GGUF); Core ML para Apple Neural Engine; pesos originales en safetensors |
| Idiomas soportados | nl, en, fr, de, it, pl, pt, es (8 lenguas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NeMo), GGUF (Q8_0), Core ML |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura FastConformer, una variante eficiente del Conformer que reduce el coste computacional mediante downsampling de las secuencias de entrada, combinada con un decodificador transducer TDT (Token-and-Duration Transducer). Esta combinación permite una decodificación no autorregresiva eficiente, adecuada para inferencia de baja latencia en dispositivos con recursos limitados.

Se trata de un ajuste fino (finetune) del modelo NVIDIA Parakeet-TDT-0.6B-v3, destilado y especializado en las ocho lenguas de MLS. La model card menciona el diseño de adaptadores enrutados por lengua (CAFE, descrito en el paper arXiv:2610.19134) como base técnica de la familia TranscribePsy, aunque no se detallan el número exacto de tokens de entrenamiento ni la composición completa del dataset. No se especifica si hubo RLHF o DPO; al tratarse de un modelo ASR, el entrenamiento se orienta a la minimización del error de transcripción (WER) sobre corpus de audio etiquetado.

## Capacidades

- Reconocimiento automático del habla multilingüe en ocho lenguas europeas.
- Transcripción de audio a texto con decodificación transducer TDT.
- Inferencia en dispositivo (on-device) y en el borde (edge) gracias a su tamaño reducido.
- Despliegue en Apple Neural Engine mediante Core ML.
- Despliegue en dispositivos móviles y embebidos mediante GGUF y el motor qvac-fabric-speech.cpp.
- Baja latencia de arranque en frío (252 ms) y factor de tiempo real de 0,052 en builds cuantizados de 8 bits.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción en tiempo real en aplicaciones móviles: con un factor de tiempo real de 0,052 y 305 MB en formato GGUF Q8_0, el modelo puede transcribir audio en directo en teléfonos de gama media sin conexión a la nube.
- Subtitulado automático de vídeo multilingüe: cubre las ocho lenguas de MLS, lo que permite generar subtítulos para contenido europeo en neerlandés, inglés, francés, alemán, italiano, polaco, portugués y español con un único modelo.
- Asistentes de voz integrados en el dispositivo: la latencia de arranque en frío de 252 ms y el pico de memoria de 534 MiB a 10 segundos de audio lo hacen apto para asistentes que deben responder con rapidez sin depender de servidores.
- Actas y notas de reuniones: transcripción de conversaciones multi-locutor en entornos corporativos europeos, con la ventaja de procesar el audio localmente y preservar la privacidad de los datos.
- Accesibilidad para personas con discapacidad auditiva: generación de transcripciones en tiempo real en aplicaciones de accesibilidad, donde el bajo consumo de memoria y la ejecución local son críticos.
- Procesamiento por lotes en el borde: transcripción de archivos de audio en dispositivos con recursos limitados (Raspberry Pi, dispositivos IoT) usando la build GGUF y el motor qvac-fabric-speech.cpp.
- Integración en sistemas de atención al cliente: transcripción de llamadas en las ocho lenguas soportadas para su posterior análisis o indexación, ejecutándose en la infraestructura local del cliente.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor. Menor es mejor en todas las métricas de error (WER).

| Suite de benchmark | TranscribePsy-250M-EU-sub | TranscribePsy-250M-EU | Whisper-small (242M) | omniASR-CTC-300M-v2 (326M) | OWSM v4 small (370M) |
|---|---|---|---|---|---|
| Open ASR Leaderboard | 7,50 | 8,02 | 12,34 | 15,31 | 9,72 |
| Multilingual LibriSpeech | 5,87 | 6,58 | 11,51 | 11,89 | 11,84 |
| Common Voice v25 | no disponible | 21,56 | 38,17 | 32,23 | 37,74 |

Comparación con modelos de mayor tamaño:

| Métrica | TranscribePsy-250M-EU-sub | Qwen3-ASR-0.6B (782M) | omniASR-CTC-1B-v2 (976M) | Whisper-Medium (764M) |
|---|---|---|---|---|
| Parámetros | 254M | 782M | 976M | 764M |
| Open ASR Leaderboard | 7,50 | 7,40 | 9,68 | 8,79 |
| Multilingual LibriSpeech | 5,87 | 12,60 | 7,71 | 7,76 |
| Tamaño del modelo (MB) | 305 | 854 | 1.056 | 823 |
| Factor de tiempo real | 0,052 | 0,462 | 0,998 | 0,931 |
| Latencia de inferencia (ms) | 1.021 | 7.616 | 15.372 | 14.636 |
| Latencia de arranque en frío (ms) | 252 | 677 | 898 | 870 |
| Pico de memoria a 10 s (MiB) | 534 | 1.169 | 1.275 | 1.569 |

Las cifras on-device se midieron en teléfonos con builds cuantizadas de 8 bits; TranscribePsy-250M-EU-sub se ejecuta como su build GGUF. El WER del Open ASR Leaderboard se promedia sobre seis lenguas (alemán, francés, italiano, español, portugués y neerlandés).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el pico de memoria medido en dispositivo es de 534 MiB a 10 segundos de audio con build de 8 bits.
- GPU recomendadas: no se especifican; el modelo está orientado a despliegue en dispositivo y borde, no a GPU de servidor.
- Cabe en GPU de consumo: sí, por su tamaño (254M parámetros, 305 MB en GGUF Q8_0); cualquier GPU consumer moderna puede ejecutarlo.
- Opciones de despliegue: NeMo (PyTorch), qvac-fabric-speech.cpp (GGUF Q8_0), Core ML (Apple Neural Engine).
- Latencia y throughput: latencia de inferencia de 1.021 ms, latencia de arranque en frío de 252 ms y factor de tiempo real de 0,052 en teléfonos con builds de 8 bits.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Open ASR Leaderboard | MLS | Licencia | Formatos |
|---|---|---|---|---|---|---|
| TranscribePsy-250M-EU-sub | 254M | 8 | 7,50 | 5,87 | Apache 2.0 | NeMo, GGUF, Core ML |
| TranscribePsy-250M-EU | 250M | 25 | 8,02 | 6,58 | Apache 2.0 | NeMo, GGUF, Core ML |
| Whisper-small | 242M | multilingüe | 12,34 | 11,51 | MIT | PyTorch, GGUF, etc. |
| omniASR-CTC-300M-v2 | 326M | multilingüe | 15,31 | 11,89 | no disponible | no disponible |
| OWSM v4 small | 370M | multilingüe | 9,72 | 11,84 | no disponible | no disponible |
| Qwen3-ASR-0.6B | 782M | multilingüe | 7,40 | 12,60 | no disponible | no disponible |
| Whisper-Medium | 764M | multilingüe | 8,79 | 7,76 | MIT | PyTorch, GGUF, etc. |

## Limitaciones y advertencias

- Cobertura limitada a ocho lenguas: no soporta lenguas fuera de nl, en, fr, de, it, pl, pt y es; para cobertura más amplia debe usarse TranscribePsy-250M-EU (25 lenguas).
- El WER en Common Voice v25 no se reporta para este modelo porque la suite incluye lenguas fuera de su cobertura, lo que impide una comparación directa.
- No se documentan sesgos específicos, pero al ser un modelo entrenado sobre corpus de audio (MLS), puede heredar sesgos de acento, género o registro presentes en dichos datos.
- Riesgo de alucinación en transcripciones: como todo modelo ASR, puede generar texto plausible en segmentos de audio ruidosos o ininteligibles.
- No se detallan los datos exactos de entrenamiento ni si hubo mitigaciones de sesgo; se recomienda validación en el dominio de producción.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base NVIDIA Parakeet-TDT-0.6B-v3 del que deriva.
- Las cifras de latencia y memoria corresponden a builds cuantizadas de 8 bits en teléfonos; el rendimiento en otros hardware puede variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qvac/TranscribePsy-250M-EU-sub
- Build GGUF: https://huggingface.co/qvac/TranscribePsy-250M-EU-sub-gguf
- Build Core ML: https://huggingface.co/qvac/TranscribePsy-250M-EU-sub-coreml
- Modelo hermano (25 lenguas): https://huggingface.co/qvac/TranscribePsy-250M-EU
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Motor qvac-fabric-speech.cpp: https://github.com/tetherto/qvac-fabric-speech.cpp
- Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
- Paper CAFE: https://arxiv.org/abs/2610.19134
- Corpus Multilingual LibriSpeech: https://www.openslr.org/94/
- Paper adicional (arXiv:2612.01891): https://arxiv.org/abs/2612.01891
