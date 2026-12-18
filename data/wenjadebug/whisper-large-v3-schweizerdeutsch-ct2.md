# WenjaDebug/whisper-large-v3-schweizerdeutsch-ct2

## Resumen

Whisper large-v3 Schweizerdeutsch → Hochdeutsch (faster-whisper, int8) es la conversión al formato CTranslate2 del modelo `WenjaDebug/whisper-large-v3-schweizerdeutsch` (Lauf 6, diciembre de 2026), un ajuste fino de Whisper large-v3 de OpenAI para reconocimiento automático de habla en dialectos suizo-alemanes (`gsw`) con salida en alemán estándar (`de`). Lo desarrolla el usuario WenjaDebug y se publica bajo licencia MIT.

El modelo resuelve un problema concreto: la transcripción de habla suiza-alemana, que se aleja lo suficiente del alemán estándar como para degradar seriamente el rendimiento de Whisper sin ajuste. La conversión a CTranslate2 con pesos en int8 reduce el tamaño de 2,9 GB a 1,5 GB y permite ejecutarlo con faster-whisper en CPU, GPU NVIDIA y, de forma experimental, Apple MPS.

La relevancia práctica está en el binomio velocidad/precisión: según las mediciones del autor en un MacBook M4 (16 GB) sobre 50 grabaciones (405 s de audio), la variante faster-whisper con MPS y float16 alcanza un factor de tiempo real de 0,28 frente a 0,55 de transformers con MPS, con un WER de 0,236 y un BLEU de 63,3, prácticamente idénticos a los del modelo original en transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3 (transformer encoder-decoder con encoder de audio) convertido a CTranslate2 |
| Parametros totales | no disponible (el modelo base Whisper large-v3 tiene aproximadamente 1.550 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | int8 (pesos publicados en int8, 1,5 GB frente a 2,9 GB) |
| Idiomas soportados | gsw (suizo-alemán), de (alemán) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (model.bin y ficheros auxiliares); tamano del repo 1,6 GB |
| Libreria | ctranslate2 / faster-whisper |
| Pipeline | automatic-speech-recognition |
| Modelo base | WenjaDebug/whisper-large-v3-schweizerdeutsch (relacion: quantized) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper large-v3 de OpenAI: un transformer encoder-decoder con encoder de audio que procesa ventanas de 30 segundos y un decoder autorregresivo que genera tokens de texto. Sobre esa base, el autor realizó un ajuste fino específico para dialectos suizo-alemanes con salida en alemán estándar (traducción implícita dentro de la tarea de ASR). La versión publicada aquí no reentrena nada: es una conversión de los pesos del modelo ajustado al formato CTranslate2 con cuantización int8, optimizada para la librería faster-whisper.

Los datos de entrenamiento y los detalles del ajuste fino (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; la model card remite a la ficha del modelo principal. Sí se citan las fuentes de datos empleadas: SPC_R (FHNW i4ds, CC BY 4.0) y All Swiss German Dialects Test Set (FHNW i4ds, MIT), además del modelo base Whisper large-v3 (OpenAI, MIT). Como innovación técnica destacable, la conversión a CTranslate2 con int8 permite reducir el coste de inferencia a menos de la mitad del tiempo real en hardware Apple MPS sin pérdida apreciable de calidad (WER 0,236 frente a 0,234 del original).

## Capacidades

- Reconocimiento automático de habla (ASR) en dialectos suizo-alemanes con transcripción en alemán estándar.
- Traducción implícita de habla `gsw` a texto `de` dentro de la propia tarea de transcripción.
- Procesamiento de audio en ventanas de 30 segundos con decodificación por haz (beam search configurable, `beam_size=1` en el ejemplo de la model card).
- Control de contexto entre segmentos mediante `condition_on_previous_text`.
- Ejecución en CPU, GPU NVIDIA y Apple MPS (experimental) a través de faster-whisper.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido; es un modelo exclusivamente de ASR.

## Casos de uso

- Transcripción de entrevistas y grabaciones de campo en suizo-alemán: el modelo convierte audio dialectal en texto alemán estándar, lo que facilita su posterior análisis, indexación o traducción. Su ventana de 30 s por segmento y el control de contexto entre segmentos permiten procesar grabaciones largas por partes.
- Subtitulado y transcripción de medios audiovisuales suizos: con un factor de tiempo real de 0,28 en MPS, un vídeo de una hora se transcribe en aproximadamente 17 minutos en un MacBook M4, lo que lo hace viable para flujos de postproducción.
- Atención al cliente y call centers en Suiza germanófona: permite transcribir llamadas en dialecto para su registro, análisis de calidad o generación de resúmenes, usando la salida en alemán estándar como entrada de sistemas posteriores de NLP.
- Documentación clínica o administrativa dictada en dialecto: la salida en alemán estándar reduce el trabajo de normalización posterior antes de incorporar el texto a sistemas de gestión.
- Investigación lingüística y sociolingüística: el modelo sirve para construir corpus anotados de dialectos suizo-alemanes con transcripción estandarizada, partiendo de las fuentes SPC_R y el test set de dialectos citados por el autor.
- Integración en pipelines de accesibilidad: transcripción en tiempo casi real de audio en directo para subtitulado o lectura asistida, ejecutándose en CPU con int8 (factor 0,82) cuando no hay GPU disponible.
- Evaluación comparativa de ASR dialectal: al estar en formato CTranslate2, se puede desplegar junto a otras variantes de Whisper para medir WER y BLEU sobre el mismo conjunto de prueba.

## Benchmarks y rendimiento

Mediciones del autor con el Lauf 3 sobre un MacBook M4 (16 GB), 50 grabaciones del conjunto de prueba de dialectos (405 s de audio). El factor es tiempo de cómputo dividido por duración del audio (menor es más rápido).

| Variante | Factor | WER | BLEU |
|---|---|---|---|
| transformers, MPS, float16 | 0,55 | 0,234 | 63,2 |
| faster-whisper, MPS, float16 (estos pesos) | 0,28 | 0,236 | 63,3 |
| faster-whisper, CPU, int8 | 0,82 | 0,240 | 61,9 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB de pesos en int8; con overhead de runtime, del orden de 2-3 GB en GPU. En CPU, el consumo de memoria es similar al tamaño de los pesos más el buffer de audio.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos 4 GB de VRAM; el autor reporta ejecución en Apple MPS (experimental) y en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también en Apple Silicon (M1/M2/M3/M4) vía MPS.
- Opciones de despliegue: faster-whisper (librería principal, con backend CTranslate2), CTranslate2 directamente; no se indica compatibilidad con vLLM, Ollama o TGI, que no están orientados a Whisper.
- Latencia y throughput estimados: factor 0,28 en MPS float16 (aproximadamente 3,6 veces más rápido que tiempo real), 0,82 en CPU int8 (aproximadamente 1,2 veces más rápido que tiempo real), según las mediciones del autor en M4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WenjaDebug/whisper-large-v3-schweizerdeutsch-ct2 | no disponible (base Whisper large-v3, ~1.550 M) | ventanas de 30 s | gsw, de | MIT | Hugging Face, formato CTranslate2 |
| WenjaDebug/whisper-large-v3-schweizerdeutsch (original) | no disponible (base Whisper large-v3, ~1.550 M) | ventanas de 30 s | gsw, de | MIT | Hugging Face, formato transformers (2,9 GB) |
| Whisper large-v3 (OpenAI) | ~1.550 M | ventanas de 30 s | multilingüe (incluye de, no gsw específico) | MIT | Hugging Face y múltiples formatos |

El modelo original en transformers es la referencia directa: misma precisión (WER 0,234 frente a 0,236) pero aproximadamente el doble de lento en MPS y el doble de tamaño en disco. Whisper large-v3 sin ajuste no está entrenado específicamente para dialectos suizo-alemanes, por lo que su rendimiento en `gsw` sería inferior; no se dispone de cifras comparativas en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación propio de Whisper en segmentos con silencio, ruido o audio muy degradado; se recomienda revisar transcripciones críticas.
- El modelo está especializado en suizo-alemán y alemán; no se garantiza un rendimiento correcto en otros idiomas ni en variantes dialectales poco representadas en los datos de entrenamiento.
- Los datos de entrenamiento y la metodología del ajuste fino no están documentados en esta ficha; la model card remite al modelo principal, por lo que la reproducibilidad es limitada.
- La cuantización int8 introduce una pequeña degradación (WER 0,240 en CPU frente a 0,234 del original en float16); para máxima precisión conviene usar float16 en GPU/MPS.
- El soporte de Apple MPS se describe como experimental; pueden aparecer problemas de compatibilidad o rendimiento en versiones concretas de faster-whisper y del sistema operativo.
- Licencia MIT: permite uso comercial, pero se deben respetar las atribuciones de las fuentes de datos (SPC_R, CC BY 4.0; All Swiss German Dialects Test Set, MIT) y del modelo base Whisper large-v3 (MIT).
- El número de descargas (14) y de likes (0) indica un modelo muy reciente y poco validado por la comunidad; conviene evaluarlo con datos propios antes de llevarlo a producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WenjaDebug/whisper-large-v3-schweizerdeutsch-ct2
- Modelo base (transformers): https://huggingface.co/WenjaDebug/whisper-large-v3-schweizerdeutsch
- Demo (Space): https://huggingface.co/spaces/WenjaDebug/schweizerdeutsch-demo
- faster-whisper (repositorio): https://github.com/SYSTRAN/faster-whisper
