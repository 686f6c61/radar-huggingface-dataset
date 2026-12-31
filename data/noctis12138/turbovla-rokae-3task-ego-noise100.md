# Noctis12138/turbovla-rokae-3task-ego-noise100

## Resumen

TurboVLA Rokae 3task `N100` es un checkpoint de política robótica visuomotora desarrollado por Noctis12138 sobre la arquitectura TurboVLA v3, entrenado para manipulación bimanual sobre un robot Rokae con tres tareas concretas. Forma parte de una ablación controlada de cinco modelos que difieren únicamente en el tratamiento de los datos egocéntricos (ego) de mano humana: este checkpoint (`N100`) combina datos reales de robot con datos ego a los que se ha añadido ruido de 1,0× ajustado a la error real de estimación de mano con HaWoR.

El problema que aborda es el de la coformación (co-training) con vídeo egocéntrico cotidiano: el ego aporta diversidad visual y de trayectorias pero introduce ruido de etiquetado de acciones. Este repositorio aísla la variable "nivel de ruido en las etiquetas ego" para medir su efecto en la tasa de éxito en robot real, con un protocolo de evaluación concreto (3 tareas, intervalo de confianza del 95 %).

Es relevante ahora porque la transferencia desde vídeo humano no anotado a políticas de manipulación es una de las líneas activas de la robótica de aprendizaje, y esta familia de checkpoints (R3, A1, N050, N100, S1) ofrece un punto de comparación reproducible con el mismo pipeline, mismos datos de robot y mismos hiperparámetros. La información disponible no detalla arquitectura completa, número de parámetros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TurboVLA v3: codificador visual DINOv3-L/16 (entrenado), codificador de texto BERT, capas de fusión inicializadas desde GroundingDINO, cabeza de acciones ActionMap bimanual |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en punto flotante, `turbovla_step_6000.pth`, ~1,8 GB) |
| Idiomas soportados | No disponible; las instrucciones son prompts en inglés fijo, palabra por palabra |
| Licencia | other (solo uso no comercial en investigación) |
| Formato de pesos | PyTorch `.pth` (checkpoint con modelo, configuración y estadísticas de normalización) |

## Arquitectura y entrenamiento

La política emplea tres entradas de imagen RGB (cámara frontal y dos cámaras de muñeca), una instrucción textual y un vector de estado de 16 dimensiones (`robot_state16` = posición xyz, cuaternión xyzw y valor de pinza de cada brazo, en el marco base de cada brazo, en metros, con pinza en 0..1). La salida es un tensor `[50, 16]` de comandos absolutos de pose del efector final a 30 Hz. Las acciones se normalizan por paso de predicción con cuantiles 0,001/0,999. El módulo `GripperHysteresis` aplica filtrado con histéresis a la pinza.

El entrenamiento partió de `rokae_bimanual_6task` y usó solo 3 tareas: `dual_arm_drawer_block_place`, `dual_arm_cross_layer_swap` y `dual_arm_toothbrush_in_cup_to_yellow_shelf`. Se realizaron 6000 actualizaciones de parámetros con batch global 72 (48 muestras de robot + 24 de ego), learning rate 5e-5, warmup lineal de 300 pasos y valor constante después, weight decay 1e-10 y semilla 7, con paralelismo de datos en varias A5000. Los datos ego provienen de gafas Aria con manos humanas en primera persona, convertidos a acciones de efector final, y solo supervisan la posición xyz de ambos brazos (no rotación ni pinza). En `N100` el ruido se añadió sobre las etiquetas ego: la magnitud se ajustó a la error de HaWoR (estimación monocular de mano) en datos con verdad terreno, con ruido correlacionado temporalmente y un RMS por eje de ~18 mm a 1,0×; las escalas 0,5× y 1,0× usan la misma semilla aleatoria cambiando solo la amplitud, siguiendo la configuración de https://arxiv.org/abs/2606.06627.

## Capacidades

