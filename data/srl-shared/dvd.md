# SRL-shared/dvd

## Resumen

DVD (*Dynamics-Value Decomposition*) es un conjunto de pesos y modelos publicado por el grupo SRL-shared para acompañar el artículo *Online Robot Policy Refinement via Dynamics–Value Decomposition* (ICLR 2027). Propone refinar políticas robóticas de manipulación congeladas mediante aprendizaje por refuerzo *online*, pero sustituyendo la función Q habitual por un desglose en dos componentes: un modelo de dinámica que predice el siguiente estado latente y un modelo de valor que puntúa ese estado.

El repositorio contiene cinco carpetas de tareas (cuatro de MimicGen: Square-D0, Square-D1, Threading-D0 y HammerCleanup-D1; una de ManiSkill3: LiftPegUpright), y en cada una se incluyen la política base congelada (un DiT de *flow matching* que genera *chunks* de 8 acciones), el modelo de dinámica (Transformer sobre características de parches de DINOv2-S/14 de dos cámaras), un RoboMeter-4B ajustado con LoRA como etiquetador de progreso, los modelos de valor previos al refinamiento y las políticas refinadas con DICE-RL y DSRL.

Es relevante para investigadores en robótica y RL *offline-to-online* porque publica los artefactos intermedios completos (configuraciones, semillas y variantes de ablación) de manera reproducible, aunque el repositorio ocupa 59 GB y no incluye licencia explícita ni información sobre los modelos de las dos tareas reales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos: política DiT (flow matching multimodal), predictor de dinámica Transformer sobre características DINOv2-S/14, modelo de valor en *ensemble* de 3 redes con *readout* de 4 queries, y RoboMeter-4B con LoRA |
| Parametros totales | No disponible para los modelos pequeños; RoboMeter-4B con ~4 000 millones en el merged model |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplicable / no disponible (modelos de control robótico; horizonte de predicción de 8 pasos de acción) |
| Tipos de cuantizacion | No disponible (pesos en punto flotante sin cuantización declarada) |
| Idiomas soportados | No aplicable / no disponibles |
| Licencia | No disponible |
| Formato de pesos | `.pt` con `.json` de configuración; configuración LeRobot `pretrained_model`; LoRA y heads; `.zip` + `_svg.pt` para DSRL; safetensors en la etiqueta del repo |

## Arquitectura y entrenamiento

La política base congelada es un DiT de *flow matching* multimodal entrenado por imitación sobre demostraciones de cada tarea, que propone *chunks* de 8 acciones. El modelo de dinámica es un Transformer que opera sobre características de parches congelados de DINOv2-S/14 de dos cámaras y predice esas características junto con la propiocepción 8 pasos hacia delante dado el *chunk* de acción. El modelo de valor es un *ensemble* de tres redes con un *readout* de atención de 4 queries por cámara.

El componente RoboMeter-4B se ajusta con LoRA durante 1 000 pasos por tarea y etiqueta el progreso en cada fotograma de *rollout*, con lo que se inicializa el modelo de valor. Existen dos variantes de ese etiquetado (`failure_cut`, que corta los rollouts fallidos en el punto de fallo irreversible, y `full_episodes`, que los usa completos) y tres modelos de valor (`robometer_progress`, `robometer_progress_failure_cut` y `mc_return`, este último entrenado con retornos Monte Carlo para la ablación de inicialización). El refinamiento online emplea DICE-RL y DSRL, con los *checkpoints* reportados en el artículo a 600k pasos de entorno (semillas 43 y 44; la semilla 45 se llevó a 1M pasos). El número de pasos de entrenamiento por política base varía entre 10k y 55k según la tarea.

## Capacidades

- Planificación y control robótico para manipulación en simulación: MimicGen (Square-D0, Square-D1, Threading-D0, HammerCleanup-D1) y ManiSkill3 (LiftPegUpright).
- Generación de *chunks* de acción de 8 pasos mediante la política DiT de *flow matching*.
- Predicción de la dinámica: características visuales (DINOv2-S/14, dos cámaras) y propiocepción 8 pasos en el futuro.
- Evaluación de progreso de tarea mediante RoboMeter-4B ajustado con LoRA por tarea.
- Puntuación de acciones y estados para RL *online* mediante el modelo de valor en *ensemble*.
- Comparación de evaluadores: DVD (dinámica + valor) frente a la línea base Direct-Q.
- No dispone de capacidades de texto, código, visión generalista ni *tool calling*.

## Casos de uso

