# nizarcan/parakeet-unified-tr-en-0.6b

## Resumen

Parakeet Unified TR-EN 0.6B es un modelo de reconocimiento automático del habla (ASR) especializado en turco, con inglés como idioma secundario, desarrollado por el usuario nizarcan como ajuste fino del modelo nvidia/parakeet-unified-en-0.6b de NVIDIA. Resuelve el problema de la transcripción en turco con un modelo compacto que funciona tanto de forma offline sobre ficheros como en decodificación en tiempo real (streaming), y que genera puntuación y mayúsculas sin necesidad de etiquetar el idioma en la entrada.

Con aproximadamente 618 millones de parámetros, arquitectura RNNT de NeMo y entrada de audio mono a 16 kHz, el modelo es relevante porque se distribuye en dos formatos: un fichero .nemo en precisión completa para NeMo y un cuantizado GGUF Q8_0 de 731 MB para inferencia on-device con transcribe.cpp. Ha sido entrenado con 644 horas de audio en turco y 50 horas en inglés procedentes de YODAS, Common Voice 22 y FLEURS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (Transducer) de NeMo, modelo único unificado |
| Parametros totales | 618.309.121 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en el modelo; en streaming se entrenó con 5,6 s de contexto izquierdo y segmento y contexto derecho de 1,04 s o 0,56 s |
| Tipos de cuantizacion | GGUF Q8_0 (731 MB); .nemo en precisión completa |
| Idiomas soportados | Turco (principal), inglés (secundario) |
| Licencia | nvidia-open-model-license (NVIDIA Open Model License) |
| Formato de pesos | .nemo (NeMo, precisión completa) y .gguf (Q8_0) |
| Entrada | Audio mono a 16 kHz |
| Salida | Texto con puntuación y mayúsculas, sin etiqueta de idioma |
| Librería | nemo (NeMo); GGUF compatible con transcribe.cpp |
| Tamaño del repositorio | 3,2 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de nvidia/parakeet-unified-en-0.6b, un modelo ASR unificado de arquitectura RNN-T (Transducer) implementado en NeMo. El ajuste introduce un tokenizador nuevo de 1.024 piezas y se entrenó durante 40.000 pasos en una única RTX 3090, con la mitad de los pasos en contexto completo y la mitad en contexto de streaming (live). La decodificación en streaming utiliza 5,6 s de contexto izquierdo y un contexto derecho de 1,04 s o 0,56 s según la configuración.

Los datos de entrenamiento suman 644 horas de turco y 50 horas de inglés: YODAS Turkish (593 h, CC BY 3.0), Common Voice 22 Turkish (43 h, CC0), Common Voice English (43 h, CC0), FLEURS Turkish (8 h, CC BY 4.0) y FLEURS English (7 h, CC BY 4.0). Como las leyendas de YODAS carecen mayoritariamente de puntuación, ese audio se transcribió con Whisper large-v3-turbo y solo se conservaron las frases cuyas palabras coincidían con las leyendas existentes; además se eliminaron los clips cuyo texto aparecía en los conjuntos de desarrollo o test. No se menciona en la información disponible el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en turco (idioma principal) e inglés (secundario) de forma bilingüe sin etiqueta de idioma.
- Transcripción offline de ficheros de audio y transcripción en streaming (live) con baja latencia por segmento.
- Generación de texto con puntuación y mayúsculas.
- Funcionamiento offline y on-device mediante el fichero GGUF Q8_0 de 731 MB.
- Compatibilidad con NeMo (API de ASRModel) y con transcribe.cpp para inferencia local.
- No se documentan capacidades de tool calling, agentes, visión, audio como salida ni modo de razonamiento: no disponible.

## Casos de uso

- Dictado en tiempo real en turco: el modelo se entrenó específicamente con contexto de streaming (5,6 s de contexto izquierdo y segmento de 1,04 s o 0,56 s) y produce puntuación y mayúsculas, lo que lo hace apto para aplicaciones de dictado en escritorio o móvil sin conexión mediante el GGUF Q8_0.
- Transcripción offline de reuniones en turco: con el fichero .nemo en NeMo se pueden procesar ficheros completos de audio mono a 16 kHz y obtener texto puntuado; el WER combinado en turco es del 9,0 % sobre 1.743 clips.
- Subtitulado y archivado de contenido en turco: el entrenamiento con 593 h de YODAS Turkish (subtítulos) lo orienta a contenido audiovisual; se usaría para transcribir clips y generar texto base para subtítulos.
- Aplicaciones de voz en dispositivo: el GGUF Q8_0 de 731 MB permite ejecutar la transcripción en hardware sin GPU dedicada mediante transcribe.cpp, integrándolo en asistentes locales o aplicaciones de notas.
- Atención al cliente con salida de texto: al soportar streaming, puede alimentar un pipeline de voz a texto que envíe la transcripción a un sistema de respuesta, aunque el modelo por sí solo no realiza comprensión ni diálogo.
- Transcripción bilingüe turco-inglés: en contextos donde se mezclan intervenciones en ambos idiomas, el modelo procesa turco e inglés sin etiqueta de idioma; para términos técnicos ingleses dentro de frases turcas la documentación advierte que puede haber dificultades.
- Evaluación comparativa de ASR en turco: sus resultados publicados (WER) permiten usarlo como referencia frente a Whisper large-v3-turbo en conjuntos como Common Voice 22 y FLEURS.

## Benchmarks y rendimiento

Word error rate en turco (menor es mejor; se ignoran mayúsculas y puntuación; latencia live = segmento más contexto derecho).

