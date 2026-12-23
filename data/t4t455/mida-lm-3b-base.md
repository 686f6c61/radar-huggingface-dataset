# t4t455/Mida-LM-3B-Base

## Resumen

Mida-LM-3B-Base es un checkpoint de un modelo de lenguaje de 3.085.938.688 parámetros (aproximadamente 3,1B) desarrollado por el usuario t4t455 bajo el proyecto Mida Models & AI. Se trata de un modelo base inicializado desde los pesos de Qwen2.5-3B-Instruct (Apache-2.0) y concebido como el nodo de arranque de una red de entrenamiento descentralizado denominada Mida LM Swarm, que utiliza el algoritmo DiLoCo (Distributed Low-Communication) con coordinación sin servidor directamente sobre el repositorio de Hugging Face.

El modelo está orientado a generación de texto y conversación en ruso, con un carácter de personaje ("Mida") codificado en los datos de entrenamiento y no en el prompt de sistema. Su relevancia radica en la propuesta técnica: los pesos se actualizan mediante agregación de deltas int8 enviadas por nodos voluntarios, con un buffer de momento externo (Nesterov, mu=0.9), lo que permite entrenamiento colaborativo sin infraestructura centralizada. En el momento de la ficha, el modelo se encuentra en la fase Round 0 (bootstrap) y la red espera sus primeros workers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 (~3,1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; deltas del swarm en int8) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards `model-0000X-of-00002.safetensors`, ~7,4 GB de repo) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct, un transformer decoder-only de ~3,1B parámetros, del que se heredan los pesos iniciales. El entrenamiento se realiza de forma descentralizada mediante DiLoCo: cada nodo descarga los pesos actuales, entrena su porción sobre el dataset t4t455/Mida-Personality-Dataset, y publica una delta comprimida a int8 por tensor en la cola `deltas/` del repositorio. Cuando se acumulan suficientes deltas, cualquier nodo puede agregarlas y publicar un nuevo checkpoint, actualizando `checkpoint.json` con el número de ronda e historial de agregaciones.

El estado del optimizador externo se mantiene en `momentum.safetensors` (Nesterov, mu=0.9), lo que permite que la agregación sea coherente entre rondas sin comunicación frecuente. El dataset de personalidad incluye diálogos ancla y aproximadamente 37.000 pares de preguntas y respuestas profesionales adaptados, según la model card. No se detalla el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO adicionales más allá del SFT indicado en las etiquetas.

## Capacidades

- Generación de texto y conversación en ruso.
- Adopción de un personaje ("Mida") definido por los datos de entrenamiento, no por el prompt de sistema.
- Aprendizaje federado/descentralizado: el propio modelo actúa como nodo entrenable mediante el worker `mida_worker.py`.
- Soporte de SFT sobre el dataset de personalidad del proyecto.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Entrenamiento colaborativo descentralizado: investigadores pueden ejecutar `mida_worker.py` en una GPU de 16 GB o más (por ejemplo, una T4 de Colab) para contribuir deltas al swarm y participar en la agregación de checkpoints sin infraestructura central.
- Prototipado de chatbots en ruso con personalidad fija: el carácter está embebido en los datos, lo que simplifica el despliegue de un asistente conversacional con identidad consistente sin necesidad de un system prompt elaborado.
- Investigación sobre DiLoCo y optimización distribuida: el repositorio expone el buffer de momento, el historial de rondas y la cola de deltas, lo que lo convierte en un banco de pruebas reproducible para estudiar agregación de gradientes comprimidos a int8.
- Evaluación de checkpoints intermedios: al publicarse nuevos checkpoints tras cada agregación, se pueden comparar rondas para medir el efecto del entrenamiento descentralizado sobre la calidad conversacional.
- Generación de texto en ruso para tareas generales de escritura y Q&A, aprovechando los ~37k pares profesionales del dataset de personalidad.
- Base para fine-tuning posterior: al ser un modelo "Base" con licencia Apache-2.0, puede servir como punto de partida para ajustes específicos en ruso sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño (~3,1B parámetros) y formato safetensors, el repo ocupa 7,4 GB, lo que sugiere pesos en fp16/bf16 y un requisito de VRAM en torno a 7-8 GB para inferencia en precisión completa.
- VRAM para entrenamiento (worker del swarm): la model card indica GPU ≥16 GB VRAM (T4 de Colab "en el límite", 24 GB "cómodo"); CPU no es viable para un modelo de 3B.
- RAM del sistema: ≥16 GB.
- GPU recomendadas: T4 (16 GB, mínimo), GPUs de 24 GB o más para comodidad; no se especifican A100/H100/RTX 4090, aunque por tamaño encajaría en una RTX 4090 (24 GB).
- Opciones de despliegue: librería `transformers` (etiqueta de la librería en el Hub); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Protección frente a OOM: el worker reduce el batch automáticamente y realiza deltas y agregación de forma streaming por tensores para ahorrar RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mida-LM-3B-Base | ~3,1B | No disponible | Apache-2.0 | Hugging Face (repo t4t455/Mida-LM-3B-Base) |
| Qwen2.5-3B-Instruct (modelo origen) | ~3,1B | No disponible en esta ficha | Apache-2.0 | Hugging Face (Qwen) |
| Alternativas de ~3B en ruso | No disponible | No disponible | No disponible | No disponible |

El único comparable directo identificable a partir de la información proporcionada es Qwen2.5-3B-Instruct, del que Mida-LM-3B-Base hereda los pesos iniciales y la licencia. No se dispone de datos de benchmarks ni de otras alternativas comparables en la información disponible.

## Limitaciones y advertencias

- Modelo en fase Round 0 (bootstrap): la red aún espera sus primeros workers y no hay evidencia de rondas de entrenamiento completadas.
- Solo soporta ruso según los metadatos; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación no evaluado: no hay benchmarks publicados.
- Longitud de contexto no especificada en la información disponible.
- El carácter del personaje está fijado en los datos de entrenamiento, lo que puede dificultar su modificación mediante prompting.
- El entrenamiento descentralizado implica que la calidad de los checkpoints depende de la contribución de nodos voluntarios y de la agregación de deltas int8, con posibles pérdidas de precisión.
- Aunque la licencia es Apache-2.0 (permisiva para uso comercial), el modelo hereda las limitaciones de Qwen2.5-3B-Instruct y no se documentan evaluaciones de seguridad.
- El repositorio se actualiza dinámicamente (pesos reescritos tras cada agregación), por lo que la reproducibilidad exacta de una versión concreta requiere fijar un commit o ronda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/t4t455/Mida-LM-3B-Base
- Dataset de personalidad: https://huggingface.co/datasets/t4t455/Mida-Personality-Dataset
- Worker del swarm: https://huggingface.co/t4t455/Mida-LM-3B-Base/resolve/main/mida_worker.py
- Requisitos del worker: https://huggingface.co/t4t455/Mida-LM-3B-Base/resolve/main/requirements.txt
- Modelo origen (Qwen2.5-3B-Instruct): no se proporciona enlace en la información disponible.
