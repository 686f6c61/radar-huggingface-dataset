# Xylolabs/SenseVoiceSmall-DEEPX

## Resumen

SenseVoiceSmall-DEEPX es una exportación cuantizada a INT8 de [FunAudioLLM/SenseVoiceSmall](https://huggingface.co/FunAudioLLM/SenseVoiceSmall), publicada por Xylolabs, en formato DXNN (grafos binarios) para la NPU DEEPX DX-M1. El modelo original es un sistema de reconocimiento automático del habla (ASR) no autorregresivo del laboratorio FunAudioLLM y este paquete ha sido empaquetado para ejecutarse con el runtime `dx-open-runtime` sobre hardware de borde.

El artefacto ocupa 0.3 GB en el repositorio y comprende 211 grafos DXNN que ejecuta la NPU (todas las capas del encoder y la cabeza CTC), mientras que el proceso host se encarga del extractor de características fbank, LayerNorm, los taps FSMN y la decodificación CTC. La propuesta resulta relevante ahora para despliegues de ASR de baja latencia en dispositivos de borde sin GPU: sobre una DX-M1 M.2 con PCIe 3.0 x4 y firmware 2.7.6, procesa un clip de 11.065 s en 0.159 s (RTF 0.0144) con una WER del 5.30% en 76 clips, ligeramente mejor que la referencia en PyTorch FP32 (5.39%).

No obstante, el modelo está etiquetado únicamente con soporte de inglés, pese a que el tokenizador BPE original de SenseVoiceSmall cubre chino, japonés, cantonés, inglés y coreano. Los datos de uso son prácticamente inexistentes (0 descargas y 0 likes en el momento de la consulta) y la licencia reverte al acuerdo FunASR v1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR no autorregresivo basado en encoder FSMN/CTC (SenseVoiceSmall), exportado a grafos DXNN |
| Parametros totales | No disponible (el repositorio pesa 0.3 GB en INT8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio fija: 177.040 muestras a 16 kHz = 11.065 s en el script de ejemplo) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Inglés (etiqueta oficial `language: en`) |
| Licencia | FunASR Model Open Source License Agreement v1.1 |
| Formato de pesos | Grafos DXNN (binarios para NPU DEEPX DX-M1); no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

SenseVoiceSmall es un modelo de reconocimiento de voz de tipo encoder con módulos FSMN (Feedforward Sequential Memory Networks) y cabeza CTC, sin decodificador autorregresivo; de ahí que la inferencia del paquete se descomponga entre NPU y host. La NPU DX-M1 ejecuta las 70 capas del encoder y la cabeza CTC, mientras que el host cubre el cálculo de características fbank, las LayerNorm, los taps FSMN y la decodificación CTC. La decodificación final se realiza con el modelo SentencePiece `chn_jpn_yue_eng_ko_spectok.bpe.model` de FunAudioLLM/SenseVoiceSmall.

Los detalles de entrenamiento (corpus, número de horas/tokens, uso de normalización de texto o de segmentación de tiempo en audio) proceden del modelo base y no están documentados en esta ficha de cuantización. El proceso aplicado por Xylolabs es de cuantización a INT8 y conversión a grafos DXNN, no de reentrenamiento. El paquete incluye el script `src/whisper_dx.cpp` (C++20, Linux, `dxm1-open`) para compilar y ejecutar la inferencia con el runtime `dx-open-runtime`.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés sobre audio mono a 16 kHz.
- Reconocimiento no autorregresivo con salida CTC, idónea para latencia baja en borde.
- Ejecución en NPU DEEPX DX-M1 mediante 211 grafos DXNN.
- Inferencia reproducible mediante el binario de ejemplo `whisper_dx` (`.f32le` de 177.040 muestras).
- Aspecto activable en el script de ejemplo: `WHISPER_MODE=fast` fija un DMA de ~19 MiB (a vigilar contra `ulimit -l`).
- No se documenta soporte de tool calling, agentes, visión, audio-out ni modo de razonamiento.

## Casos de uso

- Transcripción de comandos de voz en dispositivos de borde: el bajo RTF (0.0144) sobre DX-M1 permite transcribir ventanas de ~11 s en menos de 0.2 s, adecuado para asistentes sin GPU.
- Subtitulado o dictado offline en inglés: sin dependencia de servicios en la nube, encaja en cajas con NPU M.2 y consumo moderado.
- Preprocesado de pipelines de atención al cliente por voz cuando el audio se captura localmente y no puede salir del dispositivo por privacidad.
- Transcripción de reuniones o llamadas grabadas en inglés, dividiendo el audio en segmentos de 11.065 s o rellenos (`np.pad` a 177.040 muestras) como indica la model card.
- Integración en aplicaciones C++ de Linux embebido, enlazando `dx_open_rt.cpp` con el binario de ejemplo y consumiendo `out/ids.txt` + el tokenizador SentencePiece.
- Prototipado de ASR industrial en línea de producción con NPU dedicada, comparando WER contra una ejecución en PyTorch FP32 (5.30% frente a 5.39% en el conjunto de 76 clips).

## Benchmarks y rendimiento

Los datos publicados en la model card (DX-M1 M.2, PCIe 3.0 x4, firmware 2.7.6, Ryzen 5 9600X, `dxm1-open 3.2.2`) son:

| Metric | Value |
|---|---:|
| 11.065 s clip time | 0.159 s (RTF 0.0144) |
| Encoder time | 0.143 s |
| Device memory | 286.3 MB (211 graphs) |
| Benchmark clip tokens | same as PyTorch FP32 |
| WER (76 clips, 1.150 palabras) | 5.30% (PyTorch FP32: 5.39%) |

No se publican otros resultados (MMLU, HumanEval, GSM8K u otros) en la información disponible; el benchmark emplea el clip `6930-75918-0004` (11.065 s) y una mediana de 10 ejecuciones.

## Requisitos de hardware

- NPU: DEEPX DX-M1 (formato M.2, PCIe 3.0 x4 en el benchmark), con firmware 2.7.6.
- Memoria de dispositivo: 286.3 MB para los 211 grafos DXNN.
- Host de ejemplo: CPU de escritorio (Ryzen 5 9600X en la prueba), `OMP_NUM_THREADS=6` en el comando.
- No requiere GPU CUDA; no es compatible con `llama.cpp`, `vLLM`, `Ollama` ni `TGI`, que no reconocen grafos DXNN.
- Software: Linux con `dxm1-open` (driver) y `dx-open-runtime`, compilador C++20 (`g++ -O3 -std=c++20 -march=native -fopenmp`).
- WER de referencia: 5.30% sobre 76 clips; latencia 0.159 s para un clip de 11.065 s (encoder 0.143 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseVoiceSmall-DEEPX (este) | No disponible (0.3 GB en INT8) | Ventana fija 11.065 s en el script | WER 5.30% (76 clips); RTF 0.0144 en DX-M1 | FunASR v1.1 | Solo grafos DXNN |
| FunAudioLLM/SenseVoiceSmall (base) | No disponible | No disponible | WER 5.39% FP32 (76 clips) | FunASR v1.1 | Hugging Face, múltiples runtimes |
| Whisper base/small | No disponible | No disponible | No disponible en esta ficha | MIT (según el proyecto Whisper) | Múltiples runtimes |
| Cohere-Transcribe u otros ASR | No disponible | No disponible | No disponible en esta ficha | No aplica | No disponible |

No se dispone de datos comparativos publicados en la información recibida más allá de los ya citados.

## Limitaciones y advertencias

- Idioma: la etiqueta oficial es solo `en`, aunque el tokenizador de SenseVoiceSmall cubra otros idiomas; no se garantiza el comportamiento fuera del inglés en este paquete.
- La ventana de ejemplo está fijada a 11.065 s (177.040 muestras a 16 kHz); audios más largos deben segmentarse y rellenarse.
- La licencia FunASR v1.1 impone condiciones específicas para uso comercial; revisar LICENSE y NOTICE antes de producción.
- No es un modelo de propósito general: no ofrece tool calling, agentes ni capacidades multimodales.
- El binario depende de `dxm1-open` y `dx-open-runtime`: semánticamente el despliegue está atado al ecosistema DEEPX.
- `WHISPER_MODE=fast` fija ~19 MiB de DMA y puede requerir ajustar `ulimit -l`.
- El proceso host (fbank, LayerNorm, FSMN, CTC decode) no se acelera en NPU; el cuello de botella puede mover a CPU en hosts lentos.
- No existe una licencia de redistribución adicional por parte de Xylolabs; los avisos de marca indican que es un proyecto comunitario no afiliado a DEEPX.
- Cero descargas y cero likes registrados en el momento de la consulta: ecosistema de uso muy incipiente.
- Riesgo de alucinación y sesgos propios del ASR base: no hay métricas publicadas sobre términos técnicos, nombres propios o acentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/SenseVoiceSmall-DEEPX
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall/tree/3847d57b6bdf2dd8875cb1508d2af43d80a16bf7
- Runtime `dx-open-runtime`: https://github.com/XylolabsInc/dx-open-runtime
- Driver `dxm1-open`: https://github.com/XylolabsInc/dx-open-driver
- Repositorio `tensix-bfp-gptq` (assets de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y LICENSE/NOTICE: disponibles en el propio repositorio de Hugging Face.
