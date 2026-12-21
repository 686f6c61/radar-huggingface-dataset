# Xylolabs/SenseVoiceSmall-DX-M1

## Resumen

SenseVoiceSmall-DX-M1 es una versión cuantizada a INT8 del modelo de reconocimiento automático del habla FunAudioLLM/SenseVoiceSmall, empaquetada en grafos DXNN para la NPU DEEPX DX-M1 y distribuida por Xylolabs bajo la librería dxrt. El objetivo es ejecutar ASR sobre hardware de borde especializado en lugar de GPU o CPU, manteniendo la precisión del modelo original.

La NPU ejecuta las 70 capas del encoder y la cabeza CTC, mientras que el host se encarga del cálculo de características fbank, las LayerNorm, los taps FSMN y la decodificación CTC. El repositorio ocupa 0,3 GB y está pensado para despliegues Linux con el runtime dx-open-runtime y el driver dxm1-open.

Su relevancia radica en que demuestra una cuantización INT8 funcional de un modelo de voz con una degradación mínima de precisión: el WER medido en 76 clips es del 5,30 %, frente al 5,39 % del modelo PyTorch en FP32. Es un proyecto comunitario independiente, no afiliado a DEEPX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Transformer con FSMN (modelo base SenseVoiceSmall), cuantizado a INT8 en grafos DXNN para NPU DX-M1 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; la entrada de audio se rellena a 177.040 muestras (11,065 s a 16 kHz) |
| Tipos de cuantizacion | INT8 (grafos DXNN) |
| Idiomas soportados | inglés (según la model card); el tokenizador del modelo base cubre chino, japonés, cantonés, inglés y coreano |
| Licencia | funasr-model-license-1.1 (FunASR Model Open Source License Agreement v1.1) |
| Formato de pesos | Grafos DXNN (dxnn) para NPU DX-M1; tokenizador SentencePiece BPE del modelo base |

## Arquitectura y entrenamiento

El modelo es una cuantización INT8 del checkpoint SenseVoiceSmall de FunAudioLLM (commit `3847d57b6bdf`). La arquitectura subyacente es un encoder de 70 capas con mecanismos FSMN (Feedforward Sequential Memory Networks) y una cabeza CTC para la salida de tokens. En esta versión, la NPU DX-M1 ejecuta íntegramente el encoder y la cabeza CTC, mientras que el host realiza el preprocesado (fbank), las LayerNorm, los taps FSMN y la decodificación CTC.

No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la documentación proporcionada. La cuantización se realizó mediante grafos DXNN generados para el runtime dx-open-runtime. Los benchmarks reportados indican que la cuantización INT8 preserva los tokens de salida respecto al modelo PyTorch FP32 en el clip de referencia.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, con salida de IDs de tokens decodificables mediante SentencePiece.
- Procesamiento de audio de 16 kHz mono, con entrada rellenada a 177.040 muestras (11,065 s).
- Ejecución acelerada en NPU DEEPX DX-M1 mediante grafos DXNN, con el encoder y la cabeza CTC en dispositivo.
- Decodificación CTC en host, con soporte para desactivar la normalización inversa de texto (ITN off).
- Modo de ejecución `fast` con fijación de DMA (~19 MiB), orientado a baja latencia.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción en dispositivos de borde: el modelo ejecuta el encoder completo en la NPU DX-M1 con un RTF de 0,0144, lo que permite transcribir audio en tiempo real en equipos embebidos sin GPU.
- Procesamiento por lotes de grabaciones cortas: con 11,065 s de ventana de entrada y 0,159 s de tiempo de inferencia por clip, es adecuado para transcribir grandes volúmenes de audio de duración acotada en servidores con NPU.
- Integración en pipelines Linux con C++20: el ejemplo de uso compila `whisper_dx.cpp` con OpenMP y el runtime dx-open-runtime, lo que facilita su incorporación en aplicaciones nativas.
- Evaluación de cuantización INT8 en hardware especializado: sirve como referencia para medir la degradación de WER (5,30 % frente a 5,39 % en FP32) en despliegues de borde.
- Sistemas de dictado o subtitulado local: al no requerir GPU y consumir 286,3 MB de memoria de dispositivo, encaja en equipos con NPU M.2 de bajo consumo.
- Investigación en ASR con modelos SenseVoice: permite reproducir la decodificación con el tokenizador SentencePiece del modelo base y comparar resultados con la versión PyTorch.

## Benchmarks y rendimiento

Datos reportados por el autor en DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), Ryzen 5 9600X, `dxm1-open 3.2.2`, mediana de 10 ejecuciones sobre el clip `6930-75918-0004` (11,065 s) y WER sobre 76 clips (≤ 11,065 s, 1.150 palabras):

| Metrica | Valor |
|---|---|
| Tiempo del clip (11,065 s) | 0,159 s (RTF 0,0144) |
| Tiempo del encoder | 0,143 s |
| Memoria de dispositivo | 286,3 MB (211 grafos) |
| Tokens del clip de benchmark | iguales que PyTorch FP32 |
| WER (76 clips) | 5,30 % (PyTorch FP32: 5,39 %) |

## Requisitos de hardware

- NPU DEEPX DX-M1 (formato M.2, PCIe 3.0 x4) con firmware 2.7.6 y driver dxm1-open.
- Memoria de dispositivo: 286,3 MB para 211 grafos DXNN.
- Host Linux con compilador C++20, OpenMP y el runtime dx-open-runtime.
- En modo `fast`, se fijan ~19 MiB de DMA; es necesario revisar `ulimit -l`.
- No se documenta soporte para GPU consumer (RTX 4090, etc.) ni para despliegue con vLLM, llama.cpp, Ollama o TGI; el runtime es específico de DEEPX.
- Latencia y throughput: 0,159 s por clip de 11,065 s (RTF 0,0144) en la configuración de benchmark indicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseVoiceSmall-DX-M1 | no disponible | audio de 11,065 s (177.040 muestras) | WER 5,30 % (76 clips), RTF 0,0144 en DX-M1 | funasr-model-license-1.1 | Hugging Face (Xylolabs) |
| FunAudioLLM/SenseVoiceSmall (FP32) | no disponible | audio de 11,065 s | WER 5,39 % (76 clips) en PyTorch FP32 | funasr-model-license-1.1 | Hugging Face (FunAudioLLM) |
| Alternativas ASR de borde | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card declara únicamente inglés como idioma soportado, aunque el tokenizador del modelo base cubre más idiomas.
- La entrada está limitada a clips de hasta 11,065 s (177.040 muestras a 16 kHz); no se documenta manejo de audio más largo.
- La licencia funasr-model-license-1.1 impone restricciones; es necesario revisar el archivo LICENSE y NOTICE antes de uso comercial.
- El proyecto es comunitario e independiente, no afiliado ni respaldado por DEEPX Co., Ltd.
- El despliegue está atado al hardware DX-M1 y al runtime dx-open-runtime; no hay soporte documentado para GPU o CPU genéricas.
- No se reportan datos sobre sesgos, riesgo de alucinación ni comportamiento fuera del dominio de ASR en inglés.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/SenseVoiceSmall-DX-M1
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall/tree/3847d57b6bdf2dd8875cb1508d2af43d80a16bf7
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets y método de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
