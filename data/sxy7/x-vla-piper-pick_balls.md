# SXY7/X-VLA-Piper-pick_balls

## Resumen

X-VLA Piper: pick_balls es un conjunto de checkpoints de ajuste fino completo (full-parameter fine-tuning) del modelo vision-language-action (VLA) X-VLA-Pt, desarrollado por el autor SXY7 y publicado en Hugging Face. El modelo resuelve el problema de control robótico de manipulación: dado un par de imágenes RGB (vista superior y muñeca derecha) más el estado de las articulaciones, predice una secuencia de acciones articulares absolutas de siete dimensiones para un brazo robótico Piper. El repositorio contiene 17 checkpoints completos, desde el paso 40.000 hasta el 200.000, cada uno con pesos, configuración, normalización de la tarea y estado del optimizador.

La relevancia de esta publicación es doble: por un lado, es un ejemplo de ajuste fino de un VLA open source sobre un robot concreto (Piper) y una tarea concreta (recoger bolas); por otro, el autor documenta exhaustivamente el proceso de recuperación y verificación de los checkpoints, incluyendo hashes SHA256 y un manifiesto de normalización. Esto lo convierte en material útil para reproducir experimentos de VLA, aunque su naturaleza es la de un artefacto de entrenamiento más que la de un modelo listo para producción.

No se dispone de información pública sobre la arquitectura interna, el número de parámetros ni los datos de entrenamiento originales de X-VLA-Pt en la información proporcionada; la model card se limita al contrato de entrada/salida y al inventario de checkpoints. El tamaño del repositorio (179,4 GB) y el tamaño de cada checkpoint (unos 10,56 GB) son los únicos indicadores indirectos de escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA); detalles internos no disponibles |
| Parametros totales | No disponible (checkpoint de ~10,56 GB en safetensors) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors de precisión completa) |
| Idiomas soportados | No disponible (modelo orientado a control robótico, no a texto) |
| Licencia | No disponible |
| Formato de pesos | safetensors (model.safetensors por checkpoint) |
| Modelo base | 2toINF/X-VLA-Pt |
| Entradas | RGB superior y RGB muñeca derecha, 224x224; tercera vista enmascarada |
| Propriocepción | 7 valores medidos de articulación/pinza |
| Salidas | 30 acciones absolutas de 7 dimensiones (articulación/pinza) |
| Checkpoints | 17 (pasos 40.000 a 200.000, cada 10.000) |
| Librería | piper |
| Dependencias | Transformers 4.51.3, commit upstream X-VLA 6c4ecfb8be458ae7c0c96094e4b0add4174f4fe2 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de X-VLA-Pt más allá de su categoría (vision-language-action). La model card especifica el contrato de entrada y salida: dos vistas RGB de 224x224 (superior y muñeca derecha, con la tercera vista enmascarada), siete valores de propriocepción (articulaciones y pinza) y una predicción de 30 acciones absolutas de siete dimensiones. La configuración guardada fija `action_mode=auto`, `real_action_dim=7` y `max_action_dim=20`, lo que sugiere un espacio de acción máximo de 20 dimensiones del que se usan 7 efectivas.

El entrenamiento consistió en un ajuste fino de todos los parámetros (full-parameter fine-tuning) sobre el modelo base X-VLA-Pt, con 17 checkpoints guardados cada 10.000 pasos entre los pasos 40.000 y 200.000. Cada checkpoint incluye `model.safetensors`, configuración de modelo/procesador/tokenizador, `piper_manifest.json` (normalización de la tarea y metadatos del dataset) y `training_state.pt` (estado AdamW, paso, RNG y argumentos de entrenamiento). El autor indica que el entrenador de recuperación no preservó un cursor exacto del dataset iterable, lo que es un caveat de reproducibilidad. No se especifican el número de tokens, la composición del dataset ni si hubo RLHF/DPO; tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Control robótico de manipulación: predice secuencias de 30 acciones absolutas de 7 dimensiones (articulaciones y pinza) para un brazo Piper.
- Percepción visual multimodal: procesa dos vistas RGB simultáneas de 224x224 (superior y muñeca derecha).
- Integración de propriocepción: incorpora siete valores medidos de articulación/pinza como entrada.
- Tarea específica: recogida de bolas (pick_balls) sobre el robot Piper.
- Ajuste fino completo: todos los parámetros del modelo base fueron actualizados, no solo adaptadores.
- Reanudación de entrenamiento: los checkpoints incluyen estado del optimizador AdamW, paso, RNG y argumentos, lo que permite continuar el entrenamiento.
- Verificación de integridad: hashes SHA256 por checkpoint y ficheros de verificación publicados tras la subida.

No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual, matemáticas, código, visión general, audio ni modo thinking; el modelo está especializado en control robótico.

## Casos de uso

