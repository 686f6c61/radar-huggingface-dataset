# Xylolabs/whisper-base.en-DEEPX

## Resumen

whisper-base.en-DEEPX es una conversión a grafos DXNN en INT8 del modelo de reconocimiento automático del habla openai/whisper-base.en, publicada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo entrenado desde cero: es una cuantización y compilación del checkpoint oficial de OpenAI (commit 911407f4214e) orientada a inferencia de borde de bajo consumo.

La particularidad del paquete es la partición de cómputo entre NPU y host: la NPU ejecuta el encoder, todas las proyecciones del decoder y la cabeza de vocabulario (58 grafos, 189,6 MB de memoria de dispositivo), mientras que el host calcula el log-mel, las LayerNorm, la atención del decoder y la decodificación greedy. El resultado es una transcripción de un clip de 11,065 s en 0,334 s (factor de tiempo real 0,0302) con un WER de 5,43 % en 500 clips de LibriSpeech test-clean, prácticamente idéntico al 5,39 % del modelo PyTorch en FP32.

Es relevante para desarrolladores que necesitan ASR en inglés sobre hardware de borde con NPU dedicada, con una huella de memoria inferior a 200 MB y sin depender de GPU. El repositorio ocupa 0,2 GB y la licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base) compilado a grafos DXNN |
| Parametros totales | No disponible en la informacion proporcionada (modelo base Whisper base, ~74 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de hasta 30 s a 16 kHz mono (ventana estandar de Whisper) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (58 grafos) para NPU DX-M1; runtime C++20 dx-open-runtime |
| Modelo base | openai/whisper-base.en (commit 911407f4214e) |
| Libreria | dxrt |
| Tamano del repositorio | 0,2 GB |
| Memoria de dispositivo | 189,6 MB (58 grafos) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper base.en, un transformer encoder-decoder de OpenAI entrenado para transcripción de voz en inglés con entradas de espectrograma log-mel de 80 canales y ventanas de 30 segundos. No se ha realizado entrenamiento adicional: la contribución de Xylolabs es la cuantización a INT8 y la compilación del grafo para la NPU DX-M1, con una relación `base_model_relation: quantized` respecto al checkpoint original.

La innovación técnica está en el reparto de operaciones. La NPU asume el encoder completo, las proyecciones del decoder y la cabeza de vocabulario; el host ejecuta el preprocesado log-mel, las LayerNorm, la atención del decoder y la decodificación greedy. El runner incluido es C++20 con OpenMP y el runtime dx-open-runtime embebido en `src/rt/`; el modo `WHISPER_MODE=fast` reserva unos 43 MiB de memoria de host para DMA, por lo que `ulimit -l` debe permitir más de esa cantidad. Está previsto un runner en Rust. No se dispone de datos sobre el proceso de cuantización (calibración, método exacto) ni sobre el dataset empleado para ello.

## Capacidades

- Reconocimiento automático del habla en inglés sobre audio de 16 kHz mono de hasta 30 s.
- Transcripción sin timestamps mediante el prompt incluido en `pack/manifest.txt`.
- Ejecución en NPU DEEPX DX-M1 con cuantización INT8 y baja huella de memoria (189,6 MB de dispositivo).
- Salida en identificadores de token (`out/ids.txt`) decodificables con el tokenizer de `openai/whisper-base.en`, más fichero de tiempos (`out/timing.json`).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo thinking, visión ni audio más allá de la transcripción.
- Multilingüismo limitado al inglés; no cubre otros idiomas.

## Casos de uso

- Transcripción en dispositivos de borde con NPU: integración en equipos embebidos con DX-M1 M.2 que necesitan ASR en inglés sin GPU, aprovechando el factor de tiempo real de 0,0302 y los 189,6 MB de memoria de dispositivo.
- Subtitulado y notas de reuniones en local: procesado de clips de hasta 30 s en un host Linux con driver dxm1-open, manteniendo los datos de audio fuera de la nube.
- Dictado por voz en aplicaciones de escritorio: el runner C++20 con OpenMP permite invocar la transcripción desde una aplicación nativa con latencia de décimas de segundo por clip.
- Pipelines de análisis de llamadas o grabaciones: el WER de 5,43 % en LibriSpeech test-clean es adecuado para indexación y búsqueda sobre audio en inglés, con la salvedad de que el modelo no genera timestamps.
- Prototipado de hardware de borde: sirve como referencia para evaluar el rendimiento de la NPU DX-M1 en cargas encoder-decoder, con métricas reproducibles (encoder 0,177 s, transcripción 0,334 s).
- Investigación en cuantización INT8: permite comparar el efecto de la cuantización DXNN frente al FP32 de PyTorch (5,43 % frente a 5,39 % de WER) en un caso real de ASR.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, tomadas en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con host Ryzen 5 9600X y driver `dxm1-open 3.2.2`, media de 2 medianas de 10 ejecuciones cada una, en retenciones de dispositivo que arrancan a 70 °C o menos, sobre el clip de 11,065 s de LibriSpeech test-clean `6930-75918-0004` y WER de corpus sobre 500 clips adicionales (10.027 palabras).

| Metrica | Valor |
|---|---|
| Tiempo de transcripcion, clip de 11,065 s | 0,334 s (factor de tiempo real 0,0302) |
| Tiempo del encoder | 0,177 s |
| Memoria de dispositivo | 189,6 MB (58 grafos) |
| Tokens en el clip de benchmark | Igual que PyTorch FP32 |
| WER, 500 clips de test-clean | 5,43 % (PyTorch FP32: 5,39 %) |

La model card remite a `BENCHMARKS.md` para comparaciones con whisper.cpp y con cifras publicadas por DEEPX; esos datos no están incluidos en la información proporcionada.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4) con firmware 2.7.6 y driver `dxm1-open` 3.2.2 cargado en un host Linux.
- Memoria de dispositivo: 189,6 MB para los 58 grafos DXNN.
- Memoria de host: unos 43 MiB adicionales reservados para DMA en modo `WHISPER_MODE=fast`; `ulimit -l` debe permitir más de esa cantidad.
- Host de referencia: Ryzen 5 9600X con `OMP_NUM_THREADS=6`; el rendimiento depende del host porque el log-mel, las LayerNorm, la atención del decoder y la decodificación greedy se ejecutan en CPU.
- No requiere GPU; no se han publicado requisitos de VRAM porque la inferencia no usa GPU.
- Despliegue: runner C++20 propio (`src/whisper_dx.cpp` + `src/rt/dx_open_rt.cpp`) compilado con `g++ -O3 -std=c++20 -march=native -fopenmp`. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,334 s por clip de 11,065 s (RTF 0,0302) en la configuración de referencia; el encoder consume 0,177 s de ese total.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-base.en-DEEPX | ~74 M (base, no confirmado en la ficha) | Audio de hasta 30 s | WER 5,43 % en 500 clips test-clean; RTF 0,0302 en DX-M1 | Apache 2.0 | Hugging Face, runtime C++20 para DX-M1 |
| openai/whisper-base.en (PyTorch FP32) | ~74 M | Audio de hasta 30 s | WER 5,39 % en los mismos 500 clips | Apache 2.0 | Hugging Face, transformers |
| whisper.cpp (base.en) | ~74 M | Audio de hasta 30 s | No disponible en la informacion proporcionada (la model card remite a BENCHMARKS.md) | MIT (proyecto) / Apache 2.0 (pesos) | GitHub, ejecucion en CPU |

