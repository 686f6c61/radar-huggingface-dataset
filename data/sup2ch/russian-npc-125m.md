# sup2ch/russian-npc-125m

## Resumen

Russian NPC Voice 125M es un modelo de lenguaje en ruso desarrollado por el usuario sup2ch, afinado a partir de ai-forever/rugpt3small_based_on_gpt2 (la familia RuGPT-3 Small de Sber). No es un modelo conversacional generalista, sino un componente especializado para IA de videojuegos: actúa como un ranker de texto local que selecciona una réplica corta de NPC entre las variantes propuestas por el guionista y le añade hechos actualizados del estado del juego. El modelo está pensado para ejecutarse en CPU, sin GPU, lo que lo hace atractivo para motores de juego y prototipos con presupuesto de cómputo limitado.

El repositorio documenta un ecosistema de herramientas alrededor del modelo: comandos como `npc.incremental_context_voice`, `npc.fit_context_voice` y `npc.release_worker`, con flags como `--kind-local`, `--cadence`, `--keep-from` y `--choices` para aplicar correcciones editoriales del guionista sobre el estilo de habla del personaje sin reentrenar desde cero. La model card describe métricas de precisión sobre paneles ciegos y tiempos de ejecución en CPU, lo que sugiere un uso orientado a producción en juegos de estrategia y rol (Widelands, Wesnoth, Flare, A New Order).

