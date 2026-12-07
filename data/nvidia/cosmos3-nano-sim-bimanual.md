# nvidia/Cosmos3-Nano-Sim-Bimanual

## Resumen

Cosmos3-Nano-Sim-Bimanual es un modelo generativo de vídeo desarrollado por NVIDIA, concebido como un simulador de mundo interactivo para robótica de manipulación bimanual. Se trata de una variante post-entrenada y destilada de forma causal a partir del modelo base Cosmos3-Nano, y su función es predecir cómo evoluciona un entorno visual en respuesta a las acciones de un robot de dos brazos, generando vídeo de forma condicionada a la historia previa y a las entradas de control.

El modelo resuelve un problema concreto de la IA física: la necesidad de entornos simulados realistas para evaluar políticas robóticas, entrenar con refuerzo y generar demostraciones sintéticas sin teleoperación. A diferencia de un generador de vídeo convencional, acepta secuencias de acciones de robot y trayectorias de cámara intercaladas, manteniendo la continuidad de la escena entre cambios de punto de vista y de estado de los brazos o pinzas.

La arquitectura es un transformer con esquema Mixture-of-Transformers (MoT) y aproximadamente 16 000 millones de parámetros entrenables (15 173 136 576 parámetros reales en safetensors). Genera vídeo a 480p y 30 fps en fragmentos pequeños de fotogramas latentes, lo que permite un funcionamiento tanto en bucle abierto como en bucle cerrado. Se distribuye bajo licencia OpenMDW1.1 y está lista para uso comercial y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Transformers (MoT) |
| Parametros totales | 15 173 136 576 (aprox. 16B entrenables segun model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (generacion por fragmentos de fotogramas latentes con historial cacheado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de texto opcional como descripcion de escena) |
| Licencia | OpenMDW1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors (libreria cosmos; repo de 31,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Cosmos3-Nano y se obtiene mediante post-entrenamiento sobre una mezcla de vídeos de manipulación robótica emparejados con acciones de robot y vídeos de navegación de cámara emparejados con trayectorias de cámara. Posteriormente se aplica una destilación causal que permite la generación incremental por fragmentos de fotogramas latentes, condicionada al historial cacheado y a las entradas de control entrantes. Esta formulación autorregresiva por bloques es la que habilita el uso en bucle cerrado con una política externa que inyecta acciones en cualquier punto del rollout.

La arquitectura Mixture-of-Transformers combina procesamiento de tokens visuales con tokens de acción y de cámara dentro de una misma secuencia, de modo que el modelo mantiene la coherencia de escena cuando se intercalan manipulación y navegación de cámara. La model card no detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset, y no se menciona el uso de RLHF o DPO. El modelo se ha desarrollado con el Cosmos Framework y admite post-entrenamiento adicional con datos del usuario para adaptarlo a otras morfologías de robot y configuraciones de brazos.

## Capacidades

- Simulación de mundo interactiva: genera vídeo que muestra cómo evoluciona una escena ante acciones de un robot bimanual, partiendo de una imagen inicial.
- Control por acciones de robot: acepta secuencias JSON con forma (T, D) de estados o valores de control, alineadas con el vídeo generado.
- Control por trayectorias de cámara: acepta secuencias de poses de cámara (por ejemplo, representación de movimiento de cámara de 9 dimensiones).
- Intercalado de navegación de cámara y manipulación dentro de una misma secuencia de acciones, con continuidad de escena entre cambios de punto de vista.
- Funcionamiento en bucle abierto y en bucle cerrado, con entradas de control inyectables en cualquier momento del rollout.
- Integración con modelos de política externos, como modelos visión-lenguaje-acción (VLA) o world-action models, y con joystick operado por una persona.
- Generación de vídeo a 480p y 30 fps en formato MP4 o fotogramas en streaming.
- Entrada de texto opcional como descripción de escena.
- Soporte de morfología declarado para el embodiment AgiBot; adaptable a otras morfologías mediante post-entrenamiento.

## Casos de uso

- Evaluación y verificación de políticas robóticas: una política VLA se conecta al simulador en bucle cerrado e inyecta acciones en cada paso; el modelo genera el vídeo resultante, lo que permite medir el éxito de la política sin emplear hardware físico ni teleoperación.
- Entrenamiento por refuerzo: el simulador actúa como entorno generativo que devuelve observaciones visuales ante las acciones del agente, habilitando episodios de RL sobre manipulación bimanual con cambios de cámara intercalados.
- Generación de demostraciones sintéticas: con las acciones proporcionadas por un modelo de política, se producen trayectorias de vídeo etiquetadas con acciones que sirven como datos de entrenamiento sin necesidad de teleoperar un robot real.
- Pruebas de robustez ante cambios de punto de vista: al aceptar trayectorias de cámara dentro de la misma secuencia de acciones, permite evaluar cómo se comporta una política cuando la cámara se mueve mientras el robot manipula.
- Adaptación a nuevas morfologías: mediante el post-entrenamiento con datos propios del usuario, el modelo puede ajustarse a configuraciones de brazos y pinzas distintas de las soportadas de serie, lo que facilita prototipado de nuevos robots.
- Validación previa al despliegue en fábrica: simulación de secuencias de manipulación bimanual para detectar fallos de política antes de ejecutar en una celda de producción real, reduciendo riesgo y coste de hardware.
- Investigación en world models: base para estudiar la consistencia física y temporal de simuladores generativos en tareas de manipulación con dos brazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 15 173 136 576 parámetros en safetensors y un repo de 31,8 GB, la inferencia en precisión nativa requiere varios aceleradores; no se detallan cuantizaciones soportadas.
- GPU recomendadas: el autor indica que los modelos están optimizados para ejecutarse en sistemas acelerados por GPU NVIDIA con CUDA; no se especifican modelos concretos (A100, H100, RTX 4090 u otros).
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se usa a través del Cosmos Framework y de la librería `cosmos`; la model card enlaza una skill de inferencia específica en el repositorio de GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card aclara que los 30 fps de salida describen el tiempo de reproducción y que el rendimiento de inferencia se reporta por separado, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Sim-Bimanual | 15 173 136 576 (aprox. 16B) | no disponible | Video 480p a 30 fps condicionado a acciones y camara | OpenMDW1.1 | Hugging Face, GitHub |
| Cosmos3-Nano (modelo base) | no disponible | no disponible | Video | no disponible en la informacion | Hugging Face |
| Otras variantes Cosmos3 (coleccion Cosmos3 Examples) | no disponible | no disponible | Video | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El embodiment soportado de serie es AgiBot; para otras morfologías o configuraciones de brazos se requiere post-entrenamiento con datos propios.
- La dimensionalidad de las acciones depende del embodiment (D específico), de modo que las secuencias de control no son portables entre robots sin adaptación.
- La resolución de salida está fijada en 480p y 30 fps; no se documentan modos de mayor resolución.
- No se detallan sesgos conocidos, tasas de alucinación visual ni límites de contexto en la información disponible; al ser un modelo generativo de vídeo, existe riesgo de deriva visual y de inconsistencias físicas en rollouts largos, aunque la model card no cuantifica este extremo.
- La licencia OpenMDW1.1 permite uso comercial y no comercial según la propia model card, pero conviene revisar los términos completos del enlace de licencia antes de un despliegue en producción.
- El modelo está diseñado y optimizado para hardware NVIDIA con CUDA; el rendimiento en otras plataformas no está documentado.
- No se especifican cuantizaciones soportadas, lo que limita la planificación de despliegues con restricciones de memoria.
- La fecha de creación del repositorio (2026-08-20) y la de publicación indicada en la model card (10/20/2026) no coinciden; conviene verificar la versión exacta del checkpoint antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Cosmos3-Nano-Sim-Bimanual
- Colección Cosmos3: https://huggingface.co/collections/nvidia/cosmos3
- Colección Cosmos3 Examples: https://huggingface.co/collections/nvidia/cosmos3-examples
- Modelo base Cosmos3-Nano: https://huggingface.co/nvidia/Cosmos3-Nano
- Código en GitHub: https://github.com/nvidia/cosmos
- Cosmos Framework: https://github.com/NVIDIA/cosmos-framework
- Skill de inferencia: https://github.com/NVIDIA/cosmos-framework/blob/main/.agents/skills/cosmos3-inference-simulation-bimanual/SKILL.md
- Skill de post-entrenamiento: https://github.com/NVIDIA/cosmos-framework/blob/main/.agents/skills/cosmos3-post-train-simulation-bimanual/SKILL.md
- Informe técnico: https://research.nvidia.com/labs/cosmos-lab/cosmos-simulation/technical-report.pdf
- Sitio web del proyecto: https://research.nvidia.com/labs/cosmos-lab/cosmos-simulation/
- Licencia OpenMDW1.1: https://openmdw.ai/license/1-1/
- Paper referenciado (arXiv:2512.01989): https://arxiv.org/abs/2512.01989
- Paper referenciado (arXiv:2605.15178): https://arxiv.org/abs/2605.15178
- Paper referenciado (arXiv:1801.03924): https://arxiv.org/abs/1801.03924
