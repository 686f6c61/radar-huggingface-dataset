# sii-research/tau-0-vla

## Resumen

τ₀-VLA es un checkpoint de política visión-lenguaje-acción (VLA) de bajo nivel desarrollado por SII Research, presentado como la base de un sistema jerárquico de robótica denominado τ₀-VLA: a Hierarchical Robot Foundation Model with World-Model-Guided Test-Time Computation. El modelo parte del backbone multimodal Qwen3.5-2B y añade un experto de acción basado en Mixture-of-Transformers entrenado con flow matching condicional, lo que le permite generar chunks de 30 acciones continuas de 40 dimensiones a partir de observaciones RGB multivista, instrucciones en lenguaje natural y metadatos del robot.

El checkpoint no es un modelo listo para producción: está pensado como inicialización para post-entrenamiento específico de tarea y de embodiment. Fue entrenado sobre 40.115 horas de datos reales de robots heterogéneos con co-entrenamiento multimodal, lo que lo convierte en una base relevante para investigación en manipulación robótica cross-embodiment. El sistema completo descrito en el paper incluye además modelos de propuesta y reflexión de alto nivel, un world model y un value model para búsqueda en tiempo de inferencia, componentes que no forman parte de este repositorio.

Con 3.015 millones de parámetros totales, pesos en BF16 y licencia Apache 2.0, el checkpoint ocupa 6,1 GB y se distribuye en safetensors. Su relevancia actual reside en la combinación de un backbone VLM moderno con un experto de acción por flow matching y un contrato unificado de 40 dimensiones que abstrae distintos robots, facilitando el transfer entre plataformas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM Qwen3.5-2B como backbone + experto de acción Mixture-of-Transformers con flow matching condicional |
| Parámetros totales | 3.015.404.136 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina un backbone visión-lenguaje Qwen3.5-2B con un experto de acción implementado como Mixture-of-Transformers. La salida no es texto sino un chunk de acción normalizado de forma `30 × 40`: treinta pasos temporales de un vector continuo de 40 dimensiones que codifica efectores finales, orientaciones en rotación 6D, pinzas, cintura, velocidad de chasis y articulaciones de ambos brazos. El entrenamiento utiliza flow matching condicional con 10 pasos de integración en inferencia, una elección habitual en políticas de difusión y flow para acción continua que permite generar secuencias completas de movimiento con latencia acotada.

El entrenamiento se realizó sobre 40.115 horas de datos reales de robots heterogéneos con co-entrenamiento multimodal, lo que proporciona diversidad de embodiments y tareas. La entrada incluye observaciones RGB multivista, instrucción o subtarea en lenguaje, metadatos del robot, estado y máscaras independientes de estado y acción. Los slots inactivos se rellenan con cero y máscara 0, de modo que el mismo layout de 40 dimensiones sirve para robots con distintos grados de libertad. Las articulaciones y efectores se predicen de forma relativa al estado actual, mientras que pinzas, cintura y velocidad de chasis son absolutos. El checkpoint público incluye una ruta de robot estable, `g1_agibot_unified` (clave `g1_agibot_36`), con dos brazos de 7 DoF y pinzas.

## Capacidades

- Generación de acciones robóticas continuas en chunks de 30 pasos × 40 dimensiones a partir de observaciones visuales multivista.
- Comprensión de instrucciones en lenguaje natural y subtareas para condicionar la política de bajo nivel.
- Percepción visual multimodal gracias al backbone Qwen3.5-2B.
- Control cross-embodiment mediante un layout unificado de estado/acción con máscaras por slot.
- Manejo de robots bimanuales: dos efectores finales, dos pinzas, cintura, chasis y hasta 16 articulaciones de brazo.
- Integración con un contrato de entrada/salida documentado (estado, acción, máscaras y normalización) y adaptadores para restaurar el orden nativo del robot.
- Capacidad de inicialización para post-entrenamiento específico de tarea y embodiment.
- No incluye tool calling, agentes conversacionales ni modo de razonamiento textual: es una política de acción, no un asistente.

## Casos de uso