- Predicción de trayectorias bimanuales de efector final a 30 Hz (50 pasos por llamada) a partir de tres vistas RGB y estado del robot.
- Ejecución de tres tareas bimanuales específicas, cada una asociada a un prompt literal obligatorio:
  - `dual_arm_drawer_block_place`: «open the drawer, put the pink block into the drawer, then close the drawer».
  - `dual_arm_cross_layer_swap`: «Use the left hand to place the red block on the higher shelf, and use the right hand to place the orange block on the lower shelf.».
  - `dual_arm_toothbrush_in_cup_to_yellow_shelf`: «place the cup on the yellow shelf with the left arm, then put the toothbrush into the cup with the right arm».
- Comprensión lingüística de instrucciones (BERT) acoplada a percepción visual (DINOv3) para grounding visuomotor.
- Control de pinza con filtrado de histéresis incluido en el paquete de despliegue.
- Inferencia en tiempo real con `RokaePolicy(..., device='cuda')` y autodiagnóstico sin robot obligatorio (`tools_selftest.py`).
- No se documenta soporte de tool calling, agentes, visión general, audio ni capacidades multilingües; el modelo es un checkpoint de política, no un asistente conversacional.

## Casos de uso

- **Investigación en co-training con vídeo humano**: replicar la comparación R3/A1/N050/N100/S1 para medir la sensibilidad de la política al ruido de etiquetas ego. El checkpoint encaja porque aísla exactamente esa variable con el resto de ajustes idénticos.
- **Automatización de tareas de laboratorio en Rokae**: ejecutar las tres tareas de manipulación (abrir/cerrar cajón con bloque, intercambio entre estanterías, colocar vaso y cepillo en estantería amarilla) usando el `TASK=` correspondiente en el paquete de despliegue; el modelo devuelve poses absolutas a 30 Hz listas para el bus del robot.
- **Banco de pruebas de evaluación con métricas estadísticas**: seguir el protocolo recomendado (éxito por tarea, media de las tres, IC 95 % con `p ± 1,96·√(p(1−p)/n)`) para obtener comparaciones defendibles frente a los otros cuatro checkpoints con el mismo número de ensayos por tarea.
- **Prototipado rápido sin hardware**: ejecutar `python tools_selftest.py --checkpoint ../checkpoints/turbovla_step_6000.pth` en `code/` para validar carga, dimensiones de salida `[50, 16]` y coherencia de la cadena de inferencia antes de reservar tiempo de robot.
- **Integración en un stack de servicio de inferencia**: importar `RokaePolicy` y `GripperHysteresis` desde `experiments.rokae.policy` dentro de un bucle de control propio que reciba las tres cámaras y el estado de 16 dimensiones, encajando en un pipeline de adquisición de datos a 30 Hz.
- **Estudio de ablación de épocas de entrenamiento**: comparar `turbovla_step_3000.pth` y `turbovla_step_6000.pth` (mismo formato) para verificar si la ganancia de rendimiento satura entre 3000 y 6000 pasos.
- **Reproducción de resultados académicos**: usar el repositorio como referencia con los sha256 publicados de ambos checkpoints y las estadísticas `stats.json`, `stats_ego.json` y `train_args.json` para auditar la reproducibilidad del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El repositorio describe el método de evaluación recomendado —tasa de éxito por tarea, media de tres tareas e intervalo de confianza al 95 % con aproximación normal, con el mismo número de ensayos por modelo y tarea— pero no incluye cifras obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial. El checkpoint ocupa ~1,8 GB en disco; las dependencias del pipeline (DINOv3-L/16, BERT y capas de fusión) están incluidas en ese tamaño, pero no se especifica el pico de memoria en GPU.
- GPU recomendadas: no disponible. El único dato de hardware es el usado en entrenamiento: varias A5000 con paralelismo de datos.
- Uso en GPU de consumo: no confirmado en la información disponible; la API requiere `device='cuda'` y el checkpoint de ~1,8 GB es de tamaño reducido, pero no hay datos de VRAM pico ni de latencia medidos en RTX 4090 o similares.
- Opciones de despliegue: paquete propio `deploy/` (con `deploy/README.md`), API Python `RokaePolicy` y script de autodiagnóstico `tools_selftest.py` en `code/`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser una política robótica con cabeza de acciones continua, esos servidores de LLM no aplican.
- Latencia y throughput: no disponibles. La frecuencia objetivo del bucle de control es 30 Hz y la salida se emite en bloques de 50 pasos (`[50, 16]`), pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Diferencia en datos ego | Licencia | Disponibilidad | Parámetros / contexto |
|---|---|---|---|---|
| `R3` (robot-only) | Sin datos ego (control) | other (no comercial) | Hugging Face | No disponible |
| `A1` (ego clean) | Ego limpio, ralentizado 2× uniforme | other (no comercial) | Hugging Face | No disponible |
| `N050` (ego noise 0,5×) | Ego con ruido 0,5× (~18 mm RMS × 0,5 por eje) | other (no comercial) | Hugging Face | No disponible |
| `N100` (este modelo) | Ego con ruido 1,0× (~18 mm RMS por eje) | other (no comercial) | Hugging Face | No disponible |
| `S1` (ego phase speed) | Ego con ralentización por fases (1–4×, mediana ~3,45×) | other (no comercial) | Hugging Face | No disponible |
| `Noctis12138/turbovla-rokae-toothbrush` (TurboVLA Rokae v3) | Interfaz y despliegue idénticos, otro checkpoint | other (no comercial) | Hugging Face | No disponible |

