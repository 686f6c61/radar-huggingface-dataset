# SeanLiu0272/a2a_fruitV3_40

## Resumen

a2a_fruitV3_40 es un conjunto de checkpoints de política robótica basada en flow-matching, desarrollado por el usuario SeanLiu0272 y publicado en Hugging Face bajo el pipeline `robotics`. No se trata de un modelo de lenguaje, sino de un modelo de imitación (imitation learning) entrenado para control robótico real, concretamente sobre el dataset de teleoperación `fruitV3_40`, compuesto por 40 episodios grabados a 30 Hz con cámara de cabeza y cámara de muñeca a resolución 128x128, con un espacio de acción de 7 dimensiones.

El núcleo del modelo es `A2ANoiseImagePolicy`, una política de flow-matching de aproximadamente 47,9 millones de parámetros que predice acciones motoras a partir de observaciones visuales. El repositorio incluye además dos ejecuciones adicionales de tareas reales (`nut_washer_v3_N77` y `pen_cabinet_N67`), ambas completadas con 500 épocas de entrenamiento, junto con los artefactos originales de fruit, que constituyen una instantánea tomada a mitad de entrenamiento (épocas 0-156 de 500 planificadas).

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación de nicho, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados. Su interés radica en ser un ejemplo reproducible de flow-matching aplicado a manipulación robótica real, con código disponible en GitHub y checkpoints con checksums SHA-256 verificables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de flow-matching (`a2a_noise`, `A2ANoiseImagePolicy`) |
| Parámetros totales | 47,9 M (artefactos originales fruit) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de control robótico) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`.ckpt`, cargados con `torch.load` y `dill`) |

## Arquitectura y entrenamiento

El modelo emplea una política de flow-matching condicionada por observaciones visuales. La entrada combina la cámara de cabeza (`agentview_rgb`) y la cámara de muñeca (`robot0_eye_in_hand_rgb`), ambas a 128x128, y produce un vector de acción de 7 dimensiones. El entrenamiento se realizó sobre el dataset de teleoperación `fruitV3_40` (40 episodios a 30 Hz), con un split del 10 % de episodios fijado con semilla 42, según se documenta en `split.json` y `run_info.json`.

Los artefactos originales de fruit corresponden a una instantánea de las épocas 0-156 de un plan de 500 épocas; el checkpoint de la época 250 se añadió posteriormente de forma separada. El mejor checkpoint de fruit registra un `val_action_mse` de 0,00887 en la época 25. Las dos ejecuciones añadidas el 2026-11-11 completaron 500 épocas cada una y guardan cinco checkpoints por ejecución (incluido `best.ckpt`). La ejecución `nut_washer_v3_N77` alcanzó su mejor validación en la época 10 con MSE 0,005429, y `pen_cabinet_N67` también en la época 10 con MSE 0,003564. El entrenamiento se orquestó con Hydra y se registró en Weights & Biases (run `xcmtu4i1`).

## Capacidades

- Generación de acciones motoras de 7 dimensiones a partir de observaciones visuales de dos cámaras.
- Aprendizaje por imitación mediante flow-matching, adecuado para políticas de manipulación robótica.
- Control reactivo a 30 Hz, coincidiendo con la frecuencia de captura del dataset de entrenamiento.
- Soporte de reanudación de entrenamiento: `latest.ckpt` incluye estado completo (optimizador, RNG) y admite `--resume`.
- Checkpoints periódicos y `best.ckpt` para evaluación y despliegue.
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento; no es un modelo de lenguaje.

## Casos de uso

