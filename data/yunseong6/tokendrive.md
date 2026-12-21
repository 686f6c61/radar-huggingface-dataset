# Yunseong6/TokenDrive

## Resumen

TokenDrive V3 es una política de conducción autónoma basada en visión, descrita en el trabajo *Real-Time Closed-Loop Driving with Structured Decision Tokens*, desarrollada por el autor Yunseong6 (repositorio `jackkim777/TokenDrive`). El modelo recibe una imagen de cámara frontal, un comando de conducción de alto nivel y la velocidad del vehículo, y predice tokens estructurados de contexto de velocidad, contexto de ruta, acción lateral y acción longitudinal. A partir de esos tokens devuelve 10 waypoints de velocidad a corto horizonte y 64 waypoints de ruta a largo horizonte, ambos en 2D, que el agente de Bench2Drive utiliza para el control del vehículo.

La arquitectura combina un codificador de imagen InternViT-300M-448px (OpenGVLab), características de parches proyectadas, un Action Conditioning Module (ACM) con modulación FiLM y cabezas MLP para los waypoints. Es un modelo especializado en conducción cerrada (closed-loop) dentro del simulador CARLA 0.9.15, no un modelo de lenguaje generalista: no genera texto ni mantiene conversaciones.

Su relevancia actual radica en que demuestra que una política compacta basada en un ViT de 300M de parámetros puede alcanzar un Driving Score medio de 88,43 ± 0,30 y una tasa de éxito del 68,03 % en Bench2Drive, y además se ha exportado a ONNX (opset 15) para pruebas en vehículo real sobre NVIDIA DRIVE Pegasus. La licencia Apache-2.0 facilita su reutilización en investigación y desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción: InternViT-300M-448px + proyección de parches + Action Conditioning Module (ACM) con FiLM + cabezas MLP de waypoints |
| Parametros totales | No disponible de forma explícita; el codificador base InternViT-300M-448px tiene ~300M y el checkpoint contiene 400 tensores FP16 (tamaño del repo: 1,9 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada multimodal fija: imagen de cámara, comando y velocidad; salida de 10 + 64 waypoints) |
| Tipos de cuantizacion | Checkpoint FP16 para Bench2Drive y exportación ONNX FP32 (opset 15) para NVIDIA DRIVE Pegasus |
| Idiomas soportados | No disponible (modelo no lingüístico; comandos de conducción de alto nivel) |
| Licencia | Apache-2.0 (codificador InternViT bajo MIT de OpenGVLab) |
| Formato de pesos | PyTorch checkpoint (`mp_rank_00_model_states.pt`) y ONNX (opset 15) |

## Arquitectura y entrenamiento

TokenDrive V3 es una política de conducción cerrada basada en visión. El codificador de imagen es InternViT-300M-448px, cuyas características de parches se proyectan y se combinan con la información de comando de alto nivel y velocidad del ego mediante un Action Conditioning Module (ACM) que aplica modulación FiLM. Las salidas son tokens estructurados de decisión (contexto de velocidad, contexto de ruta, acción lateral y acción longitudinal) que alimentan cabezas MLP encargadas de predecir los 10 waypoints de velocidad a corto horizonte y los 64 waypoints de ruta a largo horizonte.

El entrenamiento se realizó con el dataset de conducción CARLA de estilo SimLingo y las etiquetas estructuradas propias de TokenDrive, habilitando Town13 y los mapas antiguos. La versión V3 añade penalizaciones de suavidad de segundo orden sobre las dos secuencias de waypoints, con ambos pesos de suavidad fijados a 0,1 y el codificador sin congelar (`encoder freezing = false`). El checkpoint publicado corresponde a la época 19 de la ejecución `td_v3_smooth_seed42` (semilla de entrenamiento 42). No se dispone de información sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Predicción de trayectoria en conducción cerrada: genera 10 waypoints de velocidad a corto horizonte y 64 waypoints de ruta a largo horizonte en 2D.
- Decisión estructurada mediante tokens: contexto de velocidad, contexto de ruta, acción lateral y acción longitudinal.
- Condicionamiento multimodal: integra imagen de cámara frontal, comando de conducción de alto nivel y velocidad del ego.
- Control de vehículo en simulación: integrado con el agente de Bench2Drive sobre CARLA 0.9.15.
- Exportación a ONNX (opset 15) para despliegue en hardware de automoción (NVIDIA DRIVE Pegasus), validada en tres ensayos con vehículo real.
- No soporta generación de texto, tool calling, agentes conversacionales, visión general ni capacidades multilingües; es una política de control especializada.

## Casos de uso

- Evaluación de conducción autónoma en simulación: ejecutar el agente de Bench2Drive sobre CARLA 0.9.15 para medir Driving Score y tasa de éxito en rutas estandarizadas, aprovechando los resultados de referencia publicados (88,43 de Driving Score medio).
- Investigación en planificación de trayectorias: usar los tokens estructurados de decisión (velocidad, ruta, acción lateral y longitudinal) como representación intermedia para estudiar cómo se descompone la política de conducción en decisiones interpretables.
- Desarrollo de políticas de conducción cerrada: servir como punto de partida (fine-tuning) para nuevos entornos o mapas CARLA, dado que el codificador InternViT y el ACM son componentes reutilizables bajo licencia permisiva.
- Validación en vehículo real con NVIDIA DRIVE Pegasus: desplegar la exportación ONNX FP32 (opset 15) para pruebas de integración en hardware embebido de automoción, tal como se hizo en los tres ensayos reales documentados.
- Benchmarking de métodos de conducción basada en visión: comparar variantes de arquitectura (por ejemplo, con o sin penalizaciones de suavidad de segundo orden) contra las métricas de referencia de Bench2Drive.
- Generación de datos sintéticos de trayectorias: emplear los waypoints predichos como etiquetas o referencias en pipelines de aumento de datos y análisis de comportamiento en simulador.
- Estudio de robustez ante condiciones de mapa: entrenado con Town13 y mapas antiguos, permite analizar generalización a entornos no vistos dentro del ecosistema CARLA.

