# strangelab/Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed

## Resumen

Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed es una cuantizacion en formato GGUF de un modelo de reconocimiento automatico del habla (ASR) especializado en japones, publicado por el usuario strangelab a partir del modelo base cstr/Haas-ja-v1.0-GGUF. El modelo esta orientado a la transcripcion de audio en japones y a la generacion de subtitulos en formato SRT, integrandose con la herramienta CrispASR (una CLI de transcripcion y edicion de subtitulos).

La relevancia de esta variante concreta reside en su estrategia de cuantizacion mixta Q3/Q2: reduce la descarga de pesos un 23,6 % respecto a la cuantizacion estandar Q4_K (295,1 MB frente a 386,4 MB) manteniendo, segun las mediciones del autor, un numero de ediciones de caracteres muy proximo al de Q4_K en varios conjuntos de prueba en japones. Con 615.896.096 parametros y un repositorio de 0,3 GB, esta pensado para despliegues ligeros, incluidos entornos de escritorio y dispositivos con recursos limitados.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, y declara soporte exclusivo para el idioma japones (codigo `ja`). La informacion disponible no detalla la arquitectura interna ni los datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automatico del habla; libreria ggml) |
| Parametros totales | 615.896.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3 mixta (Q3/Q2); el modelo base dispone de variantes Q4_K y Q8_0 segun las mediciones del autor |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ggml) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base (tipo de red, numero de capas, mecanismo de atencion) ni sobre el proceso de entrenamiento (volumen de datos, composicion del corpus, uso de tecnicas como RLHF o DPO). Los metadatos indican que se trata de un modelo de la libreria ggml, con 615.896.096 parametros, derivado del modelo cstr/Haas-ja-v1.0-GGUF mediante cuantizacion.

La innovacion tecnica destacable de esta variante es la cuantizacion mixta Q3/Q2, que combina niveles de cuantizacion distintos segun la capa o tensor. Segun las mediciones del autor, esta aproximacion reduce el tamano de descarga un 23,6 % frente a Q4_K y mantiene una calidad de transcripcion comparable en terminos de ediciones de caracteres en varios corpus de prueba en japones, con ligeras variaciones segun el conjunto (mejor en algunos, peor en otros). El modelo esta disenado para funcionar con CrispASR, una herramienta que genera subtitulos SRT y permite edicion posterior con reglas de segmentacion (por ejemplo, division a 50 caracteres o cues de duracion maxima).

## Capacidades

- Reconocimiento automatico del habla en japones (transcripcion de audio a texto).
- Generacion de subtitulos en formato SRT, con soporte de segmentacion y edicion de cues mediante CrispASR.
- Procesamiento de audio de conversaciones y locuciones continuas; las pruebas del autor incluyen radio (FM Amagasaki, J-WAVE), conversaciones (IngCrowd) y lecturas de LibriVox.
- Capacidad de manejar turnos de habla cortos (inferiores a un segundo) y locucion continua, con metricas de cobertura de habla no transcrita.
- No se declaran capacidades de vision, audio generativo, tool calling, agentes ni razonamiento multi-paso; es un modelo especificamente ASR.
- Soporte multilingue limitado exclusivamente al japones.

## Casos de uso

- Generacion de subtitulos para videos en japones: el modelo transcribe el audio y, mediante CrispASR, produce archivos SRT con segmentacion configurable (por ejemplo, cues de hasta 24 caracteres o 6 segundos), adecuado para plataformas de video y localizacion.
- Transcripcion de programas de radio y podcast en japones: las pruebas del autor sobre emisiones de FM Amagasaki y J-WAVE muestran un rendimiento consistente (201 y 163 ediciones de caracteres sobre 2540 y 2266 caracteres de referencia), lo que lo hace util para archivo y busqueda de contenido.
- Analisis de conversaciones y entrevistas: con 558 ediciones sobre 1969 caracteres de referencia en conversaciones de IngCrowd, es aplicable a transcripcion de dialogo con multiples hablantes y turnos cortos.
- Subtitulado de audiolibros y lecturas: las pruebas sobre LibriVox (194 ediciones sobre 1109 caracteres) indican viabilidad para lecturas continuas, aunque con mayor tasa de error que en locucion de radio.
- Despliegue en entornos con recursos limitados: al ocupar 295,1 MB en descarga, puede ejecutarse en equipos de escritorio, portatiles o dispositivos embebidos para transcripcion local sin dependencia de la nube.
- Integracion en pipelines de accesibilidad: generacion automatica de subtitulos para contenido en japones en tiempo casi real o por lotes, con edicion posterior en CrispASR para ajustar segmentacion y corregir errores.
- Archivado y busqueda de contenido audiovisual japones: transcripcion masiva de grabaciones para indexacion textual y recuperacion de informacion.

## Benchmarks y rendimiento

Los datos siguientes proceden de las mediciones declaradas por el autor (no verificadas) en la model card. La metrica principal es el numero de ediciones de caracteres frente a transcripciones de referencia (menor es mejor).

