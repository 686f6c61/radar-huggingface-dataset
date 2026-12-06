# Xylolabs/Qwen3-TTS-12Hz-0.6B-Base-Tenstorrent-Tensix

## Resumen

Qwen3-TTS-12Hz-0.6B-Base-Tenstorrent-Tensix es una cuantizacion del modelo de sintesis de voz Qwen3-TTS-12Hz-0.6B-Base de Alibaba Qwen, adaptada especificamente para su ejecucion sobre aceleradores NPU de Tenstorrent con arquitectura Tensix. El trabajo lo firma Xylolabs, que publica los pesos ya convertidos a formatos de coma flotante por bloques (BFP4 y BFP8) compatibles con el stack tt-metal/ttnn y con su propia herramienta tensix-runner. No se trata de un modelo nuevo, sino de una redistribucion optimizada del modelo base de 0,6 mil millones de parametros para hardware no convencional.

El modelo resuelve el problema de desplegar TTS neural en aceleradores Tenstorrent, donde el soporte de pesos en bf16 estandar no es eficiente y se requiere cuantizacion en formatos nativos del hardware. La relevancia actual radica en que amplia el ecosistema de inferencia de Qwen3-TTS mas alla de GPU, ofreciendo una ruta de ejecucion en NPUs con un footprint de repositorio de 3,1 GB y dos variantes de precision (BFP4 y BFP8).

La licencia es Apache 2.0, heredada del modelo base, lo que permite uso comercial. El modelo esta pensado para generacion de voz con clonacion por referencia de audio, segun la interfaz de la herramienta tensix-runner, que acepta audio de referencia y su transcripcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en transformer (talker, code predictor y speech tokenizer decoder), segun la estructura de pesos descrita en la model card |
| Parametros totales | 0,6 mil millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b), con capas en bf16 |
| Idiomas soportados | no disponible (la herramienta permite fijar idioma con `--language`, por defecto automatico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio con carpetas `bfp4/` y `bfp8/`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-0.6B-Base es un sistema de sintesis de voz que, segun la estructura de pesos del repositorio cuantizado, se compone de un modulo "talker" (con proyecciones de atencion y MLP, y una cabeza de codec), un "code predictor" (atencion, MLP y cabezas LM), un decodificador de tokenizer de voz con proyecciones transformer, y un codificador de hablante. La nomenclatura "12Hz" sugiere una tasa de tokens de audio de 12 Hz, aunque no se detalla en la informacion proporcionada.

El proceso de cuantizacion de Xylolabs aplica BFP4 a las proyecciones de atencion y MLP del talker, BFP8 a las proyecciones del code predictor y del decodificador del tokenizer de voz, y mantiene en bf16 las cabezas de codec, la proyeccion de texto, las cabezas LM y el codificador de hablante. La calibracion GPTQ para la variante BFP4 se realizo con textos de calibracion en ingles (`calib_en` y `calib2_en`), ejecutados a traves de la referencia `qwen-tts` 0.1.1. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con salida en fichero WAV.
- Clonacion de voz mediante audio de referencia y su transcripcion (`--ref-audio` y `--ref-text`).
- Seleccion de idioma configurable mediante el parametro `--language`, con modo automatico por defecto.
- Ejecucion en dos precisiones (BFP4 y BFP8) para ajustar el equilibrio entre calidad y eficiencia en hardware Tensix.
- Compatibilidad con el runner `tensix-runner` del autor para inferencia en NPUs Tenstorrent.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada mas alla de la referencia de voz.

## Casos de uso

- Sintesis de voz para asistentes embebidos en hardware Tenstorrent: el modelo se ejecuta sobre NPUs Tensix, lo que permite integrar TTS en dispositivos con aceleradores de bajo consumo sin depender de GPU.
- Clonacion de voz para locuciones personalizadas: usando un audio de referencia y su transcripcion, se genera voz con el timbre del hablante de referencia, util para audiolibros o contenido de marca.
- Generacion de avisos y respuestas habladas en sistemas de atencion al cliente desplegados sobre infraestructura Tenstorrent, aprovechando la licencia Apache 2.0 para uso comercial.
- Prototipado de pipelines de voz en entornos de investigacion con aceleradores Tenstorrent, comparando la calidad entre las variantes BFP4 y BFP8 para elegir la mas adecuada.
- Generacion de audio para aplicaciones de accesibilidad (lectura de texto a voz) en despliegues on-premise con NPUs.
- Evaluacion de cuantizacion BFP en modelos de audio: sirve como referencia para estudiar el impacto de bfloat4_b y bfloat8_b en la calidad de sintesis de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es la comprobacion de rejilla (grid check) en CPU x86_64, que lee de vuelta los 974 tensores de cada carpeta de forma exacta, sin metricas de calidad de audio, latencia ni throughput.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent con arquitectura Tensix (stack tt-metal/ttnn, tt-forge).
- Host de validacion: CPU x86_64 para las comprobaciones de rejilla.
- VRAM estimada: no aplica directamente; el modelo se ejecuta en memoria del acelerador Tensix. El repositorio ocupa 3,1 GB y cada carpeta pesa aproximadamente 2085 MiB.
- GPU consumer: no es el objetivo del modelo; no se documenta soporte en RTX 4090 ni similares.
- Opciones de despliegue: `tensix-runner` (comando `tensix-runner speak`), descarga via `hf download` con `--include "bfp4/*"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-TTS-12Hz-0.6B-Base-Tenstorrent-Tensix | 0,6 B | no disponible | Apache 2.0 | NPU Tenstorrent Tensix | Hugging Face |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base (modelo base) | 0,6 B | no disponible | Apache 2.0 | GPU/CPU generico | Hugging Face |
| Otras variantes de Qwen3-TTS | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 puede degradar la calidad de sintesis frente al modelo base en bf16; la calibracion GPTQ se realizo solo con textos en ingles, lo que puede sesgar el rendimiento en otros idiomas.
- La validacion publicada es unicamente de integridad de tensores (grid check), no de calidad perceptual del audio generado.
- El modelo esta atado al hardware Tenstorrent Tensix; no es directamente ejecutable en GPU o CPU convencionales sin conversion.
- No se documentan sesgos especificos, pero al derivar de un modelo TTS puede reproducir sesgos de voz y acento presentes en los datos de entrenamiento originales.
- Riesgo de alucinacion o artefactos en la voz generada, especialmente en la variante BFP4, no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE y las licencias de cada carpeta, que se distribuyen por separado.
- Los ficheros de calibracion no se incluyen en el repositorio (solo se referencian por SHA-256), lo que limita la reproducibilidad de la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-0.6B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Codigo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/7c3ff1b
- Runner de inferencia (tensix-runner): https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-0.6B-Base-Tenstorrent-Tensix/blob/main/LICENSE
