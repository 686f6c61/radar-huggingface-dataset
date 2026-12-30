# webmp3/Sakura-Mistral-5-Nano-Concise-Uncensored-GGUF

## Resumen

Sakura-Mistral-5-Nano-Concise-Uncensored-GGUF es una cuantizacion en formato GGUF de un fine-tune comunitario de Mistral-5-Nano-Concise, publicado por el usuario webmp3 el 30 de diciembre de 2026. El modelo parte de detectivevoke/Mistral-5-Nano-Concise, una version afinada para razonar de forma mas breve, y le aplica una edicion de rechazo (abliteracion) procedente de OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored-LoRA, convertida a GGUF por biscet. No es una publicacion oficial de Mistral ni del autor del fine-tune original.

El modelo tiene 98.492.739.727 parametros totales segun los metadatos del Hub y una arquitectura de mezcla de expertos (MoE) con 95B de parametros nominales y unos 7B activos, a juzgar por la nomenclatura A7B del LoRA aplicado. El repositorio pesa 135,1 GB y distribuye tres niveles de cuantizacion (Q2_K, Q3_K y Q4_K_M), todos ellos con la capa de borrador MTP incluida para decodificacion especulativa. Su interes practico radica en que ofrece un MoE grande en GGUF ejecutable con llama.cpp, con un modo de esfuerzo de razonamiento configurable y una reduccion del comportamiento de rechazo, en una fecha muy temprana tras la aparicion del modelo base.

Al tratarse de un lanzamiento con cero descargas y cero likes en el momento de la consulta, no hay evidencia publica de calidad ni de seguridad para estos ficheros concretos. La ficha debe leerse, por tanto, como catalogacion tecnica de un artefacto comunitario sin validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en la familia Mistral-5; el modelo base declara la nomenclatura 95B-A7B |
| Parametros totales | 98.492.739.727 (metadatos del Hub) |
| Parametros activos | Aproximadamente 7B (segun la nomenclatura 95B-A7B); no disponible como cifra oficial |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecucion de la model card; no se documenta el maximo del modelo base |
| Tipos de cuantizacion | Q2_K, Q3_K y Q4_K_M (las tres con capa de borrador MTP incluida) |
| Idiomas soportados | No disponibles (tabla de la ficha del Hub vacia; la model card incluye una traduccion del README al chino, lo que no implica soporte del modelo) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta "other", LICENSE.md incluido sin modificar) |
| Formato de pesos | GGUF (multi-parte en Q3_K y Q4_K_M) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos derivada de Mistral-5, en la estela de NemoChonk, con 98.492.739.727 parametros totales registrados en el Hub y una nomenclatura 95B-A7B que sugiere unos 7.000 millones de parametros activos por token. Los ficheros GGUF incluyen la capa de borrador MTP (multi-token prediction), que permite decodificacion especulativa dentro de llama.cpp; no incluyen proyector de vision, por lo que este artefacto es exclusivamente de texto, aunque puede llamar a servidores multimodales por API. La cuantizacion se genero con la tecnica de imatrix, segun los tags del repositorio.

El entrenamiento se reparte en tres capas de origen distinto. Primero, el modelo base Mistral-5; segundo, el fine-tune detectivevoke/Mistral-5-Nano-Concise, orientado a reducir la verbosidad de razonamiento ("thinks much less"); y tercero, una edicion de rechazo aplicada con el LoRA OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored-LoRA, convertido a GGUF por biscet. El autor de los ficheros indica que el mismo ajuste de rechazo en otra de sus cuantizaciones (IQ3_XXS de FocusCoder-Nano-95B-A7B) paso de 15 rechazos a 0 en 16 prompts sensibles, pero que el modelado de calidad empeoro: de 5 a 4 tareas de programacion resueltas sobre 5. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO para este artefacto.

## Capacidades

