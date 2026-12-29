# Xylolabs/Cohere-Transcribe-2.0-Tenstorrent-Tensix

## Resumen

Cohere-Transcribe-2.0-Tenstorrent-Tensix es una conversión de pesos del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, preparada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (en concreto, chips Blackhole). El paquete no es un modelo nuevo entrenado desde cero, sino un conjunto de pesos operativos cuantizados y reorganizados para el stack `ttnn` y el runner `tensix-runner` de Xylolabs, con el objetivo de llevar la inferencia ASR a hardware NPU alternativo a GPU.

El modelo base es un sistema encoder-decoder de transcripción multilingüe con 48 capas de encoder y 8 de decoder, según la estructura de componentes descrita en la model card. La conversión incluye 546 operandos en formato BFP8, 942 en BF16 nativo y 44 estáticos en FP32, con un total de 4,34 GB en el directorio `components-bfp8/`. Cubre 14 idiomas (coreano, inglés, japonés, chino, alemán, español, francés, italiano, portugués, árabe, neerlandés, polaco, vietnamita y griego) y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que demuestra una ruta práctica de despliegue de ASR de calidad producción sobre NPUs de Tenstorrent: en un único chip Blackhole p300c alcanza un RTF de 0,0304 (32,89x en tiempo real) con un WER del 1,69 % sobre LibriSpeech test-clean, consumiendo 38,56 W. Esto abre la puerta a transcripción de bajo consumo energético fuera del ecosistema NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR (48 capas de encoder, 8 de decoder, frontend, subsampling, head y alignment, según los componentes del paquete) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card indica segmentación de grabaciones en tramos de hasta 30 segundos) |
| Tipos de cuantizacion | BFP8 (546 operandos), BF16 nativo (942 operandos), FP32 estático (44 operandos) |
| Idiomas soportados | ko, en, ja, zh, de, es, fr, it, pt, ar, nl, pl, vi, el (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (directorio `components-bfp8/`, 4,34 GB) |

## Arquitectura y entrenamiento

El paquete redistribuye los pesos del modelo base CohereLabs/cohere-transcribe-2.0 en forma de componentes operativos para Tensix: frontend de audio, módulo de subsampling, 48 capas de encoder, 8 capas de decoder, head de salida, módulo de alignment y 9 buckets de frames. Los operandos se presentan en tres precisiones (BFP8, BF16 y FP32 estático) para adaptarse a las unidades de cómputo del NPU. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esos datos corresponden a la model card del modelo original de CohereLabs, no incluida aquí.

La innovación técnica destacable de esta conversión es la cuantización BFP8 (block floating point de 8 bits) aplicada a los operandos de mayor coste, combinada con operandos BF16 nativos y FP32 estáticos para las partes sensibles. El pipeline de inferencia usa `tensix-runner` (v0.4.1 o superior) sobre `ttnn 0.83.0`, con detección automática de idioma, opción `--language` para forzarla y segmentación de audio largo en tramos de hasta 30 segundos cortados en zonas silenciosas.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 14 idiomas, con detección automática de idioma.
- Transcripción de ficheros WAV mediante `tensix-runner transcribe`.
- Segmentación automática de grabaciones largas en tramos de hasta 30 segundos en puntos de silencio.
- Forzado explícito de idioma mediante el parámetro `--language`.
- Ejecución sobre NPU Tenstorrent Blackhole (un solo chip en el benchmark publicado).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo procesa audio largo dividiéndolo en tramos de hasta 30 segundos en zonas silenciosas, lo que permite transcribir conversaciones multi-participante sin recortes manuales.
- Subtitulado y postproducción de vídeo: con un RTF de 0,0304 (32,89x tiempo real) en un chip Blackhole, se puede transcribir material de archivo en lote con latencia muy baja respecto a la duración del audio.
- Atención al cliente con voz: la detección automática de idioma entre 14 lenguas permite enrutar grabaciones de soporte sin etiquetado previo de idioma.
- Documentación clínica o legal dictada: el WER del 1,69 % sobre LibriSpeech test-clean indica precisión suficiente para borradores que luego revisa un profesional.
- Despliegue en entornos con restricciones energéticas: el consumo medido de 38,56 W y 1,172 J por segundo de audio hacen viable la transcripción en edge o en racks con presupuesto térmico limitado.
- Evaluación de hardware alternativo a GPU: el paquete sirve como referencia reproducible (protocolo en `BENCHMARKS.md`) para comparar NPUs Tenstorrent frente a GPUs en cargas ASR.
- Integración en pipelines de datos: la descarga selectiva con `hf download --include "components-bfp8/*"` permite incorporar el modelo a flujos automatizados de transcripción masiva.

## Benchmarks y rendimiento

Medido en un chip Tenstorrent Blackhole p300c en un QuietBox 2 (`ttnn 0.83.0`, `tensix-runner` del 2026-12-17) sobre 40 enunciados de LibriSpeech test-clean (362,0 s de audio, pasada en caliente tras el warmup de buckets):

| Variante | Chips | RTF | Velocidad | WER | Wall (s) | Carga (s) | Potencia (W) | Energía (J/audio-s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `components-bfp8/` | 1 | 0,0304 | 32,89x | 1,69 % | 11,00 | 0,78 | 38,56 | 1,172 |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) ni benchmarks en GPU.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, probado en un único chip Blackhole p300c dentro de un QuietBox 2.
- VRAM: no aplica; el paquete está preparado para la memoria del NPU, con 4,34 GB de operandos en `components-bfp8/`.
- GPU: no se documenta ejecución en GPU para esta conversión; el modelo base CohereLabs/cohere-transcribe-2.0 es la referencia para ese escenario.
- Cabe en GPU consumer: no disponible para esta variante Tensix.
- Despliegue: `tensix-runner` v0.4.1 o superior sobre `ttnn 0.83.0`; descarga con `hf download Xylolabs/Cohere-Transcribe-2.0-Tenstorrent-Tensix --include "components-bfp8/*"`.
- Latencia y throughput: 11,00 s de wall time para 362,0 s de audio (RTF 0,0304, 32,89x), con 0,78 s de carga y 38,56 W de potencia.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere-Transcribe-2.0-Tenstorrent-Tensix | Conversión cuantizada para NPU Tensix | no disponible (tramos de 30 s) | WER 1,69 % en LibriSpeech test-clean (Blackhole p300c) | Apache 2.0 | Hugging Face, 62 descargas |
| CohereLabs/cohere-transcribe-2.0 | Modelo base original | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Whisper (familia OpenAI) | ASR encoder-decoder | 30 s por ventana | no disponible en esta ficha | MIT (variantes abiertas) | Hugging Face y múltiples runners |

La comparación con alternativas de la misma categoría (otros ASR multilingües) no está respaldada por datos de benchmarks en la información proporcionada; solo se dispone del resultado propio frente a LibriSpeech test-clean.

## Limitaciones y advertencias

- Es una conversión de pesos de terceros (Xylolabs), no un modelo entrenado por el autor del paquete; la calidad depende del modelo base CohereLabs/cohere-transcribe-2.0.
- El proyecto es independiente y no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Los benchmarks publicados se limitan a 40 enunciados de LibriSpeech test-clean en un único chip Blackhole p300c; no hay datos de otros idiomas, dominios ruidosos ni acentos.
- El rendimiento en idiomas distintos del inglés no está cuantificado en la información disponible.
- La segmentación en tramos de hasta 30 segundos puede afectar a grabaciones con solapamiento de hablantes o sin pausas claras.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse por dominio antes de uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar `LICENSE`, `NOTICE` y `CODE_LICENSE` del paquete.
- Requiere hardware Tenstorrent Blackhole y `tensix-runner` v0.4.1+; no es desplegable en GPU con este paquete.
- El modelo tiene 62 descargas y 0 likes en el momento de la consulta, lo que indica un nivel de validación comunitario bajo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Cohere-Transcribe-2.0-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/cohere-transcribe-2.0-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de preparación de pesos: https://github.com/XylolabsInc/tensix-bfp-gptq
- Protocolo de benchmarks: BENCHMARKS.md (referenciado en la model card del repositorio de Hugging Face)