- Refinamiento de políticas de imitación en simulación: partir de una política base congelada (por ejemplo, `mimicgen/square_d0/base_policy`, entrenada 40k pasos) y aplicar DICE-RL+DVD con el modelo de dinámica `wm_dinov2s14_ph_conv_150k_cont150k` para mejorar la tasa de éxito sin reentrenar la política desde cero.
- Investigación en RL *online* robótico: reproducir las 12 políticas refinadas por tarea con semillas y configuraciones incluidas para comparar DICE-RL frente a DSRL y DVD frente a Direct-Q.
- Transferencia de evaluador de valor: sustituir `robometer_progress` por `robometer_progress_failure_cut` o `mc_return` para estudiar la sensibilidad del refinamiento a la inicialización del valor.
- ManiSkill3 LiftPegUpright como banco de pruebas: usar la política base de 10k pasos, el único modelo de dinámica y el modelo de valor `robometer_progress`, con el *checkpoint* de DICE-RL semilla 43 a 600k pasos.
- Generación de etiquetas de progreso automatizadas: emplear RoboMeter-4B con LoRA para anotar fotogramas de *rollouts* propios y entrenar nuevos modelos de valor.
- Estudio de modelos de dinámica en espacio latente: cargar `dino_wm/` (`.pt` + `.json`) para entrenar o evaluar predictores de estado siguiente sobre características DINOv2-S/14 de dos cámaras.
- Reproducibilidad y benchmarking de artículos: descargar sólo las partes necesarias con `snapshot_download` y `allow_patterns` para ahorrar ancho de banda frente a los 59 GB completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe las configuraciones de los experimentos (método, modelo de dinámica, modelo de valor y variante de RoboMeter por tarea) y los pasos de entrenamiento, pero no incluye tablas de tasas de éxito ni métricas numéricas.

## Requisitos de hardware

- El repositorio completo ocupa 59,0 GB en disco; cada carpeta de tarea pesa entre 11,0 GB (LiftPegUpright) y 23,6 GB (Square-D1 y Threading-D0), y cada carpeta de RoboMeter ronda los 9,4 GB por incluir el modelo fusionado junto al adaptador.
- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño de los componentes, el bloque más pesado es RoboMeter-4B (modelo de ~4 000 millones de parámetros), que en precisión reducida requiere del orden de 8–10 GB de VRAM.
- GPUs recomendadas: no disponibles en la documentación; por el uso de DINOv2-S/14 y RoboMeter-4B durante el entrenamiento y el etiquetado, se espera GPU con al menos 16–24 GB de memoria para el flujo completo.
- Encaje en GPU de consumo: no confirmado; el uso de inferencia sobre RoboMeter-4B en GPUs de 24 GB (por ejemplo, RTX 4090) es plausible, pero no está verificado en la información disponible.
- Opciones de despliegue: el repositorio emplea formatos PyTorch (`.pt`) y configuración LeRobot, no GGUF; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: las ejecuciones de LiftPegUpright distintas de DICE-RL semilla 43 se entrenaron en otro clúster y no están incluidas.

## Comparativa con modelos similares

| Aspecto | DVD (SRL-shared) | Direct-Q (línea base incluida) | RoboMeter-4B (componente interno) |
|---|---|---|---|
| Enfoque | Dinámica + valor para puntuar *chunks* de acción | Función Q directa sobre la política base | Etiquetado de progreso de tarea |
| Parámetros | No disponible (modelos pequeños) + RoboMeter-4B | Política base congelada | ~4 000 millones |
| Contexto | Horizonte de 8 acciones | Horizonte de 8 acciones | No aplicable |
| Licencia | No disponible | No disponible | No disponible |
| Disponibilidad | Repo público de 59 GB, sin modelos de tareas reales | Mismo repo (referido como línea base) | Incluido en cada carpeta de tarea |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se especifican términos para uso comercial, redistribución ni atribución.
- Idiomas no aplicables: son modelos de control robótico, no de texto.
- Entorno simulado únicamente en este repositorio: los modelos de las dos tareas reales (Peg Insertion y USB Hub Insertion) no están incluidos.
- Tampoco se incluyen los *datasets*, *replay buffers* ni datos intermedios, por lo que la reproducción completa exige reconstruir esos recursos.
- Cobertura parcial de experimentos: en LiftPegUpright sólo está DICE-RL semilla 43; las demás ejecuciones se entrenaron en otro clúster.
- Dependencia de características congeladas DINOv2-S/14 y de cámaras calibradas: el modelo de dinámica predice en ese espacio latente, no en píxeles.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de predicciones de dinámica erróneas fuera de la distribución de las demostraciones de cada tarea.
- Variantes de RoboMeter y de modelo de valor no equivalen entre sí: la elección (`failure_cut` frente a `full_episodes`, `robometer_progress` frente a `mc_return`) cambia la configuración experimental y debe respetarse según la tarea.
- Formatos dispares por método (`.pt` frente a `.zip` + `_svg.pt` para DSRL) requieren mantener juntos los archivos emparejados.

## Enlaces

- Hugging Face: https://huggingface.co/SRL-shared/dvd
- Artículo asociado: *Online Robot Policy Refinement via Dynamics–Value Decomposition* (DVD), ICLR 2027 (enlace no disponible en la información proporcionada)
