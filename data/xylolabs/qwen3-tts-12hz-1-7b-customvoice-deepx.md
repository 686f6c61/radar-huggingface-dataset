# Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-DEEPX

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice-DEEPX es un empaquetado cuantizado en INT8 del modelo de sintesis de voz Qwen3-TTS-12Hz-1.7B-CustomVoice de Qwen, publicado por Xylolabs para su ejecucion en aceleradores NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. El pack contiene 51 grafos fusionados (28 capas Talker, 5 capas Code Predictor y 16 cabezas de codec) que permanecen residentes en 1,43 GiB de DRAM de la NPU, mientras que embeddings, atencion, RoPE, caches KV y el decodificador de forma de onda a 12 Hz se ejecutan en el host.

El modelo resuelve la sintesis de voz (text-to-speech) con voces personalizables, generando codigos de audio a 12 Hz que posteriormente se decodifican a audio de 24 kHz con el tokenizer de voz original de Qwen. Es relevante porque demuestra la viabilidad de ejecutar un TTS de 1,7B parametros en hardware de borde con NPU dedicada, manteniendo una fidelidad alta respecto al modelo FP32 de referencia (KL de 0,03489 en Talker y 0,04495 en Code Predictor, con top-1 del 93,5% y 79,3% respectivamente).

La ficha se centra en el pack DEEPX; el modelo base es Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice, con licencia Apache 2.0 heredada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de sintesis de voz (TTS) con arquitectura Talker + Code Predictor + cabezas de codec; 51 grafos fusionados en el pack DXNN v9 |
| Parametros totales | 1,7B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | no disponible (los benchmarks mencionan utterances en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack DXNN v9 (grafos fusionados) + ficheros auxiliares (prompt_embeds.f32, trailing.f32, pad_embed.f32); salida codes.u16 decodificada con el tokenizer de Qwen |
| Tamano del repo | 1,7 GB |
| Memoria residente en NPU | 1,43 GiB (51 grafos) |
| Frecuencia de codigos de audio | 12 Hz (80 ms por frame) |
| Frecuencia de audio de salida | 24 kHz (via tokenizer original) |
| Libreria | dxrt |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El pack DEEPX es una cuantizacion INT8 del modelo base Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (commit 0c0e3051f131). La arquitectura del modelo base combina un modulo Talker (28 capas), un Code Predictor (5 capas) y 16 cabezas de codec, que generan codigos de audio a 12 Hz. En el pack, estos 51 grafos fusionados se ejecutan en la NPU DX-M1, mientras que las operaciones de embeddings, atencion, RoPE, caches KV y el decodificador de forma de onda a 12 Hz se mantienen en el host.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica del pack es la fusion de grafos y la cuantizacion INT8 mediante DXNN v9, que permite mantener todos los grafos residentes en 1,43 GiB de DRAM de la NPU y ejecutar la inferencia con el runtime dx-open-runtime. El pack incluye un modo `--fast` con `--spin-us 2000` para reducir latencia.

## Capacidades

- Sintesis de voz (text-to-speech) con voces personalizables (CustomVoice).
- Generacion de codigos de audio a 12 Hz decodificables a 24 kHz mediante el tokenizer de voz de Qwen.
- Ejecucion en NPU DEEPX DX-M1 con el runtime dx-open-runtime (Linux, /dev/dxrt0).
- Soporte de prefill de prompt (10 tokens en 371,6 ms) y generacion por frames con limite configurable (`--max-frames`).
- Idiomas: no disponible; los benchmarks del pack incluyen utterances en ingles y coreano.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Sintesis de voz en dispositivos de borde: el pack permite ejecutar un TTS de 1,7B parametros en una tarjeta NPU DX-M1 M.2 con 1,43 GiB de memoria residente, adecuado para asistentes locales sin depender de la nube.
- Generacion de audio en tiempo casi real: con 85,27 ms por frame a 12 Hz (1,07x tiempo real), es viable para respuesta de voz en aplicaciones interactivas con latencia controlada.
- Voces personalizadas en aplicaciones de accesibilidad: el modelo base CustomVoice permite generar locuciones con voces especificas para lectores de pantalla o interfaces habladas.
- Integracion en pipelines de robotica o automocion: al ejecutarse en NPU de bajo consumo, puede integrarse en sistemas embebidos que requieren sintesis de voz local.
- Prototipado de asistentes conversacionales multilingues: los benchmarks en ingles y coreano sugieren soporte para al menos esos idiomas, util en demos y pruebas de concepto.
- Evaluacion de cuantizacion INT8 para TTS: el pack publica metricas de fidelidad frente a FP32 (KL, top-1, top-5) y round-trip ASR con Whisper, util para investigar el impacto de la cuantizacion en modelos de voz.
- Despliegue en entornos con requisitos de privacidad: al no requerir conexion externa, encaja en escenarios donde el audio no puede salir del dispositivo.

## Benchmarks y rendimiento

Medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6, dxm1-open 3.2.2, host Ryzen 5 9600X, Ubuntu 26.04.1 LTS) con `dx_open_tts --fast --spin-us 2000` (mediana de 5 ejecuciones) frente a PyTorch FP32, sobre 4 utterances en ingles y coreano (292 pasos Talker, 4.380 pasos Code Predictor):

