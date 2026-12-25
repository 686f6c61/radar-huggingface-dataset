# nikh360pro/capsbro-parakeet-en

## Resumen

CapsBro English speech model es una exportación a ONNX con cuantización int8 del modelo NVIDIA Parakeet TDT 0.6B v2, preparada por el proyecto sherpa-onnx y redistribuida sin cambios por el usuario nikh360pro para su uso en el sistema de subtítulos en inglés de CapsBro. El modelo original es un sistema de reconocimiento automático del habla (ASR) de NVIDIA, con arquitectura TDT (Token-and-Duration Transducer) y aproximadamente 0,6 mil millones de parámetros.

El problema que resuelve es la transcripción de audio en inglés en entornos locales o de producción sin dependencias de servicios en la nube, con pesos de alrededor de 0,7 GB en el repositorio. Su relevancia radica en que el formato ONNX int8 permite ejecución eficiente en CPU y GPU a través de sherpa-onnx, lo que lo hace adecuado para aplicaciones de subtitulado en tiempo real o procesamiento por lotes.

La ficha se centra en el artefacto distribuido bajo el identificador nikh360pro/capsbro-parakeet-en, cuyas capacidades son las del modelo base de NVIDIA. Los datos técnicos no recogidos en la información proporcionada se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer TDT (Token-and-Duration Transducer) |
| Parametros totales | ~0,6 B (según el nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (pesos ONNX int8) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX int8 (encoder.int8.onnx, encoder.int8.weights, decoder.int8.onnx, joiner.int8.onnx) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TDT de NVIDIA, un transducer que conjuntamente predice tokens e intervalos de duración, propia de los modelos Parakeet. La exportación a ONNX separa el grafos en encoder, decoder y joiner, todos en int8, junto con el fichero de tokens (tokens.txt). Esta modularidad es la que espera sherpa-onnx para la inferencia de ASR.

No se dispone de información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni técnicas adicionales de entrenamiento. Lo que sí se indica es que los pesos fueron entrenados por NVIDIA y que la exportación ONNX es obra del proyecto sherpa-onnx (licencia Apache-2.0). NVIDIA no respalda a CapsBro ni a esta copia.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, mediante transcripción de audio a texto.
- Inferencia local con sherpa-onnx, sin necesidad de conexión a servicios externos.
- Ejecución con pesos cuantizados en int8, orientada a entornos con recursos limitados.
- Integración en pipelines de aplicaciones de subtitulado en tiempo real, como es el caso de CapsBro.
- No se documentan capacidades de traducción, detección de idioma, puntuación, diarización, tool calling, agentes ni visión en la información disponible.
- No se documenta soporte multilingüe ni modos especiales (por ejemplo, etiquetas think).

## Casos de uso

- Subtitulado en tiempo real en inglés: integración en la aplicación CapsBro para generar transcripciones sobre el flujo de audio con sherpa-onnx, aprovechando el formato ONNX int8 para reducir requisitos de cómputo.
- Procesamiento por lotes de archivos de audio en inglés: transcripción de grabaciones de reuniones, entrevistas o podcasts en una máquina local o servidor sin GPU de gama alta.
- Transcripción offline en el borde: despliegue en dispositivos o equipos con capacidad de cómputo moderada, gracias al tamaño reducido de los pesos int8 (repositorio de 0,7 GB).
- Sistemas de accesibilidad: generación de subtítulos para vídeos y contenido audiovisual en inglés dentro de aplicaciones de escritorio.
- Indexación y búsqueda sobre audio: conversión previa de audio en inglés a texto para alimentar motores de búsqueda o sistemas de recuperación documental.
- Investigación y evaluación de ASR: uso como modelo base de referencia en experimentos de evaluación o comparación de pipelines de reconocimiento sobre sherpa-onnx.
- Integración en aplicaciones embebidas: inferencia local en entornos donde no se puede enviar audio a la nube por motivos de privacidad o conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,7 GB en pesos int8, por lo que la memoria necesaria es comparativamente baja.
- GPU recomendadas: no disponible. El formato ONNX int8 permite ejecución en CPU y en GPU compatibles con sherpa-onnx.
- Compatibilidad con GPU de consumo: no se documenta una lista concreta; el tamaño de pesos (0,7 GB) sugiere que cabe en GPUs de consumo, pero no se confirma en la información.
- Opciones de despliegue: sherpa-onnx (librería indicada en el campo library_name). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nikh360pro/capsbro-parakeet-en | ~0,6 B | No disponible | No disponible | CC BY 4.0 | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v2 | ~0,6 B | No disponible | No disponible | No disponible en esta ficha | Hugging Face (modelo base) |
| Alternativas ASR comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable directo identificado es el modelo base nvidia/parakeet-tdt-0.6b-v2. La principal diferencia es el formato de pesos: el base se distribuye en su formato original y este artefacto en ONNX int8 para sherpa-onnx. No se dispone de datos de benchmarks que permitan comparar el rendimiento entre ambos ni con otras alternativas.

## Limitaciones y advertencias

- El modelo está soportado únicamente en inglés, según el campo language y los tags.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento en dominios específicos (acentos, ruido, audio médico o legal).
- Al tratarse de una copia redistribuida sin cambios de la exportación de sherpa-onnx, cualquier corrección o versión actualizada depende de los proyectos originales (NVIDIA y sherpa-onnx).
- NVIDIA no respalda a CapsBro ni esta copia; así se indica explícitamente en la model card.
- La licencia CC BY 4.0 permite uso comercial, pero exige atribución a los autores originales. El creador de la exportación ONNX es el proyecto sherpa-onnx (Apache-2.0) y los pesos pertenecen a NVIDIA.
- El número de descargas y likes registrados es 0 y el repositorio se creó y actualizó el mismo día, por lo que se trata de un artefacto reciente sin validación comunitaria documentada.
- No hay datos de latencia ni throughput que permitan avalar su idoneidad para casos de uso en tiempo real estrictos.

## Enlaces

- Hugging Face: https://huggingface.co/nikh360pro/capsbro-parakeet-en
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
