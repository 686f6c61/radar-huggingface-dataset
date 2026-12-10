# zhiyuanhucs/spider-llava019-qwen3.5-9b-128k

## Resumen

spider-llava019-qwen3.5-9b-128k es un ajuste fino de parámetros completos (full-parameter SFT) del modelo base Qwen/Qwen3.5-9B, publicado por el usuario zhiyuanhucs en Hugging Face. El autor lo describe como un "checkpoint de clonación de comportamiento" (behavior-cloning SFT), es decir, un entrenamiento supervisado orientado a imitar el comportamiento de un sistema generador de datos, en este caso una combinación de "Spider passes=3.0" y "LLaVA 0.19". El resultado es un modelo multimodal de tipo image-text-to-text con 9.653.104.368 parámetros y una ventana de contexto de 128K tokens, según se deduce del nombre y de la configuración de entrenamiento (sequence packing 128K).

El modelo hereda la arquitectura de Qwen3.5-9B, sobre la que se añaden tokens especiales para estructurar acciones y razonamiento: etiquetas action_start, action_end, action_sep, thought_start y thought_end. Esta estructura sugiere un uso orientado a agentes y razonamiento multi-paso con acciones explícitas, aunque la model card no detalla el formato exacto de dichas acciones.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un checkpoint intermedio (paso 1700 empaquetado de un máximo de 10315 pasos del planificador, aproximadamente 2,02 pasadas sobre el conjunto de datos) con muy poca tracción (10 descargas, 0 likes) y sin licencia ni idiomas declarados. Es útil como ejemplo de ajuste multimodal de contexto largo sobre una base Qwen3.5 y como posible punto de partida para experimentación, pero no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5-9B; detalles internos no disponibles |
| Parámetros totales | 9.653.104.368 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K tokens (según nombre del modelo y configuración de entrenamiento con sequence packing 128K) |
| Tipos de cuantización | no disponible (repo en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de aproximadamente 9,65 mil millones de parámetros, y se ajusta mediante SFT de parámetros completos con el objetivo de clonar el comportamiento de un generador de datos compuesto por "Spider passes=3.0" y "LLaVA 0.19". La ejecución de entrenamiento se identifica como `spider3_llava019_qwen35_128k_4n_20260911T120943Z`, con paralelismo de tensor TP=4, PP=1, 4 nodos, tamaño de lote global (GBS) de 128 y empaquetado de secuencias de 128K. Se menciona MTP=1, probablemente multi-token prediction con una cabeza, aunque el autor no lo desarrolla.

El checkpoint publicado corresponde al paso empaquetado 1700, con un tope del planificador de 10315 pasos; el autor aclara que TRAIN_ITERS=10315 es un límite sobre filas sin empaquetar y que los pasos empaquetados son muchos menos. Se estiman unas 2,0238 pasadas sobre el conjunto de datos (aproximadamente 840 pasos empaquetados por pasada con GBS=128 y 128K). Se añaden tokens especiales para delimitar acciones y pensamientos (action_start, action_end, action_sep, thought_start, thought_end), lo que apunta a un formato de trayectorias agente con bloques de razonamiento y ejecución. No se detalla la composición del dataset, el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text, heredado de la base Qwen3.5-9B.
- Estructuración de razonamiento y acciones mediante tokens especiales (etiquetas think y delimitadores de acción), orientada a trayectorias de agente.
- Procesamiento de contexto largo de hasta 128K tokens, útil para documentos extensos o historiales multi-turno.
- Capacidad potencial de tool calling y function calling heredada de la familia Qwen, aunque no verificada en esta model card.
- Razonamiento multi-paso y encadenamiento de acciones, inferido del esquema de tokens de acción y pensamiento.
- Capacidades multilingües: no disponibles (no declaradas).
- Modo thinking: sí, mediante etiquetas think según los tokens especiales definidos.

## Casos de uso

- Experimentación en clonación de comportamiento: el checkpoint sirve para reproducir y evaluar la metodología de SFT con datos generados por Spider y LLaVA 0.19, comparando el paso 1700 con checkpoints posteriores de la misma ejecución.
- Investigación en formatos de agente: los tokens de acción y pensamiento permiten estudiar cómo un modelo de 9B estructura planes y ejecuciones en un único flujo de tokens, útil para diseñar protocolos de agentes.
- Procesamiento de documentos largos con imagen: con 128K de contexto, puede ingerir informes escaneados, capturas de pantalla y texto asociado en una sola pasada para tareas de extracción o resumen.
- Evaluación de bases Qwen3.5 ajustadas: sirve como referencia para medir el efecto de un SFT multimodal sobre la base Qwen/Qwen3.5-9B en tareas de razonamiento visual.
- Prototipado de asistentes con memoria extendida: la ventana de 128K permite mantener conversaciones multi-turno con historial largo, aunque sin garantías de calidad por la falta de benchmarks.
- Reproducción de pipelines de entrenamiento: la configuración publicada (TP=4, 4 nodos, GBS=128, packing 128K) es útil para equipos que quieran replicar el escalado del ajuste.
- Análisis de datos sintéticos: dado que el modelo imita un generador concreto, puede emplearse para estudiar sesgos y artefactos introducidos por los datos de Spider y LLaVA 0.19.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 19,3 GB solo para pesos (9,65B × 2 bytes), más memoria para el proyector visual, caché KV y activaciones; en la práctica, 24 GB o más para secuencias cortas.
- Contexto de 128K: la caché KV crece de forma lineal con la longitud; para secuencias muy largas se recomienda al menos 80 GB (A100/H100) o técnicas de atención eficiente y offloading.
- Cuantización a 8 bits: alrededor de 10-11 GB de pesos, viable en RTX 4090 (24 GB) con contexto moderado.
- Cuantización a 4 bits: alrededor de 5-6 GB de pesos, viable en GPUs de consumo como RTX 3090/4090 o incluso 16 GB con contexto reducido, siempre que se genere una versión GGUF/AWQ (no publicada por el autor).
- GPU recomendadas: A100 80 GB o H100 para contexto completo de 128K; RTX 4090 para cuantizaciones y contextos de 8K-32K; múltiples GPUs para TP si se quiere mantener BF16 y 128K.
- Opciones de despliegue: transformers (formato nativo del repo); vLLM y TGI requerirían verificar compatibilidad con la arquitectura Qwen3.5 y los tokens especiales; llama.cpp/Ollama solo si se generan cuantizaciones GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| spider-llava019-qwen3.5-9b-128k | 9,65B | 128K | no disponible | Hugging Face (10 descargas) | Checkpoint SFT de comportamiento, sin benchmarks |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible en esta ficha | según Qwen | Hugging Face | Base oficial, sin ajuste multimodal específico |
| LLaVA-1.5 / LLaVA-NeXT 7B-13B | 7B-13B | 4K-32K típicamente | generalmente Apache 2.0 o Llama | Hugging Face | Referencia en image-text-to-text; contexto menor |
| Qwen2.5-VL-7B | ~7B | 128K (con extensiones) | Apache 2.0 (según variante) | Hugging Face | Alternativa multimodal consolidada con benchmarks públicos |

La comparación directa es difícil porque el modelo no publica licencia, idiomas ni resultados. Frente a la base Qwen3.5-9B, la diferencia es el SFT multimodal y el esquema de tokens de acción; frente a LLaVA o Qwen2.5-VL, la ventaja potencial es el contexto de 128K, pero sin evidencia de rendimiento.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial; es necesario contactar con el autor antes de cualquier despliegue en producción.
- Idiomas no declarados: se desconoce el soporte real multilingüe y la calidad en castellano.
- Checkpoint intermedio: el paso 1700 de 10315 planificados (unas 2 pasadas) sugiere un modelo no convergido; la calidad puede ser inferior a la de un checkpoint final.
- Sin benchmarks: no hay evidencia publicada de MMLU, HumanEval, GSM8K ni métricas multimodales, por lo que no se puede comparar objetivamente.
- Riesgo de alucinación: al ser un SFT de clonación de comportamiento sobre datos sintéticos, puede reproducir artefactos y errores del generador (Spider, LLaVA 0.19).
- Sesgos: no documentados; los datos de entrenamiento no se describen, lo que impide evaluar sesgos de género, raza o idioma.
- Contexto largo: aunque se anuncia 128K, no hay evaluación de degradación de calidad en longitudes extremas ni de "lost in the middle".
- Tokens especiales: requieren configuración explícita del tokenizador y del chat template; un uso incorrecto puede degradar la salida.
- Tracción mínima (10 descargas, 0 likes): no hay validación comunitaria ni informes de uso en producción.
- Tamaño del repo de 135,2 GB: implica múltiples archivos y posiblemente estados de optimizador; conviene revisar qué se descarga antes de clonar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyuanhucs/spider-llava019-qwen3.5-9b-128k
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio LLaVA (referencia del generador de datos): https://github.com/haotian-liu/LLaVA
- Spider (referencia del generador de datos): no disponible en la información proporcionada
- Paper de Qwen3.5: no disponible en la información proporcionada
