# Xylolabs/Qwen3-TTS-12Hz-0.6B-Base-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3-TTS-12Hz-0.6B-Base-Tenstorrent-Tensix es una version cuantizada del modelo de sintesis de voz Qwen/Qwen3-TTS-12Hz-0.6B-Base, publicada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (formato de bloque flotante, incluyendo bfloat4_b y bfloat8_b). El modelo base es un sistema de text-to-speech de 0,6B parametros con salida a 12 Hz, y esta variante redistribuye sus pesos en dos carpetas: `bfp4-packed/` (1385,03 MiB) y `bfp8-packed/` (1595,03 MiB).

La relevancia de esta ficha radica en que demuestra la ejecucion de TTS de 0,6B en hardware NPU no GPU (chip Blackhole p300c), con un runner especifico (`tensix-runner`, version v0.2.0 o superior) y utilidades de empaquetado/desempaquetado (`tensix-bfp-gptq`). Es un proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc., y el repositorio ocupa 1,9 GB.

La cuantizacion afecta de forma distinta a los bloques del modelo: en la carpeta bfp4-packed, atencion y MLP del Talker usan bfloat4_b, mientras que el code predictor y el decoder de voz usan bfloat8_b; en bfp8-packed todo ello usa bfloat8_b. Cabezas, proyeccion de texto, encoder de hablante y el resto se mantienen en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-TTS-12Hz-0.6B-Base, sistema text-to-speech con Talker, code predictor y decoder de voz) |
| Parametros totales | 0,6B (segun nombre del modelo base) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b, bfloat8_b y bf16, sobre grillas BFP (block floating point) de Tensix; GPTQ para la calibracion de `bfp4-packed/` |
| Idiomas soportados | no disponible (el argumento `--language` permite fijar idioma; por defecto automatico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); 974 tensores por carpeta |

## Arquitectura y entrenamiento

No se proporcionan detalles de arquitectura del modelo base en la informacion disponible. La model card identifica componentes concretos: un Talker (con atencion y MLP), un code predictor y un speech decoder, ademas de cabezas, proyeccion de texto y un speaker encoder. La cuantizacion se aplica por bloques sobre esos componentes y deja en bf16 las partes sensibles del pipeline.

La variante que documenta la ficha no es un entrenamiento desde cero, sino una cuantizacion post-entrenamiento destinada a Tensix NPUs. Para `bfp4-packed/` se ha usado calibracion GPTQ con texto en ingles, lo que implica que la calidad en otros idiomas no esta garantizada por ese proceso. Los pesos se empaquetan como tiles nativos TT-NN y se cargan con `tensix-runner` v0.2.0 o superior; el comando `check --host` verifica la lectura de los 974 tensores de cada carpeta sobre sus grillas BFP/bf16.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con salida a 12 Hz.
- Control de idioma mediante el parametro `--language` (por defecto, deteccion automatica).
- Clonacion o condicionamiento de voz por referencia: acepta audio de referencia (`--ref-audio`) y su transcripcion (`--ref-text`).
- Exportacion directa a WAV con `tensix-runner speak`.
- Ejecucion sobre Tenstorrent Blackhole p300c mediante TT-NN/tt-metal.
- Verificacion de integridad de pesos con `check --host`.
- No se documentan capacidades de agente, tool calling, vision ni razonamiento multimodal.

## Casos de uso

- Narracion de contenido en dispositivos con aceleradores Tenstorrent: generar locuciones a partir de texto en un Blackhole p300c sin depender de GPU, usando `tensix-runner speak` con un audio de referencia y su transcripcion.
- Prototipado de voces sinteticas en entornos locales de investigacion: ajustar la voz de salida proporcionando un `--ref-audio` y un `--ref-text` concretos, y exportar resultados en WAV para evaluacion subjetiva.
- Integracion en pipelines de accesibilidad (lectura de articulos, avisos o documentacion) donde se prefiera hardware NPU de bajo consumo (38,2 W medidos en bfp4-packed, 36,4 W en bfp8-packed) frente a una GPU.
- Evaluacion de cuantizacion BFP en TTS: comparar `bfp4-packed` y `bfp8-packed` sobre las mismas frases de entrada para decidir compromisos de tamano (1385,03 MiB frente a 1595,03 MiB) y calidad de audio.
- Desarrollo de entornos de demostracion offline con hardware Tenstorrent Wormhole/Blackhole, donde el modelo completo cabe en la memoria del chip y no requiere servicios en la nube.
- Servicio de voz para aplicaciones en ingles en entornos con limitaciones de energia o de red, aprovechando que la calibracion GPTQ de la variante 4 bits se realizo con texto en ingles.

