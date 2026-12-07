# THUSI-Lab/GameScaling

## Resumen

GameScaling es una familia de modelos de lenguaje y visión-lenguaje desarrollada por el equipo Honkai AI R&D de miHoYo en colaboración con la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. El modelo está diseñado específicamente para actuar como agente encarnado (embodied agent) en entornos de videojuego, procesando observaciones visuales y emitiendo acciones de teclado y ratón. Se construye mediante preentrenamiento continuado (continued pre-training) sobre la familia Qwen3.5, disponible en cuatro escalas: 0,8B, 2B, 9B y 27B parámetros.

El problema que aborda es la brecha entre los modelos de lenguaje generalistas y la capacidad de operar de forma autónoma en mundos virtuales diversos, donde el agente debe interpretar píxeles, razonar sobre el estado del juego y producir secuencias de acciones de control de baja latencia. La propuesta del trabajo es que el preentrenamiento continuado sobre datos de múltiples videojuegos transfiere habilidades de control y percepción que los modelos base no poseen de serie.

La relevancia actual reside en el creciente interés por agentes autónomos que interactúan con interfaces gráficas y entornos simulados, así como en la disponibilidad de pesos abiertos bajo licencia Apache 2.0 en múltiples tamaños, lo que facilita la experimentación tanto en hardware de consumo como en clústeres de GPU. El repositorio principal ocupa 162,4 GB e incluye los distintos puntos de control de la familia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5 |
| Parámetros totales | 0,8B, 2B, 9B y 27B (según variante) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

GameScaling parte de los modelos Qwen3.5 en sus variantes de 0,8B, 2B, 9B y 27B, y aplica un proceso de preentrenamiento continuado sobre datos de videojuegos diversos. La arquitectura es un transformer multimodal que acepta entradas de imagen y texto (pipeline image-text-to-text) y produce como salida acciones expresadas en términos de teclado y ratón, lo que lo convierte en un agente encarnado orientado al control de personajes en entornos virtuales.

El entrenamiento se organiza en etapas de escalado (las variantes S1 y S3 publicadas por separado sugieren fases incrementales de preentrenamiento continuado). La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. Las innovaciones destacables son el uso de datos de múltiples videojuegos para inducir transferencia entre mundos virtuales y la formulación de la salida como acciones de teclado y ratón, lo que permite un control directo sin capas de abstracción específicas por juego.

## Capacidades

- Percepción visual de fotogramas de videojuego y razonamiento sobre el estado del entorno.
- Generación de acciones de control de teclado y ratón para agentes encarnados.
- Procesamiento conjunto de imagen y texto (image-text-to-text).
- Comportamiento de agente multi-paso en entornos interactivos.
- Capacidad de transferencia entre distintos videojuegos gracias al preentrenamiento continuado multi-mundo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Automatización de pruebas de juego (QA): el modelo puede operar un personaje mediante acciones de teclado y ratón para recorrer niveles y detectar fallos de forma autónoma, aprovechando su entrenamiento sobre múltiples videojuegos.
- Agentes de juego autónomos en investigación: sirve como base para estudiar transferencia entre mundos virtuales y generalización de políticas de control visual, al estar disponible en cuatro escalas que permiten comparar el efecto del tamaño.
- Generación de demostraciones sintéticas: el agente puede producir trayectorias de juego grabadas que se usen como datos de entrenamiento para otros sistemas de IA.
- Asistencia a jugadores: integrado en un pipeline que captura la pantalla, el modelo puede sugerir la siguiente acción o secuencia de teclas en función del estado visual del juego.
- Evaluación de entornos simulados: permite medir la dificultad de un videojuego para agentes automáticos y comparar el rendimiento entre las variantes de 0,8B a 27B.
- Investigación en robótica y control encarnado: la formulación de acciones discretas de teclado y ratón es análoga a interfaces de control de bajo nivel, útil para estudiar políticas visuomotoras en simulación.
- Despliegue en hardware de consumo: la variante de 0,8B permite experimentar con agentes de juego en una sola GPU doméstica, lo que facilita prototipado rápido y docencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (sin cuantización, aproximada): 0,8B en torno a 2 GB; 2B en torno a 5 GB; 9B en torno a 18-20 GB; 27B en torno a 54-60 GB. Estas cifras son estimaciones por tamaño de parámetros y no proceden de la model card.
- GPU recomendadas: RTX 4090 o A100 para las variantes de 9B; A100 80 GB o H100 para la de 27B; RTX 3060/4060 o superiores para 0,8B y 2B.
- Cabe en GPU de consumo: sí para 0,8B y 2B; 9B requiere cuantización para caber en GPUs de 16 GB; 27B no cabe en GPUs de consumo sin cuantización agresiva.
- Opciones de despliegue: transformers (librería indicada en la model card); vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameScaling | 0,8B / 2B / 9B / 27B | no disponible | Agente encarnado en videojuegos (visión + teclado/ratón) | Apache 2.0 | Hugging Face |
| Qwen3.5 (base) | 0,8B / 2B / 9B / 27B | no disponible | LLM/VLM generalista | según variante | Hugging Face |
| Modelos de agentes de juego comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros agentes encarnados para videojuegos no está disponible en la información proporcionada; el referente más cercano es la propia familia Qwen3.5 sobre la que se construye.

## Limitaciones y advertencias

- Idiomas: el modelo está entrenado y documentado únicamente para inglés, lo que limita su uso en castellano u otros idiomas.
- Sesgos: no se documentan análisis de sesgos en la información disponible; al entrenarse sobre videojuegos concretos puede heredar sesgos de esos entornos y de los datos de Qwen3.5.
- Alucinación: como modelo generativo, puede producir acciones incoherentes con el estado del juego; no se han publicado tasas de error.
- Contexto: la longitud de contexto no está especificada, lo que dificulta planificar tareas de largo horizonte.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5 puede tener condiciones adicionales que conviene verificar.
- Producción: la ausencia de datos de benchmarks, latencia y cuantización documentada hace recomendable una evaluación propia antes de desplegarlo en entornos reales.
- Especificidad de dominio: su rendimiento fuera de entornos de videojuego no está caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling
- Paper (arXiv): https://arxiv.org/abs/2610.28698
- Daily Paper: https://huggingface.co/papers/2610.28698
- GitHub: https://github.com/THUSI-Lab/GameScaling
- Página del proyecto: https://gamescaling.github.io/
- Variantes: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1, https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3, https://huggingface.co/THUSI-Lab/GameScaling-2B-S1, https://huggingface.co/THUSI-Lab/GameScaling-2B-S3, https://huggingface.co/THUSI-Lab/GameScaling-9B-S1, https://huggingface.co/THUSI-Lab/GameScaling-9B-S3, https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
- Referencias adicionales citadas en los tags: arxiv:2611.30771, arxiv:2605.09965, arxiv:2611.18397
