# nvidia/Cosmos3-H-Dreams

## Resumen

Cosmos3-H-Dreams es un modelo del mundo (world model) quirúrgico en tiempo real, condicionado por acciones, desarrollado por NVIDIA para el sistema robótico CMR Surgical Versius. Dado un único fotograma de cámara endoscópica, un historial breve de comandos recientes del robot y una secuencia futura de comandos cinemáticos y de control para ambos brazos, el modelo genera de forma autorregresiva el vídeo endoscópico resultante. Está afinado sobre datos clínicos de colecistectomía con el sistema Versius y destilado en un estudiante causal de pocos pasos para generación de vídeo interactiva en streaming.

El modelo deriva de Cosmos3-H-Embodied-Nano, que a su vez se basa en el world foundation model Cosmos3-Nano para IA física, y es el sucesor de Cosmos-H-Dreams (basado en Cosmos-Predict2.5). Su arquitectura es un Mixture-of-Transformers (MoT) de aproximadamente 15,17 mil millones de parámetros que combina una torre de razonamiento Qwen3-VL-8B-Instruct con un experto de generación por difusión latente y atención multimodal compartida, operando sobre latentes del VAE de Wan2.2.

Es relevante ahora porque habilita la evaluación de políticas de robótica quirúrgica en simulación, la exploración interactiva y teleoperada del modelo del mundo y la generación de datos sintéticos para colecistectomía robótica antes de pasar a un sistema físico, con checkpoints cuantizados publicados el 18 de diciembre de 2026 para aumentar los fotogramas por segundo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT): torre de razonamiento Qwen3-VL-8B-Instruct + experto de difusión latente con atención multimodal compartida; estudiante autorregresivo block-causal con caché KV |
| Parametros totales | ~15,17 mil millones (1,5 × 10^10) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de historia de hasta 16 transiciones de acción pasadas; horizonte de entrenamiento de 72 fotogramas en el profesor) |
| Tipos de cuantizacion | checkpoints cuantizados publicados el 18 de diciembre de 2026 (tipos concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (licencia "other") |
| Formato de pesos | no disponible (tamaño del repositorio: 77,7 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura unificada Mixture-of-Transformers de Cosmos3-Nano a través de Cosmos3-H-Embodied-Nano: una torre de razonamiento Qwen3-VL-8B-Instruct y un experto de generación por difusión latente que comparten atención multimodal, operando sobre latentes del VAE de Wan2.2 con compresión temporal 4x y espacial 16x16, más capas de proyección e incrustación de acciones para el condicionamiento cinemático. El profesor bidireccional se destila en un estudiante block-causal de 4 pasos con caché KV, siguiendo técnicas de Self-Forcing (destilación causal de difusión de vídeo) y Distribution Matching Distillation.

El entrenamiento se realizó en tres fases. Primero, inicialización desde Cosmos3-H-Embodied-Nano, un checkpoint condicionado por acciones post-entrenado sobre el dataset Open-H-Embodiment para múltiples encarnaciones de robots quirúrgicos, con hasta 16 transiciones de acción pasadas como historial limpio. Segundo, ajuste fino del profesor con datos de colecistectomía del CMR Versius: la interfaz de acción de la encarnación Versius (dominio 25 de 32) se extendió de 20 a 28 dimensiones por paso temporal añadiendo energía electroquirúrgica y controles de joystick para ambos brazos, preservando los pesos preentrenados de pose y mandíbula e inicializando a cero las nuevas entradas de control; el profesor bidireccional se afinó primero con horizonte de 24 fotogramas (2.000 iteraciones) y luego con horizonte de 72 fotogramas (4.400 iteraciones). Tercero, destilación en tiempo real del profesor bidireccional de 72 fotogramas (35 pasos de muestreo) a un estudiante block-causal.

## Capacidades

- Generación de vídeo endoscópico autorregresiva en streaming condicionada por acciones del robot (image-to-video).
- Condicionamiento cinemático y de control para ambos brazos del sistema CMR Surgical Versius, incluyendo energía electroquirúrgica y controles de joystick.
- Modelado de transiciones de acción pasadas (hasta 16) como historial limpio para mantener coherencia temporal.
- Inferencia interactiva en tiempo real gracias a la destilación causal de 4 pasos con caché KV.
- Evaluación de políticas de robótica quirúrgica en simulación y evaluación de modelos VLA (visión-lenguaje-acción).
- Generación de datos sintéticos para colecistectomía robótica.
- Exploración interactiva y teleoperada del modelo del mundo.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de políticas de robótica quirúrgica en simulación: el modelo genera el vídeo endoscópico resultante de una secuencia de comandos cinemáticos, permitiendo evaluar políticas candidatas del sistema Versius sin riesgo sobre pacientes ni necesidad de hardware físico, gracias a su condicionamiento por acciones y su inferencia causal en tiempo real.
- Exploración interactiva y teleoperada del modelo del mundo: un operador puede enviar comandos de control de ambos brazos y observar la respuesta visual generada de forma autorregresiva, lo que sirve para validar trayectorias y controles antes de trasladarlos al robot físico.
- Generación de datos sintéticos para colecistectomía robótica: a partir de fotogramas endoscópicos y secuencias de acciones, el modelo produce vídeo sintético etiquetado con las acciones correspondientes, útil para aumentar datasets de entrenamiento de modelos VLA y de percepción quirúrgica.
- Formación y simulación quirúrgica: los datos clínicos de Versius y la generación en streaming permiten construir escenarios de entrenamiento reproducibles para cirujanos e ingenieros, con horizonte de hasta 72 fotogramas en el profesor y generación causal en el estudiante.
- Validación de interfaces de control ampliadas: al soportar 28 dimensiones de acción por paso temporal (incluyendo energía electroquirúrgica y joystick), el modelo permite probar nuevas interfaces de control en simulación antes de integrarlas en el sistema real.
- Investigación académica en world models quirúrgicos: investigadores en salud y robótica pueden usar el modelo como banco de pruebas para estudiar la fidelidad de la generación condicionada por acciones y comparar con el predecesor Cosmos-H-Dreams.
- Integración en pipelines de desarrollo de robótica médica: los checkpoints cuantizados publicados el 18 de diciembre de 2026 ofrecen mayor tasa de fotogramas por segundo, adecuados para bucles de evaluación automatizados dentro de un pipeline de CI para políticas quirúrgicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~15,17 mil millones de parámetros, en precisión de 16 bits los pesos ocuparían del orden de 30 GB, y el repositorio completo ocupa 77,7 GB; los checkpoints cuantizados reducen este requisito, aunque los tipos concretos no están disponibles.
- GPU recomendadas: no disponible; por tamaño del modelo, se requerirían GPU de centro de datos como A100 o H100 para precisión completa, o GPU de consumo de gama alta con cuantización.
- ¿Cabe en GPU de consumo?: no disponible; con cuantización podría ser posible en GPUs de consumo de gama alta, pero no hay datos confirmados.
- Opciones de despliegue: librería `nv-medtech`; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no están confirmadas en la información disponible.
- Latencia y throughput: no disponibles; el modelo está destilado a 4 pasos causales con caché KV para inferencia en tiempo real, y se han publicado checkpoints cuantizados para aumentar los fotogramas por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-H-Dreams | ~15,17B | hasta 16 transiciones de acción pasadas; profesor con horizonte de 72 fotogramas | World model quirúrgico en tiempo real para CMR Versius | NVIDIA Open Model License | Hugging Face y GitHub (20/10/2026) |
| Cosmos-H-Dreams (predecesor) | no disponible | no disponible | World model quirúrgico basado en Cosmos-Predict2.5 | no disponible | arXiv:2608.24199 |
| Cosmos3-H-Embodied-Nano (modelo base directo) | no disponible | hasta 16 transiciones de acción pasadas | Checkpoint condicionado por acciones para múltiples encarnaciones quirúrgicas | NVIDIA Open Model License | Hugging Face |
| Cosmos3-Nano (modelo base raíz) | no disponible | no disponible | World foundation model para IA física | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo está entrenado con datos clínicos de colecistectomía del sistema Versius, por lo que su dominio está restringido a ese procedimiento y esa encarnación (dominio 25 de 32).
- Riesgo de alucinación: como modelo generativo de vídeo, puede producir contenido visual plausible pero no fiel a la dinámica física real; no debe usarse como sustituto de validación clínica ni de pruebas en el sistema físico.
- Limitaciones de contexto o idioma: no se dispone de información sobre idiomas; el horizonte de entrenamiento del profesor es de 72 fotogramas y el estudiante es causal, por lo que la generación de secuencias largas puede degradarse.
- Restricciones de licencia: el uso se rige por la NVIDIA Open Model License Agreement; el modelo se declara listo para uso comercial o no comercial, pero deben revisarse los términos del acuerdo y los del modelo base Cosmos3-H-Embodied-Nano.
- Caveats para producción: el modelo está destinado a investigación en robótica quirúrgica, evaluación de políticas y generación de datos sintéticos; no está validado para uso clínico directo. La generación de vídeo sintético debe etiquetarse como tal. La inferencia en tiempo real depende de los checkpoints cuantizados y de hardware adecuado, cuyos requisitos exactos no están documentados.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Cosmos3-H-Dreams
- GitHub: https://github.com/isaac-for-healthcare/Cosmos3-H-Dreams
- Modelo base directo: https://huggingface.co/nvidia/Cosmos3-H-Embodied-Nano
- Modelo base raíz: https://huggingface.co/nvidia/Cosmos3-Nano
- Dataset: https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-Open-H-Embodiment
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Predecesor Cosmos-H-Dreams: https://arxiv.org/abs/2608.24199
- Self-Forcing: https://arxiv.org/abs/2506.08009
- Distribution Matching Distillation: https://arxiv.org/abs/2405.14867