El modelo tiene 125M parámetros, licencia no especificada, idioma único ruso y un tamaño de repositorio de 0,1 GB. Su relevancia actual radica en la tendencia de IA local para videojuegos: sistemas pequeños, deterministas y editables que corren en el hardware del jugador en lugar de depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2), base RuGPT-3 Small |
| Parametros totales | 125M (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ruso (ru) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en ai-forever/rugpt3small_based_on_gpt2, un transformer decoder-only de tipo GPT-2 con aproximadamente 125M de parámetros preentrenado en ruso. Sobre esa base, sup2ch ha realizado un afinado específico para la tarea de selección de réplicas de NPC: el modelo funciona como ranker que elige entre variantes de diálogo propuestas por el guionista y adjunta hechos del estado del juego. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica documentada no está en la arquitectura del transformer, sino en la capa de herramientas de edición incremental: los flags `--kind-local` (transferencia de elecciones editoriales restringida a un tipo de réplica mediante una delta Ridge decorrelacionada con `LOCAL_CHOICE_WEIGHT = 0.50` y `LOCAL_RIDGE = 1.0`), `--cadence` (marca de punto dentro del inicio de la réplica) y `--keep-from` (conservación de comparaciones memorizadas al actualizar el guion). El sistema permite aplicar correcciones del autor sobre un conjunto de pesos ya entrenado sin revalidar diccionarios de pesos inalterados, lo que según la model card produce aceleraciones de hasta 3,12× en escenarios sintéticos de 1536 líneas.

## Capacidades

- Generación de texto en ruso orientada a diálogo de personajes no jugadores.
- Ranking de réplicas: selecciona una respuesta entre las variantes proporcionadas por el guionista.
- Inyección de hechos del juego: adjunta identificadores de hechos (`fact_ids`) y texto actualizado al estado del juego.
- Edición incremental de estilo de voz por tipo de réplica (`--kind-local`), por estado (`--choices`) y por cadencia (`--cadence`).
- Ejecución en CPU sin GPU, con tiempos de decenas de milisegundos por operación.
- Soporte de previsualización de cambios (`--preview`, `--scenes`) con informe JSON sin escribir el conjunto de pesos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Diálogo de NPC en juegos de estrategia por turnos: el modelo selecciona la réplica adecuada entre las variantes del guionista y añade hechos del estado de la partida (recursos, alianzas, bajas), integrándose en el bucle de juego sin GPU dedicada.
- Prototipado rápido de personajes: un diseñador escribe varias opciones de respuesta y el modelo elige la más coherente con la personalidad, acelerando la iteración sobre guiones.
- Localización de contenido ruso en mods: al estar afinado sobre RuGPT-3 Small, encaja en proyectos de modding de Widelands, Wesnoth o Flare que necesiten voces de NPC en ruso.
- Sistemas de tutoriales dinámicos: el modelo puede adaptar la réplica del instructor según el estado del jugador, usando los hechos inyectados para reflejar el progreso real.
- Edición editorial en producción: el flujo `npc.incremental_context_voice` permite al guionista corregir el estilo de un personaje sin reentrenar, con previsualización de los cambios antes de aplicarlos.
- Despliegue en hardware de consumo: al correr en CPU con tiempos de 1,9–26,6 ms en escenarios sintéticos, es viable en equipos sin GPU o en servidores de bajo coste.
- Investigación sobre IA de juegos: sirve como banco de pruebas para estudiar ranking de diálogo, inyección de hechos y edición incremental de estilo en modelos pequeños.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Sí reporta métricas internas de precisión y latencia sobre paneles ciegos y escenarios sintéticos:

| Prueba | Antes | v1.51 | v1.52 (`--kind-local`) |
|---|---:|---:|---:|
| Paneles A–D, tipo editado | 140/192 | 163/192 | 172/192 |
| Paneles A–D, tipos no tocados (desplazamientos) | 0 | 6 (2 rotos) | 0 |
| Paneles A–D, total aciertos | 364/448 | 389/448 | 396/448 |
| Panel D tras actualizar guion (`--keep-from`) | 18/24 | 19/24 | 23/24 |
| Panel E, 3 estados + perfil común | 24/32 | error (`ValueError`) | 32/32 (0 desplazamientos) |

| Escenario sintético | v1.51 (ms) | v1.52 (ms) | Aceleración |
|---|---:|---:|---:|
| Perfil corto (18 líneas, 2 ediciones) | 14,763 | 6,49 | 2,27× |
| Sintético (192 líneas, 2 ediciones) | 4,378 | 1,919 | 2,28× |
| Sintético (768 líneas, 2 ediciones) | 10,424 | 3,579 | 2,91× |
| Sintético (1536 líneas, 2 ediciones) | 18,1 | 5,802 | 3,12× |

Además, la model card reporta medianas de entrenamiento en CPU de 23,8–28,9 ms por cuatro roles, y una comparación de reconstrucción completa frente a edición incremental (1536 líneas: 411,6 ms frente a 26,6 ms). No se ofrecen resultados comparativos con otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario documentado; el modelo está diseñado para ejecutarse en CPU. En GPU, 125M parámetros en fp32 ocuparían aproximadamente 0,5 GB, pero no se documenta ese modo.
- GPU recomendadas: no documentadas; el enfoque es CPU.
- Cabe en GPU de consumo: sí por tamaño (cualquier GPU con más de 1 GB de VRAM podría alojarlo), aunque el autor no lo valida.
- Opciones de despliegue: el autor distribuye herramientas propias (`npc.release_worker`, `npc.incremental_context_voice`, `npc.fit_context_voice`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: medianas de 1,919–26,6 ms en escenarios sintéticos de 192 a 1536 líneas con dos ediciones, y 23,8–28,9 ms de entrenamiento por rol en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Enfoque |
|---|---|---|---|---|---|
| sup2ch/russian-npc-125m | 125M | no disponible | Ruso | no disponible | Ranker de réplicas de NPC en CPU |
| ai-forever/rugpt3small_based_on_gpt2 | 125M | no disponible | Ruso | no disponible | GPT-2 pequeño preentrenado en ruso |
| ai-forever/rugpt3medium_based_on_gpt2 | ~355M | no disponible | Ruso | no disponible | GPT-2 mediano preentrenado en ruso |
| ai-forever/rugpt3large_based_on_gpt2 | ~760M | no disponible | Ruso | no disponible | GPT-2 grande preentrenado en ruso |

La comparación se limita a la familia base, ya que no se han identificado en la información disponible otros rankers de NPC con las mismas características. No se dispone de datos de rendimiento comparativo entre estos modelos.

## Limitaciones y advertencias

- Idioma único ruso: no se ha validado su comportamiento en castellano ni en otros idiomas.
- Especialización estrecha: no es un modelo conversacional general; su función es ranker de réplicas con inyección de hechos, y su rendimiento fuera de ese dominio no está documentado.
- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en un producto.
- Riesgo de alucinación: la model card no reporta tasas de alucinación ni mecanismos de verificación de hechos más allá de la inyección de `fact_ids`.
- Dependencia de herramientas propietarias del autor: los comandos `npc.*` y los formatos de perfiles (formato 6 y 7) no son estándar y atan el modelo a su ecosistema.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que limita la planificación de escenarios largos.
- Sin benchmarks estándar: no hay resultados en MMLU, HumanEval ni GSM8K, por lo que la comparación con otros modelos es difícil.
- Fecha de creación futura en los metadatos (2026-11-28): conviene verificar la vigencia del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sup2ch/russian-npc-125m
- Modelo base: https://huggingface.co/ai-forever/rugpt3small_based_on_gpt2
- Documentación de contexto y voz (referenciada en la model card): CONTEXT_VOICE.md
- Guía de ejecución del editor (referenciada): PLAYGROUND.md
- Informe v1.53 (referenciado): context-v153-result.json
- Informe v1.52 (referenciado): context-kind-local-result.json
- Informe de edición incremental (referenciado): context-incremental-result.json
- Informe de elecciones por personaje (referenciado): context-choices-result.json
