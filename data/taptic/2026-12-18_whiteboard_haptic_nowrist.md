# TAPTIC/2026-12-18_whiteboard_haptic_nowrist

## Resumen

TAPTIC/2026-12-18_whiteboard_haptic_nowrist es una política robótica de tipo "T-Rex" (visión-lenguaje-acción) desarrollada por TAPTIC, entrenada para la tarea de borrar la escritura de una pizarra blanca con un borrador, con instrucción textual `take the gate and delete the writing on the whiteboard`. El modelo parte de T3 (modelo base con realimentación táctil) y se ha ajustado con 100 grabaciones de la tarea, de las que 90 se usaron para entrenamiento y 10 quedaron reservadas para evaluación.

Lo distintivo de esta variante es que nunca vio la cámara de muñeca: la imagen de muñeca estaba en negro en todas las muestras de entrenamiento, de modo que la política decide únicamente a partir de la cámara de escena, la señal táctil y la instrucción. El wrapper en el robot anula la imagen de muñeca automáticamente, por lo que no hace falta modificar nada en el lado del robot. Forma parte de un trío de modelos que difieren solo en una entrada: base (escena + muñeca + tacto), notouch (sin tacto) y nowrist (sin muñeca).

El modelo se apoya en una arquitectura de política basada en Qwen3-VL-2B-Instruct con un codificador táctil VQ-VAE (vq2_v3_k64x2_delta), planifica 1,6 s hacia delante y requiere unos 0,26 s por decisión. El repositorio ocupa 8,4 GB y se distribuye con pesos en `model.pt`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción (T-Rex) sobre Qwen3-VL-2B-Instruct + codificador táctil VQ-VAE |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucción en inglés) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch) en `checkpoint/`; codificador táctil en `touch_encoder/vq2_v3_k64x2_delta.pt` |

## Arquitectura y entrenamiento

La política combina un backbone de visión-lenguaje Qwen3-VL-2B-Instruct con un codificador táctil discreto (VQ-VAE, archivo `vq2_v3_k64x2_delta.pt`), que aporta estadísticas de fuerza. Las entradas son la cámara de escena, la señal táctil (anulable con `touch_off=True`) y la instrucción textual; la cámara de muñeca se anula en el wrapper (`wrist_off: true` en cada salida). El modelo planifica 1,6 s hacia delante y produce comandos de acción que se recalculan cada 3-4 slots (2,5-3 decisiones por segundo).

El entrenamiento se realizó sobre 100 grabaciones de la tarea `whiteboard` (90 en entrenamiento, 10 reservadas), con grabaciones completas, incluyendo el final y la última acción repetida más allá del final, y conservando los fotogramas alrededor de las pausas de teleoperación. Se entrenó durante 18 épocas (3.267 pasos, 6.534 pasos de 64 muestras por par de GPU), aproximadamente dos tercios de los modelos robóticos anteriores, con normalización de acciones calculada a partir de las propias grabaciones de entrenamiento. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de comandos de acción robótica para la tarea de borrar una pizarra blanca con un borrador.
- Condicionamiento por instrucción textual (la instrucción debe escribirse exactamente como en las grabaciones).
- Percepción visual mediante cámara de escena (sin cámara de muñeca).
- Percepción táctil mediante codificador VQ-VAE con estadísticas de fuerza; puede desactivarse en tiempo de ejecución (`touch_off=True`) para evaluar el papel del tacto.
- Planificación de trayectoria a 1,6 s de horizonte con replanificación a 2,5-3 Hz.
- Autoinforme de estado por salida (`touch_off`, `wrist_off`) para registro y depuración.
- No se documentan capacidades multilingües, tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Automatización de tareas de limpieza de pizarras en entornos de laboratorio o aula: el modelo ejecuta la instrucción `take the gate and delete the writing on the whiteboard` con planificación de 1,6 s y replanificación a 2,5-3 Hz, adecuado para robots manipuladores con cámara de escena y sensor táctil.
- Estudio comparativo del papel del tacto en políticas robóticas: ejecutando el mismo modelo con `touch_off=True` y comparándolo con la variante `notouch`, se cuantifica cuánto aporta la señal táctil cuando falta la cámara de muñeca.
- Evaluación de robustez ante pérdida de cámara de muñeca: como el modelo nunca vio esa cámara, sirve como referencia para medir el impacto de eliminar una entrada visual en el despliegue.
- Investigación en aprendizaje por imitación con teleoperación: el modelo se entrenó con grabaciones completas y pausas conservadas, por lo que es útil para estudiar el efecto de la composición del dataset en políticas de manipulación.
- Despliegue en robots con hardware limitado a una cámara de escena y sensor táctil: evita la necesidad de montar y calibrar una cámara de muñeca, reduciendo coste y complejidad de integración.
- Validación offline de políticas antes de pruebas en robot: las métricas de posición (53,7 mm) y mano (1,8 grados) sobre 10 grabaciones reservadas permiten priorizar modelos antes de la evaluación física.

