# TAPTIC/2026-12-18_whiteboard_haptic_base

## Resumen

TAPTIC/2026-12-18_whiteboard_haptic_base es una política robótica de tipo T-Rex, desarrollada por TAPTIC, especializada en la tarea de limpiar una pizarra blanca ("take the gate and delete the writing on the whiteboard"). No es un modelo de lenguaje al uso, sino un modelo de control de manipulación que combina visión (cámara de escena y cámara de muñeca) con retroalimentación táctil (fuerza en la punta de los dedos de una mano XHand) para planificar y ejecutar movimientos de borrado.

El modelo parte de T3, la base intermedia entrenada con datos de retroalimentación táctil del estudio de tacto de TAPTIC, y se ajusta fino sobre 100 grabaciones de pizarra blanca (90 de entrenamiento y 10 reservadas). Su relevancia radica en que forma parte de una comparativa controlada de tres modelos que difieren únicamente en una entrada (tacto o cámara de muñeca), lo que permite aislar el papel de cada modalidad sensorial en el rendimiento de la política.

El repositorio ocupa 8,4 GB e incluye pesos (`model.pt`), configuración, normalización de acciones, el codificador táctil y un autotest con decisiones grabadas de una demostración reservada. La tarea se ejecuta con la instrucción literal indicada y el modelo planifica 1,6 s hacia adelante con unas 0,26 s por decisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política T-Rex con backbone multimodal Qwen3-VL-2B-Instruct y codificador táctil VQ-VAE (`vq2_v3_k64x2_delta`) |
| Parametros totales | no disponible (pesos de 8,4 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de planificación de 1,6 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucción en inglés) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`), más `.npz` para el autotest y `.pt` para el codificador táctil |

## Arquitectura y entrenamiento

La política T-Rex se construye sobre el modelo multimodal Qwen3-VL-2B-Instruct y añade un codificador táctil basado en VQ-VAE (`vq2_v3_k64x2_delta.pt`) que procesa la fuerza en la punta de los dedos de la mano XHand. Las entradas son la cámara de escena, la cámara de muñeca y la señal táctil; la salida es la acción de la política, con un horizonte de planificación de 1,6 s.

El ajuste fino se realizó sobre el conjunto `TAPTIC/whiteboard` (100 grabaciones, 90 de entrenamiento y 10 reservadas), partiendo de T3, la base intermedia entrenada con datos con retroalimentación táctil activa. Se entrenó durante 18 épocas (3.267 pasos, aproximadamente dos tercios de los modelos robóticos anteriores), con grabaciones completas (incluido el final, repitiendo la última acción más allá del final), manteniendo los fotogramas alrededor de las pausas de teleoperación de los operadores, con 64 muestras por par de GPU y normalización de acciones calculada a partir de las propias grabaciones de entrenamiento. El modelo permite ejecutarse con `touch_off=True`, que pone a cero la entrada táctil manteniendo los mismos pesos.

## Capacidades

- Control robótico de manipulación para la tarea de borrar una pizarra blanca con un borrador.
- Fusión multimodal de cámara de escena, cámara de muñeca y señal táctil (fuerza en punta de dedo).
- Planificación de acciones con horizonte de 1,6 s y replanificación a 2,5-3 decisiones por segundo.
- Ejecución con entrada táctil anulada (`touch_off=True`) para comparativas controladas.
- Registro de estado por decisión (`touch_off`, `wrist_off`, `slow_ns`, `latency_ms`, `touch_valid`, `commands`).
- Autotest reproducible con 8 decisiones de una demostración reservada.
- No dispone de capacidades de generación de texto, código, visión general ni tool calling; es un modelo de política robótica.

## Casos de uso

- Borrado autónomo de pizarras blancas en entornos de laboratorio o aula: el modelo ejecuta la instrucción literal "take the gate and delete the writing on the whiteboard" planificando 1,6 s hacia adelante y replanificando cada 2,5-3 decisiones por segundo.
- Estudio experimental del papel del tacto: comparar `whiteboard_haptic_base` con `whiteboard_haptic_notouch` y `whiteboard_haptic_nowrist` para aislar la contribución de cada modalidad sensorial.
- Evaluación de políticas con entrada táctil anulada: ejecutar el mismo modelo con `touch_off=True` para medir la degradación del error de mano cerca del contacto.
- Investigación en manipulación con retroalimentación de fuerza: usar el codificador táctil VQ-VAE como componente reutilizable en otras tareas de contacto.
- Validación de despliegue en robot real: el autotest con `taptic_policy.py selftest` permite verificar reproducibilidad (0,00 mm y 0,00 grados en L40S) antes de una prueba física.
- Benchmarking offline de políticas: las métricas de posición (50,9 mm) y mano (1,5 grados) sobre las 10 grabaciones reservadas sirven para ranking de modelos antes de la prueba en robot.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Autotest en NVIDIA L40S | PASS: 0,00 mm, 0,00 grados, entradas táctiles idénticas; 0,26 s por decisión, 7,9 GiB de memoria GPU |
| Wrapper frente a evaluación offline (80 decisiones de 3 demostraciones reservadas) | 2,4 mm de media |
| 10 grabaciones reservadas de pizarra blanca: posición | 50,9 mm |
| 10 grabaciones reservadas: mano | 1,5 grados |
| Tacto anulado (error de mano cerca del contacto) | -0,00 grados |
| Cámaras enmascaradas cerca del contacto | 4,2 grados; con tacto anulado -0,04 |

## Requisitos de hardware

- Memoria GPU: 7,9 GiB medidos en NVIDIA L40S para inferencia.
- GPU recomendadas: NVIDIA L40S (verificado); en otra GPU se espera una diferencia de autotest de aproximadamente 1 mm, que sigue pasando.
- GPU de consumo: no disponible; el peso del repositorio (8,4 GB) y los 7,9 GiB de VRAM sugieren que no cabe en GPUs de consumo de gama media.
- Despliegue: script `scripts/taptic/deploy/taptic_policy.py` de la rama `gcaddeo/taptic-force` (commit `53b9952` o posterior), con el modelo base Qwen3-VL-2B-Instruct en local.
- Latencia: aproximadamente 0,26 s por decisión; replanificar cada 3-4 slots (2,5-3 decisiones por segundo) y no dejar que un plan se agote.

## Comparativa con modelos similares

| Modelo | Entradas | Datos de entrenamiento | Posición (reservadas) | Mano (reservadas) | Licencia |
|---|---|---|---|---|---|
| `whiteboard_haptic_base` | Escena + muñeca + tacto | 90 grabaciones | 50,9 mm | 1,5 grados | no disponible |
| `whiteboard_haptic_notouch` | Escena + muñeca (sin tacto) | 90 grabaciones | no disponible | no disponible | no disponible |
| `whiteboard_haptic_nowrist` | Escena + tacto (sin muñeca) | 90 grabaciones | no disponible | no disponible | no disponible |

No existe un socio sin háptica para pizarra blanca, ya que no hay grabaciones de pizarra sin retroalimentación táctil.

## Limitaciones y advertencias

- Modelo específico de una única tarea: solo ejecuta "take the gate and delete the writing on the whiteboard" con la instrucción literal de los entrenamientos.
- Entrenado con 18 épocas (3.267 pasos), aproximadamente dos tercios de los modelos robóticos anteriores, para estar listo para la prueba del 18 de diciembre; puede estar menos convergido que versiones previas.
- El tacto solo se evalúa mediante comparativas: modelo con tacto frente a su ejecución con `touch_off=True` y frente al modelo entrenado sin tacto.
- Diferencia esperada de autotest de aproximadamente 1 mm en GPUs distintas de la L40S.
- No se dispone de licencia declarada, lo que impide confirmar condiciones de uso comercial.
- No se dispone de información sobre sesgos, alucinación o cobertura idiomática; no aplica como modelo generativo de texto.
- En producción es obligatorio registrar `touch_off` y `wrist_off` junto a cada decisión y no dejar que un plan de 1,6 s se agote.

## Enlaces

- Hugging Face: https://huggingface.co/TAPTIC/2026-12-18_whiteboard_haptic_base
- Conjunto de datos de grabaciones: `TAPTIC/whiteboard` (referenciado en la model card)
- Modelos comparativos: `..._whiteboard_haptic_notouch` y `..._whiteboard_haptic_nowrist` (referenciados en la model card)
- Documentación de despliegue: `deploy/taptic_piggybank_20261129/README.md`, secciones 2-5 (referenciada en la model card)
- Código: rama `gcaddeo/taptic-force`, commit `53b9952` o posterior (referenciada en la model card)
