# OpenVoiceOS-Model-Exports/sortformer-onnx

## Resumen

`OpenVoiceOS-Model-Exports/sortformer-onnx` es una exportación a formato ONNX del modelo de diarización de hablantes en streaming `nvidia/diar_streaming_sortformer_4spk-v2`, desarrollado originalmente por NVIDIA. La exportación la mantiene la organización OpenVoiceOS-Model-Exports y está pensada para ejecutarse con `onnxruntime` y `numpy`, sin dependencia de PyTorch, a través de la librería `speakeronnx`.

El modelo resuelve el problema de la diarización de hablantes (identificar quién habla en cada instante de una grabación) en modo streaming, con hasta 4 voces simultáneas y una resolución temporal de 80 ms por frame. Su relevancia radica en que permite integrar diarización en tiempo real en entornos ligeros (asistentes de voz, dispositivos embebidos, pipelines de audio sin GPU) reduciendo el peso del stack de inferencia al eliminar la dependencia de NeMo y Torch.

El repositorio ocupa aproximadamente 0,5 GB y contiene un único archivo ONNX de 492 MB que encapsula el pre-encoder, el encoder FastConformer y la cabeza Transformer del modelo original. El front-end mel, el bucle de streaming y la compresión de la caché de hablantes se implementan en `numpy` dentro de `speakeronnx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + cabeza Transformer, exportada a ONNX (pre-encoder + encoder + head) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento en streaming por frames de 80 ms) |
| Tipos de cuantizacion | no disponible (exportación ONNX en precisión del modelo base; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (el modelo es independiente del idioma; opera sobre características acústicas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`diar_streaming_sortformer_4spk-v2.onnx`, 492 MB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo original de NVIDIA `diar_streaming_sortformer_4spk-v2`: un encoder FastConformer seguido de una cabeza Transformer que produce, para cada frame de 80 ms, la actividad de hasta 4 hablantes. La exportación ONNX agrupa el pre-encoder, el encoder FastConformer y la cabeza Transformer en un único grafo (`SortformerEncLabelModel.forward_for_export`), de modo que cada paso de streaming se ejecuta como una inferencia ONNX. El front-end mel, el bucle de streaming y la compresión de la caché de hablantes permanecen fuera del grafo, implementados en `numpy` en `speakeronnx/diarizer.py`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada; esos detalles corresponden al modelo base de NVIDIA y no se reproducen en esta ficha. La exportación se generó con CPU torch 2.9.1 y NeMo 3.1.0 en una ejecución de GitHub Actions, y se validó la paridad frente a NeMo sobre 60 s de audio: la diferencia máxima absoluta fue de 3,834e-4 en características mel (límite 2e-3), 4,754e-3 en actividad en modo offline (límite 2e-2) y 1,156e-2 en actividad en modo de baja latencia (límite 2e-2), sin que ninguna celda cruzara el umbral de 0,5.

## Capacidades

- Diarización de hablantes en streaming con hasta 4 voces simultáneas.
- Detección de actividad de voz (VAD) por frame de 80 ms.
- Salida de matriz de actividad `[frames, 4]` y segmentos con inicio, fin y voz asignada.
- Procesamiento de audio mono a 16 kHz (la librería `speakeronnx` remuestrea otras frecuencias).
- Ejecución sin PyTorch, solo con `onnxruntime` y `numpy`.
- Modos de operación offline y de baja latencia (ambos validados en la comprobación de paridad).
- No soporta tool calling, agentes, generación de texto, visión ni capacidades multilingües de texto: es un modelo puramente de audio.

## Casos de uso

- Transcripción de reuniones con separación de hablantes: el modelo asigna cada segmento de 80 ms a una de las 4 voces, lo que permite etiquetar las transcripciones de ASR con el hablante correspondiente en reuniones de hasta 4 participantes.
- Asistentes de voz en dispositivos embebidos: al ejecutarse con `onnxruntime` sin Torch, cabe en entornos con recursos limitados y permite detectar cuándo habla el usuario frente a ruido o terceros antes de activar el ASR.
- Análisis de llamadas de atención al cliente: la diarización en streaming permite medir tiempos de habla de agente y cliente, solapamientos y turnos de palabra en grabaciones de call center.
- Pipelines de subtitulado y actas automáticas: combinado con un modelo ASR, los segmentos `(start, end, voice)` permiten generar subtítulos o actas con atribución de hablante.
- Monitorización de audio en tiempo real: el modo de baja latencia facilita la detección de actividad de voz en flujos continuos para sistemas de vigilancia o grabación activada por voz.
- Investigación en procesamiento de audio: al ser una exportación ONNX verificada frente a NeMo, sirve como referencia reproducible para comparar implementaciones de diarización sin depender del stack de NVIDIA.
- Integración en aplicaciones de escritorio o móviles: la ausencia de dependencia de PyTorch simplifica el empaquetado y reduce el tamaño del binario distribuido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de rendimiento documentada es la comprobación de paridad frente a NeMo sobre 60 s de audio:

| Comprobacion | Diferencia maxima absoluta | Limite |
|---|---|---|
| Caracteristicas mel frente al preprocesador de NeMo (6000 frames) | 3,834e-4 | 2e-3 |
| Actividad, modo offline (750 frames) | 4,754e-3 | 2e-2 |
| Actividad, modo baja latencia (750 frames) | 1,156e-2 | 2e-2 |

En ambas comprobaciones de actividad ninguna celda cruza el umbral de 0,5.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo ONNX pesa 492 MB, por lo que la inferencia cabe holgadamente en GPU consumer y en CPU.
- GPU recomendadas: no se especifican; al ser un modelo de 492 MB en ONNX, cualquier GPU con al menos ~1 GB de VRAM libre es suficiente, y la ejecución en CPU es viable con `onnxruntime`.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) y también en CPU.
- Opciones de despliegue: `onnxruntime` con la librería `speakeronnx` (vía `load_diarizer("sortformer-4spk-v2")`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; el modelo procesa frames de 80 ms en modo streaming, pero no se publican cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Voces max. | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `OpenVoiceOS-Model-Exports/sortformer-onnx` (esta ficha) | Diarizacion streaming | 4 | ONNX | CC-BY-4.0 | Exportacion sin Torch, ejecutable con `onnxruntime` |
| `nvidia/diar_streaming_sortformer_4spk-v2` | Diarizacion streaming | 4 | NeMo / PyTorch | CC-BY-4.0 | Modelo base original; requiere NeMo y Torch |
| Otros modelos de diarizacion | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa relevante es frente al modelo base de NVIDIA: misma arquitectura, mismos pesos y misma licencia, con la diferencia de que esta exportación elimina la dependencia de NeMo y PyTorch a cambio de externalizar el front-end mel y el bucle de streaming a `speakeronnx`.

## Limitaciones y advertencias

- El modelo etiqueta como máximo 4 voces; en grabaciones con más hablantes, los adicionales se fusionan en las 4 voces disponibles.
- La salida tiene una fila por frame de 80 ms, lo que limita la resolución temporal de los cambios de hablante.
- Requiere audio mono a 16 kHz; otras frecuencias deben remuestrearse (lo hace `speakeronnx`).
- La model card indica que fue redactada por un modelo de lenguaje (Claude Opus 5.5) y no ha sido revisada por humanos; conviene verificar los datos antes de confiar en ellos.
- La licencia CC-BY-4.0 exige atribución; los pesos son obra de NVIDIA y esta exportación solo cambia el formato del archivo.
- No se documentan sesgos conocidos ni tasas de error específicas en la información disponible.
- Al ser una exportación de un modelo de NVIDIA, cualquier mejora o corrección del modelo base debe provenir del repositorio original.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/sortformer-onnx
- Modelo base: https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2
- Libreria `speakeronnx`: https://github.com/TigreGotico/speakeronnx
- Script de exportacion: https://github.com/TigreGotico/speakeronnx/blob/dev/conversion/export_sortformer.py
- Ejecucion de exportacion (GitHub Actions): https://github.com/TigreGotico/speakeronnx/actions/runs/50664431646
