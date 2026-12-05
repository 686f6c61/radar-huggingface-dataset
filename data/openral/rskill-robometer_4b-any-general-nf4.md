# OpenRAL/rskill-robometer_4b-any-general-nf4

## Resumen

rskill-robometer_4b-any-general-nf4 es un modelo de recompensa (reward model) para robótica empaquetado como rSkill de OpenRAL, una variante cuantizada en NF4 (4 bits) del checkpoint base Robometer-4B de robometer. El modelo original es un finetune de Qwen3-VL-4B-Instruct que, dada una instrucción de tarea y una secuencia de fotogramas RGB de una ejecución robótica, emite una estimación de progreso normalizado por fotograma (rango 0-1) y una probabilidad de éxito por fotograma. Resuelve un problema concreto en pipelines de robot learning: un modelo VLA (vision-language-action) emite acciones pero no sabe si está teniendo éxito, por lo que este reward model actúa como monitor de percepción paralelo.

El modelo se entrena sobre RBM-1M, un dataset de más de un millón de trayectorias de diversos cuerpos robóticos (embodiments), incluyendo fallos, con un doble objetivo: una pérdida de progreso a nivel de fotograma anclada en datos expertos y una pérdida de preferencia por comparación de trayectorias para el ordenamiento global. Es agnóstico al embodiment y opera como consumidor de percepción en la capa S2 (razonamiento lento, ~0,2-1 Hz), nunca como política rápida ni como controlador de actuadores.

La relevancia actual radica en que permite cerrar el bucle de evaluación en despliegues reales: el Reasoner consulta al modelo bajo demanda para decidir si continuar, escalar a un VLM de escena, avanzar al siguiente subobjetivo o entrar en la escalera de replanificación. La variante publicada aquí es la cuantización NF4 del checkpoint, con licencia Apache-2.0 y un tamaño de repositorio de 3,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL-4B-Instruct (model_type: qwen3_vl) con tres cabezas de predicción (progress_head, success_head, preference_head) sobre un readout de atención con pooling de fotogramas (frame_pool_attn); arquitectura en disco declarada como "RFM" |
| Parametros totales | 2.628.534.813 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 (4 bits, bitsandbytes); el modelo base se distribuye en bf16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint NF4 pre-cuantizado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct y añade tres cabezas de predicción sobre un mecanismo de lectura con atención y pooling de fotogramas (frame_pool_attn). La arquitectura declarada en el config.json de Hugging Face es "RFM", y OpenRAL la carga mediante la implementación `lerobot.rewards.robometer.RobometerRewardModel` del paquete lerobot 0.6.0, usando transformers estándar, sin el paquete git `robometer` original ni el pin `transformers==4.57.1`.

El entrenamiento se realiza sobre RBM-1M, con más de un millón de trayectorias de diversos embodiments e incluyendo fallos, mediante un doble objetivo: una pérdida de progreso a nivel de fotograma anclada en datos expertos y una pérdida de preferencia basada en comparación de trayectorias para el ordenamiento global. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición pormenorizada del dataset ni si se empleó RLHF o DPO. La variante publicada aquí es la cuantización NF4 del checkpoint base, que según la model card alcanza un pico de 3,79 GB de memoria en una RTX 4070 Laptop de 8 GB.

## Capacidades

- Estimación de progreso normalizado por fotograma (valores continuos en el rango 0-1) a partir de una instrucción de tarea y una secuencia de fotogramas RGB de una ejecución robótica.
- Detección de éxito por fotograma: probabilidad de éxito asociada a cada fotograma del rollout.
- Ordenamiento global de trayectorias mediante la cabeza de preferencia (preference_head), entrenada con pérdida de comparación.
- Monitorización en ventana temporal deslizante: el nodo de recompensa mantiene un buffer de fotogramas indexado en el tiempo y responde consultas sobre ventanas (por ejemplo, "¿cómo va el éxito en los últimos X segundos?").
- Agnóstico al embodiment: funciona con distintos cuerpos robóticos y entornos, tanto en simulación como en hardware real.
- Operación como herramienta de solo lectura del Reasoner (`QueryTaskProgressTool`), sin capacidad de generar acciones ni de controlar actuadores.
- Soporte de tool calling a nivel de integración del runtime (herramienta de consulta de progreso), aunque no se documenta function calling genérico del modelo.
- Capacidades multilingües: únicamente inglés (en).
- Modo de razonamiento lento (S2, ~0,2-1 Hz), no adecuado como política rápida.

## Casos de uso

