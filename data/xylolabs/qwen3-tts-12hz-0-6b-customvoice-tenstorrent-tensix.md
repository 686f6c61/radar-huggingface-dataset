# Xylolabs/Qwen3-TTS-12Hz-0.6B-CustomVoice-Tenstorrent-Tensix

## Resumen

Qwen3-TTS-12Hz-0.6B-CustomVoice-Tenstorrent-Tensix es una version cuantizada del modelo de sintesis de voz Qwen3-TTS-12Hz-0.6B-CustomVoice, adaptada por Xylolabs para ejecutarse en aceleradores NPU Tensix de Tenstorrent. Se trata de un modelo text-to-speech de 0,6 mil millones de parametros que genera audio a partir de texto, con soporte para voces predefinidas (speakers integrados) y seleccion de idioma.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una conversion de formato y cuantizacion orientada a hardware no convencional: en lugar de GPU de NVIDIA, el modelo se despliega sobre chips Blackhole p300c de Tenstorrent mediante el stack tt-metal/ttnn y la herramienta tensix-runner. El repositorio incluye dos variantes cuantizadas en block floating point (bfloat4_b y bfloat8_b) empaquetadas como tiles Tensix.

El modelo base tiene 0,6B de parametros, licencia Apache 2.0 y pipeline text-to-speech. El repo ocupa 1,9 GB e incluye pesos en formato safetensors, con carpetas separadas para las variantes bfp4-packed y bfp8-packed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3-TTS-12Hz-0.6B-CustomVoice; la model card no detalla la arquitectura interna) |
| Parametros totales | 0,6B (segun nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: bfloat4_b (Talker attention/MLP) y bfloat8_b (code predictor, speech decoder, y en bfp8 tambien Talker); heads, text proj y resto en bf16; tiles Tensix empaquetados |
| Idiomas soportados | No disponible (la model card menciona seleccion de idioma con `--language`, por defecto auto, pero no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles TT-NN Tensix (`tensix_pack.json`, `quant4.json`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. La model card indica que el modelo original es Qwen3-TTS-12Hz-0.6B-CustomVoice, un sistema text-to-speech de 0,6B de parametros, y que esta version es una cuantizacion del mismo. La nomenclatura "12Hz" sugiere una tasa de generacion de tokens de audio de 12 Hz, pero no se confirma en la informacion disponible.

El proceso de cuantizacion realizado por Xylolabs emplea block floating point (BFP) con dos precisiones: bfloat4_b para las capas de atencion y MLP del Talker en la variante bfp4-packed, y bfloat8_b para el code predictor y el speech decoder; en la variante bfp8-packed, todas las capas de atencion y MLP de Talker, code predictor y speech decoder usan bfloat8_b. Las cabezas (heads), la proyeccion de texto (text proj) y el resto de capas permanecen en bf16. La calibracion GPTQ para bfp4-packed se realizo con texto en ingles. Los pesos se empaquetan como tiles Tensix para su carga directa en el hardware.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto.
- Seleccion de voz predefinida mediante el parametro `--speaker` (voces integradas, como "Ryan" en los benchmarks).
- Seleccion de idioma mediante `--language`, con valor por defecto auto.
- Generacion de audio en formato WAV como salida.
- Ejecucion en hardware Tenstorrent Tensix (Blackhole p300c) mediante tensix-runner.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Sintesis de voz en dispositivos con NPU Tenstorrent: el modelo se ejecuta sobre un chip Blackhole p300c con un consumo de 35-47 W, lo que lo hace adecuado para despliegues en hardware de bajo consumo energetico donde no hay GPU.
- Generacion de narraciones en ingles con voces predefinidas: la calibracion GPTQ de bfp4-packed se realizo con texto en ingles y los benchmarks usan frases en ingles con la voz Ryan, por lo que es el escenario mejor validado.
- Prototipado de pipelines TTS en entornos Tenstorrent: el repo incluye instrucciones de descarga y ejecucion con `tensix-runner speak`, util para validar la cadena tt-metal/ttnn/tt-forge antes de integrarla en produccion.
- Evaluacion de cuantizacion BFP en modelos de audio: las dos variantes (bfp4 y bfp8) permiten comparar precision y rendimiento (RTF 0,312 vs 0,325 en modo traced) para decidir el compromiso entre tamano y calidad.
- Servicios de lectura de texto en aplicaciones embebidas: con RTF de 0,312 en modo traced (mas rapido que tiempo real), el modelo puede generar audio en tiempo real en un solo chip.
- Investigacion en inferencia sobre hardware no NVIDIA: sirve como referencia para portar modelos TTS a arquitecturas Tensix y comparar con despliegues en GPU.

## Benchmarks y rendimiento

La model card proporciona benchmarks en un chip Tenstorrent Blackhole p300c con `tensix-runner speak` (eager: 4 frases en ingles, voz Ryan, seed 0; traced dual-stack `--kernels`: greedy bit-exact frente a eager en equivalentes desempaquetados, 1520/1520 codigos).

| Variante | Modo | Warm RTF | Wall / First audio (s) | Audio (s) | Potencia del chip (W) |
|---|---|---:|---:|---:|---:|
| bfp4 | traced `--kernels` | 0,312 | 2,37 | 7,60 | 47,2 |
| bfp8 | traced `--kernels` | 0,325 | 2,47 | 7,60 | 43,4 |
| bfp4-packed | eager | 2,6908 | 17,69 | 26,32 | 41,6 |
| bfp8-packed | eager | 2,4564 | 16,24 | 26,48 | 35,0 |

No se han publicado resultados de benchmarks de calidad de audio (MOS, WER, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole p300c (chip Tensix). No se documenta soporte para GPU.
- VRAM estimada: no aplica; el modelo se ejecuta en la memoria del chip Tensix. Tamano de las variantes: bfp4-packed 1368,13 MiB y bfp8-packed 1578,12 MiB.
- GPU recomendadas: no disponible (el modelo esta orientado a NPU Tenstorrent, no a GPU NVIDIA/AMD).
- Consumo: 35,0-47,2 W segun variante y modo, medido en el chip.
- Despliegue: tensix-runner (`e4361257`+) para carga directa de tiles empaquetados; tensix-bfp-gptq para desempaquetar. Requiere el stack tt-metal/ttnn/tt-forge.
- Latencia y throughput: en modo traced, RTF 0,312 (bfp4) y 0,325 (bfp8), con 2,37-2,47 s hasta el primer audio para 7,60 s de audio generado. En modo eager, RTF 2,69 (bfp4) y 2,46 (bfp8), con 16-18 s hasta el primer audio para ~26 s de audio.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia, el modelo base sin cuantizar es Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice, con el mismo numero de parametros (0,6B) y licencia Apache 2.0, pero orientado a ejecucion en GPU/hardware convencional en lugar de Tensix.

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-CustomVoice-Tenstorrent-Tensix (bfp4/bfp8) | 0,6B | No disponible | Apache 2.0 | Tenstorrent Blackhole p300c |
| Qwen3-TTS-12Hz-0.6B-CustomVoice (base) | 0,6B | No disponible | Apache 2.0 | No disponible |

## Limitaciones y advertencias

- La calibracion GPTQ de bfp4-packed se realizo solo con texto en ingles; el rendimiento en otros idiomas puede degradarse.
- Los benchmarks de calidad de audio no estan publicados; solo se reportan metricas de velocidad y potencia.
- El modelo requiere hardware Tenstorrent Tensix y el stack tt-metal/ttnn; no es ejecutable en GPU convencional sin conversion adicional.
- El modo eager es notablemente mas lento (RTF 2,46-2,69) que el modo traced (RTF 0,312-0,325); en produccion conviene usar `--kernels`.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc. Las marcas Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La lista de idiomas soportados no esta documentada; `--language` por defecto es auto.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse los avisos de cambios en `NOTICE`.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-0.6B-CustomVoice-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