## Benchmarks y rendimiento

La model card solo publica mediciones de rendimiento en Blackhole p300c (un solo chip, modo eager, 4 frases en ingles, seed 0, segunda pasada en caliente, sin contar la carga de pesos):

| Variante | Modo | Warm RTF | Primer audio (s) | Audio (s) | Potencia del chip (W) |
| --- | --- | ---: | ---: | ---: | ---: |
| `bfp4-packed` | eager | 1,6465 | 7,14 | 17,36 | 38,2 |
| `bfp8-packed` | eager | 1,6171 | 6,95 | 17,20 | 36,4 |

No se han publicado resultados de benchmarks de calidad (por ejemplo, WER, MOS o inteligibilidad) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: chip Tenstorrent Blackhole p300c. No se documenta soporte para otras GPU o CPU mas alla de `check --host` para lectura y verificacion de tensores.
- Tamano en disco tras descarga: 1385,03 MiB (`bfp4-packed/`) o 1595,03 MiB (`bfp8-packed/`); el repositorio completo ocupa 1,9 GB.
- Potencia medida en inferencia: 38,2 W con bfp4-packed y 36,4 W con bfp8-packed.
- Latencia observada (eager): primer audio en 7,14 s (bfp4) y 6,95 s (bfp8); warm RTF de 1,65 y 1,62 respectivamente, es decir, se sintetiza por encima del tiempo real en una sola pasada en caliente.
- Despliegue: `tensix-runner` v0.2.0 o superior sobre tt-metal/ttnn; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque el modelo no apunta a esos backends.
- Descarga selectiva recomendada: `hf download ... --include "bfp4-packed/*"` para evitar bajar la otra carpeta.
- No se proporcionan cifras de VRAM porque el destino no es GPU; no cabe valorar compatibilidad con RTX 4090, A100 o H100 con la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-TTS-12Hz-0.6B-Base-Tenstorrent-Tensix (`bfp4-packed`) | 0,6B | no disponible | Tenstorrent Blackhole p300c | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | 0,6B | no disponible | GPU/CPU generico (segun autor del base) | no disponible en la informacion | Hugging Face |
| Otras variantes cuantizadas del modelo base | no disponible | no disponible | no disponible | no disponible | no documentadas en la informacion |

No se dispone de datos de benchmarks ni de otros modelos TTS comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El proyecto es comunitario e independiente; no esta afiliado, patrocinado ni respaldado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La calibracion GPTQ de `bfp4-packed/` se realizo con texto en ingles; la calidad de la voz en otros idiomas puede degradarse y no esta medida.
- El rendimiento warm RTF esta por encima de 1 (1,65 en bfp4, 1,62 en bfp8), de modo que la sintesis es mas lenta que el tiempo real en la configuracion medida; los tiempos indicados excluyen la carga de pesos.
- Los benchmarks publicados son de una sola ejecucion con 4 frases, seed 0 y modo eager; no hay mediciones de varianza ni de calidad objetiva (WER/MOS).
- No se documentan sesgos, riesgos de alucinacion ni limites de idioma del modelo base en la informacion disponible.
- Restriccion practica de despliegue: requiere `tensix-runner` v0.2.0 o superior y hardware Tensix; el formato de pesos no es directamente compatible con backends habituales de GPU/CPU.
- El parche de licencia y los cambios respecto al modelo base estan en el archivo `NOTICE`, pero su contenido no se reproduce en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-0.6B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Revision del modelo base citada: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base/tree/5d83992436eae1d760afd27aff78a71d676296fc
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-tts-12hz-0.6b-base-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Recursos graficos del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