| Conjunto de test | Clips | Offline | Live, 2,1 s | Live, 1,1 s | Whisper large-v3-turbo, offline |
|---|---|---|---|---|---|
| Common Voice 22 (subconjunto) | 1.000 | 10,5 % | 10,9 % | 11,7 % | 12,5 % |
| FLEURS | 743 | 8,3 % | 8,9 % | 9,4 % | 5,6 % |
| Combinado | 1.743 | 9,0 % | 9,5 % | 10,1 % | 7,7 % |

El resultado combinado cuenta errores sobre 18.539 palabras de referencia; FLEURS aporta el 70 % de esas palabras. El streaming con 2,1 s añadió 89 errores de palabra respecto a la decodificación offline.

Inglés, clips de desarrollo.

| Conjunto | Clips | Offline | Live, 2,1 s | Live, 1,1 s |
|---|---|---|---|---|
| Common Voice | 150 | 12,5 % | 14,5 % | 17,1 % |
| FLEURS | 150 | 9,9 % | 10,9 % | 14,1 % |

Notas de los resultados publicados: Whisper se ejecutó con beam size 5 y el idioma fijado a turco; el modelo se entrenó con los splits de train de Common Voice y FLEURS, por lo que ambos tests están próximos a sus datos de entrenamiento; las cifras escritas de forma distinta (por ejemplo "17" frente a "on yedi") cuentan como errores; las puntuaciones corresponden al fichero .nemo y el GGUF comprimido puede puntuar ligeramente peor.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,2 GB en total; el fichero GGUF Q8_0 mide 731 MB y el .nemo está en precisión completa (aproximadamente 0,6B de parámetros, unas 2,4 GB en FP16). No se publica una cifra exacta de VRAM para inferencia.
- GPU recomendadas: el modelo se entrenó en una única RTX 3090; no se especifican GPUs recomendadas para inferencia en la información disponible.
- GPU de consumo: el GGUF Q8_0 de 731 MB está diseñado para uso on-device con transcribe.cpp, por lo que cabe en hardware moderado, aunque no se detalla qué GPUs de consumo concretas soporta.
- Opciones de despliegue: NVIDIA NeMo (API ASRModel) para .nemo; transcribe.cpp para .gguf; no se mencionan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: se reporta longitud de segmento de referencia (1,04 s o 0,56 s con 5,6 s de contexto izquierdo) y el impacto en WER, pero no se publican cifras de latencia en milisegundos ni de factor de tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER turco combinado | Streaming | Licencia | Formato |
|---|---|---|---|---|---|---|
| Parakeet Unified TR-EN 0.6B | 618 M | tr, en | 9,0 % offline | Sí | nvidia-open-model-license | .nemo, GGUF |
| Whisper large-v3-turbo | No disponible en la información | Multilingüe | 7,7 % offline (con beam 5 y idioma turco) | No disponible | No disponible en la información | No disponible en la información |
| Parakeet Unified EN 0.6B (modelo base) | No disponible en la información | en (base: inglés) | No disponible | Sí (sección de streaming del modelo base) | No disponible en la información | .nemo |

Según los datos publicados, Whisper large-v3-turbo obtiene mejor WER offline en el combinado turco (7,7 % frente a 9,0 %) y en FLEURS (5,6 % frente a 8,3 %), mientras que Parakeet TR-EN lo supera en Common Voice 22 (10,5 % frente a 12,5 %). La ventaja de Parakeet Transfer es su tamaño (618 M frente a un large de Whisper) y su soporte de streaming y formato GGUF para ejecución local.

## Limitaciones y advertencias

- El inglés es secundario: la documentación indica que, para uso exclusivamente en inglés, el modelo base es la opción mejor.
- Los términos técnicos en inglés dentro de frases en turco, los nombres y las palabras raras pueden ser difíciles; los resultados en inglés miden habla solo en inglés y el cambio de idioma dentro de una misma frase no se ha evaluado.
- La mayoría de las etiquetas de entrenamiento provienen de Whisper, por lo que sus hábitos de formato y parte de sus errores se trasladan al modelo.
- El acuerdo entre Whisper y las leyendas favorece al habla clara; el habla ruidosa, con solapamiento o con acento marcado está menos cubierto y no se ha probado.
- Riesgo de alucinación y sesgos: no se detallan en la información disponible más allá de los errores heredados de Whisper.
- Los tests de turco proceden de splits de los mismos conjuntos usados en entrenamiento (Common Voice y FLEURS), por lo que las cifras pueden ser optimistas.
- Las diferencias de formato numérico (dígitos frente a palabras) cuentan como errores en la evaluación.
- Las puntuaciones se refieren al .nemo; el GGUF Q8_0 puede rendir ligeramente peor.
- Licencia NVIDIA Open Model License: deben revisarse las condiciones de uso comercial en el fichero LICENSE y NOTICE antes de desplegar en producción.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de adopción prolífica ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/nizarcan/parakeet-unified-tr-en-0.6b
- Modelo base: https://huggingface.co/nvidia/parakeet-unified-en-0.6b
- Sección de streaming del modelo base: https://huggingface.co/nvidia/parakeet-unified-en-0.6b#streaming-inference
- Benchmarks, 18 ejecuciones de entrenamiento y transcripciones de ejemplo: https://parakeet-tr.nizarcan.dev/
- transcribe.cpp: https://github.com/anomalyco/transcribe.cpp
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Dataset YODAS: espnet/yodas_owsmv4
- Dataset FLEURS: google/fleurs
- Dataset Common Voice 22: fsicoli/common_voice_22_0
