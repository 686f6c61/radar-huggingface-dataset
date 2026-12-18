# THUSI-Lab/GameScaling-27B-S3

## Resumen

GameScaling-27B-S3 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab en colaboración con el equipo de I+D de IA de miHoYo, la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-27B, orientado a la investigación en agentes encarnados (embodied agents) que operan en entornos de videojuego mediante entradas de teclado y ratón.

El modelo forma parte del proyecto GameScaling, presentado en el artículo "Scaling in Games: Continued Pre-Training for Embodied Agents in Diverse Virtual Worlds" (ICLR 2027, arXiv:2610.28698). La propuesta central es el entrenamiento continuado (continued pre-training) sobre el modelo base para dotar a un agente multimodal de la capacidad de interpretar observaciones visuales de pantalla y emitir acciones de teclado y ratón en distintos mundos virtuales.

Con 27.356.728.560 parámetros (aproximadamente 27,4 mil millones), un repositorio de 54,7 GB y licencia Apache 2.0, el modelo es relevante ahora porque demuestra que el escalado de modelos generalistas mediante preentrenamiento continuado en datos de juegos puede producir agentes encarnados competentes sin necesidad de arquitecturas específicas de dominio. La model card no proporciona datos sobre longitud de contexto, tipos de cuantización ni composición detallada del dataset de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-27B |
| Parámetros totales | 27.356.728.560 (~27,4B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se construye mediante ajuste fino del modelo base Qwen/Qwen3.5-27B, un transformer multimodal de aproximadamente 27,4 mil millones de parámetros. La modalidad de entrada es image-text-to-text, lo que implica que el modelo procesa observaciones visuales (capturas de pantalla de juegos) junto con instrucciones textuales, y genera texto que codifica acciones de teclado y ratón. La arquitectura subyacente corresponde a la de Qwen3.5-27B, cuyos detalles específicos (número de capas, dimensiones de atención, mecanismos de atención) no se detallan en la información proporcionada.

El entrenamiento se basa en preentrenamiento continuado (continued pre-training) sobre datos de múltiples mundos virtuales, según el título del artículo asociado. El modelo se etiqueta con los términos "gamescaling", "game-agent", "embodied-agent", "keyboard-mouse" y "continued-pretraining", lo que indica que el corpus de entrenamiento está compuesto por interacciones de juego con entradas de teclado y ratón. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card no describe innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto multimodal: interpreta imágenes (capturas de pantalla) y texto para producir respuestas textuales.
- Agente encarnado en videojuegos: emite acciones de teclado y ratón a partir de observaciones visuales del entorno de juego.
- Razonamiento multi-paso orientado a objetivos dentro de mundos virtuales.
- Procesamiento de entradas image-text-to-text, adecuado para tareas que combinan percepción visual y control de acciones.
- Capacidad conversacional (etiqueta "conversational").
- Soporte multilingüe limitado al inglés (según la etiqueta de idioma).
- No se menciona soporte de tool calling, function calling, modo de razonamiento explícito (etiquetas think), visión general fuera de juegos, audio ni otras capacidades especiales.

## Casos de uso

- Automatización de pruebas de juego (QA): el modelo puede observar capturas de pantalla de un videojuego y generar secuencias de teclado y ratón para reproducir rutas de prueba, detectar bloqueos o validar mecánicas, gracias a su entrenamiento específico en entradas de teclado y ratón.
- Agentes de juego autónomos en investigación: sirve como política base para agentes que deben navegar entornos virtuales diversos, aprovechando el preentrenamiento continuado sobre múltiples mundos.
- Generación de datos sintéticos de interacción: el modelo puede producir trayectorias de acciones plausibles a partir de observaciones visuales, útiles para aumentar datasets de entrenamiento de otros agentes.
- Evaluación de entornos de simulación: se puede integrar en bancos de pruebas de agentes encarnados para medir la capacidad de un modelo de interpretar interfaces de juego y actuar en consecuencia.
- Asistencia a jugadores en tiempo real (experimental): dado su entrenamiento en teclado y ratón, podría emplearse para sugerir acciones o secuencias de control basadas en el estado visual de la pantalla, aunque requiere validación adicional.
- Investigación en escalado de agentes: al existir variantes del proyecto en tamaños 0.8B, 2B, 9B y 27B (S1 y S3), el modelo permite estudiar leyes de escalado en agentes encarnados comparando rendimiento entre tamaños.
- Fine-tuning posterior para dominios de juego específicos: al estar bajo licencia Apache 2.0, puede adaptarse a títulos concretos mediante ajuste adicional con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño (27,4B parámetros), en precisión FP16/BF16 se requerirían aproximadamente 55 GB de VRAM solo para pesos, y en cuantización de 8 bits unos 27-28 GB; en 4 bits unos 14-16 GB. Estos cálculos son estimaciones generales y no provienen de la model card.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría esperar despliegue en A100 80GB, H100 80GB o configuraciones multi-GPU para precisión completa.
- ¿Cabe en consumer GPU?: no confirmado. Con cuantización agresiva (4 bits) podría aproximarse a GPUs de 24 GB como la RTX 4090, pero no hay datos oficiales de cuantización ni de soporte.
- Opciones de despliegue: la librería declarada es transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameScaling-27B-S3 | ~27,4B | No disponible | Image-text-to-text (agente de juego) | Apache 2.0 | Hugging Face (THUSI-Lab) |
| Qwen/Qwen3.5-27B (modelo base) | ~27B (según base) | No disponible | Multimodal generalista | No disponible en esta ficha | Hugging Face (Qwen) |
| GameScaling-9B-S3 | ~9B (según nomenclatura) | No disponible | Image-text-to-text (agente de juego) | Apache 2.0 | Hugging Face (THUSI-Lab) |
| GameScaling-2B-S3 | ~2B (según nomenclatura) | No disponible | Image-text-to-text (agente de juego) | Apache 2.0 | Hugging Face (THUSI-Lab) |

La comparativa más directa es con el propio modelo base Qwen3.5-27B, del que GameScaling-27B-S3 es un ajuste fino especializado en agentes de juego. Dentro de la familia GameScaling existen variantes de menor tamaño (0.8B, 2B, 9B) en versiones S1 y S3, que permiten comparar el efecto del escalado. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al derivar de Qwen3.5-27B, podría heredar sesgos del modelo base, pero no hay información al respecto.
- Riesgo de alucinación: no se cuantifica. En tareas de agente de juego, la generación de acciones incorrectas o inconsistentes con la observación visual es un riesgo plausible, aunque no está documentado.
- Limitaciones de contexto o idioma: el modelo solo declara soporte para inglés. La longitud de contexto no está disponible, lo que dificulta planificar tareas de larga duración.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución. No obstante, al ser un finetune de Qwen3.5-27B, conviene verificar que la licencia del modelo base sea compatible (no confirmado en la información disponible).
- Caveats para producción: el modelo está orientado a investigación (ICLR 2027) y no se documentan garantías de robustez, latencia ni estabilidad en entornos reales. No se especifican tipos de cuantización ni formatos de despliegue optimizados (GGUF, etc.), lo que limita su uso directo en producción sin trabajo adicional de conversión. El número de descargas (503) y likes (15) sugiere una adopción todavía limitada.
- Especialización estrecha: el entrenamiento en teclado y ratón y en mundos virtuales puede reducir su rendimiento en tareas generales fuera del dominio de juegos.

## Enlaces

- Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-27B-S3
- Artículo principal (arXiv): https://arxiv.org/abs/2610.28698
- Daily Paper en Hugging Face: https://huggingface.co/papers/2610.28698
- Repositorio GitHub: https://github.com/THUSI-Lab/GameScaling
- Página del proyecto: https://gamescaling.github.io
- Variantes de la familia GameScaling:
  - https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1
  - https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3
  - https://huggingface.co/THUSI-Lab/GameScaling-2B-S1
  - https://huggingface.co/THUSI-Lab/GameScaling-2B-S3
  - https://huggingface.co/THUSI-Lab/GameScaling-9B-S1
  - https://huggingface.co/THUSI-Lab/GameScaling-9B-S3
  - https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Referencias adicionales citadas en los tags: arXiv:2611.30771, arXiv:2605.09965, arXiv:2611.18397 (no se dispone de URL directa en la información proporcionada; pueden localizarse en arXiv).
