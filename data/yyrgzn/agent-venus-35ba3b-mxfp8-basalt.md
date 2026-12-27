# yyrgzn/Agent-Venus-35BA3B-MXFP8-Basalt

## Resumen

Agent-Venus-35BA3B-MXFP8-Basalt es un repositorio de pesos alojado en Hugging Face por el usuario yyrgzn, publicado el 27 de diciembre de 2026 y distribuido bajo licencia Apache 2.0. Por el identificador se deduce que se trata de una variante cuantizada en formato MXFP8 (microscaling FP8, estandar de bloques de 32 elementos con escala compartida en formato E8M0) de un modelo denominado Agent-Venus-35BA3B, cuyo sufijo "A3B" sugiere una arquitectura de mezcla de expertos con aproximadamente 35 000 millones de parametros totales y unos 3000 millones de parametros activos por token. El sufijo "Basalt" apunta a un pipeline de cuantizacion o a un recipe concreto aplicado por el autor.

La ficha publica apenas contiene metadatos: no hay descripcion funcional, no se declaran idiomas soportados, no se indica el pipeline de inferencia y el repositorio registra 0 descargas y 0 valoraciones en el momento de la consulta. Esto es coherente con un artefacto recien subido o de uso interno, y condiciona de forma severa cualquier evaluacion tecnica: la mayor parte de los campos de especificaciones y rendimiento no estan disponibles.

