# Xylolabs/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Tenstorrent-Tensix

## Resumen

Este repositorio contiene una cuantizacion de los pesos del modelo Qwen3-TTS-12Hz-1.7B-VoiceDesign, un modelo de sintesis de voz (text-to-speech) de Qwen, adaptada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (arquitectura Blackhole/Wormhole) mediante el stack tt-metal/ttnn. La cuantizacion emplea formatos de bloque flotante (block-floating-point) propietarios del hardware Tensix: bfloat4_b y bfloat8_b, con el resto de tensores en bf16.

El modelo base es un TTS de 1.7B parametros con soporte de diseno de voz mediante instrucciones en lenguaje natural (VoiceDesign), lo que permite controlar caracteristicas de la voz generada mediante descripciones textuales. Esta version cuantizada reduce el tamano de los pesos a 1967.99 MiB (bfp4-packed) o 2639.99 MiB (bfp8-packed), frente al repo completo de 3.6 GB.

Su relevancia radica en que demuestra la viabilidad de ejecutar modelos TTS de 1.7B en NPUs de Tenstorrent, un hardware alternativo a GPU, con cifras de RTF (real-time factor) publicadas sobre un chip Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS basado en transformer con "talker", "code predictor" y "speech decoder" (arquitectura del modelo base Qwen3-TTS; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 1.7B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b, bfloat8_b, bf16 (block-floating-point de Tensix, empaquetado en tiles TT-NN) |
| Idiomas soportados | no disponible (la model card menciona calibracion GPTQ con texto en ingles y un parametro `--language` con valor por defecto automatico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`tensix_pack.json`, `quant4.json`), en carpetas `bfp4-packed/` y `bfp8-packed/` |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-1.7B-VoiceDesign es un sistema de sintesis de voz de 1.7B parametros con tasa de 12 Hz. La model card del repositorio cuantizado describe tres componentes diferenciados: un "talker" (atencion y MLP), un "code predictor" y un "speech decoder", ademas de cabezas de salida y una proyeccion de texto. En la variante `bfp4-packed/`, la atencion y MLP del talker se cuantizan a bfloat4_b, mientras que el code predictor y el speech decoder usan bfloat8_b, con cabezas, proyeccion de texto y resto de tensores en bf16. En `bfp8-packed/`, talker, code predictor y speech decoder usan bfloat8_b, con el resto en bf16.

Los pesos se almacenan empaquetados en tiles TT-NN especificos de Tensix. La cuantizacion de `bfp4-packed/` se realizo con GPTQ usando texto de calibracion en ingles. El repositorio incluye un comando `check --host` que lee y verifica los 900 tensores de cada carpeta sobre sus rejillas BFP/bf16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en el modelo base.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con tasa de muestreo de 12 Hz segun el nombre del modelo base.
- Diseno de voz controlable mediante instrucciones en lenguaje natural: el comando `speak` acepta un parametro `--instruct "DESCRIPTION"` para describir la voz deseada.
- Seleccion de idioma mediante el parametro `--language NAME`, con modo automatico por defecto.
- Exportacion de audio a fichero WAV (`--out FILE.wav`).
- Ejecucion sobre NPUs Tenstorrent Tensix mediante `tensix-runner` (version `e4361257` o superior) y el stack tt-metal/ttnn/tt-forge.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada en la informacion disponible.

## Casos de uso

- Sintesis de voz en dispositivos con NPU Tenstorrent: el modelo puede ejecutarse en un chip Blackhole p300c mediante `tensix-runner speak`, lo que permite integrar TTS en entornos con hardware Tensix en lugar de GPU.
- Generacion de voces personalizadas por descripcion textual: el parametro `--instruct` permite solicitar caracteristicas de voz (tono, estilo, edad, etc.) sin necesidad de muestras de audio de referencia, util para prototipado de personajes o locuciones.
- Locucion de contenidos en lote: el comando `speak` acepta texto y exporta WAV, por lo que puede scriptearse para generar narraciones de articulos, documentacion o audiolibros en pipelines batch.
- Evaluacion de cuantizacion BFP en hardware Tensix: el repositorio incluye dos variantes (bfp4-packed y bfp8-packed) y un verificador de tensores (`check --host`), lo que lo hace adecuado para estudios comparativos de precision y rendimiento en NPU.
- Investigacion sobre TTS de bajo consumo: las mediciones publicadas (41.8 W y 35.2 W de potencia del chip en modo eager) permiten evaluar el modelo en escenarios de eficiencia energetica.
- Generacion de audio multilingue: el parametro `--language` permite seleccionar idioma, aunque no se detalla la lista de idiomas soportados; util para pruebas de sintesis en distintos idiomas sobre el mismo hardware.

## Benchmarks y rendimiento

La model card publica mediciones sobre un unico chip Tenstorrent Blackhole p300c con `tensix-runner speak` (modo eager, 4 frases en ingles, semilla 0, valores por defecto de exportacion, segunda pasada en caliente, sin contar la carga de pesos):

| Variante | Modo | Warm RTF | Primer audio (s) | Audio (s) | Potencia del chip (W) |
|---|---|---:|---:|---:|---:|
| `bfp4-packed` | eager | 2.3149 | 11.33 | 19.60 | 41.8 |
| `bfp8-packed` | eager | 2.6258 | 12.91 | 19.68 | 35.2 |

No se han publicado resultados de benchmarks de calidad (MOS, WER, MMLU u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (la model card cita Blackhole p300c; las etiquetas mencionan tambien Wormhole como marca registrada).
- Tamano en disco de los pesos: 1967.99 MiB (`bfp4-packed/`) y 2639.99 MiB (`bfp8-packed/`).
- Memoria del dispositivo: no disponible de forma explicita; debe acomodar los pesos empaquetados en tiles Tensix mas las activaciones.
- No cabe en GPU consumer: los pesos estan empaquetados en formato propietario Tensix y requieren `tensix-runner` o desempaquetado mediante `tensix-bfp-gptq`.
- Despliegue: `tensix-runner` (commit `e4361257` o superior) sobre tt-metal/ttnn/tt-forge; descarga con `hf download Xylolabs/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Tenstorrent-Tensix --include "bfp4-packed/*"`.
- Latencia y throughput: segun la tabla anterior, primer audio a 11.33 s (bfp4) o 12.91 s (bfp8) y RTF en caliente de 2.3149 y 2.6258 respectivamente, con un audio generado de ~19.6 s.
- Potencia del chip: 41.8 W (bfp4-packed) y 35.2 W (bfp8-packed).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Tenstorrent-Tensix (bfp4) | 1.7B | no disponible | RTF 2.3149 en Blackhole p300c | Apache 2.0 | Hugging Face, requiere tensix-runner |
| Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign (base) | 1.7B | no disponible | no disponible | Apache 2.0 (segun el repo cuantizado) | Hugging Face |
| Otras variantes cuantizadas del mismo modelo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos TTS alternativos en la informacion proporcionada para una comparativa cuantitativa.

## Limitaciones y advertencias

- Dependencia total del hardware Tenstorrent Tensix y del stack tt-metal/ttnn: los pesos no son directamente cargables en GPU ni en frameworks estandar como vLLM o llama.cpp.
- Los pesos estan empaquetados en tiles TT-NN propietarios; para usarlos fuera de `tensix-runner` es necesario desempaquetarlos con `tensix-bfp-gptq`.
- La calibracion GPTQ de `bfp4-packed/` se realizo solo con texto en ingles, lo que puede degradar la calidad en otros idiomas.
- La lista de idiomas soportados no esta documentada en la informacion disponible.
- Riesgo de artefactos o degradacion de calidad por la cuantizacion a bfloat4_b/bfloat8_b; no se publican metricas de calidad (MOS, inteligibilidad) que lo cuantifiquen.
- El modelo base Qwen3-TTS puede presentar sesgos de voz (genero, acento, edad) derivados de sus datos de entrenamiento; no se detallan analisis de sesgo.
- La model card indica que es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.
- Uso comercial permitido bajo Apache 2.0, sujeto a las condiciones de la licencia del modelo base; revisar `NOTICE` para los cambios introducidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Revision concreta del modelo base citada: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign/tree/5ecdb67327fd37bb2e042aab12ff7391903235d3
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
