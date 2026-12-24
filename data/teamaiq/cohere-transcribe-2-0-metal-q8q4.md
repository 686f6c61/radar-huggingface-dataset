# TeamAIQ/cohere-transcribe-2.0-metal-q8q4

## Resumen

`TeamAIQ/cohere-transcribe-2.0-metal-q8q4` es una conversión cuantizada del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0`, preparada por AIQUEST Academy para el motor `cohere-metal`, que ejecuta inferencia sobre Apple Silicon (macOS 26 o posterior). No es un modelo entrenado desde cero: se han cuantizado los pesos originales (encoder a 8 bits, decoder a 4 bits) y se han reorganizado para el formato que espera dicho motor.

El modelo cubre la tarea de transcripción de audio a texto en 14 idiomas (inglés, francés, alemán, español, italiano, portugués, neerlandés, polaco, griego, árabe, japonés, chino, vietnamita y coreano) y se distribuye bajo licencia Apache 2.0, la misma del modelo base. El repositorio ocupa 2,2 GB, lo que refleja la reducción de huella respecto al modelo original gracias a la cuantización mixta.

Su relevancia ahora es práctica: permite ejecutar un modelo de transcripción de Cohere Labs en equipos Apple Silicon sin GPU dedicada, usando un runtime nativo Metal. Conviene señalar que se trata de una conversión no oficial, no avalada por Cohere, y que, según la propia model card, no se ha validado su precisión tras la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de transcripción de Cohere Labs; pesos reorganizados para cohere-metal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Encoder 8 bits, decoder 4 bits (q8q4) |
| Idiomas soportados | en, fr, de, es, it, pt, nl, pl, el, ar, ja, zh, vi, ko (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.bin` (formato propio del motor cohere-metal; SHA-256 `2dfb3b30b162dee8e5d4c601fa23f00f705751b40a477882ad81d038305c3e4c`) |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura interna en la información proporcionada. El modelo deriva de `CohereLabs/cohere-transcribe-2.0`, del que esta ficha solo conoce el identificador, la tarea (automatic-speech-recognition), los idiomas y la licencia. La conversión realizada por AIQUEST Academy consistió en cuantizar los pesos (encoder a 8 bits y decoder a 4 bits) y reorganizarlos para el motor `cohere-metal`, sin entrenamiento ni fine-tuning adicional.

La model card indica explícitamente que esta copia no ha sido sometida a pruebas de precisión. Se documentan las revisiones exactas utilizadas: revisión del modelo fuente `e7a14c47621a0b2f905fe22e42f601ac0e218201` y revisión de cohere-metal `7751b76f18fb2db27aea3417a72740ee1e74e704`, lo que permite reconstruir la conversión de forma reproducible.

## Capacidades

- Reconocimiento automático del habla (ASR) en 14 idiomas: inglés, francés, alemán, español, italiano, portugués, neerlandés, polaco, griego, árabe, japonés, chino, vietnamita y coreano.
- Transcripción de ficheros de audio locales mediante la CLI de cohere-metal (por ejemplo, `recording.m4a`).
- Ejecución nativa en Apple Silicon a través de Metal, sin necesidad de GPU dedicada.
- No se documentan capacidades de traducción, diarización de hablantes, marcas de tiempo, tool calling ni modo de razonamiento en la información disponible.

## Casos de uso

- Transcripción local de reuniones en Mac: el modelo procesa grabaciones (`.m4a`, entre otros formatos que acepte el motor) sin enviar audio a servicios en la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de vídeo en varios idiomas: al cubrir 14 idiomas, permite generar transcripciones para contenido en español, inglés, alemán, japonés, chino, etc., usando un único modelo en un portátil Apple Silicon.
- Actas y notas de voz en movilidad: integrado en un flujo de trabajo en macOS, permite transcribir notas de voz al instante sin conexión a internet, aprovechando la ejecución nativa con Metal.
- Investigación en ASR con presupuesto limitado: al ser una conversión cuantizada (8 bits encoder, 4 bits decoder) y Apache 2.0, sirve como punto de partida para experimentos de evaluación de cuantización en hardware de consumo.
- Prototipado de asistentes de voz locales: la CLI de cohere-metal facilita integrar la transcripción como primer paso de un pipeline (audio a texto) antes de pasar el texto a un LLM local.
- Archivado y búsqueda de audio histórico: transcripción por lotes de grabaciones almacenadas para indexarlas y hacerlas consultables por texto, ejecutándose íntegramente en el equipo del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte además de que esta copia cuantizada no ha sido sometida a pruebas de precisión, por lo que no hay métricas (WER u otras) que permitan comparar su calidad frente al modelo original.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (Mac con chip M-series) con macOS 26 o posterior, según la model card.
- VRAM/RAM estimada: no disponible de forma explícita; el repositorio ocupa 2,2 GB, por lo que el modelo cuantizado cabe holgadamente en la memoria unificada de la mayoría de Macs Apple Silicon.
- GPU recomendadas: no aplica GPU dedicada; el motor `cohere-metal` usa Metal sobre la GPU integrada de Apple Silicon.
- Opciones de despliegue: motor `cohere-metal` (repositorio `BradleyFarquharson/cohere-metal`) mediante la CLI `cohere-metal transcribe`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TeamAIQ/cohere-transcribe-2.0-metal-q8q4 | no disponible | no disponible | 14 | Apache 2.0 | Hugging Face, formato cohere-metal |
| CohereLabs/cohere-transcribe-2.0 (original) | no disponible | no disponible | no especificado en esta ficha | Apache 2.0 | Hugging Face |
| Otras alternativas ASR (Whisper, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para realizar una comparativa cuantitativa con modelos alternativos de la misma categoría: no hay cifras de parámetros, contexto ni benchmarks de ninguno de los modelos citados.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha ni avalada por Cohere; cualquier fallo de precisión o compatibilidad debe atribuirse a la conversión y no al modelo original.
- Sin validación de precisión: la model card indica explícitamente que esta copia no ha sido sometida a pruebas de precisión tras la cuantización (encoder 8 bits, decoder 4 bits), por lo que la degradación frente al original es desconocida.
- Dependencia de plataforma: requiere macOS 26 o posterior y Apple Silicon; no es portable a Linux, Windows ni GPU NVIDIA/AMD sin reconversión.
- Dependencia de runtime: solo funciona con el motor `cohere-metal` en la revisión documentada (`7751b76f18fb2db27aea3417a72740ee1e74e704`); cambios de versión pueden romper la compatibilidad de pesos.
- Idiomas limitados a los 14 listados; no se documenta cobertura de otros idiomas ni de code-switching.
- Sin datos de benchmarks ni de sesgos conocidos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de un modelo de Cohere Labs conviene conservar los avisos de licencia y atribución exigidos por dicha licencia.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta, y creación el 2026-12-24, lo que indica una publicación muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/TeamAIQ/cohere-transcribe-2.0-metal-q8q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Motor cohere-metal: https://github.com/BradleyFarquharson/cohere-metal
- Canal del autor de la conversión (AIQUEST Academy): https://www.youtube.com/@aiquestacademy
