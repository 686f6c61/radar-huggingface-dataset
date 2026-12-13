# qualcomm/Parakeet-TDT-0.6B-v3

## Resumen

Parakeet-TDT-0.6B-v3 es un modelo de reconocimiento automático del habla (ASR) de 600 millones de parámetros desarrollado originalmente por NVIDIA y distribuido en este repositorio por Qualcomm en una versión optimizada para su despliegue en dispositivos con hardware Qualcomm (Snapdragon y Dragonwing). Emplea la arquitectura TDT (Token-and-Duration Transducer), que combina un encoder FastConformer con un predictor LSTM de dos capas y un componente joint, y está dividido en tres módulos independientes (encoder, decoder y joint) para facilitar la inferencia eficiente en el dispositivo.

El modelo transcribe audio mono a 16 kHz representado como 128 bins mel de duración variable y cubre inglés más 25 lenguas europeas. Su relevancia actual radica en que ofrece una alternativa de ASR de alta precisión (WER de 1,93 % en LibriSpeech test-clean) empaquetada como artefactos ONNX y QNN_DLC listos para ejecutarse en la NPU de chipsets Qualcomm, lo que habilita transcripción en tiempo real sin depender de la nube.

Este repositorio no contiene los pesos originales en formato PyTorch entrenables, sino exportaciones precompiladas y la guía para reexportar con configuraciones propias mediante la librería Qualcomm AI Hub Models. La licencia es CC-BY-4.0, lo que permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer): encoder FastConformer + predictor LSTM de 2 capas + joint |
| Parámetros totales | 627,0 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de duración variable, 128 bins mel x tiempo variable) |
| Tipos de cuantización | float y mixed_with_float (exportaciones ONNX y QNN_DLC) |
| Idiomas soportados | Inglés + 25 lenguas europeas |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (float, mixed_with_float), QNN_DLC (float, mixed_with_float) |

Desglose de parámetros y tamaños: encoder 609,5 M (2270 MB en float), decoder 12,2 M (47 MB), joint 5,3 M (20 MB). Vocabulario de 8193 tokens (8192 BPE + 1 blank). Duraciones TDT: 5 (0, 1, 2, 3, 4 frames).

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TDT, una variante de transducer que predice conjuntamente tokens y duraciones, lo que reduce el número de pasos de decodificación frente a un transducer convencional y mejora la eficiencia en streaming. El encoder es un FastConformer, variante de Conformer con atención eficiente pensada para audio; el predictor es una LSTM de dos capas y el joint combina las representaciones de encoder y predictor. La separación en tres módulos permite compilar y ejecutar cada componente por separado en la NPU.

La información disponible no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o ajuste fino supervisado adicional. El checkpoint de referencia es `nvidia/parakeet-tdt-0.6b-v3`, y esta distribución se limita a la exportación y optimización para hardware Qualcomm. La innovación destacable es la propia arquitectura TDT con duraciones discretas y la segmentación en encoder/decoder/joint para inferencia on-device.

## Capacidades

- Transcripción de voz a texto en inglés y 25 lenguas europeas.
- Reconocimiento en tiempo real orientado a inferencia en dispositivo (tag `real_time`).
- Procesamiento de audio mono a 16 kHz con resolución de 128 bins mel y longitud temporal variable.
- Decodificación TDT con predicción conjunta de tokens y duraciones (5 valores posibles).
- Ejecución en NPU de chipsets Qualcomm mediante ONNX Runtime o QAIRT.
- Compatibilidad con el Qualcomm Voice AI SDK para despliegue en Android y otros dispositivos.
- No se documentan capacidades de traducción, diarización, puntuación, tool calling ni agentes.

## Casos de uso

- Transcripción en tiempo real en móviles Android: el modelo se ejecuta en la NPU de Snapdragon 8 Elite con latencias de decoder de 0,16-0,25 ms por paso, lo que permite subtitulado o dictado sin conexión.
- Asistentes de voz on-device: al no requerir nube, se puede integrar en asistentes que procesan comandos de voz localmente y preservan la privacidad del audio.
- Actas y notas de reuniones en portátiles con Snapdragon X Elite: la inferencia en NPU con consumo bajo permite transcribir reuniones largas en el propio equipo.
- Subtitulado de vídeo en dispositivos de borde: la ventana de audio variable y la arquitectura de streaming facilitan el alineado con flujos de vídeo.
- Aplicaciones de accesibilidad: dictado por voz para personas con movilidad reducida en hardware de gama alta Snapdragon.
- Despliegue en dispositivos industriales con Dragonwing (IQ-8275, IQ-9075, Q-8750): transcripción en entornos sin conectividad fiable.
- Reexportación con pesos afinados: mediante Qualcomm AI Hub Models se pueden compilar checkpoints ajustados a dominios concretos (por ejemplo, vocabulario técnico) manteniendo la optimización para NPU.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| WER LibriSpeech test-clean | 1,93 % |
| WER LibriSpeech test-other | 3,59 % |

