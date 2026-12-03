# Samarvir/qwen3.8-27b-slack-rewriter-v4

## Resumen

SV-01 Editor v4 es un ajuste fino (finetune) del modelo Qwen3.8-27B de Alibaba, desarrollado por el usuario independiente Samarvir y publicado bajo licencia Apache 2.0. Su proposito es actuar como editor de prosa de no ficcion: reescribe documentos para eliminar los llamados "tells de IA" (muletillas de encuadre como "esto importa" o "no es solo X, es Y", abuso de guiones largos, parrafos de calentamiento), corrige gramatica de forma quirurgica y reestructura textos moviendo la idea principal al principio. El modelo se distribuye en bfloat16 nativo, sin cuantizar, con 27.781 millones de parametros y un repositorio de 55,6 GB.

El modelo aborda un problema concreto: los LLM de frontera, al editar texto real de trabajo, introducen un estilo reconocible como artificial, mientras que herramientas de gramatica dedicadas como CoEdIT-XL corrigen bien pero fallan en reescrituras estructurales. SV-01 Editor v4 busca cubrir ambos frentes en un unico modelo de 27B, con modos de operacion diferenciados (reescritura y correccion) y un mecanismo de borrador interno de unas 30 palabras mediante etiquetas think.

Es relevante porque combina un modelo base grande y abierto con un entrenamiento especifico de edicion (GSPO, DPO y una tecnica denominada RL-XAR segun las etiquetas de la model card) y porque publica resultados en conjuntos de evaluacion de edicion de texto (JFLEG, IteraTeR-Doc, CoEdIT, ASSET), un nicho poco cubierto por los modelos generalistas. El unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5/Qwen3, segun etiquetas) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos nativos en bfloat16; no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (18 shards, 1.199 tensores) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer decoder-only de 27.781 millones de parametros, y se distribuye como finetune completo en bfloat16 nativo, sin cuantizacion, en 18 ficheros safetensors con 1.199 tensores y cero valores NaN o Inf verificados. La model card menciona un modo de razonamiento interno con etiquetas think que genera borradores editoriales de aproximadamente 30 palabras y que, segun el autor, no produce bucles sin cerrar.

El entrenamiento combina varias tecnicas segun las etiquetas declaradas: GSPO (Group Sequence Policy Optimization), DPO (Direct Preference Optimization) y una tecnica referida como RL-XAR. El autor indica que el modelo se entreno sobre prosa humana genuina anterior a 2023, con el objetivo de reproducir densidad lexica natural (MTLD cercano a 92) en lugar de la densidad inflada de los LLM (130-155). No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni los detalles del pipeline de RLHF mas alla de las siglas citadas.

## Capacidades

- Edicion y reescritura de prosa de no ficcion: reestructura documentos, eleva la idea principal al inicio y elimina parrafos de calentamiento.
- Correccion quirurgica (modo Proofread): corrige gramatica y fluidez preservando literalmente el resto del texto.
- Eliminacion de "tells de IA": muletillas de encuadre, guiones largos excesivos y vocabulario inflado.
- Simplificacion de texto: reduce el grado de legibilidad (objetivo Hemingway grade 2 en la evaluacion ASSET).
- Neutralizacion de lenguaje y parafrasis, evaluadas en el conjunto CoEdIT.
- Edicion iterativa de documentos, evaluada en IteraTeR-Doc.
- Razonamiento interno breve mediante etiquetas think (borradores de unas 30 palabras).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Multilingue: solo ingles declarado.
- Vision / audio: las etiquetas incluyen image-text-to-text, pero la model card no documenta capacidades multimodales; tratar como no disponible.

## Casos de uso

