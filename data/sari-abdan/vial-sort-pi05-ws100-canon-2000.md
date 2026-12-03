# sari-abdan/vial-sort-pi05-ws100-canon-2000

## Resumen

`vial-sort-pi05-ws100-canon-2000` es un checkpoint de investigación de robótica publicado en Hugging Face por el usuario `sari-abdan`. No es un modelo de lenguaje, sino una política de control visuomotor obtenida mediante ajuste fino completo (full fine-tune) del modelo base `lerobot/pi05_base` (π0.5, de Physical Intelligence) sobre 100 demostraciones de una tarea concreta de manipulación: ordenar viales con un brazo robótico SO-101. El checkpoint corresponde al paso 2.000 de un entrenamiento de 12.000 pasos ejecutado los días 19 y 20 de octubre de 2026, con batch de 16.

El modelo resuelve una tarea muy acotada: dado un prompt que indica el slot de origen de un vial y la imagen de cinco cámaras, la política genera las acciones del brazo para moverlo. El autor documenta explícitamente un atajo de comportamiento (shortcut): el modelo lee el slot de origen del prompt, pero toma el destino de la escena, porque cada sesión de grabación usó un único destino. Este sesgo aparece ya en el paso 2.000 y se mantiene en el 12.000, lo que descarta que sea sobreentrenamiento.

Es relevante ahora como ejemplo de buenas prácticas de documentación en robótica open source: el autor publica un backup de solo pesos, advierte de que es un checkpoint de investigación y no un producto, y detalla el origen exacto del entrenamiento, los datos y las limitaciones observadas. El tamaño del repositorio es de 9,4 GB y el modelo tiene 4.143.404.816 parámetros según los safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política visuomotora π0.5 (pi05), ajuste fino completo de `lerobot/pi05_base` |
| Parámetros totales | 4.143.404.816 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (política de robótica, no modelo de lenguaje) |
| Tipos de cuantización | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (el prompt de la tarea está en inglés según la model card) |
| Licencia | gemma |
| Formato de pesos | safetensors (estructura `pretrained_model/` de LeRobot) |

## Arquitectura y entrenamiento

La política se basa en π0.5 (`pi05`), un modelo visuomotor de tipo vision-language-action que combina percepción por cámaras con generación de acciones motoras. El checkpoint es un ajuste fino completo desde `lerobot/pi05_base`, no un LoRA ni un adaptador. La entrada son cinco cámaras y un prompt textual que describe el movimiento; la salida es la secuencia de acciones del brazo SO-101.

El entrenamiento usó 100 demostraciones del dataset `sari-abdan/vial-sort-slots-100_canon` (local `data/vial-sort-ws100_trim_canon`), con los tramos de inactividad al inicio y al final recortados y una única formulación textual por movimiento. Se ejecutaron 12.000 pasos con batch 16 en la ejecución `pi05_full_vial-sort-ws100_canon_base12k`. El repositorio contiene únicamente el directorio `pretrained_model/` (configuración, pesos, procesadores con sus estadísticas de normalización y `train_config`); no incluye `training_state/` (optimizador, scheduler, RNG), por lo que se puede usar para inferencia o iniciar un nuevo ajuste fino, pero no reanudar el entrenamiento original.

## Capacidades

- Control visuomotor de un brazo robótico SO-101 para la tarea de ordenar viales.
- Percepción multimodal a partir de cinco cámaras simultáneas.
- Interpretación de un prompt textual que especifica el slot de origen del vial.
- Generación de secuencias de acciones motoras para manipulación física.
- Capacidad de servir como punto de partida para nuevos ajustes finos sobre la misma tarea o tareas relacionadas.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, tool calling, agentes multi-paso ni capacidades multilingües: es una política de robótica, no un LLM.

## Casos de uso