- Generacion de texto conversacional en modo chat, con la plantilla Jinja indicada en el ejemplo de ejecucion (`--jinja`).
- Razonamiento configurable mediante los niveles `low`, `high` (por defecto) y `max` de esfuerzo de razonamiento.
- Decodificacion especulativa habilitada por la capa MTP integrada en cada fichero.
- Reduccion significativa del comportamiento de rechazo, con la salvedad de que esta edicion no se ha medido sobre los propios ficheros.
- Preset de muestreo recomendado por el autor: `--temp 1.0 --top-p 1.0 --min-p 0.005`.
- Compatibilidad declarada con llama.cpp (compilaciones del 18 de diciembre de 2026 o posteriores) y con endpoints compatibles.
- Capacidad de ejecucion hibrida GPU/CPU mediante `--n-cpu-moe`, que mantiene los expertos en memoria RAM del sistema.
- Capacidades de codigo y matematicas: no documentadas para estos ficheros; la referencia del autor sobre una cuantizacion hermana menciona tareas de programacion con degradacion de 5 a 4 sobre 5.

## Casos de uso

- Prototipado local de un MoE de gran tamano: cargando el Q2_K o Q3_K en una GPU de 48 GB o repartiendo expertos con `--n-cpu-moe`, el investigador puede experimentar con un modelo de casi 98.500 millones de parametros sin infraestructura de servidor dedicado.
- Asistencia conversacional con razonamiento breve: el fine-tune Concise esta pensado para respuestas cortas; el nivel `low` de esfuerzo reduce tokens generados y por tanto coste y latencia en turnos de chat.
- Evaluacion de seguridad y red teaming: con los rechazos reducidos, es un sujeto de estudio util para medir tasas de cumplimiento en prompts sensibles y calibrar filtros externos, siempre bajo politica de uso aceptable.
- Investigacion sobre abliteracion y edicion de rechazo: permite replicar la comparacion entre el modelo original y la variante editada descrita en la model card (16 prompts sensibles, 5 tareas de codigo).
- Inferencia en PCs con memoria unificada: al soportar el reparto de expertos en RAM del sistema, encaja en equipos con memoria unificada amplia, aunque no en portatiles de consumo general.
- Banco de pruebas de decodificacion especulativa: la capa MTP incluida permite medir ganancias de throughput en llama.cpp frente a ficheros sin borrador.
- Servicio de generacion de codigo sin restricciones (solo con revision humana): la model card reporta 4 de 5 tareas de programacion en una cuantizacion hermana; no se debe usar en pipelines de CI/CD sin validacion automatica y humana, dado que el propio autor avisa de contenido erroneo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para estos ficheros en la informacion disponible. La model card adjunta graficos de benchmarks del modelo original (detectivevoke) y una tabla comparativa de cuantizaciones del autor, pero advierte explicitamente de que corresponden a sus ficheros sin modificar, no a esta edicion. Las unicas cifras relativas son las del ajuste de rechazo en la cuantizacion hermana: 0 rechazos frente a 15 del modelo sin editar sobre 16 prompts sensibles, y 4 de 5 tareas de codigo frente a 5 de 5.

## Requisitos de hardware

