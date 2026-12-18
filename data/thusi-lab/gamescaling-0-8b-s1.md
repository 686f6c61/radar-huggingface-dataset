# THUSI-Lab/GameScaling-0.8B-S1

## Resumen

GameScaling-0.8B-S1 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab (colaboración de miHoYo Honkai AI R&D Team, Universidad de Tsinghua, Universidad de la Academia China de Ciencias, Universidad de Hong Kong, NUS y Universidad de Pekín) presentado en el artículo ICLR 2027 "Scaling in Games: Continued Pre-Training for Embodied Agents in Diverse Virtual Worlds". Se trata de un ajuste fino (continued pre-training) del modelo base Qwen/Qwen3.5-0.8B orientado a agentes encarnados (embodied agents) que operan en entornos de videojuego mediante entradas de teclado y ratón.

El modelo resuelve el problema de dotar a agentes de control de videojuegos de una política visual-lenguaje eficiente a bajo coste computacional: con 1.107 millones de parámetros totales (etiqueta 0.8B) y un repositorio de 2,2 GB, está pensado para ejecutarse en hardware modesto mientras procesa observaciones visuales del juego y produce acciones discretas de teclado/ratón. Su relevancia actual radica en que forma parte de una familia escalada (0.8B, 2B, 9B, 27B, en variantes S1 y S3) que permite estudiar leyes de escalado en el entrenamiento continuado de agentes encarnados en mundos virtuales diversos.

La arquitectura subyacente es la de Qwen3.5 (transformer multimodal con torre de visión), adaptada mediante preentrenamiento continuado sobre datos de juegos. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5, image-text-to-text) con torre de visión |
| Parametros totales | 1.107.265.600 (etiqueta 0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas en la información) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer multimodal que acepta imágenes y texto y genera texto. Sobre esa base, THUSI-Lab aplica un preentrenamiento continuado (continued pre-training) con datos de múltiples mundos virtuales, orientado a que el modelo aprenda a mapear observaciones visuales del juego a secuencias de acciones de teclado y ratón. La model card lo etiqueta explícitamente como `embodied-agent`, `game-agent` y `keyboard-mouse`, lo que indica que la salida esperada son comandos de control de juego más que texto libre.

No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF/DPO o refuerzo específico para agentes. Tampoco se detallan innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). El artículo asociado (arXiv:2610.28698) y los repositorios enlazados contienen presumiblemente esos detalles, pero no están incluidos en los datos disponibles.

## Capacidades

- Comprensión de imágenes y texto (pipeline image-text-to-text): interpreta fotogramas o capturas de pantalla del juego.
- Generación de acciones de control de videojuego mediante teclado y ratón (etiqueta keyboard-mouse).
- Razonamiento multi-paso orientado a agentes encarnados en entornos virtuales.
- Conversación y generación de texto en inglés.
- Capacidad de seguir instrucciones de tarea en el contexto de un juego.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documenta modo de razonamiento extendido (etiquetas think) ni capacidades de audio.
- Capacidades multilingües limitadas al inglés según el campo `language`.

## Casos de uso

