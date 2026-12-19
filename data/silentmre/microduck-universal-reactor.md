# SilentMrE/microduck-universal-reactor

## Resumen

Microduck Universal DuckMotion es un conjunto de políticas de seguimiento de movimiento en formato ONNX para el robot bípedo Microduck de Pollen Robotics (configuración `15-DOF mouth-v1` con pico actuado, y versión legacy de `14-DOF`). Lo desarrolla el autor independiente SilentMrE y resuelve un problema concreto de robótica: hacer que un bípedo de bajo coste reproduzca coreografías nuevas (archivos `.bvh`, vídeos `.mp4` de personas y secuencias multi-clip) sin reentrenar una política de reinforcement learning por cada clip.

La pieza central es `v7_pi_fast`, una política condicionada por un historial de 5 ticks (`330-D -> 15-D`) de apenas `819 KiB`, que se ejecuta a 50 Hz sobre la física de actuadores BAM M6 y se ha validado en simulación MuJoCo con datos de dominio aleatorizado (DR). El interés actual reside en que demuestra que una red minúscula, ejecutable a `11,56 µs` por paso en C++20 en una CPU ARM de un solo hilo, puede generalizar a más de 5.100 clips y mantener el 100 % de supervivencia en bancos de evaluación retenidos, lo que la hace viable en hardware embebido como RK3566 o Raspberry Pi CM4/CM5.