No se dispone de cifras de whisper.cpp ni de las publicadas por DEEPX en la información proporcionada, por lo que la comparación cuantitativa con esas alternativas queda pendiente de `BENCHMARKS.md`.

## Limitaciones y advertencias

- Solo inglés: el modelo no transcribe otros idiomas.
- Ventana máxima de 30 s por clip; los audios más largos deben segmentarse externamente.
- No genera timestamps con el prompt incluido (transcripción sin marcas temporales).
- El WER de 5,43 % implica errores de transcripción no despreciables en nombres propios, acrónimos y audio con ruido; conviene validar en el dominio de producción.
- Dependencia fuerte del hardware: requiere NPU DX-M1, firmware 2.7.6, driver `dxm1-open` y host Linux; no es portable a GPU ni a CPU sin recompilar o recurrir al modelo base.
- El rendimiento depende del host porque parte del cómputo (log-mel, LayerNorm, atención del decoder, decodificación greedy) se ejecuta en CPU.
- El modo `WHISPER_MODE=fast` necesita permisos de bloqueo de memoria (`ulimit -l` superior a 43 MiB); sin ellos puede fallar la reserva de DMA.
- El runner en Rust está anunciado pero no disponible; el runner C++20 es una copia del runtime con el que se midió.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- Licencia Apache 2.0 heredada de openai/whisper-base.en; se debe consultar `NOTICE` para atribuciones.
- No se han publicado detalles del proceso de cuantización ni de posibles sesgos introducidos por la misma; el modelo base Whisper puede presentar sesgos de dominio y alucinaciones en audio ambiguo o silencioso.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-base.en-DEEPX
- Modelo base: https://huggingface.co/openai/whisper-base.en/tree/911407f4214e0e1d82085af863093ec0b66f9cd6
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de referencia de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio del modelo en Hugging Face
- Licencia: `LICENSE` y `NOTICE` dentro del repositorio del modelo en Hugging Face
