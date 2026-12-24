# SilentMrE/microduck-universal-reactor

## Resumen

Microduck Universal Reactor es un paquete de políticas de control entrenadas con aprendizaje por refuerzo y distribuidas en formato ONNX para el robot bípedo Microduck de Pollen Robotics (configuración `15-DOF mouth-v1` de diciembre de 2026, con pico actuado, y la variante heredada `14-DOF`). Lo publica el usuario SilentMrE en Hugging Face y el código fuente asociado vive en el repositorio `eric-rolph/microduck-robot-brain`. El problema que resuelve es el control de locomoción, seguimiento de captura de movimiento (mocap), misiones expresivas y conducción visuomotora de un bípedo pequeño, todo en un único repositorio ligero (0,1 GB) con pesos congelados y verificados por SHA-256.

El paquete incluye tres familias de artefactos: el par Pareto Universal DuckMotion v7 (dos checkpoints ONNX de unos 820 KiB cada uno que mapean una historia de 5 ticks de 330 dimensiones a 15 articulaciones), una política visuomotora jerárquica de fútbol v5 de 1,64 MiB que emite comandos de alto nivel de 4 dimensiones sobre políticas de velocidad y chut congeladas, y un detector de cámara de cabeza para el SoC RK3566 en versiones ONNX FP32, ONNX INT8 (2,70 MiB) y RKNN INT8 (3,72 MiB).

Su relevancia radica en que demuestra un flujo completo de entrenamiento en simulación (MuJoCo a 50 Hz), auditoría reproducible de métricas y exportación a formatos desplegables en hardware embebido, aunque todas las métricas publicadas son de simulación en hosts x86_64/CUDA y los tiempos en el ARM Cortex-A55 del RK3566 están sin medir hasta la recepción del hardware.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Políticas de control por aprendizaje por refuerzo (PPO + DAgger con warm-start multi-etapa) exportadas a ONNX; política visuomotora cabezal de 4-D; detector de objetos convolucional sintético para RK3566. No es un modelo de lenguaje. |
| Parámetros totales | No disponible (el paquete se distribuye como pesos ONNX; el checkpoint DuckMotion v7 `pi_fast` ocupa 819,1 KiB y `r39_slew_safe` 820,9 KiB; la política visuomotora v5 ocupa 1,64 MiB) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica como ventana de texto; el controlador DuckMotion usa historia de 5 ticks con entrada de 330 dimensiones a 50 Hz |
| Tipos de cuantización | ONNX FP32 e INT8 calibrado (detector RK3566); RKNN INT8 para NPU RK3566 |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | Código Apache 2.0, pesos CC BY-NC 4.0 (`apache-2.0-code-cc-by-nc-4.0-weights`) |
| Formato de pesos | ONNX (ONNX Runtime), RKNN (RK3566) |

## Arquitectura y entrenamiento

El paquete combina tres componentes con naturalezas distintas. El primero, Universal DuckMotion v7, es un par de políticas de control entrenadas mediante una secuencia PPO + DAgger con warm-start multi-etapa (`v7_r9_full_dr -> v7_r16_unified -> v7_r39_direct_anneal`), no un entrenamiento desde cero, que consume una historia de 5 ticks de 330 dimensiones y produce comandos de 15 articulaciones. Se incluyen dos checkpoints por compromiso Pareto: `universal_duckmotion_v7_pi_fast.onnx` (`v7_r16_unified`), que aprueba la puerta de locomoción `motion_audit.py` con `rip=False`, y `universal_duckmotion_v7_r39_slew_safe.onnx` (`v7_r39_direct_anneal`), que falla esa puerta con `rip=True` pero sobrevive al estrés de slew `0,24 rad/tick` en el 98,6 % de los casos frente al 61,1 % del anterior.

El segundo, la política visuomotora jerárquica de fútbol v5, no controla el equilibrio de las 15 articulaciones de forma extremo a extremo: emite un comando visual de alto nivel de 4 dimensiones (`[vx, vy, vyaw, kick_prob]`) que se ejecuta sobre las políticas congeladas a 50 Hz `velocity_mouth_v1.onnx` y `ball_kick_left_mouth_v1.onnx`, lo que explica que la supervivencia de equilibrio sea del 100 % incluso en modo ciego. El tercero, el detector de cámara de cabeza RK3566 v2, se entrenó y calibró al INT8 únicamente con renders sintéticos de MuJoCo sobre 6 clases (`ball`, `person`, `goalpost`, `block_tower`, `cone`, `obstacle`), con 400 fotogramas para la evaluación ONNX INT8 y 64 fotogramas para la comprobación inicial del simulador RKNN en x86_64, que cubrió solo 3 de las 6 clases.

