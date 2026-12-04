# THUSI-Lab/GameScaling-0.8B-S3

## Resumen

GameScaling-0.8B-S3 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab en colaboración con el equipo de I+D de Honkai AI de miHoYo, la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-0.8B orientado a la actuación como agente encarnado (embodied agent) dentro de entornos de videojuego, capaz de interpretar observaciones visuales y emitir acciones de teclado y ratón.

El modelo forma parte de la familia GameScaling, que explora el escalado mediante preentrenamiento continuado (continued pre-training) sobre distintos mundos virtuales para dotar a modelos de lenguaje de habilidades de interacción con entornos de juego. La variante S3 corresponde a una de las etapas de escalado de la familia, disponible también en tamaños de 2B, 9B y 27B.

Con 1.107.265.600 parámetros reales según los pesos safetensors y una licencia Apache 2.0, el modelo está pensado para investigación en agentes de juego y razonamiento multi-paso sobre observaciones visuales, con soporte únicamente para inglés. Su relevancia radica en ser un modelo pequeño y abierto que demuestra la viabilidad de transferir capacidades de actuación en videojuegos a partir de un backbone compacto de la familia Qwen3.5.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5 |
| Parámetros totales | 1.107.265.600 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-0.8B, un backbone transformer de la familia Qwen3.5 con capacidades multimodales (image-text-to-text). La relación con el modelo base es de finetune, y el pipeline declarado es image-text-to-text, lo que indica que acepta tanto imágenes (observaciones del entorno de juego) como texto (instrucciones e historial) y genera texto que codifica acciones de teclado y ratón.

El entrenamiento se enmarca en la metodología GameScaling, descrita como continued pre-training para agentes encarnados en diversos mundos virtuales. La model card referencia cuatro artículos en arXiv (2610.28698, 2611.30771, 2605.09965 y 2611.18397), aunque no se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La variante S3 forma parte de una progresión de etapas de escalado (S1, S3) aplicada a varios tamaños de modelo.

## Capacidades

- Percepción visual de entornos de juego: procesa observaciones de imagen para inferir el estado del entorno.
- Emisión de acciones de teclado y ratón (keyboard-mouse) como salida textual estructurada para controlar al agente.
- Razonamiento multi-paso orientado a la consecución de objetivos dentro de un mundo virtual.
- Conversación multi-turno (tag conversational) para mantener el historial de interacción.
- Actuación como agente encarnado (embodied-agent) en entornos simulados.
- Capacidades de modelo base Qwen3.5-0.8B heredadas: generación de texto y comprensión de instrucciones en inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Investigación en agentes de videojuego: el modelo sirve como política de actuación que, a partir de capturas de pantalla, emite pulsaciones de teclado y ratón, permitiendo reproducir experimentos de la familia GameScaling en entornos controlados.
- Evaluación de escalado en agentes encarnados: al existir variantes de 0.8B, 2B, 9B y 27B, el modelo permite estudiar cómo escala el rendimiento con el tamaño en las mismas tareas de juego.
- Automatización de pruebas de jugabilidad (playtesting): un agente puede recorrer escenarios y registrar interacciones para detectar bloqueos o comportamientos anómalos en builds tempranas.
- Generación de datos sintéticos de interacción: las trayectorias (observación-acción) producidas pueden emplearse para ampliar datasets de entrenamiento de otros agentes.
- Prototipado de asistentes in-game: dado su tamaño reducido, puede desplegarse en entornos de desarrollo para validar flujos de asistencia al jugador basados en visión.
- Benchmarking de modelos multimodales pequeños: sirve como referencia abierta (Apache 2.0) para comparar la capacidad de modelos de ~1B en tareas de percepción y control.
- Educación e investigación académica: su licencia permisiva y su tamaño permiten usarlo en laboratorios con recursos de GPU limitados para estudiar agentes encarnados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,2 GB solo para pesos, más overhead de activaciones y del codificador visual; en la práctica, en torno a 4-6 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,1-1,5 GB para pesos, más overhead.
- VRAM estimada en cuantización de 4 bits: alrededor de 0,6-0,8 GB para pesos, más overhead.
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente; para despliegue en servidor, A100 o H100 aportan margen para lotes grandes.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más; incluso en 6 GB con cuantización agresiva.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible, aunque al ser un modelo transformers con safetensors es compatible con los pipelines habituales.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| GameScaling-0.8B-S3 | 1,1B | no disponible | Apache 2.0 | Agente encarnado en videojuegos (image-text-to-text) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | no disponible en la información | Modelo multimodal generalista |
| GameScaling-2B-S3 | ~2B (no confirmado) | no disponible | Apache 2.0 | Agente encarnado en videojuegos, mayor tamaño |
| GameScaling-9B-S3 | ~9B (no confirmado) | no disponible | Apache 2.0 | Agente encarnado en videojuegos, mayor tamaño |

La comparación con modelos de propósito general de tamaño similar (por ejemplo, otros modelos multimodales de ~1B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte para inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Dominio restringido: está especializado en actuación dentro de videojuegos y entornos virtuales; su rendimiento en tareas generales de texto puede degradarse respecto al modelo base.
- Alucinación: no se han publicado evaluaciones específicas de fiabilidad; como modelo pequeño, el riesgo de generar acciones o descripciones incorrectas es relevante en producción.
- Sesgos: no se documentan análisis de sesgos en la información disponible; los datos de videojuegos pueden introducir sesgos propios de los títulos utilizados.
- Contexto: la longitud de contexto no está especificada, lo que limita la planificación de despliegues con historiales largos.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-0.8B y de los datos de entrenamiento antes de un despliegue comercial.
- Producción: al ser un modelo de investigación (paper asociado), no hay garantías de soporte, mantenimiento ni estabilidad de API.

## Enlaces

- Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3
- Paper (arXiv): https://arxiv.org/abs/2610.28698
- Daily Paper en Hugging Face: https://huggingface.co/papers/2610.28698
- Repositorio GitHub: https://github.com/THUSI-Lab/GameScaling
- Página del proyecto: https://gamescaling.github.io
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variantes de la familia: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1, https://huggingface.co/THUSI-Lab/GameScaling-2B-S1, https://huggingface.co/THUSI-Lab/GameScaling-2B-S3, https://huggingface.co/THUSI-Lab/GameScaling-9B-S1, https://huggingface.co/THUSI-Lab/GameScaling-9B-S3, https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
