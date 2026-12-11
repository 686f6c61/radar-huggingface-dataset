# OpenASR/cohere-transcribe-2.0-nano-oasr

## Resumen

OpenASR/cohere-transcribe-2.0-nano-oasr es un paquete de pesos del modelo de reconocimiento automatico del habla Cohere Transcribe 2.0 Nano, desarrollado originalmente por Cohere y Cohere Labs y redistribuido por el proyecto OpenASR en su formato nativo `.oasr`. No se trata de un modelo entrenado desde cero, sino de una conversion del checkpoint upstream `CohereLabs/cohere-transcribe-2.0-nano` (revision fijada `5c711e69`) a un contenedor GGUF-backed que puede ejecutarse sin Python en tiempo de inferencia sobre CPU y Apple Silicon.

El modelo base es un sistema de speech-to-text de 450 millones de parametros con arquitectura FastConformer encoder-decoder, pensado para transcripcion multilingue en 14 idiomas (arabe, chino, ingles, japones, coreano, vietnamita y las principales lenguas europeas). La propuesta de valor de esta ficha concreta es el empaquetado: tres builds cuantizados (fp16, q8_0 y q4_k) con pesos listos para el runtime OpenASR Core 0.2.1 o superior, con un consumo de RAM que va desde 1,04 GB en fp16 hasta 402 MB en q4_k.

Es relevante para quienes necesitan transcripcion local de baja latencia en hardware modesto: el RTF medido sobre un clip JFK de 11 segundos es de 0,06x en CPU M1 y 0,03x en GPU M1 con fp16, y de 0,05x y 0,02x respectivamente con q8_0. La licencia Apache-2.0 heredada del upstream permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder-decoder |
| Parametros totales | 450 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8_0, q4_k (mixed-precision) |
| Idiomas soportados | 14: arabe, chino, ingles, japones, coreano, vietnamita y principales lenguas europeas |
| Licencia | Apache-2.0 (heredada del upstream) |
| Formato de pesos | `.oasr` (contenedor GGUF-backed) |
| Tamano del repo | 1,8 GB |
| Libreria | openasr |
| Runtime | OpenASR Core 0.2.1 o superior |
| Modelo base | CohereLabs/cohere-transcribe-2.0-nano |

## Arquitectura y entrenamiento

El modelo subyacente emplea una arquitectura FastConformer encoder-decoder, la misma familia que Cohere Transcribe 2 (el modelo hermano de mayor tamano). FastConformer es una variante de Conformer con atencion subsampleada que reduce el coste computacional del encoder manteniendo la capacidad de modelar dependencias acusticas de largo alcance. El decoder genera la secuencia de tokens de texto a partir de las representaciones del encoder.

Esta ficha no documenta el proceso de entrenamiento del modelo base (numero de horas de audio, composicion del corpus, si hubo RLHF o fine-tuning supervisado), porque la model card del paquete OpenASR no lo detalla. Lo que si se documenta es el proceso de conversion: el checkpoint upstream se importa con `openasr model-pack import` y se empaqueta en un contenedor `.oasr` que usa binding de pesos por mmap de copia cero y reutilizacion de buffers de grafo para minimizar el pico de memoria. Las unicas modificaciones respecto al original son la conversion de formato y la cuantizacion.

## Capacidades

- Transcripcion de voz a texto multilingue en 14 idiomas.
- Reconocimiento nativo en CPU y Apple Silicon sin Python en tiempo de inferencia.
- Ejecucion con tres niveles de cuantizacion para ajustar memoria y velocidad.
- Procesamiento de audio en formato WAV mediante el comando `openasr transcribe`.
- Inferencia de baja latencia: factor de tiempo real por debajo de 0,1x en hardware Apple M1.
- Capacidad de ejecutarse en subproceso aislado con pico de RAM medido (662 MB en q8_0).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones en local: el modelo procesa audio WAV con un RTF de 0,05x en CPU M1 con q8_0, lo que permite transcribir una hora de reunion en unos tres minutos sin enviar datos a la nube.
- Subtitulado de video en produccion: con 402 MB en q4_k y ejecucion sin Python, se puede integrar en un pipeline de renderizado que genere subtitulos en 14 idiomas sin dependencias de Python en el servidor.
- Asistentes de voz en dispositivos edge: el build q8_0 (512 MB) cabe en dispositivos con poca RAM y permite reconocimiento en tiempo real en Apple Silicon sin GPU dedicada.
- Cumplimiento y privacidad: al ejecutarse completamente en local y sin llamadas de red, es adecuado para transcribir grabaciones medicas o legales sujetas a normativas de proteccion de datos.
- Investigacion en ASR multilingue: sirve como baseline reproducible de 450 M parametros con licencia Apache-2.0 para comparar tecnicas de cuantizacion o fine-tuning sobre 14 idiomas.
- Preprocesado de corpus de audio: la baja latencia y el bajo consumo de memoria permiten transcribir grandes volumenes de grabaciones en paralelo en un solo equipo.
- Prototipado rapido con CLI: el comando `openasr pull` y `openasr transcribe` permite validar una idea de producto de voz en minutos sin montar infraestructura.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las mediciones del propio paquete OpenASR sobre un clip JFK de 11 segundos y sobre 56 grabaciones FLEURS en 14 idiomas.

