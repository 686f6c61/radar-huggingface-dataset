# Xylolabs/SenseVoiceSmall-DX-M1

## Resumen

SenseVoiceSmall-DX-M1 es una cuantización a INT8 del modelo de reconocimiento automático del habla SenseVoiceSmall de FunAudioLLM, empaquetada en grafos DXNN para ejecutarse en la NPU DEEPX DX-M1. El repositorio lo publica Xylolabs y está pensado para despliegue en el borde (edge), con la NPU encargándose de las operaciones de atención, proyección y feed-forward de las 70 capas del encoder y de la cabeza CTC, mientras que el host calcula las características fbank, las LayerNorm, los taps FSMN y la decodificación CTC.

El modelo resuelve transcripción de voz a texto en inglés con muy baja latencia sobre hardware especializado de bajo consumo: en una tarjeta DX-M1 M.2 transcribe un clip de 11,065 s en 0,159 s (factor de tiempo real 0,0144) con un WER del 5,30 % en 76 clips de LibriSpeech test-clean. Es relevante porque demuestra que un ASR de calidad competitiva con PyTorch FP32 puede ejecutarse en una NPU de borde con 286,3 MB de memoria de dispositivo.

La información disponible no detalla el número de parámetros del modelo original ni la longitud de contexto, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer con 70 capas y cabeza CTC, con taps FSMN (SenseVoiceSmall) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 177.040 muestras a 16 kHz, 11,065 s) |
| Tipos de cuantizacion | INT8 (grafos DXNN) |
| Idiomas soportados | en (solo inglés evaluado; los tokens de consulta del pack seleccionan inglés) |
| Licencia | funasr-model-license-1.1 (FunASR Model Open Source License Agreement v1.1) |
| Formato de pesos | Grafos DXNN (211 grafos, 286,3 MB en dispositivo) para la NPU DX-M1 |

## Arquitectura y entrenamiento

El modelo base SenseVoiceSmall es un encoder transformer de 70 capas con cabeza CTC y mecanismo FSMN (Feedforward Sequential Memory Networks). En esta versión cuantizada, la NPU DX-M1 ejecuta los grafos de atención, proyección y feed-forward de las 70 capas del encoder y la cabeza CTC; el host se encarga de las características fbank, las LayerNorm, los taps FSMN y la decodificación CTC. La cuantización es a INT8 mediante grafos DXNN generados con la librería dxrt y el runtime dx-open-runtime.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card indica que la cuantización mantiene los mismos tokens de salida que PyTorch FP32 en el clip de benchmark y que el WER en 76 clips de test-clean es ligeramente mejor (5,30 % frente a 5,39 % en FP32).

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés con entrada de audio mono a 16 kHz.
- Decodificación CTC con tokens SentencePiece (vocabulario `chn_jpn_yue_eng_ko_spectok.bpe.model`).
- Normalización de texto inversa desactivable mediante tokens de consulta en el pack.
- Ejecución en NPU DEEPX DX-M1 con runtime C++20 (dx-open-runtime).
- Entrada de longitud fija: requiere rellenar el audio a exactamente 177.040 muestras (11,065 s).
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Transcripción en tiempo real en dispositivos de borde: el modelo transcribe un clip de 11,065 s en 0,159 s (RTF 0,0144), lo que permite procesar audio en streaming con margen amplio en una NPU DX-M1 de bajo consumo.
- Subtitulado y actas de reuniones en inglés: la baja latencia y el WER del 5,30 % en test-clean lo hacen adecuado para generar transcripciones de reuniones o clases en inglés en equipos locales sin GPU.
- Asistentes de voz embebidos: al ejecutarse en NPU dedicada con 286,3 MB de memoria, puede integrarse en dispositivos con restricciones térmicas y de consumo para reconocimiento de comandos y dictado.
- Pipelines de accesibilidad: transcripción de audio a texto para personas con discapacidad auditiva en aplicaciones de escritorio o kioscos con hardware DEEPX.
- Procesamiento por lotes de archivos de audio: el runner C++ permite procesar lotes de clips de hasta 11,065 s con `--runs` y `--warmup`, útil para indexar grabaciones en inglés.
- Evaluación y benchmarking de hardware NPU: el repositorio incluye BENCHMARKS.md con comparativas frente a GGUF de 4 bits en transcribe.cpp y cifras publicadas de DEEPX, sirviendo como referencia para validar despliegues en DX-M1.
- Integración en sistemas de dictado offline: la decodificación con SentencePiece y la salida en `out/ids.txt` facilitan la integración en aplicaciones que requieren privacidad y funcionamiento sin conexión.

