# tozuo/cohere-transcribe-2.0-gguf

## Resumen

`tozuo/cohere-transcribe-2.0-gguf` es una conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0` de Cohere Labs, preparada para su uso con la librería `transcribe.cpp`. El repositorio lo publica el usuario `tozuo` y contiene una copia sin modificaciones del fichero `cohere-transcribe-2.0-Q4_K_M.gguf` procedente del repositorio `handy-computer/cohere-transcribe-2.0-gguf` (revisión `c5ee570b152bafdede71a08da15a10526d889209`).

El modelo resuelve la transcripción de voz a texto en entornos locales y con recursos limitados, al ofrecer una cuantización Q4_K_M de un modelo base de aproximadamente 2.147 millones de parámetros (según los metadatos del Hub) en un repositorio de 1,4 GB. Su relevancia radica en que permite ejecutar un modelo ASR de Cohere Labs mediante `transcribe.cpp`, una librería de inferencia en C/C++ orientada a despliegues ligeros, sin depender de infraestructura en la nube.

La información disponible es escasa: la model card no documenta arquitectura, datos de entrenamiento, benchmarks ni idiomas soportados, y el repositorio no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 2.147.302.279 (metadatos del Hub) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería transcribe.cpp) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base `CohereLabs/cohere-transcribe-2.0` en la documentación disponible. Los únicos datos técnicos constatables son el número de parámetros del checkpoint (2.147.302.279) y que se trata de un modelo de la tarea `automatic-speech-recognition`.

Tampoco se documentan los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) ni innovaciones técnicas del modelo original. La conversión publicada en este repositorio es una cuantización Q4_K_M generada para `transcribe.cpp`; el autor indica explícitamente que el fichero es una copia sin cambios del repositorio `handy-computer/cohere-transcribe-2.0-gguf`, con SHA-256 `27ce7f9d9a69bf00353e8d69a17a4a79f070fad993a3e836ab76514589da8890`.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto), según la etiqueta de pipeline `automatic-speech-recognition`.
- Ejecución local mediante `transcribe.cpp` sobre pesos en formato GGUF.
- No consta soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades especiales en la información disponible.
- Soporte multilingüe: no disponible.

## Casos de uso

- Transcripción local en escritorio: ejecutar el GGUF Q4_K_M en una aplicación de dictado o subtitulado con `transcribe.cpp`, sin enviar audio a servicios externos; el tamaño de 1,4 GB permite distribuirlo junto con la aplicación.
- Subtitulado de grabaciones de reuniones: procesar ficheros de audio en un equipo de desarrollo para generar transcripciones revisables, aprovechando la inferencia en CPU mediante `transcribe.cpp` cuando no hay GPU dedicada.
- Prototipado de pipelines ASR: integrar el modelo en scripts de evaluación para comparar calidades y latencias frente a otras alternativas antes de decidir un despliegue en producción.
- Cumplimiento y privacidad de datos: escenarios con audio sensible (entrevistas, soporte interno) donde se requiere procesamiento 100 % on-premise, dado que la licencia Apache-2.0 permite uso comercial sin restricciones y la inferencia es local.
- Automatización de notas para contenido grabado: transcripción por lotes de pódcast o vídeos en un servidor con recursos moderados, usando la cuantización Q4_K_M para reducir memoria frente al checkpoint de precisión completa.
- Investigación en ASR: análisis del comportamiento de la cuantización Q4_K_M sobre un modelo de Cohere Labs, verificando la fidelidad de la conversión mediante el hash SHA-256 publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repo: 1,4 GB; el fichero Q4_K_M ocupa la práctica totalidad de ese tamaño en disco.
- VRAM/RAM para inferencia: no disponible con exactitud; con una cuantización Q4_K_M de un modelo de ~2.147 millones de parámetros, la huella esperable es del orden de 1,5–2 GB entre pesos y buffers, pero no hay mediciones publicadas.
- GPU recomendadas: no disponible. Por tamaño, el fichero cabe en GPUs consumidor con 4 GB o más de memoria, aunque el autor no documenta esta compatibilidad.
- Cabe en consumer GPU: probablemente sí, por el tamaño del GGUF; sin confirmación en la documentación disponible.
- Opciones de despliegue: `transcribe.cpp` (librería declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible, ya que el formato GGUF está orientado aquí a transcribe.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `tozuo/cohere-transcribe-2.0-gguf` | 2.147.302.279 | no disponible | Apache-2.0 | GGUF (Q4_K_M) | Conversión para transcribe.cpp |
| `handy-computer/cohere-transcribe-2.0-gguf` | no disponible | no disponible | Apache-2.0 | GGUF | Repositorio de origen del fichero |
| `CohereLabs/cohere-transcribe-2.0` | no disponible | no disponible | no disponible | no disponible | Modelo base de Cohere Labs |

No se dispone de datos de benchmarks ni de otros modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta idiomas, contexto, arquitectura ni datos de entrenamiento: no debe asumirse soporte multilingüe ni tamaño de ventana de audio.
- Riesgo de alucinación en transcripción: no cuantificado ni documentado para esta conversión.
- Al ser una cuantización Q4_K_M, puede existir una degradación de calidad respecto al checkpoint original; no se publican evaluaciones de la pérdida de precisión.
- El repositorio es una copia de un tercero (`handy-computer`) y no está publicado por Cohere Labs: conviene verificar el SHA-256 antes de desplegarlo en producción.
- Licencia Apache-2.0: permisiva para uso comercial, pero requiere conservar el aviso de licencia correspondiente.
- El repositorio no registra descargas ni valoraciones, y fue creado y actualizado el 2026-12-30: no hay evidencia pública de uso ni de mantenimiento continuado.
- La librería `transcribe.cpp` limita las opciones de despliegue a los entornos que la soportan; no consta compatibilidad con servidores de inferencia estándar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tozuo/cohere-transcribe-2.0-gguf
- Repositorio de origen del GGUF: https://huggingface.co/handy-computer/cohere-transcribe-2.0-gguf
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
