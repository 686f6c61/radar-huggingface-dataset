# PageEcho/cohere-transcribe-2.0-nano-coreml

## Resumen

Cohere Transcribe 2.0 Nano Core ML (q8) es una conversión a Core ML del modelo de reconocimiento automático de voz CohereLabs/cohere-transcribe-2.0-nano, desarrollado originalmente por Cohere Labs. Esta ficha concreta, publicada por el usuario PageEcho, es un espejo sin modificaciones de la carpeta `q8/` del repositorio de FluidInference, con el objetivo de que la aplicación PageEcho pueda fijar una revisión concreta del artefacto.

El modelo resuelve la transcripción de audio a texto (pipeline `automatic-speech-recognition`) y está empaquetado en formato Core ML para su ejecución nativa en el ecosistema Apple (macOS, iOS, iPadOS). La conversión emplea un encoder cuantizado a INT8 y un decoder en FP16 con caché KV externa, lo que reduce el peso del repositorio a unos 0,5 GB y facilita su despliegue en dispositivos con recursos limitados.

La relevancia de esta ficha es principalmente práctica: no aporta un modelo nuevo, sino un artefacto reproducible y versionado para integración en producción dentro de aplicaciones Apple. La licencia Apache 2.0 del modelo base se mantiene, lo que permite uso comercial. No se dispone de información publicada sobre arquitectura interna, número de parámetros ni composición del dataset de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de reconocimiento de voz; conversión Core ML con encoder INT8 y decoder FP16) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (encoder), FP16 (decoder) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`cohere_encoder.mlmodelc`, `cohere_decoder_cache_external_v3.mlmodelc`, `vocab.json`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0-nano (tipo de transformer, capas, atención, etc.). Lo que sí se documenta es el proceso de conversión: FluidInference generó una versión Core ML con encoder cuantizado a INT8 y decoder en FP16 que utiliza una caché KV externa (`cohere_decoder_cache_external_v3.mlmodelc`). Esta separación encoder/decoder con caché externa es típica de pipelines de ASR seq2seq optimizados para inferencia en dispositivo.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia conversión a Core ML y la cuantización del encoder para reducir el tamaño y el coste computacional en hardware Apple.

## Capacidades

- Reconocimiento automático de voz (speech-to-text) sobre audio de entrada.
- Ejecución nativa en el ecosistema Apple mediante Core ML.
- Inferencia en dispositivo con encoder INT8 y decoder FP16, adecuada para entornos con recursos limitados.
- Integración a través de `CoherePipeline` de FluidAudio, configurado con `CohereAsrConfig.Model.transcribe2Nano`.
- Soporte de caché KV externa en el decoder, lo que permite decodificación incremental.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling, agentes, visión, audio de salida o modo thinking: no disponible / no aplica a un modelo ASR.

## Casos de uso

- Transcripción de reuniones en aplicaciones macOS/iOS: el modelo puede integrarse en apps nativas Apple vía Core ML para convertir audio de reuniones en texto sin enviar datos a la nube, gracias a la ejecución en dispositivo.
- Subtitulado automático de vídeo en editoras locales: al ejecutarse con FluidAudio `CoherePipeline`, permite generar subtítulos en tiempo casi real en equipos Apple sin depender de servicios externos.
- Dictado por voz en aplicaciones de productividad: la cuantización INT8 del encoder reduce el consumo de memoria, lo que facilita su uso en portátiles y dispositivos móviles con recursos limitados.
- Asistentes de voz para atención al cliente en apps móviles: la transcripción local preserva la privacidad del usuario y evita latencia de red.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de grabaciones para construir índices de texto consultables, aprovechando el tamaño reducido del artefacto (0,5 GB).
- Accesibilidad: generación de transcripciones en vivo para personas con discapacidad auditiva dentro de aplicaciones Apple, con despliegue embebido y sin coste por llamada a API.
- Pipelines de análisis de llamadas: integración en herramientas internas que procesan audio de soporte para extraer texto y alimentar análisis posteriores, con licencia Apache 2.0 que permite uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,5 GB en disco, lo que sugiere un consumo de memoria moderado en dispositivo.
- GPU recomendadas: hardware Apple con soporte Core ML (chips de la serie M y GPUs integradas en dispositivos iOS/iPadOS). No se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en el ecosistema Apple; no se especifican modelos concretos.
- Opciones de despliegue: Core ML de forma nativa y FluidAudio (`CoherePipeline` con `CohereAsrConfig.Model.transcribe2Nano`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones del modelo base en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas. Como referencia cualitativa, se puede comparar con otras distribuciones del mismo modelo base y con pipelines ASR en dispositivo:

| Modelo | Formato | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| PageEcho/cohere-transcribe-2.0-nano-coreml | Core ML | INT8 encoder / FP16 decoder | Apache 2.0 | Hugging Face |
| FluidInference/cohere-transcribe-2.0-nano-coreml | Core ML | INT8 encoder / FP16 decoder | Apache 2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Esta ficha es un espejo sin modificaciones de la carpeta `q8/` de FluidInference; no incorpora mejoras ni correcciones propias.
- Solo es ejecutable en el ecosistema Apple mediante Core ML; no es portable a otros runtimes sin reconversión.
- La cuantización INT8 del encoder puede introducir una ligera pérdida de precisión frente al modelo original en FP16/FP32; no se han publicado métricas que lo cuantifiquen.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas específicas; al ser un modelo ASR, los errores de transcripción son el riesgo principal.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base CohereLabs/cohere-transcribe-2.0-nano y del repositorio original de FluidInference.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto de uso interno y no una distribución ampliamente validada por la comunidad.
- La fecha de creación indicada (2026-12-08) debe tratarse con cautela; conviene verificar la revisión fijada (`dc066bf4cafdb54044d0584666a125deb5859087`) antes de integrarla en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PageEcho/cohere-transcribe-2.0-nano-coreml
- Repositorio original de la conversión: https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Revisión fijada del repositorio original: `dc066bf4cafdb54044d0584666a125deb5859087`