- Agentes de automatización de videojuegos: el modelo recibe capturas de pantalla del juego y emite acciones de teclado/ratón, permitiendo construir bots de juego o agentes de prueba con un modelo de 1,1B parámetros ejecutable en una GPU de consumo.
- Investigación en agentes encarnados: sirve como punto de partida de bajo coste para estudiar leyes de escalado comparándolo con las variantes 2B, 9B y 27B de la misma familia en entornos virtuales.
- Evaluación de políticas de control visual: al ser un modelo pequeño y de pesos abiertos, facilita la reproducibilidad de experimentos sobre control basado en visión en distintos juegos.
- Prototipado de asistentes de juego: puede integrarse en un bucle de agente que observe el estado visual y sugiera o ejecute secuencias de entrada.
- Benchmarking de modelos multimodales pequeños: útil como referencia de 0,8B en tareas de image-text-to-text para comparar con otros modelos del mismo rango.
- Educación y demos: su tamaño (2,2 GB en safetensors) permite desplegarlo en portátiles con GPU modesta para demostraciones de agentes de juego.
- Investigación en preentrenamiento continuado: el modelo y su familia sirven de base para experimentos sobre adaptación de LLM/VLM a dominios específicos (juegos) sin reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 2,2-3 GB para los pesos más overhead de la torre de visión y el KV cache; en cuantización de 8 bits, en torno a 1,2-1,5 GB; en 4 bits, alrededor de 0,7-1 GB (estimaciones basadas en 1,1B parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100, H100 son suficientes; el modelo cabe holgadamente en GPUs de consumo.
- Cabe en consumer GPU: sí, en la mayoría de GPUs de consumo modernas (RTX 30/40 series, incluso GPUs integradas con suficiente memoria compartida en cuantización).
- Opciones de despliegue: transformers (librería declarada), servidores compatibles con la API de endpoints de Hugging Face (`endpoints_compatible`); no se confirman soportes de vLLM, llama.cpp, Ollama o TGI en la información disponible, aunque al ser safetensors de transformers son plausibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameScaling-0.8B-S1 | 1,107B | No disponible | Image-text-to-text (agente de juego) | Apache 2.0 | Hugging Face (THUSI-Lab) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | No disponible | Image-text-to-text | Apache 2.0 (según base) | Hugging Face |
| GameScaling-2B-S1 | ~2B | No disponible | Image-text-to-text (agente de juego) | Apache 2.0 | Hugging Face (THUSI-Lab) |
| GameScaling-0.8B-S3 | ~0,8B | No disponible | Image-text-to-text (agente de juego) | Apache 2.0 | Hugging Face (THUSI-Lab) |

La comparativa se limita a la propia familia GameScaling y al modelo base Qwen3.5-0.8B, ya que no se han proporcionado datos de benchmarks ni de otros modelos comparables de agentes de juego multimodales. Las variantes S1 y S3 difieren presumiblemente en la etapa o configuración de entrenamiento (no detallado en la información disponible).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3.5 y entrenarse en juegos, puede heredar sesgos del modelo base y de los datos de juego.
- Riesgo de alucinación: presente como en cualquier LLM/VLM; en el contexto de agentes de juego puede traducirse en acciones inválidas o no alineadas con el estado real del juego.
- Limitaciones de contexto o idioma: solo inglés declarado; la longitud de contexto no está especificada, lo que dificulta planificar tareas de largo horizonte.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datos de juego y del modelo base Qwen3.5-0.8B.
- Caveats para producción: es un modelo de investigación (ICLR 2027) orientado a agentes encarnados; no se han publicado benchmarks, latencias ni garantías de robustez en entornos reales. El tamaño del repositorio (2,2 GB) y la falta de cuantizaciones oficiales pueden requerir trabajo adicional para despliegue optimizado.
- El modelo está especializado en control de juegos; su uso como asistente general de texto o visión puede degradarse respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1
- Artículo principal (arXiv): https://arxiv.org/abs/2610.28698
- Daily Paper en Hugging Face: https://huggingface.co/papers/2610.28698
- Repositorio GitHub: https://github.com/THUSI-Lab/GameScaling
- Página del proyecto: https://gamescaling.github.io
- Variantes de la familia: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3, https://huggingface.co/THUSI-Lab/GameScaling-2B-S1, https://huggingface.co/THUSI-Lab/GameScaling-2B-S3, https://huggingface.co/THUSI-Lab/GameScaling-9B-S1, https://huggingface.co/THUSI-Lab/GameScaling-9B-S3, https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Referencias adicionales citadas en los tags: arXiv:2611.30771, arXiv:2605.09965, arXiv:2611.18397 (no se dispone de sus URLs completas en la información proporcionada).
