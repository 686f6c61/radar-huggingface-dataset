# SingularityEdge/FlyDrone-SNN

## Resumen

FlyDrone-SNN es un controlador de vuelo experimental basado en una red neuronal de impulsos (SNN) construida sobre la topología del conectoma de *Drosophila melanogaster* publicado en FlyWire v783. El modelo, desarrollado por SingularityEdge, mapea directamente píxeles de una cámara de profundidad de 16x16 junto con el estado de la IMU a comandos de RPM para un cuadricóptero en el simulador `gym-pybullet-drones`. No es un modelo de lenguaje: es un artefacto de robótica que explora si la estructura de un cerebro biológico de mosca puede servir como política de control end-to-end.

La arquitectura emplea 138.639 neuronas LIF (leaky integrate-and-fire) y 15.091.983 sinapsis dirigidas con signos excitatorios/inhibitorios fijados por el conectoma. El entrenamiento combina un readout lineal FORCE/RLS, DAgger en bucle cerrado y e-prop con actor-crítico. El repositorio ocupa 0,5 GB y se distribuye bajo licencia AGPL-3.0.

Es relevante ahora porque representa un intento auditable y reproducible de validar la hipótesis del "reservorio conectómico" en control robótico, pero el propio autor documenta que las compuertas de vuelo G1-G4 no se superan y que los checkpoints entregados dependen únicamente del readout lineal, no de la plasticidad e-prop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SNN sobre conectoma FlyWire v783 de *Drosophila*; neuronas LIF con sinapsis sign-constrained |
| Parametros totales | 138.639 neuronas LIF, 15.091.983 sinapsis |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de control, no de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica; la model card declara `en` para documentación) |
| Licencia | AGPL-3.0 |
| Formato de pesos | checkpoints `.pkl` (PyTorch) |

## Arquitectura y entrenamiento

La red es una SNN recurrente con dinámica LIF: constante de membrana `tau_mem = 20 ms`, sináptica `tau_syn = 5 ms`, salida `tau_out = 15 ms`, retardo `t_delay = 1.8 ms` y refractario `t_refrac = 2.2 ms`. Los pesos se expresan como `w = sign * theta` con `theta >= 0`, donde el signo lo impone el conectoma. La entrada codifica cámara de profundidad 16x16, IMU en marco corporal (160 canales gaussianos), copia eferente (8) y sesgo (1), totalizando 425 canales no negativos, con un mapa retinotópico R1-6 y un reflejo haltere de 1 salto. La salida agrega 1.299 neuronas descendentes y 1.680 premotoras (2.979 en total), que se mezclan linealmente en comandos `[collective, roll_torque, pitch_torque, yaw_torque]` y luego a RPM de 4 motores mediante un mezclador CF2X fijo.

El entrenamiento usa un profesor PD markoviano críticamente amortiguado a 50 Hz, recolección de dataset con ruido DART, arranque rápido del readout con FORCE/RLS en línea, DAgger offline y en bucle cerrado con e-prop OSTL de 3 saltos, y e-prop actor-crítico con aleatorización de dominio. Los kernels CUDA se implementan en CuPy (`GPUEpropRunner`). Un hallazgo crítico del autor: la inspección de pesos revela que `theta` y `g_in` permanecen en su inicialización en todos los checkpoints entregados, por lo que el rendimiento procede solo del readout lineal RLS y habilitar e-prop lo degrada (de 100% a 55% y luego 0% en `p3_hover_v2`).

## Capacidades

- Control de vuelo end-to-end de un cuadricóptero en simulación `gym-pybullet-drones` a partir de profundidad visual e IMU.
- Inferencia en tiempo real: 255,5 Hz en RTX PRO 6000 Blackwell (3,91 ms/paso) y 69,4 Hz en Tesla T4 (14,41 ms/paso).
- Hover en bucle cerrado con 98,5% de episodios sin choque en 15 s (197/200).
- Codificación de población gaussiana de 16 bins para IMU y copia eferente.
- Reflejo haltere de 1 salto proyectado sobre neuronas premotoras de readout.
- Relay opcional de 1 salto desde lobula VPN (configuración G3-VPN).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en neurociencia computacional: usar el conectoma FlyWire como reservorio fijo para estudiar qué fracción del control es atribuible a la topología frente a un readout lineal entrenado, con controles de grafo barajado preservando grado (pendientes en el repo).
- Benchmark de SNN en robótica: comparar latencia y tasa de choque de una SNN conectómica frente a controladores PD o redes densas en tareas de hover y navegación en PyBullet.
- Estudio de e-prop en bucle cerrado: el repositorio documenta que e-prop degrada la solución RLS, lo que lo convierte en un caso de referencia para diagnosticar inestabilidad de crédito temporal en SNN recurrentes.
- Reproducción de pipelines DAgger con profesor ruidoso: el código incluye `ParallelDroneBatch` y sustitución del profesor DSLPID por un PD markoviano, útil para estudiar colapso de profesores bajo latencia y ruido.
- Docencia en sistemas neuromórficos: el modelo sirve como ejemplo ejecutable de codificación sensorial, dinámica LIF y readout descendente en un entorno de simulación accesible.
- Prueba de concepto de control con cámara de baja resolución: la entrada 16x16 permite evaluar cuánta información visual basta para estabilizar un cuadricóptero, aunque los resultados G3 muestran que la vía visual no llega a las neuronas descendentes con `w_scale_x = 0.5`.

