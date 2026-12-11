# THUSI-Lab/GameScaling-0.8B-S1

## Resumen

GameScaling-0.8B-S1 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab en colaboración con el equipo de I+D de IA de Honkai de miHoYo, la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-0.8B, orientado a la actuación de agentes encarnados (embodied agents) en entornos de videojuego mediante control de teclado y ratón.

El modelo forma parte de la familia GameScaling, un conjunto de modelos de distintos tamaños (0.8B, 2B, 9B y 27B) y de distintas etapas de entrenamiento (S1 y S3), fruto de un proceso de preentrenamiento continuado (continued pre-training) sobre datos de interacción en diversos mundos virtuales. La variante S1 corresponde a la primera etapa de este proceso, en la que el modelo adquiere conocimiento del dominio de los juegos antes de etapas posteriores de refinamiento.

Con 1.107.265.600 parámetros reales según los pesos en safetensors y un repositorio de 2,2 GB, GameScaling-0.8B-S1 es un modelo compacto pensado para investigación en agentes que perciben imágenes del juego y emiten acciones de teclado y ratón. Su licencia Apache 2.0 y su compatibilidad con la librería transformers lo hacen accesible para experimentación y despliegue en entornos de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5 |
| Parametros totales | 1.107.265.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-0.8B, un transformer multimodal que procesa entradas de imagen y texto y genera texto. La variante S1 corresponde a la primera etapa del proceso de preentrenamiento continuado descrito en el trabajo "Scaling in Games: Continued Pre-Training for Embodied Agents in Diverse Virtual Worlds", en el que el modelo se expone a datos de interacción en múltiples mundos virtuales para adquirir representaciones específicas del dominio de los videojuegos.

El entrenamiento se orienta a la actuación como agente encarnado con control de teclado y ratón, lo que implica aprender a mapear observaciones visuales del juego a secuencias de acciones. La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO en esta etapa. Tampoco se especifican innovaciones técnicas concretas como decodificación especulativa o atención lineal.

## Capacidades

- Procesamiento conjunto de imagen y texto (image-text-to-text), con percepción visual de fotogramas de videojuego.
- Generación de acciones de agente encarnado mediante control de teclado y ratón.
- Razonamiento multi-paso orientado a la consecución de objetivos dentro de entornos de juego.
- Comprensión de instrucciones en inglés para la toma de decisiones del agente.
- Aprendizaje de dominio específico de videojuegos gracias al preentrenamiento continuado sobre datos de interacción.
- Soporte de conversación (tag conversational) en el pipeline de transformers.
- No se documenta soporte explícito de tool calling, function calling, visión general fuera del dominio de juego, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en agentes encarnados: el modelo sirve como base para estudiar cómo un modelo compacto aprende a actuar en entornos virtuales a partir de observaciones visuales, permitiendo experimentos reproducibles con un coste computacional reducido.
- Automatización de pruebas de videojuegos: un agente basado en el modelo puede jugar de forma autónoma para detectar fallos, comprobar la progresión o validar mecánicas antes de un lanzamiento.
- Generación de datos sintéticos de interacción: el modelo puede producir trayectorias de acciones y observaciones que alimenten el entrenamiento de modelos de mayor tamaño dentro de la propia familia GameScaling.
- Prototipado rápido de agentes de juego: al ser un modelo de 0,8B con licencia Apache 2.0, permite iterar sobre políticas de control de teclado y ratón en hardware modesto antes de escalar a variantes de 2B, 9B o 27B.
- Estudio de transferencia entre mundos virtuales: sirve para analizar cómo el preentrenamiento continuado en diversos juegos mejora la generalización a entornos no vistos.
- Educación y divulgación: como ejemplo didáctico de ajuste fino multimodal sobre Qwen3.5 para tareas de control de agentes, útil en cursos de aprendizaje por refuerzo y visión por computador.
- Benchmarking de agentes: puede emplearse como línea base ligera en comparativas de rendimiento de agentes de juego frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,1B parámetros, en precisión completa (fp32) requiere aproximadamente 4,4 GB; en bf16/fp16 alrededor de 2,2 GB; en cuantización de 8 bits unos 1,1 GB y en 4 bits aproximadamente 0,6 GB (estimaciones teóricas a partir del número de parámetros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; una RTX 3060, RTX 4060 o superior es suficiente. Para mayor throughput, A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más, especialmente con cuantización.
- Opciones de despliegue: transformers (librería indicada por el autor); el soporte en vLLM, llama.cpp, Ollama o TGI no está confirmado en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| GameScaling-0.8B-S1 | 1,1B | no disponible | Apache 2.0 | Agente de juego multimodal |
| GameScaling-2B-S1 | no disponible | no disponible | Apache 2.0 | Agente de juego multimodal |
| GameScaling-9B-S1 | no disponible | no disponible | Apache 2.0 | Agente de juego multimodal |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | no disponible | Modelo multimodal general |

La comparación con modelos de otras familias orientados a agentes de juego no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte del idioma inglés, por lo que su rendimiento en castellano u otros idiomas no está garantizado.
- Al ser una etapa temprana de preentrenamiento continuado (S1), puede presentar un rendimiento inferior al de las variantes S3 en tareas de agente.
- Riesgo de alucinación en la generación de acciones o descripciones, especialmente fuera de los entornos de juego vistos durante el entrenamiento.
- No se documentan sesgos conocidos, pero al entrenarse sobre datos de videojuegos puede heredar sesgos de las mecánicas y contenidos de esos títulos.
- La longitud de contexto no está especificada, lo que dificulta planificar tareas que requieran historiales largos.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base Qwen3.5-0.8B y de los datos de entrenamiento antes de un despliegue en producción.
- No se confirma soporte en frameworks de inferencia de alto rendimiento, lo que puede limitar el throughput en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1
- Paper (arXiv): https://arxiv.org/abs/2610.28698
- Página del proyecto: https://gamescaling.github.io
- Repositorio GitHub: https://github.com/THUSI-Lab/GameScaling
- Variante 0.8B-S3: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3
- Variante 2B-S1: https://huggingface.co/THUSI-Lab/GameScaling-2B-S1
- Variante 2B-S3: https://huggingface.co/THUSI-Lab/GameScaling-2B-S3
- Variante 9B-S1: https://huggingface.co/THUSI-Lab/GameScaling-9B-S1
- Variante 9B-S3: https://huggingface.co/THUSI-Lab/GameScaling-9B-S3
- Variante 27B-S1: https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
