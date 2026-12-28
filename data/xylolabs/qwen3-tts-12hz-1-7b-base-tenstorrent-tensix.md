# Xylolabs/Qwen3-TTS-12Hz-1.7B-Base-Tenstorrent-Tensix

## Resumen

Qwen3-TTS-12Hz-1.7B-Base-Tenstorrent-Tensix es una version cuantizada del modelo de sintesis de voz Qwen3-TTS-12Hz-1.7B-Base, publicada por Xylolabs. El modelo original pertenece a Qwen (Alibaba) y tiene 1.700 millones de parametros; esta variante reempaqueta los pesos para su ejecucion en las NPU Tensix de Tenstorrent mediante la pila tt-metal/tt-nn y el formato de tiles propietario de Xylolabs.

La relevancia de esta publicacion reside en que demuestra la ejecucion de un modelo de texto a voz de 1,7 B en hardware acelerador abierto de Tenstorrent, ofreciendo dos variantes cuantizadas (BFP4 y BFP8) con pesos en block floating point y un runner especifico (`tensix-runner`) que gestiona la carga de 976 tensores. El repo ocupa 3,6 GB y se distribuye bajo licencia Apache 2.0, con la misma licencia que el modelo base.

El modelo resuelve la tarea de sintesis de voz (pipeline `text-to-speech`) a partir de texto y, opcionalmente, audio de referencia y su transcripcion para clonacion de voz. Esta orientado a desarrolladores que despliegan TTS en infraestructura Tenstorrent (Blackhole p300c o placas Wormhole) en lugar de GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de texto a voz basado en un modulo Talker (transformer), un code predictor y un speech decoder; pesos cuantizados y empaquetados en tiles Tensix (tt-nn) |
| Parametros totales | 1,7 B (segun la denominacion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (BFP4), `bfloat8_b` (BFP8), `bf16` para cabezas, proyeccion de texto y encoder de hablante; cuantizacion GPTQ para el folder BFP4 |
| Idiomas soportados | no disponible en la model card; el runner acepta `--language` (por defecto automatico) y la calibracion GPTQ de BFP4 uso texto en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`tensix_pack.json`, `quant4.json`); no son GGUF ni safetensors estandar |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base es un sistema de texto a voz que, segun la model card de la variante, se compone de tres bloques principales: Talker (encoder/decoder conversacional de atencion y MLP), code predictor y speech decoder. La variante de Xylolabs cuantiza cada bloque de forma diferenciada: en `bfp4-packed`, Talker usa `bfloat4_b` y el code predictor y el speech decoder usan `bfloat8_b`; en `bfp8-packed` los tres bloques usan `bfloat8_b`. Las cabezas de prediccion, la proyeccion de texto y el encoder de hablante se mantienen en `bf16`.

La cuantizacion de BFP4 aplica GPTQ con calibracion sobre texto en ingles. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo original se entreno con RLHF o DPO. El peso total del repo es de 3,6 GB y cada variante se almacena en una carpeta con 976 tensores que se validan mediante `check --host`. El modelo esta marcado con la etiqueta 12Hz, que hace referencia a la frecuencia de muestreo/frame del esquema de generacion de audio del modelo base, aunque la model card no detalla el mecanismo.

## Capacidades

- Sintesis de texto a voz (pipeline oficial `text-to-speech`).
- Clonacion de voz mediante `--ref-audio` y `--ref-text`, pasando audio de referencia y su transcripcion.
- Seleccion de idioma mediante el parametro `--language` (por defecto automatico).
- Generacion de audio en formato WAV con el runner `tensix-runner speak`.
- Ejecucion en hardware Tenstorrent Tensix mediante tt-metal/tt-nn y kernel compilado; primera ejecucion mas lenta por compilacion de kernels.
- Empaquetado de pesos en tiles Tensix y verificacion integridad de 976 tensores por carpeta (`check --host`).
- No se documentan capacidades de vision, tool calling, agentes ni reasoning en la informacion disponible.

## Casos de uso

- Sintesis de voz en dispositivos con NPU Tenstorrent: el modelo se ejecuta con `tensix-runner` sobre Blackhole p300c o packs Wormhole, con un consumo de chip de unos 35 W, adecuado para servidores de bajo consumo o edge.
- Prototipos de TTS en investigacion: permite evaluar un modelo de 1,7 B de texto a voz sobre hardware abierto no-NVIDIA, con dos niveles de compresion (BFP4/BFP8) para estudiar el compromiso calidad/tamano.
- Generacion de audiolibros o locuciones offline: el runner produce WAVs con voz clonada a partir de una referencia y su transcripcion, sin depender de APIs externas.
- Integracion en pipelines de agentes con TTS local: instruir a un agente de codigo (prompt de quickstart) para que descargue el repo y ejecute `tensix-runner speak`, lo que permite automatizar la generacion de audio en entornos sin GPU.
- Validacion de planes de despliegue en infraestructura Tenstorrent: medir RTF, latencia de primer audio y consumo con el benchmark publicado (4 frases en ingles, seed 0, 17 s de audio) antes de escalar.
- Educacion y formacion en cuantizacion BFP/GPTQ: el repo incluye el script de empaquetado y los JSON de cuantizacion (`quant4.json`), utiles para estudiar el flujo de empaquetado a tiles Tensix.

