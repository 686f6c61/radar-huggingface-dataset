# Xylolabs/SenseVoiceSmall-DEEPX

## Resumen

SenseVoiceSmall-DEEPX es una exportación cuantizada a INT8 en formato DXNN del modelo de reconocimiento automático de voz FunAudioLLM/SenseVoiceSmall, publicada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. El paquete incluye los grafos compilados (211 grafos, 286,3 MB en dispositivo) que cubren las 70 capas del encoder y la cabeza CTC; el host se encarga del cálculo de características fbank, las LayerNorm, los taps FSMN y la decodificación CTC.

La relevancia del modelo radica en que demuestra inferencia de ASR en hardware de borde con NPU dedicada a un coste de 0,159 s para un clip de 11,065 s (RTF 0,0144) y una tasa de error de palabra del 5,30 % en un conjunto de 76 clips, ligeramente mejor que la referencia PyTorch FP32 (5,39 %). El repositorio ocupa 0,3 GB y está pensado para despliegues embebidos con el runtime C++ whisper_dx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Transformer con FSMN (base SenseVoiceSmall) + cabeza CTC |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio fijada a 177.040 muestras = 11,065 s a 16 kHz) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | en (según metadatos; el tokenizador base chn_jpn_yue_eng_ko_spectok.bpe.model sugiere cobertura multilingüe en el modelo original, pero la model card solo declara inglés) |
| Licencia | funasr-model-license-1.1 (FunASR Model Open Source License Agreement v1.1) |
| Formato de pesos | Grafos DXNN para NPU DEEPX DX-M1 (repositorio de 0,3 GB); no se distribuyen pesos safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base FunAudioLLM/SenseVoiceSmall es un encoder de reconocimiento de voz con capas Transformer (70 capas en la exportación) y mecanismos FSMN (Feedforward Sequential Memory Networks), seguido de una cabeza CTC para la transcripción. En esta exportación DEEPX, la NPU DX-M1 ejecuta la totalidad del encoder y la cabeza CTC en 211 grafos cuantizados a INT8, mientras que el host ejecuta el front-end fbank, las LayerNorm, los taps FSMN y la decodificación CTC. La entrada se estandariza a audio mono de 16 kHz con padding a 177.040 muestras (11,065 s).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base. La cuantización se ha realizado sin pérdida apreciable de precisión según los datos publicados: los tokens del clip de benchmark son idénticos a los de PyTorch FP32.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés con salida de IDs de token CTC decodificables mediante SentencePiece.
- Normalización inversa de texto (ITN) desactivada por defecto en el flujo de ejemplo; el pipeline permite el modo de decodificación rápido.
- Procesamiento de clips de hasta 11,065 s a 16 kHz mono (padding obligatorio).
- Ejecución en NPU de borde DEEPX DX-M1 con runtime C++ (dx-open-runtime) y driver dxm1-open.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción en dispositivos de borde: integración en equipos con NPU DX-M1 para dictado o subtitulado local con RTF de 0,0144 y 286,3 MB de memoria en dispositivo.
- Sistemas de voz para kioscos y terminales industriales: la ejecución íntegra en NPU reduce la dependencia de GPU y permite entornos sin conectividad.
- Pipelines de subtitulado por lotes: procesamiento de clips cortos (hasta 11 s) con el binario whisper_dx y salida en ids.txt para postprocesado.
- Evaluación de cuantización INT8 en ASR: comparación directa con la referencia PyTorch FP32 (WER 5,30 % frente a 5,39 %) para validar estrategias de compresión.
- Prototipado de ASR en C++20: el repositorio incluye src/whisper_dx.cpp y src/rt/dx_open_rt.cpp para compilar con g++ y OpenMP en Linux.
- Investigación en reconocimiento de voz en hardware especializado: permite medir latencia (encoder 0,143 s) y throughput en NPU PCIe 3.0 x4.

## Benchmarks y rendimiento

Datos publicados por el autor (DX-M1 M.2 PCIe 3.0 x4, firmware 2.7.6, Ryzen 5 9600X, dxm1-open 3.2.2; mediana de 10 ejecuciones sobre el clip 6930-75918-0004 de 11,065 s; WER sobre 76 clips, 1.150 palabras):

| Metric | Value |
|---|---:|
| Tiempo para clip de 11,065 s | 0,159 s (RTF 0,0144) |
| Tiempo del encoder | 0,143 s |
| Memoria en dispositivo | 286,3 MB (211 grafos) |
| Tokens del clip de benchmark | idénticos a PyTorch FP32 |
| WER (76 clips) | 5,30 % (PyTorch FP32: 5,39 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (formato M.2, PCIe 3.0 x4, firmware 2.7.6) con 286,3 MB de memoria en dispositivo.
- Driver dxm1-open (probado con versión 3.2.2) y runtime dx-open-runtime.
- Host Linux con g++ compatible con C++20, OpenMP y ffmpeg para conversión de audio a f32le mono 16 kHz.
- ~19 MiB de DMA fijada en modo WHISPER_MODE=fast (comprobar ulimit -l).
- No cabe en GPU de consumo: el formato DXNN está ligado a la NPU DX-M1; no se ofrecen opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,159 s por clip de 11,065 s (RTF 0,0144) en la configuración de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseVoiceSmall-DEEPX | no disponible | 11,065 s (177.040 muestras) | WER 5,30 % (76 clips), RTF 0,0144 | funasr-model-license-1.1 | Hugging Face, formato DXNN |
| FunAudioLLM/SenseVoiceSmall (FP32) | no disponible | no disponible | WER 5,39 % (76 clips) | funasr-model-license-1.1 | Hugging Face |
| Otros modelos ASR de borde | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se declara soporte de inglés en los metadatos, pese a que el tokenizador del modelo base cubre varios idiomas.
- La entrada está fijada a 177.040 muestras (11,065 s) con padding obligatorio; clips más largos requieren segmentación externa.
- La cuantización INT8 y la ejecución en NPU pueden introducir diferencias frente a FP32 en dominios no cubiertos por el conjunto de evaluación (76 clips, 1.150 palabras).
- Licencia funasr-model-license-1.1: revisar las condiciones de uso comercial antes de producción.
- Proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.; requiere hardware DX-M1 y driver dxm1-open.
- No se documentan sesgos específicos ni tasas de alucinación; el riesgo de error depende del dominio acústico y del idioma.
- Dependencia de SentencePiece (chn_jpn_yue_eng_ko_spectok.bpe.model) para decodificar ids.txt.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SenseVoiceSmall-DEEPX
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/sensevoicesmall-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- BENCHMARKS.md y LICENSE/NOTICE: incluidos en el repositorio de Hugging Face