| Conjunto de prueba | Caracteres de referencia | Ediciones Q3 mixta | Ediciones Q4_K | Observaciones |
|---|---|---|---|---|
| FM Amagasaki | 2540 | 201 | 217 | Q3 mixta mejora a Q4_K |
| J-WAVE | 2266 | 163 | 154 | Q4_K ligeramente mejor |
| IngCrowd (dos conversaciones) | 1969 | 558 | 565 | Q3 mixta ligeramente mejor |
| 48 clips leidos y actuados | 1809 | 78 | 76 | Q4_K ligeramente mejor |
| 48 clips adicionales leidos y actuados | 1844 | 73 | 70 | Q4_K ligeramente mejor |
| Dos lecturas continuas de LibriVox | 1109 | 194 | 186 | Q4_K ligeramente mejor |

| Metrica de despliegue | Q3 mixta | Q4_K |
|---|---|---|
| Descarga de pesos (MB) | 295,1 | 386,4 |
| Reduccion de descarga | 23,6 % | referencia |

Pruebas adicionales con CrispASR 0.8.59 en macOS sobre cinco extractos de conversacion en japones (IngCrowd/japanese-themed-dialogue, 581,26 segundos de audio, 3597 caracteres normalizados de referencia, 99 turnos de hasta un segundo):

| Metrica | Q3 mixta (compact) | Q4_K original | Q4_K dialogo | Q8_0 dialogo |
|---|---|---|---|---|
| Ediciones de caracteres | 1089 | 1105 | 1225 | 1189 |
| Turnos cortos sin cue | 7 | 9 | 16 | 14 |
| Habla sin cubrir (s) | 36,16 | 40,67 | 61,43 | 57,29 |

En segmentacion de subtitulos, la CLI compacta sin flags de division produjo 89 cues, de los cuales 46 superaban 24 caracteres, 39 superaban 6 segundos y 12 eran inferiores a 1 segundo; el editor estandar produjo 125 cues (55 de mas de 24 caracteres, 35 de mas de 6 segundos, 18 de menos de 1 segundo).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, WER sobre corpus publicos) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa 295,1 MB en disco en esta cuantizacion Q3 mixta; con los buffers de ejecucion de ggml, el consumo de memoria es del orden de unos cientos de megabytes, apto para practicamente cualquier GPU o CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) o incluso iGPU es suficiente. No se han declarado requisitos especificos para A100 o H100.
- Cabe en GPU consumer: si, en toda la gama, incluidos portatiles y dispositivos embebidos.
- Opciones de despliegue: CrispASR (herramienta de referencia del autor, probada en version 0.8.59 sobre macOS); al ser formato GGUF/ggml, es compatible con el ecosistema llama.cpp y herramientas derivadas, aunque la model card solo documenta el uso con CrispASR.
- Latencia y throughput estimados: no disponibles. Las mediciones del autor se centran en calidad de transcripcion y no reportan tiempos de inferencia.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de otros modelos ASR en japones en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. La comparativa interna disponible es entre cuantizaciones del mismo modelo:

| Variante | Descarga (MB) | Ediciones FM Amagasaki | Ediciones J-WAVE | Ediciones IngCrowd |
|---|---|---|---|---|
| Q3 mixta (esta) | 295,1 | 201 | 163 | 558 |
| Q4_K | 386,4 | 217 | 154 | 565 |
| Q8_0 (dialogo) | no disponible | no disponible | no disponible | 1189 (sobre 3597 caracteres en conversaciones) |

Como alternativas de la misma categoria (ASR en japones en formato GGUF) podrian considerarse modelos derivados de Whisper cuantizados a GGUF, pero no se dispone de sus metricas en esta informacion, por lo que la comparativa con ellos queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documentan sesgos especificos del modelo base.
- Riesgo de alucinacion: como todo modelo ASR, puede generar transcripciones incorrectas o inventadas en audio con ruido, acentos marcados o habla solapada; las tasas de edicion medidas (por ejemplo, 558 ediciones sobre 1969 caracteres en conversaciones) indican un margen de error apreciable en dialogo espontaneo.
- Limitaciones de idioma: soporta exclusivamente japones (`ja`); no esta entrenado ni validado para otros idiomas.
- Limitaciones de contexto y segmentacion: la segmentacion de subtitulos puede producir cues demasiado largos (46 de 89 cues superaban 24 caracteres en la CLI compacta sin flags) o demasiado cortos (12 cues inferiores a 1 segundo); se recomienda usar flags de division o el editor de CrispASR.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se declaran restricciones adicionales.
- Caveats para produccion: las metricas de calidad son mediciones del propio autor, marcadas como no verificadas, sobre conjuntos de prueba limitados (miles de caracteres, no horas de audio); no hay benchmarks estandar ni evaluacion independiente. El modelo esta vinculado a CrispASR para el flujo de generacion de SRT, y la version probada es 0.8.59 en macOS; el comportamiento en otras plataformas no esta documentado. La cuantizacion Q3/Q2 puede degradar la precision en dominios no cubiertos por las pruebas (audio ruidoso, terminologia tecnica, nombres propios).

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed
- Modelo base: https://huggingface.co/cstr/Haas-ja-v1.0-GGUF
- Mediciones y limitaciones del autor: https://huggingface.co/strangelab/Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed/blob/5443dc277a8e93e4f7297cba46ffd20ea561b652/README.md
- Dataset de conversacion citado: IngCrowd/japanese-themed-dialogue (referenciado en la model card; sin URL directa en la informacion disponible)
