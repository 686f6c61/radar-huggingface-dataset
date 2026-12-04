# THUSI-Lab/GameScaling-27B-S3

## Resumen

GameScaling-27B-S3 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab en colaboración con el equipo de I+D de IA de Honkai de miHoYo, la Universidad de Tsinghua, la Universidad de la Academia China de las Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-27B, con 27.356.728.560 parámetros reales según los pesos en safetensors, orientado a la actuación de agentes encarnados (embodied agents) en entornos de videojuego mediante control de teclado y ratón.

El modelo forma parte de la familia GameScaling, que incluye variantes de 0,8B, 2B, 9B y 27B en dos etapas (S1 y S3). El objetivo del proyecto es el preentrenamiento continuado (continued pre-training) sobre datos de interacción en múltiples mundos virtuales para que el modelo aprenda a percibir la pantalla del juego y a emitir acciones de teclado y ratón de forma coherente. La variante S3 corresponde a la etapa de ajuste conversacional posterior al preentrenamiento continuado.

La relevancia actual del modelo radica en que aborda el problema de la generalización de agentes en entornos interactivos diversos, un área donde los modelos de propósito general suelen fallar por falta de datos específicos de control y percepción de interfaz. Su licencia Apache 2.0 y su compatibilidad con transformers y endpoints lo hacen directamente desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-27B |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Tamano del repo | 54,7 GB |
| Modelo base | Qwen/Qwen3.5-27B |
| Etapa | S3 (ajuste conversacional tras preentrenamiento continuado) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-27B, un transformer multimodal que procesa entradas de imagen y texto. GameScaling-27B-S3 es el resultado de un proceso de preentrenamiento continuado sobre datos de interacción en videojuegos, seguido de una etapa de ajuste conversacional (S3). El pipeline image-text-to-text implica que el modelo recibe capturas de pantalla del juego junto con el estado textual y produce acciones de teclado y ratón, lo que lo convierte en un agente encarnado dentro de entornos virtuales.

La model card indica que el entrenamiento se realizó sobre "diverse virtual worlds" (mundos virtuales diversos) con el objetivo de generalizar el control de teclado y ratón. No se especifica en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. Las etiquetas del modelo incluyen "continued-pretraining", "game-agent", "embodied-agent" y "keyboard-mouse", lo que confirma el enfoque en control de interfaz y percepción visual. No se detalla ninguna innovación arquitectónica adicional más allá de la herencia de Qwen3.5-27B.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de capturas de pantalla de videojuegos.
- Percepción visual de la interfaz del juego (imagen-text-to-text) para interpretar el estado del entorno.
- Emisión de acciones de teclado y ratón (keyboard-mouse) como salida de control del agente.
- Actuación como agente encarnado (embodied-agent) en entornos virtuales diversos.
- Capacidad conversacional (etiqueta "conversational") para interacción multi-turno.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado a agentes de juego, aunque no se detalla el mecanismo de planificación multi-paso.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas de videojuegos: el modelo puede actuar como agente que juega y explora el título, detectando regresiones de jugabilidad mediante la percepción de la pantalla y la emisión de acciones de teclado y ratón.
- Agentes de juego autónomos: integración en entornos de investigación para que el modelo juegue de forma autónoma en distintos mundos virtuales, aprovechando su entrenamiento en diversidad de entornos.
- Generación de datos de interacción sintética: el modelo puede producir trayectorias de acciones y observaciones que sirvan para entrenar otros agentes o para aumentar datasets de aprendizaje por refuerzo.
- Evaluación de generalización de agentes encarnados: al estar entrenado en múltiples mundos virtuales, sirve como referencia para medir la transferencia de habilidades de control entre juegos.
- Investigación en percepción de interfaz: el pipeline image-text-to-text permite estudiar cómo los modelos interpretan elementos de HUD, menús y estados de juego a partir de píxeles.
- Prototipado de asistentes de juego: un asistente que observa la pantalla y sugiere o ejecuta acciones al jugador, útil en herramientas de accesibilidad o tutores interactivos.
- Benchmarking de agentes en entornos virtuales: comparar el rendimiento de distintos modelos de la familia GameScaling (0,8B, 2B, 9B, 27B) en tareas de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27.356.728.560 parámetros, en precisión FP16 se requieren aproximadamente 54,7 GB de VRAM solo para los pesos, más el overhead de activaciones y KV cache.
- En cuantización de 8 bits, la estimación ronda los 27-30 GB; en 4 bits, alrededor de 14-16 GB, aunque no se confirman formatos de cuantización oficiales en la información disponible.
- GPU recomendadas: A100 80 GB, H100 80 GB o múltiples GPU para FP16. Para cuantización 4 bits, una RTX 4090 (24 GB) podría ser suficiente para los pesos, con margen limitado para contexto largo.
- Cabe en GPU de consumo únicamente con cuantización agresiva (4 bits) y contextos reducidos; no se garantiza en GPUs de 16 GB.
- Opciones de despliegue: transformers (librería indicada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no se confirman en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameScaling-27B-S3 | 27,36B | no disponible | Agente encarnado en videojuegos (image-text-to-text) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-27B (base) | 27B | no disponible | Modelo multimodal generalista | no disponible | Hugging Face |
| GameScaling-9B-S3 | ~9B | no disponible | Agente encarnado en videojuegos | Apache 2.0 | Hugging Face |
| GameScaling-27B-S1 | 27,36B (estimado) | no disponible | Agente encarnado (etapa S1) | Apache 2.0 | Hugging Face |

La comparativa con modelos de otras familias orientados a agentes de juego no está disponible en la información proporcionada. La alternativa más directa es el modelo base Qwen3.5-27B, del que hereda arquitectura y pesos, y las variantes de menor tamaño de la propia familia GameScaling.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al entrenarse sobre datos de videojuegos, puede heredar sesgos de los entornos y de las acciones representadas.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de percepción de pantalla, puede interpretar erróneamente elementos de la interfaz y emitir acciones incorrectas.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de inglés; la longitud de contexto no se especifica, lo que impide garantizar interacciones de largo horizonte.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen3.5-27B y de los datos de entrenamiento de videojuegos, que podrían imponer restricciones adicionales.
- Caveat para producción: el modelo está orientado a investigación en agentes encarnados; su uso en entornos reales de juego puede violar los términos de servicio de las plataformas. No se documentan tasas de éxito ni robustez frente a cambios de resolución o interfaz.
- No se confirman formatos de cuantización oficiales ni soporte en motores de inferencia distintos de transformers, lo que limita el despliegue optimizado.

## Enlaces

- Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-27B-S3
- Paper (arXiv): https://arxiv.org/abs/2610.28698
- Daily Paper: https://huggingface.co/papers/2610.28698
- GitHub: https://github.com/THUSI-Lab/GameScaling
- Project page: https://gamescaling.github.io
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Variantes de la familia: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1, https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3, https://huggingface.co/THUSI-Lab/GameScaling-2B-S1, https://huggingface.co/THUSI-Lab/GameScaling-2B-S3, https://huggingface.co/THUSI-Lab/GameScaling-9B-S1, https://huggingface.co/THUSI-Lab/GameScaling-9B-S3, https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
- Referencias adicionales citadas en los tags: arxiv:2611.30771, arxiv:2605.09965, arxiv:2611.18397
