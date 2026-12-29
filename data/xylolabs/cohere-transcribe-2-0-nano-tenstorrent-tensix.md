# Xylolabs/Cohere-Transcribe-2.0-Nano-Tenstorrent-Tensix

## Resumen

Cohere-Transcribe-2.0-Nano-Tenstorrent-Tensix es una distribucion de pesos preparada por Xylolabs a partir del modelo base CohereLabs/cohere-transcribe-2.0-nano, orientada a la inferencia de reconocimiento automatico del habla (ASR) sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole). No es un modelo nuevo: es una conversion de los operandos del modelo original a formatos que las NPU de Tenstorrent pueden ejecutar directamente, con capas empaquetadas en BFP8, BF16 nativo y FP32 estatico.

El modelo resuelve transcripcion de audio multilingue (14 idiomas, incluido espanol) con deteccion automatica de idioma y segmentacion de grabaciones largas en tramos de hasta 30 segundos en puntos de silencio. Su relevancia practica es que permite ejecutar ASR de calidad en hardware Tenstorrent sin GPU, con un factor de tiempo real (RTF) de 0,0174 y un WER del 1,16 % en LibriSpeech test-clean medido sobre un chip Blackhole p300c.

La arquitectura subyacente es un encoder-decoder tipo transformer con 24 capas de encoder y 4 de decoder, mas frontend, subsampling, head y alineamiento. El repositorio ocupa 1,0 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (24 capas encoder, 4 capas decoder) con frontend, subsampling y head de alineamiento |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio segmentado en tramos de hasta 30 s) |
| Tipos de cuantizacion | BFP8 (274 operandos), BF16 nativo (506 operandos), FP32 estatico (44 operandos) |
| Idiomas soportados | ko, en, ja, zh, de, es, fr, it, pt, ar, nl, pl, vi, el (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `components-bfp8/`, 0,96 GB) |

## Arquitectura y entrenamiento

El modelo es una conversion de CohereLabs/cohere-transcribe-2.0-nano para NPU Tenstorrent. La estructura incluye un frontend de audio, una etapa de subsampling, 24 capas de encoder y 4 capas de decoder, una head de salida, un modulo de alineamiento y 9 "frame buckets" para gestionar distintas duraciones de entrada. Los operandos se han reclasificado en tres formatos: 274 en BFP8, 506 en BF16 nativo y 44 en FP32 estatico, lo que reduce el peso total a 0,96 GB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. La model card tampoco detalla innovaciones tecnicas del modelo base (decodificacion especulativa, atencion lineal, etc.); solo documenta el proceso de preparacion de operandos para Tensix y el protocolo de benchmark.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 14 idiomas: coreano, ingles, japones, chino, aleman, espanol, frances, italiano, portugues, arabe, neerlandes, polaco, vietnamita y griego.
- Deteccion automatica del idioma de la grabacion; se puede forzar un idioma concreto con `--language`.
- Segmentacion automatica de grabaciones largas en tramos de hasta 30 segundos cortados en puntos de silencio.
- Ejecucion sobre NPU Tenstorrent (Blackhole) mediante `tensix-runner` v0.4.1 o superior.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo detecta el idioma y segmenta automaticamente grabaciones largas en tramos de 30 s, lo que permite transcribir sesiones de horas sin preprocesado manual.
- Subtitulado y accesibilidad: con un RTF de 0,0174 (57x tiempo real) sobre un solo chip Blackhole, se puede generar subtitulos casi en tiempo real para contenido en cualquiera de los 14 idiomas soportados.
- Atencion al cliente y analitica de llamadas: transcripcion de grabaciones telefonicas en espanol, ingles, portugues o frances para alimentar sistemas de analisis de calidad y sentiment analysis.
- Despliegue en edge sin GPU: al ejecutarse en NPU Tenstorrent con 38,88 W de consumo y 0,678 J por segundo de audio, es adecuado para entornos con restricciones termicas o de consumo electrico.
- Archivado y busqueda de audio: transcripcion masiva de archivos de audio para indexacion y busqueda textual en repositorios documentales multilingues.
- Pipelines de investigacion en ASR: evaluacion y comparacion de modelos de reconocimiento del habla sobre hardware no-GPU, con metricas reproducibles (WER, RTF, energia) documentadas en el repositorio.