## Benchmarks y rendimiento

Resultados offline sobre 10 grabaciones reservadas de whiteboard:

| Metrica | Valor |
|---|---|
| Error de posicion (media, horizonte 1,6 s) | 53,7 mm |
| Error de articulaciones de la mano | 1,8 grados |
| Tacto anulado (error de mano cerca del contacto) | -0,01 grados |
| Camaras enmascaradas cerca del contacto | 4,0 grados; tacto anulado -0,02 |

Comprobaciones en el clúster de entrenamiento (job 9490):

| Comprobacion | Resultado |
|---|---|
| Self-test en NVIDIA L40S | PASS: 0,00 mm, 0,00 grados, entradas táctiles idénticas; 0,26 s por decisión, 7,9 GiB de memoria GPU |
| Wrapper frente a evaluación offline (80 decisiones de 3 demostraciones reservadas) | 2,8 mm de media (una muestra a la vez en lugar de un lote) |

En otro tipo de GPU se espera una diferencia de self-test de aproximadamente 1 mm, que sigue pasando.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,9 GiB de memoria GPU medidas en NVIDIA L40S durante el self-test.
- GPU recomendadas: NVIDIA L40S (donde se generaron las salidas guardadas); en otro tipo de GPU se espera una diferencia de self-test de aproximadamente 1 mm.
- Cabe en GPU de consumo: no disponible (no se documenta).
- Opciones de despliegue: script `scripts/taptic/deploy/taptic_policy.py` con el checkpoint, el codificador táctil y el modelo base Qwen3-VL-2B-Instruct; rama `gcaddeo/taptic-force`, commit `53b9952` o posterior. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,26 s por decisión; replanificación cada 3-4 slots (2,5-3 decisiones por segundo); horizonte de planificación de 1,6 s.

## Comparativa con modelos similares

| Modelo | Entradas | Diferencia clave | Licencia | Disponibilidad |
|---|---|---|---|---|
| `..._whiteboard_haptic_base` | Escena + muñeca + tacto | Incluye cámara de muñeca | no disponible | Hugging Face (TAPTIC) |
| `..._whiteboard_haptic_notouch` | Escena + muñeca (sin tacto) | Sin entrada táctil | no disponible | Hugging Face (TAPTIC) |
| `..._whiteboard_haptic_nowrist` (este) | Escena + tacto | Sin cámara de muñeca | no disponible | Hugging Face (TAPTIC) |

Los tres modelos comparten datos y receta, y difieren únicamente en una entrada. No se dispone de datos comparativos de rendimiento entre ellos en la información proporcionada.

## Limitaciones y advertencias

- La instrucción debe escribirse exactamente como en las grabaciones (`take the gate and delete the writing on the whiteboard`); no se documenta generalización a otras instrucciones.
- Requiere la rama de fuerza del código (`gcaddeo/taptic-force`, commit `53b9952` o posterior) y el archivo de codificador táctil `touch_encoder/vq2_v3_k64x2_delta.pt`; usar otro archivo puede invalidar el comportamiento.
- Entrenado solo con 100 grabaciones (90 de entrenamiento), lo que limita la diversidad de escenas y condiciones.
- Entrenado durante 18 épocas (dos tercios de los modelos robóticos anteriores) para cumplir con la prueba del 18 de diciembre; el rendimiento puede ser inferior al de los modelos con más entrenamiento.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- El modelo no ha visto la cámara de muñeca; el wrapper debe anularla (`wrist_off: true`) para reproducir las condiciones de entrenamiento.
- Los resultados offline solo sirven para clasificar modelos; la evaluación definitiva es en robot.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El self-test en GPU distinta de L40S puede diferir en torno a 1 mm.

## Enlaces

- Hugging Face: https://huggingface.co/TAPTIC/2026-12-18_whiteboard_haptic_nowrist
- Repositorio de código (rama de fuerza): `gcaddeo/taptic-force`, commit `53b9952` o posterior
- Documentación de despliegue de referencia: `deploy/taptic_piggybank_20261129/README.md` (secciones 2-5)
