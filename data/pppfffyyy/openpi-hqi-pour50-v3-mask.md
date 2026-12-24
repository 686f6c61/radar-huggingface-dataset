# PPPFFFYYY/openpi-hqi-pour50-v3-mask

## Resumen
OpenPI Mask V3 (`pi05_hqi_pour50_v3_mask`) es un checkpoint de robótica de tipo VLA (Vision-Language-Action) desarrollado por el usuario PPPFFFYYY, basado en la arquitectura π0.5 de OpenPI. Se ha entrenado específicamente para la tarea de verter zumo de naranja de una jarra a un vaso con un robot bimanual, utilizando 50 trayectorias de datos en espacio articular. El modelo incorpora un mecanismo de enmascaramiento visual (Mask V3) que permite guiar la atención del modelo sobre los objetos relevantes mediante máscaras generadas con DINO+SAM.

El modelo es relevante porque introduce mejoras de robustez y generalización respecto a versiones anteriores (V2), mediante la inyección de máscaras en tres puntos de la red (entrada SigLIP, salida FiLM y adaRMS del experto de acciones), lo que permite al modelo depender menos de atajos visuales basados en RGB. El repositorio incluye tanto los pesos del checkpoint (entrenado 20k pasos) como el código completo de inferencia y el pipeline de despliegue.

No se dispone de datos sobre el número de parámetros totales, la longitud de contexto ni los idiomas soportados en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | π0.5 con inyección de máscaras (Alpha-SigLIP, FiLM y adaRMS), VLA |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene los archivos de parámetros en `params/` y `norm_stats.json`) |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura π0.5 de OpenPI, que combina un codificador de visión SigLIP (parte de PaliGemma) con un experto de acciones de 18 capas que utiliza adaRMS. Sobre esta base se añade un mecanismo de máscaras visuales (Mask V3) que se inyecta en tres puntos: (1) una convolución `14×14` stride-14 que introduce la máscara directamente en la entrada de SigLIP, (2) un módulo FiLM con pooling de área en la salida de SigLIP para modular las características visuales y (3) una conexión directa de codificaciones posicionales sinusoidales (centroide, área y validez de cada máscara) a las condiciones adaRMS del experto de acciones. Todas las inyecciones usan `float32` y son de inicialización cero, con lo que en caso de máscara vacía la salida es estrictamente cero y el modelo se comporta como un π0.5 estándar.

El entrenamiento se realizó con 2 GPU A100-80GB y un tamaño de lote de 48 durante 20.000 pasos (12 h 46 min). Se utilizaron 50 trayectorias de datos bimanuales en espacio articular para la tarea de verter zumo. Durante el entrenamiento se aplican aumentos de datos no redundantes: un 20 % de muestras con máscara ciega (RGB neutro), un 25 % con ruido degenerado, y un 55 % de muestras RGB normales con técnicas como Copy-Paste de distractores, aleatorización HSV por ranura, dropout de máscaras y vibración de muñeca. La pérdida de entrenamiento bajó de 0,2845 a 0,0192, y las pruebas contrafactuales en línea muestran que el modelo aprendió a depender de la máscara (ratio de intercambio 0,25×–0,34× frente a 0,04×–0,09× en V2).

## Capacidades
- Generación de acciones robóticas de 14 dimensiones (ángulos articulares absolutos) para un robot bimanual a 10 Hz.
- Percepción visual multimodal a partir de tres cámaras: una superior (960×540) y dos de muñeca (848×480).
- Control de un brazo izquierdo y otro derecho, incluyendo pinzas de 0 a 1.
- Aprendizaje de la tarea específica de verter zumo de naranja de una jarra a un vaso.
- Guiado mediante máscaras de segmentación generadas con DINO+SAM para ignorar distractores y centrarse en los objetos relevantes.
- Inferencia en tiempo real con capacidad de ejecución en robots reales (interfaz `RealRobot`) o en modo simulado/replay (`ReplayRobot`).
- No se mencionan capacidades de tool calling, agentes multi-paso ni otros idiomas.

