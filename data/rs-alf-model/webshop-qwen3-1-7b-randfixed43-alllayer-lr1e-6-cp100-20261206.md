# RS-ALF-Model/webshop-qwen3-1.7b-randfixed43-alllayer-lr1e-6-cp100-20261206

## Resumen

webshop-qwen3-1.7b-randfixed43-alllayer-lr1e-6-cp100-20261206 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-1.7B, publicado por el usuario RS-ALF-Model, orientado a la tarea de agente sobre el entorno WebShop. El modelo parte de un checkpoint intermedio del propio autor (base-webshop-qwen3-1.7b-cp10) y aplica una estrategia de entrenamiento selectivo por capas denominada "sparse_fixed", en la que se entrenan todas las 28 capas del transformer con una tasa de aprendizaje constante de 1e-6 durante 100 pasos.

La relevancia de esta ficha es acotada: no se trata de un modelo de propósito general, sino de un experimento de investigación sobre entrenamiento selectivo de capas en tareas de agente con interacción secuencial. El checkpoint publicado corresponde al paso 100 de entrenamiento y reporta en el protocolo de test del autor (IDs 0-499, temperatura 0.4, modo no-thinking, horizonte 15) una tasa de éxito de 0,25, una puntuación de tarea de 0,576530 y una puntuación ponderada de 0,478571.

El repositorio ocupa 0,6 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base Qwen3-1.7B. El modelo está pensado para su uso dentro del entorno WebShop y no se documentan capacidades generales adicionales más allá de las inherentes al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B); ajuste fino selectivo por capas con método sparse_fixed |
| Parametros totales | Aproximadamente 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el protocolo de test usa prompt/response 4096/512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el tamano del repo es 0,6 GB, compatible con safetensors) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del transformer decoder-only Qwen3-1.7B. El entrenamiento se realiza sobre el entorno WebShop, un benchmark de compra online simulada en el que el agente debe navegar por un catálogo, seleccionar productos y completar tareas de compra a partir de instrucciones en lenguaje natural. La estrategia "sparse_fixed" con alcance de las 28 capas consiste en aplicar actualizaciones de pesos sobre un subconjunto fijo de capas seleccionadas, manteniendo el resto congelado. Según la model card, las capas seleccionadas (en base uno, unión) son [1, 2, 5, 6].

El esquema de entrenamiento consta de un calentamiento (warmup) de 10 pasos con tasa de aprendizaje 1e-6, seguido de 90 pasos adicionales también con tasa 1e-6, hasta un total de 100 pasos. El checkpoint parte de base-webshop-qwen3-1.7b-cp10, un modelo del mismo autor entrenado previamente sobre WebShop. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; únicamente se indica que el protocolo de test emplea el modo no-thinking del modelo base.

## Capacidades

- Ejecución de tareas de agente en el entorno WebShop: navegación por catálogo, búsqueda de productos, selección de artículos y finalización de compras a partir de instrucciones.
- Razonamiento multi-paso dentro de un horizonte de 15 pasos de interacción.
- Generación de texto y razonamiento heredados del modelo base Qwen3-1.7B.
- Modo no-thinking en el protocolo de evaluación (el modelo base Qwen3 dispone de modo thinking, pero no se documenta su uso en este ajuste).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre entrenamiento selectivo de capas: el modelo sirve como caso de estudio reproducible para analizar cómo el ajuste de un subconjunto fijo de capas (1, 2, 5, 6) afecta al rendimiento en tareas de agente, comparándolo con el checkpoint base y con otras configuraciones del mismo autor.
- Evaluación de agentes en WebShop: permite reproducir el protocolo de test del autor (IDs 0-499, temperatura 0.4, horizonte 15) y contrastar la tasa de éxito de 0,25 con otras variantes del repositorio RS-ALF-Model.
- Baseline para experimentos de sparse fine-tuning: al estar entrenado con una tasa de aprendizaje fija de 1e-6 y 100 pasos, es un punto de referencia controlado para comparar estrategias de selección de capas.
- Análisis de degradación por ajuste parcial: útil para estudiar si el ajuste de solo cuatro capas preserva las capacidades del modelo base Qwen3-1.7B o introduce olvido catastrófico en tareas generales.
- Prototipado de agentes de compra simulada: el modelo puede integrarse en pipelines de evaluación de agentes que requieran un modelo pequeño (1,7B) ejecutable en hardware limitado.
- Docencia y experimentación con modelos pequeños: su tamaño reducido y licencia Apache 2.0 facilitan su uso en entornos académicos para ilustrar fine-tuning selectivo sobre benchmarks de agente.

## Benchmarks y rendimiento

Resultados reportados por el autor en el protocolo de test (IDs 0-499, temperatura 0.4, modo no-thinking, prompt/response 4096/512, horizonte 15):

| Metrica | Valor |
|---|---|
| Tasa de exito (success rate) | 0,250000 |
| Puntuacion de tarea (task score) | 0,576530 |
| Puntuacion ponderada (weighted score) | 0,478571 |

No se han publicado resultados comparativos con otros modelos en la información disponible. No se dispone de datos de MMLU, HumanEval, GSM8K ni otros benchmarks estándar para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 1,7B parámetros en precisión de 16 bits se requieren aproximadamente 3,4 GB de pesos, y en cuantización de 8 bits alrededor de 1,7 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño (1,7B) es probable que quepa en GPUs de consumo con al menos 6-8 GB de VRAM, pero el autor no lo documenta.
- Opciones de despliegue: no disponible en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop-qwen3-1.7b-randfixed43-alllayer-lr1e-6-cp100 (este modelo) | ~1,7B | No disponible | Tasa de exito 0,25; task score 0,5765 | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B (base) | ~1,7B | No disponible en esta ficha | No disponible | Apache 2.0 | Hugging Face |
| base-webshop-qwen3-1.7b-cp10 (checkpoint previo del mismo autor) | ~1,7B | No disponible | No disponible | Apache 2.0 (presumible) | Hugging Face (RS-ALF-Model) |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El modelo está especializado en WebShop y no se documentan capacidades generales; su uso fuera de ese entorno no está validado.
- La tasa de éxito reportada (0,25) es baja en términos absolutos y debe interpretarse dentro del protocolo específico del autor; no es directamente comparable con resultados de otros papers sin replicar exactamente las condiciones.
- Solo se conservan los pasos de checkpoint existentes; según la model card, los pasos eliminados previamente no pueden reconstruirse, lo que limita la reproducibilidad completa del entrenamiento.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas específicas.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-1.7B conviene verificar los términos del modelo base.
- El repositorio no tiene descargas ni likes, y no se dispone de pipeline declarado, lo que sugiere que no ha sido validado por la comunidad.
- No se especifican formatos de pesos ni opciones de cuantización, lo que puede complicar el despliegue en producción sin conversión previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RS-ALF-Model/webshop-qwen3-1.7b-randfixed43-alllayer-lr1e-6-cp100-20261206
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint previo del autor: https://huggingface.co/RS-ALF-Model/base-webshop-qwen3-1.7b-cp10
- Resultados del autor: https://huggingface.co/RS-ALF-Model/results
- Repositorio del autor: https://huggingface.co/RS-ALF-Model
