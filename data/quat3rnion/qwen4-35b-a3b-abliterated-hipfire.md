# Quat3rnion/Qwen4-35B-A3B-abliterated-HipFire

## Resumen

Qwen4-35B-A3B-abliterated-HipFire es un repositorio reservado por el usuario Quat3rnion para alojar futuras cuantizaciones en formato HipFire del modelo Qwen4-35B-A3B en su variante "abliterated" (con las direcciones de rechazo editadas). En el momento de redactar esta ficha no contiene pesos: la model card indica explicitamente que la conversion a HipFire esta planificada despues de la release Basalt y que la compatibilidad en tiempo de ejecucion no ha sido verificada.

El modelo parte de Qwen/Qwen4-35B-A3B, un checkpoint original de Qwen con arquitectura MoE (35B parametros totales, 3B activos por token, segun la nomenclatura A3B), del que se deriva una edicion en BF16 realizada con la herramienta Model Brewery del propio autor. Esa edicion BF16 (Quat3rnion/Qwen4-35B-A3B-BF16-abliterated) es la fuente prevista de los pesos para esta cuantizacion.

La relevancia de este repositorio es, por tanto, prospectiva: documenta la intencion de publicar una version cuantizada HipFire de un modelo abliterated, pero no ofrece todavia artefactos utilizables. Cualquier evaluacion practica debe dirigirse a los repositorios upstream (BF16 abliterated, GGUF o Strata) mientras este no se materialice.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), segun tags del repositorio; detalles no disponibles |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HipFire (planificado, sin pesos publicados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | HipFire (planificado); no hay pesos disponibles actualmente |

## Arquitectura y entrenamiento

La informacion disponible solo confirma que el modelo subyacente (Qwen/Qwen4-35B-A3B) es un transformer con mezcla de expertos de 35B parametros totales y 3B activos, segun la convencion de nombres de Qwen. No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

La variante abliterated se obtuvo mediante una edicion de pesos en BF16 realizada con la herramienta Model Brewery (github.com/Quat3rnion/model-brewery), que tipicamente identifica y elimina las direcciones de activacion asociadas al rechazo. Esta edicion no es un merge ni una cuantizacion directa de los pesos originales, segun aclara el autor. La cuantizacion HipFire es un paso posterior cuyo proceso concreto no se describe.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque no se documentan capacidades especificas en este repositorio.
- Codigo y matematicas: presumiblemente soportadas por el modelo base, sin verificacion disponible en este repositorio.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Comportamiento "abliterated": se espera una reduccion de los rechazos en comparacion con el checkpoint original, aunque no se aportan metricas de ello.

## Casos de uso

- Evaluacion de tecnicas de abliteration: el modelo permite estudiar como afecta la eliminacion de direcciones de rechazo al comportamiento del modelo base, comparando respuestas frente al checkpoint original de Qwen.
- Investigacion sobre seguridad y alineamiento: util como contraste controlado para medir la degradacion de filtros de seguridad y su impacto en la calidad general.
- Experimentacion con cuantizaciones alternativas: el formato HipFire, una vez publicado, permitiria comparar su relacion tamano/calidad frente a GGUF o Strata del mismo modelo.
- Despliegue en entornos de investigacion con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su uso y modificacion en proyectos academicos o internos.
- Generacion de texto sin restricciones tematicas en contextos creativos controlados: util para escritura de ficcion o guiones donde los filtros del modelo original resultan limitantes, siempre con supervision humana.
- Base para fine-tuning posterior: al estar abliterated, puede servir como punto de partida para ajustes especificos donde el modelo original rechaza dominios legitimos (por ejemplo, analisis de contenido sensible en ciberseguridad o medicina legal).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos publicados ni especificarse el tamano de la cuantizacion HipFire.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible; un modelo MoE de 35B totales con 3B activos podria en principio caber en GPU de consumo si la cuantizacion es agresiva, pero no hay datos que lo confirmen.
- Opciones de despliegue: el autor indica que la compatibilidad en tiempo de ejecucion con HipFire no ha sido verificada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-HipFire | 35B totales / 3B activos | no disponible | Apache 2.0 | Sin pesos publicados |
| Quat3rnion/Qwen4-35B-A3B-BF16-abliterated | 35B totales / 3B activos | no disponible | Apache 2.0 | Pesos BF16 disponibles |
| Quat3rnion/Qwen4-35B-A3B-abliterated-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | Pesos GGUF disponibles |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | Checkpoint original |

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es utilizable para inferencia en su estado actual.
- La model card advierte de que la conversion a HipFire esta pendiente y que la compatibilidad con runtimes no se ha verificado.
- Al ser un modelo abliterated, se espera una reduccion de los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino o inapropiado sin las salvaguardas del modelo original.
- La edicion de pesos puede degradar capacidades generales del modelo base; no se aportan evaluaciones que cuantifiquen esa posible perdida.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Idiomas soportados y comportamiento multilingue: no documentados.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo editado.
- No hay informacion sobre sesgos, limites de contexto ni requisitos de seguridad para produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-HipFire
- Modelo fuente BF16 abliterated: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-BF16-abliterated
- Checkpoint original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release GGUF: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-GGUF
- Release Strata: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-Strata
- Herramienta Model Brewery: https://github.com/Quat3rnion/model-brewery
