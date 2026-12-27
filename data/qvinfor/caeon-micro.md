# Qvinfor/Caeon-Micro

## Resumen

Caeon-Micro es una familia de modelos de lenguaje decoder-only de 3,05 millones de parámetros desarrollada por Qvinfor, orientada a la generación de historias cortas en inglés. El modelo se ha entrenado desde cero sobre el dataset TinyStories (roneneldan/TinyStories) utilizando un stack propio de C++ y Rust, y está pensado para ejecutarse íntegramente en CPU. Cada checkpoint cabe en un único archivo SafeTensors de 12,2 MB en FP32, incluyendo tokenizer y configuración.

La familia se distribuye en tres checkpoints con propósitos diferenciados: Story (fine-tuning supervisado con 1.000 ejemplos, contexto de 512 tokens), Instruct (6.000 ejemplos acumulados, contexto de 512 tokens) y Base (modelo de lenguaje mezclado, contexto de 1.024 tokens). La arquitectura es un transformer denso con embeddings atados, sin MoE ni mecanismos de routing o memoria externa.

Es relevante para desarrolladores e investigadores interesados en edge AI, inferencia en CPU y modelos de escala micro, donde el coste computacional y el tamaño del artefacto son las restricciones dominantes. También sirve como referencia didáctica de entrenamiento completo de un LLM desde cero con tokenizer personalizado a nivel de bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only causal con embeddings atados |
| Parametros totales | 3,05 M (feed-forward: 1.769.472 parámetros) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (Story e Instruct); 1.024 tokens (Base). El contexto incluye prompt y tokens generados |
| Tipos de cuantizacion | No disponible (los checkpoints publicados están en FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (un único archivo de 12,2 MB en FP32, con tokenizer y configuración incluidos) |

Otras especificaciones de arquitectura: 192 canales en el stream residual, 6 bloques decoder secuenciales, 6 cabezas de query, key y value de 32 canales cada una, embeddings rotatorios split-half con base 10.000, pre-RMSNorm antes de cada subcapa más una RMSNorm final (ε = 0,00001) y feed-forward SwiGLU con proyecciones 192 → 512.

## Arquitectura y entrenamiento

Caeon-Micro emplea un transformer denso decoder-only con self-attention causal, proyecciones densas estándar y embeddings atados. No utiliza PERA, routing, retrieval ni tabla de memoria externa. El motor de entrenamiento es el stack propio de Qvinfor en C++ y Rust, y el tokenizer es personalizado a nivel de bytes, implementado directamente en el decoder de referencia en Python (NumPy + SafeTensors).

El entrenamiento parte del dataset TinyStories. El checkpoint Base corresponde a un modelo de lenguaje mezclado con el menor loss de la familia (0,6088 bits por byte). Sobre esa base se aplica fine-tuning supervisado: Story con 1.000 ejemplos supervisados y Instruct con 6.000 ejemplos acumulados. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con foco específico en historias cortas infantiles y continuaciones de escenas.
- Continuación de escenas: el checkpoint Story recibe una apertura y genera una continuación coherente.
- Seguimiento de peticiones: el checkpoint Instruct interpreta solicitudes del estilo "I would like a tale starring Jim and a yellow shell" mediante el formato `request` + salto de línea + `Story:`.
- Generación condicionada por personaje y objeto: el Instruct coincidió en el nombre solicitado y la frase color-objeto en 27 de 48 respuestas.
- Experimento next-token y entrenamiento posterior: el checkpoint Base está pensado para estos usos.
- Inferencia en CPU: cada checkpoint cabe en un archivo de 12,2 MB en FP32 y se ejecuta en CPU sin dependencias pesadas (solo NumPy y SafeTensors).
- Inferencia offline una vez instaladas las dependencias.
- Parámetros de decodificación configurables: temperatura (por defecto 0,75), top-k (32), greedy con temperatura 0, semilla y límite de tokens (por defecto 192).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni otras modalidades: no consta capacidad alguna en ese sentido en la información disponible.

## Casos de uso

- Generación de cuentos infantiles en aplicaciones educativas: los checkpoints Story e Instruct producen historias cortas en inglés con vocabulario simple, adecuadas para apps de lectura temprana donde el modelo debe ejecutarse en el dispositivo del usuario (tablet, móvil o portátil sin GPU).
- Storytelling en el borde (edge AI): con 12,2 MB en FP32 y ejecución en CPU, el modelo cabe en dispositivos con restricciones severas de memoria y cómputo, como Raspberry Pi, sistemas embebidos o navegadores.
- Prototipado y docencia sobre LLM desde cero: el repositorio incluye el decoder de referencia en Python y el tokenizer de bytes, lo que permite inspeccionar el funcionamiento interno de un transformer completo sin infraestructura.
- Experimento de next-token prediction: el checkpoint Base, con contexto de 1.024 tokens y loss de 0,6088 bits por byte, sirve para explorar predicción de siguiente token sobre TinyStories.
- Punto de partida para entrenamiento continuado: Base puede usarse como inicialización para fine-tuning sobre corpus pequeños adicionales.
- Generación condicionada por personajes y objetos en juegos o actividades creativas: el Instruct permite pedir una historia protagonizada por un personaje concreto y un objeto con un color determinado.
- Evaluación comparativa de checkpoints: la model card detalla una revisión de ocho modelos con continuaciones de la misma apertura usando la misma semilla, útil como caso de estudio de evaluación reproducible en modelos micro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay tablas de MMLU, HumanEval, GSM8K ni similares). Los datos cuantitativos que sí aparecen en la model card son:

