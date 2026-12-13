# North-ML1/Wind-Flame-code

## Resumen

Wind-Flame-code es el repositorio de código de investigación asociado a Wind Flame 2.0, un modelo de lenguaje de aproximadamente 0,9 mil millones de parámetros basado en difusión enmascarada (masked diffusion) y en la arquitectura propietaria X5 / Aurora-State. Lo publica el usuario North-ML1 en Hugging Face bajo licencia Apache-2.0. No se trata de un modelo con pesos disponibles, sino del código de entrenamiento, los scripts de SFT y RL, los constructores de datos, las utilidades de evaluación y el servidor de la web de demostración.

El repositorio se comparte "tal cual", como un volcado de investigación y no como una biblioteca pulida. No incluye pesos, datos, checkpoints ni logs de más de 5 MB. Su estructura se divide en `x5-training/`, que contiene el árbol de entrenamiento, y `wf2-site/`, que contiene el servidor de demostración.

La relevancia de este lanzamiento es doble: por un lado, documenta la arquitectura X5 (con mezcladores de roles, un bucle de retrofit con MoE y lectura de una base de conocimiento) y, por otro, expone el pipeline completo de entrenamiento de un modelo de difusión enmascarada, desde la mezcla de datos de preentrenamiento hasta el entrenamiento de RL con verificador. Es material útil para investigadores que quieran reproducir o adaptar el flujo, no para usuarios que busquen un modelo listo para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | masked diffusion, X5 / Aurora-State (mezcladores de roles, bucle de retrofit con MoE, lector de base de conocimiento) |
| Parametros totales | ~0,9B (segun la model card del autor) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (el repositorio solo contiene codigo; no incluye pesos, checkpoints ni datos) |

## Arquitectura y entrenamiento

Segun la model card, Wind Flame 2.0 es un modelo de lenguaje de difusión enmascarada de ~0,9B de parámetros construido sobre la arquitectura X5 / Aurora-State. El código incluye la biblioteca del modelo (`x5lm/`, `arch/`, `kernels/`), con mezcladores de roles X5, un bucle de retrofit con MoE, un lector de base de conocimiento (`arch/kbmem.py`) y una poda estructural (`arch/dropmlp.py`), además de kernels en Triton. El entrenador principal es `snap_strength_r8.py`, multigráfico y con reanudación, cuyos flags de arquitectura están documentados en su parser de argumentos.

El pipeline de entrenamiento documentado incluye: constructores de la mezcla de datos de preentrenamiento (`wf2_mix_r8.py`, `wf2_mix.py`), un generador programático de documentos matemáticos con aritmética exacta (`mathgen.py`), constructores y extensores de la base de conocimiento (`kb_build.py`, `kb_add.py`), un entrenador de cool-down o anneal (`cd_train_b.py`), entrenamiento SFT con constructores de datos para chat, herramientas y edición de spans enmascarados (`sft_train_b.py`, `sft_build.py`, `sft_casual.py`, `sft_tools.py`), y entrenamiento RL con constructores de problemas, verificador y puerta de validación (`rl_train_b.py`, `rl_build_an.py`, `rl_validate.py`, `rl_gate.py`). También se incluyen scripts de evaluación por etapa y benchmarks (`stage_eval.py`, `sft_eval_b.py`, `bench.py`, `fast_chat_eval.py`) y los drivers de ejecución multi-etapa, arranque de nodo, lanzador y watchdog.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni detalles sobre el uso de RLHF o DPO más allá de la existencia de un entrenador RL con verificador. El autor advierte que algunos scripts contienen rutas absolutas de la máquina original (directorio home sustituido por `/home/user`) y hacen referencia a ficheros que no están en el repositorio. La carpeta `qwen_x5/` corresponde a una línea de trabajo anterior (conversión de un modelo Qwen con capas X5) y no forma parte de Wind Flame 2.0.

## Capacidades

