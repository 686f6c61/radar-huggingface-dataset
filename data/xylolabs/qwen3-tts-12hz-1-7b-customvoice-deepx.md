# Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-DEEPX

## Resumen

Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-DEEPX es un pack de cuantizacion INT8 en formato DXNN v9 del modelo de sintesis de voz Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice, preparado por Xylolabs para aceleradores neuronales DEEPX DX-M1. Se trata de un modelo de text-to-speech de 1.700 millones de parametros que emplea un codec de audio a 12 Hz (80 ms por trama) y una arquitectura tipo Talker con 28 capas mas un Code Predictor de 5 capas y 16 cabezas de codec.

El pack incluye 51 grafos fusionados que permanecen residentes en 1,43 GiB de DRAM del NPU DX-M1; las embeddings, la atencion, RoPE, las cachés KV y el decodificador de forma de onda a 24 kHz se ejecutan en el host. Es relevante porque demuestra la viabilidad de ejecutar TTS de 1,7B en hardware edge con NPU dedicado manteniendo una fidelidad frente a FP32 de 93,5% top-1 en el Talker y 79,3% en el Code Predictor, con una velocidad de decodificacion de 85,27 ms/trama (1,07x tiempo real).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Talker (28 capas) + Code Predictor (5 capas) + 16 cabezas de codec, con codec de audio a 12 Hz |
| Parametros totales | 1.700 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | no disponible (los benchmarks citan utterances en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN v9 (51 grafos fusionados) y pack de runtime para DEEPX DX-M1 |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice, es un sistema TTS de Qwen con 1.700 millones de parametros que genera tokens de audio a 12 Hz (80 ms por trama) y despues decodifica a forma de onda a 24 kHz mediante un speech tokenizer de 12 Hz. La arquitectura se compone de un Talker de 28 capas, un Code Predictor de 5 capas y 16 cabezas de codec; en este pack esas 51 piezas se exportan como grafos fusionados DXNN v9.

La cuantizacion a INT8 se genera presumiblemente con la herramienta tensix-bfp-gptq de Xylolabs, orientada a cuantizacion GPTQ/INT8 para NPUs. Respecto a los datos de entrenamiento originales (numero de tokens, composicion del dataset, RLHF/DPO) no se ha publicado informacion en la ficha proporcionada. El pack solo modifica la representacion numerica y el plan de ejecucion; no hay evidencia de reentrenamiento adicional.

## Capacidades

- Sintesis de voz (text-to-speech) con voces personalizadas (CustomVoice).
- Generacion de audio a 24 kHz mediante el speech tokenizer de 12 Hz del modelo base.
- Soporte de utterances multilingues (los benchmarks del pack incluyen ingles y coreano; los idiomas completos no estan especificados).
- Ejecucion en NPU DEEPX DX-M1 con todos los grafos residentes en 1,43 GiB de DRAM.
- Decodificacion de codigos `codes.u16` en host para generar el audio final.
- No se documenta soporte de tool calling, function calling ni agentes.

## Casos de uso

- **Sintesis de voz en dispositivos edge con NPU DX-M1**: el pack esta pensado para ejecutarse en tarjetas M.2 DX-M1 con `dx-open-runtime` (Linux, `/dev/dxrt0`, firmware 2.7.6) y permite generar audio 24 kHz a 1,07x tiempo real sin depender de GPU.
- **Integracion en asistentes offline**: al ser un TTS cuantizado INT8 con 1,43 GiB de huella en NPU, encaja en dispositivos de bajo consumo que requieren generacion de voz local sin conexion a la nube.
- **Prototipado de voces personalizadas**: el modelo base es CustomVoice, por lo que puede emplearse para clonar o seleccionar voces en aplicaciones de locucion automatica.
- **Accesibilidad y lectura de textos**: uso como motor de lectura en tiempo real para interfaces, con latencia controlada por el codec de 80 ms/trama.
- **Generacion de audio para videojuegos y aplicaciones interactivas**: la latencia de 85,27 ms/trama y la carga del pack de 987 ms lo hacen adecuado para lineas de dialogo pregrabadas o generadas al vuelo.
- **Canal de voz en telefonia/IVR**: combinado con ASR Whisper (validado en el pack con 3/4 transcripciones exactas), sirve para pipelines conversacionales completos en hardware dedicado.

## Benchmarks y rendimiento

Resultados medidos en DEEPX DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6, `dxm1-open 3.2.2`, host Ryzen 5 9600X, Ubuntu 26.04.1 LTS) con `dx_open_tts --fast --spin-us 2000` (mediana de 5 ejecuciones) frente a PyTorch FP32 sobre 4 utterances en ingles y coreano (292 pasos de Talker, 4.380 pasos de Code Predictor):

