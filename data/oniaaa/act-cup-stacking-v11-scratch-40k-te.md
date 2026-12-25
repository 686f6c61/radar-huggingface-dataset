# oniaaa/act-cup-stacking-v11-scratch-40k-te

## Resumen

ACT V11 es una política de imitación (clonación de comportamiento) entrenada para una tarea robótica de apilado de vasos (*cup stacking*) con un brazo Franka Panda en simulación. Sigue la arquitectura ACT (Action Chunking Transformer) de LeRobot: un transformer que predice trozos de acciones (*action chunks*) a partir de observaciones de cámara frontal y de muñeca. El repositorio contiene los mismos pesos que la política original de DanielDo211 (commit `f3ae9a4`), entrenada por Ngoc Dung durante 40.000 actualizaciones con semilla 42, batch size 4 y learning rate 1e-5, con una cabeza ACT inicializada desde cero sobre un backbone ResNet18 preentrenado en ImageNet.

La variante publicada por oniaaa solo modifica el `config.json`: activa *temporal ensembling* con coeficiente 0,01 y fija `n_action_steps = 1`, de modo que la política replanifica en cada paso y promedia los chunks de acción solapados. Con ello pasa de una tasa de éxito del 83,0 % (249/300) a 90,0 % (270/300) en el entorno `Public-CupStacking-Eval-v0`, sobre 100 episodios por semilla y tres semillas.