- Investigación en VLA: servir como punto de partida para estudiar cómo se comporta un VLA ajustado sobre un robot concreto a lo largo de 17 checkpoints, comparando la evolución de la política entre los pasos 40.000 y 200.000.
- Reproducción de experimentos de manipulación: cargar el checkpoint deseado con XVLA y XVLAProcessor del commit upstream indicado y replicar la tarea pick_balls sobre un Piper real o simulado, respetando las estadísticas de normalización de `piper_manifest.json`.
- Ajuste fino posterior (continual fine-tuning): reutilizar `training_state.pt` para reanudar el entrenamiento con nuevos datos de la misma tarea, aunque el cursor del dataset no se haya preservado.
- Evaluación de robustez de políticas robóticas: comparar checkpoints tempranos y tardíos para medir la estabilidad de la política y detectar sobreajuste o degradación.
- Base para transferencia a otras tareas de pick-and-place: partir de este ajuste y reentrenar sobre una tarea relacionada con el mismo robot Piper y el mismo contrato de entrada.
- Docencia y divulgación: ilustrar el flujo completo de ajuste fino de un VLA, desde el modelo base hasta los checkpoints verificados con hashes, en cursos de robótica o aprendizaje por imitación.
- Auditoría de artefactos de entrenamiento: usar los ficheros de verificación (`verification/*.json`, `complete.json`, `upload-verification.json`) como ejemplo de buenas prácticas de integridad en la publicación de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de éxito de la tarea, tasas de acierto, errores de posición ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: cada checkpoint pesa unos 10,56 GB en safetensors de precisión completa, por lo que se necesita al menos esa cantidad de VRAM más overhead de activaciones y del procesador visual; una estimación conservadora sitúa el mínimo en torno a 16-24 GB en FP16/BF16.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) o RTX 4090 (24 GB) para inferencia en precisión completa; GPUs con menos VRAM requerirían cuantización, no documentada por el autor.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y RTX 3090 (24 GB) en BF16; en GPUs de 16 GB o menos no hay garantía sin cuantización.
- Opciones de despliegue: la model card indica cargar con XVLA y XVLAProcessor desde el código fuente de X-VLA (commit 6c4ecfb8be458ae7c0c96094e4b0add4174f4fe2) con Transformers 4.51.3. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 179,4 GB; conviene descargar solo el checkpoint necesario.

## Comparativa con modelos similares

No se dispone de datos de arquitectura, parámetros ni benchmarks de X-VLA-Pt en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa rigurosa con alternativas como OpenVLA, RT-2 o π0. Se indica "no disponible" para los campos comparativos.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| X-VLA Piper: pick_balls | No disponible | No disponible | No disponible | Hugging Face (SXY7) |
| Alternativas VLA (OpenVLA, RT-2, π0) | No disponible en esta ficha | No disponible | No disponible | No verificado en la información proporcionada |

## Limitaciones y advertencias

- Especialización extrema: el modelo está ajustado para una única tarea (pick_balls) y un único robot (Piper); no es un modelo de propósito general.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que contactar con el autor o revisar el modelo base antes de cualquier despliegue productivo.
- Reproducibilidad parcial: el entrenador de recuperación no preservó el cursor exacto del dataset iterable, por lo que reanudar el entrenamiento no reproducirá exactamente la misma secuencia de datos.
- Dependencia de versión: requiere el commit upstream concreto de X-VLA y Transformers 4.51.3; otras versiones pueden romper la carga o el contrato de acciones.
- Normalización crítica: es obligatorio preservar las estadísticas de normalización y el `domain_id` de `piper_manifest.json`; ignorarlas produce acciones incorrectas.
- Riesgo de alucinación en el sentido de acciones no válidas o inseguras: al ser una política robótica, predicciones erróneas pueden causar colisiones o daños; se recomienda supervisión y límites de seguridad en el robot.
- Sesgos: no documentados; el dataset de entrenamiento no se describe, por lo que se desconocen sesgos de distribución (posiciones, iluminación, tipos de bolas).
- Idiomas: no aplica; el modelo no procesa texto libre.
- Sin benchmarks: no hay evidencia publicada de tasa de éxito ni de robustez fuera de la distribución de entrenamiento.
- Tamaño del repositorio: 179,4 GB dificultan la descarga y el versionado; conviene usar descarga selectiva por checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SXY7/X-VLA-Piper-pick_balls
- Modelo base: https://huggingface.co/2toINF/X-VLA-Pt
- Checkpoint de ejemplo (paso 200000): https://huggingface.co/SXY7/X-VLA-Piper-pick_balls/tree/main/checkpoint-200000
- Commit upstream de X-VLA referenciado: 6c4ecfb8be458ae7c0c96094e4b0add4174f4fe2 (repositorio de X-VLA; URL exacta no proporcionada en la información disponible)
