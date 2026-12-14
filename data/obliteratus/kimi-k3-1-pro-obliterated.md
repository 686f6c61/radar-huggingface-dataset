# OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED

## Resumen

Kimi-K3.1-Pro-OBLITERATED es una variante "abliterated" (con las direcciones de rechazo suprimidas mediante edición de pesos) del modelo Kimi-K3.1-Pro de MoonshotAI, publicada por el usuario OBLITERATUS en Hugging Face. Se distribuye como un repositorio de 1561,4 GB en formato safetensors con código personalizado (`custom_code`) y pesos en 8 bits (etiqueta `mxfp4`), partiendo de la versión NVFP4 de NVIDIA (`nvidia/Kimi-K3.1-Pro-NVFP4`).

El modelo está orientado a generación de texto y es relevante porque representa un caso de reempaquetado comunitario de un modelo de gran escala: aplica una técnica de abliteration sobre un checkpoint cuantizado en 8 bits y lo publica bajo una licencia propia (`lysios-community-model-license-v1.0`), con acceso restringido (gated). El repositorio tiene un uso muy limitado (7 descargas y 1 like en el momento de la consulta), lo que sugiere un proyecto experimental más que un despliegue de producción consolidado.

No se dispone de información detallada sobre arquitectura interna, número de parámetros, longitud de contexto ni datos de entrenamiento en la información proporcionada; el tamaño del repositorio no debe interpretarse como indicador del número de parámetros ni del requisito de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de arquitectura: `kimi_k31`; requiere `custom_code`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (etiqueta `mxfp4`); checkpoint base en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | lysios-community-model-license-v1.0 (etiqueta `license:other`) |
| Formato de pesos | safetensors |

Otros metadatos del repositorio: pipeline `text-generation`, librería `transformers`, etiquetas `obliteratus`, `abliterated`, `endpoints_compatible`, `region:us`; modelo base declarado `MoonshotAI/Kimi-K3.1-Pro` y `nvidia/Kimi-K3.1-Pro-NVFP4`; acceso restringido (gated); tamaño del repositorio 1561,4 GB; creado el 2026-12-04 y actualizado el 2026-12-14.

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo (tipo de transformer, uso de mezcla de expertos, mecanismos de atención, etc.). La etiqueta `kimi_k31` y la necesidad de `custom_code` indican que la implementación depende de código específico del modelo base de MoonshotAI, no de una configuración estándar de `transformers`.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Lo único verificable es que se trata de un derivado del checkpoint `nvidia/Kimi-K3.1-Pro-NVFP4` con una transformación de tipo abliteration aplicada por el publicador, y que los pesos se distribuyen en 8 bits con etiqueta `mxfp4`. No hay información sobre la metodología exacta de la abliteration ni sobre posibles evaluaciones posteriores a la modificación.

## Capacidades

- Generación de texto en formato conversacional (pipeline `text-generation`).
- Compatibilidad declarada con endpoints (`endpoints_compatible`), lo que sugiere uso mediante APIs de inferencia compatibles con el formato del modelo.
- Capacidad de ejecución con pesos en 8 bits (etiqueta `8-bit`), orientada a reducir el requisito de memoria frente a precisiones mayores.
- Capacidades de razonamiento, código, matemáticas, visión, tool calling, agentes o modo de pensamiento: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible (el campo de idiomas figura como no disponible).

## Casos de uso

- Evaluación de técnicas de abliteration: el modelo sirve como referencia para estudiar cómo afecta la supresión de direcciones de rechazo al comportamiento del checkpoint base, comparando respuestas con y sin la modificación.
- Investigación sobre seguridad y alineamiento: permite analizar qué tipos de solicitudes pasan a ser atendidas tras la edición de pesos y qué degradación de calidad se produce, en un entorno controlado de laboratorio.
- Pruebas de despliegue de checkpoints cuantizados en 8 bits: útil para validar pipelines de inferencia con pesos `mxfp4` y código personalizado en entornos compatibles con `transformers`.
- Integración en endpoints compatibles: al estar marcado como `endpoints_compatible`, puede conectarse a infraestructuras de servicio que acepten el formato del modelo para experimentos internos.
- Benchmarking comparativo de variantes: permite medir diferencias de rendimiento y de comportamiento frente al modelo base `MoonshotAI/Kimi-K3.1-Pro` y a la versión NVFP4 de NVIDIA.
- Reproducibilidad de experimentos comunitarios: sirve para replicar el proceso de publicación de derivados con licencia propia y acceso restringido, documentando el flujo de aceptación de condiciones en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio (1561,4 GB) no permite inferir el número de parámetros ni la VRAM necesaria, y la información proporcionada no incluye datos de despliegue.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería declarada es `transformers` con `custom_code`; no se confirma soporte para vLLM, llama.cpp, Ollama o TGI. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia, pero sin detalles.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi-K3.1-Pro-OBLITERATED | no disponible | no disponible | lysios-community-model-license-v1.0 | Gated en Hugging Face |
| MoonshotAI/Kimi-K3.1-Pro | no disponible | no disponible | no disponible | Modelo base declarado |
| nvidia/Kimi-K3.1-Pro-NVFP4 | no disponible | no disponible | no disponible | Checkpoint base en NVFP4 |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparados en la información proporcionada, por lo que la comparativa se limita a la relación de derivación y a la licencia y disponibilidad del modelo analizado.

## Limitaciones y advertencias

- La abliteration elimina o atenúa mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido dañino o inapropiado; no se documenta ninguna evaluación de seguridad posterior.
- No hay información sobre sesgos conocidos, tasas de alucinación ni degradación de calidad tras la modificación de pesos.
- El campo de idiomas no está disponible, por lo que no se puede garantizar un soporte multilingüe concreto.
- La licencia `lysios-community-model-license-v1.0` es una licencia comunitaria personalizada; deben revisarse sus términos antes de cualquier uso comercial, y no se detallan restricciones en la información disponible.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar el modelo.
- El repositorio ocupa 1561,4 GB, lo que implica requisitos de almacenamiento muy elevados y tiempos de descarga considerables.
- El uso observado es muy bajo (7 descargas, 1 like), lo que reduce la evidencia comunitaria sobre su funcionamiento en producción.
- La dependencia de `custom_code` implica que la inferencia requiere código específico y puede no funcionar con herramientas estándar sin adaptaciones.
- No se dispone de información sobre el contexto máximo, lo que impide planificar aplicaciones que dependan de ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED
- Modelo base declarado: MoonshotAI/Kimi-K3.1-Pro (referencia en metadatos, sin URL proporcionada)
- Checkpoint base NVFP4: nvidia/Kimi-K3.1-Pro-NVFP4 (referencia en metadatos, sin URL proporcionada)
