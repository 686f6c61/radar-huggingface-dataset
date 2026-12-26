# Xylolabs/Qwen3-TTS-12Hz-0.6B-CustomVoice-DEEPX

## Resumen

Qwen3-TTS-12Hz-0.6B-CustomVoice-DEEPX es un paquete cuantizado en INT8 del modelo de sintesis de voz Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice, publicado por Xylolabs para su ejecucion en NPUs DEEPX DX-M1. Incluye 51 grafos fusionados (28 capas Talker, 5 capas Code Predictor y 16 cabezas de codec) empaquetados en formato DXNN v9, pensados para permanecer residentes en 0.53 GiB de DRAM de la NPU, mientras embeddings, atencion, RoPE, caches KV y el decodificador de forma de onda de 12 Hz se ejecutan en el host.

El uso de este modelo no es directo con frameworks convencionales: requiere la libreria dxrt y el runtime dx-open-runtime sobre Linux, con un dispositivo /dev/dxrt0 y el firmware dxm1-open 3.2.2 (firmware 2.7.6). Su relevancia reside en demostrar que un modelo TTS de 0.6B puede ejecutarse en una NPU de borde con cuantizacion INT8 y calidad cercana a FP32 (top-1 de 97.6 % en Talker y 88.6 % en Code Predictor frente a FP32).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de audio basado en transformador (28 capas Talker, 5 capas Code Predictor, 16 cabezas de codec) |
| Parametros totales | 0.6B (modelo base Qwen3-TTS-12Hz-0.6B-CustomVoice) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | no disponible (la evaluacion incluye utterances en ingles y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete DXNN (graficos) y ficheros ascendentes del tokenizer de 12 Hz; no disponible el formato de pesos interno |

## Arquitectura y entrenamiento

La arquitectura subyacente proviene del modelo base Qwen3-TTS-12Hz-0.6B-CustomVoice: un modelo TTS con un Talker de 28 capas y un Code Predictor de 5 capas que generan codigos de audio a 12 Hz (80 ms por frame), decodificados a forma de onda a 24 kHz mediante el tokenizer ascendente. La variante DEEPX es una cuantizacion INT8 (DXNN v9) compilada para NPU DX-M1; no se ha entrenado de nuevo. Todos los 51 grafos fusionados residen en la NPU, mientras que embeddings, atencion, RoPE, caches KV y el decodificador de 12 Hz permanecen en el host.

No se dispone de informacion sobre los datos de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada. La innovacion destacable es el empaquetado DXNN v9 con todos los grafos residentes en 0.53 GiB de DRAM de la NPU, con un reparto host/NPU explicito.

## Capacidades

- Sintesis de voz texto-a-voz a 24 kHz con tokenizer de 12 Hz.
- Generacion de voz personalizada (CustomVoice) segun el modelo base.
- Ejecucion en NPU DEEPX DX-M1 mediante dx-open-runtime y la libreria dxrt.
- Inferencia INT8 con fidelidad cercana a FP32: KL 0.00520 / top-1 97.6 % en Talker y KL 0.01137 / top-1 88.6 % en Code Predictor.
- Modo de ejecucion con `--fast --spin-us 2000` para reducir latencia.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Sintesis de voz embebida en dispositivos de borde: el pack reside en 0.53 GiB de DRAM de la NPU DX-M1, lo que permite despliegue en hardware con firmware 2.7.6 y PCIe 3.0 x4.
- Sistemas de voz personalizada en entornos Linux: se puede generar voz con el modelo base CustomVoice usando el tokenizer ascendente de Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice.
- Evaluacion de calidad de cuantizacion INT8 frente a FP32: los benchmarks incluidos (KL, top-1, top-5) sirven para validar el impacto de la cuantizacion en pipelines de produccion.
- Integracion en pipelines de runtime propio: la API de `dx_open_tts` acepta prompt embeds, trailing y pad embed, lo que permite construir el front-end de texto a embeddings en el host.
- Pruebas de latencia y real-time para audios cortos: los resultados miden decodificacion a 59.88 ms/frame con 0.75x tiempo real en el codec de 12 Hz.
- Validacion automatica con ASR: el paquete reporta round-trip Whisper ASR con 3/4 utterances exactas y una desviacion de un caracter, util para control de calidad.
- Demostraciones y entornos de investigacion con NPUs DEEPX: el modelo zoo y dx-open-suite facilitan la reproducibilidad del pipeline.

## Benchmarks y rendimiento

Medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6, dxm1-open 3.2.2, host Ryzen 5 9600X, Ubuntu 26.04.1 LTS) con `dx_open_tts --fast --spin-us 2000`, frente a PyTorch FP32 en 4 utterances en ingles y coreano (337 pasos Talker, 5,055 pasos Code Predictor):