## Benchmarks y rendimiento

Datos publicados en la model card para una unica chip Tenstorrent Blackhole p300c con `tensix-runner speak` (eager, 4 frases en ingles, seed 0, segunda pasada en caliente, sin contar subida de pesos):

| Variante | Modo | RTF en caliente | Primer audio (s) | Audio generado (s) | Consumo del chip (W) |
|---|---|---:|---:|---:|---:|
| `bfp4-packed` | eager | 1,5419 | 6,78 | 17,60 | 35,0 |
| `bfp8-packed` | eager | 1,5432 | 6,60 | 17,12 | 34,6 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad de audio (WER, MOS, etc.) en la informacion disponible. El RTF superior a 1 indica que en esta configuracion eager la generacion no es mas rapida que tiempo real.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, con benchmark sobre Blackhole p300c; compatible con la pila tt-metal/tt-nn y, segun la model card, tambien Wormhole (mencionado en la seccion de marcas).
- Consumo medido del chip: ~35 W en Blackhole p300c para ambas variantes.
- VRAM estimada: no disponible para GPU; el peso del repo es de 3,6 GB (BFP4 de 1990,90 MiB y BFP8 de 2662,90 MiB) y las ejecuciones se hacen en la memoria de la NPU Tensix.
- No hay soporte documentado para GPU consumer (RTX 4090, etc.) ni para Apple Silicon en la informacion disponible.
- Opciones de despliegue: `tensix-runner` v0.4.0 o superior, y extraccion/desempaquetado con `tensix-bfp-gptq`.
- Latencia y throughput: primeros 6,6-6,8 s por frase en caliente; RTF ~1,54; el primer arranque es mas lento por compilacion de kernels.
- Comando de descarga y ejecucion: `hf download Xylolabs/Qwen3-TTS-12Hz-1.7B-Base-Tenstorrent-Tensix --include "bfp4-packed/*" --local-dir ...` seguido de `tensix-runner speak`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-TTS-12Hz-1.7B-Base-Tenstorrent-Tensix | 1,7 B | TTS, 12 Hz, clonacion de voz por referencia | NPU Tenstorrent Tensix | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1,7 B | TTS, 12 Hz, modelo base original | GPU/CPU (segun el proyecto Qwen) | Apache 2.0 | Hugging Face, ampliamente disponible |
| Qwen3-TTS-12Hz-1.7B (otras cuantizaciones oficiales) | 1,7 B | TTS, 12 Hz | GPUs genericas / llama.cpp | Apache 2.0 | Hugging Face (no confirmado en la informacion disponible) |

Como alternativas de la misma categoria (TTS con clonacion de voz de ~1-2 B) no se dispone de comparativas de rendimiento en la informacion proporcionada; la model card solo reporta datos del modelo base y de esta cuantizacion.

## Limitaciones y advertencias

- El modelo esta empaquetado en formato propietario de tiles Tensix; no se puede cargar en vLLM, llama.cpp, Ollama, TGI ni en GPU convencionales sin conversion previa.
- Dependencia de una herramienta concreta (`tensix-runner` v0.4.0+) y de la version de tt-metal/tt-nn correspondiente; el primer arranque compila kernels y tarda mas.
- El benchmark se ha realizado con solo 4 frases en ingles, con seed 0, en modo eager y una sola configuracion (Blackhole p300c); su generalizacion a otros idiomas, longitudes de frase o despliegues es limitada.
- No se publican metricas de calidad de audio (MOS, WER, similitud de hablante) ni idiomas soportados formalmente.
- La calibracion GPTQ del folder BFP4 usa solo texto en ingles, lo que puede degradar la calidad en otros idiomas.
- Riesgo de clonacion indebida de voz: el modelo acepta audio de referencia; se recomienda verificar consentimiento y cumplimiento normativo (voz sintetica, derechos de imagen) antes de usarlo en produccion.
- Sesgos y alucinaciones en el habla: no hay informacion sobre sesgos en la model card; el modelo puede generar prosodia o contenido inesperado a partir de entradas atipicas.
- La model card indica que es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a sus titulares.
- Al ser una cuantizacion de un modelo base, los derechos y condiciones adicionales del modelo original (Apache 2.0) deben consultarse antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-1.7B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Repositorio del runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion/empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-tts-12hz-1.7b-base-tenstorrent-tensix/
- Aviso de marcas y assets del repo: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