Rendimiento de inferencia del decoder (ONNX, float) por chipset:

| Chipset | Tiempo (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|
| Snapdragon 8 Elite Gen 5 for Galaxy | 0,243 | 0-31 | NPU |
| Snapdragon 8 Elite for Galaxy | 0,247 | 0-33 | NPU |
| Snapdragon X2 Elite | 0,201 | 1-1 | NPU |
| Snapdragon X Elite | 0,27 | 23-23 | NPU |
| Dragonwing IQ-8275 | 0,36 | 0-4 | NPU |
| Dragonwing IQ-9075 | 0,349 | 0-4 | NPU |
| Dragonwing IQ-X7181 | 0,27 | 23-23 | NPU |
| Dragonwing Q-8750 | 0,247 | 0-33 | NPU |
| Snapdragon 8 Elite Extreme Gen 6 | 0,221 | 0-31 | NPU |
| Snapdragon 8 Elite Gen 6 | 0,22 | 0-29 | NPU |

Con precisión mixed_with_float, los tiempos del decoder bajan a 0,147-0,256 ms según chipset. No se han publicado en la información disponible resultados de benchmarks del encoder ni del joint, ni comparativas con otros modelos ASR.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo está pensado para NPU. En float, el encoder ocupa 2270 MB, el decoder 47 MB y el joint 20 MB.
- GPU recomendadas: no se documentan; el objetivo son chipsets Qualcomm con NPU (Snapdragon 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750).
- Cabe en hardware de consumo: sí, en dispositivos Snapdragon de gama alta; no se indica soporte para GPU de consumo NVIDIA/AMD.
- Opciones de despliegue: ONNX Runtime 1.28.0 (artefactos ONNX float y mixed_with_float), QAIRT 2.51 (QNN_DLC), Qualcomm Voice AI SDK y Qualcomm AI Hub Models para reexportación.
- Latencia y throughput: decoder entre 0,147 y 0,36 ms por paso según chipset y precisión; no se publican cifras de RTF ni throughput de transcripción completa.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|
| Parakeet-TDT-0.6B-v3 (esta ficha) | 627 M | Inglés + 25 europeos | CC-BY-4.0 | ONNX/QNN en NPU Qualcomm |
| nvidia/parakeet-tdt-0.6b-v3 (original) | 600 M aprox. | Inglés + 25 europeos | no disponible en esta información | NeMo / PyTorch |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks ni especificaciones de modelos alternativos que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Solo se documentan 26 idiomas (inglés y 25 europeos); no hay soporte declarado para otras lenguas.
- No se detallan sesgos demográficos, acentos ni variedades dialectales cubiertas.
- Riesgo de alucinación y errores en audio con ruido, solapamiento de hablantes o vocabulario especializado; el WER de 3,59 % en test-other indica degradación en condiciones difíciles.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene verificar las condiciones del checkpoint original de NVIDIA.
- Los artefactos están optimizados para hardware Qualcomm; no se garantiza su funcionamiento en otras plataformas sin reexportación.
- No se documentan funciones de puntuación, diarización ni marcas de tiempo; verificar antes de usarlo en producción para subtitulado.
- El repositorio no incluye pesos PyTorch entrenables, solo exportaciones; el ajuste fino debe hacerse sobre el checkpoint original de NVIDIA.

## Enlaces

- [Hugging Face: qualcomm/Parakeet-TDT-0.6B-v3](https://huggingface.co/qualcomm/Parakeet-TDT-0.6B-v3)
- [Qualcomm AI Hub: Parakeet-TDT-0.6B-v3](https://aihub.qualcomm.com/models/parakeet_tdt)
- [GitHub: Qualcomm AI Hub Models - parakeet_tdt](https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/parakeet_tdt)
- [GitHub: NVIDIA NeMo](https://github.com/NVIDIA/NeMo)
- [Qualcomm AI Hub Workbench](https://workbench.aihub.qualcomm.com)
- [Qualcomm Package Manager - Voice AI SDK](https://qpm.qualcomm.com/#/main/tools/details/VoiceAI_ASR)
- [Paper arXiv:2509.14128](https://arxiv.org/abs/2509.14128)
- [Qualcomm: sitio corporativo](https://www.qualcomm.com/)
