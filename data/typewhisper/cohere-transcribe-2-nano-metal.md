# TypeWhisper/cohere-transcribe-2-nano-metal

## Resumen

Cohere Transcribe 2.0 Nano para el motor Metal de TypeWhisper es una versión cuantizada del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, publicada por TypeWhisper en el formato de paquete que consume su motor de inferencia Metal. No es un modelo entrenado desde cero, sino una redistribución optimizada del modelo base de Cohere, con los pesos ya cuantizados para ejecutarse en la GPU de dispositivos Apple (iPhone y Mac con iOS 26 o macOS 26 en adelante).

El modelo resuelve transcripción de voz a texto multilingüe en local, sin conexión, con un tamaño muy reducido: 437.543.481 parámetros totales y un repositorio de 0,5 GB. Es relevante porque demuestra que un modelo ASR de Cohere puede comprimirse a un paquete de menos de medio gigabyte manteniendo una precisión competitiva (5,95 % WER) y un rendimiento muy alto en hardware de consumo Apple (unas 590 veces tiempo real en un M5 Pro).

La ficha describe tanto el modelo base (arquitectura, idiomas, licencia) como las particularidades de esta copia cuantizada (esquema de cuantización, formato de paquete y métricas reportadas por el autor). Al tratarse de un artefacto de despliegue y no de un modelo original, muchos datos de entrenamiento y benchmarks no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Cohere Transcribe 2.0 Nano; el paquete incluye encoder, decoder, atención cruzada y cabezas CTC y de límites de palabra) |
| Parametros totales | 437.543.481 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Decoder: 4 bits en grupos de 64 con escala fp16 y mínimo por grupo; cabeza de salida: 4 bits en grupos de 128 (conserva filas de embedding bf16 originales); encoder y claves/valores de atención cruzada: int8 con una escala fp32 por fila; resto de tensores en precisión original |
| Idiomas soportados | en, fr, de, es, it, pt, nl, pl, el, ar, ja, zh, vi, ko (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (paquete propietario `typewhisper-cohere-metal-package`, versión 1) |

## Arquitectura y entrenamiento

La información disponible describe el paquete de despliegue, no el proceso de entrenamiento del modelo base. El paquete contiene un encoder, un decoder con atención cruzada, una cabeza de salida y cabezas auxiliares CTC y de límites de palabra, lo que es coherente con una arquitectura de reconocimiento de voz encoder-decoder con decodificación CTC. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste por RLHF o DPO en el modelo base.

La innovación técnica de esta publicación es el esquema de cuantización mixta orientado a Metal: matrices del decoder a 4 bits con escalas y mínimos por grupo, cabeza de salida a 4 bits en grupos de 128 conservando las filas de embedding bf16 originales para resolver empates, y encoder más claves/valores de atención cruzada en int8 con escala por fila. El resto de tensores (normalizaciones, convoluciones, embeddings y cabezas CTC y de límites) mantiene sus valores originales. Los metadatos del archivo identifican el formato, la revisión de origen (`5c711e6`) y el tensor fuente de cada matriz cuantizada.

## Capacidades

- Transcripción de voz a texto (ASR) en 14 idiomas: inglés, francés, alemán, español, italiano, portugués, neerlandés, polaco, griego, árabe, japonés, chino, vietnamita y coreano.
- Detección de límites de palabra mediante cabeza dedicada, útil para segmentación y alineación temporal.
- Decodificación CTC integrada en el paquete, lo que permite rutas de decodificación rápidas.
- Ejecución en GPU de Apple Silicon (Metal) en iPhone y Mac con iOS 26 o macOS 26 o superior.
- Inferencia totalmente local y privada, sin conexión a servicios externos.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR en la información disponible.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio y móviles: el paquete está pensado para el motor Metal de TypeWhisper, que inserta texto dictado en cualquier aplicación mediante un atajo de teclado; el tamaño de 0,47 GB y la latencia de 590x tiempo real lo hacen adecuado para dictado interactivo.
- Transcripción de reuniones y notas de voz en local: al ejecutarse en el dispositivo sin conexión, permite procesar grabaciones privadas sin enviar audio a la nube, con soporte para 14 idiomas en una misma herramienta.
- Subtitulado y generación de transcripciones con marcas de tiempo: la cabeza de límites de palabra facilita segmentar el texto en unidades alineadas con el audio para generar subtítulos.
- Aplicaciones de accesibilidad: dictado y transcripción en tiempo real en iPhone y Mac para usuarios con dificultades de movilidad o tecleado, aprovechando la GPU integrada.
- Procesamiento por lotes de archivos de audio en Mac: con un rendimiento de unas 590 veces tiempo real en un M5 Pro, un equipo puede transcribir horas de audio en minutos para archivado, indexación o análisis.
- Integración en pipelines de investigación lingüística o de datos: la licencia Apache-2.0 y el formato safetensors permiten incorporar el modelo a flujos de trabajo reproducibles sobre corpus multilingües.
- Transcripción multilingüe en atención al cliente: el soporte de 14 idiomas permite procesar conversaciones grabadas en distintos mercados, aunque la calidad por idioma no está desglosada en la información disponible.

## Benchmarks y rendimiento

El autor reporta las siguientes métricas sobre el benchmark propio de TypeWhisper, con 5.010 clips en 7 idiomas:

| Metrica | Este paquete (Metal) | CrispASR con Nano Q8_0 GGUF |
|---|---|---|
| WER | 5,95 % | 5,97 % |
| Velocidad (M5 Pro, conjunto `speed-en-v1`) | ~590x tiempo real | 147x tiempo real |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, LibriSpeech, Common Voice, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/unificada estimada: el paquete ocupa 0,47 GB en disco; al ser cuantización de 4 e 8 bits, la memoria necesaria para inferencia es del orden de menos de 1 GB, aunque no se especifica el consumo exacto.
- GPU recomendadas: GPU integrada de Apple Silicon (series M1 a M5 y chips A de iPhone compatibles con iOS 26); el benchmark se ejecutó en un M5 Pro.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon y iPhone compatibles; no está pensado para GPU NVIDIA ni AMD.
- Opciones de despliegue: motor Metal propietario de TypeWhisper (formato `typewhisper-cohere-metal-package`); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 590 veces tiempo real en un M5 Pro sobre el conjunto `speed-en-v1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (benchmark TypeWhisper) | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este paquete (Cohere Transcribe 2.0 Nano Metal) | 437,5 M | no disponible | 5,95 % | ~590x tiempo real (M5 Pro) | Apache-2.0 | Hugging Face |
| Cohere Transcribe 2.0 Nano (base, sin cuantizar) | 437,5 M | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| CrispASR con Nano Q8_0 GGUF | no disponible | no disponible | 5,97 % | 147x tiempo real | no disponible | no disponible |

No se dispone de datos de otros modelos ASR comparables (Whisper, Parakeet, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de despliegue para un motor concreto (Metal de TypeWhisper); no es un modelo entrenado ni ajustado de forma independiente, por lo que hereda las limitaciones del modelo base de Cohere.
- El formato de pesos es propietario (`typewhisper-cohere-metal-package`), aunque el archivo es safetensors válido; no se garantiza su carga en otras herramientas sin conversión.
- Solo funciona en hardware Apple con iOS 26 o macOS 26 o superior; no hay soporte documentado para otras plataformas.
- El WER de 5,95 % corresponde a un benchmark propio del autor con 5.010 clips en 7 idiomas; no hay desglose por idioma ni validación independiente.
- No se documentan sesgos, riesgo de alucinación ni comportamiento en audio ruidoso o con acentos no cubiertos.
- Licencia Apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base de Cohere y del motor TypeWhisper.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por la comunidad es nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TypeWhisper/cohere-transcribe-2-nano-metal
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Sitio de TypeWhisper: https://www.typewhisper.com/en/
- Organización TypeWhisper en GitHub: https://github.com/TypeWhisper
- TypeWhisper para Windows (GitHub): https://github.com/TypeWhisper/typewhisper-win
- Documentación de instalación en Windows: https://www.typewhisper.com/en/docs/windows/installation/
- Ficha en Microsoft Store: https://apps.microsoft.com/detail/9pf42zcr0jr0
