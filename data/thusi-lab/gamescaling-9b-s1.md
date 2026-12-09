# THUSI-Lab/GameScaling-9B-S1

## Resumen

GameScaling-9B-S1 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab en colaboración con el equipo de I+D de Honkai AI de miHoYo, la Universidad de Tsinghua, la Universidad de la Academia China de las Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. Se trata de un ajuste fino por preentrenamiento continuado (continued pre-training) sobre el modelo base Qwen/Qwen3.5-9B, orientado específicamente a la operación de agentes encarnados (embodied agents) en entornos de videojuego mediante control de teclado y ratón.

El modelo resuelve el problema de la transferencia de agentes de IA a mundos virtuales diversos: en lugar de entrenar un agente por juego, GameScaling propone un preentrenamiento continuado sobre trayectorias multimodales (capturas de pantalla más acciones de teclado y ratón) que dota al modelo de una política generalista capaz de operar en distintos títulos. Con 9.409.813.744 parámetros reales según los pesos en safetensors y un repositorio de 18,8 GB, se posiciona como la variante intermedia de la familia GameScaling, que también incluye versiones de 0,8B, 2B y 27B en configuraciones S1 y S3.

La relevancia actual del modelo radica en su enfoque: aplicar las técnicas de escalado de modelos fundacionales al dominio de los agentes de juego, un área donde los enfoques previos dependían en gran medida de APIs propietarias o de ingeniería específica por título. Su licencia Apache 2.0 y su compatibilidad con endpoints de Hugging Face lo hacen directamente desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5; detalles internos de la arquitectura no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con capacidad de procesamiento de imagen y texto, y se somete a un preentrenamiento continuado sobre datos de interacción en videojuegos. La model card describe el proceso como "continued pre-training for embodied agents in diverse virtual worlds", es decir, el modelo aprende políticas de acción (pulsaciones de teclado y movimientos de ratón) condicionadas por observaciones visuales del estado del juego. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovación principal es metodológica: demostrar que el escalado de parámetros y de datos de preentrenamiento continuado mejora la generalización de agentes encarnados entre distintos títulos, en lugar de especializar un modelo por juego. La familia se organiza en dos configuraciones, S1 y S3, presumiblemente correspondientes a distintas etapas o volúmenes de preentrenamiento continuado, aunque la información proporcionada no detalla la diferencia técnica entre ambas.

## Capacidades

- Percepción visual de entornos de juego a partir de capturas de pantalla (pipeline image-text-to-text).
- Generación de acciones de control de teclado y ratón para agentes encarnados.
- Razonamiento multimodal sobre el estado del juego para decidir la siguiente acción.
- Operación como agente de juego multi-paso en títulos diversos gracias al preentrenamiento continuado.
- Comprensión y generación de texto conversacional heredada del modelo base Qwen3.5-9B.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas de jugabilidad (QA): el modelo puede actuar como jugador sintético que recorre menús, combates y misiones para detectar bloqueos o regresiones, reduciendo la necesidad de testers manuales en cada build.
- Agentes de asistencia en vivo para jugadores: integrado en un pipeline que captura la pantalla y genera sugerencias de acción, el modelo puede guiar a usuarios noveles en títulos con mecánicas complejas.
- Investigación en agentes encarnados: sirve como punto de partida para estudiar transferencia entre juegos y comparar el efecto del escalado de parámetros en políticas de control.
- Generación de demostraciones sintéticas: las trayectorias generadas por el modelo pueden emplearse como datos de entrenamiento para modelos más pequeños de la propia familia (0,8B o 2B).
- Moderación y análisis de partidas: el modelo puede describir y clasificar secuencias de acciones a partir de capturas, útil para detectar comportamientos anómalos o trampas.
- Prototipado de NPCs controlados por modelo: en desarrollo de juegos, permite experimentar con personajes no jugadores que reaccionan visualmente al entorno sin programar una IA específica por título.
- Benchmarking de infraestructura multimodal: su tamaño de 9B y su naturaleza image-text lo convierten en una carga de trabajo realista para validar despliegues de vLLM o TGI con entradas visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16): aproximadamente 19-20 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 10-11 GB; en 4 bits, aproximadamente 6-7 GB, aunque los tipos de cuantización oficiales no están confirmados.
- GPU recomendadas para producción: A100 40/80 GB, H100, L40S o A10G para despliegues con concurrencia.
- GPU de consumo: cabe en RTX 3090, RTX 4090 y RTX 5090 en bf16; en GPUs de 16 GB (RTX 4080, 4060 Ti 16GB) requeriría cuantización.
- Opciones de despliegue: transformers de forma nativa; vLLM y TGI para servido con throughput; llama.cpp u Ollama si se generan cuantizaciones GGUF, no confirmadas oficialmente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| GameScaling-9B-S1 | 9,4B | no disponible | imagen-texto | Apache 2.0 | Agente de juego por preentrenamiento continuado |
| GameScaling-2B-S1 | ~2B | no disponible | imagen-texto | Apache 2.0 | Variante pequena de la misma familia |
| GameScaling-27B-S1 | ~27B | no disponible | imagen-texto | Apache 2.0 | Variante grande de la misma familia |
| Qwen/Qwen3.5-9B | ~9B | no disponible | imagen-texto | no disponible | Modelo base del que deriva |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo con modelos de otros laboratorios orientados a agentes de juego.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Al ser un ajuste por preentrenamiento continuado sobre un modelo conversacional, puede degradar capacidades generales de texto respecto al Qwen3.5-9B original.
- Riesgo de alucinación en la descripción de estados de juego y en la planificación de acciones, especialmente en títulos no vistos durante el entrenamiento.
- No se documentan sesgos específicos, pero al entrenarse sobre trayectorias de juego puede heredar sesgos de los títulos y estilos de juego presentes en el dataset.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B debe verificarse por separado para confirmar compatibilidad.
- No hay información pública sobre la longitud de contexto efectiva, lo que dificulta planificar tareas que requieran memoria de partida prolongada.
- El repositorio es relativamente reciente (creado en octubre de 2026) y con pocas descargas (346), por lo que la comunidad y el soporte son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-9B-S1
- Paper (arXiv): https://arxiv.org/abs/2610.28698
- Repositorio GitHub: https://github.com/THUSI-Lab/GameScaling
- Página del proyecto: https://gamescaling.github.io
- Variante 0.8B-S1: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1
- Variante 0.8B-S3: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3
- Variante 2B-S1: https://huggingface.co/THUSI-Lab/GameScaling-2B-S1
- Variante 2B-S3: https://huggingface.co/THUSI-Lab/GameScaling-2B-S3
- Variante 9B-S3: https://huggingface.co/THUSI-Lab/GameScaling-9B-S3
- Variante 27B-S1: https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
