# Profundal/Wind-Flame-code

## Resumen

Wind-Flame-code es el repositorio de código de investigación asociado a Wind Flame 2.0, un modelo de lenguaje de aproximadamente 0,9 mil millones de parámetros basado en difusión enmascarada (masked diffusion) con una arquitectura denominada X5 / Aurora-State. Lo publica el usuario Profundal en Hugging Face bajo licencia Apache-2.0, con las etiquetas `masked-diffusion` y `research-code`.

El repositorio no contiene pesos, checkpoints, datasets ni registros de más de 5 MB: es un volcado de código de investigación compartido tal cual, no una librería pulida. Incluye la librería de entrenamiento, los entrenadores, los constructores de datos, los scripts de SFT, RL y evaluación, y el servidor de la web de demostración.

Su relevancia radica en que expone el pipeline completo de entrenamiento de un modelo de difusión enmascarada de escala sub-1000M, con detalles sobre mezclas de datos, generación programática de matemáticas, construcción de almacenes de conocimiento para recuperación, entrenamiento de RL con verificador y evaluación por etapas. Es material útil para investigadores que quieran reproducir o adaptar este tipo de arquitectura, no para uso directo en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Masked diffusion; X5 / Aurora-State (role mixers X5, retrofit loop + MoE, lector KB `arch/kbmem.py`, poda estructural `arch/dropmlp.py`) |
| Parametros totales | ~0,9B (aproximado, segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (el repositorio no incluye pesos) |

## Arquitectura y entrenamiento

La arquitectura es de difusión enmascarada (masked diffusion), una familia alternativa a los transformers autorregresivos en la que el modelo predice tokens enmascarados de forma iterativa. La model card menciona la arquitectura X5 / Aurora-State e incluye componentes como role mixers X5, un bucle de retrofit con MoE, un lector de almacén de conocimiento (`arch/kbmem.py`) y poda estructural de capas MLP (`arch/dropmlp.py`), además de kernels Triton propios.

El repositorio documenta el pipeline de entrenamiento completo: el entrenador R8 multi-GPU (`snap_strength_r8.py`), constructores de mezcla de datos de preentrenamiento (`wf2_mix_r8.py`, `wf2_mix.py`), un generador programático de documentos matemáticos con aritmética exacta (`mathgen.py`), construcción y extensión de almacenes de conocimiento para recuperación (`kb_build.py`, `kb_add.py`), un entrenador de cool-down/anneal (`cd_train_b.py`), entrenadores y constructores de datos de SFT (chat, herramientas y filas de edición con tramos enmascarados), y un pipeline de RL con constructor de problemas, verificador y compuerta de validación. No se indica el número de tokens de entrenamiento ni la composición detallada del dataset más allá de las referencias en los propios scripts.

## Capacidades

- Generación de texto mediante decodificación por difusión enmascarada (no autorregresiva).
- Entrenamiento supervisado (SFT) con datos de chat y de herramientas (tool calling), según los scripts `sft_casual.py` y `sft_tools.py`.
- Edición de tramos enmascarados (`edit_rows.py`).
- Entrenamiento con refuerzo (RL) con verificador y compuerta de validación (`rl_train_b.py`, `rl_validate.py`, `rl_gate.py`).
- Generación programática de matemáticas con aritmética exacta (`mathgen.py`).
- Recuperación mediante almacén de conocimiento (`kb_build.py`, `kb_add.py`).
- Evaluación por etapas y benchmarks (`stage_eval.py`, `sft_eval_b.py`, `bench.py`, `fast_chat_eval.py`).
- Servidor de inferencia para sitio de demostración (`wf2-site/server.py`).

## Casos de uso

- Investigación sobre difusión enmascarada: el repositorio permite reproducir el entrenamiento de un modelo de ~0,9B con arquitectura X5 / Aurora-State, incluidos los kernels Triton y el entrenador R8 multi-GPU.
- Estudio de pipelines de SFT y RL: los scripts de SFT (chat, herramientas, edición de tramos) y de RL con verificador sirven como plantilla para experimentos de ajuste con datos propios.
- Generación de datos matemáticos sintéticos: `mathgen.py` produce documentos matemáticos con aritmética exacta, útil para construir datasets de razonamiento verificable.
- Construcción de almacenes de conocimiento para recuperación: `kb_build.py` y `kb_add.py` permiten crear y extender un almacén de fragmentos recuperables integrado en el pipeline del modelo.
- Evaluación comparativa de arquitecturas: los scripts de evaluación por etapas y benchmarks permiten medir el modelo frente a líneas base en tareas de chat y herramientas.
- Despliegue de una demo web: `wf2-site/server.py` y `start_server.sh` permiten levantar un servidor de inferencia para una demostración, apuntando el sitio a un túnel activo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no incluye pesos ni instrucciones de inferencia).
- GPU recomendadas: no disponible. Los scripts de entrenamiento hacen referencia a directorios `5090`, `h100` y `h200b`, lo que sugiere ejecuciones en RTX 5090, H100 y H200, pero no se especifican requisitos concretos.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. El único componente de despliegue incluido es el servidor de demo (`wf2-site/server.py`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de difusión enmascarada ni con modelos autorregresivos de tamaño similar.

## Limitaciones y advertencias

- El repositorio no contiene pesos, checkpoints, datasets ni registros de más de 5 MB: no es posible ejecutar el modelo tal cual.
- Es un volcado de investigación compartido "tal cual", no una librería pulida; se esperan rutas absolutas de la máquina original (directorio personal sustituido por `/home/user`) y referencias a ficheros ausentes.
- Algunos scripts contienen rutas absolutas y dependen de archivos que no están en el repositorio.
- La carpeta `qwen_x5/` corresponde a una línea de trabajo anterior y separada (conversión de un modelo Qwen con capas X5); no forma parte de Wind Flame 2.0.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma o contexto.
- La licencia Apache-2.0 permite uso comercial del código, pero al no haber pesos publicados no hay modelo que desplegar en producción.
- Los archivos de token y contraseña del servidor de demo no están incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/Profundal/Wind-Flame-code
