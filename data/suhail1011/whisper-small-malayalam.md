# Suhail1011/whisper-small-malayalam

## Resumen

whisper-small-malayalam es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla openai/whisper-small, especializado en malayalam (ml), una lengua dravidica hablada principalmente en el estado de Kerala (India) por unos 35 millones de personas. Lo desarrolla Suhail1011 y se distribuye bajo licencia Apache 2.0. El modelo parte de los pesos originales de Whisper small (241,7 millones de parametros) y anade un adaptador LoRA entrenado sobre el corpus IMaSC, que posteriormente se fusiona con los pesos base para que el checkpoint se cargue como cualquier modelo Whisper estandar.

El problema que resuelve es concreto: Whisper small en modo zero-shot practicamente no transcribe malayalam (WER del 214 % en IMaSC y del 339 % en FLEURS con normalizacion adaptada al malayalam). Tras el ajuste, el WER baja al 22,63 % en IMaSC con hablantes no vistos en entrenamiento y al 50,21 % en FLEURS. Es relevante porque demuestra que un adaptador LoRA de bajo coste (2000 pasos, encoder congelado) basta para habilitar un idioma de bajos recursos en un modelo pequeno, y porque documenta de forma explicita el problema de normalizacion de texto que infla o desinfla artificialmente las metricas en escrituras indias.

La ficha se basa exclusivamente en la model card y en los metadatos publicados. No hay informacion sobre datos de entrenamiento mas alla del corpus citado, ni sobre procesos de RLHF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small), adaptador LoRA fusionado |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper small trabaja con ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible en la model card (al ser compatible con transformers, admite las habituales: fp16, int8, GGUF) |
| Idiomas soportados | malayalam (ml) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | openai/whisper-small |
| Tamano del repositorio | 0,5 GB |
| Libreria | transformers |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper small: un transformer encoder-decoder con 12 capas en cada bloque, 768 dimensiones ocultas y 12 cabezas de atencion, que procesa espectrogramas Mel de 80 canales en ventanas de 30 segundos. Sobre esta base se entreno un adaptador LoRA con rango 32 y alpha 64, manteniendo congelado el encoder de audio. El entrenamiento duro 2000 pasos con batch de 8 y tasa de aprendizaje 0,001. Posteriormente el adaptador se fusiono con los pesos base, de modo que el checkpoint resultante se carga con la clase estandar de Whisper en transformers sin necesidad de cargar el adaptador por separado.

Los datos de entrenamiento provienen del corpus IMaSC (CC-BY-SA-4.0), en el commit c3443fae8da8cc473b1f1b6ced73ae07b7d14529, con particiones disjuntas por hablante: los hablantes de test nunca aparecen en entrenamiento. No se documenta el numero exacto de horas ni de tokens de audio empleados, ni procesos de RLHF o DPO (no aplicables a un modelo ASR). El pipeline de entrenamiento continuo esta publicado en el repositorio del autor y el manifest.json del repositorio registra las entradas exactas de la ejecucion `whisper-small-ml-20261207-163138-1f643b41f29b`.

Una innovacion metodologica destacable es el tratamiento de la normalizacion de texto: Whisper aplica por defecto un BasicTextNormalizer que sustituye cada marca combinante por un espacio, y en malayalam los signos vocalicos, el virama y el anusvara son marcas combinantes, lo que fragmenta las palabras y produce WER artificialmente bajos. El autor define una normalizacion adaptada al malayalam (NFC, unificacion de chillus, eliminacion de ZWJ/ZWNJ y puntuacion) y publica las tres metricas para permitir comparaciones honestas.

## Capacidades

- Transcripcion de voz a texto en malayalam, con salida en escritura malayalam.
- Reconocimiento de habla leida (corpus IMaSC) con WER del 22,63 % sobre hablantes no vistos.
- Generalizacion a habla leida fuera de dominio (FLEURS) con WER del 50,21 %.
- Carga directa como pipeline de automatic-speech-recognition en transformers.
- Compatibilidad con endpoints de Hugging Face (tag endpoints_compatible).
- Soporte de los parametros estandar de generacion de Whisper (language, task).
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio mas alla de la transcripcion.
- No es un modelo multilingue: esta especializado unicamente en malayalam.

## Casos de uso

- Transcripcion de noticias y boletines radiofonicos en malayalam: el modelo rinde bien en habla leida, que es precisamente el dominio de IMaSC y el de muchos informativos; se puede procesar audio por ventanas de 30 segundos y concatenar resultados.
- Subtitulado automatico de videos divulgativos o institucionales en malayalam: con un WER del 22,63 % sobre hablantes no vistos, es util como primera pasada que un revisor humano corrige, reduciendo el coste frente a la transcripcion manual.
- Archivado y busqueda de material audiovisual: transcribir entrevistas o discursos para indexar el contenido y permitir busqueda por texto en una organizacion con fondos en malayalam.
- Investigacion linguistica y creacion de corpus: generar transcripciones preliminares de grabaciones de campo que luego se validan, aprovechando que el modelo es pequeno (0,5 GB) y se puede ejecutar en hardware modesto.
- Prototipado de asistentes de voz en malayalam: usar el modelo como modulo ASR dentro de un pipeline mayor (ASR + traduccion + TTS) en entornos de desarrollo, dado su bajo coste de inferencia.
- Educacion y accesibilidad: transcribir clases o materiales educativos en malayalam para estudiantes con dificultades auditivas, aceptando la revision posterior de terminos tecnicos y nombres propios.
- Evaluacion comparativa de ASR para lenguas de bajos recursos: sirve como referencia reproducible (codigo, manifest y particiones publicadas) para medir el impacto de tecnicas LoRA en idiomas con pocos datos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). WER y CER en porcentaje, con intervalos de confianza bootstrap del 95 % sobre enunciados. La columna "ml-norm" usa la normalizacion adaptada al malayalam, que es la metrica recomendada por el autor.

