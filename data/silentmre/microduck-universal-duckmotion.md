# SilentMrE/microduck-universal-duckmotion

## Resumen

Microduck Universal DuckMotion es un conjunto de políticas de control por aprendizaje por refuerzo, empaquetadas en formato ONNX, para el robot bípedo Microduck de Pollen Robotics (configuración `mouth-v1` de 15 grados de libertad con pico actuado, y la variante legacy de 14 DOF). Lo desarrolla el usuario SilentMrE y resuelve un problema concreto de robótica: el seguimiento de movimiento (*motion tracking*) de clips `.bvh`, vídeos humanos `.mp4` y secuencias multi-clip sin reentrenar una política de RL por cada clip.

La política principal, `v7_pi_fast`, ocupa 819 KiB, recibe una observación de 330 dimensiones (historial de 5 ticks más 2 dimensiones de objetivos de contacto) y produce 15 dimensiones de acción a 50 Hz sobre la física de actuadores BAM M6. El repositorio incluye además bancos de evaluación *held-out*, políticas de ablación, una política visuomotora de fútbol y variantes anteriores (v3, v4, v5). Es relevante porque demuestra que una política compacta condicionada por historial puede generalizar a clips no vistos y ejecutarse en tiempo real en CPU de un solo hilo (11,56 µs en C++20, 86,5 kHz), lo que la hace apta para placas embebidas como RK3566 o Raspberry Pi CM4/CM5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control (MLP/red de política PPO + destilación DAgger), condición por historial de 5 ticks; política visuomotora ACT separada |
| Parametros totales | No disponible (pesos ONNX de 819 KiB para `v7_pi_fast`; 521 KiB para v4; 5,03 MiB para v5) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de historial de 5 ticks a 50 Hz (100 ms) |
| Tipos de cuantizacion | No disponible (exportación directa a ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de control robótico, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (librería `onnxruntime`) |

## Arquitectura y entrenamiento

El modelo es una política de control por RL entrenada con PPO en un currículo de *warm-start* en cuatro etapas (`v7_r5 -> v7_r6 -> v7_r9 -> v7_r16_unified`), con aproximadamente 2.782 iteraciones acumuladas de PPO, una etapa final de 500 iteraciones y una destilación DAgger de 2.500 pasos. La entrada es un vector de 330 dimensiones que combina un historial de 5 ticks con 2 dimensiones de objetivos de contacto; la salida son 15 acciones articulares. La política se evaluó en simulación MuJoCo a 50 Hz con la física de actuadores BAM M6 y dominios de randomización (DR) completos, incluyendo terreno plano y con pendiente de ±4°/±3°.

La innovación técnica destacable es el condicionamiento por historial: en la ablación controlada con inicialización y cómputo equivalentes (`v7_ablation_stateless_h1.onnx`, History-1), la versión con History-5 mejora la supervivencia de locomoción con DR completo en +17,6% en plano (80,4% -> 98,0%) y +11,8% en pendiente (78,4% -> 90,2%). El repositorio incluye también una política visuomotora ACT (`headcam_act_soccer_policy_v4.onnx`, 3,44 MiB) que combina RGB 64×64 con 36 dimensiones de propiocepción y se entrenó con DAgger + ACT.

## Capacidades

- Seguimiento de movimiento de clips `.bvh`, vídeos humanos `.mp4` y secuencias multi-clip sin reentrenamiento por clip.
- Locomoción bípeda con pasos genuinos (*genuine bipedal stepping*) en simulación MuJoCo a 50 Hz.
- Control de 15 grados de libertad (`mouth-v1`, con pico actuado) y compatibilidad con la variante legacy de 14 DOF.
- Robustez a dominios de randomización completos: terreno plano y pendiente ±4°/±3°.
- Política visuomotora de fútbol: detección de balón a partir de píxeles RGB 64×64 y control de contacto.
- Ejecución en tiempo real en CPU de un solo hilo (C++20 y Python) con latencias de microsegundos.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, tool calling ni multilingüismo.

## Casos de uso

- Control de locomoción en robot Microduck físico: usar `v7_pi_fast` como política de seguimiento de movimiento a 50 Hz sobre la placa de control del robot, con la ventaja de que el ONNX de 819 KiB cabe en memoria y se ejecuta en 11,56 µs en C++20 en CPU de un solo hilo.
- Retargeting de captura de movimiento a bípedo: convertir clips `.bvh` o vídeos `.mp4` en secuencias de acción articular para el Microduck sin reentrenar RL, gracias a la generalización a clips no vistos (100% de supervivencia en 54 clips held-out, 162 rollouts).
- Validación en simulación MuJoCo antes de despliegue en hardware: ejecutar los bancos de evaluación incluidos (`v7_panel_benchmark.json`, `v7_honest_motion_audit.json`) para comprobar supervivencia, deriva y F1 de contacto antes de transferir la política al robot.
- Investigación en sim2real y randomización de dominio: usar las políticas de ablación (`v7_ablation_stateless_h1.onnx`) y los bancos con DR completo para estudiar el efecto del historial y de la randomización en la robustez de la locomoción.
- Robótica educativa y prototipado en placas embebidas: desplegar la política en RK3566 o Raspberry Pi CM4/CM5 con `onnxruntime`, aprovechando el bajo coste computacional y el tamaño reducido del modelo.
- Fútbol robótico visuomotor: emplear `headcam_act_soccer_policy_v4.onnx` para control basado en cámara de cabeza (RGB 64×64 + propiocepción) en tareas de contacto con balón (100% de contacto y 75% de goles en 20 semillas de test).
- Benchmarking de políticas de control: comparar variantes v3, v4, v5 y v7 con las métricas publicadas (RMSE, supervivencia, F1 de contacto, deriva) para seleccionar la política adecuada a cada plataforma.

## Benchmarks y rendimiento

| Modelo / Suite | Tamano | Obs -> Act | Supervivencia (All / Loco) | Loco Net Disp (CI95) | Signed Proj (CI95) | H-18mm / GRF-18mm F1 | RMSE overall (Loco / Expr) | Viol. env. XL330 (All / Loco) | CPU 1 hilo (C++20 / Python) |
|---|---|---|---|---|---|---|---|---|---|
| `v7_pi_fast` (78 held-out, 234 runs) | 819 KiB | 330-D -> 15-D | 100,0% / 100,0% | 0,903 [0,84, 0,98] | 0,682 [0,58, 0,78] | 0,578 [0,54, 0,62] / 0,535 | 12,84° (17,36° / 5,99°) | 2,2% (3,6%) | 11,56 µs (86,5 kHz) / 15,1 µs (66,1 kHz) |
| `v7_pi_fast` (54 held-out sin tocar, 162 runs) | 819 KiB | 330-D -> 15-D | 100,0% / 100,0% | 0,971 [0,87, 1,08] | 0,731 [0,62, 0,83] | 0,584 [0,53, 0,63] / 0,514 | 12,03° (17,14° / 5,65°) | 1,5% (2,7%) | 11,56 µs / 15,1 µs |
| `v7_pi_fast` (DR completo plano / pendiente ±4°/±3°) | 819 KiB | 330-D -> 15-D | 98,6% / 91,7% (98,0% / 90,2% loco) | 0,840 / 0,844 | 0,631 / 0,612 [0,43, 0,85] | 0,543 / 0,521 | 15,70° / 16,41° | 5,4% (7,5%) / 6,7% (9,0%) | 11,56 µs / 15,1 µs |
| `v7_pi_fast` (banco bruto sin filtrar) | 819 KiB | 330-D -> 15-D | 100,0% (72/72) | 0,797 [0,74, 0,84] | 0,667 [0,52, 0,78] | 0,615 [0,56, 0,67] / 0,589 | 14,72° (20,52° / 8,92°) | 3,1% (6,1%) | 11,56 µs / 15,1 µs |
| `v7_ablation_stateless_h1` (H-1, 500 iter) | 820 KiB | 330-D masked | 100,0% / 86,1% / 83,3% (100% / 80,4% / 78,4% loco) | 0,780 / 0,840 / 0,781 | 0,678 / 0,717 / 0,584 | 0,622 / 0,605 (nom) | 13,94° / 14,92° / 15,78° | 2,0% (2,8%) nom / 5,8% (7,8%) pendiente | — |
| `v4_pi_fast` (filtrado / bruto) | 521 KiB | 124-D -> 15-D | 100,0% (72/72) | 0,112 / 0,112 (RIP) | 0,072 / 0,069 | 0,000 / 0,147 | 6,83° (8,19° / 3,53°) | 2,0% (2,8%) | 23 µs (41,1 kHz Python) |
| `v5_expressive` (filtrado / bruto) | 5,03 MiB | 126-D -> 15-D | 100,0% (72/72) | 0,063 / 0,067 (RIP) | 0,021 / 0,023 | 0,000 / 0,142 | 7,73° (9,30° / 3,91°) | 0,3% (0,4%) | 240 µs (4,1 kHz Python) |
| `v3_5k` | 5,01 MiB | 120-D -> 14-D | 84/85 legacy 14-DOF | — | — | — | 4,57° legacy | — | — |
| `headcam_act_soccer_policy_v4` | 3,44 MiB | RGB 64×64 + 36-D -> acciones | 100% (20/20) | 0,862 m de avance | — | 100% contacto con balón | — | — | 75% de goles en 20 semillas; 0% cegado; 32,0 cm de separación lateral |

Auditoría de movimiento estándar de 72 rollouts (`microduck-bench --motion-audit`): Honest Gate = PASS, supervivencia 100,0% (72/72), desplazamiento neto de locomoción 0,802 [0,764, 0,836], elevación de pie 1,413×, F1 de swing 0,622 (0,657 global), deriva 0,082 m, deslizamiento en apoyo 0,023 m/s (0,015 m/s global), RMSE global 14,52° (20,13° loco / 8,92° expr), Running-in-Place = False.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo corre en CPU. El ONNX de 819 KiB cabe en memoria de cualquier microcontrolador o SBC.
- GPU recomendadas: no requiere GPU; validado en CPU de un solo hilo (11,56 µs en C++20, 15,1 µs en Python).
- Cabe en consumer GPU y en placas embebidas: sí, en RK3566, Raspberry Pi CM4/CM5 y cualquier CPU con `onnxruntime`.
- Opciones de despliegue: `onnxruntime` (librería declarada), con bindings en C++20 y Python; el repositorio incluye sandbox local y Duck Brain v2.
- Latencia y throughput estimados: 11,56 µs por inferencia (86,5 kHz) en C++20 y 15,1 µs (66,1 kHz) en Python para `v7_pi_fast`; 23 µs (41,1 kHz) para `v4_pi_fast`; 240 µs (4,1 kHz) para `v5_expressive`.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / historial | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `v7_pi_fast` (este modelo) | 819 KiB | Historial de 5 ticks (100 ms a 50 Hz) | 100% supervivencia held-out; 98,0% loco con DR plano; 11,56 µs C++20 | Apache 2.0 | Hugging Face + GitHub |
| `v4_pi_fast` | 521 KiB | 124-D, sin historial | 100% supervivencia; locomoción en Running-in-Place (net disp 0,112); 23 µs Python | Apache 2.0 | Incluido en el mismo repo |
| `v5_expressive` | 5,03 MiB | 126-D, sin historial | 100% supervivencia; locomoción en Running-in-Place (net disp 0,063); 240 µs Python | Apache 2.0 | Incluido en el mismo repo |
| `v3_5k` | 5,01 MiB | 120-D -> 14-D | 84/85 legacy 14-DOF; RMSE 4,57° legacy | Apache 2.0 | Incluido en el mismo repo |

No se dispone de comparación con políticas de terceros para el mismo robot en la información proporcionada.

## Limitaciones y advertencias

- Validación en hardware físico pendiente de entrega de unidades: todos los resultados son de simulación MuJoCo a 50 Hz con física BAM M6.
- Trade-off cinemático conocido: la holgura anticipatoria produce un RMSE de locomoción de 17,4°–20,1° y un error de guiñada solo-IMU de 29,9° de media (179,4° máximo) en clips de giro rápido.
- El error de guiñada en giros rápidos puede ser crítico en aplicaciones que requieran orientación precisa sin sensores adicionales.
- Sesgos conocidos: no disponible (modelo de control, no de lenguaje).
- Riesgo de alucinación: no aplica en el sentido lingüístico; sí existe riesgo de generalización fuera de la distribución de los clips de entrenamiento y de las condiciones de DR evaluadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de cambios; no se documentan restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación (diciembre de 2026) indica un proyecto muy reciente con poca validación externa.
- La política visuomotora de fútbol solo se validó en 20 semillas de test y con cámara RGB 64×64, lo que limita su robustez ante cambios de iluminación o resolución.

## Enlaces

- Hugging Face: https://huggingface.co/SilentMrE/microduck-universal-duckmotion
- Showcase y explorador de benchmarks: https://huggingface.co/spaces/SilentMrE/microduck-universal-duckmotion-showcase
- Gemelo 3D interactivo en navegador: https://silentmre-microduck-universal-duckmotion-showcase.static.hf.space/twin.html
- Código fuente, Duck Brain v2 y sandbox local: https://github.com/eric-rolph/microduck-robot-brain
- Plantilla Gradio Space: https://huggingface.co/spaces/SilentMrE/microduck-duckmotion-live
