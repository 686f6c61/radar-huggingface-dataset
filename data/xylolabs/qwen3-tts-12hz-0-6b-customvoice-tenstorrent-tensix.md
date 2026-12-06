# Xylolabs/Qwen3-TTS-12Hz-0.6B-CustomVoice-Tenstorrent-Tensix

## Resumen

Qwen3-TTS-12Hz-0.6B-CustomVoice-Tenstorrent-Tensix es una adaptacion cuantizada del modelo de sintesis de voz Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice de Alibaba Qwen, publicada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole). El modelo conserva la funcionalidad de text-to-speech con seleccion de hablante integrado y deteccion automatica de idioma, pero sus pesos se han reformateado a cuadriculas block-floating-point (BFP4 y BFP8) compatibles con el stack tt-metal/ttnn/tt-forge.

La relevancia de esta ficha es acotada pero clara: demuestra la viabilidad de llevar un TTS de 0,6B parametros a NPUs de Tenstorrent con perdida de fidelidad minima. Los chequeos por capa reportados por el autor alcanzan un PCC minimo de 0,999929 en BFP4 y 0,999946 en BFP8 frente a la referencia en CPU, y la validacion end-to-end en BFP4 reproduce 64 de 64 codigos generados. El repositorio ocupa 3,0 GB y contiene dos carpetas de pesos independientes (`bfp4/` y `bfp8/`), cada una con su propio LICENSE y NOTICE.

