# Xylolabs/Qwen3-ASR-0.6B-DEEPX

## Resumen

Qwen3-ASR-0.6B-DEEPX es un paquete de cuantización INT8 en formato DXNN v9 del modelo de reconocimiento automático de voz Qwen/Qwen3-ASR-0.6B, publicado por Xylolabs. El objetivo es ejecutar el modelo completo (encoder de audio Conv2d/Transformer y decodificador de texto Qwen3) sobre aceleradores NPU DEEPX DX-M1 mediante el runtime abierto dx-open-runtime, sin necesidad de GPU ni CPU de altas prestaciones.

El paquete cubre ambos componentes en 319 grafos NPU con una ocupación residente de 1,156 GiB (0,181 GiB para el encoder de audio y 0,975 GiB para el decodificador de texto). Está pensado para despliegues de borde (edge) donde la transcripción de voz debe ejecutarse en hardware de bajo consumo con latencia controlada.

Su relevancia radica en que demuestra una ruta de cuantización y despliegue de un modelo ASR de 0,6B parámetros en NPUs especializadas, con métricas publicadas de fidelidad numérica frente a FP32 (coseno de 0,993 en el encoder) y de precisión de transcripción (WER del 0,00 % en la muestra evaluada).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder de audio Conv2d/Transformer + decodificador de texto Qwen3 (transformer) |
| Parámetros totales | 0,6B (modelo base Qwen3-ASR-0.6B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso emplea `--ctx 512` y `--max-new 96`) |
| Tipos de cuantización | INT8 (DXNN v9) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquetes DXNN v9 (`audio_pack`, `audio_graphs`, `text_pack`, `text_graphs`); 319 grafos NPU |
| Librería | dxrt |
| Tamaño del repositorio | 1,6 GB |
| Memoria residente en NPU | 1,156 GiB (0,181 GiB audio + 0,975 GiB texto) |
| Hardware objetivo | DEEPX DX-M1 (M.2, PCIe Gen3 x4) |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-0.6B combina un encoder de audio de tipo Conv2d/Transformer con un decodificador de texto basado en Qwen3. En esta versión DEEPX, ambos componentes se han convertido a grafos DXNN v9 cuantizados a INT8 para su ejecución en NPUs DX-M1: 319 grafos en total, repartidos entre el encoder de audio y el decodificador de texto.

La inferencia se realiza mediante el runtime dx-open-runtime, compilando los ejecutables `qwen3_asr_enc.cpp` y `dxm1_new_rt.cpp`. La entrada de audio se procesa como espectrograma mel de 128 bins y se integra en el decodificador mediante audio token splice con el token `151676`. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos, ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático de voz (ASR) a partir de espectrogramas mel de 128 bins.
- Transcripción de audio a texto mediante un pipeline encoder-decoder con splice de tokens de audio.
- Ejecución completa en NPU DEEPX DX-M1, incluyendo encoder y decodificador.
- Cuantización INT8 con fidelidad numérica documentada frente a FP32 (coseno de 0,993 en el encoder de audio).
- Prefill y decodificación autoregresiva con parámetros configurables de contexto (`--ctx`) y longitud máxima de generación (`--max-new`).
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Transcripción de voz en dispositivos de borde: el paquete está diseñado para ejecutarse en NPUs DX-M1 de bajo consumo, lo que permite integrar ASR en equipos embebidos sin GPU ni conexión a la nube, con una ocupación residente de 1,156 GiB.
- Subtitulado y actas en tiempo casi real: con un factor de tiempo real de 0,1710 en extremo a extremo (1,89 s para un audio de 11,065 s), el modelo es adecuado para transcripción diferida de fragmentos cortos en aplicaciones de actas o subtítulos.
- Procesamiento por lotes en kioscos o terminales: el decodificador alcanza 35,47 tokens por segundo, suficiente para transcribir consultas de voz en sistemas de atención presencial con hardware dedicado.
- Integración en pipelines de voz para asistentes locales: el formato de paquetes DXNN y el runtime abierto permiten incrustar la transcripción como etapa previa a un motor de intenciones o a un LLM local.
- Evaluación y benchmarking de NPUs: el repositorio incluye métricas reproducibles (latencia del encoder, TTFT, velocidad de decodificación, WER) que sirven para comparar el rendimiento de DX-M1 frente a otras NPUs en cargas ASR.
- Investigación en cuantización INT8 para ASR: la comparación documentada frente a FP32 (coseno de 0,993 y WER del 0,00 % en la muestra) permite estudiar el impacto de la cuantización en modelos de reconocimiento de voz.