Los cuatro checkpoints de la ablación (`R3`, `A1`, `N050`, `N100`, `S1`) comparten arquitectura, datos de robot, 6000 actualizaciones, batch global 72 y semilla 7; la única variable es el tratamiento del ego. No se dispone de tasas de éxito comparativas publicadas para dirimir cuál rinde mejor, ni de modelos externos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other" con restricción explícita: solo uso no comercial en investigación. Cualquier despliegue productivo o comercial queda fuera de los términos indicados.
- Los prompts deben coincidir literalmente con las tres cadenas publicadas; no hay indicación de robustez ante paráfrasis, errores tipográficos o cambios de idioma.
- El modelo está entrenado para tres tareas y un único robot (Rokae bimanual); se espera degradación fuera de esa distribución (objetos, posiciones, iluminación, fondo).
- Las etiquetas ego solo supervisan xyz de las dos manos, no rotación ni pinza; en `N100` además llevan ruido de ~18 mm RMS por eje, lo que puede sesgar la precisión posicional si el ego pesa demasiado en el entrenamiento.
- Riesgo de alucinación de trayectorias no cuantificado: no hay evaluación de casos de fallo, reacciones a colisiones ni comportamiento de seguridad documentados.
- El repositorio no incluye los datos ego originales; la reproducción completa del entrenamiento depende de que el usuario consiga esos datos por su cuenta.
- Los scripts en `training/` contienen rutas del servidor de entrenamiento, por lo que no son ejecutables directamente sin adaptar rutas.
- No hay declaración de sesgos demográficos ni lingüísticos porque el modelo no procesa texto libre más allá de los prompts fijos, pero el diseño puede depender de las condiciones de las cámaras y del montaje usados en la recogida.
- Los pesos deben verificarse con los sha256 publicados (`03bfbeeb5a41185098b520ad2c8a86917ce9c55aa35f7d0f5c68e7b40c606336` para `turbovla_step_6000.pth` y `9d1ca02911a12478fb168b385920f4784b52c33d318065276c8f9f4dce50aaf6` para `turbovla_step_3000.pth`) antes de llevarlos a un robot real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Noctis12138/turbovla-rokae-3task-ego-noise100
- Control por datos de robot únicamente (`R3`): https://huggingface.co/Noctis12138/turbovla-rokae-3task-robot-only
- Ego limpio, ralentización 2× (`A1`): https://huggingface.co/Noctis12138/turbovla-rokae-3task-ego-clean
- Ego con ruido 0,5× (`N050`): https://huggingface.co/Noctis12138/turbovla-rokae-3task-ego-noise050
- Ego con ralentización por fases (`S1`): https://huggingface.co/Noctis12138/turbovla-rokae-3task-ego-phase-speed
- TurboVLA Rokae v3 (interfaz y despliegue de referencia): https://huggingface.co/Noctis12138/turbovla-rokae-toothbrush
- Artículo citado sobre co-training con vídeo cotidiano: https://arxiv.org/abs/2606.06627
