# Xylolabs/whisper-large-v3-Tenstorrent-Tensix

## Resumen

Whisper large-v3 Tenstorrent Tensix es una exportacion cuantizada de openai/whisper-large-v3 preparada por Xylolabs para ejecutarse en aceleradores NPU Tensix de Tenstorrent. Se trata de un modelo de reconocimiento automatico del habla (ASR) que conserva la arquitectura encoder-decoder del Whisper original, pero cuyos pesos se reorganizan en mosaicos propios de TT-NN y se comprimen en formatos de punto flotante por bloques (`bfloat4_b` y `bfloat8_b`). El objetivo es permitir la inferencia de un modelo de ~1.550 millones de parametros sobre hardware de Tenstorrent (Blackhole y, presumiblemente, Wormhole) con un consumo de chip medido de 46-52 W.

La pieza resulta relevante porque demuestra que un modelo ASR de gran tamano puede ejecutarse en NPU con un factor de tiempo real superior a 15x y un WER de 1,16 % en LibriSpeech `test-clean`, un rendimiento muy cercano al del modelo original en FP16. Se distribuye en dos variantes: `bfp4-packed/` (1436 MiB) y `bfp8-packed/` (1636 MiB), ambas con el LM head y las normalizaciones en `bf16`.

El proyecto es una iniciativa comunitaria independiente de Xylolabs, no afiliada a Tenstorrent Inc., y requiere `tensix-runner` v0.2.0 o superior junto con el ecosistema `tt-metal`/`ttnn`/`tt-forge`. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3), con pesos empaquetados en mosaicos Tensix y cuantizacion por bloques (`bfloat4_b`/`bfloat8_b`) |
| Parametros totales | ~1.550 millones (heredados de whisper-large-v3; no se indica recuento exacto en la informacion disponible) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos (caracteristica estandar de Whisper large-v3; no se explicita en la model card) |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point), `bf16` para LM head y normalizaciones |
| Idiomas soportados | no disponible en la model card (el modelo base Whisper large-v3 soporta multilingue; no se detalla listado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con empaquetado TT-NN Tensix (`tensix_pack.json`, `quant4.json`); descomprimible a `bf16` via `tensix_bfp.packed` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3: un transformer encoder-decoder disenado para transcripcion de audio, que procesa ventanas de 30 segundos de audio log-Mel y genera tokens de texto. En esta exportacion, las matrices cuantizadas se almacenan como mosaicos Tensix propios de la libreria TT-NN y se cuantizan mediante GPTQ para el formato `bfloat4_b`. Las dos carpetas disponibles difieren en la precision asignada a cada bloque: `bfp4-packed/` usa `bfloat4_b` en las FFN del encoder y `bfloat8_b` en atencion del encoder y en atencion/FFN del decoder; `bfp8-packed/` usa `bfloat8_b` en toda la atencion y las FFN, manteniendo el LM head y las normalizaciones en `bf16`.

No se proporciona informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO). El unico dato de calibracion es que la cuantizacion GPTQ de `bfp4-packed/` emplea 17 clips de desarrollo de FLEURS (CC BY 4.0). La innovacion tecnica destacable es el empaquetado en mosaicos Tensix que permite ejecutar el modelo en NPU con `tensix-runner` v0.2.0 o superior, con decodificacion trazada (`--kernels`) y deteccion automatica de idioma por ventana de 30 segundos.

## Capacidades

- Reconocimiento automatico del habla (ASR) sobre audio en ventanas de 30 segundos, con transcripcion en streaming por ventanas.
- Deteccion automatica del idioma por ventana de 30 segundos si se omite `--language`; seleccion explicita de idioma mediante codigo.
- Transcripcion multilingue heredada de Whisper large-v3 (listado concreto de idiomas no disponible en la model card).
- Inferencia en hardware Tenstorrent Tensix (Blackhole p300c verificado; Wormhole no verificado en los datos disponibles).
- Carga y ejecucion mediante `tensix-runner transcribe`, con opcion de decodificacion trazada (`--kernels`).
- No se documentan capacidades de tool calling, agentes, vision, audio de salida ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de reuniones y llamadas offline: el modelo procesa ventanas de 30 segundos con deteccion automatica de idioma, adecuado para despliegues en dispositivos con NPU Tenstorrent donde no se desea enviar audio a la nube.
- Subtitulado y transcripcion de archivos extensos en lotes: con un factor de 15,3x tiempo real en Blackhole p300c, un archivo de una hora puede transcribirse en unos 4 minutos en un solo chip.
- Analisis de audio en entornos industriales o de borde: el consumo medido de 46-52 W por chip y el empaquetado en 1,4-1,6 GiB permiten integrar ASR en equipos con restricciones termicas y de memoria.
- Servicios de transcripcion multilingue con seleccion de idioma por codigo o deteccion automatica por ventana, util para centros de atencion con contenido en varios idiomas.
- Investigacion en eficiencia de cuantizacion BFP: el par de variantes `bfp4-packed`/`bfp8-packed` permite comparar el impacto de la precision en WER (ambas reportan 1,16 % en LibriSpeech `test-clean`) y en consumo (46,0 W frente a 51,9 W).
- Pipelines de evaluacion ASR en hardware especializado: integracion con `tensix-runner` para medir RTF, potencia y WER de forma reproducible con trazas de kernel.
- Prototipado de aplicaciones de voz en placas TT-QuietBox 2: las instrucciones de descarga y ejecucion con `hf download` y `tensix-runner transcribe` permiten montar una demo de transcripcion con un solo comando.

