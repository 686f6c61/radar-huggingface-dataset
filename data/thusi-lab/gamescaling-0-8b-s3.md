# THUSI-Lab/GameScaling-0.8B-S3

## Resumen

GameScaling-0.8B-S3 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab en colaboración con el equipo de I+D de Honkai AI de miHoYo, la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-0.8B, orientado a la actuación de agentes encarnados (embodied agents) en entornos de videojuego mediante control de teclado y ratón.

El modelo forma parte de la familia GameScaling, que explora el escalado de modelos mediante preentrenamiento continuado (continued pre-training) sobre trayectorias de juego en distintos mundos virtuales. La variante S3 corresponde a una de las etapas de entrenamiento de la familia, y esta versión concreta cuenta con aproximadamente 1.107 millones de parámetros (1,1B reales en safetensors, pese a la denominación comercial "0.8B" heredada del modelo base).

Su relevancia radica en que aborda el problema de transferir capacidades de razonamiento visual y control motor (acciones de teclado y ratón) a agentes que operan en videojuegos, un dominio con dinámicas complejas y observaciones visuales de alta dimensionalidad. La licencia Apache 2.0 y su reducido tamaño lo hacen accesible para experimentación en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5 |
| Parámetros totales | 1.107.265.600 (≈1,1B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la información proporcionada (pesos en safetensors, compatible con cuantización estándar) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Tamaño del repositorio | 2,2 GB |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-0.8B, un transformer multimodal con capacidad de procesar entradas de imagen y texto. GameScaling-0.8B-S3 se obtiene mediante preentrenamiento continuado (continued pre-training) sobre datos de interacción en videojuegos, con el objetivo de especializar al modelo en la predicción de acciones de teclado y ratón a partir de observaciones visuales del entorno de juego. La model card lo etiqueta explícitamente como "finetune" del modelo base y como parte de una línea de trabajo sobre agentes encarnados.

La familia GameScaling se presenta como un estudio de escalado ("Scaling in Games") con variantes de 0.8B, 2B, 9B y 27B, y dos etapas de entrenamiento (S1 y S3). No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación principal declarada es el uso de preentrenamiento continuado sobre trayectorias de juego para dotar al modelo de control de teclado y ratón en entornos virtuales diversos. Los detalles metodológicos completos deben consultarse en el paper asociado (arXiv:2610.28698).

## Capacidades

- Generación de texto y razonamiento multimodal a partir de entradas de imagen y texto.
- Control de agente en videojuegos: predicción de acciones de teclado y ratón (keyboard-mouse) a partir de la observación visual del entorno.
- Comprensión de escenas visuales de juego para la toma de decisiones paso a paso.
- Razonamiento multi-paso orientado a la consecución de objetivos dentro de un entorno interactivo.
- Capacidad conversacional (etiqueta "conversational").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Agente de juego automatizado: el modelo puede recibir capturas de pantalla del juego y emitir acciones de teclado y ratón, lo que permite construir bots que juegan de forma autónoma en entornos virtuales concretos.
- Investigación en agentes encarnados: sirve como banco de pruebas de bajo coste para estudiar la transferencia de políticas visuales entre distintos videojuegos y mundos virtuales.
- Evaluación de modelos de control motor: al ser un modelo pequeño (1,1B), permite iterar rápidamente en experimentos de imitación de comportamiento y comparar con variantes mayores de la misma familia (2B, 9B, 27B).
- Generación de datos sintéticos de interacción: puede utilizarse para producir trayectorias de juego que alimenten el entrenamiento de modelos mayores o pipelines de aprendizaje por refuerzo.
- Prototipado de asistentes de juego: integración en herramientas que ayuden al jugador mostrando sugerencias de acción basadas en la escena visual.
- Demostraciones educativas de IA multimodal: su reducido tamaño y licencia permisiva lo hacen adecuado para docencia y talleres sobre percepción visual y control de agentes.
- Pruebas de despliegue en hardware de consumo: sirve para validar pipelines de inferencia multimodal en GPU de gama media antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 2,2 GB solo para los pesos, más memoria para el procesador visual y el contexto (estimación práctica de 4-6 GB). En cuantización de 8 bits, alrededor de 1,2 GB de pesos; en 4 bits, alrededor de 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16; para cuantización 4/8 bits, GPU de 4-6 GB pueden ser suficientes.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y GPUs con 8 GB o más; en cuantización, también en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible, aunque al ser un modelo basado en Qwen3.5 es probable que exista soporte en el ecosistema estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| GameScaling-0.8B-S3 | ≈1,1B | no disponible | Apache 2.0 | Agente encarnado en videojuegos |
| GameScaling-2B-S3 | ≈2B (según denominación) | no disponible | Apache 2.0 | Agente encarnado en videojuegos |
| GameScaling-9B-S3 | ≈9B (según denominación) | no disponible | Apache 2.0 | Agente encarnado en videojuegos |
| Qwen3.5-0.8B (base) | ≈0,8B | no disponible | Apache 2.0 | Modelo multimodal generalista |

La comparación directa con modelos de propósito general no es plenamente equivalente, ya que GameScaling está especializado en control de agentes en videojuegos. Los datos de rendimiento comparativo entre variantes no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para control de agentes en videojuegos; su rendimiento en tareas generales de texto puede degradarse respecto al modelo base.
- Idiomas: solo se declara soporte de inglés, lo que limita su uso en castellano u otros idiomas.
- Riesgo de alucinación: como todo modelo generativo, puede producir acciones o descripciones inconsistentes con la escena visual, especialmente fuera de la distribución de juegos vistos en entrenamiento.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse sobre trayectorias de juego puede heredar sesgos de los datos y de las dinámicas de los títulos utilizados.
- Generalización limitada: la transferencia a videojuegos no vistos durante el entrenamiento no está garantizada y no se documenta en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen3.5 y las licencias de los datos de juego empleados.
- Contexto y cuantización: no se especifican la longitud de contexto ni los formatos de cuantización soportados, lo que exige validación empírica antes de producción.
- Uso responsable: el uso de agentes automáticos en videojuegos puede infringir los términos de servicio de las plataformas; conviene revisar las políticas de cada juego.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3
- Paper (arXiv): https://arxiv.org/abs/2610.28698
- Daily Paper en Hugging Face: https://huggingface.co/papers/2610.28698
- Repositorio GitHub: https://github.com/THUSI-Lab/GameScaling
- Página del proyecto: https://gamescaling.github.io
- Variante GameScaling-0.8B-S1: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1
- Variante GameScaling-2B-S1: https://huggingface.co/THUSI-Lab/GameScaling-2B-S1
- Variante GameScaling-2B-S3: https://huggingface.co/THUSI-Lab/GameScaling-2B-S3
- Variante GameScaling-9B-S1: https://huggingface.co/THUSI-Lab/GameScaling-9B-S1
- Variante GameScaling-9B-S3: https://huggingface.co/THUSI-Lab/GameScaling-9B-S3
- Variante GameScaling-27B-S1: https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
