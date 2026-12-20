# taichizzz/cup-stacking-act-m2-150-ft-h90

## Resumen

`taichizzz/cup-stacking-act-m2-150-ft-h90` es un checkpoint de política robótica basado en ACT (Action Chunking Transformer) entrenado con la librería LeRobot 0.4.4, desarrollado por el usuario taichizzz como parte de un proyecto de curso de "Physical AI" centrado en la tarea de apilar vasos (cup stacking). No es un modelo de lenguaje: es un modelo de imitación que mapea observaciones (típicamente imágenes de cámara y estado del robot) a secuencias de acciones motoras.

El modelo parte del checkpoint base `taichizzz/cup-stacking-act-m2-150-100k` y se ha afinado durante 7.500 actualizaciones adicionales con una tasa de aprendizaje de 2e-6 (1e-6 para el backbone), configurado con `chunk_size=100` y `n_action_steps=90`, lo que indica que predice bloques de 100 pasos de acción y ejecuta 90 de ellos antes de replanificar. El repositorio ocupa 0,2 GB y declara 51.673.736 parámetros totales.

Su relevancia es acotada: se trata de un artefacto experimental de un proyecto formativo, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin documentación sobre idiomas o benchmarks. Resulta útil como referencia reproducible para quien trabaje con ACT y LeRobot en tareas de manipulación, pero no está pensado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (ACT), política de imitación para robótica |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación y horizonte de acción definidos por `chunk_size=100` y `n_action_steps=90`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es ACT (Action Chunking Transformer), una política de imitación que combina un backbone visual para procesar observaciones con un transformer que predice secuencias de acciones (chunks) en lugar de acciones individuales. Este diseño reduce el error de acumulación en tareas de manipulación de precisión y permite replanificar cada `n_action_steps` pasos. El checkpoint declara 51,67 millones de parámetros y se distribuye en formato safetensors a través de la librería LeRobot 0.4.4.

El entrenamiento se realizó en dos fases: primero un checkpoint base `cup-stacking-act-m2-150-100k` (presumiblemente tras 100.000 actualizaciones, según la nomenclatura) y después un ajuste fino de 7.500 actualizaciones con `lr=2e-6` y `lr_backbone=1e-6`, manteniendo `chunk_size=100` y `n_action_steps=90`. El dataset de entrenamiento es `taichizzz/cup-stacking-m2-150`. No se documentan el número de episodios, la composición del dataset, ni si hubo técnicas de regularización o aumento de datos. La model card no menciona RLHF, DPO ni innovaciones técnicas adicionales más allá de la propia configuración de ACT.

## Capacidades

- Generación de secuencias de acción para control robótico en la tarea específica de apilar vasos.
- Política de imitación entrenada sobre demostraciones, no un modelo generativo de texto.
- Predicción de chunks de acción de longitud 100 con ejecución de 90 pasos antes de replanificar.
- Integración nativa con el ecosistema LeRobot 0.4.4 para carga y despliegue.
- Soporte de tool calling: no disponible (no aplica).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica).
- Capacidades multilingües: no disponible (no aplica).
- Capacidades especiales: no disponibles más allá de la tarea de cup stacking.

## Casos de uso

- Investigación en imitación robótica con ACT: el checkpoint sirve como punto de partida reproducible para experimentar con ajuste fino en tareas de manipulación, gracias a su configuración explícita de `chunk_size` y `n_action_steps`.
- Reproducción de experimentos de curso: al estar vinculado a un proyecto formativo con código fuente público, permite reproducir el pipeline completo de entrenamiento y evaluación en LeRobot.
- Benchmark de referencia para políticas de manipulación: puede usarse como línea base al comparar nuevas políticas en la misma tarea de apilar vasos con el mismo dataset `cup-stacking-m2-150`.
- Evaluación de ajuste fino: la diferencia entre el checkpoint base (100k) y este ajuste (+7.500 actualizaciones) permite estudiar el efecto del fine-tuning con tasas de aprendizaje bajas en políticas ACT.
- Despliegue en simulación o robot de laboratorio: con 51,7 millones de parámetros y 0,2 GB de pesos, cabe en GPUs de consumo para inferencia en tiempo real en entornos controlados.
- Docencia y formación en robótica basada en aprendizaje: útil como ejemplo práctico de cómo se estructura un checkpoint LeRobot con metadatos de entrenamiento explícitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros en safetensors (0,2 GB en disco), la inferencia en fp32 requeriría aproximadamente 0,2-0,3 GB de VRAM, más el overhead del backbone visual y los buffers de observación.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente, incluidas RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna; no se documenta confirmación oficial.
- Opciones de despliegue: LeRobot 0.4.4 (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, otros checkpoints ACT publicados en LeRobot (por ejemplo, políticas ACT de la organización Hugging Face y lerobot) comparten arquitectura y orden de magnitud de parámetros, pero no se han encontrado datos concretos en la información disponible para establecer una comparativa numérica.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| taichizzz/cup-stacking-act-m2-150-ft-h90 | 51.673.736 | no aplica | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas ACT en LeRobot | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una política de imitación entrenada sobre un dataset específico, heredará los sesgos y la distribución de las demostraciones de `cup-stacking-m2-150`.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de generalización pobre fuera de la distribución de entrenamiento (posiciones de vasos, iluminación, fondo de cámara).
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje.
- Restricciones de licencia para uso comercial: la licencia no está declarada, por lo que no se puede asumir permiso de uso comercial; conviene contactar con el autor antes de cualquier uso más allá de la investigación.
- Caveats para producción: checkpoint experimental de un proyecto de curso, con cero descargas y cero likes, sin documentación de evaluación ni métricas de éxito en la tarea; no se recomienda su uso en producción sin validación propia.
- El repositorio no incluye información sobre el robot objetivo, el espacio de acciones, la frecuencia de control ni los sensores requeridos, lo que dificulta su reutilización directa fuera del entorno original.

## Enlaces

- Hugging Face: https://huggingface.co/taichizzz/cup-stacking-act-m2-150-ft-h90
- Checkpoint base: `taichizzz/cup-stacking-act-m2-150-100k` (referenciado en la model card, sin URL directa en la información disponible)
- Dataset de entrenamiento: `taichizzz/cup-stacking-m2-150` (referenciado en la model card, sin URL directa en la información disponible)
- Código fuente: https://github.com/taichizzz/physical-ai26-course-project
