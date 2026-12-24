# SilentMrE/microduck-universal-duckmotion

## Resumen

Microduck Universal DuckMotion es un paquete de políticas de control entrenadas mediante aprendizaje por refuerzo y exportadas a ONNX para el robot bípedo Microduck de Pollen Robotics, en sus variantes de 15 grados de libertad (mouth-v1, con pico actuado) y 14 grados de libertad (legacy). El modelo convierte una observación de 330 dimensiones (estado del robot, historial de 5 ticks y objetivo de movimiento) en comandos de 15 dimensiones de articulación a 50 Hz. Lo publica el usuario SilentMrE (repositorio de código asociado: eric-rolph/microduck-robot-brain) en diciembre de 2026.

El repositorio incluye tres bloques: el par de checkpoints Pareto de Universal DuckMotion v7 (819,1 KiB y 820,9 KiB) para seguimiento de movimiento de cuerpo completo, una política visuomotora jerárquica de fútbol (1,64 MiB) que emite comandos de alto nivel de 4 dimensiones sobre políticas congeladas de velocidad y chut, y un detector de cámara frontal para RK3566 en FP32, INT8 y RKNN (2,70 MiB y 3,72 MiB) entrenado íntegramente con renders sintéticos de MuJoCo.

Su relevancia radica en que empaqueta pesos verificados por SHA-256, bancos de evaluación retenidos (51 clips) y artefactos listos para el SoC RK3566 del robot, con métricas de auditoría reproducibles. Todas las mediciones son de simulación MuJoCo a 50 Hz en hosts x86_64/CUDA; el desplazamiento al hardware físico RK3566 (Cortex-A55 y NPU de 0,8 TOPS) está sin medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de redes neuronales para control robótico (PPO con warm-start y DAgger para DuckMotion; política jerárquica de alto nivel para visuomotor; detector de objetos convolucional para la cámara frontal). No se detalla la topología interna de las redes. |
| Parametros totales | No disponible en número de parámetros; tamaños de fichero: 819,1 KiB y 820,9 KiB (DuckMotion v7), 1,64 MiB (visuomotor v5), 2,70 MiB (detector INT8), 3,72 MiB (detector RKNN) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica como ventana de texto; historial de 5 ticks a 50 Hz (100 ms) en DuckMotion v7 y observación de 330 dimensiones |
| Tipos de cuantizacion | FP32 e INT8 (detector de cámara frontal); pesos DuckMotion y visuomotor distribuidos en ONNX sin cuantizar |
| Idiomas soportados | No disponible (modelo de control robótico, sin capacidades de lenguaje) |
| Licencia | Apache-2.0 para el código y CC-BY-NC-4.0 para los pesos (licencia compuesta `apache-2.0-code-cc-by-nc-4.0-weights`) |
| Formato de pesos | ONNX (ONNX Runtime), RKNN (NPU Rockchip RK3566) y NPZ para bancos de evaluación |

## Arquitectura y entrenamiento

DuckMotion v7 es un controlador de seguimiento de movimiento de cuerpo completo que mapea una observación de 330 dimensiones a 15 comandos articulares, con historial de 5 ticks a 50 Hz. Se entrenó con una secuencia multi-etapa de PPO con warm-start más DAgger (`... -> v7_r9_full_dr -> v7_r16_unified -> v7_r39_direct_anneal`), no con un entrenamiento desde cero de un solo comando. El repositorio conserva checkpoints legacy (`v3_5k` de 14 DOF, `v4_mouth_v1`, `v5_expressive`) para paridad de ablación; los checkpoints sin estado `v4`/`v5` fallan la auditoría `motion_audit.py` con `rip=True` y `sndr` de 0,06 a 0,08. Se publican dos checkpoints Pareto porque ninguno supera simultáneamente la puerta inmutable de locomoción y el estrés de slew hardware de 0,24 rad/tick: `v7_pi_fast` (pasa la auditoría, `rip=False`) y `v7_r39_slew_safe` (falla la auditoría, `rip=True`, pero sobrevive al slew en el 98,6 % de los casos).

