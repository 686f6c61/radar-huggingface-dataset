# petra312/Gemma-4-Dark-Gemistry-31B-heretic

## Resumen

Gemma-4-Dark-Gemistry-31B-heretic es un modelo de lenguaje de 31.000 millones de parametros derivado de Nimbz/Gemma-4-Dark-Gemistry-31B mediante un proceso de "decensoring" o abliteration llevado a cabo con la herramienta Heretic v2.1.0. El autor, petra312, publica esta variante con el objetivo de eliminar los mecanismos de rechazo del modelo original, orientandolo a generacion creativa, roleplay y conversaciones sin filtros. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que documenta una tecnica concreta de ablacion de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) aplicada sobre las capas 6 a 55 de un transformer de 31B, con parametros de peso publicados y un protocolo reproducible. Esto permite evaluar el compromiso entre supresion de rechazos (de 91/100 a 6/100) y deriva de comportamiento medida como divergencia KL (0.1796). Es un caso de estudio util para investigadores interesados en modificacion de pesos, seguridad de modelos y evaluacion de alineacion.

El modelo hereda la arquitectura base de la familia Gemma-4, aunque la model card no detalla la configuracion exacta (numero de capas, dimensiones, atencion). El repositorio ocupa 0,5 GB, lo que sugiere que los pesos se almacenan en un formato comprimido o cuantizado, no en precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma-4); detalles internos no disponibles |
| Parametros totales | 31B (segun nombre del modelo) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Nimbz/Gemma-4-Dark-Gemistry-31B |
| Metodo de modificacion | Heretic v2.1.0 (Arbitrary-Rank Ablation) |
| Tamano del repositorio | 0,5 GB |
| Descargas | 0 |
| Likes | 0 |
| Fecha de creacion | 2026-12-23 |
| Fecha de actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

El modelo es un merge de la familia Gemma-4 de 31B, segun las etiquetas del repositorio (merge, mergekit, gemma-4, 31B). Sobre ese modelo base, el autor aplico una ablacion de rangos arbitrarios (ARA) mediante Heretic v2.1.0, una tecnica que modifica los pesos de las capas intermedias para suprimir comportamientos de rechazo sin reentrenar. Los parametros publicados de la ablacion son: start_layer_index = 6, end_layer_index = 55, preserve_good_behavior_weight = 0.3310, steer_bad_behavior_weight = 0.0001, overcorrect_relative_weight = 0.9792 y neighbor_count = 5.

El proceso es reproducible: el repositorio incluye un directorio `reproduce` con un README que documenta los pasos. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo fases de RLHF o DPO en el modelo base. La model card no detalla innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto creativo: orientado explicitamente a creative writing y roleplay segun las etiquetas del repositorio.
- Conversacion multi-turno: etiquetado como conversational.
- Contenido sin filtros: el proceso de abliteration reduce los rechazos de 91/100 a 6/100 segun la metrica publicada, lo que permite respuestas a peticiones que el modelo base rechazaria.
- Razonamiento y codigo: no se documentan capacidades especificas en la model card; al derivar de Gemma-4, es razonable esperar capacidades generales de la familia, pero no hay datos verificables en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Roleplay y ficcion interactiva: el modelo esta etiquetado como roleplay y creative writing, y la supresion de rechazos permite mantener personajes y tramas sin interrupciones por filtros de contenido. Es adecuado para proyectos de narrativa interactiva donde el control editorial lo ejerce el usuario.
- Generacion de narrativa adulta o NSFW: las etiquetas nsfw y uncensored indican que el modelo puede producir contenido para audiencias adultas, util en plataformas con verificacion de edad y moderacion propia.
- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio reproducible de ablacion de pesos, con parametros ARA publicados y metricas de rechazo y divergencia KL, para analizar el compromiso entre utilidad y seguridad.
- Evaluacion de tecnicas de decensoring: investigadores pueden comparar el comportamiento de este modelo frente al base Nimbz/Gemma-4-Dark-Gemistry-31B usando las metricas publicadas (6/100 vs 91/100 rechazos, KL 0.1796) como referencia.
- Desarrollo de personajes conversacionales: la combinacion de conversational y roleplay lo hace apto para bots de personaje en entornos controlados donde se requiere persistencia de caracter y ausencia de rechazos.
- Experimentacion con merges y modificacion de pesos: el repositorio incluye el directorio `reproduce`, lo que permite replicar el proceso y adaptarlo a otros modelos base de la familia Gemma-4.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (Nimbz/Gemma-4-Dark-Gemistry-31B) |
|---|---|---|
| Rechazos (Refusals) | 6/100 | 91/100 |
| Divergencia KL | 0.1796 | 0 (por definicion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas son las de rechazo y divergencia KL frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de 31B, la inferencia en precision completa requeriria del orden de 60-70 GB de VRAM, y en cuantizacion de 4 bits del orden de 18-20 GB, pero estos calculos no estan confirmados por la model card.
- GPU recomendadas: no disponible. Por tamano, cabria esperar despliegue en A100 80GB, H100, o configuraciones multi-GPU consumer, pero no hay datos del autor.
- Cabe en consumer GPU: no disponible. El repositorio ocupa 0,5 GB, lo que sugiere pesos comprimidos o cuantizados, pero no se especifica el formato de cuantizacion ni el requisito real de memoria.
- Opciones de despliegue: no disponible. Al ser safetensors, es compatible en principio con vLLM, TGI y transformers, pero no se documenta soporte verificado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| petra312/Gemma-4-Dark-Gemistry-31B-heretic | 31B | No disponible | 6/100 | Apache 2.0 | Hugging Face |
| Nimbz/Gemma-4-Dark-Gemistry-31B | 31B | No disponible | 91/100 | No disponible | Hugging Face |
| Gemma-4 (familia base) | 31B (segun nombre) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (por ejemplo, otros modelos abliterated de 30B) mas alla del modelo base del que deriva.

## Limitaciones y advertencias

- Contenido no apto para todas las audiencias: el repositorio incluye la etiqueta not-for-all-audiences y nsfw; no debe desplegarse en entornos sin moderacion o verificacion de edad.
- Supresion de rechazos: la reduccion de 91/100 a 6/100 implica que el modelo puede generar contenido que el base rechazaria, incluyendo material sensible; requiere politicas de uso claras y supervision humana.
- Divergencia KL de 0.1796: indica una deriva medible respecto al modelo base; puede afectar a la coherencia o a capacidades no evaluadas en la model card.
- Riesgo de alucinacion: no se documenta evaluacion de factualidad; al ser un modelo orientado a ficcion y roleplay, no es adecuado para tareas que requieran precision factual sin verificacion.
- Idiomas: no se especifican idiomas soportados; no hay garantia de rendimiento multilingue.
- Contexto: no se documenta la longitud de contexto; no se puede asumir soporte de ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido generado y el uso en productos deben cumplir con la legislacion aplicable y las politicas de la plataforma de despliegue.
- Reproducibilidad: el autor afirma que el modelo es reproducible mediante el directorio `reproduce`, pero no se ha verificado externamente.
- Sin datos de benchmarks estandar: no hay evidencia publicada de rendimiento en tareas de razonamiento, codigo o matematicas.

## Enlaces

- Hugging Face: https://huggingface.co/petra312/Gemma-4-Dark-Gemistry-31B-heretic
- Modelo base: https://huggingface.co/Nimbz/Gemma-4-Dark-Gemistry-31B
- Heretic: https://heretic-project.org
- Directorio de reproduccion: https://huggingface.co/petra312/Gemma-4-Dark-Gemistry-31B-heretic/tree/main/reproduce
