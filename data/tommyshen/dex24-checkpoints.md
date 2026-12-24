# TommyShen/dex24-checkpoints

## Resumen

`TommyShen/dex24-checkpoints` es una colección de checkpoints de un estudio de reinforcement learning para manipulación diestra denominado dex24, desarrollado por el autor TommyShen. El estudio entrena políticas de RL con objetivos condicionados y aprendizaje contrastivo (estilo SGCRL) sobre un brazo robótico KUKA iiwa 14 equipado con una mano de cinco dedos Sharpa, con el objetivo de levantar un cubo de 6 cm o un objeto en forma de T de una mesa y después manipularlo libremente. No se utiliza ninguna función de recompensa: el entrenamiento se basa en self-play con objetivos propuestos por la propia política.

Cada checkpoint corresponde a una variante ("arm") del estudio, diferencias que incluyen el uso de positivos por segmento, re-anclaje nativo de objetivos, nubes de puntos en el actor, ensembles de críticos con Thompson sampling o replay estratificado. El entrenamiento se realiza desde cero durante 80 millones de pasos de entorno en el simulador Play2Perfect sobre Isaac Sim 5.1 / Isaac Lab 2.3.2, con una frecuencia de control de 24 Hz y chunks de acción de tamaño 3. La relevancia actual radica en que documenta de forma reproducible una línea de investigación sobre RL sin recompensa para manipulación diestra, con código, commits y parches asociados a cada variante.

El repositorio tiene un tamaño de 880,4 GB y no registra descargas ni likes en el momento de la consulta. La licencia está pendiente de definición por los autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; el actor y el crítico son redes neuronales de RL condicionadas por objetivo (critic InfoNCE `f(s, a, g) = phi(s, a) . psi(g)`, actor E0, action chunks de 3 a 24 Hz). Tipo de red concreta no disponible. |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de RL para control robótico; ventana de observación no disponible) |
| Tipos de cuantizacion | No disponible (entrenado y ejecutado en JAX; no se mencionan cuantizaciones) |
| Idiomas soportados | No aplica (no es un modelo lingüístico) |
| Licencia | other / to-be-set-by-the-authors (TODO por los autores). El modelo del robot proviene de Play2Perfect (MIT); el simulador Isaac Sim requiere aceptar la licencia de NVIDIA. |
| Formato de pesos | No disponible explícitamente; el estudio se ejecuta en JAX y los checkpoints se publican en el repositorio de Hugging Face (880,4 GB en total) |

## Arquitectura y entrenamiento

El método empleado es un RL condicionado por objetivo de estilo SGCRL con un crítico contrastivo InfoNCE de la forma `f(s, a, g) = phi(s, a) . psi(g)`, positivos Monte Carlo de estados futuros, actor E0, negativos de política de propios objetivos y chunks de acción de tamaño 3 a 24 Hz. El entrenamiento consiste en un único bucle de self-play: primero se aprende a levantar el objeto (currículo de lift) y después se ejecutan tandas de objetivos auto-propuestos para manipularlo. Se entrena desde cero durante 80 millones de pasos de entorno en los entornos `Play2Perfect/kuka_sharpa/play-24hz-{cube,tfix}-eej-near-lift05-inair`, que corresponden a un KUKA iiwa 14 con mano Sharpa de cinco dedos que levanta un cubo de 6 cm o un objeto en T desde la mesa y luego juega con él. No se utiliza recompensa en ningún momento.

Las variantes ("arms") exploran modificaciones concretas del pipeline: positivos por segmento (`seg`), re-anclaje nativo de objetivos propios (`rafix`), nube de puntos en el actor con 32 puntos, anchura 64 y escala de error de 0,5 m (`pc32e50a`), puntuación del crítico en norma L1 (`cl1`), combinación por defecto `pcsr` (nube de puntos + segment positives + re-anclaje nativo), temperatura del competidor del actor a 0,5 y 2 (`pcsrT05`, `pcsrT2`), ensembles de críticos con Thompson sampling de 4 y 8 miembros (`pcsrTS4`, `pcsrTS8`) con ablaciones de consenso (`pcsrEC4`, `pcsrTS4c0`), eliminación del currículo de lift (`pcsrFree`, `pcsrTS4Free`), replay estratificado por niveles de confianza (`pcsrTR`, `pcsrTRr`, `pcsrTRf`, `pcsrFreeTR`, `pcsrTRa`, `pcsrTRag`, `pcsrTRas`). El simulador es Play2Perfect (commit f67ef457) sobre Isaac Sim 5.1 / Isaac Lab 2.3.2, y el código del estudio está en la rama `tl-dex24-default` del repositorio `Ghostlikei/explore_bench` (tip `b50273a`).