La política visuomotora de fútbol v5 es de alto nivel: emite un comando visual de 4 dimensiones (`[vx, vy, vyaw, kick_prob]`) que se ejecuta sobre las políticas congeladas `velocity_mouth_v1.onnx` y `ball_kick_left_mouth_v1.onnx` a 50 Hz, por lo que no realiza control de equilibrio de extremo a extremo (la supervivencia de equilibrio se mantiene en el 100 % incluso a ciegas). El detector de cámara frontal se entrenó y calibró en INT8 al 100 % sobre renders sintéticos de MuJoCo con 6 clases (`ball`, `person`, `goalpost`, `block_tower`, `cone`, `obstacle`).

## Capacidades

- Seguimiento de movimiento de cuerpo completo para bípedo de 15 DOF (y 14 DOF legacy) a 50 Hz con 5 ticks de historial.
- Motor de locomoción y marcha con métricas auditadas de supervivencia, NDR y precisión de swing.
- Control expresivo separado (clips de cabeceo, saludo y similares) con RMSE específico.
- Política de fútbol guiada por visión: genera comandos de velocidad y probabilidad de chut de 4 dimensiones sobre controladores congelados.
- Detección de objetos en cámara frontal en 6 clases, con variantes ONNX FP32, ONNX INT8 y RKNN para NPU.
- Robustez a perturbaciones evaluada: pendiente de ±5°, empujón de 1 A con retardo de 2° y 40 ms, y retardo de 60 ms.
- Inferencia en CPU de escritorio de baja latencia (11,56 µs en C++ y 20,1 µs p50 en Python con ORT 1.30.0, un hilo, AMD Zen 5).
- No tiene capacidades de lenguaje, visión general, audio, tool calling ni razonamiento simbólico.

## Casos de uso

- Control locomotor del Microduck en producción: cargar `universal_duckmotion_v7_pi_fast.onnx` en el robot para caminar hacia objetivos de velocidad con la puerta `motion_audit.py` en PASS, útil como política base verificable antes de la entrega de unidades.
- Seguimiento de coreografías expresivas: usar los clips de la categoría expresiva del banco retenido para cabeceos, saludos y animaciones de pico con RMSE de 8,21° (v7_pi_fast) o 9,90° (slew_safe), minimizando la deriva de puntería.
- Demostración de fútbol robotizado: la política visuomotora v5 más los controladores congelados de velocidad y chut permite a un Microduck localizar el balón, orientarse y chutar, con una tasa nominal de 25/30 en el baseline local.
- Detección de obstáculos y personas a bordo del RK3566: el detector INT8 (2,70 MiB) corre en la NPU de 0,8 TOPS del robot para evitar bloqueos y seguir balones en tiempo real; se recomienda reentrenar con `scripts/day1_real_camera_finetune.py` al recibir hardware real.
- Gemelo digital y validación en simulación: el Space interactivo y el gemelo cinemático en navegador permiten validar la combinatoria de políticas, puertas de auditoría y estrés de slew sin hardware físico, reduciendo el coste de iteración.
- Integración en el stack Duck Brain v2: los ONNX se cargan con ONNX Runtime 1.30.0 tanto en C++20 (`robotd`) como en Python, con latencias de 11,56 µs y 20,1 µs p50 respectivamente, aptas para bucles de control a 50 Hz en CPU de escritorio.
- Investigación en transferencia sim-a-real: el paquete expone checkpoints Pareto con métricas separadas de locomoción y expresión, útil para reproducir ablaciones (`v3_5k`, `v4_mouth_v1`, `v5_expressive`) y estudiar la brecha entre simulación y RK3566.

## Benchmarks y rendimiento

Resultados del par DuckMotion v7 sobre el banco retenido de 51 clips (24 de locomoción, 27 expresivos), con 24×3 = 72 rollouts por checkpoint:

