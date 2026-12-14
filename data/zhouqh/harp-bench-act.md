# zhouqh/harp-bench-act

## Resumen

ACT (Action Chunking Transformer) es la política base incluida en HARP-Bench, un benchmark de manipulación robótica en entornos compartidos con humanos. El modelo lo publica el usuario zhouqh dentro del proyecto HARP (UMass Embodied AGI) y se distribuye como checkpoint de inferencia de LeRobot. No es un modelo de lenguaje: es una política de imitación visomotora que predice posiciones absolutas de las articulaciones de un brazo Franka (8 dimensiones de acción, incluyendo pinza) a partir de dos cámaras RGB y el estado articular.

El checkpoint es el resultado de un entrenamiento conjunto sobre las 37 tareas de HARP-Bench, con un presupuesto fijo de 6,4 millones de ejemplos y 100.000 pasos de optimizador. La arquitectura sigue el diseño ACT original: backbone visual ResNet-18 preentrenado en ImageNet-1K, codificador Transformer de 4 capas, decodificador de 1 capa y un VAE auxiliar con dimensión latente 32. El modelo predice chunks de 100 acciones, lo que reduce el error de acumulación típico de las políticas paso a paso.

Su relevancia es doble: por un lado sirve como línea base reproducible frente a políticas más modernas (Diffusion Policy, π0, SmolVLA) bajo el mismo protocolo de entrenamiento; por otro, es un ejemplo de ficha de checkpoint de robótica con trazabilidad criptográfica completa (hashes de dataset, manifiesto de checkpoints y procedencia del entrenamiento). El repositorio ocupa 0,2 GB y contiene únicamente pesos de inferencia, no el estado de reanudación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone ResNet-18 y VAE auxiliar |
| Parametros totales | 51.672.712 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 1 paso y chunk de 100 acciones |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones de lenguaje en inglés dentro del dataset; el modelo no procesa lenguaje como entrada) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot) |

## Arquitectura y entrenamiento

ACT combina un codificador visual ResNet-18 (pesos `IMAGENET1K_V1`) que procesa dos cámaras de 256×256 (cabeza y muñeca derecha), un codificador Transformer de 4 capas con 8 cabezas y dimensión 512, y un decodificador de 1 capa que genera un chunk de 100 acciones. El estado articular de 8 dimensiones se proyecta junto con los tokens visuales. Un VAE con 4 capas de codificador y latente de 32 dimensiones modela la multimodalidad de las demostraciones durante el entrenamiento; en inferencia se usa el prior. La normalización es MEAN_STD para acción, estado y visual, con dropout 0,1 y peso KL de 10,0.

El entrenamiento usó 2 nodos × 8 GPU NVIDIA B200, batch global 64, AdamW con lr 1e-5, weight decay 1e-4, grad clip 10,0 y sin scheduler. Se consumieron exactamente 6.400.000 ejemplos (≈1,46 pasadas sobre 4.373.192 frames) en 100.000 pasos, con seed 1000, AMP desactivado y sin aumentación de imagen. Los datos provienen de `zhouqh/harp_vla_data` (11.100 episodios, 300 por tarea, 37 tareas, 36 instrucciones de lenguaje, 20 Hz, renderizador NYX sobre Franka). La innovación destacable no está en la arquitectura sino en el protocolo: presupuesto idéntico de ejemplos y pasos para las cinco políticas comparadas, checkpoints auditados y hashes SHA-256 publicados para dataset, manifiesto de tareas y árbol de datos.

## Capacidades

- Predicción de trayectorias de manipulación en espacio articular absoluto (`qpos_target_abs`) para un brazo Franka de 7 grados de libertad más pinza.
- Generación de chunks de 100 acciones por inferencia, lo que permite control a 20 Hz con planificación de horizonte corto.
- Fusión de dos vistas RGB (cámara de cabeza y de muñeca) con estado propioceptivo de 8 dimensiones.
- Ejecución de 37 tareas de manipulación definidas en HARP-Bench, condicionadas implícitamente por la escena (no recibe instrucción de lenguaje como entrada).
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera de RGB y estado articular.

## Casos de uso

