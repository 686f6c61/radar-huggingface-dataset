# THUSI-Lab/GameScaling-9B-S3

## Resumen

GameScaling-9B-S3 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab en colaboración con el equipo de I+D de Honkai AI de miHoYo, la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-9B, con 9.409.813.744 parámetros, orientado a la actuación de agentes encarnados (embodied agents) en entornos de videojuego mediante entrada de teclado y ratón.

El modelo forma parte de la familia GameScaling, que incluye variantes de 0,8B, 2B, 9B y 27B en dos etapas (S1 y S3). El objetivo declarado es el preentrenamiento continuado (continued pre-training) para que el modelo aprenda a interpretar observaciones visuales del juego y a emitir acciones de control de teclado y ratón, resolviendo el problema de la brecha entre los modelos de lenguaje/visión generales y la actuación secuencial en entornos interactivos.

Su relevancia actual radica en que aborda el entrenamiento de agentes para mundos virtuales diversos, un dominio donde los modelos generalistas rinden por debajo de lo esperado por falta de datos específicos de interacción. La licencia Apache 2.0 y el formato estándar de transformers facilitan su evaluación e integración.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-9B |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-9B mediante ajuste fino y preentrenamiento continuado, según la relación base_model:finetune declarada en la model card. La arquitectura subyacente es un transformer multimodal capaz de procesar entradas de imagen y texto (pipeline image-text-to-text), con el que se generan secuencias de acciones de teclado y ratón para agentes encarnados. No se detalla en la información disponible la composición exacta del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal declarada es el enfoque de "scaling in games": preentrenamiento continuado sobre datos de interacción en múltiples mundos virtuales para dotar al modelo de capacidades de agente embodied. La familia se organiza en etapas (S1 y S3) y escalas (0,8B, 2B, 9B, 27B), lo que sugiere un estudio sistemático del escalado de datos y parámetros para esta tarea. No se dispone de detalles adicionales sobre innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Procesamiento conjunto de imagen y texto (image-text-to-text) para interpretar observaciones visuales del entorno de juego.
- Generación de acciones de control de teclado y ratón para agentes encarnados.
- Razonamiento multi-paso orientado a la actuación secuencial en entornos interactivos.
- Capacidades conversacionales (tag conversational en la model card).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo language.
- Modo thinking, visión adicional o audio: no disponible en la información proporcionada.

## Casos de uso

- Agentes de juego automatizados: el modelo puede interpretar fotogramas del juego y emitir comandos de teclado y ratón, adecuado para tareas de automatización de gameplay en entornos virtuales diversos gracias a su preentrenamiento continuado sobre datos de interacción.
- Investigación en agentes encarnados: sirve como base para experimentos de aprendizaje por interacción en simuladores, ya que la familia GameScaling está diseñada específicamente para estudiar el escalado de agentes en mundos virtuales.
- Evaluación comparativa de escalado: al existir variantes de 0,8B, 2B, 9B y 27B en etapas S1 y S3, el modelo permite analizar el efecto del tamaño y de la etapa de entrenamiento en el rendimiento de agentes.
- Pruebas de control en entornos sintéticos: útil para validar pipelines de percepción-acción en simuladores antes de desplegar en sistemas reales.
- Generación de datos de interacción: puede emplearse para producir trayectorias de acciones en juegos que alimenten otros entrenamientos o análisis.
- Prototipado de asistentes para videojuegos: con entrada visual y salida de acciones, puede integrarse en herramientas de asistencia o accesibilidad en juegos, siempre que el entorno lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para 9,4B parámetros en precisión completa (fp16/bf16) se requieren aproximadamente 19 GB de VRAM, y en cuantización de 8 bits en torno a 10 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamaño, GPUs de 24 GB o más (A100, H100, RTX 4090) son adecuadas para precisión completa.
- ¿Cabe en GPU de consumo? Con cuantización probablemente sí en GPUs de 16-24 GB; sin datos oficiales de cuantización, no confirmado.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no confirmados por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| GameScaling-9B-S3 | 9,41B | no disponible | Apache 2.0 | Agente embodied en juegos (image-text-to-text) |
| Qwen3.5-9B (base) | ~9B | no disponible | según modelo base | Modelo generalista multimodal |
| GameScaling-9B-S1 | ~9B | no disponible | Apache 2.0 | Variante etapa S1 de la misma familia |
| GameScaling-27B-S1 | ~27B | no disponible | Apache 2.0 | Variante de mayor escala |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: el modelo declara únicamente inglés, por lo que su uso en castellano u otros idiomas no está garantizado.
- Dominio restringido: está especializado en actuación de agentes en videojuegos; su rendimiento en tareas generales de lenguaje o visión puede degradarse respecto al modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; en entornos de agente, una acción incorrecta puede tener consecuencias no deseadas.
- Sesgos: no documentados por el autor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B.
- Caveats para producción: no se documentan requisitos de contexto, cuantización ni latencia, lo que dificulta planificar un despliegue sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-9B-S3
- Paper (arXiv): https://arxiv.org/abs/2610.28698
- Daily Paper: https://huggingface.co/papers/2610.28698
- GitHub: https://github.com/THUSI-Lab/GameScaling
- Project page: https://gamescaling.github.io
- Variantes de la familia: GameScaling-0.8B-S1, GameScaling-0.8B-S3, GameScaling-2B-S1, GameScaling-2B-S3, GameScaling-9B-S1, GameScaling-27B-S1 (bajo https://huggingface.co/THUSI-Lab/)
- Referencias adicionales citadas en los tags: arXiv 2611.30771, arXiv 2605.09965, arXiv 2611.18397 (sin enlace directo verificado en la información disponible)