| Metrica | fp16 | q8_0 | q4_k |
|---|---:|---:|---:|
| RAM peak | 1,04 GB | 662 MB | no disponible |
| RTF en CPU M1 | 0,06x | 0,05x | no disponible |
| RTF en GPU M1 | 0,03x | 0,02x | no disponible |
| Delta WER vs fp16 (JFK) | 0,0% | 0,0% | no disponible |
| Tamano del archivo | 886.304.032 B | 512.011.552 B | 402.058.176 B |

En la evaluacion FLEURS (56 clips, 14 idiomas), el build q4_k coincidio con la salida oficial FP16 en 50 de 56 clips tras normalizacion de texto. Frente a las referencias humanas, produjo 189 ediciones de caracteres sobre 5.524 caracteres de referencia, lo que equivale a un CER normalizado del 3,42%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER por idioma sobre LibriSpeech o Common Voice) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 1,04 GB en fp16, 662 MB en q8_0 y 402 MB en q4_k (pico medido en subproceso aislado para fp16 y q8_0).
- GPU recomendadas: no se documentan GPU dedicadas; las mediciones oficiales son sobre Apple M1 (CPU y GPU integrada).
- Compatibilidad con GPU consumer: por el reducido tamano, cabe holgadamente en cualquier GPU consumer con mas de 1 GB de memoria, aunque no se publican mediciones en RTX 4090, A100 o H100.
- Opciones de despliegue: runtime OpenASR Core 0.2.1 o superior (CLI `openasr`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,06x (CPU M1, fp16), 0,03x (GPU M1, fp16), 0,05x (CPU M1, q8_0) y 0,02x (GPU M1, q8_0) sobre un clip de 11 segundos.
- Almacenamiento: entre 402 MB y 886 MB por build, mas el runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| OpenASR/cohere-transcribe-2.0-nano-oasr | 450 M | no disponible | 14 | Apache-2.0 | `.oasr` |
| CohereLabs/cohere-transcribe-2.0-nano | 450 M | no disponible | 14 | Apache-2.0 | safetensors |
| Cohere Transcribe 2 (hermano mayor) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Whisper large-v3 (referencia de la categoria) | 1.550 M | 30 s de audio | ~99 | MIT | safetensors, GGUF, etc. |

La comparacion con Whisper large-v3 es orientativa: este paquete es aproximadamente 3,4 veces mas pequeno en parametros y esta optimizado para ejecucion local sin Python, mientras que Whisper cuenta con un ecosistema de despliegue mucho mas amplio. No se dispone de datos de WER comparativos entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base en la informacion disponible.
- Riesgo de alucinacion en audio con ruido, acentos no representados en el corpus de entrenamiento o idiomas fuera de los 14 soportados.
- El CER normalizado del 3,42% en FLEURS es sobre un conjunto pequeno (56 clips) y no debe extrapolarse como rendimiento global.
- La longitud maxima de audio por inferencia no esta documentada; el unico clip de referencia mide 11 segundos.
- No se documentan capacidades de diarizacion de hablantes, marcas de tiempo por palabra ni puntuacion automatica.
- La licencia Apache-2.0 permite uso comercial, pero el paquete solo modifica formato y cuantizacion; cualquier garantia o soporte depende del upstream.
- El runtime OpenASR es un proyecto joven (version 0.2.1) y el ecosistema de herramientas es limitado comparado con alternativas como whisper.cpp o faster-whisper.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/OpenASR/cohere-transcribe-2.0-nano-oasr
- Modelo base upstream: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio OpenASR en GitHub: https://github.com/QuintinShaw/openasr
- Sitio web de OpenASR: https://openasr.org
- Model card del upstream (licencia): https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/blob/5c711e69110b7a9759876fe2e1ad4d831ab7bdc8/README.md