Su relevancia potencial reside en el formato MXFP8, que reduce el espacio de pesos a aproximadamente un byte por parametro (unos 35 GB para el modelo completo) manteniendo granularidad de escala por bloque, lo que facilita el despliegue en GPUs con soporte nativo de microscaling FP8 como Blackwell o en GPUs Hopper mediante kernels compatibles. Sin embargo, al no existir model card ni resultados publicados, el modelo debe considerarse experimental hasta que el autor documente la arquitectura base, la procedencia de los pesos y las evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el sufijo A3B sugiere MoE con ~35B totales y ~3B activos, no confirmado) |
| Parametros totales | no disponible (~35 000 millones segun el identificador del repositorio) |
| Parametros activos | no disponible (~3000 millones segun el identificador, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (microscaling FP8, bloques de 32 elementos con escala E8M0); el resto de formatos no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (MXFP8 segun el identificador del repositorio) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card, que se limita a una linea de licencia en frontmatter. El identificador del repositorio permite inferir que el modelo base sigue probablemente un diseno de mezcla de expertos dispersa con alrededor de 35 000 millones de parametros totales y 3000 millones activos por token, y que la variante aqui publicada ha sido cuantizada a MXFP8 mediante un proceso denominado Basalt por el autor. No hay datos sobre la arquitectura exacta de atencion, el uso de atencion lineal o hibrida, ni sobre decodificacion especulativa.

Tampoco existen datos sobre el entrenamiento: numero de tokens, composicion del corpus, fases de preentrenamiento, ajuste supervisado, RLHF o DPO. No se puede confirmar si el modelo base es un entrenamiento propio de yyrgzn o una cuantizacion de pesos de terceros, lo que tiene implicaciones legales y tecnicas relevantes (por ejemplo, la licencia Apache 2.0 declarada en el repositorio cuantizado no anula necesariamente las condiciones de la licencia del modelo original, que no se cita). Cualquier uso en produccion deberia ir precedido de una verificacion directa junto al autor.

## Capacidades

- Generacion de texto: no confirmada documentalmente, pero implicita en un modelo de tipo LLM.
- Razonamiento y codigo: no disponible.
- Matematicas: no disponible.
- Vision: no disponible.
- Soporte de tool calling y function calling: no disponible. El nombre "Agent" sugiere orientacion a agentes, pero no existe ninguna confirmacion en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se ha declarado ningun idioma.
- Modo de razonamiento explicito (etiquetas think) u otras capacidades especiales: no disponible.

## Casos de uso

Dado que no existe documentacion funcional del modelo, los casos de uso siguientes son hipotesis derivadas de su categoria y formato, y deben validarse con evaluaciones propias antes de cualquier despliegue:

- Servicio de inferencia en GPU Blackwell con KV cache de baja precision: el formato MXFP8 esta disenado para entregar matrices en bloques de 32 con escalas de 8 bits, lo que permite multiplicaciones tensor core nativas en hardware que soporta microscaling. Seria adecuado para throughput alto en tareas de chat general siempre que se confirme la calidad de la cuantizacion.
- Pipelines de agentes con recuperacion: si el modelo base incorpora capacidades de tool calling (no confirmadas), su tamano activo de ~3B lo hace viable para orquestar llamadas a herramientas en flujos multi-paso con requisitos de latencia moderados.
- Inferencia en servidores con H100 y vLLM: si existen kernels FP8 compatibles con el layout MXFP8 publicado, el modelo podria servirse con vLLM o TGI aprovechando las unidades de tensor en FP8, aunque no hay informacion sobre la integracion de kernels en el repositorio.
- Evaluacion y replicacion de cuantizaciones: el repositorio es util como objeto de estudio para investigadores interesados en comparar recipes de cuantizacion MXFP8 tipo Basalt frente a variantes INT8 o FP8 per-tensor.
- Despliegue en entornos con memoria depesos limitada: a un byte por parametro, el peso total rondaria los 35 GB, lo que permite cargar el modelo en una sola GPU de 80 GB con margen para el cache de contexto, siempre que la longitud de contexto sea razonable.
- Prototipado interno de modelos MoE ligeros: equipos que quieran integrar un MoE de ~3B activos en tareas de clasificacion de intenciones, extraccion estructurada o enrutado de consultas pueden vender el artefacto como candidato experimental tras validar su calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al no indicarse los parametros totales exactos, la estimacion se basa en los ~35 000 millones inferidos del identificador. En MXFP8 (aproximadamente 1 byte por parametro) el peso ocuparia entorno a 35 GB, mas overhead de escalas y tensores auxiliares, y mas el cache KV (no estimable sin la longitud de contexto y la configuracion de cabezas).
- GPU recomendadas: GPU con soporte nativo de microscaling FP8 como las de arquitectura Blackwell (B200, RTX 5090); en Hopper (H100, H200) el soporte depende de kernels de conversión o de emulacion, no documentados en el repositorio. A100 y GPUs Ampere no tienen tensor cores FP8, por lo que requeririan de cuantizacion o deconversion adicional.
- Encaje en GPU consumer: si el peso ronda 35 GB, no cabe en tarjetas de 16 GB ni 24 GB; si cabria en una GeForce RTX 5090 de 32 GB solo con margen muy ajustado y sin contexto largo, o en configuraciones de 48 GB como las RTX Pro.
- Opciones de despliegue: no documentadas. vLLM, SGLang y TGI son candidatos razonables solo si existen kernels MXFP8 en la version del runtime; llama.cpp y Ollama no soportan MXFP8 nativamente, por lo que se requeriria una reconversion a GGUF de un modelo base que no se ha publicado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos verificables sobre el modelo base ni sobre los pesos originales, por lo que no es posible elaborar una comparativa con cifras. A modo orientativo por categoria y tamano, podrian considerarse alternativas de MoE dispersas de la misma escala (~30-40B totales, ~3B activos), pero no se han obtenido datos de estos modelos en la informacion proporcionada:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-MXFP8-Basalt | no disponible (~35B) | no disponible (~3B) | no disponible | Apache 2.0 | Hugging Face (yyrgzn) |
| Alternativas MoE de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card solo contiene la licencia; no hay descripcion de arquitectura, idiomas, contexto ni evaluacion.
- Procedencia no aclarada: se desconoce si los pesos derivan de otro modelo con licencia distinta; la licencia Apache 2.0 del repositorio no garantiza los derechos sobre el modelo base.
- Riesgo de alucinacion: no cuantificado, pero inherente a un LLM sin evaluacion publicada.
- Sesgos: no disponibles; ningun analisis de sesgo ni de dataset de entrenamiento ha sido publicado.
- Soporte de idiomas: no declarado; no se puede asumir castellano ni ningun otro idioma.
- Cuantizacion MXFP8: las reducciones de precision pueden degradar tareas sensibles a la aritmetica fina (matematicas, codigo) y no se ha publicado ninguna comparativa frente al modelo en precision original.
- Compatibilidad de runtime: puede requerir versiones especificas de kernels CUDA o de motores de inferencia con soporte MXFP8; no se documenta cual.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que aumenta el riesgo de artefacto no validado, con posibles errores en la conversion o en los metadatos.
- Uso en produccion: desaconsejado sin evaluacion propia previa, sin verificacion de la licencia del modelo base y sin confirmacion del autor sobre la integridad de los pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yyrgzn/Agent-Venus-35BA3B-MXFP8-Basalt
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