## Capacidades

- Control robótico condicionado por objetivo: levantar y manipular objetos (cubo de 6 cm y objeto en T) con un brazo KUKA iiwa 14 y una mano Sharpa de cinco dedos.
- Aprendizaje sin recompensa: la política se entrena mediante self-play y objetivos auto-propuestos, sin función de recompensa externa.
- Manipulación diestra de múltiples dedos en simulación a 24 Hz con chunks de acción de tamaño 3.
- Generalización a objetivos propuestos por la política dentro de los entornos de entrenamiento (cube y tfix).
- Variantes con mecanismos de exploración basados en ensembles de críticos y Thompson sampling.
- No dispone de capacidades de generación de texto, visión general, código, matemáticas ni multilingüismo: no es un modelo lingüístico ni multimodal de propósito general.

## Casos de uso

- Investigación en RL sin recompensa: servir como referencia reproducible para estudiar currículos y mecanismos de exploración (re-anclaje de objetivos, replay estratificado, Thompson sampling) en tareas de manipulación diestra.
- Benchmark de manipulación diestra en simulación: evaluar políticas que levantan un cubo o un objeto en T y después juegan con él en los entornos de Play2Perfect a 24 Hz.
- Estudio de críticos contrastivos: comparar variantes del crítico InfoNCE (`l1`, positivos por segmento, ensembles de 4 u 8 miembros) sobre el mismo presupuesto de 80 millones de pasos.
- Comparación de currículos: usar las variantes con y sin currículo de lift (`pcsr` frente a `pcsrFree`) para analizar el efecto del orden de objetivos en el aprendizaje.
- Ablaciones de exploración: las variantes `pcsrTS4`, `pcsrEC4` y `pcsrTS4c0` permiten estudiar el efecto de actuar con consenso frente a muestrear un miembro del ensemble.
- Transferencia a entornos propios: dado que el código y los parches están publicados por commit, se pueden reproducir los entrenamientos en Isaac Lab y adaptar los entornos a otras geometrías de objeto o robots.
- Base para investigación en manipulación con manos de varios dedos: los checkpoints con nube de puntos en el actor (`pc32e50a`, `pcsr`) exploran el uso de observaciones geométricas reducidas (32 puntos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El estudio se ejecuta sobre Isaac Sim 5.1 / Isaac Lab 2.3.2, lo que requiere GPUs NVIDIA compatibles con Isaac Sim; no se detallan modelos concretos en la información disponible.
- El entrenamiento se realizó durante 80 millones de pasos de entorno en JAX; no se especifica el hardware de entrenamiento ni el número de GPUs.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: la ejecución se realiza a través del simulador Play2Perfect sobre Isaac Sim / Isaac Lab (commit f67ef457) con el código de `Ghostlikei/explore_bench` (rama `tl-dex24-default`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 880,4 GB, lo que implica un almacenamiento considerable para descargar todos los checkpoints.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni resultados que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni multimodal: no genera texto, código ni respuestas a preguntas.
- El entrenamiento se limita a dos entornos concretos (`cube` y `tfix`) sobre un robot específico (KUKA iiwa 14 + mano Sharpa); la generalización a otros robots, objetos o entornos no está documentada.
- No se utilizan recompensas; el comportamiento depende del currículo de lift y de los objetivos auto-propuestos, lo que puede limitar la interpretabilidad de las políticas resultantes.
- La licencia está pendiente de definir ("to-be-set-by-the-authors"), por lo que no se garantiza el uso comercial hasta que los autores la concreten.
- El simulador Isaac Sim requiere aceptar la licencia de NVIDIA; el modelo del robot proviene de Play2Perfect con licencia MIT.
- Varios parches de las variantes (relaxed, Thompson, tiered) están marcados como "unpublished patch" en la model card, lo que puede dificultar la reproducción exacta.
- El repositorio ocupa 880,4 GB, lo que supone un requisito de almacenamiento elevado.
- No hay información sobre sesgos, tasas de éxito ni métricas de rendimiento publicadas en la información disponible.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia externa de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/TommyShen/dex24-checkpoints
- Código del estudio: https://github.com/Ghostlikei/explore_bench/tree/tl-dex24-default (tip `b50273a`)
- Simulador Play2Perfect: https://github.com/kushal2000/play2perfect (commit f67ef457)
- Recetas y documentación del estudio: `recipes/dex24/` en la rama `tl-dex24-default`
