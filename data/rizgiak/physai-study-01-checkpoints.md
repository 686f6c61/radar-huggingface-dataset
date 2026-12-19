# rizgiak/physai-study-01-checkpoints

## Resumen

`rizgiak/physai-study-01-checkpoints` es un repositorio de 45 checkpoints de políticas de imitación para robótica de manipulación, publicados como material reproducible del estudio 1 del proyecto PhysAI (Aulia Khilmi Rizgi, preprint en engrXiv, 2026). El estudio mide cuánto de la brecha entre simuladores es puramente visual, mediante un diseño factorial "physics-by-renderer" sobre una tarea de pick-and-place aleatorizado (colocar un cubo rojo sobre una almohadilla verde) ejecutada en dos robots: el SO-101 y el ViperX 300 S.

Los checkpoints cubren tres familias de políticas —ACT (27 en SO-101 y 4 en ViperX 300 S), Diffusion Policy (4 en SO-101) y SmolVLA (10 en SO-101)— entrenadas con demostraciones de un experto scripted privilegiado en MuJoCo y evaluadas en tres renderizadores: MuJoCo (entrenamiento), Newton (solo render, física de MuJoCo) e Isaac Sim. El repositorio no contiene un modelo de lenguaje ni un modelo multimodal de propósito general: es un conjunto de pesos de políticas robóticas en formato `safetensors` para la librería LeRobot, con licencia Apache 2.0.