## Capacidades

- Locomoción bípeda a 50 Hz con 15 grados de libertad (incluido el pico actuado en la configuración `15-DOF mouth-v1`) y compatibilidad heredada con `14-DOF`.
- Seguimiento de captura de movimiento (mocap) mediante una entrada de historia de 5 ticks de 330 dimensiones.
- Ejecución de clips expresivos: el rendimiento expresivo se reporta por separado del de locomoción (RMSE de 6,42° en expresivo frente a 18,26° en locomoción para `v7_r16_unified`).
- Locomoción robusta con supervivencia del 98,0 % en el banco retenido completo de 51 clips (153 rollouts sin recorte), con 1,460× de elevación de pie y un coste mecánico de transporte de 5,83.
- Control visuomotor de alto nivel para fútbol: trayectorias `[vx, vy, vyaw, kick_prob]` con chut integrado sobre políticas congeladas, con 100 % de supervivencia de equilibrio.
- Detección de objetos en cámara de cabeza sobre 6 clases con `mAP50 = 0,935` y `mAP50-95 = 0,771` en ONNX INT8 sobre 400 fotogramas.
- Ejecución en CPU de un solo hilo: 11,56 µs (86,5 kHz) en C++20 `robotd` y 20,1 µs p50 (46,8 kHz, ORT 1.30.0) en Python sobre AMD Zen 5 x86_64.
- Sin capacidades de texto, visión generalista, tool calling ni razonamiento multi-paso: es un paquete de políticas robóticas, no un modelo fundacional.

## Casos de uso

- **Demostración interactiva en navegador y gemelo 3D:** el repositorio apunta a un Space de Hugging Face y a un gemelo cinemático 3D estático (`twin.html`); sirve para inspeccionar el retargeting de mocap y la física del balón sin hardware físico, gracias a que los checkpoints pesan menos de 1 MiB.
- **Control de locomoción en el Microduck real:** el checkpoint `v7_pi_fast` supera la puerta `motion_audit.py` y alcanza un 95,8 % de supervivencia en clips de locomoción, por lo que es la opción para el control base del bípedo una vez llegue la unidad.
- **Control con límites estrictos de slew:** el checkpoint `v7_r39_slew_safe` mantiene un `p95 |da|` de 0,220 y un 0 % de violaciones de par, con un 98,6 % de supervivencia al slew de 0,24 rad/tick, útil cuando el actuador no tolera cambios bruscos aunque se sacrifique el 0 % de fallo en `motion_audit.py`.
- **Misiones expresivas y demostrativas:** el paquete incluye clips expresivos separados de los de locomoción, con RMSE expresivo de 6,42° a 8,21°, orientados a rutinas de saludo, inclinación o gestos con pico actuado en eventos y demostraciones.
- **Fútbol autónomo de bajo nivel de cómputo:** la política visuomotora v5 obtiene un 83,3 % (25/30) de tasa de gol nominal en el baseline local reproducido y un 70,0 % en media OOD de 9 modos, con 100 % de supervivencia, lo que permite competiciones de robots con un presupuesto de cómputo mínimo (0,294 ms p50 en CPU Zen 5 de un hilo).
- **Detección de balón, personas y obstáculos en la cámara de cabeza:** el detector INT8 de 2,70 MiB ofrece `mAP50 = 0,935` sobre renders sintéticos, suficiente para cerrar el bucle de la política de fútbol cuando una imagen de la cámara de cabeza es la única entrada sensorial.
- **Despliegue en NPU RK3566:** los artefactos `.rknn` (3,72 MiB) están preparados para la NPU de 0,8 TOPS del RK3566, aunque los tiempos en dispositivo están sin medir, por lo que su uso en producción requiere primero la validación con `scripts/day1_real_camera_finetune.py` sobre fotogramas reales de cámara.

## Benchmarks y rendimiento

### Universal DuckMotion v7 (`24×3 = 72` rollouts)

