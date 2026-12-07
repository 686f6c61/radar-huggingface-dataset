# OpenRAL/rskill-gr00t_n17-franka_panda-libero_spatial-bf16

## Resumen

rskill-gr00t_n17-franka_panda-libero_spatial-bf16 es un modelo de visión-lenguaje-acción (VLA) de aproximadamente 3.144 millones de parámetros, desarrollado por OpenRAL como empaquetado del checkpoint `nvidia/GR00T-N1.7-LIBERO` de NVIDIA. Se trata de un ajuste fino del modelo fundacional GR00T N1.7 (3B) sobre el benchmark LIBERO, especializado en el brazo robótico Franka Panda simulado en MuJoCo mediante robosuite. El modelo resuelve el problema de generar secuencias de acciones de manipulación robótica a partir de observaciones visuales y propioceptivas.

La arquitectura combina un backbone VLM Cosmos-Reason2-2B con codificador visual SigLip2 y una cabeza de acción de difusión específica por embodiment. El modelo recibe dos vistas RGB de 224×224 píxeles y un vector de propiocepción de 8 dimensiones (pose del efector final más pinza), y emite chunks de 16 acciones de 7 dimensiones cada una (delta end-effector de 6 grados de libertad más apertura de pinza).

El paquete añade un manifiesto `rskill.yaml` con comprobación de capacidades, exposición de licencia, presupuestos de latencia e integración con el registro local de OpenRAL. Es relevante para desarrolladores que trabajan en robótica de manipulación porque permite ejecutar un modelo fundacional de NVIDIA dentro del framework OpenRAL con cuantización NF4 que cabe en una GPU de 8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA); backbone VLM Cosmos-Reason2-2B con SigLip2 + cabeza de acción de difusión |
| Parametros totales | ~3.144.016.000 (3,1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 (int4) en runtime por defecto (requiere OpenRAL Pro); fp32 vía `OPENRAL_QUANTIZATION_DTYPE=fp32`; pesos almacenados en bf16 |
| Idiomas soportados | en |
| Licencia | nvidia-open-model-license (uso comercial permitido) |
| Formato de pesos | safetensors (repo de 6,9 GB) |

## Arquitectura y entrenamiento

GR00T N1.7 es un modelo fundacional cross-embodiment con propiocepción de dimensión variable y cabezas de acción específicas por embodiment. El backbone es Cosmos-Reason2-2B, un VLM con codificador visual SigLip2, sobre el que se monta una cabeza de acción de difusión que genera chunks de 16 pasos. Este checkpoint especializa el modelo base N1.7 en el embodiment Franka Panda de LIBERO, con un espacio de acción de 7 dimensiones (delta efector final 6-DoF más pinza) sobre dos vistas RGB.

El preentrenamiento del modelo base utilizó 20.000 horas de vídeo humano EgoScale junto con demostraciones robóticas diversas. El ajuste fino se realizó sobre la suite de tareas LIBERO con Franka Panda en MuJoCo vía robosuite. Las imágenes y el estado se normalizan dentro de los metadatos `experiment_cfg` del propio checkpoint de GR00T, no mediante un pipeline de procesadores de lerobot. No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre si se aplicaron RLHF o DPO en este ajuste fino.

## Capacidades

- Generación de acciones de manipulación robótica a partir de dos vistas RGB y propiocepción de 8 dimensiones.
- Emisión de chunks de 16 acciones de 7 dimensiones (delta end-effector 6-DoF más pinza).
- Percepción visual mediante codificador SigLip2 integrado en el backbone Cosmos-Reason2-2B.
- Ejecución en proceso vía `GrootPolicy` nativo de lerobot (Python 3.12), sin sidecar fuera de proceso.
- Cuantización NF4 del backbone en carga (la cabeza de acción de difusión permanece en bf16).
- Soporte de embodiment tag configurable (`libero_sim` por defecto, sobrescribible con `OPENRAL_GR00T_EMBODIMENT_TAG`).
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Manipulación robótica simulada en LIBERO: el modelo ejecuta tareas de la suite LIBERO-Spatial con una tasa de éxito reportada de 0,9 en 1 episodio por tarea (semilla 0, máximo 280 pasos), lo que lo hace adecuado para validar pipelines de control antes de transferir a hardware real.
- Investigación en modelos fundacionales VLA: sirve como punto de partida para experimentos de ajuste fino sobre nuevos embodiments, ya que GR00T soporta propiocepción de dimensión variable y cabezas de acción por embodiment.
- Evaluación comparativa de políticas de manipulación: al estar empaquetado con manifiesto y presupuesto de latencia (1500 ms), permite comparar de forma reproducible contra otros rSkills de OpenRAL en el mismo entorno de simulación.
- Prototipado de agentes robóticos en OpenRAL: la integración con el registro local y la comprobación de capacidades facilita montar un agente que seleccione esta política para tareas de alcance y agarre con Franka Panda.
- Despliegue en hardware de consumo para robótica de investigación: con cuantización NF4 el backbone ocupa aproximadamente 5,2 GiB en pico, por lo que cabe en una GPU de 8 GB, lo que permite iterar en estaciones de trabajo sin GPU de datacenter.
- Generación de datos sintéticos de manipulación: el modelo puede ejecutar rollouts en MuJoCo para producir trayectorias etiquetadas que alimenten el entrenamiento de políticas más pequeñas o de modelos de recompensa.
- Validación de contratos de observación: útil para verificar que un pipeline de percepción entrega correctamente las dos vistas RGB de 224×224 y el vector de propiocepción de 8 dimensiones que el checkpoint espera.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| LIBERO-Spatial | avg_success_rate | 0,9 | 1 episodio por tarea, 10 tareas, semilla 0, máximo 280 pasos, reproducido localmente, medido a NF4 por defecto |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los números registrados corresponden a la ejecución con cuantización NF4 por defecto; una ejecución en fp32 no está cubierta por esas mediciones.

## Requisitos de hardware

- VRAM estimada: ~5,2 GiB en pico con backbone cuantizado en NF4 (cabe en GPU de 8 GB). En fp32 se requiere una GPU de 16 GB o más según la model card.
- GPU recomendadas: cualquier GPU con 8 GB o más para el modo NF4 (por ejemplo RTX 3070/4060 Ti); 16 GB o más para ejecución en fp32 (RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en modelos con al menos 8 GB para NF4 y 16 GB para fp32.
- Opciones de despliegue: ejecución en proceso vía `GrootPolicy` nativo de lerobot dentro de OpenRAL (Python 3.12); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia: 1500 ms registrados en el manifiesto (`latency_ms: 1500.0`). Throughput no disponible.
- Nota: la cuantización NF4 requiere OpenRAL Pro; en OpenRAL open source debe ejecutarse con `OPENRAL_QUANTIZATION_DTYPE=fp32` y GPU de 16 GB o más.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rskill-gr00t_n17-franka_panda-libero_spatial-bf16 | ~3,1B | no disponible | LIBERO-Spatial avg_success_rate 0,9 (NF4, 1 episodio/tarea) | nvidia-open-model-license (comercial permitido) | Hugging Face (OpenRAL) |
| nvidia/GR00T-N1.7-LIBERO | ~3,1B | no disponible | no disponible en la informacion | nvidia-open-model-license | Hugging Face (NVIDIA) |
| nvidia/GR00T-N1.7-3B | ~3B | no disponible | no disponible en la informacion | nvidia-open-model-license | Hugging Face (NVIDIA) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento. Este checkpoint es un repackage del subfolder `libero_spatial/` del repositorio upstream, sin cambios en los pesos.

## Limitaciones y advertencias

- El modelo solo está validado para el embodiment Franka Panda en simulación LIBERO (MuJoCo/robosuite); no se documenta transferencia a hardware real.
- Solo soporta inglés según los metadatos de idioma.
- El resultado de 0,9 en LIBERO-Spatial se midió con 1 episodio por tarea (10 tareas), una muestra muy reducida que no permite estimar varianza ni intervalos de confianza.
- La cuantización NF4 por defecto requiere OpenRAL Pro; en OpenRAL open source debe ejecutarse en fp32 con GPU de 16 GB o más, y los benchmarks registrados no cubren esa configuración.
- El sufijo `-bf16` del nombre indica la precisión de almacenamiento, no la de ejecución; el adaptador acepta solo `nf4`, `fp32` o `none`, sin ruta bf16.
- El modelo tiene `inference: false` en los metadatos de la model card, lo que puede afectar a la carga automática en algunos pipelines de Hugging Face.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible; al ser un modelo de acción, los fallos se manifiestan como trayectorias inválidas o agarres fallidos.
- La licencia NVIDIA Open Model License permite uso comercial, pero conviene revisar sus términos completos para obligaciones de atribución y restricciones de redistribución.
- El tag de embodiment en el manifiesto (`libero_sim`) difiere del tag canónico de OpenRAL (`franka_panda`); es necesario configurar `OPENRAL_GR00T_EMBODIMENT_TAG` si se integra con el gate de capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenRAL/rskill-gr00t_n17-franka_panda-libero_spatial-bf16
- Modelo base upstream: https://huggingface.co/nvidia/GR00T-N1.7-LIBERO
- Modelo base del que deriva el upstream: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Paper GR00T N1: https://arxiv.org/abs/2503.14734
- Framework OpenRAL: https://github.com/OpenRAL/openral
- Benchmark LIBERO: https://libero-project.github.io/
- Vídeo de episodio exitoso: https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/benchmarks/libero-spatial_gr00t-n17_success/full.mp4
- Galería de rSkills: https://openral.com/rskills
