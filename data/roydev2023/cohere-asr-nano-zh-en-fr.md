# roydev2023/cohere-asr-nano-zh-en-fr

## Resumen

`cohere-asr-nano-zh-en-fr` es un ajuste fino comunitario del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano (456 millones de parámetros), publicado por el usuario roydev2023. Su objetivo es mejorar la transcripción de mandarín, inglés y francés, con especial enfasis en el cambio de codigo (code-switching) entre chino y frances, y entre chino e ingles. El modelo parte de la arquitectura Cohere ASR v2 y mantiene la salida de marcas de tiempo a nivel de palabra.

La relevancia de este ajuste radica en que corrige una de las debilidades del modelo base en audios cortos con mezcla de idiomas, reduciendo el error de mezcla (MER) en empalmes sinteticos chino-frances del 21,81 % al 7,26 %, y el porcentaje de clips en los que se pierde uno de los dos idiomas del 87,5 % al 35,0 %, con un consumo de memoria y una velocidad de inferencia practicamente identicos al modelo original. El coste es un ligero empeoramiento en algunos conjuntos de mandarín cuando la deteccion de idioma es automatica, por lo que se recomienda fijar el idioma en clips cortos de chino.

El modelo se distribuye bajo licencia Apache-2.0 y en formato safetensors compatible con transformers y con la libreria MLX para Apple Silicon. Todas las fuentes de entrenamiento empleadas (THCHS-30, Emilia, Common Voice 22.0) tienen licencias permisivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere ASR v2 (codificador Transformer con cabeza CTC auxiliar y decodificador de 4 capas; 456 M de parametros) |
| Parametros totales | 456.018.823 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ajuste evalua audios de hasta 11 minutos, pero la ventana oficial no se especifica) |
| Tipos de cuantizacion | q8 en MLX (evaluado); BF16 y FP32 en transformers/Safetensors; otras cuantizaciones no documentadas |
| Idiomas soportados | zh (mandarin), en, fr (ajustado especificamente para zh-en y zh-fr code-switching) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers >= 5.27.0) y compatible con ninehills/cohere-asr-mlx |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Cohere ASR v2 del modelo base: un codificador Transformer con 24 capas (capas 19 a 23 actualizadas durante el ajuste), una cabeza CTC auxiliar a 80 ms en la capa 8, una cabeza de deteccion de frontera de palabra a 10 ms en la capa 18 y un decodificador de 4 capas con embeddings ligados. Durante el entrenamiento se congelaron `encoder.pre_encode`, las capas 0 a 18 del codificador, las cabezas `aux_ctc.*` y las estadisticas de BatchNorm, de modo que solo se adaptaron las capas 19 a 23 y el decodificador.

El ajuste se realizo mediante una fusion lineal 50/50 en FP32 de dos ejecuciones paralelas de 150 pasos sobre el mismo flujo de datos: una rama de entropia cruzada (CE) y otra rama con destilacion KL en linea desde CohereLabs/cohere-transcribe-2.0 (2B, T=2.0, peso 0.25), con la KL enmascarada en silencios, clips de repeticion y discrepancias con las etiquetas humanas. Se usaron micro-batch de 4 con acumulacion de gradientes de 16, tasa de aprendizaje de 5e-6 en el decodificador y 1e-6 en el codificador, y una sola GPU A100-SXM4-40GB en Colab durante 72 minutos. El conjunto de entrenamiento consta de 13.750 clips (33,07 horas) con proporciones controladas por token: mandarin 41,4 %, ingles 13,3 %, zh-fr 12,9 %, frances 12,4 %, repeticion del modelo base 10,8 %, zh-en 4,9 %, controles de empalme 2,1 % y habla debil 2,1 %. El checkpointer carga en `transformers>=5.27.0`: 939 de 939 claves safetensors coinciden en forma y tipo con el modelo base, de las cuales 774 son identicas byte a byte y 165 cambiaron.

## Capacidades

