# TommyShen/dex24-checkpoints

## Resumen

`dex24-checkpoints` es una colección de checkpoints de un estudio de aprendizaje por refuerzo (RL) para manipulación diestra con un brazo robótico KUKA iiwa 14 equipado con una mano de cinco dedos Sharpa. El modelo no es un modelo de lenguaje: es una política de control entrenada desde cero mediante RL con objetivos condicionados (goal-conditioned RL) y aprendizaje contrastivo, siguiendo el enfoque SGCRL (crítico InfoNCE `f(s, a, g) = phi(s, a) · psi(g)` con positivos Monte Carlo de futuro, actor E0, negativos de política de auto-objetivos y chunks de acción de 3 pasos a 24 Hz).

El entrenamiento se realizó durante 80 millones de pasos de entorno en el simulador Play2Perfect (Isaac Sim 5.1 / Isaac Lab 2.3.2) sobre dos tareas: levantar un cubo de 6 cm o un objeto en forma de T de la mesa y después jugar con él, sin usar función de recompensa explícita. La colección incluye tres variantes ("arms": `base`, `seg` y `rafix`) con múltiples semillas y dos objetos, lo que permite comparar configuraciones experimentales.

Su relevancia radica en que documenta de forma reproducible un pipeline completo de RL auto-supervisado para manipulación diestra en simulación, con checkpoints, scripts de entrenamiento, bancos de agarre y registros de evaluación. El repositorio ocupa 36,9 GB y está orientado a investigadores en robótica y RL, no a inferencia de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de RL goal-conditioned con crítico contrastivo InfoNCE (estilo SGCRL); red neuronal implementada en JAX |
| Parametros totales | No disponible (los snapshots de política ocupan ~33 MB con estados de Adam; no se indica el número de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de control robótico, no de lenguaje); chunks de acción de 3 pasos a 24 Hz |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica |
| Licencia | `other` / `to-be-set-by-the-authors` (pendiente de definir por los autores) |
| Formato de pesos | Tarballs `.tar` con checkpoints completos (~1,04 GB, incluye agente + replay + contadores) y snapshots de política (~33 MB) |

## Arquitectura y entrenamiento

La política sigue el esquema SGCRL de RL condicionado por objetivos con aprendizaje contrastivo. El crítico es una función InfoNCE de la forma `f(s, a, g) = phi(s, a) · psi(g)`, entrenada con positivos Monte Carlo de estados futuros, negativos de política de auto-objetivos y el actor E0. Las acciones se emiten en chunks de 3 pasos a 24 Hz. El bucle de auto-juego es único: primero se aprende a levantar el objeto y después se encadenan episodios con objetivos auto-propuestos, sin recompensa explícita en ningún momento.

El entrenamiento parte de cero y dura 80 millones de pasos de entorno en el simulador Play2Perfect sobre las tareas `kuka_sharpa/play-24hz-{cube,tfix}-eej-near-lift05-inair`. Se publican tres variantes: `base` (bucle de auto-juego simple), `seg` (añade `--sgcrl-segment-positives`) y `rafix` (añade `--self-goal-reanchor-native`). Cada variante se entrenó con un commit concreto del repositorio `explore_bench` (rama `tl-dex24-default`), lo que permite reproducir exactamente el código de cada ejecución.

## Capacidades

- Control robótico de manipulación diestra: levantar un cubo de 6 cm o un objeto en T de una mesa con una mano de cinco dedos.
- Política goal-conditioned: acepta objetivos (posiciones/poses de puntos clave del objeto) y genera acciones para alcanzarlos.
- Auto-juego multi-objetivo: encadena objetivos sucesivos (métricas `chains` y `turns` en la evaluación).
- Rotación de objetos: la métrica `turns` evalúa objetivos que giran el objeto al menos 30 grados.
- Ejecución en dos frecuencias de control: 12 Hz (decisión cada 2 pasos, lectura por defecto del estudio) y 8 Hz (cada 3 pasos, como se entrenó).
- No dispone de capacidades de generación de texto, visión, tool calling, agentes de software ni multilingüismo.

## Casos de uso

- Investigación en RL auto-supervisado para manipulación: usar los checkpoints `base`, `seg` y `rafix` como línea base reproducible para comparar variantes de crítico contrastivo y positivos segmentados en tareas de levantar y jugar.
- Reentrenamiento y ajuste fino: continuar el entrenamiento con `--warm-start` (agente + replay + contadores) o `--warm-start-agent` (solo agente, replay nuevo) para estudiar la transferencia entre objetos o semillas.
- Evaluación comparativa de políticas: ejecutar `run_snapshot_eval` con las métricas `hold`, `chains` y `turns` para medir precisión de agarre (3 / 1,5 / 1 cm) y encadenamiento de objetivos.
- Benchmark de simulación robótica: integrar los checkpoints en pipelines de evaluación sobre Isaac Sim / Isaac Lab 2.3.2 para validar métodos de RL en manipulación diestra.
- Estudio de robustez por semilla: los múltiples seeds por objeto (`s3`, `s7`, `s8`, `s9`, `s11`) permiten analizar varianza entre ejecuciones y estabilidad del entrenamiento.
- Desarrollo de métodos de auto-juego: reutilizar los bancos de agarre (`grasp_banks_y1`) y los scripts de trabajo (`job.sh`) como plantilla para nuevas tareas de manipulación con objetivos auto-propuestos.