## Benchmarks y rendimiento

Resultados de Bench2Drive publicados en la model card (mismo checkpoint, semilla de entrenamiento 42, 220 rutas por ejecución):

| Semilla de evaluación | Driving Score | Success Rate |
|---|---:|---:|
| 1 | 88,05 | 67,73 % |
| 2 | 88,44 | 67,73 % |
| 3 | 88,79 | 68,64 % |
| Media ± desviación estándar poblacional | 88,43 ± 0,30 | 68,03 ± 0,43 puntos porcentuales |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.), que no aplican a este tipo de modelo, ni comparativas numéricas con otros agentes de Bench2Drive.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 1,9 GB y el checkpoint contiene 400 tensores FP16; en FP16 el modelo completo (codificador de ~300M más cabezas) debería caber en GPUs de consumo con 8-12 GB de VRAM, aunque no se confirma en la documentación.
- GPU recomendadas: no disponible. El despliegue documentado se centra en simulación con CARLA 0.9.15 (requiere GPU con soporte gráfico) y en NVIDIA DRIVE Pegasus para vehículo real mediante ONNX.
- Cabe en GPU de consumo: previsiblemente sí para la inferencia del modelo en FP16, pero la evaluación completa requiere además ejecutar CARLA, que es el componente con mayores requisitos gráficos. No se especifican modelos concretos.
- Opciones de despliegue: PyTorch (checkpoint `mp_rank_00_model_states.pt` cargado por el agente de evaluación de TokenDrive) y ONNX Runtime (exportación FP32 opset 15 para NVIDIA DRIVE Pegasus).
- Latencia y throughput estimados: no disponibles. El título del trabajo menciona conducción en tiempo real, pero no se publican cifras de latencia ni FPS en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos numéricos en la información proporcionada. Como referencia cualitativa de la categoría (políticas de conducción basada en visión evaluadas en Bench2Drive), el modelo se sitúa en la línea de trabajos como SimLingo, del que hereda el estilo de dataset de entrenamiento, pero no se han publicado en esta ficha métricas de esos sistemas para establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento (Bench2Drive) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TokenDrive V3 | ~300M (codificador InternViT) + cabezas | No aplica | Driving Score 88,43 ± 0,30; Success Rate 68,03 % | Apache-2.0 | Hugging Face + GitHub |
| SimLingo | No disponible | No disponible | No disponible | No disponible | No disponible |
| Otros agentes Bench2Drive | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo especializado: no es un modelo de lenguaje ni un asistente general; no genera texto, no soporta tool calling ni conversación. Su uso fuera del dominio de conducción autónoma en CARLA no está validado.
- Dependencia de datos y simulación: el entrenamiento usa el dataset SimLingo de CARLA con Town13 y mapas antiguos; el rendimiento fuera de esos entornos o en condiciones reales distintas a las probadas no está garantizado.
- Riesgo de alucinación en el sentido de predicciones de trayectoria incorrectas: como política de control, errores en los waypoints pueden traducirse en decisiones de conducción inseguras; no se documentan mecanismos de seguridad ni umbrales de confianza.
- Restricciones de licencia: el modelo es Apache-2.0 y el codificador InternViT es MIT, pero el dataset SimLingo, CARLA y Bench2Drive mantienen sus propios términos, que deben respetarse por separado.
- Requisitos de entorno: la evaluación exige CARLA 0.9.15, Bench2Drive, el paquete Python de entrenamiento SimLingo y el archivo `.hydra/config.yaml` colocado dos niveles por encima de `best.ckpt`; el cargador depende de que el modelo base de OpenGVLab esté disponible en Hugging Face o en caché local.
- Checkpoint de inferencia únicamente: no se incluyen shards del optimizador, estado del entrenador ni logs, por lo que no es directamente reanudable para entrenamiento sin reconstruir el pipeline.
- Sesgos conocidos: no disponibles; no se documentan análisis de sesgo ni de robustez ante condiciones meteorológicas o de iluminación adversas.
- Idiomas: no aplica, pero los comandos de conducción de alto nivel están definidos en el espacio de acciones del simulador, no como texto libre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yunseong6/TokenDrive
- Repositorio de código y configuración: https://github.com/jackkim777/TokenDrive
- Guía de evaluación: https://github.com/jackkim777/TokenDrive/blob/main/docs/USAGE.md#evaluation
- Modelo base (codificador): https://huggingface.co/OpenGVLab/InternViT-300M-448px
- Exportación ONNX FP32 para NVIDIA DRIVE Pegasus: https://huggingface.co/Yunseong6/TokenDrive/resolve/ef996753fd1437ce8e5d96d116e9d1f229d8564c/tokendrive_fp32_wp64_op15_v3_token_on.onnx
