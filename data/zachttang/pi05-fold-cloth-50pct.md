# zachttang/pi05-fold-cloth-50pct

## Resumen

pi05-fold-cloth-50pct es un conjunto de checkpoints de política robótica (vision-language-action, VLA) derivados del modelo base pi05 de Physical Intelligence, publicados por el usuario zachttang a través del framework OpenPI. El modelo está especializado en una única tarea manipulativa: doblar un mantel por la mitad. La instrucción de tarea asociada es "Fold the tablecloth in half". Se trata de un fine-tuning del checkpoint pi05_base sobre un subconjunto del 50 % de los episodios de entrenamiento de una tarea de plegado de tela, con semilla 42, batch size 128 y un presupuesto de 15 épocas.

El repositorio contiene checkpoints de inferencia en formato Orbax (no safetensors ni GGUF), pensados para cargarse con el código y la configuración personalizados de OpenPI, no mediante `from_pretrained` de Transformers. Incluye los pasos 2000, 4000, 6000, 8000, 10000, 12000 y el paso final 13559, cada uno con directorios `params/` y `assets/` (estadísticas de normalización e identificadores de episodios). El estado del optimizador se excluye deliberadamente.

Su relevancia es acotada: es un artefacto de investigación reproducible para experimentar con políticas VLA en tareas de manipulación deformable, no un modelo de propósito general. El tamaño del repositorio (87,1 GB) refleja la acumulación de múltiples checkpoints de un modelo VLA de gran tamaño. No hay resultados de evaluación publicados ni licencia especificada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi05 de OpenPI; no se detalla la arquitectura interna en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints Orbax en precisión de entrenamiento) |
| Idiomas soportados | en (inglés, para la instrucción de tarea) |
| Licencia | no disponible (el autor no la ha especificado) |
| Formato de pesos | Orbax (checkpoints JAX), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `pi05_base` (almacenado en `gs://openpi-assets/checkpoints/pi05_base/params`) y se somete a fine-tuning completo (no LoRA, según la model card, que distingue entre ejecuciones con LoRA y ejecuciones con fine-tuning completo) sobre la configuración `pi05_fold_cloth_real`. La tarea es de manipulación robótica con adaptación conjunta de articulaciones y pinza estilo ALOHA, acciones de articulación en modo delta y tres cámaras de entrada: `cam_high`, `cam_wrist_left` y `cam_wrist_right`.

El entrenamiento se ejecutó con semilla 42, batch size 128 y 15 épocas, sobre el 50 % de los episodios disponibles de la tarea de plegado de tela (el porcentaje del nombre alude a ese subconjunto). El run se identifica como `fold_cloth_50pct_s42_bs128_e15_71892`. No se especifican en la información disponible el número de tokens, la composición del dataset, ni si hubo RLHF o DPO; en modelos VLA de este tipo el entrenamiento es típicamente de imitación supervisada sobre demostraciones, pero este dato no se confirma en la model card.

## Capacidades

- Ejecución de una tarea manipulativa concreta: doblar un mantel por la mitad a partir de la instrucción en inglés "Fold the tablecloth in half".
- Control robótico de bajo nivel: genera acciones de articulación en modo delta y comandos de pinza con adaptación ALOHA.
- Percepción multimodal: consume tres flujos de cámara (`cam_high`, `cam_wrist_left`, `cam_wrist_right`).
- Condicionamiento por instrucción en lenguaje natural (en inglés).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, matemáticas, código ni visión general fuera del contexto robótico.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Investigación en manipulación deformable: servir como punto de partida reproducible para estudiar el plegado de telas con políticas VLA, comparando los distintos checkpoints (2000 a 13559) para analizar la evolución del aprendizaje a lo largo del entrenamiento.
- Reproducción de experimentos: el run identificado (`fold_cloth_50pct_s42_bs128_e15_71892`), la semilla y la configuración permiten replicar el entrenamiento y contrastar resultados con otras ejecuciones del mismo autor.
- Ablación de subconjuntos de datos: al estar entrenado sobre el 50 % de los episodios, sirve para comparar frente a runs con el 100 % u otros porcentajes y medir el efecto del volumen de datos en la tarea.
- Evaluación de checkpoints intermedios: los pasos 2000-13559 permiten estudiar curvas de rendimiento y seleccionar el punto óptimo antes del sobreajuste.
- Base para fine-tuning en tareas similares: puede inicializarse para doblar otras prendas o telas, reutilizando las estadísticas de normalización incluidas en `assets/`.
- Integración en pipelines de simulación o banco de pruebas: cargando los checkpoints Orbax con el código OpenPI correspondiente para validar políticas antes de desplegarlas en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de evaluación de la política aún no se han reportado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 87,1 GB, pero corresponde a la suma de múltiples checkpoints, no al peso de uno solo.
- GPU recomendadas: no disponible en la información proporcionada; el formato Orbax/JAX requiere GPUs compatibles con JAX (típicamente NVIDIA A100/H100 para modelos VLA de este tamaño).
- ¿Cabe en GPU de consumo? No disponible; sin conocer el número de parámetros no puede confirmarse.
- Opciones de despliegue: carga mediante el código y la configuración personalizados de OpenPI (JAX/Orbax). No es compatible con `from_pretrained` de Transformers, ni con llama.cpp, Ollama, vLLM o TGI en su formato actual.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-fold-cloth-50pct | no disponible | no disponible | Plegado de tela | no disponible | Hugging Face (zachttang) |
| pi05_base (Physical Intelligence) | no disponible | no disponible | VLA generalista | no disponible | Checkpoint base referenciado en GCS |
| Otras ejecuciones OpenPI del mismo autor | no disponible | no disponible | Plegado de tela (otros subconjuntos/LoRA) | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Especialización extrema: solo ejecuta la tarea "Fold the tablecloth in half"; no es un modelo de propósito general.
- Sin evaluación publicada: no hay métricas de éxito de la política, por lo que se desconoce su fiabilidad real.
- Licencia no especificada: no puede asumirse uso comercial; el autor no ha definido condiciones.
- Formato no estándar: requiere el código y la configuración de OpenPI; no funciona con herramientas habituales de inferencia (Transformers, llama.cpp, vLLM).
- Dependencia de estructura de directorios: deben preservarse `params/` y `assets/` para cargar correctamente el checkpoint.
- Idiomas: la instrucción está en inglés; no se documenta soporte multilingüe.
- Sesgos: no documentados; al entrenarse sobre un subconjunto del 50 % de episodios, puede presentar menor robustez que un modelo entrenado con el conjunto completo.
- Riesgo de sobreajuste al subconjunto reducido de datos, especialmente en los checkpoints de mayor número de pasos.
- Estado del optimizador excluido: no es posible reanudar el entrenamiento desde estos checkpoints, solo inferencia.
- Algunos checkpoints podrían estar aún subiéndose según advierte la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zachttang/pi05-fold-cloth-50pct
- Configuración de entrenamiento del run: training/README.md dentro del repositorio
- Checkpoint base referenciado: gs://openpi-assets/checkpoints/pi05_base/params
- Framework OpenPI (Physical Intelligence): no se proporciona enlace directo en la información disponible
