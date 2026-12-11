# RobotisSW/Task905-943-GR00T-VisionKL-Tactile

## Resumen

Task905-943-GR00T-VisionKL-Tactile es un checkpoint de investigación derivado de nvidia/GR00T-N1.7-3B, el modelo fundacional de robótica de NVIDIA. Lo publica el usuario RobotisSW como archivo de un experimento de ajuste fino en dos etapas sobre tareas de manipulación con entrada táctil. No es un modelo generalista ni un producto listo para producción: es un artefacto de entrenamiento reproducible que conserva pesos, estados de optimizador, estadísticas de procesadores y manifiestos de checksum de cada punto de guardado.

El experimento, denominado SH5, combina dos tareas (905 y 943) con 174 episodios y 77 860 fotogramas, y aplica primero un ajuste por divergencia KL sobre la torre visual completa con el LLM y el módulo de acción congelados, y después entrena la cabeza de acción junto con el codificador táctil finger_mlp sobre el VLM ya congelado. El resultado son checkpoints en los pasos 500 y 1000 de la fase visual y en los pasos 20 000, 40 000, 60 000, 80 000 y 100 000 de la fase de acción.

Su relevancia es acotada pero clara para quien investiga robótica con modelos fundacionales: documenta una receta concreta de adaptación de un VLM de 3B a control motor con fusión de visión y tacto, con trazabilidad completa (W&B, checksums, estados reanudables). El repositorio pesa 126,8 GB, lo que refleja que contiene múltiples checkpoints completos, no un único conjunto de pesos optimizado para descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de nvidia/GR00T-N1.7-3B (VLM transformer con torre visual y cabeza de acción); incluye codificador táctil finger_mlp |
| Parametros totales | 3B (heredados del modelo base; no se especifica el recuento exacto tras el ajuste) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los checkpoints se distribuyen en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, junto con procesadores, estadísticas, configuración, estado de optimizador/scheduler/RNG/Trainer y manifiesto de checksum |

## Arquitectura y entrenamiento

El modelo parte de GR00T-N1.7-3B, un VLM de 3B parámetros orientado a robótica, y le añade una cabeza de acción y un codificador táctil (finger_mlp) que procesa señales de los dedos del efector. El entrenamiento se estructura en dos etapas secuenciales. En la primera, se ajusta la torre visual completa mediante una pérdida de divergencia KL, manteniendo congelados el LLM y el módulo de acción; se guardan checkpoints en los pasos 500 y 1000. En la segunda, se toma el checkpoint visual del paso 1000, se congela el VLM completo y se entrenan únicamente la cabeza de acción y el codificador táctil existente, con guardados en los pasos 20 000, 40 000, 60 000, 80 000 y 100 000.

Los datos de entrenamiento son las tareas 905 y 943 conjuntas, con 174 episodios y 77 860 fotogramas. El preprocesado usa máscaras de unión SAM para la mano activa y relleno (pad) sin letterbox. No se documenta el número total de tokens de entrenamiento, la composición del dataset más allá de esas cifras, ni si hubo RLHF o DPO; tampoco se describe ninguna innovación técnica adicional más allá del esquema de congelación por etapas y la fusión táctil.

## Capacidades

- Control robótico de manipulación a partir de observaciones visuales y entradas táctiles, sobre las tareas 905 y 943 del conjunto SH5.
- Fusión visión-lenguaje-acción heredada de GR00T-N1.7-3B, con adaptación específica al dominio de las dos tareas entrenadas.
- Procesamiento de señales táctiles mediante el codificador finger_mlp entrenado en la segunda etapa.
- Checkpoints reanudables: cada guardado incluye estado de optimizador, scheduler, RNG y Trainer, lo que permite continuar el entrenamiento exactamente donde se dejó.
- Exportación de VLM verificada tras la fase visual, con manifiesto de checksum para integridad de los pesos.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso genérico, multilingüismo ni modos de pensamiento; el alcance es el control motor en las tareas indicadas.

## Casos de uso