| Metrica | Valor |
|---|---:|
| Memoria residente DX-M1 (51 grafos) | 1,43 GiB |
| Carga del pack / prefill de prompt de 10 tokens | 987 ms / 371,6 ms |
| Velocidad de decodificacion de codec (12 Hz, 80 ms/frame) | 85,27 ms/frame (1,07x tiempo real) |
| Reparto de firmware NPU (54 frames + prefill) | 4,30 s / 4,98 s wall |
| Talker KL / top-1 / top-5 vs FP32 | 0,03489 / 93,5% / 99,7% |
| Code Predictor KL / top-1 / top-5 vs FP32 | 0,04495 / 79,3% / 98,7% |
| Round-trip Whisper ASR (4 utterances EN/KO) | 3/4 exactas, 12/13 palabras en la cuarta |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al no tratarse de un modelo de lenguaje general.

## Requisitos de hardware

- NPU requerida: DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4), con firmware 2.7.6 y dxm1-open 3.2.2.
- Memoria residente en NPU: 1,43 GiB para los 51 grafos fusionados.
- Host: Linux con /dev/dxrt0; los benchmarks usan un Ryzen 5 9600X con Ubuntu 26.04.1 LTS.
- GPU consumer: no aplica; el pack esta disenado para NPU DEEPX, no para GPU NVIDIA/AMD.
- Despliegue: runtime dx-open-runtime (binario `dx_open_tts`), descarga del pack con `hf download`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga del pack 987 ms; prefill de 10 tokens 371,6 ms; decodificacion de codec 85,27 ms/frame (1,07x tiempo real); 4,98 s wall para 54 frames + prefill.
- El decodificador de forma de onda a 12 Hz y el tokenizer de voz de Qwen se ejecutan en el host, por lo que se requiere CPU suficiente para esa parte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice-DEEPX (este) | 1,7B (INT8) | no disponible | 85,27 ms/frame, KL Talker 0,03489 vs FP32 | Apache 2.0 | Hugging Face, requiere NPU DX-M1 |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (base) | 1,7B (FP32/FP16) | no disponible | Referencia FP32 del pack | Apache 2.0 | Hugging Face |
| Otros TTS de ~1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: el pack solo funciona en NPU DEEPX DX-M1 con firmware 2.7.6 y dxm1-open 3.2.2; no es portable a GPU ni CPU sin reconvertir.
- El decodificador de forma de onda y el tokenizer de voz se ejecutan en el host, por lo que el rendimiento depende tambien de la CPU.
- Fidelidad limitada en Code Predictor: top-1 del 79,3% frente a FP32, lo que puede introducir diferencias audibles respecto al modelo original.
- Round-trip ASR: 3 de 4 utterances exactas y 12/13 palabras en la cuarta, lo que indica errores ocasionales de pronunciacion o inteligibilidad.
- Idiomas soportados no documentados oficialmente; solo se evidencian ingles y coreano en los benchmarks.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos del pack; al ser un TTS, el riesgo principal es la generacion de audio incorrecto o ininteligible.
- Licencia Apache 2.0 heredada del modelo base; se debe revisar el fichero NOTICE para atribuciones.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice/tree/0c0e3051f131929182e2c023b9537f8b1c68adfe
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks cruzados entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-DEEPX/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-DEEPX/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-DEEPX/blob/main/NOTICE
