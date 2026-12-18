# Xylolabs/Qwen3-TTS-12Hz-0.6B-CustomVoice-DEEPX

## Resumen

Qwen3-TTS-12Hz-0.6B-CustomVoice-DEEPX es un paquete de cuantizacion INT8 en formato DXNN v9 del modelo de sintesis de voz Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice, publicado por Xylolabs para su ejecucion en aceleradores NPU DEEPX DX-M1 mediante el runtime abierto dx-open-runtime. El modelo original es un sistema text-to-speech de Qwen con 0,6 mil millones de parametros y un codec de 12 Hz (80 ms por trama) que genera audio a 24 kHz a partir de codigos de habla.

La relevancia de este paquete es que compila las 51 grafos fusionados del modelo (28 capas Talker, 5 capas Code Predictor y 16 cabezas de codec) para que residan integramente en la DRAM de la NPU DX-M1, ocupando 0,53 GiB, mientras que las embeddings, la atencion, RoPE, las caches KV y el decodificador de forma de onda de 12 Hz se ejecutan en el host. Esto permite desplegar TTS de calidad en hardware de borde con bajo consumo, algo poco habitual en modelos de sintesis de voz de este tamano.

El paquete se distribuye bajo licencia Apache 2.0 heredada del modelo base y esta pensado para entornos Linux con acceso a `/dev/dxrt0`, firmware 2.7.6 y la libreria `dxm1-open 3.2.2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS con capas Talker (28) y Code Predictor (5) mas 16 cabezas de codec; empaquetado como 51 grafos DXNN v9 |
| Parametros totales | 0,6 B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | no disponible en la model card; los benchmarks cubren ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN v9 (pack de grafos para NPU DEEPX DX-M1); el decodificador de waveform de 12 Hz se toma del modelo base en Hugging Face |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-0.6B-CustomVoice es un sistema de sintesis de voz autoregresivo con dos componentes principales: un modulo Talker que predice codigos de habla a 12 Hz y un Code Predictor que refina dichos codigos, seguido de un codec de 12 Hz que convierte los codigos en audio de 24 kHz. El paquete DEEPX cuantiza a INT8 las 51 grafos fusionados resultantes (28 capas Talker, 5 capas Code Predictor y 16 cabezas de codec) y las mantiene residentes en la NPU, delegando en el host las operaciones no compiladas: embeddings, atencion, RoPE, caches KV y el decodificador de waveform.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable de este paquete es la compilacion a DXNN v9 con cuantizacion INT8 y la verificacion de paridad numerica frente a PyTorch FP32: KL de 0,00520 en Talker y 0,01137 en Code Predictor, con top-1 del 97,6 % y 88,6 % respectivamente.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con salida de audio a 24 kHz.
- Generacion de codigos de habla a 12 Hz (80 ms por trama) mediante el codec integrado.
- Voz personalizada (CustomVoice) segun el modelo base.
- Ejecucion en NPU DEEPX DX-M1 con el runtime dx-open-runtime en Linux.
- Decodificacion de codigos `codes.u16` (`[frames, 16]`) a audio mediante el tokenizer de 12 Hz del modelo base.
- Soporte multilingue: los benchmarks publicados cubren ingles y coreano; no se detalla la lista completa de idiomas.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Asistentes de voz en dispositivos de borde: el paquete permite ejecutar TTS en una NPU DX-M1 de bajo consumo con 0,53 GiB de DRAM residente, adecuado para altavoces inteligentes, wearables o terminales industriales sin GPU.
- Generacion de locuciones para contenido en tiempo casi real: con 59,88 ms por trama de 80 ms (0,75x tiempo real) el modelo puede producir voz sintetica para narracion de noticias, audiolibros o avisos, aceptando un ligero retardo en la reproduccion.
- Sistemas de atencion al cliente con voz personalizada: el modo CustomVoice del modelo base permite clonar o definir una voz de marca para respuestas habladas en centros de contacto.
- Integracion en pipelines de accesibilidad: conversion de texto a voz para lectores de pantalla en entornos Linux embebidos donde no hay GPU disponible.
- Prototipado de interfaces conversacionales multilingues: los benchmarks en ingles y coreano indican viabilidad para aplicaciones de voz en ambos idiomas antes de escalar a otros.
- Evaluacion de hardware NPU para TTS: el paquete sirve como referencia para medir latencia, throughput y paridad numerica de modelos de voz en aceleradores DEEPX frente a FP32 en CPU/GPU.
- Generacion de avisos y alertas en entornos industriales: el bajo consumo de la NPU y la residencia completa en DRAM permiten sintetizar mensajes de voz en equipos con recursos limitados.

## Benchmarks y rendimiento

Datos medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6, `dxm1-open 3.2.2`, host Ryzen 5 9600X, Ubuntu 26.04.1 LTS) con `dx_open_tts --fast --spin-us 2000` frente a PyTorch FP32, sobre 4 enunciados en ingles y coreano (337 pasos Talker, 5.055 pasos Code Predictor):

| Metrica | Valor |
|---|---|
| Memoria residente DX-M1 (51 grafos) | 0,53 GiB |
| Carga del pack / prefill de prompt de 10 tokens | 408,9 ms / 143,7 ms |
| Velocidad de decodificacion del codec (12 Hz, 80 ms/trama) | 59,88 ms/trama (0,75x tiempo real) |
| Reparto de firmware NPU (65 tramas + prefill) | 3,39 s / 4,04 s de tiempo real |
| Talker KL / top-1 / top-5 vs FP32 | 0,00520 / 97,6 % / 100,0 % |
| Code Predictor KL / top-1 / top-5 vs FP32 | 0,01137 / 88,6 % / 99,8 % |
| Round-trip Whisper ASR (4 enunciados EN/KO) | 3/4 exactos, 1 caracter de diferencia en el cuarto |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo es de sintesis de voz y no de texto.

## Requisitos de hardware

- VRAM/DRAM de NPU: 0,53 GiB residentes en la DX-M1 para los 51 grafos INT8.
- GPU recomendadas: no aplica; el paquete esta disenado para la NPU DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4).
- Compatibilidad con GPU de consumo: no aplica en este formato DXNN; para ejecutar el modelo base en GPU habria que usar los pesos originales de Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice.
- Opciones de despliegue: `dx_open_tts` de dx-open-runtime sobre Linux con `/dev/dxrt0`, firmware 2.7.6 y `dxm1-open 3.2.2`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 59,88 ms por trama de 80 ms (0,75x tiempo real); carga del pack en 408,9 ms y prefill de 10 tokens en 143,7 ms; 3,39 s de firmware NPU sobre 4,04 s de tiempo real para 65 tramas mas prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-CustomVoice-DEEPX (este) | 0,6 B | no disponible | DXNN v9 INT8 para NPU DX-M1 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice (base) | 0,6 B | no disponible | Pesos originales para GPU/CPU | Apache 2.0 | Hugging Face |
| Otros TTS de 0,5-1 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos TTS de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete solo funciona en NPU DEEPX DX-M1 con Linux, `/dev/dxrt0`, firmware 2.7.6 y `dxm1-open 3.2.2`; no es portable a GPU o CPU sin usar el modelo base.
- La decodificacion del codec a 0,75x tiempo real implica que la sintesis es mas lenta que la reproduccion en tiempo real, lo que puede requerir buffering en aplicaciones en directo.
- Los benchmarks de calidad solo cubren 4 enunciados en ingles y coreano; el rendimiento en otros idiomas no esta verificado.
- La paridad numerica frente a FP32 no es exacta (top-1 del 88,6 % en Code Predictor), por lo que puede haber diferencias audibles menores respecto al modelo original.
- No se documentan sesgos conocidos, tasas de alucinacion en texto ni restricciones adicionales de licencia mas alla de Apache 2.0.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de dicha empresa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-0.6B-CustomVoice-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Revision del modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice/tree/85e237c12c027371202489a0ec509ded67b5e4b5
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks cruzados entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets y utilidades: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa proporcionada)
- Licencia: LICENSE y NOTICE (referenciados en la model card, sin URL directa proporcionada)