## Casos de uso
- **Automatización de tareas de manipulación en laboratorio**: el modelo ejecuta la tarea de verter líquidos de un recipiente a otro con un robot bimanual, usando las máscaras para focalizarse en la jarra y el vaso independientemente de otros objetos en la escena. Es adecuado porque se ha entrenado específicamente con 50 trayectorias y utiliza las máscaras para generalizar a variaciones de color y textura.
- **Investigación en VLA con enmascaramiento**: el modelo sirve como base para estudiar cómo la inyección de máscaras en tres niveles (entrada, FiLM, adaRMS) mejora la robustez frente a atajos RGB. Se puede usar como configuración de referencia en experimentos de ablación.
- **Prototipado rápido de políticas robóticas**: el repositorio incluye un script de rollout (`rollout_hqi_pour.py`) que permite probar el modelo en un robot real con los 5 métodos de la interfaz `RealRobot`. Es útil para validar rápidamente una política entrenada antes de integrarla en un sistema mayor.
- **Despliegue en entornos de producción controlados**: en un entorno con un robot bimanual que realice tareas repetitivas de vertido, el modelo puede utilizarse como controlador directo mediante el script de inferencia. La integración de máscaras reduce la sensibilidad a cambios de iluminación o presencia de objetos no relevantes.
- **Evaluación de técnicas de reducción de atajos visuales**: los aumentos de datos (muestras ciegas, ruido, Copy-Paste) y la métrica de ratio de intercambio pueden servir como referencia para otros desarrolladores que quieran medir la dependencia de un modelo respecto a la máscara frente al RGB.
- **Entrenamiento con datos limitados**: con solo 50 trayectorias, el modelo demuestra que es posible entrenar una política π0.5 útil con una cantidad reducida de datos gracias a las técnicas de aumento y la inicialización desde π0.5 base. Otros investigadores pueden replicar este esquema con otras tareas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandarizados en la información disponible. El autor reporta métricas de entrenamiento y pruebas contrafactuales internas: pérdida de entrenamiento de 0,2845 a 0,0192; pérdida en datos limpios de 0,0148–0,0165; y ratios de intercambio de máscara de 0,25×–0,34× (swap), 0,24×–0,26× (shift) y 0,13×–0,27× (zero). No se comparan con otros modelos en la información proporcionada.

## Requisitos de hardware
- **VRAM estimada para inferencia**: no disponible en la información proporcionada. El repositorio ocupa 6,3 GB, de los cuales los parámetros del checkpoint representan unos 6,0 GB. Se desconoce la memoria necesaria durante la inferencia.
- **GPU recomendadas**: el entrenamiento se realizó con 2× A100-80GB. No hay datos sobre requisitos mínimos para inferencia.
- **Consumo en GPU de consumo**: no disponible. No se puede confirmar si cabe en una RTX 4090 o similar.
- **Opciones de despliegue**: el repositorio incluye scripts para servir la política (`serve_policy.py`) y ejecutar el rollout (`rollout_hqi_pour.py`). Se usa el entorno `uv` para gestionar las dependencias. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles. Se recomienda probar con `--dry-run` antes de ejecutar en un robot real.

## Comparativa con modelos similares
No se dispone de información sobre otros modelos comparables en la documentación proporcionada. El propio autor menciona versiones anteriores de este mismo modelo (V2, `pi05_hqi_pour50_mask`), pero no se incluyen datos cuantitativos de parámetros, contexto o rendimiento para dichas versiones. Por tanto, la comparativa con modelos externos no está disponible.

## Limitaciones y advertencias
- **Especialización estrecha**: el modelo está entrenado únicamente para la tarea de verter zumo de naranja con un robot bimanual y 50 trayectorias. No es probable que generalice a otras tareas sin reentrenamiento.
- **Complejidad de entrada**: requiere una configuración muy específica de tres cámaras con resoluciones exactas (960×540 y 848×480), un prompt textual debe ser literalmente `pour the orange juice from the pitcher into the glass cup`, y vectores de 14 dimensiones en espacio articular. Cualquier desviación puede degradar el rendimiento.
- **Dependencia de DINO+SAM**: la generación de máscaras en tiempo de inferencia requiere modelos externos (DINO+SAM, ~1,25 GB) que se descargan en la primera ejecución. Esto añade latencia y complejidad al despliegue.
- **Riesgo de alucinación**: no se dispone de información sobre este aspecto.
- **Sesgos**: no se dispone de información sobre sesgos conocidos.
- **Licencia**: no disponible. Se debe verificar antes de cualquier uso comercial.
- **Idiomas**: no disponible. La tarea es robótica y el prompt está en inglés.
- **Estado del repositorio**: el modelo tiene 0 descargas y 0 likes en Hugging Face, lo que sugiere que es un proyecto reciente o poco validado por la comunidad.
- **Caveat para producción**: el autor advierte que se trata de un modelo entrenado en un entorno específico y que la integración con el robot real requiere implementar cinco métodos de hardware (`read_images`, `read_joints`, `command_joints`, `hold` y `close`) y probar primero con `--dry-run`. No se garantiza la seguridad de la ejecución en entornos no controlados.

## Enlaces
- Repositorio de Hugging Face: https://huggingface.co/PPPFFFYYY/openpi-hqi-pour50-v3-mask
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
