# Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-Tenstorrent-Tensix es una cuantizacion de Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice, un modelo de sintesis de voz (text-to-speech) de 1.700 millones de parametros desarrollado originalmente por Qwen, adaptado por Xylolabs para ejecutarse en NPUs Tenstorrent Tensix. El modelo resuelve la generacion de audio hablado a partir de texto con voces predefinidas ("custom voice") y soporte multicanal de idiomas.

La relevancia de esta variante radica en que lleva un modelo TTS de 1,7B a hardware acelerador no-GPU (Blackhole p300c) mediante cuantizacion en formato block-floating-point (bfloat4_b y bfloat8_b) y empaquetado de tiles TT-NN. Se distribuye en dos carpetas (`bfp4-packed` de 1.967,99 MiB y `bfp8-packed` de 2.639,99 MiB), ambas cargables con `tensix-runner`, y mantiene la licencia Apache 2.0 del modelo base.

El repositorio es independiente y no esta afiliado a Tenstorrent Inc. Su uso principal es inferencia TTS en chips Tenstorrent, no en GPU convencionales, lo que acota su publico a desarrolladores con acceso a ese hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS con componentes talker, code predictor y speech decoder (arquitectura exacta del modelo base no disponible) |
| Parametros totales | 1,7 mil millones (segun nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat4_b (talker attention/MLP en bfp4), bfloat8_b (code predictor y speech decoder), bf16 para heads/text proj/resto; carpetas `bfp4-packed` y `bfp8-packed` |
| Idiomas soportados | No disponible (el parametro `--language` existe y por defecto es `auto`) |
| Licencia | apache-2.0 |
| Formato de pesos | Tensix tiles empaquetados (TT-NN) con `tensix_pack.json` y `quant4.json`; safetensors declarado en tags |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice es un sistema text-to-speech de 1,7B parametros. La adaptacion de Xylolabs no reentrena el modelo: aplica cuantizacion GPTQ calibrada con texto en ingles para la variante `bfp4-packed`, y cuantiza capas concretas segun la tabla de carpetas. En `bfp4-packed`, las capas de atencion y MLP del talker se almacenan en bfloat4_b, mientras que el code predictor y el speech decoder usan bfloat8_b; cabezas, proyeccion de texto y el resto quedan en bf16. En `bfp8-packed`, talker, code predictor y speech decoder usan bfloat8_b.

Los pesos se empaquetan como tiles TT-NN especificos de Tensix y se cargan con `tensix-runner` (v0.4.0 o superior) o se desempaquetan con `tensix-bfp-gptq`. El repositorio incluye un comando `check --host` que relee los 900 tensores de cada carpeta sobre sus rejillas BFP/bf16. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni uso de RLHF/DPO en el modelo base.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en ingles, con salida a fichero WAV.
- Seleccion de voz mediante el parametro `--speaker` entre voces incorporadas (ejemplo documentado: `ryan`).
- Parametro `--language` para seleccion de idioma, con valor por defecto `auto`.
- Modo de ejecucion eager y modo traced (`--kernels`), con resultado bit-exacto en greedy frente a eager sobre equivalentes desempaquetados.
- Integracion con agentes de codigo mediante un prompt de arranque rapido.
- Ejecucion en NPU Tenstorrent Blackhole p300c mediante `tensix-runner`.
- Compatibilidad con `oTensix` bajo el nombre corto `qwen3-tts:1.7b-customvoice`.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni vision en la informacion disponible.

## Casos de uso

- Generacion de locuciones para contenido en ingles: el modelo produce audio WAV a partir de texto con una voz fija (`ryan`), adecuado para narracion de articulos o videos en flujos offline.
- Prototipado de TTS sobre hardware Tenstorrent: desarrolladores con chips Blackhole pueden validar pipelines de voz sin GPU, usando `tensix-runner speak` sobre `bfp4-packed` o `bfp8-packed`.
- Evaluacion de cuantizacion BFP: el comando `check --host` permite verificar la integridad de los 900 tensores y comparar fidelidad entre bfp4 y bfp8 frente al modelo base.
- Inferencia de bajo consumo: con 38-45,9 W de potencia de chip documentados, encaja en escenarios con restricciones energeticas donde una GPU no es viable.
- Integracion en agentes automatizados: el prompt de quickstart permite que un agente de codigo descargue los pesos, ejecute `tensix-runner` y genere audio sin intervencion manual.
- Despliegue via `oTensix`: el alias `qwen3-tts:1.7b-customvoice` facilita la inclusion del modelo en aplicaciones que ya usan ese framework.
- Banco de pruebas de rendimiento TTS: los datos de RTF y latencia publicados permiten comparar modos eager frente a traced en un mismo chip.

## Benchmarks y rendimiento

Datos publicados por el autor en un solo chip Tenstorrent Blackhole p300c con `tensix-runner speak` (eager: 4 frases en ingles, voz Ryan, semilla 0; traced dual-stack `--kernels`):

| Variante | Modo | Warm RTF | Wall / Primer audio (s) | Audio (s) | Potencia de chip (W) |
|---|---|---:|---:|---:|---:|
| bfp4 | traced `--kernels` | 0,421 | 2,63 | 6,24 | 45,9 |
| bfp8 | traced `--kernels` | 0,499 | 3,39 | 6,80 | 41,1 |
| bfp4-packed | eager | 1,5348 | 7,94 | 20,72 | 39,5 |
| bfp8-packed | eager | 1,5066 | 8,01 | 21,28 | 38,0 |

No se han publicado resultados de benchmarks de calidad (MOS, WER, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, concretamente chip Blackhole p300c en los benchmarks publicados.
- VRAM/host: no se especifica requisito de VRAM ni de memoria host; el repo ocupa 3,6 GB y las carpetas empaquetadas 1.967,99 MiB (bfp4) y 2.639,99 MiB (bfp8).
- No cabe en GPU consumer ni en GPU de datacenter: los pesos estan empaquetados como tiles Tensix y requieren `tensix-runner` o desempaquetado con `tensix-bfp-gptq`.
- Opciones de despliegue: `tensix-runner` (v0.4.0 o superior) y `oTensix`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: segun tabla de benchmarks, Warm RTF de 0,421 (bfp4 traced) a 1,5348 (bfp4-packed eager); tiempo hasta el primer audio de 2,63 a 8,01 s; la primera ejecucion compila kernels y tarda mas.
- Potencia de chip: 38,0 a 45,9 W segun variante y modo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-Tenstorrent-Tensix | 1,7B | No disponible | RTF 0,421-1,535 en Blackhole p300c | apache-2.0 | Hugging Face, tensix-runner, oTensix |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (modelo base) | 1,7B | No disponible | No disponible en la informacion | apache-2.0 | Hugging Face |
| Otras variantes TTS de 1-2B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros modelos TTS comparables en la busqueda proporcionada.

## Limitaciones y advertencias

- La calibracion GPTQ de `bfp4-packed` se realizo con texto en ingles, lo que puede degradar la calidad en otros idiomas.
- Los benchmarks de rendimiento solo cubren frases en ingles con voz Ryan y semilla 0; no hay evaluaciones de calidad perceptual (MOS) ni de inteligibilidad (WER).
- La primera ejecucion compila kernels y presenta mayor latencia.
- Los pesos estan empaquetados para Tensix; no son directamente cargables en stacks de GPU estandar sin desempaquetado previo con `tensix-bfp-gptq`.
- La model card del modelo base y el idioma real de salida de cada `--speaker` no estan disponibles en la informacion.
- Licencia Apache 2.0: permite uso comercial con atribucion y conservacion de avisos; el proyecto no esta afiliado a Tenstorrent Inc. y las marcas Tensix, Blackhole y Wormhole son de esa compania.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-tts-12hz-1.7b-customvoice-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