| Metrica | Valor |
|---|---:|
| Memoria residente DX-M1 (51 grafos) | 1,43 GiB |
| Carga del pack / prefill de prompt de 10 tokens | 987 ms / 371,6 ms |
| Velocidad de decodificacion del codec (12 Hz, 80 ms/trama) | 85,27 ms/trama (1,07x tiempo real) |
| Reparto de firmware NPU (54 tramas + prefill) | 4,30 s / 4,98 s wall |
| Talker KL / top-1 / top-5 vs FP32 | 0,03489 / 93,5% / 99,7% |
| Code Predictor KL / top-1 / top-5 vs FP32 | 0,04495 / 79,3% / 98,7% |
| Round-trip Whisper ASR (4 utterances EN/KO) | 3/4 exactas, 12/13 palabras en la cuarta |

No se publican resultados en benchmarks estandar de TTS (MOS, CMOS, WER de referencia) en la informacion disponible. Los datos de la tabla son mediciones del pack frente a FP32 del mismo modelo, no frente a otros sistemas TTS.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato M.2 (PCIe 3.0 x4), con firmware 2.7.6 y runtime `dxm1-open 3.2.2`.
- DRAM del NPU: 1,43 GiB para los 51 grafos residentes.
- Host Linux con el endpoint `/dev/dxrt0` y el binario `dx_open_tts` compilado desde XylolabsInc/dx-open-runtime; la atencion, RoPE, cachés KV, embeddings y el decodificador de 24 kHz corren en CPU del host.
- Host de referencia del benchmark: Ryzen 5 9600X con Ubuntu 26.04.1 LTS.
- No es compatible con GPU convencionales ni con llama.cpp/Ollama/vLLM: el formato DXNN v9 es especifico de DEEPX.
- Latencia observada: carga 987 ms, prefill de 10 tokens 371,6 ms, generacion 85,27 ms/trama (1,07x tiempo real) y 4,98 s wall para 54 tramas mas prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-DEEPX | 1,7B (INT8) | no disponible | 85,27 ms/trama en DX-M1; top-1 Talker 93,5% vs FP32 | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice | 1,7B (FP32/BF16) | no disponible | Referencia FP32 del pack | Apache 2.0 | Hugging Face |
| Otros TTS edge cuantizados | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados para modelos comparables de otros fabricantes (Kokoro, Piper, Coqui XTTS, etc.) en la informacion proporcionada, por lo que la comparativa se limita a la version original de Qwen frente al pack INT8.

## Limitaciones y advertencias

- La licencia Apache 2.0 proviene del modelo base Qwen; es permisiva para uso comercial, pero el aviso de marcas indica que es un proyecto comunitario independiente, no afiliado a DEEPX Co., Ltd.
- El pack solo es compatible con hardware DEEPX DX-M1 y el runtime `dx-open-runtime`; no funciona en GPU ni en otras NPU sin reconvertir.
- Fidelidad limitada en el Code Predictor (top-1 del 79,3%), lo que puede degradar la calidad percibida de algunas tramas de audio.
- La cuantizacion INT8 introduce desviacion frente a FP32 (KL del Talker de 0,03489), detectable en aplicaciones de alta exigencia auditiva.
- El pack no incluye el speech tokenizer de 12 Hz ni el decodificador de forma de onda: se deben descargar del repositorio base Qwen para generar audio 24 kHz.
- Los idiomas soportados no estan documentados en el pack; la validacion ASR solo cubre ingles y coreano con 4 utterances, por lo que el rendimiento en otros idiomas es desconocido.
- Al ser un modelo de 0 descargas y recien publicado (18-12-2026), carece de validacion de la comunidad y de benchmarks de MOS/calidad subjetiva.
- Riesgo de alucinacion o artefactos en el audio en entradas fuera de dominio; no hay datos de sesgo del modelo base en la ficha.

## Enlaces

- Hugging Face del pack: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice/tree/0c0e3051f131929182e2c023b9537f8b1c68adfe
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-tts-12hz-1.7b-customvoice-deepx/
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Suite abierta: https://github.com/XylolabsInc/dx-open-suite
- Herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-DEEPX/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-DEEPX/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-DEEPX/blob/main/NOTICE
