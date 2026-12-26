# ShayenCH/sapc2-streaming-asr-verifier-tunned

## Resumen

`sapc2-streaming-asr-verifier-tunned` es un modelo de reconocimiento automatico del habla (ASR) en streaming desarrollado por el usuario ShayenCH y publicado en Hugging Face. Se trata de un ajuste fino del checkpoint `vanshnawander/sapc2-streaming-fastconformer-114m-low-latency`, una arquitectura FastConformer de 114 millones de parametros orientada a baja latencia y transcripcion en tiempo real.

El modelo se distribuye como un verificador completo de segmentos ASR: ademas del checkpoint acustico en formato NeMo (`model.nemo`), el repositorio incluye un contenedor Docker con un pipeline que recibe un WAV mono de 16 kHz de hasta 28 segundos y un JSON con la transcripcion de primera pasada (incluyendo spans de palabras en muestras y confianzas por palabra) y devuelve segmentos corregidos con un campo `reason`. Esto lo convierte en una pieza de post-procesado para sistemas de transcripcion en produccion, no en un ASR autonomo.

Su relevancia radica en el enfoque de "verificador" sobre un modelo pequeno (114M) y de baja latencia: permite mejorar transcripciones de primera pasada sin recurrir a modelos grandes, lo que facilita despliegues en GPU de consumo o entornos con restricciones de latencia. El repo ocupa 0,9 GB y fue creado el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (familia NeMo), base `sapc2-streaming-fastconformer-114m-low-latency` |
| Parametros totales | 114 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el verificador acepta audio de hasta 28 segundos por invocacion |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la ficha del modelo; el modelo base se distribuye bajo CC BY 4.0 |
| Formato de pesos | NeMo (`model.nemo`); distribucion adicional como imagen Docker con script `--check` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo parte de `vanshnawander/sapc2-streaming-fastconformer-114m-low-latency`, un FastConformer de 114M de parametros disenado para ASR en streaming con baja latencia. FastConformer es una variante de Conformer que sustituye parte de la atencion completa por atencion con submuestreo, reduciendo el coste computacional en secuencias largas y permitiendo inferencia por bloques.

Sobre ese checkpoint, el autor ha realizado un ajuste fino orientado a tarea de verificacion: el pipeline recibe la transcripcion de primera pasada junto con spans de palabras (`[start, end]` en muestras) y confianzas por palabra, y opcionalmente entradas `prior` de tipo `[word_offset, text]`, para producir segmentos corregidos con justificacion (`reason`). No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni detalles del procedimiento de tuning. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia arquitectura FastConformer y el esquema de verificacion.

## Capacidades

- Reconocimiento automatico del habla en streaming de baja latencia (modelo base FastConformer de 114M).
- Verificacion y correccion de transcripciones ASR de primera pasada a partir de spans de palabras y confianzas.
- Procesamiento de audio mono PCM16 WAV a 16 kHz con duracion de hasta 28 segundos por invocacion.
- Salida estructurada en JSON con texto corregido y campo `reason` por segmento.
- Soporte opcional de entradas `prior` para sesgar o contextualizar la verificacion (`[word_offset, text]`).
- Ejecucion reproducible en contenedor Docker con red deshabilitada (`--network none`) y verificacion de integridad mediante `SHA256SUMS`.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Post-procesado de transcripciones en tiempo real: integrar el verificador aguas abajo de un ASR en streaming para corregir errores de la primera pasada usando las confianzas por palabra y los spans temporales, manteniendo la latencia acotada por el modelo de 114M.
- Subtitulado y transcripcion de reuniones: procesar segmentos de hasta 28 segundos con marcas temporales por palabra para generar subtitulos alineados y corregidos antes de su publicacion.
- Atencion al cliente con voz: mejorar la precision de transcripciones en sistemas de IVR o call centers donde el ASR de primera pasada produce errores en nombres propios o terminos tecnicos, aprovechando las entradas `prior` para sesgar la verificacion.
- Pipelines de accesibilidad: generar transcripciones mas fiables para personas con discapacidad auditiva en directo, usando el contenedor Docker para un despliegue reproducible en servidores con GPU NVIDIA.
- Verificacion de calidad en archivos de audio: ejecutar el modo `--check` y el ejemplo incluido para validar instalaciones y comparar transcripciones de referencia frente a la salida del verificador.
- Entornos aislados y con requisitos de reproducibilidad: el contenedor funciona con `--network none` y verifica checksums, lo que encaja en despliegues con requisitos de auditoria o sin acceso a red.
- Investigacion en ASR: usar el checkpoint NeMo (`model.nemo`) como punto de partida para experimentar con tecnicas de rescoring o verificacion sobre modelos FastConformer pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 114M de parametros el checkpoint acustico es ligero (del orden de cientos de MB en precision completa), pero el pipeline Docker incluye componentes adicionales no detallados.
- GPU recomendadas: el autor documenta ejecucion con NVIDIA GPU y NVIDIA Container Toolkit (`--gpus 1`); no se especifican modelos concretos como A100, H100 o RTX 4090.
- GPU de consumo: no se confirma compatibilidad explicita, aunque el tamano del modelo base (114M) sugiere que cabria en GPU de consumo; no disponible como dato verificado.
- Opciones de despliegue: Docker con NVIDIA Container Toolkit (flujo documentado por el autor) y NeMo para el checkpoint `model.nemo`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modelo base se describe como de baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ShayenCH/sapc2-streaming-asr-verifier-tunned` | 114M (base) | hasta 28 s por invocacion | Verificador ASR sobre FastConformer | no disponible (base CC BY 4.0) | Hugging Face, Docker |
| `vanshnawander/sapc2-streaming-fastconformer-114m-low-latency` | 114M | no disponible | ASR streaming baja latencia | CC BY 4.0 | Hugging Face |
| Otras alternativas de ASR en streaming | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia del modelo ajustado no esta especificada en la ficha; el modelo base es CC BY 4.0, por lo que conviene verificar las condiciones antes de uso comercial.
- No se documentan los idiomas soportados; no asumir multilingue.
- El pipeline esta disenado para audio mono PCM16 WAV a 16 kHz y segmentos de hasta 28 segundos; entradas fuera de ese formato o duracion pueden no funcionar.
- Requiere un JSON de primera pasada con spans de palabras y confianzas por palabra; sin esa entrada el verificador no puede operar segun la documentacion.
- El despliegue documentado exige Linux, GPU NVIDIA y Docker con NVIDIA Container Toolkit; no se documenta soporte para CPU ni para otros sistemas operativos.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de robustez en entornos ruidosos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica.
- El nombre del repositorio contiene "tunned" (probable errata de "tuned"); usar el identificador exacto al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/ShayenCH/sapc2-streaming-asr-verifier-tunned
- Modelo base: https://huggingface.co/vanshnawander/sapc2-streaming-fastconformer-114m-low-latency
- Licencia del modelo base (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/