- Reconocimiento automatico del habla (ASR) en mandarin, ingles y frances, con enfasis en el cambio de codigo zh-fr y zh-en.
- Deteccion automatica del idioma (language=None) y opcion de fijar el idioma de forma explicita.
- Salida de marcas de tiempo a nivel de palabra mediante cabezas de alineacion forzada a 10 ms y 80 ms (sin cambios respecto al modelo base, con error de alineacion de 0,0 ms).
- Transcripcion en modo `verbatim` (fiel a lo dicho, con control de silencios y habla debil).
- Compatibilidad con el formato MLX para inferencia en Apple Silicon.
- Inferencia via la pipeline `automatic-speech-recognition` de transformers.
- No incluye capacidades de vision, audio generativo, traducion ni tool calling: es exclusivamente un modelo ASR.

## Casos de uso

- Atencion al cliente multilingue en Suiza, Belgica o Canada: transcribir llamadas donde el hablante alterna entre frances, chino y ocasionalmente ingles, gracias a la mejora en empalmes zh-fr (MER 7,26 % frente a 21,81 % del base).
- Subtitulado y accesibilidad de reuniones: generar subtitulos con marcas de tiempo a nivel de palabra para contenido audiovisual en chino, frances o ingles sin degradar la latencia respecto al modelo base.
- Transcripcion de podcasts o grabaciones largas: el ajuste mantiene un WER en frances del 1,75 % en una grabacion zh-fr de 11 minutos (frente a 10,65 % del base), adecuado para contenidos de larga duracion.
- Sistemas de voz para dispositivos con recursos limitados: con aproximadamente 700 MB de RSS en MLX q8 y un RTFx de 290x, es viable en portatiles y equipos Apple Silicon para transcripcion en tiempo real o en lote.
- Analisis de contenido de medios o investigacion sociolinguistica: procesar corpus donde los hablantes mezclan chino y frances para estudios de code-switching, con marcas de tiempo que permiten segmentar por intervencion.
- Pipelines de transcripcion en CI/CD o batch: al cargar en transformers 5.27.1 y mantener la interfaz del modelo base, se puede reemplazar directamente en pipelines existentes de la misma familia sin cambiar el codigo de integracion.
- Documentacion de soporte tecnico bilingue: transcribir grabaciones de soporte en ingles o frances con chino intercalado para alimentar sistemas de busqueda o resumenes posteriores.

## Benchmarks y rendimiento

Los resultados publicados emplean transformers 5.27.1 en BF16, con remuestreo bootstrap emparejado de 10.000 muestras (IC del 95 %) y `language=None` con `transcript_mode="verbatim"`. CER para chino, WER para el resto y MER para texto mixto; valores negativos en la diferencia indican mejora.

| Benchmark | Stock Nano | v1 | Cohere 2.0 2B | v1 - Stock (IC 95 %) | Resultado |
|---|---|---|---|---|---|
| AISHELL-1 test (zh CER) | 6,93 % | 6,66 % | 4,24 % | -0,27 pp [-0,46, -0,12] | Mejor |
| FLEURS zh (CER) | 8,84 % | 9,48 % | 6,87 % | +0,64 pp [0,41, 0,88] | Peor |
| FLEURS fr (WER) | 4,99 % | 5,24 % | 3,34 % | +0,25 pp [0,08, 0,44] | Peor |
| FLEURS en (WER) | 4,70 % | 4,80 % | 3,70 % | +0,10 pp [-0,01, 0,23] | Sin cambio significativo |
| Empalmes sinteticos zh-fr (MER) | 21,81 % | 7,26 % | 10,90 % | No disponible | Mejor |
| Clips zh-fr < 4 s (MER) | 52,38 % | 34,03 % | No disponible | No disponible | Mejor |
| Clips zh-fr donde se pierde un idioma | 87,5 % | 35,0 % | 93,8 % | No disponible | Mejor |
| Grabacion zh-fr de 11 min (WER fr) | 10,65 % | 1,75 % | 1,92 % | No disponible | Mejor |
| ASCEND zh con deteccion automatica (CER) | 32,41 % | 36,59 % | No disponible | +4,18 pp [2,42, 6,22] | Peor (clips < 4 s) |

