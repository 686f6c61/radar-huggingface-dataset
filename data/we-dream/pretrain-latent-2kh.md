# we-dream/pretrain-latent-2kh

## Resumen

pretrain-latent-2kh es un modelo de visión-lenguaje-acción (VLA, Vision-Language-Action) desarrollado por el colectivo we-dream, orientado a robótica y a la investigación en modelos mundo-acción (world-action models). El modelo se distribuye como un checkpoint de preentrenamiento con 22.924.107.603 parámetros (aproximadamente 22,9 mil millones), almacenados en formato safetensors y con un repositorio de 45,8 GB. Su pipeline declarado en Hugging Face es "robotics", lo que lo sitúa en la categoría de modelos que mapean observaciones visuales y lenguaje natural a acciones motrices.

La propuesta técnica del modelo gira en torno al concepto de "latent action": en lugar de predecir directamente comandos de bajo nivel, el modelo aprende representaciones latentes de la acción que pueden posteriormente decodificarse o adaptarse a distintos efectores robóticos. Esto lo convierte en una pieza de preentrenamiento sobre la que construir políticas específicas de tarea, algo relevante para la comunidad de robótica que busca reutilizar grandes modelos preentrenados en lugar de entrenar desde cero para cada plataforma.

El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia es MIT, lo que permite uso comercial, aunque la naturaleza de preentrenamiento del checkpoint implica que su utilidad directa es limitada sin un ajuste posterior. La información pública disponible es escasa: no se detallan arquitectura interna, composición del dataset ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VLA / world-action model; detalles internos no publicados) |
| Parametros totales | 22.924.107.603 (~22,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones de la comunidad no documentadas) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna en la información disponible. Por la categoría del modelo (VLA, world-action model) y por el nombre del checkpoint ("pretrain-latent"), cabe inferir que se trata de un modelo de preentrenamiento que combina un codificador visual, un componente de lenguaje y un módulo de acción latente, pero la organización exacta de estos componentes, el número de capas, la dimensionalidad de las representaciones latentes y el mecanismo de atención no están documentados públicamente.

Tampoco se dispone de datos sobre el volumen de entrenamiento (número de tokens, número de trayectorias robóticas, horas de vídeo), la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO o ajuste por imitación. El sufijo "2kh" podría sugerir un tamaño de dataset o de horizonte de entrenamiento, pero no hay confirmación oficial. Cualquier afirmación al respecto sería especulativa.

## Capacidades

- Percepción visual y comprensión de instrucciones en lenguaje natural (en inglés) para generar acciones robóticas.
- Modelado de acción en espacio latente, pensado como base para políticas downstream.
- Preentrenamiento reutilizable: sirve como punto de partida para ajuste fino en tareas de manipulación o navegación.
- Integración potencial en pipelines de robótica que requieran un modelo mundo-acción.
- Capacidades de tool calling, agentes multi-paso, matemáticas, código o modo thinking: no disponibles o no documentadas.
- Capacidades multilingües: limitadas al inglés según la metadata del repositorio.

## Casos de uso

- Ajuste fino para manipulación robótica: partir del checkpoint preentrenado y adaptarlo con demostraciones específicas de una plataforma (brazo, pinza, etc.) para reducir el coste de entrenamiento desde cero.
- Investigación en representaciones latentes de acción: usar el modelo como banco de pruebas para estudiar cómo se estructuran las acciones latentes y si son transferibles entre efectores.
- Navegación visual en entornos simulados: emplear el modelo como política base en simuladores tipo Isaac Sim o MuJoCo antes de transferir a hardware real.
- Modelos mundo para planificación: integrar el checkpoint en un bucle de planificación donde el modelo prediga consecuencias de acciones latentes y un planificador las seleccione.
- Generación de datos sintéticos de trayectorias: usar el modelo para proponer secuencias de acción plausibles que alimenten entrenamientos posteriores.
- Benchmarking de métodos VLA: servir como línea base de 22,9 mil millones de parámetros para comparar nuevas propuestas de arquitectura o de objetivo de entrenamiento.
- Educación e investigación académica: al ser MIT y de acceso gated, permite su uso en laboratorios universitarios con acuerdos de uso aceptados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (probablemente bf16/fp16): en torno a 46 GB solo para pesos, más memoria para activaciones y estado de inferencia; se recomienda un mínimo de 80 GB para trabajar con holgura.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (por ejemplo, 2×A6000 48 GB) para inferencia en precisión completa.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en precisión nativa; requeriría cuantización agresiva (4 bits) no documentada oficialmente, con degradación potencialmente significativa en tareas de control.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo VLA, el despliegue típico sería mediante scripts de PyTorch propios o frameworks de robótica (ROS 2, LeRobot), no confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| we-dream/pretrain-latent-2kh | ~22,9 mil M | no disponible | MIT | VLA / world-action model |
| OpenVLA | ~7 mil M | no disponible | MIT (según versión) | VLA para manipulación |
| RT-2 (Google DeepMind) | no disponible | no disponible | no disponible (propietario) | VLA a gran escala |
| π0 (Physical Intelligence) | no disponible | no disponible | no disponible | VLA con flow matching |

La comparación cuantitativa no es posible con los datos públicos: no hay benchmarks ni especificaciones de contexto para el modelo de we-dream. OpenVLA es la alternativa abierta más directamente comparable por licencia y propósito, aunque con un orden de magnitud menos de parámetros.

## Limitaciones y advertencias

- Información pública muy escasa: no hay model card detallada, paper ni resultados de evaluación; su adopción en producción exige validación empírica propia.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatización de descargas en CI/CD.
- Checkpoint de preentrenamiento: no es un modelo listo para uso directo; necesita ajuste fino para tareas concretas.
- Idioma limitado al inglés según la metadata.
- Riesgo de alucinación y de acciones inseguras en robótica real: cualquier despliegue físico debe acompañarse de capas de seguridad y límites de par/velocidad.
- Sesgos desconocidos: al no documentarse el dataset, no se pueden evaluar sesgos visuales, culturales o de distribución de tareas.
- Licencia MIT permite uso comercial, pero la responsabilidad sobre el comportamiento del modelo en entornos físicos recae enteramente en el integrador.
- Fecha de creación futura (2026) en la metadata: conviene verificar la vigencia y el mantenimiento del repositorio antes de depender de él.

## Enlaces

- Hugging Face: https://huggingface.co/we-dream/pretrain-latent-2kh
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
