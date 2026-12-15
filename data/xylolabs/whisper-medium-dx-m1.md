# Xylolabs/whisper-medium-DX-M1

## Resumen

whisper-medium-DX-M1 es una cuantización INT8 de openai/whisper-medium empaquetada como grafos DXNN para la NPU DEEPX DX-M1. Lo publica Xylolabs y se ejecuta mediante dx-open-runtime, una librería propia en C++20 con driver Linux específico para el acelerador. El objetivo es desplegar reconocimiento automático de voz (ASR) de Whisper medium en hardware de borde con NPU, reduciendo el coste de cómputo frente a la inferencia en CPU o GPU.

La arquitectura subyacente es el transformer encoder-decoder de Whisper medium (769 millones de parámetros en su versión original), con el encoder, las proyecciones del decoder y la cabeza de vocabulario ejecutándose en la NPU, mientras que el host calcula los log-mel, las LayerNorm, la atención del decoder y la decodificación greedy. El repo ocupa 1,1 GB y la memoria de dispositivo medida es de 1078,5 MB distribuida en 202 grafos. La licencia es Apache 2.0, heredada de Whisper medium.

Es relevante porque demuestra una ruta de cuantización INT8 con pérdida mínima de precisión (WER de 3,52 % frente a 3,61 % en FP32 sobre 100 clips de LibriSpeech test-clean) y un factor de tiempo real de 0,2471 en una tarjeta DX-M1 M.2, lo que permite transcripción en tiempo real en dispositivos de borde sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium), cuantizado INT8 y empaquetado como grafos DXNN |
| Parametros totales | No disponible en la información proporcionada (el modelo base openai/whisper-medium tiene 769 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de hasta 30 s a 16 kHz mono (ventana estándar de Whisper) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Inglés (en); otros idiomas y traducción no evaluados |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (formato propietario de DEEPX); repo de 1,1 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización INT8 de openai/whisper-medium (commit abdf7c39ab9d) para la NPU DEEPX DX-M1. La partición de cómputo es explícita: la NPU ejecuta el encoder, todas las proyecciones del decoder y la cabeza de vocabulario; el host se encarga del cálculo log-mel, las LayerNorm, la atención del decoder y la decodificación greedy. El paquete contiene 202 grafos DXNN que ocupan 1078,5 MB de memoria de dispositivo.

No se proporcionan datos sobre el proceso de entrenamiento del modelo base ni sobre el método de cuantización más allá de la etiqueta INT8 y la referencia a tensix-bfp-gptq en los assets del repositorio. La evaluación publicada se limita a inglés con prompt de transcripción sin timestamps; no se han evaluado otros idiomas ni la tarea de traducción.

## Capacidades

- Reconocimiento automático de voz en inglés sobre audio de 16 kHz mono de hasta 30 s.
- Transcripción sin timestamps mediante el prompt incluido en `pack/manifest.txt`.
- Ejecución en NPU DEEPX DX-M1 con partición encoder/decoder entre NPU y host.
- Decodificación greedy en el host a partir de los IDs de token generados.
- No se documentan capacidades de tool calling, agentes, visión, audio distinto de ASR ni modo de razonamiento.
- Capacidad multilingüe no evaluada; la model card indica explícitamente que otros idiomas y la traducción no se han probado.

## Casos de uso

- Transcripción en tiempo real en dispositivos de borde: con un factor de tiempo real de 0,2471 en DX-M1, un clip de 11 s se transcribe en 2,7 s, lo que permite ASR embebido en equipos industriales o de campo sin GPU.
- Subtitulado y actas de reuniones en inglés: el modelo procesa audio de hasta 30 s por ventana y puede encadenarse para transcripciones largas en un host Linux con la NPU DX-M1.
- Automatización de atención al cliente con ASR local: al ejecutarse en hardware dedicado de bajo consumo, permite desplegar dictado o transcripción de llamadas sin enviar audio a la nube.
- Pipelines de accesibilidad: generación de texto a partir de voz para aplicaciones de asistencia en entornos con NPU DEEPX integrada.
- Procesamiento por lotes de archivos de audio: el runner C++ admite múltiples ejecuciones (`--runs`) y salida de timings en `out/timing.json`, útil para evaluar throughput en lotes de clips de LibriSpeech o corpus propios.
- Validación de despliegue en hardware DEEPX: el paquete sirve como referencia para integrar Whisper medium cuantizado en productos basados en DX-M1 con el driver dxm1-open.

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con host Ryzen 5 9600X y driver `dxm1-open 3.2.2`, mediana de 10 ejecuciones sobre el clip `6930-75918-0004` de LibriSpeech test-clean (11,065 s) y WER sobre 100 clips adicionales (2.186 palabras):

| Metrica | Valor |
|---|---:|
| Tiempo de transcripción (clip de 11,065 s) | 2,734 s (factor de tiempo real 0,2471) |
| Tiempo del encoder | 1,510 s |
| Memoria de dispositivo | 1078,5 MB (202 grafos) |
| Tokens en el clip de benchmark | Igual que PyTorch FP32 |
| WER, 100 clips test-clean | 3,52 % (PyTorch FP32: 3,61 %) |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR. La comparación con whisper.cpp y las cifras publicadas por DEEPX se remite a `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4, firmware 2.7.6) con driver `dxm1-open 3.2.2` cargado en host Linux.
- Memoria de dispositivo: 1078,5 MB para los 202 grafos DXNN.
- Host: se ha probado con Ryzen 5 9600X; el runner C++20 usa OpenMP (ejemplo con `OMP_NUM_THREADS=6`).
- Memoria de host: `WHISPER_MODE=fast` reserva aproximadamente 154 MiB para DMA, por lo que `ulimit -l` debe permitir más de esa cantidad.
- No cabe en GPU consumer: el formato DXNN es específico de la NPU DEEPX y no se distribuyen pesos GGUF ni safetensors para llama.cpp, Ollama, vLLM o TGI.
- Despliegue: compilación del runner incluido en `src/` (C++20, con dx-open-runtime en `src/rt/`) y ejecución con `./whisper_dx run pack speech.f32 out`. Hay un runner en Rust planificado.
- Latencia: 2,734 s por clip de 11,065 s (RTF 0,2471); encoder 1,510 s. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-medium-DX-M1 | No disponible (base: 769 M) | Hasta 30 s, 16 kHz mono | WER 3,52 % en 100 clips test-clean (INT8, DX-M1) | Apache 2.0 | Hugging Face, requiere NPU DEEPX DX-M1 |
| openai/whisper-medium (FP32) | 769 M | Hasta 30 s | WER 3,61 % en los mismos 100 clips | Apache 2.0 | Hugging Face, PyTorch/Transformers |
| whisper.cpp (medium) | 769 M | Hasta 30 s | No disponible en la información proporcionada (remite a BENCHMARKS.md) | MIT (código) / Apache 2.0 (pesos) | GitHub, CPU/GPU consumer |
| DEEPX publicados | No disponible | No disponible | No disponible en la información proporcionada | No disponible | No disponible |

La ventaja específica de esta versión es la ejecución en NPU DX-M1 con INT8 y una pérdida de WER de 0,09 puntos frente a FP32; su desventaja es la dependencia total del hardware y del driver DEEPX.

## Limitaciones y advertencias

- Solo se ha evaluado inglés y la tarea de transcripción sin timestamps; otros idiomas y la traducción no están validados.
- El modelo está acoplado a la NPU DEEPX DX-M1 y al driver `dxm1-open`; no es portable a GPU, CPU genérica ni otros aceleradores sin reconversión.
- El runner C++ incluido es una copia del runtime con el que se midió; el runner en Rust está planificado pero no disponible.
- La cuantización INT8 puede degradar la precisión en audio ruidoso, acentos no ingleses o dominios alejados de LibriSpeech; no se publican evaluaciones fuera de test-clean.
- Riesgo de alucinación típico de Whisper en segmentos de silencio o audio de baja calidad; no se documentan mecanismos de mitigación específicos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Aunque la licencia es Apache 2.0, el uso comercial está sujeto a las condiciones del driver y del hardware DEEPX, no cubiertas por la licencia del modelo.
- La memoria de dispositivo (1078,5 MB) y la reserva DMA de host (~154 MiB) deben tenerse en cuenta al planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-medium-DX-M1
- Modelo base: https://huggingface.co/openai/whisper-medium/tree/abdf7c39ab9d0397620ccaea8974cc764cd0953e
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-runtime/blob/main/driver/README.md
- Assets del repositorio (referencia tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE y NOTICE dentro del repositorio de Hugging Face
