# onemira/diar-streaming-sortformer-4spk-v2.1-gguf

## Resumen

Sortformer v2.1 Q8_0 es una distribucion en formato GGUF del modelo NVIDIA Streaming Sortformer 4-speaker v2.1, un sistema de diarizacion de hablantes (speaker diarization) en streaming disenado para identificar hasta cuatro hablantes simultaneos en tiempo real. El artefacto lo publica onemira, que lo utiliza como componente de su pipeline de atribucion automatica de hablantes en su ecosistema de grabadoras de voz con procesamiento local.

El modelo no es una creacion original de onemira: se trata de una conversion local a GGUF del modelo upstream de NVIDIA, congelada y distribuida como bytes inmutables. Segun la model card, la conversion se realizo antes de la publicacion y no se conservo el comando exacto, por lo que el repositorio no reclama una receta de conversion reproducible ni igualdad byte a byte con otros GGUF del indice upstream del runtime.

Con 122.862.212 parametros (unos 123 millones) y un tamano de repositorio de 0,1 GB, es un modelo compacto orientado a inferencia en dispositivo (on-device) mediante el runtime NeMo-Speech.cpp. Su relevancia radica en que permite diarizacion offline sin subida a la nube, lo que encaja en escenarios de privacidad y en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sortformer (streaming speaker diarization); detalles internos no disponibles |
| Parametros totales | 122.862.212 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | no disponible en la informacion del modelo (la model card menciona 99 idiomas para el producto OneMira, no para el modelo) |
| Licencia | nvidia-open-model-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (`sortformer.gguf`, 147.076.352 bytes) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo upstream mas alla de su denominacion como Sortformer, una familia orientada a diarizacion de hablantes en streaming. El artefacto distribuido es una conversion a GGUF Q8_0 del modelo `nvidia/diar_streaming_sortformer_4spk-v2.1`, referenciado en la revision upstream `cd03eee90fbec18297ac31b8c21546e596b7f71c`. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal del artefacto no reside en el entrenamiento, sino en el empaquetado: la conversion a GGUF permite ejecutar el modelo mediante NeMo-Speech.cpp en local, sin dependencia de la nube. La model card es explicita en que no se introduce ningun cambio de pesos ni de cuantizacion respecto al modelo convertido; el repositorio solo congela y distribuye los bytes existentes. El SHA-256 del archivo es `ce0b583e90957f1d753f69ab20bc8ab064653c2838c06b92381cd1c8bc319e97`.

## Capacidades

- Diarizacion de hablantes en streaming en tiempo real, con soporte de hasta cuatro hablantes simultaneos.
- Atribucion automatica de hablantes (Speaker ID) en flujos de audio continuos.
- Ejecucion local en dispositivo tras la descarga inicial del modelo, sin subida obligatoria a la nube.
- Funcionamiento offline, sin limite recurrente de minutos segun la model card.
- Integracion como etapa de pipeline dentro de NeMo-Speech.cpp (GGUF).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni razonamiento multi-paso; el modelo es especifico de diarizacion.

## Casos de uso

- Transcripcion de reuniones con separacion de interlocutores: el modelo identifica hasta cuatro voces en una reunion y permite atribuir cada segmento transcrito a su hablante, ejecutandose localmente para evitar enviar audio a la nube.
- Entrevistas y periodismo: diarizacion en tiempo real de conversaciones entre entrevistador y entrevistado, con conservacion del audio original en el dispositivo.
- Grabacion de voz en hardware dedicado: integracion en grabadoras portatiles (como el dispositivo C1 de OneMira) para etiquetar hablantes sin conectividad.
- Apuntes y actas automaticas: alimentar pipelines de resumen que necesitan saber quien dijo que, con procesamiento posterior en un LLM local.
- Atencion al cliente y call centers con requisitos de privacidad: separacion de voces en llamadas sin subida de audio a servicios externos.
- Investigacion en procesamiento de habla: banco de pruebas para evaluar diarizacion en streaming con un modelo compacto de unos 123 millones de parametros y cuantizacion Q8_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con unos 123 millones de parametros y un archivo de 147 MB en Q8_0, la huella de pesos es de aproximadamente 0,15 GB, a la que hay que sumar el estado del runtime y los buffers de audio.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano reducido del modelo, aunque no se confirma en la documentacion.
- Opciones de despliegue: NeMo-Speech.cpp (runtime indicado en la model card para GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| onemira/diar-streaming-sortformer-4spk-v2.1-gguf | 122.862.212 | no disponible | GGUF (Q8_0) | nvidia-open-model-license | Hugging Face |
| nvidia/diar_streaming_sortformer_4spk-v2.1 | no disponible | no disponible | pesos originales (no disponible) | nvidia-open-model-license | Hugging Face (upstream) |

No se dispone de informacion sobre otros modelos comparables de diarizacion en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo esta limitado a un maximo de cuatro hablantes simultaneos; escenarios con mas voces quedan fuera de su alcance declarado.
- No se documentan sesgos especificos, pero al ser un modelo de audio pueden existir sesgos derivados de los datos de entrenamiento upstream, no detallados.
- Riesgo de confusion entre hablantes con voces similares o en condiciones acusticas adversas; no se aportan tasas de error.
- La model card no garantiza una receta de conversion reproducible ni igualdad byte a byte con otros GGUF del indice upstream del runtime.
- La licencia es la NVIDIA Open Model License, con terminos propios que deben revisarse antes de uso comercial; no es una licencia permisiva generica.
- El modelo no genera texto ni realiza tareas de razonamiento: es exclusivamente un componente de diarizacion.
- El repositorio tiene 0 likes y 805 descargas, lo que sugiere una validacion comunitaria limitada.
- La informacion sobre idiomas y contexto no esta disponible para el modelo, a pesar de que la model card del producto mencione 99 idiomas para el ecosistema OneMira.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemira/diar-streaming-sortformer-4spk-v2.1-gguf
- Modelo upstream: https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2.1
- Licencia: https://huggingface.co/onemira/diar-streaming-sortformer-4spk-v2.1-gguf/blob/main/LICENSE.html
- Producto OneMira C1: https://onemira.com/products/c1
- OneMira C1 en Amazon US: https://www.amazon.com/dp/B0HM6YDLJ4
- Comparativas OneMira: https://onemira.com/compare
- Guia de grabadoras sin suscripcion: https://onemira.com/ai-voice-recorder-without-subscription
- Dataset TCO de OneMira: https://huggingface.co/datasets/onemira/ai-voice-recorder-without-subscription-2026
- OKF Wiki MCP Server: https://github.com/onemira-space/okf-wiki-mcp
- Registro MCP: https://registry.modelcontextprotocol.io/v0.1/servers?search=okf-wiki-mcp
- Validador OKF Markdown: https://www.npmjs.com/package/okf-markdown
- MCP Server Card: https://onemira.com/.well-known/mcp/server-card.json
- Plantillas de actas: https://onemira.com/meeting-minutes-templates