| Conjunto de test | Modelo | WER (ml-norm) | CER (ml-norm) | WER (raw) | WER (Whisper basic norm) |
|---|---|---|---|---|---|
| IMaSC, hablantes no vistos (n=3242) | openai/whisper-small zero-shot | 214,13 [200,56-227,65] | 152,08 [146,81-157,42] | 340,85 [306,56-373,25] | 152,76 [147,11-158,40] |
| IMaSC, hablantes no vistos (n=3242) | whisper-small-malayalam | 22,63 [21,91-23,36] | 3,44 [3,30-3,58] | 23,48 [22,75-24,20] | 6,24 [6,01-6,49] |
| FLEURS ml_in test (n=958) | openai/whisper-small zero-shot | 338,85 [310,75-369,38] | 165,43 [154,65-178,44] | 355,60 [324,48-390,50] | 150,87 [144,43-157,64] |
| FLEURS ml_in test (n=958) | whisper-small-malayalam | 50,21 [48,79-51,60] | 16,60 [15,49-17,76] | 52,14 [50,75-53,53] | 22,52 [21,39-23,73] |

El autor indica que el modelo se publico porque supero a openai/whisper-small en WER de test con intervalos de confianza del 95 % no solapados (puerta de promocion del pipeline). No se han publicado resultados de benchmarks adicionales (por ejemplo, comparaciones con otros modelos malayalam) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 0,5 GB de pesos mas memoria de activaciones y buffers de audio; en la practica, menos de 2 GB para lotes pequenos. En int8, por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es mas que suficiente. Para lotes grandes o servicio concurrente, A10, L4 o A100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660, RTX 20xx/30xx/40xx) e incluso en CPU para uso no interactivo.
- Opciones de despliegue: pipeline de transformers (como en la model card), vLLM no aplica a ASR de este tipo, TGI no soporta Whisper, y llama.cpp/Ollama requieren conversion a GGUF (no se proporciona en el repositorio). La via directa es transformers con `pipeline("automatic-speech-recognition")` o un servidor de inferencia propio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con 241 millones de parametros y ventanas de 30 segundos, se espera inferencia en tiempo real o mas rapida en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER malayalam (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-malayalam (este modelo) | 241,7 M | ventanas de 30 s | 22,63 % en IMaSC (ml-norm); 50,21 % en FLEURS | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| openai/whisper-small (zero-shot) | 241,7 M | ventanas de 30 s | 214,13 % en IMaSC; 338,85 % en FLEURS | Apache 2.0 | Hugging Face |
| thennal/whisper-medium-ml | no disponible en la informacion | ventanas de 30 s | no disponible en la informacion | no disponible en la informacion | Hugging Face (citado por el autor) |
| smcproject/Malwhisper-v1-medium | no disponible en la informacion | ventanas de 30 s | no disponible en la informacion | no disponible en la informacion | Hugging Face (citado por el autor) |

La comparacion cuantitativa con los dos modelos malayalam citados no es posible con los datos disponibles: la model card los menciona como trabajo previo pero no ofrece sus metricas. Cualquier comparacion de rendimiento entre ellos requeriria una evaluacion propia sobre el mismo conjunto de test y la misma normalizacion.

## Limitaciones y advertencias

- Dominio limitado: IMaSC es habla leida de un numero reducido de hablantes; se espera un error notablemente mayor en habla conversacional, con ruido de fondo o con code-mixing (Manglish).
- Fuentes de error frecuentes: numeros, prestamos del ingles y nombres propios, segun el propio autor.
- El WER del 50,21 % en FLEURS indica que en habla leida fuera de dominio el modelo sigue siendo poco fiable para uso sin supervision.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar texto plausible que no corresponde al audio, especialmente en silencios, musica o habla muy degradada; conviene aplicar umbrales de confianza y deteccion de no-habla.
- Normalizacion critica: comparar resultados con la normalizacion basica de Whisper produce cifras enganosas en malayalam; usar siempre la normalizacion adaptada al idioma.
- Un solo idioma: no transcribe otras lenguas ni mezclas; forzar el parametro de idioma a otro valor no esta soportado por el entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero los datos IMaSC son CC-BY-SA-4.0 y conviene revisar las obligaciones de atribucion si se redistribuye el modelo o derivados.
- Metadatos: 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados declarados.
- No se documenta el volumen exacto de datos de entrenamiento, lo que dificulta estimar el sobreajuste a los hablantes de IMaSC.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suhail1011/whisper-small-malayalam
- Repositorio de codigo, evaluacion y notebook: https://github.com/suhail1011/whisper-malayalam
- Pipeline de entrenamiento continuo: https://github.com/suhail1011/asr-continuous-training
- Modelo base: https://huggingface.co/openai/whisper-small
- Corpus IMaSC: https://huggingface.co/datasets/thennal/IMaSC
- Corpus FLEURS: https://huggingface.co/datasets/google/fleurs
- Trabajo previo citado: https://huggingface.co/thennal/whisper-medium-ml
- Trabajo previo citado: https://huggingface.co/smcproject/Malwhisper-v1-medium