| Checkpoint | Tamano | `motion_audit.py` | Loco / Expr RMSE | Loco NDR / `sndr` | Swing F1 (H / GRF) | `p95 \|da\|` / Torque Viol | Slew 0.24 Surv (All / Loco) | ±5° / 1A+2°+40ms / 60ms Lag (All) |
|---|---|---|---|---|---|---|---|---|
| `v7_pi_fast` (`v7_r16_unified`) | 819,1 KiB | PASS (`rip=False`) | 21,41° / 8,21° (panel 19,42° / 7,18°) | 1,098 / 0,815 | 0,647 / 0,567 | 1,850 / 1,82 % | 61,1 % / 37,8 % | 20,8 % / 38,9 % / 37,5 % |
| `v7_r39_slew_safe` (`v7_r39_direct_anneal`) | 820,9 KiB | FAIL (`rip=True`) | 17,07° / 9,90° (panel 16,05° / 9,30°) | 0,606 / 0,564 | 0,240 / 0,592 | 0,220 / 0,00 % | 98,6 % / 97,8 % | 84,7 % / 90,3 % / 83,3 % |

Evaluación completa de 51 clips para `v7_r16_unified` sin límites (153 rollouts): 98,0 % de supervivencia global (95,8 % locomoción / 100,0 % expresión), NDR de locomoción 1,055 [0,932; 1,170], NDR con signo 0,756 [0,544; 0,946], elevación de pie 1,460×, RMSE de locomoción 18,26° (20,17° pierna / 11,94° cabeza) frente a 6,42° de expresión, deriva de guiñada solo IMU de 31,06° de media (máximo 179,81°) y CoT mecánico de 5,83.

Visuomotor v5 (Windows 11, MuJoCo 3.13.0, OpenGL, ORT 1.30.0): 83,3 % (25/30) de tasa nominal de gol frente al 73,3 % (22/30) del profesor privilegiado local; 70,0 % de media OOD en 9 modos (40 % en oscuro/brillante); 100 % de supervivencia; 0 % / 0 % de goles a ciegas; separación de dirección lateral de 0,407 m; 0,294 ms p50 en CPU Zen 5 de un hilo. En Linux con MuJoCo 4.2.0/EGL el mismo ONNX puntuó 93,3 % nominal frente al 86,7 % del profesor y 78,9 % OOD, diferencias atribuidas a la física de MuJoCo 4.2 y al uso de EGL frente a OpenGL.

Detector de cámara frontal INT8: mAP50 = 0,935 y mAP50-95 = 0,771 sobre 400 frames sintéticos; 5,45 ms en CPU Zen 5 de un hilo. El chequeo inicial RKNN de 64 frames en simulador x86_64 dio mAP50 = 0,986 pero solo cubrió 3 de las 6 clases (ball, person, block_tower).

## Requisitos de hardware