## Benchmarks y rendimiento

Mediciones publicadas en un Tenstorrent Blackhole p300c (TT-QuietBox 2, `ttnn 0.83.0`, `tensix-runner` fuente de 2026-12-18 y `tensix-kernels` fuente de 2026-12-17), sobre 40 clips de LibriSpeech `test-clean` (362,0 s de audio) con decodificacion trazada, RTF en ventana caliente de 30 s y potencia leida por TT-KMD `hwmon`:

| Folder | 40-clip traced RTF | Warm 30 s RTF | LibriSpeech WER | Chip power | Load (s) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 0,0884 | 0,0653 (15,3x RT) | 1,16 % | 46,0 W | 14,2 |
| `bfp8-packed/` | 0,0879 | 0,0656 (15,2x RT) | 1,16 % | 51,9 W | 16,2 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo ASR.

## Requisitos de hardware

- VRAM/espacio de pesos: 1436,16 MiB para `bfp4-packed/` y 1636,16 MiB para `bfp8-packed/` (tamano del repo: 2,2 GB).
- GPU/NPU recomendadas: Tenstorrent Blackhole p300c (verificado); la model card no confirma compatibilidad con Wormhole ni con GPU NVIDIA/AMD.
- Consumer GPU: no aplica; el modelo esta empaquetado en mosaicos Tensix y requiere el runtime `tensix-runner` v0.2.0 o superior, no es un GGUF ni un safetensors estandar cargable en llama.cpp o Ollama.
- Opciones de despliegue: `tensix-runner transcribe` (CLI) y el ecosistema `tt-metal`/`ttnn`/`tt-forge`; tambien se menciona el Model Zoo de Xylolabs.
- Latencia y throughput: RTF de 0,0653 (15,3x tiempo real) en ventana caliente de 30 s para `bfp4-packed/`; RTF de 0,0884 sobre 40 clips trazados. Tiempo de carga de 14,2 s (`bfp4`) y 16,2 s (`bfp8`).
- Potencia: 46,0 W por chip (`bfp4-packed/`) y 51,9 W (`bfp8-packed/`) segun TT-KMD `hwmon`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/whisper-large-v3-Tenstorrent-Tensix (`bfp4-packed`) | ~1.550 M (heredados) | Ventana de 30 s | 1,16 % (40 clips, Blackhole p300c) | Apache 2.0 | Hugging Face, requiere `tensix-runner` |
| openai/whisper-large-v3 (FP16) | ~1.550 M | Ventana de 30 s | No publicado en la informacion disponible | Apache 2.0 | Hugging Face, transformers |
| whisper-large-v3-turbo | No disponible en la informacion | Ventana de 30 s | No disponible | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF de whisper-large-v3 | ~1.550 M | Ventana de 30 s | No disponible | Apache 2.0 | Hugging Face, llama.cpp |

La comparativa cuantitativa con las alternativas no puede completarse porque la informacion proporcionada solo incluye benchmarks del export Tensix; no hay cifras de WER para el modelo base FP16 ni para otras cuantizaciones.

## Limitaciones y advertencias

- La cuantizacion `bfloat4_b`/`bfloat8_b` y el empaquetado Tensix son especificos de Tenstorrent; el modelo no es cargable en transformers estandar, llama.cpp, Ollama, vLLM o TGI.
- Requiere `tensix-runner` v0.2.0 o superior; versiones anteriores no son compatibles.
- Solo se ha verificado en un Blackhole p300c; el comportamiento en Wormhole u otras placas no esta documentado.
- El listado de idiomas soportados no se detalla en la model card; aunque hereda el soporte multilingue de Whisper large-v3, no se puede confirmar la cobertura exacta.
- Los benchmarks de WER proceden de 40 clips de LibriSpeech `test-clean` (ingles, audio limpio); no hay datos de rendimiento en audio ruidoso, acentos marcados ni otros idiomas.
- La calibracion GPTQ de `bfp4-packed/` usa solo 17 clips de FLEURS, lo que puede introducir sesgos hacia las condiciones acusticas de ese conjunto.
- Riesgo de alucinacion propio de los modelos Whisper en segmentos de silencio o audio no verbal, segun la documentacion del modelo base; no se documenta mitigacion especifica en este export.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha compania.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 descargas y 0 likes en el momento de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openai/whisper-large-v3 (revision `06f233fe06e710322aca913c1bc4249a0d71fce1`)
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/whisper-large-v3-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Dataset de calibracion FLEURS: https://huggingface.co/datasets/google/fleurs