- Línea base en investigación de imitación robótica: sirve para medir cuánto mejora una política nueva (π0, SmolVLA, Diffusion Policy) bajo el mismo presupuesto de 6,4 millones de ejemplos y 100.000 pasos, eliminando la variable de entrenamiento.
- Reproducción de experimentos HARP-Bench: al publicarse los hashes del dataset y del manifiesto de tareas, un laboratorio puede verificar que su pipeline de evaluación coincide exactamente con el del paper.
- Manipulación de precisión en mesa compartida con humanos: el chunk de 100 acciones y la predicción absoluta de articulaciones facilitan el control suave en tareas de alcance y agarre donde la política debe reaccionar a la posición del operario.
- Prototipado de pipelines LeRobot: el checkpoint se carga con `make_policy_from_pretrained` y sirve como referencia para validar conversiones de dataset, normalización y backend de vídeo PyAV antes de entrenar políticas propias.
- Evaluación de robustez visual: al usar solo dos cámaras RGB y un backbone ResNet-18, es útil como control para estudiar cuánto aporta un backbone mayor o cámaras adicionales en las mismas tareas.
- Docencia y divulgación: el tamaño reducido (0,2 GB, 51,7 M de parámetros) y la configuración legible permiten explicar el funcionamiento interno de una política visomotora en cursos de robótica o aprendizaje por imitación.
- Auditoría de checkpoints: el manifiesto `checkpoint_manifest.json` y `SHA256SUMS` permiten verificar la integridad de los pesos en entornos de producción regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el protocolo de entrenamiento y la procedencia del checkpoint, pero no incluye tasas de éxito por tarea ni comparaciones numéricas con las otras políticas de HARP-Bench.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en FP32 para los 51,7 M de parámetros, más el coste de las dos imágenes de 256×256; en la práctica cabe en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquiera con soporte CUDA moderna (RTX 3060, RTX 4090, A100, H100, B200). Para entrenamiento el autor usó 2 nodos × 8 B200, pero la inferencia es trivial.
- Cabe en GPU consumer: sí, en RTX 3060/4060 o superiores; también en Jetson Orin para despliegue embebido.
- Opciones de despliegue: LeRobot (`make_policy_from_pretrained`), exportación a TorchScript u ONNX para inferencia de baja latencia, y ROS 2 mediante nodos propios que consuman el chunk de 100 acciones.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el control se ejecuta a 20 Hz según el dataset, pero no se publica latencia medida del checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT (este checkpoint) | 51,7 M | chunk de 100 acciones | 2 RGB + estado 8D | no disponible | Hugging Face (LeRobot) |
| Diffusion Policy (baseline HARP) | no disponible | no disponible | 2 RGB + estado 8D | no disponible | dentro del proyecto HARP |
| π0 (baseline HARP) | no disponible | no disponible | RGB + estado + lenguaje | no disponible | dentro del proyecto HARP |
| SmolVLA (baseline HARP) | no disponible | no disponible | RGB + estado + lenguaje | no disponible | dentro del proyecto HARP |

Los cuatro modelos se entrenaron con el mismo presupuesto (6,4 M de ejemplos, 100.000 pasos) sobre las 37 tareas de HARP-Bench, lo que los hace directamente comparables en igualdad de condiciones. No se dispone de los conteos de parámetros ni de las tasas de éxito de las otras tres políticas en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de inferencia, no un bundle de reanudación: no incluye estado de optimizador ni RNG, por lo que no se puede continuar el entrenamiento desde él.
- Solo funciona con el robot y el renderizador para los que fue entrenado (Franka, NYX, schema `vla_steps_v2_qpos_target`); no es transferible directamente a otro brazo o a otro simulador sin reentrenamiento.
- No recibe instrucciones de lenguaje como entrada: la tarea se infiere de la escena y del estado, lo que limita su uso en entornos con múltiples tareas ambiguas.
- Riesgo de sobreajuste al dataset sintético de NYX y a las 37 tareas concretas; el rendimiento fuera de esa distribución no está caracterizado.
- No hay información sobre sesgos demográficos ni de otro tipo; al no procesar lenguaje ni personas de forma explícita, el riesgo principal es de generalización física, no social.
- La licencia del checkpoint no está declarada, aunque el dataset fuente indica MIT en la revisión fijada; conviene verificar con los autores antes de uso comercial.
- El modelo predice posiciones absolutas de articulaciones, lo que exige un controlador de bajo nivel que respete límites de par y seguridad en entornos con humanos.
- No se publican tasas de éxito, matrices de confusión ni análisis de fallos, por lo que no se puede evaluar su fiabilidad en producción sin ejecutar la evaluación HARP-Bench completa.

## Enlaces

- Hugging Face: https://huggingface.co/zhouqh/harp-bench-act
- Dataset: https://huggingface.co/datasets/zhouqh/harp_vla_data
- Revisión fijada del dataset: https://huggingface.co/datasets/zhouqh/harp_vla_data/tree/46691c4098ae2ca46a131745d1fe386d63a3fc33
- Paper: https://arxiv.org/abs/2611.11123
- Código: https://github.com/UMass-Embodied-AGI/harp
- Web del benchmark: https://harp-bench.vercel.app/