- Entrenamiento de un modelo de lenguaje de difusión enmascarada a escala ~0,9B mediante el entrenador R8 (`snap_strength_r8.py`), con soporte multigráfico y reanudación.
- Construcción de mezclas de datos de preentrenamiento con registro de fuentes y licencias en el propio fichero.
- Generación programática de documentos matemáticos con aritmética exacta (`mathgen.py`).
- Construcción y extensión de una base de conocimiento para recuperación por chunks (`kb_build.py`, `kb_add.py`) y lectura integrada en el modelo (`arch/kbmem.py`).
- Entrenamiento de cool-down o anneal para la fase final del preentrenamiento.
- SFT con datos de chat, de herramientas (tool calling) y de edición de spans enmascarados.
- Entrenamiento RL con constructores de problemas, verificador y puerta de validación.
- Evaluación por etapas y benchmarks, con helper de carga del modelo y evaluación rápida de chat.
- Servidor de inferencia para la web de demostración (`wf2-site/server.py`) con actualización del túnel.

## Casos de uso

- Reproducción del pipeline de preentrenamiento: un investigador puede partir de `wf2_mix_r8.py` y `snap_strength_r8.py` para reconstruir la mezcla de datos y lanzar el entrenamiento multigráfico con reanudación, ajustando los flags de arquitectura documentados en el parser.
- Estudio de arquitecturas híbridas con MoE: el código de `x5lm/`, `arch/` y `kernels/` permite examinar los mezcladores de roles X5, el bucle de retrofit con MoE y la poda estructural `dropmlp.py`, y adaptarlos a otros tamaños.
- Investigación en difusión enmascarada aplicada a lenguaje: los scripts de SFT con edición de spans enmascarados (`sft_casual.py`, `edit_rows.py`) sirven de base para experimentos de infilling y denoising textual.
- Construcción de bases de conocimiento para recuperación: `kb_build.py` y `kb_add.py` permiten generar y extender un almacén de chunks que el modelo consume mediante `kbmem.py`, útil para experimentos de RAG integrado en el modelo.
- Entrenamiento RL con verificación: `rl_train_b.py`, `rl_build_an.py` y `rl_gate.py` ofrecen un esqueleto para RL con verificador automático y filtro de calidad, reutilizable en tareas con respuesta comprobable, como matemáticas.
- Despliegue de una demo web de inferencia: `wf2-site/server.py` y `start_server.sh` permiten levantar un servidor de demostración y apuntarlo a un túnel con `update_url.sh`, útil para publicar prototipos de investigación.
- Generación de datos sintéticos matemáticos: `mathgen.py` produce documentos con aritmética exacta, aprovechables como corpus de entrenamiento o de evaluación controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se distribuyen pesos, por lo que no es posible estimar VRAM de inferencia a partir de este repositorio; el tamaño declarado del modelo (~0,9B) sugeriría, en caso de existir pesos, un consumo moderado, pero no hay datos confirmados.
- El entrenador R8 es multigráfico; la model card menciona directorios `5090`, `h100` y `h200b`, lo que indica que el pipeline se ejecutó en GPU RTX 5090, H100 y H200, aunque no se detallan configuraciones ni número de nodos.
- Opciones de despliegue: el repositorio incluye un servidor de demo propio (`wf2-site/server.py`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones suficientes para comparar Wind Flame 2.0 con alternativas de la misma categoría (modelos de difusión enmascarada de ~0,9B o modelos de lenguaje de tamaño similar).

## Limitaciones y advertencias

- El repositorio no contiene pesos, datos, checkpoints ni logs de más de 5 MB: no es un modelo desplegable, sino código de investigación.
- El autor lo describe explícitamente como un "research dump" compartido tal cual, no como una biblioteca pulida; cabe esperar código incompleto o poco documentado.
- Algunos scripts contienen rutas absolutas de la máquina original (home sustituido por `/home/user`) y referencian ficheros ausentes del repositorio, por lo que no funcionarán sin adaptación.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto o idioma del modelo, al no haber model card de pesos ni evaluación publicada.
- La carpeta `qwen_x5/` pertenece a una línea de trabajo anterior y no forma parte de Wind Flame 2.0; no debe confundirse con el modelo descrito.
- La licencia Apache-2.0 permite uso comercial del código, pero al no incluirse pesos ni datos, esa licencia no cubre artefactos del modelo que no se distribuyen aquí.
- No hay información sobre idiomas soportados ni sobre el contexto máximo, datos imprescindibles para evaluar su idoneidad en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/North-ML1/Wind-Flame-code
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo; los resultados devueltos (documento de la NASA sobre modelos de viento y trayectoria, y el documento de la EPA sobre códigos de clasificación de fuentes) no guardan relación con Wind Flame 2.0.
