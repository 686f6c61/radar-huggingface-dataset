# Xylolabs/whisper-large-v3-Tenstorrent-Tensix

## Resumen

whisper-large-v3-Tenstorrent-Tensix es una version cuantizada del modelo de reconocimiento automatico del habla (ASR) openai/whisper-large-v3, adaptada especificamente para ejecutarse en las NPU Tensix de Tenstorrent. El trabajo lo firma Xylolabs y se distribuye bajo licencia Apache 2.0, la misma del modelo base. El objetivo no es mejorar la precision del ASR original, sino hacer viable su despliegue sobre aceleradores Tensix (arquitectura Blackhole) mediante formatos de cuantizacion block-floating-point (BFP4 y BFP8) compatibles con el stack tt-metal/ttnn.

El repositorio contiene dos variantes: `bfp4/`, con las proyecciones feed-forward del encoder en bfloat4_b y el resto de matrices de atencion y feed-forward en bfloat8_b, y `bfp8/`, con todas esas matrices en bfloat8_b. La cabeza LM y el resto de tensores se mantienen en bf16. El tamano del repo es de 4,3 GB y cada carpeta ronda los 2948 MiB.

Es relevante porque demuestra una ruta practica para llevar un modelo ASR de ~1.550 millones de parametros a hardware NPU no convencional, con validacion end-to-end (aunque simulada) sobre Blackhole. La cuantizacion se realiza con GPTQ calibrado sobre 17 clips de FLEURS y se verifica que las matrices cuantizadas se lean exactamente sobre su rejilla BFP en el host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3), pesos cuantizados para Tensix |
| Parametros totales | no disponible en la informacion proporcionada (el modelo base Whisper large-v3 tiene ~1.550 M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 segundos (comportamiento estandar de Whisper) |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en matrices seleccionadas; bf16 en LM head y resto |
| Idiomas soportados | no disponible en la informacion proporcionada (deteccion automatica de idioma por ventana de 30 s) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp8/`), con `quant4.json` describiendo las matrices cuantizadas |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3: un transformer encoder-decoder disenado para transcripcion de audio, con ventanas de 30 segundos y capacidad de deteccion de idioma por ventana. Este repositorio no reentrena el modelo; parte de los pesos FP16 de openai/whisper-large-v3 y aplica cuantizacion post-entrenamiento con GPTQ para las proyecciones de atencion y feed-forward, dejando la cabeza LM y el resto de tensores en bf16.

La innovacion tecnica esta en el formato de cuantizacion block-floating-point propio de Tensix: las matrices cuantizadas se almacenan como valores bf16 sobre rejillas BFP4 o BFP8, lo que permite que la NPU las consuma directamente. En `bfp4/` se cuantizan a bfloat4_b las proyecciones feed-forward del encoder y a bfloat8_b el resto de atencion (self y cross) y feed-forward; en `bfp8/` todas esas matrices van a bfloat8_b. La calibracion GPTQ de `bfp4/` usa 17 clips del split dev de FLEURS (CC BY 4.0), fijados por SHA-256 en `quant4.json` y no incluidos en el repo.

## Capacidades

- Transcripcion automatica del habla (ASR) sobre audio en ventanas de 30 segundos.
- Deteccion automatica de idioma por ventana cuando no se especifica `--language`.
- Generacion de transcripciones con decodificacion greedy (la validacion reportada usa greedy).
- Ejecucion sobre NPU Tenstorrent Tensix mediante el runner `tensix-runner` y el stack tt-metal/ttnn.
- Soporte de dos perfiles de precision (BFP4 y BFP8) para equilibrar memoria y fidelidad.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR estandar de Whisper.

## Casos de uso

- Transcripcion por lotes en infraestructura Tenstorrent: desplegar el modelo en NPU Blackhole para procesar grandes volumenes de audio sin depender de GPU, usando `tensix-runner transcribe` sobre cada fichero WAV.
- Subtitulado y actas de reuniones: aprovechar la ventana de 30 segundos y la deteccion automatica de idioma para generar transcripciones de conversaciones multi-idioma en entornos con hardware Tensix.
- Pipelines de accesibilidad: convertir audio a texto en tiempo casi real sobre aceleradores de bajo consumo, integrando el runner en servicios internos.
- Investigacion en cuantizacion BFP: usar las dos carpetas (`bfp4/` y `bfp8/`) como referencia para estudiar el impacto de BFP4 frente a BFP8 en un modelo ASR conocido.
- Evaluacion de hardware Tensix: emplear el modelo como carga de trabajo de referencia para medir latencia y throughput de la NPU en tareas de encoder-decoder.
- Prototipado de ASR en el borde: desplegar el perfil `bfp4/` en escenarios donde el espacio de memoria es limitado y se acepta una pequena perdida de fidelidad a cambio de menor huella.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es cualitativa: en `bfp4/`, sobre Blackhole simulado con ttsim v1.16.0, la transcripcion greedy coincidio con `transformers` en CPU en 20 de 20 token IDs sobre un clip del split dev de FLEURS. Para `bfp8/` solo se realizo la comprobacion de rejilla, no una validacion end-to-end.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (arquitectura Blackhole). La validacion end-to-end se hizo sobre Blackhole simulado con ttsim v1.16.0.
- Tamano en disco: ~2948 MiB por carpeta (`bfp4/` o `bfp8/`), repo total de 4,3 GB.
- VRAM: no aplica en el sentido de GPU; el modelo esta pensado para memoria de la NPU Tensix. No se especifica la memoria on-chip necesaria.
- GPU: no se documenta soporte para GPU en esta version; el runner indicado es `tensix-runner`.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) sobre el stack tt-metal/ttnn; descarga via `hf download`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/whisper-large-v3-Tenstorrent-Tensix | no disponible (base ~1.550 M) | ventanas de 30 s | NPU Tensix (Blackhole) | Apache 2.0 | Hugging Face, 0 descargas |
| openai/whisper-large-v3 | ~1.550 M | ventanas de 30 s | GPU/CPU | Apache 2.0 | Hugging Face, ampliamente usado |
| Otras cuantizaciones de Whisper large-v3 (p. ej. GGUF/INT8) | ~1.550 M | ventanas de 30 s | CPU/GPU | Apache 2.0 (segun autor) | Comunidad |

La comparativa se limita al modelo base y a cuantizaciones genericas, ya que no se dispone de datos de rendimiento de esta variante frente a alternativas.

## Limitaciones y advertencias

- La validacion end-to-end se realizo sobre Blackhole simulado (ttsim), no sobre hardware fisico; el comportamiento real puede diferir.
- `bfp8/` solo paso la comprobacion de rejilla, sin validacion de transcripcion completa.
- La cuantizacion BFP4 puede degradar la fidelidad de transcripcion frente a FP16; no se aportan metricas WER para cuantificar la perdida.
- Dependencia fuerte del ecosistema Tenstorrent (tt-metal, ttnn, tensix-runner); no es un modelo portable a GPU/CPU sin conversion adicional.
- No se documentan sesgos especificos de esta version; hereda los del modelo base Whisper large-v3, incluidos sesgos conocidos en acentos y variedades dialectales.
- Riesgo de alucinacion tipico de Whisper en audio con ruido o silencios largos.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE de cada carpeta por los cambios respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Codigo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/7c3ff1b
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Documentacion Tenstorrent: https://docs.tenstorrent.com