## Benchmarks y rendimiento

Medido en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con host Ryzen 5 9600X y driver `dxm1-open 3.2.2`, mediana de 10 ejecuciones sobre el clip de 11,065 s de LibriSpeech test-clean `6930-75918-0004`, y WER de corpus sobre 76 clips de test-clean de hasta 11,065 s (1.150 palabras):

| Metrica | Valor |
|---|---:|
| Tiempo de transcripcion (clip de 11,065 s) | 0,159 s (factor de tiempo real 0,0144) |
| Tiempo del encoder | 0,143 s |
| Memoria de dispositivo | 286,3 MB (211 grafos) |
| Tokens en el clip de benchmark | iguales que PyTorch FP32 |
| WER, 76 clips test-clean | 5,30 % (PyTorch FP32: 5,39 %) |

La model card menciona comparativas con un GGUF de 4 bits en transcribe.cpp y cifras publicadas de DEEPX en BENCHMARKS.md, pero no se incluyen esos números en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4) con firmware 2.7.6 y driver `dxm1-open` 3.2.2.
- Memoria de dispositivo: 286,3 MB para los 211 grafos DXNN.
- Host Linux con compilador C++20 y OpenMP; el benchmark usó un Ryzen 5 9600X con `OMP_NUM_THREADS=6`.
- Memoria de host: aproximadamente 19 MiB fijados para DMA en modo `WHISPER_MODE=fast`, por lo que `ulimit -l` debe permitir más de esa cantidad.
- No cabe en GPU consumer: está diseñado exclusivamente para la NPU DX-M1.
- Despliegue mediante el runner C++ de `src/` con dx-open-runtime; se planea un runner en Rust. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,159 s por clip de 11,065 s (RTF 0,0144); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseVoiceSmall-DX-M1 | no disponible | 11,065 s fijos (16 kHz) | WER 5,30 % test-clean; RTF 0,0144 en DX-M1 | funasr-model-license-1.1 | Hugging Face (Xylolabs) |
| FunAudioLLM/SenseVoiceSmall (FP32) | no disponible | no disponible | WER 5,39 % test-clean en el mismo conjunto | funasr-model-license-1.1 | Hugging Face |
| GGUF de 4 bits en transcribe.cpp | no disponible | no disponible | comparativa en BENCHMARKS.md (no incluida) | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha evaluado el idioma inglés; otros idiomas no fueron evaluados, aunque el vocabulario SentencePiece incluye tokens para chino, japonés, cantonés y coreano.
- La entrada tiene longitud fija de 177.040 muestras (11,065 s); los audios más cortos deben rellenarse y los más largos deben segmentarse.
- La cuantización INT8 y la ejecución en NPU pueden introducir diferencias frente a FP32 en dominios distintos de LibriSpeech test-clean; solo se reporta un conjunto de 76 clips.
- La licencia funasr-model-license-1.1 es una licencia propia de FunASR con condiciones específicas; debe revisarse el archivo LICENSE y NOTICE antes de uso comercial.
- El modelo base puede presentar sesgos y errores de transcripción propios de ASR entrenado principalmente con datos de lectura; riesgo de alucinación en audio ruidoso o con acentos no representados.
- Requiere hardware DEEPX DX-M1 y driver específico; no es portable a GPU o CPU sin reexportar los grafos.
- El runner C++ es una copia del runtime con el que se cronometró; el runner en Rust está planificado pero no disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SenseVoiceSmall-DX-M1
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall/tree/3847d57b6bdf2dd8875cb1508d2af43d80a16bf7
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-runtime/blob/main/driver/README.md
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: incluido en el repositorio del modelo (no se proporciona URL directa)
- LICENSE y NOTICE: incluidos en el repositorio del modelo
