# sari-abdan/vial-sort-flux3-flux25-left-10000

## Resumen

`vial-sort-flux3-flux25-left-10000` es un checkpoint de política robótica publicado por el usuario sari-abdan como copia de seguridad de solo pesos. Se trata de un LoRA de FLUX 3 Action afinado sobre el modelo base `black-forest-labs/flux-3-action-so101`, orientado a una tarea concreta de clasificación de viales con un brazo robótico SO-101. El autor lo describe explícitamente como un checkpoint de investigación y no como un producto.

El entrenamiento parte del conjunto de datos `sari-abdan/vial-flux25_2cam_left`, compuesto por 25 demostraciones de una única tarea con dos cámaras (una en ángulo alto, etiquetada como left, y otra en la muñeca). El ajuste se realizó durante 10.000 pasos con batch de 4, con normalización calculada a partir de ese mismo dataset, entre el 5 y el 6 de octubre de 2026.

Su relevancia es limitada y muy específica: sirve como respaldo reproducible de un experimento de imitación con modelos de acción basados en FLUX 3, y como punto de partida para nuevos ajustes finos. No incluye estado de entrenamiento (optimizador, scheduler, RNG), por lo que no permite reanudar el entrenamiento original, aunque sí iniciar uno nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre FLUX 3 Action (política `flux3`), modelo base `black-forest-labs/flux-3-action-so101` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de lenguaje) |
| Licencia | flux-kommunity-license (etiquetada como `other` en el repo) |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre la política `flux3` del modelo base `black-forest-labs/flux-3-action-so101`. El LoRA se monta sobre una base intermedia, `outputs/flux3_bases/vial-flux25_left_25ep_9414f`, que el script `prepare_base.py` construye a partir del modelo original de Black Forest Labs; esa base intermedia no se incluye en el repositorio. El repositorio contiene la raíz del checkpoint (`pretrained_model/` con configuración, pesos, procesadores con sus estadísticas de normalización y `train_config`), una carpeta `ema/` con los pesos de media móvil exponencial y el `orig_README.md` del checkpoint original.

El entrenamiento usó 25 demostraciones de una sola tarea, dos cámaras (ángulo alto izquierdo y muñeca), 10.000 pasos con batch 4 y normalización derivada de ese dataset. No se documenta el número de tokens, la composición del dataset más allá de las demostraciones, ni si hubo RLHF o DPO; en el contexto de imitación robótica estos datos no aplican del mismo modo. El autor informa de que en el brazo real (7 de octubre) el modelo corrió a 15 Hz con congelaciones de 1,3 s y con la cámara de muñeca desconectándose, y que no se registró ningún recuento de éxito.

## Capacidades

- Generación de acciones motrices para un brazo SO-101 en una tarea de clasificación de viales.
- Política de imitación entrenada con dos cámaras (ángulo alto y muñeca), condicionada por observaciones visuales.
- Ejecución a 15 Hz en el hardware del autor, con congelaciones intermitentes de 1,3 s.
- Punto de partida para nuevos ajustes finos sobre el mismo modelo base.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, multilingüismo, visión general, audio ni modo de pensamiento.

## Casos de uso

- Reproducción de experimentos de imitación: descargar el checkpoint con `tools/backup_model_hf.py pull` o `hf download` para restaurarlo en `outputs/flux3_lora_vial-flux25_left/checkpoints/010000` y volver a lanzar `rollout.sh`.
- Punto de partida para un nuevo fine-tune: al conservar configuración, pesos y procesadores con estadísticas de normalización, permite iniciar un entrenamiento nuevo sobre la misma tarea sin reentrenar desde el modelo base.
- Comparación de variantes de política: sirve como referencia frente a otros checkpoints de la misma familia `flux3` sobre el mismo dataset de viales.
- Estudio de robustez de políticas visuales: útil para analizar los fallos observados (congelaciones de 1,3 s y pérdida de la cámara de muñeca) en condiciones reales.
- Docencia e investigación en robótica de manipulación: ejemplo acotado de pipeline LeRobot con LoRA sobre un modelo de acción, con 25 demostraciones y una sola tarea.
- Auditoría de licencias y trazabilidad: el repositorio conserva el README original y la configuración de entrenamiento, lo que facilita revisar el origen de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica únicamente una frecuencia de ejecución de 15 Hz en el brazo, congelaciones de 1,3 s y caída de la cámara de muñeca, sin recuento de éxito registrado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el flujo documentado es LeRobot con los scripts del autor (`tools/backup_model_hf.py`, `rollout.sh`) y descarga vía `hf download`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: 15 Hz en el hardware del autor, con congelaciones de 1,3 s; no se aportan más métricas.
- Tamaño del repositorio: 0,9 GB, lo que da una idea del orden de magnitud del checkpoint.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints comparables de la misma familia ni métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Checkpoint de investigación, no un producto: el propio autor lo califica así.
- Entrenado con solo 25 demostraciones de una única tarea; no se espera generalización a otras tareas ni entornos.
- Sin recuento de éxito registrado en la ejecución real, por lo que no hay evidencia cuantitativa de fiabilidad.
- Fallos observados en el brazo: congelaciones de 1,3 s y desconexión de la cámara de muñeca.
- No incluye `training_state/` (optimizador, scheduler, RNG): no se puede reanudar el entrenamiento original, solo iniciar uno nuevo.
- La base intermedia (`vial-flux25_left_25ep_9414f`) no está incluida; hay que reconstruirla con `prepare_base.py`.
- Licencia flux-kommunity-license: conviene revisar `LICENSE.md` antes de cualquier uso comercial, ya que impone condiciones específicas.
- Sin idiomas ni capacidades de lenguaje declaradas; no es un modelo de texto.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí de acciones incorrectas o inseguras en el robot; requiere supervisión en entornos físicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sari-abdan/vial-sort-flux3-flux25-left-10000
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-action-so101
- Dataset de entrenamiento: https://huggingface.co/datasets/sari-abdan/vial-flux25_2cam_left
- Licencia: https://huggingface.co/sari-abdan/vial-sort-flux3-flux25-left-10000/blob/main/LICENSE.md
- LeRobot: https://github.com/huggingface/lerobot