## Benchmarks y rendimiento

| Compuerta | Tarea / condicion | Objetivo | Resultado medido | Estado |
|---|---|---|---|---|
| RT (Blackwell) | Inferencia 1 dron (138k / 15,1M) | >= 50 Hz | 255,5 Hz (3,91 ms/paso) | PASA |
| RT (Tesla T4) | Inferencia 1 dron (138k / 15,1M) | >= 50 Hz | 69,4 Hz (14,41 ms/paso) | PASA |
| G1 | Hover, 15 s, 200 ep | >= 99% sin choque, AGL <= 0,15 m, tilt < 0,30 rad | 98,5% (197/200), AGL = 0,265 m, tilt_p95 = 0,534 rad | FALLA |
| G2 | Navegación lenta (speed=0,35), held-out, 64 ep | choque <= 3%, progreso >= 70% del profesor | 4,7% choque, 0,06 m frente a 4,55 m del profesor (1,4%) | FALLA |
| G3 | Navegación completa (speed=1,0), held-out, 64 ep | choque <= 2%, progreso >= 80% del profesor | 100% choque (60 too_high); con relay VPN: 53,1% choque (34 tilt), 39% progreso | FALLA |
| G4 | Aleatorización de dominio, 64 ep | choque <= 5% | 89,1% pre-P5 y 90,6% post-P5 (profesor: 56,2% choque) | FALLA |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; el repositorio de 0,5 GB sugiere que los pesos caben holgadamente en GPUs de consumo, pero no se publica el desglose de memoria de activaciones.
- GPU validadas: Tesla T4 (69,4 Hz) y RTX PRO 6000 Blackwell (255,5 Hz).
- GPU de consumo: probablemente viable en RTX 4090 y similares por el tamaño del grafo, aunque no hay medición publicada.
- Despliegue: inferencia vía CuPy con kernels CUDA propios (`GPUEpropRunner`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 3,91 ms/paso en Blackwell y 14,41 ms/paso en T4, suficiente para el objetivo de 50 Hz.
- Entrenamiento: requiere recolección de dataset con `ParallelDroneBatch` y DAgger en bucle cerrado; no se especifican requisitos de memoria para entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Estado |
|---|---|---|---|---|
| FlyDrone-SNN | 138.639 neuronas, 15,1M sinapsis | SNN conectómica LIF + RLS | AGPL-3.0 | Experimental, compuertas G1-G4 fallidas |
| Controladores PD/DSLPID en gym-pybullet-drones | no aplica | Control clásico | MIT (típico del simulador) | Referencia funcional; el profesor PD supera al modelo en varias métricas |
| Redes densas de control RL (PPO/SAC) en gym-pybullet-drones | típicamente 10^5-10^6 parámetros | MLP + RL | variable | Maduras, sin dependencia de conectoma |

No se dispone de comparativas publicadas con otras SNN conectómicas para control de drones en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado como "HIGHLY EXPERIMENTAL" por el propio autor.
- Las compuertas de vuelo G1-G4 no se superan: hover al 98,5% pero con AGL de 0,265 m frente al objetivo de 0,15 m, y navegación completa con 100% de choques sin relay VPN.
- Los checkpoints entregados son "reservorio puro": `theta` y `g_in` no se actualizan y el rendimiento proviene solo del readout RLS; e-prop degrada el control.
- Brechas de representación: velocidades angulares y laterales tienen R² negativo desde la actividad del readout, y la entrada visual no alcanza las neuronas descendentes con `w_scale_x = 0,5`.
- No se han ejecutado controles de grafo barajado preservando grado, por lo que no se mide la contribución real de la topología FlyWire frente a los atajos de 1 salto.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte para uso en red y distribución; revisar implicaciones antes de uso comercial o integración en productos.
- Solo validado en simulación `gym-pybullet-drones`; no hay evidencia de transferencia a hardware físico.
- Sin soporte multilingüe, tool calling ni razonamiento general: no debe evaluarse como modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/SingularityEdge/FlyDrone-SNN
- Documentación interna citada: `docs/REPORT_E2E.md`, `docs/RESEARCH_DIRECTION.md`, `docs/PLAN_E2E.md` (dentro del repositorio del modelo)
- FlyWire v783 (conectoma de referencia): no disponible en la información proporcionada
- Bellec et al. 2020 (e-prop): no disponible en la información proporcionada
- Repositorio `gym-pybullet-drones`: no disponible en la información proporcionada