## Benchmarks y rendimiento

Los resultados publicados corresponden al evaluador de snapshots (`explore_bench/experiments/p2p_snapshot_eval.py`), con actor determinista desde el inicio de contacto real y semillas de reinicio fijas. `hold 3 / 1,5 / 1 cm` es la fracción de 256 episodios de levantamiento (10 s) con una retención en el aire de 1 s con todos los puntos clave del objeto a 3 / 1,5 / 1 cm del objetivo (5 cm sobre el inicio); `chains` es la media de objetivos alcanzados en cadena (máximo 10, 10 s cada uno); `turns` es lo mismo con objetivos que giran el objeto al menos 30 grados. 12 Hz = decisión cada 2 pasos de control; 8 Hz = cada 3 pasos.

| Run | Arm | Objeto | Seed | 12 Hz: hold 3 / 1,5 / 1 cm, chains, turns | 8 Hz: hold, chains, turns |
|---|---|---|---|---|---|
| `base/cube_s9` | base | cube | 9 | 0,98 / 0,90 / 0,66, 2,39, 1,53 | 1,00 / 0,95 / 0,70, 2,19, 1,36 |
| `base/cube_s11` | base | cube | 11 | 1,00 / 0,99 / 0,76, 2,39, 1,69 | 1,00 / 0,99 / 0,56, 2,03, 1,25 |
| `base/tfix_s9` | base | tfix | 9 | 0,96 / 0,93 / 0,86, 0,69, 0,52 | 0,96 / 0,91 / 0,83, 0,59, 0,34 |
| `base/tfix_s11` | base | tfix | 11 | 0,96 / 0,94 / 0,89, 0,83, 0,33 | 0,97 / 0,91 / 0,83, 0,72, 0,27 |
| `seg/cube_s3` | seg | cube | 3 | 0,99 / 0,98 / 0,92, 2,12, 1,25 | 1,00 / 0,99 / 0,91, 1,92, 1,16 |

Los runs `base/cube_s7`, `base/cube_s8`, `base/tfix_s7` y `base/tfix_s8` solo reportan 8 Hz: `base/cube_s7` 1,00 / - / -, 2,61, 1,55; `base/cube_s8` 1,00 / - / -, 2,11, 1,45; `base/tfix_s7` 0,97 / - / -, 0,88, 0,36; `base/tfix_s8` 0,97 / - / -, 0,70, 0,41. El run `seg/tfix_s3` está truncado en la información disponible (0,97 / 0,93 / 0,88, 0,95, 0,52 a 12 Hz). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los snapshots de política (~33 MB) son ligeros y el actor se ejecuta en CPU según las instrucciones del autor (`JAX_PLATFORMS=cpu`), mientras el simulador Isaac Sim / Isaac Lab requiere GPU.
- GPU recomendadas: no disponible. Isaac Sim 5.1 se ejecuta sobre GPU NVIDIA con CUDA; no se especifica modelo concreto.
- Cabe en GPU de consumo: no confirmado; depende de los requisitos de Isaac Sim, no del tamaño de la política.
- Opciones de despliegue: simulación con Isaac Sim 5.1 / Isaac Lab 2.3.2 y Play2Perfect (commit f67ef457); evaluación con `run_snapshot_eval` del repositorio `explore_bench` (rama `tl-dex24-default`); descarga con `huggingface_hub >= 1.0`.
- Latencia y throughput: no disponibles; el control opera a 24 Hz (chunks de 3 pasos) y la evaluación a 12 Hz y 8 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / control | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dex24-checkpoints` | Política RL goal-conditioned (SGCRL) | No disponible | Chunks de 3 pasos a 24 Hz | Pendiente de definir por los autores | Hugging Face (36,9 GB) |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia sin definir (`to-be-set-by-the-authors`): el uso comercial no está autorizado de forma explícita hasta que los autores fijen los términos.
- El simulador requiere aceptar la licencia de NVIDIA Isaac Sim; el modelo del robot proviene de Play2Perfect (MIT).
- Entrenado únicamente en simulación (Isaac Sim / Isaac Lab); no hay evidencia de transferencia a hardware real.
- Restringido a dos objetos (cubo de 6 cm y objeto en T) y a la configuración KUKA iiwa 14 + mano Sharpa de cinco dedos.
- Las métricas `chains` y `turns` son bajas en el objeto `tfix` (por ejemplo, 0,69 y 0,52 en `base/tfix_s9`), lo que indica dificultad para encadenar objetivos y rotaciones con ese objeto.
- Las rutas grabadas en los metadatos de los checkpoints (`/home/...`) apuntan a la máquina de entrenamiento y se ignoran al cargar.
- El repositorio es grande (36,9 GB) y los checkpoints completos incluyen el replay buffer (~1,0 GB por checkpoint), lo que incrementa el coste de almacenamiento.
- No hay información sobre sesgos, alucinación ni cobertura multilingüe porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/TommyShen/dex24-checkpoints
- Código de entrenamiento y evaluación: https://github.com/Ghostlikei/explore_bench/tree/tl-dex24-default (tip `b50273a`)
- Simulador Play2Perfect: https://github.com/kushal2000/play2perfect (commit f67ef457)
- Recetas y documentación del estudio: `recipes/dex24/` en la rama `tl-dex24-default` del repositorio `explore_bench`