No es un modelo nuevo: es un artefacto de despliegue. Quien busque calidad de sintesis debe consultar el modelo base; quien busque ejecutar TTS en hardware Tenstorrent encontrara aqui los pesos y el runner necesarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basada en transformer con "talker", "code predictor" y decodificador de tokenizer de voz (derivada del modelo base Qwen3-TTS) |
| Parametros totales | 0,6B (segun denominacion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) sobre cuadriculas Tensix; mezcla con bf16 en cabezas y proyecciones no cuantizadas |
| Idiomas soportados | no disponible (el runner soporta `--language` con deteccion automatica por defecto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp8/`, 2068,33 MiB cada una) |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-0.6B-CustomVoice es un sistema de sintesis de voz con una arquitectura compuesta por un "talker" (modelo generativo principal), un "code predictor" (prediccion de codigos acusticos) y un decodificador de tokenizer de voz que convierte tokens en forma de onda. La variante publicada por Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento con GPTQ sobre las proyecciones de atencion y MLP del talker y del code predictor, y sobre las proyecciones del transformer del decodificador del tokenizer de voz.

La cuantizacion se realiza a cuadriculas block-floating-point nativas de Tensix. En `bfp4/`, las proyecciones del talker usan bfloat4_b, las del code predictor y del decodificador usan bfloat8_b, y las cabezas (codec head, text projection, LM heads) permanecen en bf16. En `bfp8/`, todas las proyecciones cuantizadas usan bfloat8_b. Las matrices afectadas se almacenan como valores bf16 sobre su cuadricula BFP correspondiente; el resto de tensores se copia del modelo base en bf16. La calibracion GPTQ para `bfp4/` empleo textos en ingles (`calib_en` y `calib2_en`, fijados por SHA-256 en `quant4.json` y no incluidos en el repo), ejecutados a traves de la referencia `qwen-tts` 0.1.1.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto de entrada, con salida en fichero WAV.
- Seleccion de hablante integrado mediante el parametro `--speaker` del runner.
- Deteccion automatica de idioma por defecto, con posibilidad de forzar idioma mediante `--language`.
- Generacion de codigos acusticos mediante el code predictor, posteriormente decodificados a audio por el tokenizer de voz.
- Ejecucion sobre NPUs Tenstorrent Tensix mediante el runner `tensix-runner`.
- Verificacion de integridad de pesos con el subcomando `check --host` (898 tensores por carpeta).

## Casos de uso

- Despliegue de TTS en infraestructura Tenstorrent: el modelo esta empaquetado especificamente para NPUs Tensix, por lo que permite ejecutar sintesis de voz en hardware Blackhole sin adaptar manualmente los pesos.
- Generacion de audiolibros o narracion por lotes: con seleccion de hablante y deteccion automatica de idioma, se puede procesar texto largo en pipelines offline sobre el runner `tensix-runner speak`.
- Prototipado de asistentes de voz en entornos con NPU: el modelo se integra en el stack tt-metal/ttnn/tt-forge, adecuado para validar latencia y calidad en un dispositivo de borde con acelerador Tenstorrent.
- Evaluacion comparativa de cuantizacion BFP4 frente a BFP8: las dos carpetas permiten medir el impacto de la precision en la calidad de sintesis (PCC por capa y coincidencia end-to-end de codigos).
- Investigacion en cuantizacion block-floating-point: el repo documenta el mapeo exacto de tensores cuantizados y sirve como referencia reproducible para estudiar GPTQ sobre cuadriculas BFP.
- Integracion en pipelines de CI que verifiquen integridad de pesos: el subcomando `check --host` lee y valida los 898 tensores de cada carpeta, util para control de calidad en despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de validacion de fidelidad numerica frente a la referencia en CPU:

| Prueba | Carpeta | Resultado |
|---|---|---|
| Chequeo de capas (PCC minimo, Blackhole/ttsim) | `bfp4/` | 0,999929 |
| Chequeo de capas (PCC minimo, Blackhole/ttsim) | `bfp8/` | 0,999946 |
| Chequeo end-to-end (codigos generados coincidentes) | `bfp4/` | 64 de 64 |
| Chequeo de integridad de tensores (`check --host`) | ambas | 898 tensores por carpeta |

No se proporcionan datos de MOS, WER, latencia ni throughput.

## Requisitos de hardware

- NPU Tenstorrent Blackhole (arquitectura Tensix); las validaciones se realizaron con el simulador ttsim v1.16.0.
- CPU x86_64 para las comprobaciones de host y la generacion de referencias.
- Tamano en disco: 2068,33 MiB por carpeta (`bfp4/` o `bfp8/`), aproximadamente 2,0 GiB cada una; el repo completo ocupa 3,0 GB.
- Despliegue mediante `tensix-runner` (comando `tensix-runner speak`), descargando los pesos con `hf download ... --include "bfp4/*"`.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el modelo esta atado al stack tt-metal/ttnn/tt-forge.
- VRAM, latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-TTS-12Hz-0.6B-CustomVoice-Tenstorrent-Tensix | 0,6B | no disponible | Apache 2.0 | Tenstorrent Tensix | Hugging Face (0 descargas) |
| Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice (base) | 0,6B | no disponible | Apache 2.0 | GPU/CPU generico | Hugging Face |
| Otras variantes cuantizadas del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de informacion sobre otras alternativas de TTS de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de despliegue, no un modelo nuevo: la calidad de sintesis es la del modelo base, condicionada por la cuantizacion BFP4/BFP8.
- La cuantizacion GPTQ de `bfp4/` se calibro exclusivamente con textos en ingles, lo que puede degradar el rendimiento en otros idiomas pese a la deteccion automatica de idioma.
- Solo se ha validado sobre Blackhole simulado (ttsim v1.16.0); no hay evidencia publicada de ejecucion en silicio real.
- Dependencia fuerte del ecosistema Tenstorrent (tt-metal, ttnn, tt-forge, `tensix-runner`); no es portable a GPU convencionales sin reconvertir pesos.
- Riesgo de alucinacion acustica y artefactos de audio, especialmente en BFP4 y en textos fuera de la distribucion de calibracion.
- Los ficheros de calibracion (`calib_en`, `calib2_en`) no se incluyen en el repo, lo que dificulta reproducir exactamente el proceso de cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el NOTICE y el LICENSE de cada carpeta por separado.
- Sin descargas ni likes en el momento de la consulta: ecosistema practicamente sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-0.6B-CustomVoice-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Codigo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/7c3ff1b
- Runner (tensix-runner): https://github.com/XylolabsInc/tensix-runner
- Documentacion Tenstorrent: https://docs.tenstorrent.com
