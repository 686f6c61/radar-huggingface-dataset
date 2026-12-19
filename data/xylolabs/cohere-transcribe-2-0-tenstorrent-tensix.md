# Xylolabs/Cohere-Transcribe-2.0-Tenstorrent-Tensix

## Resumen

Cohere-Transcribe-2.0-Tenstorrent-Tensix es un paquete de pesos preparados y optimizados por Xylolabs para ejecutar el modelo de reconocimiento automatico del habla (ASR) CohereLabs/cohere-transcribe-2.0 sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole y Wormhole). No se trata de un modelo nuevo, sino de una conversión de operandos del modelo base a formatos nativos del hardware: BFP8, BF16 y FP32 estáticos, empaquetados en el directorio `components-bfp8/`.

El paquete contiene el frontend, el subsampling, 48 capas de encoder, 8 capas de decoder, la cabeza de salida, el módulo de alineación y 9 buckets de frames. En total son 546 operandos en BFP8, 942 en BF16 nativo y 44 en FP32 estático, con un tamaño de repositorio de 4,3 GB. El modelo base cubre 14 idiomas (ko, en, ja, zh, de, es, fr, it, pt, ar, nl, pl, vi, el) y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que habilita la inferencia de un modelo ASR multilingüe de Cohere sobre NPUs de Tenstorrent sin depender de GPUs NVIDIA, con métricas publicadas de rendimiento energético y precisión (WER) medidas sobre LibriSpeech test-clean.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (48 capas encoder, 8 capas decoder) con frontend, subsampling, head y modulo de alineacion; formato de operandos Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (546 operandos), BF16 nativo (942 operandos), FP32 estatico (44 operandos) |
| Idiomas soportados | ko, en, ja, zh, de, es, fr, it, pt, ar, nl, pl, vi, el (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (operandos Tensix empaquetados en `components-bfp8/`) |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automatico del habla de tipo encoder-decoder, con 48 capas en el encoder y 8 en el decoder, mas un frontend de procesamiento de audio, una etapa de subsampling, una cabeza de salida y un modulo de alineacion. El paquete de Xylolabs reorganiza los pesos en operandos compatibles con el stack `ttnn` de Tenstorrent, clasificados en tres precisiones: BFP8 para la mayoria de las matrices, BF16 nativo y FP32 estatico para las operaciones que requieren mayor rango dinamico.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del modelo base en la informacion proporcionada. El paquete incluye 9 buckets de frames, un mecanismo de precomputo de formas para reducir el coste de compilacion y ejecucion en el NPU.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingüe en 14 idiomas: coreano, ingles, japones, chino, aleman, espanol, frances, italiano, portugues, arabe, neerlandes, polaco, vietnamita y griego.
- Procesamiento de audio con frontend, subsampling y alineacion temporal incluidos en el paquete de operandos.
- Ejecucion sobre NPUs Tenstorrent Tensix (Blackhole y Wormhole) mediante el stack `ttnn`.
- Carga selectiva de componentes mediante `load_components.py` para inspeccion directa de tensores.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y llamadas multilingües: el modelo cubre 14 idiomas y puede desplegarse en un chip Blackhole p300c con un RTF de 0,0304, lo que permite transcribir audio en tiempo real con margen amplio.
- Subtitulado y transcripcion de contenido audiovisual: con 32,89x de velocidad respecto al tiempo real, se pueden procesar horas de audio en minutos sobre hardware de bajo consumo.
- Procesamiento en el borde (edge) sin GPU: al ejecutarse sobre NPUs Tensix con 38,56 W medidos, es adecuado para despliegues en entornos con restricciones termicas o de suministro electrico.
- Pipelines de transcripcion por lotes en servidores con aceleradores Tenstorrent: el formato de buckets de frames permite agrupar audios de duraciones similares para amortizar el coste de compilacion.
- Investigacion en eficiencia energetica de ASR: el paquete publica metricas de energia por segundo de audio (1,172 J/audio-s), util para comparar arquitecturas de aceleradores.
- Integracion en sistemas de accesibilidad (transcripcion de voz a texto en tiempo real) en idiomas como arabe, coreano o vietnamita, donde la oferta de modelos ASR eficientes es mas limitada.
- Evaluacion y benchmarking de hardware Tenstorrent: el repositorio incluye protocolo de benchmarks y permite reproducir mediciones de WER y throughput.

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre un chip Tenstorrent Blackhole p300c en un QuietBox 2 (`ttnn 0.83.0`, `tensix-runner 556211e`), sobre 40 enunciados de LibriSpeech test-clean (362,0 s de audio, pasada en caliente tras warmup de buckets):

| Variante | Chips | RTF | Velocidad | WER | Wall (s) | Carga (s) | Potencia (W) | Energia (J/audio-s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `components-bfp8/` | 1 | 0,0304 | 32,89x | 1,69% | 11,00 | 0,78 | 38,56 | 1,172 |

No se han publicado resultados comparativos con otros modelos ASR en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c y, segun los tags, tambien Wormhole). No esta pensado para GPU NVIDIA ni CPU convencional.
- Un solo chip Blackhole p300c es suficiente para la variante `components-bfp8/` (medido en QuietBox 2).
- Tamano en disco: 4,3 GB para el directorio `components-bfp8/`.
- Tiempo de carga medido: 0,78 s en caliente.
- Consumo medido: 38,56 W durante la inferencia.
- Despliegue: mediante `tensix_runner.models.cohere_transcribe_v2.CohereTranscribeV2` del repositorio `tensix-runner`, o inspeccion directa con `components-bfp8/load_components.py`.
- No se documentan requisitos de VRAM ni compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el formato de pesos es especifico de Tensix.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos ASR en la informacion proporcionada. Como referencia estructural, el modelo base es CohereLabs/cohere-transcribe-2.0 (mismo modelo, pesos sin preparar para Tensix), pero no se han publicado metricas de este ultimo en la informacion disponible para comparar directamente.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Cohere-Transcribe-2.0-Tenstorrent-Tensix | no disponible | no disponible | 14 | Apache 2.0 | Tenstorrent Tensix |
| CohereLabs/cohere-transcribe-2.0 | no disponible | no disponible | no disponible | Apache 2.0 (segun base) | GPU/CPU generico |
| Otros modelos ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El paquete esta acoplado al stack `ttnn` y a la version concreta de `tensix-runner` (commit 556211e); cambios de version pueden romper la compatibilidad de operandos.
- Los benchmarks se han medido sobre un unico chip Blackhole p300c y un conjunto de 40 enunciados de LibriSpeech test-clean en ingles; el rendimiento en otros idiomas o dominios no esta documentado.
- El WER de 1,69% corresponde a ingles test-clean; no hay datos de WER para los otros 13 idiomas.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto del modelo base en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se dispone de informacion sobre el proceso de entrenamiento del modelo base, por lo que no se pueden evaluar riesgos derivados de datos de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Cohere-Transcribe-2.0-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Commit de referencia de tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/556211e604b29e01a68eeb5be3ddfc74a2abd81b
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Protocolo de benchmarks: BENCHMARKS.md (referenciado en la model card del repositorio)