Su relevancia es metodológica y de reproducibilidad: publica pesos, semillas, configuraciones, estadísticas de dataset y resultados por episodio para que los tests pareados del estudio (McNemar exacto, tests de rangos) puedan recalcularse. Ocupa 17,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de imitación para robótica: ACT, Diffusion Policy y SmolVLA (no disponible el detalle de capas por checkpoint) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sean MoE) |
| Longitud de contexto | no disponible (políticas de control por chunk de acciones; chunk 100 en los checkpoints ACT descritos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` por carpeta, junto a `config.json`, `dataset_stats.json`, `training_meta.json`, `checkpoint_meta.json` y `training_log.json`) |

## Arquitectura y entrenamiento

El repositorio agrupa checkpoints de tres recetas de imitación: ACT (Action Chunking Transformer), Diffusion Policy y SmolVLA. Las tareas son pick-and-place aleatorizado de un cubo rojo sobre una almohadilla verde, con posiciones muestreadas sobre el espacio de trabajo alcanzable en top-down (configuración `so101_randomized_pick_place.yaml` para SO-101 y `viperx300s_single_cube_randomized_place.yaml` para ViperX 300 S, simétrica en y). Las demostraciones provienen de un experto scripted privilegiado en MuJoCo con semillas de episodio 0-199 (200 demostraciones) o 0-399 (400 demostraciones); las demostraciones etiquetadas como "Isaac" son las mismas acciones de MuJoCo reproducidas en Isaac Sim con los frames de Isaac, no un experto entrenado en Isaac.

Los checkpoints ACT de SO-101 usan chunk de acciones 100 y 60.000 pasos de entrenamiento con 200 demostraciones, o 120.000 pasos con 400 demostraciones. Los modelos de la misma receta difieren solo en la semilla de red; la dispersión entre ellos forma parte del resultado. El sufijo `_seedN` indica semilla de red fijada a N (etiqueta, no número de ejecución) y `_unseeded` indica que no se fijó. El estudio evalúa sobre episodios held-out (semillas 1000-1299; las semillas 900-999 se usaron para elegir ajustes y no se reportan como puntuaciones de las tablas). El stack de referencia es MuJoCo 3.12.0, Newton 1.6.1 con mujoco-warp 3.12.0 y warp-lang 1.18.0, torch 2.11.0+cu128, lerobot 0.6.1, numpy 2.2.6, transformers 5.5.4 para SmolVLA e Isaac Sim 6.2.0.0 (driver 617.42, Windows 11 build 26300, RTX 3060 Laptop de 6 GB). PhysX no es determinista, por lo que las puntuaciones en Isaac Sim solo se reproducen dentro del ruido de muestreo.

## Capacidades

- Control robótico por imitación para pick-and-place aleatorizado de un cubo sobre una almohadilla, en SO-101 y ViperX 300 S.
- Predicción de chunks de acciones (chunk 100 en los checkpoints ACT descritos).
- Evaluación cruzada entre renderizadores: MuJoCo (render de entrenamiento), Newton (solo render, física de MuJoCo) e Isaac Sim.
- Variantes de receta: ACT, Diffusion Policy y SmolVLA.
- Variantes por número de demostraciones (200 y 400) y por semilla de red (fijada o no fijada).
- No disponible: generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, capacidades multilingües, modo thinking, audio. No es un modelo de lenguaje.

## Casos de uso

- Reproducción de los resultados del estudio 1: cargar cada carpeta con LeRobot y reevaluar los episodios con las semillas 1000-1299 para recalcular los tests pareados (McNemar exacto, tests de rangos) a partir de los ficheros por semilla en `results/<folder>/`.
- Análisis de sensibilidad a la semilla de red: comparar `act_nominal_seed1` a `act_nominal_seed5` y `act_nominal_unseeded` para cuantificar la dispersión entre modelos de la misma receta (por ejemplo, 290/300, 289/300, 290/300, 291/300 y 288/300 en MuJoCo frente a 61/100, 78/100, 72/100, 214/300 y 221/300 en Isaac Sim).
- Estudio de la brecha visual entre simuladores: usar los pares `isaac_physics_mujoco_pictures` y `mujoco_physics_isaac_pictures` para separar el efecto de la física del efecto del render (por ejemplo, `act_nominal_seed1`: 95/100 y 84/100; `act_nominal_seed2`: 90/100 y 77/100).
- Auditoría de un fallo de renderizador: comparar las columnas "Newton (after the fix)" y "Newton (before the fix)" para medir cuánto movió la puntuación un fallo de 760 píxeles (hasta 26 de 300 episodios en algunos modelos, 5 o menos en modelos de 400 demostraciones y de apariencia aleatorizada).
- Línea base para nuevas políticas de manipulación: usar los checkpoints ACT de SO-101 como referencia de éxito en MuJoCo (288-296/300 con 200-400 demostraciones) antes de probar recetas propias.
- Comparación de familias de políticas sobre el mismo robot: contrastar ACT, Diffusion Policy y SmolVLA en SO-101 bajo el mismo protocolo de evaluación y las mismas semillas held-out.
- Validación de pipelines de sim-to-sim: integrar los checkpoints en un flujo LeRobot con MuJoCo, Newton o Isaac Sim para comprobar que la evaluación se reproduce dentro del ruido de muestreo de PhysX.

## Benchmarks y rendimiento

Puntuaciones publicadas en la model card (éxitos sobre episodios; MuJoCo y Newton con 300 episodios, Isaac Sim con 100 salvo donde se indica 300):

| Checkpoint | Receta | MuJoCo | Newton (tras corrección) | Newton (antes) | Isaac Sim |
|---|---|---:|---:|---:|---:|
| `act_nominal_unseeded` | ACT, 200 demos, chunk 100, 60k pasos | 294/300 | 251/300 | 268/300 | 56/100 |
| `act_nominal_seed1` | ACT, 200 demos, chunk 100, 60k pasos | 290/300 | 220/300 | 228/300 | 61/100 |
| `act_nominal_seed2` | ACT, 200 demos, chunk 100, 60k pasos | 289/300 | 231/300 | 242/300 | 78/100 |
| `act_nominal_seed3` | ACT, 200 demos, chunk 100, 60k pasos | 290/300 | 257/300 | 258/300 | 72/100 |
| `act_nominal_seed4` | ACT, 200 demos, chunk 100, 60k pasos | 291/300 | 277/300 | no disponible | 214/300 |
| `act_nominal_seed5` | ACT, 200 demos, chunk 100, 60k pasos | 288/300 | 255/300 | no disponible | 221/300 |
| `act_nominal400_seed1` | ACT, 400 demos, chunk 100, 120k pasos | 296/300 | 267/300 | no disponible | 181/300 |
| `act_nominal400_seed2` | ACT, 400 demos, chunk 100, 120k pasos | 292/300 | 264/300 | no disponible | 239/300 |
| `act_nominal400_seed3` | ACT, 400 demos, chunk 100, 120k pasos | 296/300 | 288/300 | no disponible | 270/300 |

Resultados adicionales reportados para `act_nominal_unseeded`: `isaac_n_action_steps_25` 24/100, `isaac_n_action_steps_50` 46/100, `mujoco_n_action_steps_25` 87/100 y `mujoco_n_action_steps_50` 95/100. Para `act_nominal_seed1`: `isaac_physics_mujoco_pictures` 95/100 y `mujoco_physics_isaac_pictures` 84/100. Para `act_nominal_seed2`: 90/100 y 77/100 respectivamente. El resto de checkpoints (Diffusion Policy, SmolVLA, ACT en ViperX 300 S y `act_randomized_look_seed0`) no tiene puntuaciones detalladas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible por checkpoint. El repositorio completo ocupa 17,3 GB en disco, repartidos entre 45 carpetas con `model.safetensors`.
- GPU recomendadas: no disponible. El propio estudio ejecutó Isaac Sim 6.2.0.0 en una RTX 3060 Laptop de 6 GB (driver 617.42, Windows 11 build 26300).
- Cabe en GPU de consumo: sí, al menos para la evaluación en Isaac Sim descrita, con una RTX 3060 Laptop de 6 GB; no se detalla el consumo de VRAM por modelo.
- Opciones de despliegue: LeRobot 0.6.1 (librería declarada en el repo), con MuJoCo 3.12.0, Newton 1.6.1 (mujoco-warp 3.12.0, warp-lang 1.18.0) e Isaac Sim 6.2.0.0 como entornos de simulación; torch 2.11.0+cu128, numpy 2.2.6 y transformers 5.5.4 para SmolVLA.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La comparación interna posible es entre recetas del propio repositorio:

| Receta | Robot | Número de checkpoints | Mejor resultado MuJoCo reportado | Licencia |
|---|---|---:|---:|---|
| ACT | SO-101 | 27 | 296/300 (`act_nominal400_seed1`, `act_nominal400_seed3`) | Apache 2.0 |
| Diffusion Policy | SO-101 | 4 | no disponible | Apache 2.0 |
| SmolVLA | SO-101 | 10 | no disponible | Apache 2.0 |
| ACT | ViperX 300 S | 4 | no disponible | Apache 2.0 |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbólico, no soporta tool calling ni agentes. Cualquier expectativa de ese tipo es un error de categoría.
- Dominio muy estrecho: una única tarea (cubo rojo sobre almohadilla verde) con posiciones aleatorizadas en top-down; los pesos no son transferibles a otras tareas sin reentrenamiento.
- Dependencia fuerte del renderizador: los mismos pesos pasan de 288-296/300 en MuJoCo a 56-78/100 en Isaac Sim en los modelos de 200 demostraciones, y la varianza entre semillas de red es grande (por ejemplo, 61/100 frente a 78/100 en Isaac Sim con 100 episodios).
- El renderizador Newton tuvo un fallo corregido (dos contact pads de colisión y un material mal coloreado, 760 píxeles de diferencia) que movió las puntuaciones hasta 26 de 300 episodios. Las columnas "antes" y "después" deben tratarse como análisis de sensibilidad, no como resultados intercambiables.
- Las puntuaciones en Isaac Sim solo reproducen dentro del ruido de muestreo porque PhysX no es determinista.
- Las demostraciones "Isaac" no son de un experto en Isaac: son acciones de MuJoCo reproducidas en Isaac Sim, lo que condiciona la interpretación de los resultados de transferencia.
- Las semillas 900-999 se usaron para elegir ajustes y no deben usarse como conjunto de test.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el repositorio no incluye garantías de idoneidad para producción.
- Sesgos conocidos: no disponibles. Riesgo de alucinación: no aplica en el sentido habitual de un LM, pero sí existe riesgo de fallo silencioso de la política fuera de la distribución de posiciones y apariencias entrenadas.
- Soporte de idiomas: no aplica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rizgiak/physai-study-01-checkpoints
- Código del estudio: https://github.com/PhysAI-Robot/physai-study-01 (etiqueta `study-01`, carpeta `research/` del framework physai)
- Preprint: Aulia Khilmi Rizgi, "How Much of a Simulator Gap Is Visual? A Physics-by-Renderer Factorial for Learned Pick-and-Place Policies", engrXiv, 2026: https://doi.org/10.31224/8878
- Ficheros de índice de checkpoints citados en la model card: `checkpoints.json` y `extra/checkpoints_extra.json` (dentro del repositorio)
- Resultados por episodio: `results/<folder>/` (dentro del repositorio)