| Metrica | Valor |
|---|---:|
| Memoria residente DX-M1 (51 grafos) | 0.53 GiB |
| Carga del pack / prefill de prompt de 10 tokens | 408.9 ms / 143.7 ms |
| Velocidad de decodificacion del codec (12 Hz, 80 ms/frame) | 59.88 ms/frame (0.75x tiempo real) |
| Reparto de firmware NPU (65 frames + prefill) | 3.39 s / 4.04 s wall |
| Talker KL / top-1 / top-5 frente a FP32 | 0.00520 / 97.6 % / 100.0 % |
| Code Predictor KL / top-1 / top-5 frente a FP32 | 0.01137 / 88.6 % / 99.8 % |
| Round-trip Whisper ASR (4 utterances EN/KO) | 3/4 exactas, 1 caracter de error en la cuarta |

No se han publicado resultados de MMLU, HumanEval ni GSM8K; el modelo es TTS y no aplica.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4) con firmware 2.7.6 y dxm1-open 3.2.2; los 51 grafos ocupan 0.53 GiB de DRAM de la NPU.
- Host Linux con dispositivo /dev/dxrt0; el host ejecuta embeddings, atencion, RoPE, caches KV y el decodificador de 12 Hz.
- No se especifica VRAM de GPU; el despliegue no usa CUDA en la configuracion documentada.
- No cabe en GPU de consumo convencional mediante este paquete: el formato DXNN solo esta disponible para NPU DEEPX.
- Opciones de despliegue: dx-open-runtime (binario `dx_open_tts`) y la libreria dxrt; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: carga 408.9 ms, prefill 143.7 ms, decodificacion 59.88 ms/frame (0.75x tiempo real) y 3.39 s de firmware NPU sobre 4.04 s wall.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-CustomVoice (base) | 0.6B | no disponible | Referencia FP32 | Apache-2.0 | Hugging Face, uso general |
| Qwen3-TTS-12Hz-0.6B-CustomVoice-DEEPX | 0.6B | no disponible | INT8: Talker top-1 97.6 %, Code Predictor top-1 88.6 % | Apache-2.0 | Paquete DXNN para NPU DX-M1 |
| Otras alternativas TTS de 0.6B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia de hardware especifico: requiere NPU DEEPX DX-M1, firmware 2.7.6, dxm1-open 3.2.2 y Linux con /dev/dxrt0; no es portable a GPU ni CPU convencionales.
- La cuantizacion INT8 introduce desviaciones frente a FP32 (KL 0.01137 en Code Predictor y 1 caracter de error ASR en una de cuatro utterances); hay que validar en el dominio de uso.
- No se documentan sesgos conocidos; al ser un modelo TTS, existe riesgo de uso indebido para suplantacion de voz.
- No se especifican idiomas soportados oficialmente; la evaluacion se limita a ingles y coreano con 4 utterances, lo que es una muestra pequena.
- Los datos de rendimiento provienen de un entorno concreto (Ryzen 5 9600X, Ubuntu 26.04.1 LTS, PCIe 3.0 x4) y pueden variar en otros equipos.
- La licencia Apache-2.0 se hereda del modelo base; el proyecto es independiente de DEEPX Co., Ltd.
- No se documentan capacidades de tool calling, agentes ni contexto largo, por lo que no es adecuado para tareas distintas de TTS.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-0.6B-CustomVoice-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice/tree/85e237c12c027371202489a0ec509ded67b5e4b5
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-tts-12hz-0.6b-customvoice-deepx/
- dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks cruzados NPU: https://github.com/XylolabsInc/npu-benchmarks
- Benchmarks del repo: BENCHMARKS.md (en la raiz del repositorio de Hugging Face)
- Licencia: LICENSE y NOTICE (en la raiz del repositorio de Hugging Face)
