# sheptai/whisper-small-belarusian-v2

## Resumen

Whisper-small-belarusian-v2 es un ajuste fino del modelo de reconocimiento automatico del habla openai/whisper-small, especializado en la transcripcion de bielorruso (codigo ISO `be`). Lo desarrolla el usuario sheptai y se publica bajo licencia MIT, con lo que puede usarse comercialmente sin restricciones adicionales sobre los pesos. El modelo parte de la arquitectura Whisper original (transformer encoder-decoder con 281.567.232 parametros) y se distribuye en formato safetensors listo para cargarse con la libreria transformers.

El problema que resuelve es concreto: el bielorruso es un idioma de bajos recursos en el que el whisper-small original obtiene tasas de error muy altas (CER del 21,69 % y WER del 75,41 % sobre el subconjunto de evaluacion de FLEURS). Este ajuste fino reduce esas cifras a un CER del 2,96 % y un WER del 10,54 %, acercandose al rendimiento de un whisper-large-v3 ajustado especificamente y superando al large-v3 sin ajustar. Es relevante porque demuestra que un modelo de 281 millones de parametros, desplegable en hardware modesto, puede alcanzar precision casi de estado del arte en un idioma minoritario.

La version v2 incorpora una modificacion estructural: la separacion de las capas `embed_tokens` y `proj_out`, que segun el autor mejora notablemente las metricas a costa de aumentar el numero de pesos. El repositorio ocupa 1,1 GB y acumula 31 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 281.567.232 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors admite conversion a fp16, int8 e int4 mediante herramientas externas |
| Idiomas soportados | bielorruso (`be`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura Whisper-small: un encoder que procesa espectrogramas mel de audio en ventanas de 30 segundos y un decoder autorregresivo que genera tokens de transcripcion, con atencion cruzada entre ambos. Sobre esa base se aplico un ajuste fino mediante LoRA, cuyo adaptador fue fusionado posteriormente en los pesos base, de modo que el repositorio se carga como un checkpoint Whisper convencional sin necesidad de cargar adaptadores por separado. La innovacion destacada por el autor es la separacion de las capas `embed_tokens` y `proj_out`, que incrementa el numero de pesos pero mejora de forma significativa las metricas de reconocimiento.

Los datos de entrenamiento son Mozilla Common Voice Corpus 27.0 en bielorruso (licencia CC0) y Google FLEURS en la variante `be_by` (licencia CC BY 4.0). No se especifica en la informacion disponible el numero de horas de audio, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; en un modelo ASR de este tipo el entrenamiento supervisado sobre pares audio-transcripcion es el enfoque habitual, pero no se confirma de forma explicita.

## Capacidades

- Transcripcion de voz a texto en bielorruso con alta precision (CER del 2,96 % en FLEURS).
- Procesamiento de audio en ventanas de 30 segundos, con soporte de audio de mayor duracion mediante chunking en la pipeline de transformers.
- Generacion de transcripciones con marcas de puntuacion y mayusculas propias del formato de salida de Whisper.
- Tarea de transcripcion (`task: transcribe`); no se documenta soporte de traduccion a otros idiomas en esta variante.
- Integracion nativa con la pipeline `automatic-speech-recognition` de transformers.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Subtitulado automatico de contenido audiovisual en bielorruso: el modelo transcribe audio de video y genera subtitulos con una tasa de error de palabras del 10,54 %, adecuada para subtitulado asistido con revision humana.
- Transcripcion de entrevistas y grabaciones de investigacion en bielorruso: su bajo CER (2,96 %) lo hace util para corpus linguisticos y estudios de campo donde la fidelidad de caracteres es critica.
- Atencion al cliente en bielorruso: integrado en un pipeline de ASR mas un LLM, permite transcribir llamadas o mensajes de voz de usuarios y alimentar sistemas de respuesta automatizada.
- Digitalizacion de archivos orales y patrimonio cultural: grabaciones historicas en bielorruso pueden transcribirse en lotes con hardware de gama media gracias al reducido tamano del modelo.
- Accesibilidad: generacion de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos donde se habla bielorruso, desplegable en GPU de consumo.
- Investigacion en ASR de bajos recursos: sirve como punto de partida o linea base para experimentos de ajuste fino en otras lenguas minoritarias, al ser un checkpoint ligero y de licencia permisiva.
- Integracion en aplicaciones moviles o edge: con cuantizacion a int8 el modelo cabe en dispositivos con recursos limitados, permitiendo transcripcion offline.

## Benchmarks y rendimiento

Resultados sobre un subconjunto de 300 enunciados del split de test de FLEURS en bielorruso. CER y WER en porcentaje; menor es mejor.

| Modelo | CER | WER |
|---|---:|---:|
| BuzzASR/belarusian (large-v3) | 2,27 | 8,84 |
| openai/whisper-large-v3 | 9,67 | 42,91 |
| openai/whisper-small | 21,69 | 75,41 |
| ales/whisper-small-belarusian | 13,86 | 22,99 |
| dziaineka/whisper-small-belarusian run 4 | 23,63 | 31,17 |
| dziaineka/whisper-small-belarusian run 5 | 17,53 | 25,82 |
| sheptai/whisper-small-belarusian-v1 | 4,39 | 16,17 |
| sheptai/whisper-small-belarusian-v2 | 2,96 | 10,54 |

Entre los checkpoints Whisper-small comparados, v2 obtiene el menor CER y WER. Queda por detras del large-v3 ajustado (CER 2,27, WER 8,84) pero muy por delante del large-v3 sin ajustar y de las otras variantes small.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 0,6 GB de pesos mas memoria de activaciones; en la practica unos 1-2 GB para inferencia por lotes pequenos.
- VRAM estimada en fp32: alrededor de 1,1 GB solo para pesos.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. Tambien es viable en CPU para transcripcion por lotes no interactiva.
- Cabe en GPU de consumo: si, en practicamente todas las GPU dedicadas modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), vLLM no aplica a ASR, llama.cpp no soporta Whisper de forma nativa, TGI no es la via habitual; si son viables faster-whisper y whisper.cpp previa conversion de pesos, y los endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en tiempo real o mas rapida en GPU modernas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | CER (FLEURS be) | WER (FLEURS be) | Licencia |
|---|---|---:|---:|---:|---|
| sheptai/whisper-small-belarusian-v2 | 281,6 M | be | 2,96 | 10,54 | MIT |
| sheptai/whisper-small-belarusian-v1 | ~244 M (whisper-small base) | be | 4,39 | 16,17 | MIT |
| ales/whisper-small-belarusian | ~244 M | be | 13,86 | 22,99 | no disponible |
| BuzzASR/belarusian (large-v3) | ~1,55 mM | be | 2,27 | 8,84 | no disponible |