- Manipulación de fruta en entorno real: la política entrenada sobre `fruitV3_40` puede ejecutar tareas de recogida o colocación de piezas de fruta usando las dos cámaras como entrada, aprovechando que el modelo fue ajustado específicamente a esa distribución visual y de acciones.
- Atornillado de tuerca y arandela: el checkpoint `nut_washer_v3_N77` (mejor MSE 0,005429) está entrenado para esta tarea concreta y puede desplegarse directamente en el robot correspondiente para secuencias de ensamblaje.
- Inserción de bolígrafo en armario: el checkpoint `pen_cabinet_N67` (mejor MSE 0,003564) sirve para tareas de colocación precisa en un receptáculo, un caso típico de manipulación fina donde el flow-matching modela la distribución multimodal de trayectorias.
- Reanudación y ajuste fino de entrenamientos: `latest.ckpt` permite continuar el entrenamiento desde la época 156 con el estado del optimizador y del generador aleatorio, útil para experimentos de investigación que necesiten reproducir o extender la ejecución original.
- Evaluación comparativa de políticas de imitación: los checkpoints periódicos (50, 100, 150, 250, 200, 300, 400, 500) permiten analizar la evolución del error de validación a lo largo del entrenamiento y comparar estrategias de selección de checkpoint.
- Reproducibilidad y auditoría: `MANIFEST.sha256` y los ficheros de configuración (`.hydra/`, `launch_*.txt`, `split.json`) permiten verificar la integridad de los artefactos y reproducir la partición de episodios con semilla 42.
- Investigación en flow-matching para robótica: el código en GitHub (`roboverse_learn/il/il_run_real_robot.sh`) y los scripts documentados en `README_real_robot.md` permiten reutilizar la receta de entrenamiento en nuevos datasets de teleoperación.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados son errores de validación de acción (MSE), no benchmarks estándar de lenguaje o visión.

| Ejecución | Mejor época | Mejor val_action_mse |
|---|---|---|
| fruitV3_40 (original) | 25 | 0,00887 |
| nut_washer_v3_N77 | 10 | 0,005429 |
| pen_cabinet_N67 | 10 | 0,003564 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes de robótica como success rate en simulador) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 47,9 M de parámetros, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer, aunque el consumo real depende del pipeline de percepción y del robot.
- GPU recomendadas: no disponibles en la documentación; por tamaño, una RTX 4090 o incluso GPUs de gama media serían suficientes para la política, pero no se especifica.
- Cabe en GPU consumer: sí, previsiblemente, dado el reducido número de parámetros; sin confirmación oficial.
- Opciones de despliegue: carga mediante `torch.load(path, map_location="cpu", pickle_module=dill, weights_only=False)` y posterior `.to(device)` del normalizador tras `load_state_dict`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de flow-matching para manipulación robótica ni datos que permitan una comparación rigurosa de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento multi-paso; cualquier uso fuera del control robótico carece de sentido.
- Licencia no declarada: no se especifican condiciones de uso comercial, redistribución ni modificación; debe contactarse con el autor antes de cualquier uso en producción.
- Artefacto de investigación con cero descargas y cero likes: no hay evidencia de validación por terceros ni de éxito en tareas fuera de las ejecuciones documentadas.
- Los artefactos originales de fruit son una instantánea a mitad de entrenamiento (épocas 0-156 de 500); no representan un modelo final convergido.
- El mejor checkpoint de fruit se alcanzó en la época 25, lo que sugiere posible sobreajuste o estancamiento posterior; los MSE de validación deben interpretarse con cautela.
- Dependencia estricta de la configuración de cámaras y del robot del dataset (`agentview_rgb`, `robot0_eye_in_hand_rgb`, 128x128, acción de 7 dimensiones); no es transferible sin reentrenamiento.
- Riesgo de fallo en distribución: cambios de iluminación, posición de cámara u objeto pueden degradar el rendimiento sin que existan métricas publicadas de robustez.
- No se documentan sesgos ni evaluaciones de seguridad física; en robótica real, un fallo de política puede causar daños materiales o personales.

## Enlaces

- Hugging Face: https://huggingface.co/SeanLiu0272/a2a_fruitV3_40
- Repositorio de código: https://github.com/seanliu7081/A2A_Flow_Matching
- Script de entrenamiento: `roboverse_learn/il/il_run_real_robot.sh`
- Documentación de entrenamiento: `roboverse_learn/il/README_real_robot.md`
- Run de Weights & Biases: `xcmtu4i1` (log binario omitido en el repositorio)
- Checksums: `MANIFEST.sha256` en la raíz del repositorio