La eficiencia medida en MLX q8 es de 699 MB de RSS en estado estable y 702 MB de pico para v1, frente a 695/698 MB del base; RTFx de 290x/274x frente a 258x/271x. El error de alineacion forzada a nivel de palabra es de 0,0 ms respecto al base en ambas cabezas (10 ms y 80 ms). No hay datos de throughput en GPU discreta ni latencia absoluta publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB en FP32 (tamano del repositorio) y alrededor de 0,9 GB en BF16; en MLX q8 el pico medido de RSS es de 702 MB.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer con 2 GB o mas de VRAM; durante el ajuste se uso una A100-SXM4-40GB con un pico de 8,59 GB para la rama KL, pero la inferencia no lo requiere.
- Cabe en GPU consumer y tambien en Apple Silicon via MLX (`ninehills/cohere-asr-mlx`).
- Opciones de despliegue: transformers (`pipeline("automatic-speech-recognition")`) con transformers >= 5.27.0, y MLX para Apple Silicon; en la informacion disponible no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 290x en ejecuciones individuales en caliente con MLX q8 (274x en otro regimen), frente a 258x/271x del base; no se publican latencias absolutas ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cohere-asr-nano-zh-en-fr (v1) | 456 M | No disponible | MER zh-fr 7,26 %; FLEURS fr 5,24 %; AISHELL-1 6,66 % | Apache-2.0 | Hugging Face (safetensors + MLX) |
| CohereLabs/cohere-transcribe-2.0-nano | 456 M | No disponible | MER zh-fr 21,81 %; FLEURS fr 4,99 %; AISHELL-1 6,93 % | No disponible | Hugging Face (safetensors) |
| CohereLabs/cohere-transcribe-2.0 | 2 B | No disponible | MER zh-fr 10,90 %; FLEURS fr 3,34 %; AISHELL-1 4,24 % | No disponible | Hugging Face (safetensors) |

El modelo base de 456 M ofrece ligeramente mejores resultados en FLEURS zh y fr sin mezcla de idiomas, mientras que el ajuste comunitario gana de forma clara en code-switching zh-fr, especialmente en clips cortos y grabaciones largas. El modelo de 2 B ofrece en general mejor CER/WER en benchmarks monolingues, pero con casi cinco veces mas parametros y un empeoramiento notable en clips cortos zh-fr (el 93,8 % pierde uno de los idiomas).

## Limitaciones y advertencias

- Los clips cortos (<4 s) de mandarin con deteccion automatica de idioma empeoran significativamente: CER 36,59 % frente a 32,41 % del base (+4,18 pp). Para clips de mandarin de menos de aproximadamente 4 s, se debe pasar `language="zh"`.
- FLEURS zh (+0,64 pp) y FLEURS fr (+0,25 pp) son ligeramente peores que el modelo base, con diferencias estadisticamente significativas.
- El ajuste no entreno ni evaluo code-switching frances-ingles; no hay garantias en ese caso.
- Los otros 11 idiomas del modelo base no fueron ajustados ni se ofrecen garantias sobre su rendimiento; solo se verifico que no hay regresion en una linea de control.
- Riesgo de alucinacion y sesgos del modelo base no cuantificados en la informacion disponible; no se publican analisis de sesgo.
- La licencia Apache-2.0 permite uso comercial, pero todas las fuentes de entrenamiento deben mantener compatibilidad (Apache-2.0, CC-BY-4.0 o CC0-1.0 segun el autor).
- El modelo es solo ASR: no transcribe ni traduce entre idiomas, no genera texto y no soporta tool calling.
- Requiere transformers >= 5.27.0; versiones anteriores no cargaran el checkpoint correctamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; es un ajuste comunitario no verificado por un tercero independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roydev2023/cohere-asr-nano-zh-en-fr
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo profesor (2B): https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Implementacion MLX: https://huggingface.co/ninehills/cohere-asr-mlx
- Datasets: https://huggingface.co/datasets/urarik/thchs30, https://huggingface.co/datasets/amphion/Emilia-Dataset, https://huggingface.co/datasets/fsicoli/common_voice_22_0
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