## Benchmarks y rendimiento

Mediciones realizadas en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con `dxm1-open 3.0.0`, mediana de 10 ejecuciones sobre una locución de LibriSpeech `test-clean` de 11,065 s (144 tokens de audio, 36 tokens de salida).

| Métrica | Valor |
|---|---|
| Memoria residente en DX-M1 | 1,156 GiB (0,181 GiB audio + 0,975 GiB texto) |
| Latencia del encoder de audio (11,065 s) | 351,85 ms (factor de tiempo real 0,0318) |
| TTFT del decodificador de texto | 522,61 ms |
| Velocidad de decodificación | 35,47 tokens por segundo |
| Latencia de transcripción extremo a extremo | 1.891,62 ms (factor de tiempo real 0,1710) |
| Coseno del encoder de audio frente a FP32 | 0,993000 |
| WER de transcripción frente a FP32 y verdad | 0,00 % (36/36 tokens exactos) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 en formato M.2 con interfaz PCIe Gen3 x4.
- Memoria residente en NPU: 1,156 GiB (0,181 GiB para el encoder de audio y 0,975 GiB para el decodificador de texto).
- No requiere GPU dedicada; la inferencia se ejecuta íntegramente en la NPU DX-M1.
- Host de referencia en las mediciones: Ryzen 5 9600X con firmware 2.7.6.
- Runtime: dx-open-runtime, con los ejecutables `qwen3_asr_enc` y `dxm1_new_rt` compilados a partir de `src/qwen3_asr_enc.cpp` y `src/dxm1_new_rt.cpp`.
- Despliegue: no se documentan opciones para vLLM, llama.cpp, Ollama o TGI; el único runtime soportado en la información disponible es dx-open-runtime sobre DX-M1.
- Latencia y throughput medidos: 351,85 ms de encoder para 11,065 s de audio, 522,61 ms de TTFT, 35,47 tokens/s de decodificación y 1.891,62 ms extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-DEEPX | 0,6B | No disponible | DXNN v9 INT8 / NPU DX-M1 | Apache 2.0 | Hugging Face (Xylolabs) |
| Qwen/Qwen3-ASR-0.6B | 0,6B | No disponible | Pesos originales del modelo base | Apache 2.0 | Hugging Face (Qwen) |
| Otras variantes cuantizadas de Qwen3-ASR-0.6B | 0,6B | No disponible | No disponible | Apache 2.0 (heredada) | No disponible |

La comparación se limita al modelo base y a esta variante cuantizada, ya que no se dispone de datos de otros modelos ASR de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- Los datos de rendimiento proceden de una única locución de LibriSpeech `test-clean`; el repositorio menciona un WER sobre 5 clips en BENCHMARKS.md, pero no se incluye en la información disponible.
- No se documentan los idiomas soportados; el modelo base Qwen3-ASR podría tener cobertura multilingüe, pero no se confirma en esta ficha.
- La cuantización INT8 introduce una desviación numérica frente a FP32 (coseno de 0,993 en el encoder); aunque el WER medido es del 0,00 % en la muestra, no se garantiza la misma fidelidad en otros dominios o acentos.
- El paquete está acoplado al hardware DEEPX DX-M1 y al runtime dx-open-runtime; no es portable a GPU, CPU u otras NPUs sin reconversión.
- El proyecto es una iniciativa comunitaria independiente y no está afiliado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el archivo NOTICE.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de contexto más allá de los parámetros de ejecución (`--ctx 512`, `--max-new 96` en el ejemplo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-ASR-0.6B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B/tree/5eb144179a02acc5e5ba31e748d22b0cf3e303b0
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks cruzados entre NPUs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets y herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-ASR-0.6B-DEEPX/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3-ASR-0.6B-DEEPX/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3-ASR-0.6B-DEEPX/blob/main/NOTICE