La comparativa se limita a los modelos incluidos en la evaluacion del autor. Frente a v1, la v2 mejora el CER en 1,43 puntos y el WER en 5,63 puntos. Frente al modelo de BuzzASR basado en large-v3, queda 0,69 puntos por encima en CER y 1,7 en WER, pero con un modelo aproximadamente cinco veces mas pequeno.

## Limitaciones y advertencias

- Solo soporta bielorruso; su uso con otros idiomas producira transcripciones incorrectas.
- El ajuste fino se realizo sobre Common Voice y FLEURS, por lo que puede degradarse con acentos, ruido de fondo o dominios alejados de esos corpus (audio telefonico, jerga, habla espontanea).
- Riesgo de alucinacion: como todos los modelos Whisper, puede generar texto plausible en segmentos de silencio o ruido; se recomienda aplicar deteccion de actividad vocal (VAD) en produccion.
- La evaluacion se limita a 300 enunciados de FLEURS; las cifras pueden no generalizar a otros conjuntos.
- La separacion de `embed_tokens` y `proj_out` aumenta el numero de pesos respecto al whisper-small base, lo que puede afectar a la compatibilidad con herramientas que asumen la arquitectura exacta de Whisper.
- Las licencias de Common Voice (CC0) y FLEURS (CC BY 4.0) siguen aplicando a las grabaciones y transcripciones subyacentes, aunque los pesos del modelo sean MIT.
- No se documentan sesgos demograficos especificos; al entrenarse con corpus de voluntarios, puede infrarrepresentar determinados perfiles de hablantes.
- No hay informacion sobre el numero de horas de entrenamiento ni sobre validacion en dominios distintos de FLEURS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sheptai/whisper-small-belarusian-v2
- Modelo base: https://huggingface.co/openai/whisper-small
- Version anterior: https://huggingface.co/sheptai/whisper-small-belarusian-v1
- Modelo comparable de BuzzASR: https://huggingface.co/BuzzASR/belarusian
- Modelo comparable de ales: https://huggingface.co/ales/whisper-small-belarusian
- Modelo comparable de dziaineka: https://huggingface.co/dziaineka/whisper-small-belarusian
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia de OpenAI Whisper: https://github.com/openai/whisper/blob/main/LICENSE
