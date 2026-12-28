# sarissio/Muse-Glimmer-30B-RAD

## Resumen

Muse-Glimmer-30B-RAD es una build cuantizada en formato `.rad` del modelo multimodal Muse-Glimmer-30B, desarrollado originalmente por Meta y redistribuido por el usuario sarissio para ser ejecutado en el motor de inferencia Radiance o en el servidor Sarissio. El modelo base es de tipo imagen-texto a texto (image-text-to-text), con 30.000 millones de parámetros nominales y una ventana de contexto de 128.000 tokens, orientado a tareas que combinan comprensión visual y uso de herramientas (tool-use).

La relevancia de esta ficha radica en que empaqueta el modelo base junto con su drafter de decodificación especulativa, lo que permite reducir la latencia de generación sin sacrificar la fidelidad del modelo grande. Su licencia Apache-2.0 facilita el uso comercial, y el tamaño del repositorio (38,3 GB) indica una cuantización moderada pensada para despliegue en GPUs de gama alta o servidores dedicados.

El autor advierte explícitamente que el modelo no ha sido probado por él ("Not tested by us yet"), por lo que esta ficha debe considerarse una descripción técnica de la build y no una validación empírica de su rendimiento. Los datos de benchmarks propios no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), con drafter para decodificacion especulativa; detalles internos no disponibles |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 128k tokens |
| Tipos de cuantizacion | Cuantizacion propietaria del formato `.rad`; bit-width no disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con USAGE_POLICY de Meta para el base) |
| Formato de pesos | `.rad` (Radiance); no se ofrecen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de su naturaleza multimodal image-text-to-text y del uso de un drafter para decodificación especulativa. La decodificación especulativa implica un modelo pequeño auxiliar que propone tokens que el modelo de 30B valida en paralelo, reduciendo el número de pasos de generación. El drafter referenciado corresponde a `meta-models/Muse-Glimmer-30B-assistant`.

Respecto al entrenamiento, no hay información sobre número de tokens, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas del modelo base. Tampoco se documenta el procedimiento de cuantización aplicado para obtener el formato `.rad`, ni el impacto medido en calidad respecto al modelo original.

## Capacidades

- Generación de texto multimodal: procesa imágenes y texto para producir texto.
- Razonamiento visual y descripción de imágenes (pipeline image-text-to-text).
- Uso de herramientas (tool-use): etiquetado explícito en el repo, apto para function calling.
- Decodificación especulativa integrada mediante drafter, orientada a reducir latencia.
- Contexto largo de 128.000 tokens, adecuado para documentos extensos o conversaciones multi-turno con muchas imágenes.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones con contexto de 128.000 tokens y adjuntos visuales, por ejemplo capturas de pantalla o fotos de productos, manteniendo el historial completo sin truncar.
- Análisis de documentos largos con imágenes: extracción de información de PDFs escaneados o informes con figuras gracias a la ventana de 128k tokens.
- Agentes con tool calling: integración en flujos agenticos donde el modelo decide llamar a APIs o funciones externas y procesa los resultados intermedios.
- Automatización de tareas de soporte técnico con evidencia visual: diagnóstico guiado a partir de imágenes enviadas por el usuario y consulta a bases de conocimiento mediante herramientas.
- Generación asistida de descripciones y metadatos para catálogos de productos: clasificación y redacción a partir de imágenes en lote.
- Investigación sobre decodificación especulativa: el empaquetado con drafter permite evaluar la aceleración de inferencia en este formato en comparación con decodificación estándar.
- Evaluación comparativa de cuantizaciones: uso del build `.rad` frente al base en pipelines de investigación sobre pérdida de calidad por cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 38,3 GB, lo que indica pesos cuantizados; el espacio en disco necesario debe prever además el drafter.
- VRAM estimada para inferencia: no disponible con precisión; una build de 38,3 GB requiere al menos una GPU con 40-48 GB para cargar los pesos completos en memoria, aunque el bit-width exacto no se documenta.
- GPUs recomendadas: A100 80 GB, H100 80 GB o GPUs con capacidad equivalente para despliegue cómodo con contexto largo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) si el formato `.rad` mantiene los 38,3 GB de pesos; no se documentan variantes con cuantización más agresiva.
- Despliegue: motor Radiance (https://codeberg.org/StillDeadcode/radiance) o servidor Sarissio (`sarissio pull muse-glimmer-30b`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; el drafter de decodificación especulativa está orientado a mejorarlos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| sarissio/Muse-Glimmer-30B-RAD | 30B | 128k | Imagen-texto | Apache-2.0 | `.rad` |
| meta-models/Muse-Glimmer-30B | 30B | 128k | Imagen-texto | Apache-2.0 (con USAGE_POLICY) | No disponible |
| meta-models/Muse-Glimmer-30B-assistant | No disponible | No disponible | No disponible | Apache-2.0 | No disponible |

El único modelo comparable documentado es el propio modelo base, del que este repo es una cuantización con formato propietario. No se dispone de comparativas frente a otros modelos de 30B multimodales.

## Limitaciones y advertencias

- El autor indica explícitamente que no ha probado el modelo ("Not tested by us yet"); no hay validación empírica de calidad ni de la cuantización.
- No hay información sobre sesgos, comportamiento en idiomas concretos ni riesgo de alucinación.
- La build está restringida al motor Radiance o a Sarissio; no se documenta compatibilidad con otros runtimes, lo que limita la portabilidad.
- Licencia Apache-2.0 en este build, pero el modelo base está sujeto a la USAGE_POLICY de Meta; revisar ambas antes de uso comercial.
- La cuantización puede degradar el rendimiento respecto al modelo base; no se publica la pérdida de calidad medida.
- El ecosistema y la librería `radiance` son poco comunes, lo que puede dificultar el soporte y la integración en producción.
- No se garantiza compatibilidad o respaldo por parte de Meta ("not made or endorsed by their makers").

## Enlaces

- Hugging Face: https://huggingface.co/sarissio/Muse-Glimmer-30B-RAD
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Drafter: https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant
- USAGE_POLICY del base: https://huggingface.co/meta-models/Muse-Glimmer-30B/blob/main/USAGE_POLICY.md
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Sarissio: https://sarissio.com