| Checkpoint (SHA-256) | Tamaño | `motion_audit.py` | RMSE loco / expr | NDR loco / `sndr` | F1 swing (H / GRF) | `p95 \|da\|` / violación de par | Slew 0,24 (todo / loco) | Pendiente ±5° / 1A+2°+40 ms / lag 60 ms |
|---|---|---|---|---|---|---|---|---|
| `v7_pi_fast` (`8c468dc0f65e4a6e`) | 819,1 KiB | PASS (`rip=False`) | 21,41° / 8,21° (panel 19,42° / 7,18°) | 1,098 / 0,815 | 0,647 / 0,567 | 1,850 / 1,82 % | 61,1 % / 37,8 % | 20,8 % / 38,9 % / 37,5 % |
| `v7_r39_slew_safe` (`705309450aa55637`) | 820,9 KiB | FAIL (`rip=True`) | 17,07° / 9,90° (panel 16,05° / 9,30°) | 0,606 / 0,564 | 0,240 / 0,592 | 0,220 / 0,00 % | 98,6 % / 97,8 % | 84,7 % / 90,3 % / 83,3 % |

Banco retenido completo de 51 clips sin recorte (`v7_r16_unified`, 153 rollouts): 98,0 % de supervivencia global (95,8 % locomoción / 100 % expresivo), NDR de locomoción 1,055 [0,932; 1,170], NDR con signo 0,756 [0,544; 0,946], 1,460× de elevación de pie, RMSE de locomoción 18,26° (20,17° pierna / 11,94° cabeza) frente a 6,42° expresivo, deriva de yaw solo con IMU de 31,06° de media (179,81° máx.) y coste mecánico de 5,83.

### Política visuomotora de fútbol v5

| Entorno | Tasa de gol nominal | OOD (9 modos) | Supervivencia | Chuts a ciegas | Decalaje lateral |
|---|---|---|---|---|---|
| Local (Windows 11, MuJoCo 3.13.0, OpenGL, ORT 1.30.0) | 83,3 % (25/30) vs. 73,3 % (22/30) del profesor privilegiado | 70,0 % (40 % oscuro/brillante) | 100 % | 0 % / 0 % | 0,407 m |
| Colab Linux (MuJoCo 4.2.0, EGL) | 93,3 % vs. 86,7 % del profesor | 78,9 % | 100 % | 0 % / 0 % | No disponible |

La diferencia entre ambos entornos se atribuye a las diferencias de física entre MuJoCo 4.2 y 3.13 y de iluminación entre EGL y OpenGL, no al ONNX.

### Detector de cámara de cabeza RK3566 v2

| Artefacto | Precisión | Notas |
|---|---|---|
| `head_camera_detector_v2_320_int8.onnx` (2,70 MiB, SHA-256 `7ba4fea51d218349`) | `mAP50 = 0,935` / `mAP50-95 = 0,771` | 400 fotogramas, 6 clases, 5,45 ms en CPU Zen 5 de 1 hilo |
| `head_camera_detector_v2_rk3566_int8.rknn` (3,72 MiB, SHA-256 `1ec5e5c129707eaf`) | `mAP50 = 0,986` | 64 fotogramas, solo 3 de 6 clases (`ball`, `person`, `block_tower`), simulador x86_64 |

## Requisitos de hardware