| Metrica | Valor | Checkpoint |
|---|---|---|
| Loss de predicción (bits por byte) | 0,6088 | Base |
| Coincidencia de nombre y frase color-objeto | 27 de 48 respuestas | Instruct |
| Ejemplos supervisados en fine-tuning | 1.000 | Story |
| Ejemplos supervisados acumulados | 6.000 | Instruct |

La model card menciona además que Story obtuvo la mayor puntuación media de continuación en una revisión de ocho modelos, sin publicar la tabla completa de puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos en FP32 ocupa 12,2 MB; los checkpoints se ejecutan en CPU con el decoder de referencia en NumPy, sin necesidad de GPU.
- GPU recomendadas: no disponibles; el modelo está diseñado para inferencia en CPU.
- Cabe en GPU consumer: la afirmación explícita de la model card es que cada checkpoint se ejecuta en CPU; el tamaño de 12,2 MB en FP32 lo hace compatible con cualquier GPU consumer, aunque no se documentan recomendaciones concretas.
- Opciones de despliegue: el método documentado es el script `caeon.py` con NumPy y SafeTensors (Python 3.10 o posterior). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. Sí se documenta que el decoder recalcula la ventana de contexto más reciente cuando se llena.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada; la model card menciona una "revisión de ocho modelos" pero no identifica ni detalla los modelos alternativos ni sus métricas.

| Modelo | Parametros | Contexto | Licencia | Idioma | Datos de benchmark |
|---|---|---|---|---|---|
| Caeon-Micro (Story/Instruct/Base) | 3,05 M | 512 / 512 / 1.024 | Apache 2.0 | Inglés | Loss 0,6088 bits/byte (Base); 27/48 coincidencias (Instruct) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Escala muy reducida (3,05 M de parámetros): la coherencia de las historias es limitada. La propia model card señala que en las continuaciones aparecen elementos sin introducción (por ejemplo, una cerradura que surge sin presentación previa) y que el Instruct puede terminar tras dos frases.
- Riesgo elevado de alucinación y de desviación del contenido solicitado: la model card advierte que una coincidencia literal de los detalles pedidos puede ocultar incoherencias (el ejemplo del shell amarillo muestra al personaje llevándolo en la cabeza).
- Idiomas: el modelo solo está entrenado y evaluado en inglés; no se ha documentado capacidad multilingüe.
- Contexto limitado: 512 tokens (Story e Instruct) y 1.024 tokens (Base), incluyendo prompt y generación. Si se supera la ventana, el decoder descarta la parte más antigua del contexto, con pérdida de la instrucción inicial.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin regalías, pero conviene revisar los términos del dataset TinyStories y los datos de entrenamiento supervisado, no detallados en la información disponible.
- Uso en producción: el modelo no incluye salvaguardas documentadas, no soporta tool calling, agentes ni razonamiento multi-paso, y el repositorio figura con 0 descargas y tamaño de 0,0 GB en el momento de la consulta. El decoder de referencia es una implementación en Python/NumPy, no optimizada para producción.
- La revisión de ocho modelos y la elección de los ejemplos mostrados se hicieron después de puntuar las muestras, según la propia model card; los ejemplos no son, por tanto, una selección aleatoria.

## Enlaces

- Hugging Face: https://huggingface.co/Qvinfor/Caeon-Micro
- Dataset: https://huggingface.co/datasets/roneneldan/TinyStories
- Script de referencia `caeon.py` y ficheros de checkpoint: disponibles en el propio repositorio de Hugging Face (https://huggingface.co/Qvinfor/Caeon-Micro). No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios externos ni demos.