## Benchmarks y rendimiento

Medido en un chip Tenstorrent Blackhole p300c en un QuietBox 2 (`ttnn 0.83.0`, `tensix-runner` del 2026-12-17) sobre 40 enunciados de LibriSpeech test-clean (362,0 s de audio, pasada en caliente tras warmup de buckets):

| Variante | Chips | RTF | Velocidad | WER | Wall (s) | Load (s) | Potencia (W) | Energia (J/audio-s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `components-bfp8/` | 1 | 0,0174 | 57,36x | 1,16 % | 6,31 | 0,26 | 38,88 | 0,678 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo es de ASR y no de lenguaje general.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Blackhole (probado en p300c dentro de QuietBox 2) y, segun los tags, tambien Tensix/Wormhole.
- VRAM estimada: no aplica (no es GPU); el peso empaquetado ocupa 0,96 GB en disco.
- GPU recomendadas: no aplica; el modelo esta preparado especificamente para Tensix y no para CUDA/ROCm.
- Cabe en consumer GPU: no disponible; no se documenta ejecucion en GPU de consumo.
- Opciones de despliegue: `tensix-runner` v0.4.1+ (repositorio XylolabsInc/tensix-runner) y descarga via `hf download` de la carpeta `components-bfp8/`.
- Latencia y throughput: RTF 0,0174, velocidad 57,36x tiempo real, 6,31 s de wall time para 362,0 s de audio, 0,26 s de carga, 38,88 W de potencia y 0,678 J por segundo de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere-Transcribe-2.0-Nano-Tenstorrent-Tensix (este) | no disponible | no disponible (tramos de 30 s) | WER 1,16 % en LibriSpeech test-clean; RTF 0,0174 en Blackhole | Apache 2.0 | Hugging Face + tensix-runner |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Whisper (familia OpenAI) | no disponible en esta ficha | no disponible | no disponible en esta ficha | MIT (segun versiones) | Hugging Face / OpenAI |

La comparativa se limita a estos tres por falta de datos verificables en la informacion proporcionada; no se dispone de cifras de parametros ni de benchmarks de los modelos alternativos dentro de esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al ser una conversion del modelo base, hereda los sesgos de CohereLabs/cohere-transcribe-2.0-nano.
- Riesgo de alucinacion: no se documenta; en ASR el riesgo tipico es la generacion de texto plausible en segmentos con ruido o silencio, pero no hay datos en la informacion disponible.
- Limitaciones de contexto o idioma: el audio se corta en tramos de hasta 30 segundos en puntos de silencio, lo que puede afectar a grabaciones sin pausas claras; solo se soportan los 14 idiomas listados.
- Restricciones de licencia: Apache 2.0, permite uso comercial; el `NOTICE` registra el snapshot de origen y la preparacion, y el loader en streaming usa Apache 2.0 (`CODE_LICENSE`).
- Caveats para produccion: el modelo esta preparado exclusivamente para NPU Tenstorrent y depende de `tensix-runner` v0.4.1 o superior; no es un proyecto oficial de Tenstorrent (marcas registradas de Tenstorrent Inc.) y no hay garantia de soporte. Las metricas de benchmark son de un unico chip Blackhole p300c y un protocolo concreto (40 enunciados, pasada en caliente), por lo que no deben extrapolarse sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Cohere-Transcribe-2.0-Nano-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Runner: https://github.com/XylolabsInc/tensix-runner
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/cohere-transcribe-2.0-nano-tenstorrent-tensix/
- Repositorio de preparacion BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Protocolo de benchmarks: BENCHMARKS.md dentro del repositorio de Hugging Face
