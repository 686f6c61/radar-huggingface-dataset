# THUSI-Lab/GameScaling-2B-S3

## Resumen

GameScaling-2B-S3 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab (colaboración entre miHoYo, la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, NUS y la Universidad de Pekín). Se trata de un ajuste fino por continuación de preentrenamiento (continued pre-training) sobre Qwen/Qwen3.5-2B, orientado a agentes encarnados (embodied agents) que operan en entornos de videojuego mediante entradas de teclado y ratón.

El modelo forma parte de la familia GameScaling, presentada en el artículo ICLR 2027 "Scaling in Games: Continued Pre-Training for Embodied Agents in Diverse Virtual Worlds". La variante S3 corresponde a la etapa de entrenamiento más avanzada de la familia, y esta versión concreta tiene 2.721.801.024 parámetros (aproximadamente 2,7B). Su relevancia radica en demostrar que el preentrenamiento continuado sobre datos de múltiples mundos virtuales mejora las capacidades de agentes encarnados que perciben imágenes de pantalla y emiten acciones discretas de teclado y ratón.

El modelo se publica con licencia Apache 2.0, en formato safetensors y con soporte para la librería transformers. Está etiquetado únicamente para inglés y su pipeline declarado es image-text-to-text, lo que implica que acepta imágenes (capturas de pantalla del juego) junto con texto como entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen/Qwen3.5-2B |
| Parametros totales | 2.721.801.024 (~2,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 5,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal de la familia Qwen3.5, y se somete a continuación de preentrenamiento (continued pre-training) sobre datos de videojuegos. La model card describe el trabajo como "Continued Pre-Training for Embodied Agents in Diverse Virtual Worlds", lo que indica que el entrenamiento se realizó sobre trayectorias de juego en múltiples mundos virtuales, con observaciones visuales (capturas de pantalla) y acciones de teclado y ratón como señales de supervisión.

La variante S3 corresponde a la tercera etapa de escalado del proyecto GameScaling, que también publica variantes S1 para modelos de 0,8B, 2B, 9B y 27B. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas como decodificación especulativa o atención lineal. El artículo asociado (arXiv:2610.28698) y el repositorio de GitHub del proyecto contienen presumiblemente estos detalles.

## Capacidades

- Percepción visual de capturas de pantalla de videojuegos (pipeline image-text-to-text).
- Generación de acciones de teclado y ratón para controlar agentes en entornos de juego.
- Razonamiento multimodal de tipo agente encarnado (embodied agent) en mundos virtuales diversos.
- Capacidad conversacional (etiqueta "conversational" en el Hub).
- Ajuste por continuación de preentrenamiento sobre Qwen3.5-2B, lo que hereda las capacidades base del modelo Qwen3.5-2B (generación de texto, razonamiento y comprensión de imágenes).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: orientado explícitamente a agentes encarnados, aunque no se detalla el mecanismo de planificación multi-paso.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo de razonamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas repetitivas en videojuegos: el modelo puede observar la pantalla y emitir secuencias de teclas y clics para completar misiones o rutinas de farmeo, aprovechando su entrenamiento específico en trayectorias de juego.
- Investigación en agentes encarnados: sirve como punto de partida (checkpoint S3) para experimentos de aprendizaje por refuerzo o ajuste fino en nuevos entornos virtuales, dado su tamaño manejable de 2,7B parámetros.
- Evaluación de generalización entre mundos virtuales: al haberse entrenado en múltiples juegos, permite estudiar la transferencia de políticas de control entre entornos con distintas interfaces visuales.
- Generación de datos sintéticos de juego: el modelo puede actuar como agente demostrador para producir trayectorias etiquetadas que alimenten el entrenamiento de modelos más pequeños o de políticas específicas.
- Pruebas de usabilidad y QA automatizado de videojuegos: un agente basado en este modelo puede recorrer menús, detectar pantallas de error y registrar comportamientos anómalos mediante observación visual.
- Prototipado de asistentes de juego en tiempo real: con 2,7B parámetros y licencia Apache 2.0, es viable desplegarlo en hardware de consumo para demos de asistencia al jugador (por ejemplo, sugerencias de acciones a partir de la captura de pantalla).
- Investigación académica reproducible: al publicarse pesos, artículo y repositorio, facilita la replicación de experimentos de continued pre-training para agentes encarnados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,721.801.024 parámetros en fp16 se requerirían aproximadamente 5,4 GB solo para pesos, más overhead de activaciones y caché KV. El tamaño del repositorio (5,5 GB) es coherente con pesos en precisión de 16 bits.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría esperar viabilidad en GPUs consumer de gama alta (por ejemplo, RTX 4090 con 24 GB) y en GPUs de datacenter (A100, H100), pero el dato no está confirmado en la model card.
- Cabe en GPU consumer: previsiblemente sí en GPUs con 8 GB o más en fp16, y en GPUs con 4-6 GB mediante cuantización, aunque no se confirma en la información disponible.
- Opciones de despliegue: transformers (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada; al ser un modelo multimodal image-text-to-text, llama.cpp y Ollama podrían no ser compatibles sin conversión adicional.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameScaling-2B-S3 | ~2,7B | no disponible | Agente encarnado multimodal en juegos | Apache 2.0 | Hugging Face |
| GameScaling-2B-S1 | no disponible (misma familia, etapa S1) | no disponible | Agente encarnado multimodal en juegos | Apache 2.0 | Hugging Face |
| GameScaling-0.8B-S3 | no disponible | no disponible | Agente encarnado multimodal en juegos | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (modelo base) | ~2B | no disponible | Modelo multimodal generalista | no disponible | Hugging Face |

La comparativa más directa es con las otras variantes de la propia familia GameScaling (0,8B, 9B y 27B en etapas S1 y S3) y con el modelo base Qwen3.5-2B del que deriva. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo está etiquetado únicamente para inglés ("en"), por lo que su rendimiento en castellano u otros idiomas no está garantizado.
- Dominio restringido: el ajuste está orientado a entornos de videojuego y control por teclado y ratón; su uso fuera de ese dominio puede degradar respecto al modelo base Qwen3.5-2B.
- Riesgo de alucinación: no se documenta en la información disponible; como modelo generativo multimodal, existe riesgo de interpretaciones erróneas de capturas de pantalla.
- Sesgos conocidos: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-2B y de los datos de entrenamiento del proyecto GameScaling.
- Caveat de producción: el modelo es un checkpoint de investigación (ICLR 2027) con solo 15 likes y 4.590 descargas en el momento de la consulta; no hay evidencia de despliegue en producción ni de soporte a largo plazo.
- Longitud de contexto desconocida: no se especifica, lo que dificulta planificar tareas de agente con historiales largos de observaciones.
- Formato multimodal: al ser image-text-to-text, requiere infraestructura de inferencia que soporte entrada de imágenes, lo que limita las opciones de despliegue (por ejemplo, llama.cpp u Ollama podrían no funcionar sin adaptaciones).

## Enlaces

- Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-2B-S3
- Artículo principal (arXiv): https://arxiv.org/abs/2610.28698
- Daily Paper en Hugging Face: https://huggingface.co/papers/2610.28698
- Repositorio GitHub: https://github.com/THUSI-Lab/GameScaling
- Página del proyecto: https://gamescaling.github.io
- Variantes de la familia: GameScaling-0.8B-S1, GameScaling-0.8B-S3, GameScaling-2B-S1, GameScaling-9B-S1, GameScaling-9B-S3, GameScaling-27B-S1 (enlaces en la model card)
- Otros artículos referenciados en metadatos: arXiv:2611.30771, arXiv:2605.09965, arXiv:2611.18397
