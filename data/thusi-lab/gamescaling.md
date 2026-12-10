# THUSI-Lab/GameScaling

## Resumen

GameScaling es una familia de modelos de lenguaje y vision-lenguaje desarrollada por el equipo de I+D de Honkai AI de miHoYo en colaboración con la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias (UCAS), la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. El modelo está diseñado específicamente como agente encarnado (embodied agent) para operar en entornos de videojuegos mediante entradas de teclado y ratón, combinando percepción visual con razonamiento de acciones a nivel de píxel y control.

La familia se construye mediante continued pre-training sobre la serie Qwen3.5 (0.8B, 2B, 9B y 27B), e incluye múltiples variantes identificadas como S1 y S3, que probablemente corresponden a distintas etapas o escalas de entrenamiento. El modelo se distribuye bajo licencia Apache 2.0 y está etiquetado como `image-text-to-text`, lo que confirma su naturaleza multimodal. El repositorio principal ocupa 162,4 GB, lo que sugiere que aloja los pesos de varias de las variantes de la familia en un único espacio.

La relevancia del modelo radica en su enfoque: en lugar de entrenar agentes específicos para un único juego, GameScaling apuesta por el escalado del pre-entrenamiento continuado sobre datos de múltiples mundos virtuales diversos, buscando generalización entre juegos. El modelo está orientado a la investigación en agentes encarnados y solo declara soporte para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5 |
| Parámetros totales | Familia con variantes de 0,8B, 2B, 9B y 27B |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

GameScaling parte de los modelos Qwen3.5 (0.8B, 2B, 9B y 27B) y aplica continued pre-training sobre datos de interacción en videojuegos, con entradas multimodales (imagen y texto) y salidas orientadas a acciones de teclado y ratón. La arquitectura es, por tanto, la de un transformer multimodal de la familia Qwen3.5, adaptado a la tarea de agente encarnado. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset, más allá de que abarca "diversos mundos virtuales".

El trabajo se enmarca en una línea de investigación que estudia el escalado del pre-entrenamiento continuado como vía para obtener agentes generalistas en entornos interactivos. Las variantes S1 y S3 sugieren etapas incrementales de entrenamiento (posiblemente "stage 1" y "stage 3"), aunque la información proporcionada no especifica la diferencia exacta entre ellas. No se indica si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Percepción visual de la pantalla del juego y generación de acciones de teclado y ratón.
- Razonamiento multimodal imagen-texto para la toma de decisiones en entornos interactivos.
- Ejecución de tareas de agente encarnado de múltiples pasos en mundos virtuales.
- Comprensión de instrucciones en lenguaje natural para guiar el comportamiento del agente.
- Adaptación a distintos videojuegos gracias al pre-entrenamiento continuado sobre datos diversos.
- Capacidades de generación de texto y razonamiento heredadas del modelo base Qwen3.5.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Investigación en agentes encarnados: el modelo sirve como base para estudiar generalización entre juegos y transferencia de políticas de control visual-a-acción en entornos simulados.
- Automatización de pruebas de videojuegos (QA): un agente basado en GameScaling puede ejecutar secuencias de acciones repetitivas y detectar fallos de comportamiento en builds de desarrollo.
- Benchmarking de agentes en mundos virtuales: permite evaluar de forma estandarizada la capacidad de un modelo de operar mediante teclado y ratón en distintos títulos.
- Generación de demostraciones sintéticas: el modelo puede producir trayectorias de juego que sirvan como datos de entrenamiento para otros agentes o para análisis de comportamiento.
- Asistencia a jugadores e investigación de UX: analizar cómo un agente interpreta la interfaz visual y reacciona ante estímulos del juego para estudiar diseño de interacción.
- Prototipado de NPCs controlados por modelos: integración en entornos de simulación para probar comportamientos autónomos guiados por instrucciones en lenguaje natural.
- Educación e investigación académica: base para experimentos de escalado de pre-entrenamiento continuado en dominios interactivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, según tamaño y cuantización):
  - 0,8B: ~2 GB en FP16; ~1 GB en cuantización de 4 bits.
  - 2B: ~4-5 GB en FP16; ~2 GB en 4 bits.
  - 9B: ~18-20 GB en FP16; ~6-7 GB en 4 bits.
  - 27B: ~54-56 GB en FP16; ~16-18 GB en 4 bits.
- GPU recomendadas: A100 (40/80 GB) o H100 para las variantes de 9B y 27B en precisión completa; RTX 4090 (24 GB) suficiente para 9B en FP16 y para 27B en cuantización de 4 bits.
- Cabe en GPU de consumo: sí, las variantes de 0,8B y 2B caben en cualquier GPU moderna; la de 9B cabe en RTX 4090/3090; la de 27B requiere cuantización para GPUs de 24 GB.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Enfoque |
|---|---|---|---|---|---|
| GameScaling | 0,8B / 2B / 9B / 27B | No disponible | Imagen-texto | Apache 2.0 | Agente encarnado en videojuegos |
| Qwen3.5 (base) | 0,8B / 2B / 9B / 27B | No disponible | Texto / multimodal según variante | Apache 2.0 (según variante) | Modelo generalista |
| Alternativas de agente encarnado | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo solo declara soporte para inglés, lo que limita su uso en entornos en castellano u otros idiomas.
- Al ser un modelo orientado a agentes en videojuegos, su rendimiento fuera de ese dominio (tareas de texto general, código, matemáticas) puede degradarse respecto al Qwen3.5 original.
- Riesgo de alucinación inherente a los modelos generativos, especialmente al predecir acciones en estados visuales no vistos durante el entrenamiento.
- No se detalla la composición del dataset de entrenamiento, por lo que no se pueden evaluar sesgos específicos ni la cobertura de géneros de juego.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia de los modelos base Qwen3.5 subyacentes y de los datos de juego utilizados.
- Las variantes S1 y S3 no están documentadas en detalle; se desconoce cuál es la recomendada para producción.
- El tamaño del repositorio (162,4 GB) implica requisitos de almacenamiento considerables si se descarga la familia completa.
- No se confirma compatibilidad con motores de inferencia de alto rendimiento (vLLM, TGI), lo que puede limitar el despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling
- Paper (arXiv): https://arxiv.org/abs/2610.28698
- Daily Paper: https://huggingface.co/papers/2610.28698
- GitHub: https://github.com/THUSI-Lab/GameScaling
- Página del proyecto: https://gamescaling.github.io/
- Variantes: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1, https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3, https://huggingface.co/THUSI-Lab/GameScaling-2B-S1, https://huggingface.co/THUSI-Lab/GameScaling-2B-S3, https://huggingface.co/THUSI-Lab/GameScaling-9B-S1, https://huggingface.co/THUSI-Lab/GameScaling-9B-S3, https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