- VRAM estimada: no disponible; los modelos son muy pequeños (819,1 KiB–3,72 MiB) y cabe esperar ejecución en CPU o NPU sin GPU dedicada, aunque no se publican mediciones de memoria.
- GPU recomendadas: la model card no fija GPU; las mediciones se realizaron en hosts x86_64/CUDA y en CPU AMD Zen 5 de un solo hilo. No se reportan datos de A100, H100 o RTX 4090.
- ¿Cabe en GPU de consumo? Prácticamente cualquier GPU de consumo la ejecuta por tamaño de modelo, pero no hay datos de rendimiento en ninguna GPU concreta; el objetivo declarado es el SoC RK3566 (Cortex-A55 + NPU 0,8 TOPS), cuyas latencias están sin medir hasta recibir hardware.
- Opciones de despliegue: ONNX Runtime (versión 1.30.0 en las pruebas) en C++20 (`robotd`) y Python; runtime RKNN para la NPU RK3566. No hay pruebas con vLLM, llama.cpp, Ollama o TGI (no son aplicables a control robótico).
- Latencia y throughput: DuckMotion 11,56 µs (86,5 kHz) en C++20 `robotd` y 20,1 µs p50 (46,8 kHz) en Python con ORT 1.30.0, un hilo, AMD Zen 5 x86_64; detector INT8 5,45 ms en Zen 5; visuomotor 0,294 ms p50. Todas las cifras son de escritorio, no de RK3566.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Microduck Universal DuckMotion v7 (este) | Política RL/ONNX para bípedo de 15 DOF | 819,1 KiB / 820,9 KiB | Historial de 5 ticks (100 ms) | Loco RMSE 21,41° y Expr 8,21° (pi_fast); 98,0 % supervivencia | Apache-2.0 código / CC-BY-NC-4.0 pesos | Hugging Face + GitHub |
| `.onnx` sin datos públicos | Política RL para bípedo de 15 DOF | No disponible | No disponible | No disponible | No disponible | No disponible |
| `.onnx` sin datos públicos | Política RL para bípedo de 15 DOF | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada modelos directamente comparables de otros autores para el mismo robot Microduck; por tanto, la comparativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Ámbito solo simulación: todas las métricas y tiempos se midieron en MuJoCo a 50 Hz en x86_64/CUDA; la transferencia al RK3566 físico y las latencias en Cortex-A55/NPU están sin medir hasta la entrega de unidades.
- Licencia compuesta restrictiva: el código es Apache-2.0 pero los pesos son CC-BY-NC-4.0, lo que impide uso comercial de los pesos sin permiso del autor (véase el NOTICE en el repositorio de código).
- Ningún checkpoint supera simultáneamente la puerta inmutable `motion_audit.py` y el estrés de slew de 0,24 rad/tick; `v7_pi_fast` pasa la auditoría pero sobrevive al slew solo en el 61,1 % global (37,8 % locomoción) y `v7_r39_slew_safe` falla la auditoría (`rip=True`).
- Deriva de guiñada considerable con solo IMU: 31,06° de media y hasta 179,81° en el banco completo, lo que limita el seguimiento de rumbo prolongado sin otra fuente de orientación.
- La política visuomotora v5 no controla el equilibrio de extremo a extremo (delega en políticas congeladas), y su tasa OOD cae al 40 % en condiciones oscuras o muy brillantes y a 0 % de goles cuando la visión falla.
- El detector de cámara frontal se entrenó y calibró al 100 % sobre renders sintéticos; debe ajustarse con `scripts/day1_real_camera_finetune.py` en hardware real, y el chequeo RKNN inicial solo cubrió 3 de las 6 clases.
- No hay información sobre sesgos, idiomas ni comportamiento fuera de las condiciones de evaluación publicadas; el modelo no está diseñado para tareas de lenguaje o visión general.
- Sensibilidad a versiones: MuJoCo 4.2.0/EGL y MuJoCo 3.13.0/OpenGL dieron tasas de gol muy distintas (93,3 % frente a 83,3 %) con el mismo ONNX, lo que indica dependencia de la física y del renderizado del simulador.

## Enlaces

- Hugging Face: https://huggingface.co/SilentMrE/microduck-universal-duckmotion
- Space de demostración y benchmarks: https://huggingface.co/spaces/SilentMrE/microduck-universal-duckmotion-showcase
- Gemelo 3D en navegador (surrogate cinemático): https://silentmre-microduck-universal-duckmotion-showcase.static.hf.space/twin.html
- Repositorio de código, Duck Brain v2 y kit de hardware: https://github.com/eric-rolph/microduck-robot-brain
- Licencia y NOTICE: https://github.com/eric-rolph/microduck-robot-brain/blob/main/NOTICE
- Ficha del estado (auto-etiquetas): tags `robotics`, `reinforcement-learning`, `mujoco`, `onnx`, `microduck`, `pollen-robotics`, `motion-tracking`, `biped`, `onnxruntime` en la model card.
