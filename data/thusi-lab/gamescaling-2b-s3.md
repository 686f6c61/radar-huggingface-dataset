# THUSI-Lab/GameScaling-2B-S3

## Resumen

GameScaling-2B-S3 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab en colaboración con el equipo de I+D de miHoYo (Honkai AI), la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. Se trata de un fine-tuning por preentrenamiento continuado (continued pre-training) del modelo base Qwen/Qwen3.5-2B, orientado a la operación de agentes encarnados (embodied agents) en entornos de videojuego mediante control de teclado y ratón.

El modelo forma parte de la familia GameScaling, que incluye variantes de 0,8B, 2B, 9B y 27B en dos etapas de entrenamiento (S1 y S3). La variante S3 corresponde a la etapa de preentrenamiento continuado más avanzada de la familia. Con 2.721.801.024 parámetros reales (según safetensors) y un repositorio de 5,5 GB, el modelo está pensado para interpretar observaciones visuales del juego y emitir acciones de control de bajo nivel.

La relevancia actual del modelo reside en su enfoque: en lugar de entrenar un agente específico para un único título, se aplica preentrenamiento continuado sobre datos de múltiples mundos virtuales diversos, buscando generalización entre juegos. La licencia Apache 2.0 y su tamaño contenido lo hacen accesible para investigación y despliegue en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-2B |
| Parámetros totales | 2.721.801.024 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal capaz de procesar entradas de imagen y texto. Sobre esa base se aplica un proceso de preentrenamiento continuado (continued pre-training) con datos de interacción en videojuegos, orientado a la toma de decisiones de agentes encarnados que operan mediante teclado y ratón. La ficha del autor etiqueta el modelo con las categorías gamescaling, game-agent, embodied-agent, keyboard-mouse y continued-pretraining, lo que confirma que el entrenamiento se centró en secuencias de observación visual y acciones de control.

El proyecto se enmarca en el trabajo "Scaling in Games: Continued Pre-Training for Embodied Agents in Diverse Virtual Worlds", con número de arXiv 2610.28698. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO. La variante S3 corresponde a una etapa de entrenamiento posterior dentro de la familia, aunque los detalles del pipeline entre S1 y S3 no están disponibles en la información proporcionada.

## Capacidades

- Comprensión de imágenes y texto (pipeline image-text-to-text): interpreta fotogramas u observaciones visuales del entorno del juego.
- Generación de acciones de control de teclado y ratón para agentes encarnados en entornos virtuales.
- Razonamiento orientado a la interacción multi-paso dentro de videojuegos.
- Preentrenamiento continuado sobre múltiples mundos virtuales, con el objetivo de generalización entre títulos.
- Capacidad conversacional (etiqueta conversational en los tags del modelo).
- Soporte multilingüe limitado al inglés según la model card.
- No se dispone de información sobre tool calling, function calling ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Investigación en agentes encarnados: servir como base para experimentos de aprendizaje por refuerzo o imitación en entornos de videojuego, aprovechando que ya ha sido preentrenado con datos de interacción real.
- Automatización de pruebas de jugabilidad: un agente basado en este modelo puede ejecutar partidas controladas para detectar bugs de colisión, bloqueos de progresión o comportamientos anómalos en fases de QA.
- Generación de datos sintéticos de interacción: usar el modelo para producir trayectorias de acciones etiquetadas que alimenten otros entrenamientos, dado su conocimiento previo de control teclado-ratón.
- Estudio de generalización entre juegos: evaluar la transferencia de políticas entre títulos distintos gracias al preentrenamiento continuado sobre múltiples mundos virtuales.
- Prototipado de asistentes in-game: construir un asistente que observe la pantalla y sugiera o ejecute acciones al jugador en tiempo real.
- Benchmarking de agentes multimodales: emplear la variante 2B-S3 como referencia de tamaño medio dentro de la familia GameScaling para comparar con las variantes 0,8B, 9B y 27B.
- Docencia y demostraciones: su tamaño contenido y licencia permisiva permiten desplegarlo en laboratorios académicos para ilustrar pipelines de agentes multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): en torno a 5,5 GB solo para pesos, más memoria para el codificador visual y el contexto.
- En cuantización de 8 bits: aproximadamente 3 GB de pesos; en 4 bits: aproximadamente 1,5-2 GB, aunque los tipos de cuantización no están documentados oficialmente.
- GPU recomendadas: A100 o H100 para entrenamiento o inferencia de alto throughput; RTX 4090, RTX 4080 o RTX 3090 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB de VRAM o más, especialmente en cuantizaciones de 8 o 4 bits.
- Opciones de despliegue: transformers (librería indicada en la model card); vLLM, TGI, llama.cpp u Ollama no están confirmados para esta arquitectura en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| GameScaling-2B-S3 | 2,72B | no disponible | Agente encarnado en videojuegos | Apache 2.0 |
| GameScaling-2B-S1 | no disponible | no disponible | Etapa previa de la misma familia | Apache 2.0 |
| GameScaling-0.8B-S3 | no disponible | no disponible | Variante reducida de la familia | Apache 2.0 |
| Qwen/Qwen3.5-2B | ~2B | no disponible | Modelo base multimodal generalista | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés según la model card; su uso en castellano no está garantizado.
- Al ser un modelo especializado en agentes de videojuego, su rendimiento en tareas generales de texto puede degradarse respecto al modelo base Qwen3.5-2B.
- Riesgo de alucinación en la interpretación de observaciones visuales y en la generación de secuencias de acciones no válidas para el juego.
- No se documentan sesgos específicos, pero al entrenarse sobre videojuegos concretos puede heredar sesgos de esos entornos y de las políticas de los jugadores humanos usados como referencia.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B y de los datos de juego utilizados.
- No se especifican la longitud de contexto ni el soporte de tool calling, lo que limita su integración en pipelines de agentes generales sin validación previa.
- El repositorio ocupa 5,5 GB, por lo que el despliegue en entornos con almacenamiento limitado requiere planificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-2B-S3
- Paper en arXiv: https://arxiv.org/abs/2610.28698
- Daily Paper en Hugging Face: https://huggingface.co/papers/2610.28698
- Repositorio GitHub: https://github.com/THUSI-Lab/GameScaling
- Página del proyecto: https://gamescaling.github.io
- Variante 0.8B-S1: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1
- Variante 0.8B-S3: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3
- Variante 2B-S1: https://huggingface.co/THUSI-Lab/GameScaling-2B-S1
- Variante 9B-S1: https://huggingface.co/THUSI-Lab/GameScaling-9B-S1
- Variante 9B-S3: https://huggingface.co/THUSI-Lab/GameScaling-9B-S3
- Variante 27B-S1: https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
