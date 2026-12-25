# NexaNLP/ministral8b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed123

## Resumen

Este modelo es un ajuste fino completo (full fine-tuning) del modelo base `mistralai/Ministral-8B-Instruct-2410`, desarrollado por el usuario NexaNLP y publicado en Hugging Face. Se ha entrenado sobre el conjunto de datos `fahmidiqbal/crossre_without_instructions_news-politics`, una variante del dataset CrossRE orientada a la extracción de relaciones entre entidades en el dominio de noticias y política, concretamente en la variante sin prefijo de instrucción ("no Sentence: prefix") y sin instrucciones explícitas. El repositorio se etiqueta como "autoregressive" y corresponde a la ejecución con semilla 123.

El modelo tiene 8.019.808.256 parámetros (aproximadamente 8 000 millones) y un tamaño de repositorio de 16,1 GB en formato safetensors. Al tratarse de un ajuste fino de un modelo de la familia Mistral, hereda las capacidades de generación de texto, razonamiento, código y tool calling del modelo base, aunque su propósito declarado es la tarea de extracción de relaciones (cross-relation extraction, CrossRE).

Su relevancia actual es acotada: se trata de un artefacto de investigación con 0 descargas y 0 likes en el momento de la ficha, destinado a reproducir experimentos de extracción de relaciones. Se guardan diez condiciones de evaluación en el directorio `evaluation/` del repositorio. No se publican en la model card datos sobre licencia, idiomas ni rendimiento numérico; cualquier uso en producción debe remitirse a las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Ministral-8B-Instruct-2410) |
| Parametros totales | 8.019.808.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada del modelo base; no declarada en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card remite a la licencia del modelo base) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-8B-Instruct-2410`, un transformer denso de 8 000 millones de parámetros de la familia Mistral. Sobre esa base se realizó un ajuste fino completo (full fine-tuning), es decir, se actualizaron todos los pesos del modelo, y no un ajuste mediante adaptadores LoRA o similares. El entrenamiento se ejecutó con la semilla 123 y se guardaron diez condiciones de evaluación en el directorio `evaluation/` del repositorio.

El conjunto de datos de entrenamiento es `fahmidiqbal/crossre_without_instructions_news-politics`, una variante del benchmark CrossRE centrada en el dominio de noticias y política, en la que las muestras no incluyen instrucciones explícitas ni el prefijo "Sentence:". No se publican en la model card detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se empleó RLHF, DPO u otras técnicas de alineación adicionales. Tampoco se declara ninguna innovación técnica específica más allá del propio procedimiento de ajuste fino.

## Capacidades

- Generación de texto autoregresiva en el dominio general, heredada del modelo base.
- Extracción de relaciones entre entidades en textos de noticias y política (tarea principal para la que se ha ajustado).
- Razonamiento y answering de preguntas, en la medida en que el modelo base lo permite.
- Generación de código y matemáticas (capacidades del modelo base, no evaluadas en este ajuste).
- Soporte de tool calling / function calling (heredado de Ministral-8B-Instruct-2410, no verificado tras el ajuste).
- Capacidades multilingües: no disponibles en la documentación del modelo; se asume lo del modelo base, pero no se confirma.
- No se declaran capacidades de visión, audio ni modo "thinking" específicas.

## Casos de uso

- Extracción de relaciones en noticias financieras: el modelo puede procesar artículos periodísticos para identificar pares de entidades (empresas, cargos públicos, países) y la relación entre ellas, aprovechando el ajuste específico sobre datos del dominio news-politics.
- Construcción de grafos de conocimiento políticos: a partir de noticias diarias, el modelo genera tripletas entidad-relación-entidad que alimentan una base de conocimiento o un grafo de relaciones, tarea alineada con el dataset CrossRE.
- Monitoreo de medios y análisis de cobertura política: procesar lotes de titulares y artículos para extraer relaciones relevantes (por ejemplo, "ministro - pertenece a - partido"), facilitando análisis cuantitativos de sesgo o frecuencia.
- Reproducción de experimentos de investigación: el repositorio conserva diez condiciones de evaluación en `evaluation/`, lo que permite reproducir y comparar resultados académicos de CrossRE sin reinstalar pipelines complejos.
- Evaluación comparativa de ajustes finos: sirve como referencia (baseline) para comparar variantes del mismo experimento (por ejemplo, la variante con y sin prefijo "Sentence:", o distintas semillas), dado que se identifica explícitamente como `seed123` y `nosentence`.
- Prototipado rápido de pipelines de extracción de información en entornos de investigación: al ser un modelo de 8B en safetensors, puede cargarse en frameworks estándar (Transformers) y usarse como componente de un sistema mayor de analítica de texto, siempre que se respete la licencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio menciona que las diez condiciones de evaluación se guardan en el directorio `evaluation/`, pero la model card no reporta cifras numéricas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16 GB en fp16/bf16 para los 8 000 millones de parámetros (2 bytes por parámetro) más sobrecarga de activaciones y KV cache; con cuantización a int8 se reduce a aproximadamente 8-9 GB, y con int4 a unos 5-6 GB (estimaciones genéricas, no publicadas por el autor).
- GPU recomendadas: A100 40GB / 80GB, H100, L40S o A10G para inferencia en fp16 con contexto amplio; también cabe en una única RTX 4090 (24 GB) en fp16 con margen limitado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16; en GPUs de 16 GB (RTX 4080/A6000 16GB) requeriría cuantización; en 12 GB (RTX 4070 Ti / 3060 12GB) solo con cuantización agresiva int4.
- Opciones de despliegue: Transformers con safetensors (formato nativo del repo), vLLM o TGI si se convierte/verifica compatibilidad, llama.cpp u Ollama si se generan pesos GGUF (no incluidos en el repo), y Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles. Al no haber benchmarks publicados ni mediciones de throughput del autor, no se pueden dar cifras fiables.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexaNLP/ministral8b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed123 (este modelo) | 8,02 B | No disponible | No disponible | No disponible (remite al base) | Hugging Face, 0 descargas |
| mistralai/Ministral-8B-Instruct-2410 (modelo base) | 8,02 B | No disponible en esta fuente | No disponible en esta fuente | No disponible en esta fuente | Hugging Face (modelo oficial) |
| Otras variantes CrossRE del mismo autor | No disponible | No disponible | No disponible | No disponible | No disponibles en esta fuente |

No se dispone de datos públicos de benchmarks de este ajuste para establecer comparaciones cuantitativas con alternativas de la misma categoría. La única comparación directa posible es con su modelo base, del que hereda arquitectura, tamaño y la mayoría de capacidades, diferenciándose únicamente por el ajuste fino sobre el dataset CrossRE news-politics.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al derivar de un modelo base de la familia Mistral, puede heredar sesgos presentes en sus datos de preentrenamiento, pero no hay análisis específico.
- Riesgo de alucinación: no se evalúa en la model card. En tareas de extracción de relaciones, la generación autoregresiva puede producir tripletas no presentes en el texto, por lo que conviene validar las salidas.
- Limitaciones de contexto o idioma: no disponibles. No se declara longitud de contexto soportada tras el ajuste ni idiomas cubiertos.
- Restricciones de licencia: la model card solo indica "follow its applicable license" en referencia al modelo base; no se explicita la licencia del ajuste. Antes de un uso comercial debe verificarse la licencia de `mistralai/Ministral-8B-Instruct-2410`.
- Caveat de producción: el modelo tiene 0 descargas y 0 likes, no declara pipeline ni tareas evaluadas numéricamente, y no incluye pesos cuantizados; es un artefacto de investigación, no un modelo validado para producción.
- El ajuste se ha hecho sobre una única semilla (123) y sobre una variante específica del dataset ("without instructions", "news-politics"); no se garantiza generalización a otros dominios o formatos de input.
- El directorio `evaluation/` contiene resultados, pero no están resumidos en la model card; su interpretación requiere inspección directa del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/NexaNLP/ministral8b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed123
- Modelo base: https://huggingface.co/mistralai/Ministral-8B-Instruct-2410
- Dataset de entrenamiento: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
