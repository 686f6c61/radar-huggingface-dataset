# THUSI-Lab/GameScaling-27B-S1

## Resumen

GameScaling-27B-S1 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab en colaboración con el equipo de I+D de IA de Honkai de miHoYo, la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. Se trata de un ajuste fino (finetune) sobre Qwen/Qwen3.5-27B, con 27.356.728.560 parámetros, orientado específicamente a agentes encarnados (embodied agents) que operan en entornos de videojuego mediante control de teclado y ratón.

El modelo forma parte de la familia GameScaling, que incluye variantes de 0.8B, 2B, 9B y 27B en configuraciones S1 y S3. El objetivo del proyecto es demostrar que el preentrenamiento continuado (continued pre-training) sobre datos de interacción en múltiples mundos virtuales mejora las capacidades de los agentes encarnados. Este modelo resuelve el problema de dotar a un LLM/VLM generalista de la capacidad de percibir la pantalla del juego y traducir esa percepción en acciones concretas de teclado y ratón.

La relevancia actual radica en que los videojuegos constituyen un banco de pruebas controlado y reproducible para agentes encarnados, y este modelo se publica con licencia Apache 2.0, lo que facilita su uso comercial e investigación. El modelo está pensado para el idioma inglés y usa la librería transformers con pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basado en Qwen3.5 |
| Parametros totales | 27.356.728.560 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se construye mediante ajuste fino sobre Qwen/Qwen3.5-27B, un modelo multimodal que procesa entradas de imagen y texto. La arquitectura subyacente es un transformer con capacidad de visión, adaptado aquí para el pipeline image-text-to-text. El entrenamiento se enmarca en la estrategia de "continued pre-training" del proyecto GameScaling, descrita en el paper arXiv:2610.28698, que busca escalar las capacidades de agentes encarnados mediante exposición a datos de interacción en diversos mundos virtuales.

Los datos de entrenamiento proceden de interacciones en videojuegos con control de teclado y ratón, según indican las etiquetas del modelo (game-agent, keyboard-mouse, embodied-agent). No se especifica en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es el uso de datos de juego a gran escala para dotar al modelo de habilidades de percepción visual y acción motora en entornos virtuales.

## Capacidades

- Percepción visual de la pantalla del juego mediante entrada image-text-to-text.
- Generación de acciones de teclado y ratón para control de agentes en videojuegos.
- Razonamiento multimodal combinando observaciones visuales con instrucciones en lenguaje natural.
- Comportamiento de agente encarnado en múltiples mundos virtuales (embodied-agent).
- Conversación multi-turno (etiqueta conversational).
- Capacidades de preentrenamiento continuado para adaptación a dominios de juego.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: parcial, orientado a bucles de percepción-acción en juegos.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (thinking mode, audio): no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas de videojuegos: el modelo puede percibir la pantalla y generar secuencias de teclado y ratón para recorrer niveles de forma automatizada, lo que permite a los estudios detectar bugs de forma reproducible sin intervención manual.
- Agentes de juego autónomos: integrado en un bucle de percepción-acción, el modelo puede controlar un personaje en entornos virtuales, adecuado por su entrenamiento específico en datos de juego con teclado y ratón.
- Investigación en agentes encarnados: sirve como banco de pruebas para estudiar la transferencia de habilidades entre distintos mundos virtuales, gracias a su preentrenamiento continuado en múltiples juegos.
- Generación de demostraciones sintéticas: el modelo puede producir trayectorias de juego que se usen como datos de entrenamiento para modelos más pequeños de la familia GameScaling (0.8B, 2B, 9B).
- Evaluación de robustez visual: al procesar imágenes de pantalla, permite estudiar cómo varía el rendimiento del agente ante cambios de resolución, iluminación o interfaz.
- Asistencia a jugadores: podría emplearse para generar guías o sugerencias de acción basadas en la observación de la pantalla, aprovechando su naturaleza conversacional y multimodal.
- Prototipado de NPCs controlados por IA: el modelo puede gestionar la lógica de comportamiento de personajes no jugadores en entornos virtuales, respondiendo a estímulos visuales del juego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27.356 millones de parámetros, en precisión BF16 se requieren aproximadamente 54,7 GB de VRAM (tamaño del repo: 54,7 GB); en cuantización de 8 bits, alrededor de 28 GB; en 4 bits, alrededor de 15-16 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100 80 GB, H100 80 GB para precisión completa; A100 40 GB o L40S para 8 bits.
- Cabe en GPU de consumo: en cuantizaciones de 4 bits podría caber en RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque no se confirma soporte oficial de cuantización.
- Opciones de despliegue: transformers (librería indicada); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| GameScaling-27B-S1 | 27,36B | No disponible | Apache 2.0 | Agente de juego multimodal |
| Qwen/Qwen3.5-27B (base) | 27B (aprox.) | No disponible | No disponible | LLM/VLM generalista |
| GameScaling-9B-S1 | 9B (aprox.) | No disponible | Apache 2.0 | Agente de juego multimodal |
| GameScaling-0.8B-S1 | 0,8B (aprox.) | No disponible | Apache 2.0 | Agente de juego multimodal |

La comparativa con modelos de otras familias orientados a agentes de juego no está disponible en la información proporcionada. Dentro de la propia familia GameScaling, la variante 27B-S1 es la de mayor tamaño, lo que la hace adecuada para tareas que requieren mayor capacidad de razonamiento, a costa de mayores requisitos de hardware.

## Limitaciones y advertencias

- El modelo solo declara soporte para inglés, lo que limita su uso en entornos en castellano sin adaptación adicional.
- Al ser un ajuste fino especializado en juegos, su rendimiento en tareas generales de lenguaje puede degradarse respecto al modelo base Qwen3.5-27B.
- Riesgo de alucinación en la interpretación de la pantalla y en la generación de acciones, especialmente ante interfaces no vistas durante el entrenamiento.
- No se especifican sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-27B, cuya licencia no se detalla en la información proporcionada.
- El tamaño del modelo (27B) exige hardware de gama alta para inferencia en precisión completa.
- No se confirma soporte de cuantización ni de frameworks de despliegue optimizados, lo que puede complicar su puesta en producción.
- La longitud de contexto no está documentada, lo que impide planificar su uso en conversaciones o episodios de juego prolongados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
- Paper (arXiv): https://arxiv.org/abs/2610.28698
- Repositorio GitHub: https://github.com/THUSI-Lab/GameScaling
- Página del proyecto: https://gamescaling.github.io
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Variante 0.8B-S1: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1
- Variante 0.8B-S3: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3
- Variante 2B-S1: https://huggingface.co/THUSI-Lab/GameScaling-2B-S1
- Variante 2B-S3: https://huggingface.co/THUSI-Lab/GameScaling-2B-S3
- Variante 9B-S1: https://huggingface.co/THUSI-Lab/GameScaling-9B-S1
- Variante 9B-S3: https://huggingface.co/THUSI-Lab/GameScaling-9B-S3
