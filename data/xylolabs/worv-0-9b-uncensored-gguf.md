# Xylolabs/WoRV-0-9B-Uncensored-GGUF

## Resumen

WoRV-0-9B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo multimodal WoRV-0-9B de worv-ai, publicada por Xylolabs el 1 de enero de 2027. Se trata de un modelo vision-language (pipeline image-text-to-text) orientado a robotica, con 8.953.803.264 parametros (~8,95B) en sus pesos completos, derivado del checkpoint base mediante tecnicas de "abliteration" para eliminar las capas de rechazo del modelo original.

La ficha resulta relevante para desarrolladores que necesitan desplegar un VLM de ~9B en entornos con recursos limitados mediante llama.cpp u otros runtimes GGUF, y que requieren un comportamiento sin filtros de contenido. El repo ocupa 80,1 GB, lo que sugiere la presencia de multiples niveles de cuantizacion en el mismo repositorio. El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

No se dispone de informacion publica sobre el dataset de entrenamiento, la longitud de contexto ni los idiomas soportados en los metadatos consultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language-model (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF, generado con imatrix; niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Los metadatos indican que el modelo es un vision-language model con pipeline image-text-to-text, especializado en el dominio de robotica. El modelo base es worv-ai/WoRV-0-9B y esta variante se obtiene mediante cuantizacion GGUF con imatrix, una tecnica que emplea una matriz de importancia para reducir el error de cuantizacion en las capas mas sensibles.

La variante "Uncensored" se ha producido mediante abliteration sobre el modelo base, es decir, la modificacion de las direcciones de activacion asociadas al rechazo para reducir el comportamiento de negativa a ciertas peticiones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas. La referencia al paper arxiv:2612.47164 en los tags apunta a la publicacion tecnica del modelo original, aunque su contenido no se ha consultado.

## Capacidades

- Generacion de texto a partir de imagenes y texto (image-text-to-text).
- Razonamiento visual aplicado a robotica (percepcion de escenas y descripcion de entorno).
- Conversacion multi-turno (tag "conversational").
- Comportamiento sin filtros de contenido (abliterated), adecuado para casos de uso que requieren respuestas sin rechazo.
- Compatibilidad con endpoints (tag "endpoints_compatible"), pensada para despliegue gestionado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo "thinking" o capacidades de audio: no disponible.

## Casos de uso

- Robotica de manipulado asistida por vision: el modelo puede recibir imagenes de camaras de un brazo robotico y generar instrucciones o descripciones textuales de la escena para planificacion de tareas, aprovechando su orientacion declarada a robotica.
- Etiquetado y descripcion automatica de imagenes en pipelines de datos de robotica: al ser un VLM image-text-to-text, puede generar captions sobre conjuntos de imagenes de entornos industriales o domesticos para construir datasets supervisados.
- Generacion de reportes de inspeccion visual: integrado en una aplicacion que recibe fotos de piezas o instalaciones y produce descripciones tecnicas en texto, sin restricciones de contenido impuestas por el modelo base.
- Sistemas de control conversacional para robots: en combinacion con llama.cpp u Ollama, un asistente que interpreta ordenes del operador con contexto visual en tiempo real sobre un portatil con GPU consumer.
- Prototipado rapido de aplicaciones VLM sin censura en entornos de investigacion: util cuando se necesita evaluar el comportamiento base del modelo sin los sesgos de seguridad del checkpoint original, por ejemplo en estudios de alineacion.
- Despliegue en edge computing: al distribuirse en GGUF con imatrix, es viable ejecutarlo en dispositivos con memoria unificada o GPU consumer, reduciendo costes frente a modelos VLM mas grandes basados en API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha; para un modelo denso de ~8,95B en GGUF, las cuantizaciones tipicas rondan entre ~5 GB (Q4) y ~18 GB (FP16), pero los niveles concretos no se especifican.
- GPU recomendadas: no disponibles. Un modelo de este tamano encaja normalmente en GPUs consumer de gama alta (RTX 4090, RTX 3090) y en GPUs de datacenter (A100, H100) sin problema, aunque no hay datos oficiales.
- Cabe en GPU consumer: probable, pero no confirmado por la informacion proporcionada.
- Opciones de despliegue: formato GGUF, compatible con llama.cpp, Ollama y otros runtimes GGUF; el tag "endpoints_compatible" sugiere soporte para endpoints gestionados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WoRV-0-9B-Uncensored-GGUF | ~8,95B | no disponible | Apache 2.0 | gated en HF | VLM robotico cuantizado, abliterated |
| worv-ai/WoRV-0-9B | no disponible | no disponible | no disponible | HF (base) | Modelo base sin cuantizar |
| Otras alternativas VLM ~9B | no disponible | no disponible | no disponible | no disponible | No identificadas en la informacion consultada |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una variante abliterated, el modelo no dispone de los mecanismos originales de rechazo; puede generar contenido sensible, peligroso o inapropiado en dominios que el modelo base bloqueaba.
- La cuantizacion GGUF con imatrix introduce perdida de precision que puede degradar tareas de vision fina (OCR, conteo, localizacion de objetos).
- La abliteration tambien puede degradar la coherencia general y aumentar la tasa de alucinaciones en comparacion con el modelo base.
- No hay informacion sobre idiomas soportados: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Acceso restringido (gated): su uso requiere aceptar condiciones en Hugging Face, que pueden incluir clausulas adicionales.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda posibles obligaciones del modelo base worv-ai/WoRV-0-9B, cuyos terminos no se han verificado.
- No se han publicado benchmarks ni especificaciones de contexto, latencia o niveles de cuantizacion, lo que dificulta evaluar su idoneidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WoRV-0-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/worv-ai/WoRV-0-9B
- Paper (referencia en tags): arxiv:2612.47164