- Investigación en manipulación robótica: reproducir el experimento de ordenación de viales con un SO-101 y comparar el comportamiento del paso 2.000 con el del paso 12.000 para estudiar la evolución del atajo de destino.
- Punto de partida para nuevos ajustes finos: al incluir configuración, pesos y estadísticas de normalización, se puede lanzar un nuevo entrenamiento sobre el mismo dataset o uno ampliado, aunque no se puede reanudar el original.
- Estudio de sesgos de datos en políticas visuomotoras: el atajo documentado (destino tomado de la escena en lugar del prompt) sirve como caso de análisis de cómo la composición del dataset condiciona el comportamiento aprendido.
- Evaluación de pipelines LeRobot: el checkpoint se integra en el flujo de `rollout.sh` del autor y permite validar herramientas de backup y restauración de modelos (`tools/backup_model_hf.py`).
- Docencia y demostraciones de vision-language-action: útil para mostrar cómo se ajusta un modelo π0.5 completo sobre pocas demostraciones y qué limitaciones aparecen con 100 episodios.
- Reproducibilidad de experimentos: al estar publicados el dataset, el run y la configuración, permite replicar el entrenamiento y verificar los resultados reportados por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo describe una prueba cualitativa (probe del 21 de octubre) que muestra el mismo atajo de destino en los pasos 2.000 y 12.000, sin métricas numéricas de éxito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 4.143 millones de parámetros en safetensors sin cuantizar, el peso de los pesos ronda los 8,3 GB en FP16, a lo que hay que sumar activaciones y procesadores de imagen de cinco cámaras.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, una GPU con 16-24 GB de VRAM (RTX 4090, A100 40 GB, H100) sería el rango razonable, pero el autor no lo especifica.
- ¿Cabe en GPU de consumo? Probablemente en GPUs de 24 GB, pero no está confirmado en la documentación.
- Opciones de despliegue: LeRobot (librería declarada) y el flujo `rollout.sh` del autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vial-sort-pi05-ws100-canon-2000` (este) | 4.143.404.816 | no disponible | Ordenar viales con SO-101 | gemma | Hugging Face, 0 descargas |
| `sari-abdan/vial-sort-pi05-ws100-canon-12000` | no disponible | no disponible | Misma tarea, paso 12.000 del mismo run | gemma | Hugging Face |
| `lerobot/pi05_base` | no disponible | no disponible | Política base π0.5 de propósito general | no disponible | Hugging Face |

La comparación más directa es con el checkpoint del paso 12.000 del mismo entrenamiento, que según el autor muestra el mismo atajo de destino. El modelo base `lerobot/pi05_base` es el punto de partida sin ajustar. No se dispone de datos de benchmarks para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un producto: el propio autor lo califica así y no recomienda su uso en producción.
- Atajo de comportamiento documentado: el modelo lee el slot de origen del prompt pero toma el destino de la escena, porque cada sesión de grabación usó un único destino. Esto limita su generalización a configuraciones con destinos variables.
- El atajo ya está presente en el paso 2.000 y persiste en el 12.000, por lo que no se corrige con más entrenamiento sobre los mismos datos.
- No incluye `training_state/`: no se puede reanudar el entrenamiento original, solo iniciar uno nuevo.
- Entrenado con solo 100 demostraciones de una tarea muy específica; la generalización a otras tareas, brazos o entornos no está validada.
- Licencia `gemma`: conviene revisar los términos de la licencia Gemma antes de cualquier uso comercial, ya que impone restricciones y obligaciones específicas.
- Sin datos de benchmarks ni métricas de tasa de éxito publicadas; el rendimiento real en la tarea no está cuantificado.
- Idiomas y capacidades lingüísticas no documentados; el prompt de la tarea está en inglés según la model card.
- Riesgo de alucinación no aplica en el sentido de los LLM, pero sí existe riesgo de acciones erróneas del brazo derivadas del sesgo de destino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sari-abdan/vial-sort-pi05-ws100-canon-2000
- Checkpoint del paso 12.000 del mismo run: https://huggingface.co/sari-abdan/vial-sort-pi05-ws100-canon-12000
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/sari-abdan/vial-sort-slots-100_canon