- Edicion de memorandos internos y documentos de decision: el modelo eleva la conclusion al primer parrafo y conserva cifras, fechas y detalles tecnicos (1.000 de recall de hechos declarado), lo que encaja en comunicaciones de ingenieria donde la decision debe ir delante.
- Correccion en pipelines de documentacion: el modo Proofread corrige solo los errores gramaticales y mantiene el resto del texto palabra por palabra, util para revisar documentacion tecnica sin alterar terminologia.
- Limpieza de borradores generados por otros LLM: elimina muletillas de encuadre y reduce la densidad lexica inflada, adecuado para equipos que usan IA como primer borrador y necesitan un texto final con estilo humano.
- Simplificacion de textos para audiencias no tecnicas: reduce el grado de legibilidad hasta niveles de secundaria, util para guias de usuario, resumenes ejecutivos o material de formacion.
- Reescritura de mensajes en herramientas de comunicacion (el nombre del modelo alude a Slack): convierte mensajes largos y enterrados en comunicaciones directas con la accion al principio.
- Neutralizacion de lenguaje en contenido editorial: el conjunto CoEdIT incluye la tarea de neutralizar sesgos de redaccion, aplicable a revision de estilo en publicaciones.
- Revision de articulos de no ficcion antes de publicacion: combina correccion gramatical y reescritura estructural en un solo paso, reduciendo la dependencia de varias herramientas.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Conjunto | Metrica | Valor |
|---|---|---|---|
| Edicion y correccion de no ficcion | JFLEG | GLEU | 61,14 |
| Edicion y correccion de no ficcion | JFLEG | SARI | 66,52 |
| Edicion iterativa de documentos | IteraTeR-Doc | SARI | 44,70 |
| Edicion iterativa de documentos | IteraTeR-Doc | ROUGE-L | 76,50 |
| Edicion multitarea (GEC / neutralizar / parafrasear) | CoEdIT | SARI | 63,61 |
| Edicion multitarea (neutralizar) | CoEdIT (WNC) | SARI | 67,08 |
| Edicion multitarea | CoEdIT | ROUGE-L | 76,61 |
| Simplificacion de texto | ASSET | SARI | 40,19 |
| Simplificacion de texto | ASSET | FKGL | 4,8 |

El autor compara ademas con CoEdIT-XL (JFLEG 58,72) y Qwen3.8-27B Base (JFLEG 59,95), y declara una ventaja de +12,44 SARI sobre CoEdIT-XL y +13,57 sobre el modelo base en IteraTeR-Doc. Estos datos comparativos provienen de la model card y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere GPUs de 80 GB para contexto amplio.
- GPUs recomendadas: A100 80 GB, H100 80 GB o H200 para despliegue en bfloat16; multiples GPUs para lotes grandes o contexto largo.
- Cabe en GPU de consumo: no en bfloat16. Solo seria viable en GPUs de 24 GB con cuantizacion (por ejemplo, 4 bits), que el autor no documenta ni valida.
- Opciones de despliegue: transformers (libreria declarada), vLLM (etiqueta explicita) y, en general, cualquier stack compatible con safetensors bfloat16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JFLEG (GLEU / SARI) | IteraTeR-Doc (SARI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SV-01 Editor v4 | 27,78B | no disponible | 61,14 / 66,52 | 44,70 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B Base | 27,78B | no disponible | 59,95 / no disponible | 31,13 (derivado) | segun modelo base | Hugging Face |
| CoEdIT-XL (Grammarly) | no disponible | no disponible | 58,72 / no disponible | 32,26 (derivado) | no disponible | no disponible |
| Altworld/Hemmingway-1 | no disponible | no disponible | no disponible | 38,39 (derivado) | no disponible | Hugging Face |

Los valores de IteraTeR-Doc de los modelos comparados se derivan de las diferencias declaradas por el autor en la model card, no de mediciones independientes. El resto de datos de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- Los benchmarks son autodeclarados y no verificados; las comparaciones con CoEdIT-XL y Hemmingway-1 provienen del propio autor.
- Riesgo de alucinacion en reescrituras: aunque el autor declara 1.000 de recall de hechos, toda reescritura generativa puede alterar matices; conviene revisar cifras y nombres propios.
- El modo de reescritura puede eliminar contenido que el autor considera relleno pero que el usuario queria conservar; el modo Proofread es el adecuado cuando se requiere preservacion literal.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B puede tener condiciones adicionales que deben revisarse.
- Pesos en bfloat16 sin cuantizaciones oficiales: el despliegue en hardware de consumo no esta soportado ni validado.
- El modelo esta especializado en edicion; no debe usarse como modelo generalista de razonamiento, codigo o matematicas.
- Las etiquetas incluyen image-text-to-text, pero no hay documentacion de capacidades de vision; no asumir soporte multimodal.
- Modelo con muy poca adopcion (182 descargas, 1 like en el momento de la consulta): no hay validacion de la comunidad ni reportes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Samarvir/qwen3.8-27b-slack-rewriter-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Demo web: https://samarvir1996--sv-01-editor-web-app.us-east.modal.run
- Codigo de entrenamiento y evaluacion: https://github.com/samsam32118/reWritingModel
- Paper referenciado en las etiquetas: arxiv:2611.21885 (no verificado en la informacion disponible)