- **Inferencia en CPU de escritorio:** el paquete está diseñado para ejecutarse sin GPU; el controlador DuckMotion corre a 11,56 µs (86,5 kHz) en C++20 `robotd` y 20,1 µs p50 en Python con ORT 1.30.0 sobre AMD Zen 5 x86_64 de un hilo. La política visuomotora v5 tarda 0,294 ms p50 y el detector INT8 5,45 ms en la misma CPU.
- **Requisito de memoria:** el repositorio completo ocupa 0,1 GB; los pesos individuales van de 819 KiB a 3,72 MiB, por lo que caben en cualquier CPU, incluida una Raspberry Pi, y en GPU consumer sin problema.
- **GPU recomendadas:** no disponibles ni necesarias para inferencia; las métricas se midieron en un host x86_64 con CUDA, pero el modelo se distribuye como ONNX y se ejecuta en CPU.
- **Hardware objetivo:** SoC RK3566 con ARM Cortex-A55 y NPU de 0,8 TOPS. Los tiempos en ese SoC están sin medir hasta la recepción de la unidad física.
- **Opciones de despliegue:** ONNX Runtime (Python y C++20 `robotd`), RKNN en la NPU RK3566, y el simulador MuJoCo (versiones 3.13.0 y 4.2.0 verificadas). No hay soporte publicado para vLLM, llama.cpp ni TGI porque no es un modelo de lenguaje.
- **Latencia y throughput:** en simulación a 50 Hz el bucle de control tiene margen sobrado en CPU de escritorio; la latencia real en el microcontrolador o SoC embebido no está publicada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Control | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Microduck Universal Reactor (este paquete) | Políticas RL ONNX para bípedo Microduck | 0,8–1,6 MiB por checkpoint | 15-DOF (mouth-v1) y 14-DOF; comandos visuales 4-D | Código Apache 2.0, pesos CC BY-NC 4.0 | Hugging Face, 0 descargas, 0 likes |
| Checkpoints heredados v3_5k (`14-DOF`), v4_mouth_v1 y v5_expressive del mismo repositorio | Misma familia, versiones anteriores | Similares | 14-DOF / mouth-v1 | Misma licencia | Archivados en subdirectorios del mismo repo |
| Políticas base MuJoCo referenciadas (`velocity_mouth_v1`, `ball_kick_left_mouth_v1`) | Controladores congelados de bajo nivel | No disponible | Velocidad y chut | No disponible | Empaquetadas en el mismo repositorio |
| Otros modelos de control bípedo open source | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han localizado alternativas públicas comparables de otros autores en la información proporcionada; la única comparación posible es interna al propio repositorio y a sus checkpoints archivados.

## Limitaciones y advertencias

- **Alcance exclusivamente de simulación:** todas las métricas y tiempos se midieron en MuJoCo a 50 Hz en hosts x86_64/CUDA; el traslado al RK3566 físico, los tiempos en ARM Cortex-A55 y en la NPU de 0,8 TOPS están sin medir hasta la entrega de la unidad.
- **Licencia no comercial de los pesos:** el código es Apache 2.0 pero los pesos son CC BY-NC 4.0, por lo que el uso comercial de los pesos requiere autorización expresa; consultar el `NOTICE` enlazado en la model card.
- **Compromiso Pareto no resuelto:** ningún checkpoint supera simultáneamente la puerta inmutable `motion_audit.py` y el estrés de slew de 0,24 rad/tick; `v7_pi_fast` saca un 0 % de violaciones de par, pero solo sobrevive el 37,8 % del slew en locomoción, mientras que `v7_r39_slew_safe` falla la auditoría con `rip=True`.
- **Dependencia de la versión del simulador:** la misma política visuomotora puntúa 83,3 % en MuJoCo 3.13.0 con OpenGL y 93,3 % en MuJoCo 4.2.0 con EGL; los resultados no son portables entre versiones sin recalibrar.
- **Deriva de yaw con IMU:** el banco completo reporta una deriva de yaw por solo IMU de 31,06° de media y 179,81° máxima, relevante para misiones largas sin referencia visual o magnética.
- **Detector entrenado solo con datos sintéticos:** el detector se entrenó y calibró al INT8 únicamente con renders de MuJoCo; la comprobación RKNN cubrió 3 de 6 clases, y la propia model card recomienda ajustar con fotogramas reales mediante `scripts/day1_real_camera_finetune.py` al recibir el hardware.
- **Entrada de cámara ausente o degradada:** la política v5 registra un 0 % de chuts a ciegas y solo un 40 % de la media OOD en condiciones de oscuridad o brillo extremos.
- **Sin capacidades lingüísticas ni de propósito general:** el paquete no incluye modelos de texto, visión generalista ni soporte multilingüe; no debe evaluarse como un modelo fundacional.
- **Popularidad nula:** el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SilentMrE/microduck-universal-reactor
- Space de demostración interactiva: https://huggingface.co/spaces/SilentMrE/microduck-universal-duckmotion-showcase
- Gemelo cinemático 3D en navegador: https://silentmre-microduck-universal-duckmotion-showcase.static.hf.space/twin.html
- Código fuente, Duck Brain v2 y kit de hardware: https://github.com/eric-rolph/microduck-robot-brain
- Aviso de licencia: https://github.com/eric-rolph/microduck-robot-brain/blob/main/NOTICE
- Robot Microduck de Pollen Robotics: https://www.pollen-robotics.com/ (referencia del fabricante enlazada en las etiquetas)