- Reproducción de experimentos de ajuste fino en robótica: los checkpoints completos y los estados de entrenamiento permiten retomar el pipeline SH5 en el paso exacto y verificar resultados frente a los registros de W&B.
- Investigación en fusión táctil-visual: el par de etapas aísla el efecto del ajuste KL de la torre visual del entrenamiento de la cabeza de acción, lo que facilita estudios ablativos sobre el codificador finger_mlp.
- Desarrollo de políticas de manipulación para tareas concretas: los checkpoints de la fase de acción (pasos 20 000 a 100 000) sirven como punto de partida para evaluar el comportamiento del modelo en las tareas 905 y 943.
- Comparación de estrategias de congelación: la receta (VLM congelado, cabeza de acción entrenable) es un caso de referencia para quienes diseñan esquemas de adaptación de modelos fundacionales a dominios robóticos.
- Auditoría de integridad de pesos: los manifiestos de checksum y la verificación previa a la limpieza local permiten validar descargas y detectar corrupción en pipelines de investigación.
- Base para experimentos de transferencia: al derivar de nvidia/GR00T-N1.7-3B, el checkpoint puede emplearse para estudiar cuánto del conocimiento del modelo base se conserva tras el ajuste en dos tareas específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama selección de modelo con conjunto retenido ni validación de despliegue en robot, y que el paso 1000 es el punto de finalización configurado para la fase visual, no un mejor checkpoint medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el modelo base es de 3B parámetros, lo que en fp16 sitúa los pesos en torno a 6 GB, pero el repositorio de 126,8 GB contiene múltiples checkpoints completos con estados de optimizador, no un único conjunto listo para servir.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del modelo base, una GPU con al menos 16 GB de VRAM sería suficiente para los pesos en fp16, pero no se confirma en la model card.
- ¿Cabe en GPU de consumo? No confirmado. El tamaño de parámetros del modelo base lo haría viable en tarjetas de 16-24 GB, pero la ausencia de datos de inferencia y de validación impide afirmarlo.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la librería declarada es transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Task905-943-GR00T-VisionKL-Tactile | 3B (base) | no disponible | VLM robótico con fusión táctil, ajuste en dos etapas | no disponible | Hugging Face (repo de 126,8 GB) |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | Modelo fundacional de robótica de NVIDIA | no disponible en esta ficha | Hugging Face |
| Alternativas de robótica de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- El autor declara explícitamente que no se ha realizado selección de modelo con conjunto retenido ni validación de despliegue en robot; el rendimiento real en un robot no está verificado.
- El paso 1000 es el punto de finalización configurado de la fase visual, no un mejor checkpoint medido empíricamente.
- El alcance se limita a las tareas 905 y 943 del conjunto SH5; no hay evidencia de generalización a otras tareas o entornos.
- La licencia no está disponible, lo que impide determinar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier uso productivo.
- El repositorio contiene checkpoints de entrenamiento con estados de optimizador y RNG, no un artefacto optimizado para inferencia; su tamaño (126,8 GB) y estructura lo hacen inadecuado para despliegue directo.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas, pero al tratarse de un modelo de control motor, los fallos se manifestarían como acciones incorrectas, no como texto generado.
- Las demostraciones de origen y los vídeos no se han subido al repositorio, lo que dificulta la inspección cualitativa del comportamiento.
- La fecha de creación indicada (2026-11-15) y el lanzamiento del entrenamiento (2026-11-15, 18:29 KST) deben tratarse con cautela como metadatos del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RobotisSW/Task905-943-GR00T-VisionKL-Tactile
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Métricas de entrenamiento, fase visual: https://wandb.ai/donggunkim-kyung-hee-university/sw-tuning-sh5-905-943/runs/adf39ca4
- Métricas de entrenamiento, fase de acción: https://wandb.ai/donggunkim-kyung-hee-university/sw-tuning-sh5-905-943/runs/a510d8da
- Configuración de entrenamiento: setup/archive_policy.json (dentro del repositorio)