El repositorio incluye además políticas auxiliares: una política visuomotor de fútbol (`headcam_act_soccer_policy_v4.onnx`, `3,44 MiB`) que opera solo con píxeles RGB de `64×64` más 36 dimensiones de propiocepción, y una ablación sin estado (`v7_ablation_stateless_h1.onnx`) para comparar el efecto del historial. La validación en hardware físico está pendiente de entrega de unidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (PPO + destilación DAgger) con observación condicionada por historial de 5 ticks; red pequeña de tipo MLP, exportada a ONNX. La política visuomotora auxiliar usa ACT (Action Chunking Transformer) con encoder de píxeles |
| Parametros totales | No disponible (el tamaño del fichero es `819 KiB` para `v7_pi_fast`; `5,03 MiB` para `v5_expressive`; `3,44 MiB` para la política visuomotora) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto de texto; la política usa una ventana de historial de 5 ticks a 50 Hz (`330-D` de observación) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX float; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de control robótico, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnxruntime`) |

## Arquitectura y entrenamiento

La política principal `v7_pi_fast` mapea una observación de `330` dimensiones (historial de 5 ticks más 2 dimensiones de objetivos de contacto) a `15` dimensiones de acción correspondientes a las articulaciones del Microduck `mouth-v1`. Se entrenó con PPO en un currículo de warm-start en cuatro etapas (`v7_r5 -> v7_r6 -> v7_r9 -> v7_r16_unified`), con aproximadamente `2.782` iteraciones acumuladas de PPO, una etapa final de `500` iteraciones y una destilación DAgger de `2.500` pasos. La aleatorización de dominio (DR) cubre física de actuadores BAM M6, terreno plano y con pendiente de `±4°/±3°`, y se evalúa con métricas de supervivencia, desplazamiento neto, F1 de contacto pie-suelo y RMSE cinemático.

La innovación técnica clave es la condición de historial: la ablación emparejada en cómputo e inicialización (`v7_ablation_stateless_h1.onnx`, historial de 1 tick) muestra que pasar a historial de 5 ticks eleva la supervivencia en locomoción con DR completa un `+17,6 %` en plano (`80,4 % -> 98,0 %`) y un `+11,8 %` en pendiente (`78,4 % -> 90,2 %`). El modelo también incorpora una política visuomotora ACT que procesa únicamente RGB de `64×64` más 36 dimensiones de propiocepción, entrenada con DAgger, y logra `100 %` de supervivencia y `75 %` de goles en 20 semillas de test retenidas (frente a `0 %` de goles cuando se ciega la entrada visual).

## Capacidades

- Seguimiento de movimiento de bípedo a 50 Hz sobre física de actuadores BAM M6 en MuJoCo.
- Generalización zero-shot a clips `.bvh` no vistos, vídeos `.mp4` de personas y secuencias multi-clip, sin reentrenamiento RL por clip.
- Locomoción bípeda con paso genuino (no "running-in-place"), con `1,413×` de elevación de pie y `0,622` de F1 de swing en locomoción.
- Control de 15 grados de libertad en la configuración `mouth-v1` (pico actuado) y 14 grados de libertad en la configuración legacy.
- Política visuomotora de fútbol basada solo en píxeles (`64×64` RGB) con contacto de balón del `100 %` y `0,862 m` de avance en 20 semillas retenidas.
- Ejecución en CPU de un solo hilo: `11,56 µs` por paso en C++20 (`86,5 kHz`) y `15,1 µs` en Python (`66,1 kHz`).
- No soporta tool calling, agentes de texto, razonamiento lingüístico ni capacidades multilingües: es un modelo de control motor, no un modelo de lenguaje.

## Casos de uso

- Control de locomoción en robot Microduck físico: desplegar `v7_pi_fast` en el RK3566 o Raspberry Pi CM4/CM5 del robot para ejecutar coreografías pregrabadas en `.bvh` a 50 Hz, aprovechando que la política ocupa `819 KiB` y corre en `11,56 µs` por paso en C++20.
- Retargeting de movimiento desde vídeo: convertir vídeos `.mp4` de personas en secuencias de referencia y alimentarlas a la política para que el bípedo las reproduzca sin entrenar un modelo nuevo por clip.
- Simulación y validación en MuJoCo: usar los bancos de evaluación retenidos (`78` clips, `234` ejecuciones) y el script `microduck-bench --motion-audit` para comprobar regresiones antes de flashear firmware en el robot.
- Gemelo digital interactivo: emplear el visor 3D del Space (`twin.html`) para previsualizar misiones de voz y retargeting de mocap antes de ejecutarlas en hardware.
- Investigación en sim2real: utilizar la ablación `v7_ablation_stateless_h1.onnx` como línea base emparejada para medir el efecto del historial de observación en robustez frente a perturbaciones de dominio.
- Demostración de fútbol visuomotor: integrar `headcam_act_soccer_policy_v4.onnx` con una cámara de `64×64` RGB para que el robot localice y golpee un balón, con `75 %` de goles en semillas retenidas.
- Benchmarking de políticas embebidas: comparar latencia y throughput entre C++20 y Python (`86,5 kHz` frente a `66,1 kHz`) para decidir el stack de inferencia en producción.

## Benchmarks y rendimiento

Resultados publicados en la model card para `v7_pi_fast` (`819 KiB`, `330-D -> 15-D`):

| Suite | Supervivencia (All / Loco) | Loco Net Disp (CI95) | Signed Proj (CI95) | H-18mm / GRF-18mm F1 | RMSE (Loco / Expr) | XL330 Env Viol | CPU 1 hilo (C++20 / Python) |
|---|---|---|---|---|---|---|---|
| 78 Held-Out, 234 runs | `100,0 %` / `100,0 %` | `0,903` `[0,84, 0,98]` | `0,682` `[0,58, 0,78]` | `0,578` / `0,535` | `12,84°` (`17,36°` / `5,99°`) | `2,2 %` (`3,6 %`) | `11,56 µs` / `15,1 µs` |
| 54 Held-Out sin tocar, 162 runs | `100,0 %` / `100,0 %` | `0,971` `[0,87, 1,08]` | `0,731` `[0,62, 0,83]` | `0,584` / `0,514` | `12,03°` (`17,14°` / `5,65°`) | `1,5 %` (`2,7 %`) | `11,56 µs` / `15,1 µs` |
| Full Sim2Real DR plano / pendiente | `98,6 %` / `91,7 %` | `0,840` / `0,844` | `0,631` / `0,612` | `0,543` / `0,521` | `15,70°` / `16,41°` | `5,4 %` / `6,7 %` | `11,56 µs` / `15,1 µs` |
| Banco bruto sin filtrar | `100,0 %` (`72/72`) | `0,797` `[0,74, 0,84]` | `0,667` `[0,52, 0,78]` | `0,615` / `0,589` | `14,72°` (`20,52°` / `8,92°`) | `3,1 %` (`6,1 %`) | `11,56 µs` / `15,1 µs` |
| Ablación H-1 (nom / plano / pendiente) | `100,0 %` / `86,1 %` / `83,3 %` | `0,780` / `0,840` / `0,781` | `0,678` / `0,717` / `0,584` | `0,622` / `0,605` (nom) | `13,94°` / `14,92°` / `15,78°` | `2,0 %` / `5,8 %` (pendiente) | No disponible |

Auditoría estándar de 72 rollouts (`microduck-bench --motion-audit`): `Honest Gate = PASS`, supervivencia `100,0 %` (`72/72`), desplazamiento neto de locomoción `0,802 [0,764, 0,836]`, elevación de pie `1,413×`, F1 de swing `0,622` (`0,657` global), deriva `0,082 m`, deslizamiento en apoyo `0,023 m/s`, RMSE global `14,52°` (`20,13°` loco / `8,92°` expr) y `Running-in-Place = False`.

Política visuomotora v4 (`3,44 MiB`): supervivencia `100 %` (`20/20`), contacto de balón `100 %`, avance `0,862 m`, `75 %` de goles en 20 semillas retenidas, `0 %` de goles con entrada visual cegada y `32,0 cm` de separación de dirección lateral.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está pensado para inferencia en CPU. El fichero ONNX principal pesa `819 KiB`, por lo que la huella en memoria es mínima (del orden de pocos MiB incluyendo el runtime de ONNX Runtime).
- GPU recomendadas: no disponible; no se documenta uso de GPU. El caso objetivo es CPU embebida (RK3566, Raspberry Pi CM4/CM5).
- Cabe en cualquier GPU de consumo y en microcontroladores/SoC con ONNX Runtime; no se especifican modelos concretos de GPU.
- Opciones de despliegue: ONNX Runtime (librería declarada `onnxruntime`), con bindings en C++20 y Python; el repositorio de código incluye un sandbox local y un Duck Brain v2.
- Latencia y throughput: `11,56 µs` por paso en C++20 (`86,5 kHz`) y `15,1 µs` en Python (`66,1 kHz`) en CPU de un solo hilo. La política visuomotora v4 no tiene latencia publicada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. Las únicas comparaciones internas documentadas son entre variantes del propio repositorio:

| Variante | Tamano | Obs -> Act | Supervivencia | Loco Net Disp | RMSE global | Latencia Python |
|---|---|---|---|---|---|---|
| `v7_pi_fast` | `819 KiB` | `330-D -> 15-D` | `100,0 %` | `0,903` | `12,84°` | `15,1 µs` |
| `v4_pi_fast` | `521 KiB` | `124-D -> 15-D` | `100,0 %` | `0,112` | `6,83°` | `23 µs` |
| `v5_expressive` | `5,03 MiB` | `126-D -> 15-D` | `100,0 %` | `0,063` | `7,73°` | `240 µs` |
| `v3_5k` | `5,01 MiB` | `120-D -> 14-D` | `84/85` (legacy) | No disponible | `4,57°` (legacy) | No disponible |

## Limitaciones y advertencias

- Validación en hardware físico pendiente de entrega de unidades: todos los resultados proceden de simulación MuJoCo a 50 Hz con física de actuadores BAM M6.
- Compromisos cinemáticos conocidos: la anticipación de holgura produce un RMSE de locomoción de `17,4°–20,1°` y un error de yaw solo con IMU de `29,9°` de media (`179,4°` máximo) en clips de giro rápido.
- La política visuomotora v4 depende por completo de la entrada visual: con la cámara cegada, la tasa de goles cae al `0 %`.
- La variante `v3_5k` solo cubre la configuración legacy de `14-DOF` y su supervivencia es inferior (`84/85`).
- El repositorio no documenta sesgos, riesgos de alucinación ni cobertura multilingüe porque no es un modelo de lenguaje; esas categorías no aplican.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el autor no ofrece soporte ni compromiso de mantenimiento.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/SilentMrE/microduck-universal-reactor
- Showcase y explorador de benchmarks: https://huggingface.co/spaces/SilentMrE/microduck-universal-duckmotion-showcase
- Gemelo digital 3D en navegador: https://silentmre-microduck-universal-duckmotion-showcase.static.hf.space/twin.html
- Código fuente, Duck Brain v2 y sandbox local: https://github.com/eric-rolph/microduck-robot-brain
- Plantilla de Space Gradio: https://huggingface.co/spaces/SilentMrE/microduck-duckmotion-live