Es relevante porque documenta de forma reproducible un ajuste puramente de inferencia (ensamblado temporal sobre los mismos pesos) que mejora la tasa de éxito 7 puntos porcentuales en robótica de manipulación, un dominio donde este tipo de variantes suelen quedar sin auditoría estadística. El modelo tiene 51.673.736 parámetros y un tamaño de repositorio de 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer): transformer sobre backbone ResNet18 preentrenado en ImageNet, con *action chunking* y *temporal ensembling* en inferencia |
| Parametros totales | 51.673.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no aplica (política de control robótico, sin entrada/salida de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (política LeRobot con `config.json`, preprocesador y postprocesador con estadísticas de normalización; sin estado del optimizador) |

## Arquitectura y entrenamiento

ACT combina un backbone convolucional ResNet18 (preentrenado en ImageNet) para codificar las imágenes de cámara frontal y de muñeca con un transformer codificador-decodificador que genera un chunk de acciones. En esta variante la cabeza ACT se entrena desde cero (*scratch*), mientras el backbone parte de pesos de ImageNet. El entrenamiento se realizó durante 40.000 actualizaciones, semilla 42, tamaño de batch 4 y tasa de aprendizaje 1e-5, sobre el dataset `DanielDo211/cup-stacking-v11-full` (Cup Stacking V11).

La única diferencia respecto al repositorio original de pesos es de inferencia: `temporal_ensemble_coeff = 0.01` y `n_action_steps = 1`. Con el ensamblado temporal activado, la política recalcula el chunk en cada paso y promedia las predicciones solapadas de chunks consecutivos, lo que reduce la varianza de la acción emitida. No hay datos disponibles sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO, ya que no se trata de un modelo de lenguaje.

## Capacidades

- Control robótico de manipulación de un brazo Franka Panda en simulación para la tarea concreta de apilado de vasos.
- Política de imitación entrenada end-to-end desde observaciones de imagen (cámara frontal y cámara de muñeca) más estado propioceptivo.
- Predicción de chunks de acción con replanificación en cada paso gracias a `n_action_steps = 1`.
- Ensamblado temporal de chunks de acción solapados con coeficiente 0,01, configurable frente a inferencia sin ensamblado.
- No soporta tool calling, function calling, agentes conversacionales ni capacidades multilingües: es un modelo de control continuo, no un modelo generativo de texto.
- No dispone de modo de razonamiento con etiquetas think, ni de entrada o salida de visión generalista tipo VLM.

## Casos de uso

- Investigación en clonación de comportamiento: reproducción del experimento de ACT sobre el dataset `Cup Stacking V11` para comparar configuraciones de entrenamiento (cabeza *scratch* frente a preentrenada, horizonte de acción, semillas) con un procedimiento de evaluación fijo de 100 episodios por semilla.
- Ablación de ensamblado temporal: usar este repositorio y el original de DanielDo211 como par controlado con pesos idénticos; permite aislar el efecto de `temporal_ensemble_coeff` y `n_action_steps` sobre la tasa de éxito sin retrabajo de entrenamiento.
- Validación de políticas antes de despliegue en hardware: servir como referencia de tasa de éxito (90,0 % en tres semillas) para comparar contra la propia política antes de trasladar el controlador a un Franka real, dado que el repositorio incluye el preprocesador y postprocesador con estadísticas de normalización.
- Benchmarking de frameworks de robótica: el modelo se ejecuta con la librería LeRobot y el script `scripts/rollout.py`, útil para medir latencias de inferencia y throughput en bucle cerrado (cuatro entornos paralelos en la evaluación publicada).
- Análisis estadístico de evaluación: los registros del conjunto `oniaaa/cup-stacking-eval-chung-hsi` permiten reproducir la prueba de McNemar exacta (p = 0,011, 42 episodios resueltos solo con ensamblado temporal frente a 21 solo sin él) y evaluar la variabilidad entre semillas.
- Docencia y prototipado de imitación: con 51,7 M de parámetros y 0,2 GB de pesos, el modelo cabe en un portátil con GPU de consumo para demostrar el ciclo completo de cargar una política ACT, ejecutar rollouts en simulación y comparar checkpoints.

## Benchmarks y rendimiento

Evaluación en `Public-CupStacking-Eval-v0`: 100 episodios por semilla, cuatro entornos en paralelo, cámaras frontal y de muñeca.

| Semilla | Original (ensamblado desactivado, horizonte 100) | Este repositorio (ensamblado activado) |
|---|---|---|
| 42 | 78 | 87 |
| 7 | 84 | 90 |
| 123 | 87 | 93 |
| **Total** | **249/300 (83,0 %)** | **270/300 (90,0 %)** |

Sobre episodios idénticos, 42 se resolvieron solo con ensamblado temporal y 21 solo sin él (prueba de McNemar exacta, p = 0,011). El autor advierte de que la variante se seleccionó usando estas mismas semillas, por lo que la cifra global puede ser ligeramente optimista. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 51,7 M de parámetros, los pesos ocupan del orden de 0,2 GB en el repositorio, por lo que el modelo cabe con holgura en cualquier GPU de consumo actual; la memoria adicional corresponde a activaciones de las dos cámaras y al búfer de chunks de acción.
- GPU recomendadas: no especificadas por el autor; el entrenamiento se describe en simulación con batch size 4. Cualquier GPU NVIDIA con soporte CUDA es suficiente para inferencia, y es plausible ejecutar en CPU con latencias mayores.
- Cabe en GPU de consumo: sí, el tamaño de 51,7 M de parámetros y 0,2 GB de pesos no plantea restricción de VRAM en GPUs de consumo.
- Opciones de despliegue: LeRobot (librería declarada en el Hub) con el script `scripts/rollout.py`; el despliegue debe hacerse sin `--policy_action_horizon`, porque el ensamblado temporal exige horizonte 1. Otras opciones (ONNX, TensorRT, vLLM, llama.cpp, Ollama, TGI) no están documentadas y no son aplicables tal cual a una política de acción continua.
- Latencia y throughput: no disponibles. La evaluación se ejecutó con cuatro entornos en paralelo, pero no se publican métricas de latencia ni de pasos por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Cup Stacking | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oniaaa/act-cup-stacking-v11-scratch-40k-te (este repo) | 51.673.736 | no aplica | 270/300 (90,0 %) con ensamblado temporal | no disponible | Hugging Face, librería LeRobot |
| DanielDo211/act-cup-stacking-v11-scratch-40k (rev `f3ae9a4`) | mismos pesos que esta variante | no aplica | 249/300 (83,0 %) sin ensamblado temporal | no disponible | Hugging Face, LeRobot |
| ACT original (Zhao et al., 2023) | no disponible | no aplica | no disponible en la información proporcionada | no disponible | Repositorio y paper originales; referencia de arquitectura |

## Limitaciones y advertencias

- Política específica de una tarea: solo está entrenada para apilar vasos con un Franka Panda en simulación sobre el dataset Cup Stacking V11; no generaliza a otras tareas ni a otros manipuladores sin reentrenamiento.
- La variante con ensamblado temporal se seleccionó usando las mismas semillas (42, 7, 123) que se reportan en la evaluación, por lo que la tasa del 90,0 % puede estar ligeramente sesgada al alza; la comparación con la política original sí está corregida mediante prueba de McNemar.
- Riesgo de alucinación no aplica en sentido lingüístico, pero sí existe riesgo de acciones erróneas en distribución de estados no vista (por ejemplo, perturbaciones u objetos distintos en el entrenamiento).
- Licencia no especificada en el Hub: no hay autorización explícita documentada para uso comercial; conviene contactar con el autor antes de integrar la política en un producto.
- Requisito operativo estricto: hay que ejecutar el rollout sin `--policy_action_horizon`, ya que el ensamblado temporal solo funciona con horizonte 1; un horizonte distinto invalida las cifras reportadas.
- La salida se almacena sin estado del optimizador, por lo que el repositorio no permite reanudar el entrenamiento, solo inferencia y evaluación.
- El despliegue a un robot real implica dominios distintos (dinámica, fricción, cámaras reales) y no está evaluado en la información disponible; el autor solo reporta métricas en simulación.
- No se han documentado sesgos ni limitaciones idiomáticas, porque el modelo no procesa texto; sí procede auditar sesgos de rendimiento ligados a la distribución del simulador y a la semilla de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oniaaa/act-cup-stacking-v11-scratch-40k-te
- Repositorio original con los mismos pesos: https://huggingface.co/DanielDo211/act-cup-stacking-v11-scratch-40k
- Dataset de entrenamiento Cup Stacking V11: https://huggingface.co/datasets/DanielDo211/cup-stacking-v11-full
- Logs de evaluación: https://huggingface.co/datasets/oniaaa/cup-stacking-eval-chung-hsi
