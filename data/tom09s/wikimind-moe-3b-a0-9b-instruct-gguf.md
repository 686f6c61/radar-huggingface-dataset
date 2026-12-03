# Tom09S/wikimind-moe-3B-A0.9B-instruct-GGUF

## Resumen

wikimind-moe-3B-A0.9B-instruct-GGUF es la distribucion en formato GGUF del modelo wikimind-moe-3B-A0.9B-instruct, un modelo de conversacion en frances de tipo Mixture-of-Experts con aproximadamente 3.000 millones de parametros totales y unos 900 millones activos por token. Lo desarrolla Tom09S, un autor independiente, y esta pensado para generar texto conversacional en frances (con soporte secundario de ingles) en entornos con recursos limitados.

El modelo parte de la arquitectura qwen3_moe, segun las etiquetas de la model card, y se distribuye bajo licencia Apache 2.0. El repositorio contiene unicamente pesos cuantizados generados con `llama-quantize` a partir de una referencia F16, lo que lo hace directamente consumible por llama.cpp y herramientas compatibles. El peso del repositorio es de 16,0 GB en total, aunque cada archivo individual ocupa entre 1,1 GB (Q2_K) y 6 GB (F16).

Su relevancia practica esta en el nicho: un MoE pequeno, con licencia permisiva y orientado al frances, que puede ejecutarse en hardware de consumo. No es un modelo de proposito general de gran escala, sino una opcion ligera para chat en frances con despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (etiqueta `qwen3_moe` en la model card) |
| Parametros totales | 2.974.507.008 (aprox. 3B) |
| Parametros activos | aprox. 0,9B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generados con `llama-quantize` desde F16) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como Mixture-of-Experts con la etiqueta `qwen3_moe`, es decir, un transformer con capas de mezcla de expertos en las que solo una fraccion de los parametros se activa por token (aproximadamente 0,9B de los 2,97B totales). Esta configuracion reduce el coste computacional por token frente a un modelo denso del mismo tamano total, a costa de un mayor consumo de memoria al mantener todos los expertos en RAM o VRAM.

Los detalles de entrenamiento no estan disponibles en la informacion proporcionada: no se indica el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. La model card del repositorio GGUF remite explicitamente a la ficha del modelo original (wikimind-moe-3B-A0.9B-instruct) para esa informacion. Lo unico documentado en este repositorio es el proceso de cuantizacion: todos los archivos se generan desde F16 con `llama-quantize`.

## Capacidades

- Generacion de texto conversacional en frances, con soporte de ingles segun los metadatos del modelo.
- Formato de chat basado en turnos con etiquetas de rol (`Système`, `Utilisateur`, `Assistant`) y terminador `<|endoftext|>`.
- Rol de sistema opcional para definir el comportamiento del asistente.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues limitadas a fr y en segun los metadatos.

## Casos de uso

- Asistente conversacional local en frances: el modelo puede mantener dialogos multi-turno usando el formato de roles documentado y ejecutarse con llama.cpp en equipos sin GPU dedicada, gracias a su version Q4_K_M de 1,9 GB.
- Prototipado de chatbots para aplicaciones francesas: con licencia Apache 2.0 y pesos GGUF, permite integrar un chat funcional en demos y pruebas de concepto sin coste de licencia ni dependencia de APIs externas.
- Generacion de respuestas en entornos con recursos muy limitados: la cuantizacion Q2_K (1,1 GB) permite desplegar el modelo en dispositivos de baja memoria, aceptando la perdida de calidad que el propio autor advierte.
- Educacion y experimentacion con arquitecturas MoE: al ser un MoE pequeno y abierto, sirve para estudiar el comportamiento de modelos con expertos y comparar cuantizaciones sobre el mismo modelo base.
- Traduccion y asistencia bilingue fr-en de baja exigencia: el soporte de ambos idiomas permite tareas sencillas de reformulacion o borradores entre frances e ingles.
- Filtrado y clasificacion de texto en frances: con prompts de rol de sistema se pueden construir clasificadores ligeros o generadores de etiquetas para pequenos volumenes de datos.
- Generacion de texto offline en aplicaciones de escritorio: la disponibilidad en GGUF y la compatibilidad con llama.cpp permiten empaquetar el modelo dentro de aplicaciones locales sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: F16 requiere unos 6 GB; Q8_0 unos 3,3 GB; Q6_K unos 2,5 GB; Q4_K_M unos 1,9 GB; Q3_K_M unos 1,5 GB; Q2_K unos 1,1 GB.
- Al ser un MoE, el modelo necesita cargar en memoria los parametros totales (todos los expertos), no solo los activos, por lo que los tamanos de archivo anteriores son la referencia realista de memoria.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, las cuantizaciones Q4_K_M y Q6_K caben en GPUs de consumo con 4-8 GB de VRAM; F16 requiere al menos 8 GB.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M o inferiores para tarjetas con 4 GB o mas; Q8_0 y F16 necesitan 4-8 GB o mas.
- Opciones de despliegue: llama.cpp (referencia explicita de la model card, con `llama-cli`), y cualquier runtime compatible con GGUF; no se documentan otras opciones como vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| wikimind-moe-3B-A0.9B-instruct-GGUF | 2,97B totales / 0,9B activos | no disponible | Apache 2.0 | GGUF | MoE orientado a frances |
| Qwen3 MoE (variantes pequenas) | segun variante | no disponible | segun variante | safetensors/GGUF | Arquitectura de referencia del modelo |
| Modelos densos de ~3B en GGUF | aprox. 3B | no disponible | variable | GGUF | Mayor coste por token que un MoE equivalente |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- El autor advierte que la calidad baja de forma notable por debajo de Q4; Q3_K_M y Q2_K presentan perdida visible de calidad y Q2_K esta pensado solo para pruebas.
- El soporte de idiomas se limita a frances e ingles; el rendimiento en castellano no esta documentado.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad, lo que dificulta valorar riesgos de alucinacion y sesgo en produccion.
- La longitud de contexto no esta documentada, por lo que no se puede garantizar el manejo de conversaciones o documentos largos.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de documentacion sobre el dataset de entrenamiento impide verificar la procedencia de los datos.
- Es un modelo de autor independiente con muy poca traccion (1 like, 1600 descargas en el momento de la consulta), sin garantias de mantenimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Tom09S/wikimind-moe-3B-A0.9B-instruct-GGUF
- Modelo base: https://huggingface.co/Tom09S/wikimind-moe-3B-A0.9B-instruct
