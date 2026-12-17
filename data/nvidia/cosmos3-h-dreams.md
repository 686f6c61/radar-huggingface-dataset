# nvidia/Cosmos3-H-Dreams

## Resumen

Cosmos3-H-Dreams es un modelo del mundo (world model) quirúrgico desarrollado por NVIDIA, condicionado por acciones y orientado a la generación de vídeo en tiempo real para el sistema robótico CMR Surgical Versius. Se obtiene por ajuste fino de Cosmos3-H-Embodied-Nano (a su vez derivado de Cosmos3-Nano) sobre datos clínicos de colecistectomía del sistema Versius, y posteriormente se destila en un estudiante causal de pocos pasos para generación de vídeo en streaming de forma interactiva.

El modelo recibe un único fotograma de cámara endoscópica, un historial corto de comandos recientes del robot y una secuencia futura de comandos cinemáticos y de control para ambos brazos, y genera de forma autorregresiva el vídeo endoscópico resultante. Su propósito es la evaluación de políticas de robótica quirúrgica en simulación, la exploración interactiva (teleoperada) del modelo del mundo y la generación de datos sintéticos para colecistectomía robótica antes de pasar a un sistema físico.

Arquitectura Mixture-of-Transformers (MoT) de aproximadamente 15,17B de parámetros, con torre de razonamiento Qwen3-VL-8B-Instruct y experto de generación de difusión latente con atención multimodal compartida, operando sobre latentes del VAE de Wan2.2 (compresión temporal 4x y espacial 16x16) y con capas de proyección de acciones para el condicionamiento cinemático. El repositorio ocupa 77,7 GB y acumula 12.199 descargas y 12 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT): torre de razonamiento Qwen3-VL-8B-Instruct + experto de difusión latente con atención multimodal compartida; estudiante block-causal de 4 pasos con KV cache |
| Parametros totales | ~15,17B (1,5 x 10^10) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (condicionado por historial de hasta 16 transiciones de acción y ventana de 72 fotogramas en el profesor) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (licencia "other", uso comercial y no comercial permitido) |
| Formato de pesos | no disponible (tamano del repo: 77,7 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Cosmos3-Nano: un Mixture-of-Transformers que combina una torre de razonamiento Qwen3-VL-8B-Instruct con un experto de generación de difusión latente, unidos mediante atención multimodal compartida. La generación de vídeo opera sobre latentes del VAE de Wan2.2, con compresión temporal de 4x y espacial de 16x16, e incorpora capas de embedding y proyección de acciones para el condicionamiento cinemático. El estudiante final es block-causal, autorregresivo, de 4 pasos de muestreo y con KV cache, obtenido por destilación de un profesor bidireccional.

El entrenamiento se realizó en tres fases. Primero, inicialización desde Cosmos3-H-Embodied-Nano, un checkpoint de Cosmos3-Nano post-entrenado sobre el dataset Open-H-Embodiment para múltiples morfologías de robots quirúrgicos, con hasta 16 transiciones de acción pasadas como historial limpio. Segundo, ajuste fino del profesor sobre datos de colecistectomía con CMR Versius: la interfaz de acción para el embodiment Versius (dominio 25 de 32) se extendió de 20 a 28 dimensiones por paso temporal añadiendo energía electroquirúrgica y controles de thumbstick para ambos brazos; se preservaron los pesos preentrenados de pose/mordaza y se inicializaron a cero las nuevas entradas de control; el profesor bidireccional se ajustó primero con horizonte de 24 fotogramas (2.000 iteraciones) y después con horizonte de 72 fotogramas (4.400 iteraciones). Tercero, destilación en tiempo real: el profesor bidireccional de 72 fotogramas (35 pasos de muestreo) se destiló en un estudiante block-causal mediante causal teacher forcing (1.000 iteraciones), seguido de Self-Forcing con destilación por emparejamiento de distribuciones (300 iteraciones) frente al profesor bidireccional fijo.

## Capacidades

- Generación de vídeo endoscópico autorregresiva condicionada por acciones robóticas, a partir de un único fotograma de cámara y comandos cinemáticos y de control de ambos brazos.
- Generación de vídeo en tiempo real e interactiva (streaming), gracias a la destilación en estudiante causal de 4 pasos con KV cache.
- Condicionamiento cinemático extendido para el sistema CMR Surgical Versius: 28 dimensiones por paso temporal, incluyendo pose, mordaza, energía electroquirúrgica y thumbstick de ambos brazos.
- Historial de acciones: hasta 16 transiciones de acción pasadas como historial limpio.
- Evaluación de políticas de robótica quirúrgica en simulación (policy evaluation) y evaluación de modelos VLA.
- Exploración interactiva del modelo del mundo mediante teleoperación.
- Generación de datos sintéticos para colecistectomía robótica.
- Capacidad de razonamiento multimodal heredada de la torre Qwen3-VL-8B-Instruct (según la arquitectura descrita).
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de políticas de robótica quirúrgica en simulación: el modelo genera el vídeo endoscópico resultante de una secuencia de comandos de ambos brazos, lo que permite evaluar políticas candidatas antes de desplegarlas en el sistema Versius físico sin riesgo para el paciente.
- Exploración interactiva del modelo del mundo por teleoperación: al ser un estudiante causal de 4 pasos con KV cache y generación en streaming, un operador puede mover los controles y observar la respuesta visual del modelo en tiempo real para estudiar el comportamiento del entorno quirúrgico.
- Generación de datos sintéticos para colecistectomía robótica: el modelo puede producir trayectorias visuales plausibles condicionadas por comandos, útiles para aumentar datasets de entrenamiento de políticas y modelos VLA en dominios con datos clínicos escasos.
- Evaluación de modelos VLA (vision-language-action): los tags del modelo incluyen vla-evaluation, de modo que puede usarse como entorno de simulación para medir el rendimiento de modelos VLA en tareas quirúrgicas antes de la transición a hardware.
- Investigación académica en robótica quirúrgica asistida por IA: instituciones académicas y desarrolladores de IA sanitaria pueden estudiar modelos del mundo quirúrgicos en tiempo real sobre datos de Versius, con la licencia NVIDIA Open Model License que permite uso comercial y no comercial.
- Desarrollo de sistemas de asistencia quirúrgica para el sistema Versius: empresas de robótica quirúrgica pueden integrar el modelo como componente de simulación para validar estrategias de control de ambos brazos, incluyendo energía electroquirúrgica y thumbsticks, antes de ensayos con el sistema físico.
- Formación y planificación quirúrgica simulada: la generación de vídeo condicionada por acciones permite construir escenarios de entrenamiento reproducibles de colecistectomía con variaciones controladas de los comandos del robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 77,7 GB, lo que da una cota inferior del espacio de almacenamiento necesario para los pesos.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (la librería asociada es nv-medtech; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible; el modelo se describe como de generación en tiempo real mediante destilación a 4 pasos de muestreo con KV cache, pero no se publican cifras de latencia ni de fotogramas por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-H-Dreams | ~15,17B | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (nvidia/Cosmos3-H-Dreams) |
| Cosmos-H-Dreams (predecesor, basado en Cosmos-Predict2.5) | no disponible | no disponible | no disponible | no disponible | referencia en arXiv:2608.24199 |
| Cosmos3-H-Embodied-Nano (modelo base directo) | no disponible | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (nvidia/Cosmos3-H-Embodied-Nano) |
| Cosmos3-Nano (modelo base del anterior) | no disponible | no disponible | no disponible | no disponible | Hugging Face (nvidia/Cosmos3-Nano) |

## Limitaciones y advertencias

- El modelo está especializado en el sistema CMR Surgical Versius y en datos de colecistectomía; su generalización a otros procedimientos, otros robots o dominios quirúrgicos distintos no está documentada.
- Al ser un modelo del mundo generativo, el vídeo producido es sintético y puede contener artefactos o comportamientos visualmente plausibles pero físicamente incorrectos; no debe usarse como sustituto de la validación clínica real.
- La evaluación de políticas en simulación con este modelo no garantiza el rendimiento en el sistema físico; la model card indica explícitamente que su uso es previo a la transición a un sistema físico.
- La licencia NVIDIA Open Model License impone términos de uso adicionales; aunque permite uso comercial y no comercial, es necesario revisar el acuerdo completo antes de desplegarlo en producción.
- El uso del modelo base Cosmos3-H-Embodied-Nano está sujeto a la misma licencia NVIDIA Open Model License.
- No se dispone de información sobre sesgos, idiomas soportados, cuantizaciones ni requisitos de hardware, lo que limita la planificación de despliegues en producción.
- El modelo requiere datos de entrada específicos (fotograma endoscópico, historial de comandos y comandos futuros de ambos brazos en el formato de 28 dimensiones del embodiment Versius); entradas fuera de ese formato no están soportadas según la documentación disponible.
- La fecha de creación del repositorio (19 de octubre de 2026) y la de actualización (17 de diciembre de 2026) indican que se trata de un modelo reciente, con un ecosistema de despliegue todavía poco documentado.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Cosmos3-H-Dreams
- GitHub: https://github.com/isaac-for-healthcare/Cosmos3-H-Dreams
- Modelo base directo: https://huggingface.co/nvidia/Cosmos3-H-Embodied-Nano
- Modelo base de Cosmos3-H-Embodied-Nano: https://huggingface.co/nvidia/Cosmos3-Nano
- Dataset: https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-Open-H-Embodiment
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Predecesor Cosmos-H-Dreams: https://arxiv.org/abs/2608.24199
- Self-Forcing (destilación de difusión de vídeo causal): https://arxiv.org/abs/2506.08009
- Distribution Matching Distillation: https://arxiv.org/abs/2405.14867