- Post-entrenamiento para manipulación bimanual en plataformas AgiBot: el checkpoint sirve como inicialización y se ajusta con el ejemplo "Strike the gong" en formato LeRobot v3.0 para obtener una política de tarea concreta.
- Investigación en políticas VLA: permite reproducir y extender experimentos de flow matching para acción continua sin entrenar el backbone desde cero, partiendo de 40.115 horas de datos reales.
- Transfer cross-embodiment: el layout unificado de 40 dimensiones y las máscaras independientes permiten adaptar la política a robots con menos grados de libertad simplemente desactivando slots.
- Evaluación en simulación: el checkpoint LIBERO de 60.000 pasos asociado permite validar pipelines de evaluación antes de desplegar en hardware.
- Desarrollo de sistemas jerárquicos: este checkpoint actúa como política de bajo nivel dentro de la arquitectura τ₀-VLA, que añade propuesta, reflexión, world model y value model para búsqueda en tiempo de inferencia.
- Prototipado de control de brazo robótico en laboratorio: con una GPU consumer es posible ejecutar inferencia a 10 pasos de flow matching y validar trayectorias antes de escalar a entrenamiento completo.
- Generación de datos sintéticos de trayectorias para aumento de dataset, usando el modelo como política base y filtrando con el value model del sistema completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al paper (arXiv:2608.16885) para los resultados de evaluación en bucle cerrado y de cómputo en tiempo de inferencia, que corresponden a políticas ajustadas por tarea y, cuando aplica, al sistema jerárquico completo, no a este checkpoint base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en BF16 para los 3.015 millones de parámetros, más memoria para activaciones de visión multivista; el repositorio ocupa 6,1 GB.
- GPU recomendadas: A100 o H100 para post-entrenamiento; RTX 4090 o RTX 3090 para inferencia y fine-tuning ligero.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más en BF16; con 8 GB sería necesario recurrir a precisión reducida, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: el repositorio oficial incluye un servidor público de serving (`deploy/README.md`) que requiere el manifiesto de política, la especificación de ejecución, el Data Spec y los artefactos de normalización generados en el fine-tuning. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que la salida es acción continua y no texto.
- Entorno de referencia: Python 3.11, CUDA 12.8 y PyTorch 2.7.1.
- Latencia y throughput: no disponible; la inferencia usa 10 pasos de flow matching, pero no se publican cifras de latencia por chunk.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| τ₀-VLA (este) | 3.015 M | no disponible | Chunk 30×40 continuo | Apache 2.0 | Hugging Face, código en GitHub |
| τ₀-VLA LIBERO | no disponible | no disponible | Chunk 30×40 continuo | no disponible | Hugging Face (checkpoint 60.000 pasos) |
| Qwen3.5-2B (base) | ~2.000 M | no disponible | Texto | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de alternativas VLA comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Es un checkpoint preentrenado, no una política desplegable: requiere fine-tuning por tarea y embodiment antes de su uso en un robot real.
- El sistema completo del paper incluye modelos de alto nivel, world model y value model que no están en este repositorio; los resultados del paper no son reproducibles solo con este checkpoint.
- El serving exige artefactos adicionales (manifiesto, run spec, Data Spec, normalización) generados durante el fine-tuning; sin ellos el servidor no funciona.
- Cambiar el mapeo de slots, las máscaras, el orden de cámaras o la normalización altera la semántica de las acciones y puede invalidar la política.
- Solo se declara soporte de inglés; no hay evidencia de instrucciones en castellano ni en otros idiomas.
- Solo se publica una ruta de robot estable (`g1_agibot_unified`); otras plataformas requieren adaptadores propios partiendo de las plantillas.
- Riesgo de alucinación visual y de acciones incorrectas ante escenas fuera de la distribución de los 40.115 horas de entrenamiento; no se documentan análisis de sesgos.
- No se documentan cuantizaciones oficiales ni cifras de latencia, lo que dificulta planificar despliegues en tiempo real.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación de seguridad en hardware real obliga a validar en entornos controlados.

## Enlaces

- Hugging Face: https://huggingface.co/sii-research/tau-0-vla
- Checkpoint LIBERO: https://huggingface.co/sii-research/tau-0-vla-libero
- Paper: https://arxiv.org/abs/2608.16885
- Web del proyecto: https://tau0-vla.github.io/
- Código: https://github.com/sii-research/tau-0-vla
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Formato de dataset: https://github.com/sii-research/tau-0-vla/blob/main/src/tau0_vla/data/DATASET_FORMAT.md
- Pipeline de datos: https://github.com/sii-research/tau-0-vla/blob/main/src/tau0_vla/data/README.md
- Adaptadores y mapeo 40D: https://github.com/sii-research/tau-0-vla/blob/main/src/tau0_vla/adapters/README.md
- Serving y restauración de acciones: https://github.com/sii-research/tau-0-vla/blob/main/deploy/README.md
- Plantilla de configuración: https://github.com/sii-research/tau-0-vla/tree/main/configs/_template
- Plantilla de adaptadores: https://github.com/sii-research/tau-0-vla/tree/main/src/tau0_vla/adapters/_template