- Peso de los ficheros: Q2_K 36,2 GB (33,7 GiB en pesos), Q3_K 45,7 GB en dos partes (42,6 GiB), Q4_K_M 53,2 GB en dos partes (49,6 GiB).
- Q2_K y Q3_K caben en una GPU de 48 GB: quedan aproximadamente 14,3 GiB y 5,4 GiB respectivamente para contexto y cache KV.
- Q4_K_M no cabe en una unica GPU de 48 GB.
- Con `--n-cpu-moe`, los expertos pueden permanecer en RAM del sistema; tambien son viables equipos con memoria unificada.
- No se indica soporte para tarjetas de consumo como RTX 4090 (24 GB): ningun nivel de cuantizacion publicado entra completo en ella.
- Despliegue: llama.cpp (llama-server) con compilaciones del 18 de diciembre de 2026 o posteriores; el repositorio se etiqueta como compatible con endpoints.
- Latencia y throughput: no disponibles. No hay mediciones publicadas; la unica expectativa documentada es el ahorro de tokens por el modo conciso y por la decodificacion especulativa MTP.
- Todos los calculos de ajuste en VRAM son teoricos, procedentes del tamano de fichero, y no se han probado en las tarjetas citadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura-Mistral-5-Nano-Concise-Uncensored-GGUF (esta ficha) | 98,49B totales, ~7B activos | 32.768 tokens en el ejemplo | No medido en estos ficheros | mistral-5-ecosystem-open-weight-license | GGUF Q2_K, Q3_K, Q4_K_M |
| detectivevoke/Mistral-5-Nano-Concise (base) | Misma arquitectura | No disponible | Graficos del autor en la model card | Licencia Mistral 5 | GGUF propios del autor |
| detectivevoke/Mistral-5-Nano-Concise-GGUF | Misma arquitectura | No disponible | Comparativa de cuantizaciones del autor | Licencia Mistral 5 | GGUF |
| webmp3/Sakura-FocusCoder-Nano-95B-A7B-Uncensored-GGUF | 95B-A7B | No disponible | 0/16 rechazos; 4/5 tareas de codigo | No disponible | IQ3_XXS |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored-LoRA | LoRA adaptativo | No aplica | No disponible | No disponible | Adaptador LoRA |

No se dispone de cifras comparativas con alternativas de otras familias (por ejemplo, modelos densos o MoE de alrededor de 70B con cuantizacion GGUF), por lo que la comparativa se limita al ecosistema Mistral-5 y a los artefactos directamente emparentados.

## Limitaciones y advertencias

- Artefacto comunitario no oficial: ni Mistral ni detectivevoke lo respaldan; los autores de la licencia no han revisado esta cuantizacion.
- La model card declara que ni los rechazos ni la calidad se han medido en estos ficheros concretos; las cifras citadas provienen de otra cuantizacion.
- La edicion de rechazo puede generar contenido danino o incorrecto; la responsabilidad de uso recae en quien despliega el modelo.
- Degradacion observada de capacidades: en la cuantizacion hermana, la resolucion de tareas de codigo bajo de 5/5 a 4/5.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones de fidelidad factual ni de tasas de rechazo en este repositorio.
- Idiomas no documentados; la presencia de un README en chino no acredita competencia multilingue del modelo.
- El contexto maximo no esta documentado; los 32.768 tokens proceden solo del comando de ejemplo, y el modo Q3_K deja apenas 5,4 GiB libres en 48 GB para cache KV, lo que limita la ventana real en esa configuracion.
- Sin proyector de vision: no admite entrada de imagenes; solo texto.
- Requiere builds muy recientes de llama.cpp (18 de diciembre de 2026 o posteriores), lo que reduce la portabilidad con herramientas de terceros.
- Licencia "other" (mistral-5-ecosystem-open-weight-license): las restricciones de uso comercial, atribucion y redistribucion son las de esa licencia y debe leerse LICENSE.md antes de cualquier despliegue productivo.
- Repositorio con 0 descargas y 0 likes: sin senales de comunidad ni de mantenimiento posterior.

## Enlaces

- Hugging Face: https://huggingface.co/webmp3/Sakura-Mistral-5-Nano-Concise-Uncensored-GGUF
- Modelo base: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Cuantizaciones del autor del fine-tune: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise-GGUF
- LoRA de edicion de rechazo: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored-LoRA
- Conversion a GGUF del LoRA: https://huggingface.co/biscet/Mistral-5-Nano-95B-A7B-ABLITERATED-LoRA
- Cuantizacion hermana de referencia: https://huggingface.co/webmp3/Sakura-FocusCoder-Nano-95B-A7B-Uncensored-GGUF
- Licencia: LICENSE.md incluido en el repositorio (mistral-5-ecosystem-open-weight-license)
- Papers, blogs y demos: no disponibles en la informacion proporcionada.