- Monitorización de éxito en despliegues VLA: el modelo corre en paralelo a una política VLA, consume los mismos fotogramas de cámara y emite progreso y probabilidad de éxito por fotograma, permitiendo detectar rollouts estancados o fallidos antes de que agoten el tiempo de espera.
- Disparo de replanificación: cuando el progreso se estanca o la probabilidad de éxito cae, el Reasoner usa la señal para entrar en la escalera de replanificación en lugar de ejecutar hasta el timeout.
- Evaluación automática de políticas en simulación: en `deploy-sim`, el nodo de recompensa consume la cámara publicada por el HAL de simulación y puntúa episodios completos, sirviendo como métrica de éxito automatizada sin anotación humana.
- Segmentación de subobjetivos: la curva de progreso por fotograma permite identificar cuándo se completa un subobjetivo y avanzar al siguiente en tareas de manipulación de múltiples pasos.
- Filtrado y curación de datasets de robot learning: la cabeza de preferencia y las puntuaciones de progreso permiten ordenar trayectorias y descartar episodios fallidos en la construcción de datasets de entrenamiento.
- Escalado a un VLM de escena: cuando la señal de recompensa es ambigua, el Reasoner puede invocar `query_scene` sobre un VLM de escena para obtener contexto adicional, usando la recompensa como disparador.
- Despliegue en hardware de consumo para prototipado: con un pico de 3,79 GB en NF4, cabe en GPUs de consumo como la RTX 4070 Laptop de 8 GB, lo que facilita pruebas locales de pipelines de recompensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una demostración cualitativa sobre un clip de despliegue de LIBERO `libero_spatial` (tarea "pick up the black bowl and place it on the plate"), donde el progreso sube de 0,44 en el primer 20 % de fotogramas a 0,72 en el último 20 %, con un pico de memoria de 3,79 GB en una RTX 4070 Laptop de 8 GB.

## Requisitos de hardware

- VRAM estimada: 3,79 GB de pico en la variante NF4 según la model card; el metadato del rSkill declara `min_vram_gb: 9.0` para el paquete completo.
- GPU recomendadas: RTX 4070 Laptop (8 GB) verificada en la demostración; GPUs de consumo con 8 GB o más son suficientes para la variante NF4. Para bf16 se requiere más memoria (no especificada).
- Cabe en GPU de consumo: sí, la variante NF4 cabe en GPUs de 8 GB como la RTX 4070 Laptop.
- Opciones de despliegue: runtime PyTorch con bitsandbytes para NF4, cargado mediante `lerobot.rewards.robometer.RobometerRewardModel` y transformers estándar; el nodo `openral_perception_ros.reward_monitor_node` lo arranca en proceso. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: el metadato declara `latency_ms: 3000.0` (3 s por consulta); la frecuencia de operación es S2 (~0,2-1 Hz).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rskill-robometer_4b-any-general-nf4 | 2.628.534.813 | no disponible | Reward model robótico (progreso + éxito) | apache-2.0 | Hugging Face (OpenRAL) |
| robometer/Robometer-4B (base) | no disponible | no disponible | Reward model robótico | no disponible | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct (backbone) | no disponible | no disponible | VLM general | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo es únicamente de percepción y evaluación: nunca controla articulaciones de `ros2_control` ni condiciona motores; es advisory-only. No debe usarse como política de control.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- La variante int4 (NF4) requiere OpenRAL Pro según la model card; la versión de código abierto de OpenRAL solo carga pesos fp32, fp16 y bf16, por lo que la cuantización NF4 queda restringida al paquete Pro.
- Riesgo de alucinación en las estimaciones de progreso y éxito: al ser un modelo generativo adaptado con cabezas de regresión, puede producir señales erróneas en escenarios fuera de distribución o con embodiments no representados en RBM-1M.
- En `deploy-sim` solo los robots que renderizan cámara exponen fotogramas; la ausencia de fotogramas se manifiesta como error del runtime.
- No se documentan sesgos específicos ni la composición detallada del dataset de entrenamiento, lo que dificulta evaluar su cobertura y posibles sesgos de embodiment o de tarea.
- La licencia Apache-2.0 permite uso comercial, pero las restricciones de la variante NF4 (OpenRAL Pro) condicionan su despliegue en producción con cuantización.
- No se han publicado benchmarks cuantitativos; la única evidencia de rendimiento es una demostración cualitativa sobre un clip de LIBERO.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-robometer_4b-any-general-nf4
- Modelo base: https://huggingface.co/robometer/Robometer-4B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Paper de referencia citado en la model card: arXiv 2603.02115
- Media de demostración: media/progress.png, media/frame_start.png, media/frame_mid.png, media/frame_end.png, media/progress.mp4 (en el repositorio de Hugging Face)
