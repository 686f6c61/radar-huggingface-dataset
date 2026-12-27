# psychometrics-ai/seedling-124m-llama-seed2015-training

## Resumen

seedling-124m-llama-seed2015-training es un modelo de generación de texto de 124 millones de parámetros publicado por psychometrics-ai en Hugging Face, identificado como parte de la suite Seedling y con una arquitectura declarada en el nombre como tipo LLaMA. El sufijo seed2015 sugiere una inicialización o ejecución con semilla 2015, aunque el autor no lo documenta todavía. El modelo se distribuye en formato transformers, con licencia MIT y etiquetado únicamente para inglés.

El modelo es relevante ahora por su uso como pieza de un estudio de psicometría de modelos de lenguaje: el autor parece estar entrenando una familia de modelos pequeños con distintas semillas para analizar variabilidad de entrenamiento y propiedades psicométricas, un área de investigación emergente. La model card indica que el entrenamiento sigue en curso y que se completará cuando termine.

La información disponible es mínima: la model card solo declara licencia, librería, tarea e idioma. No hay datos de arquitectura detallada, conjunto de entrenamiento, contexto o rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaMA (transformer decoder-only), segun el nombre del modelo; detalles no disponibles |
| Parametros totales | 124M (segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | transformers (formato de pesos concreto no disponible) |

## Arquitectura y entrenamiento

El nombre del modelo indica una arquitectura LLaMA con 124 millones de parámetros, es decir, un transformer decoder-only de tamaño pequeño similar a los modelos de la familia TinyLlama o a los modelos de juguete de investigación. La model card no proporciona detalles sobre la configuración de capas, dimensiones ocultas, número de cabezas de atención ni mecanismos de atención.

El sufijo seed2015 apunta a un entrenamiento con semilla fija (2015), lo que encaja con el objetivo de la organización psychometrics-ai de estudiar propiedades psicométricas de modelos entrenados con distintas semillas. No se han publicado datos sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas. La model card indica explícitamente que el entrenamiento está en curso y que la documentación se añadirá cuando finalice.

## Capacidades

- Generación de texto autoregresiva en inglés (tarea declarada: text-generation).
- Tamaño de 124M parámetros, adecuado para experimentación ligera y prototipado.
- Capacidades de razonamiento, código, matemáticas o multilingüismo: no disponibles, no documentadas.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Modo thinking o capacidades especiales: no disponibles.

## Casos de uso

- Investigación psicométrica de modelos de lenguaje: usar este checkpoint como una de las semillas de la suite Seedling para medir varianza entre ejecuciones de entrenamiento y propiedades psicométricas de las representaciones.
- Prototipado rápido de pipelines de generación de texto en inglés: al ser un modelo de 124M parámetros, cabe en cualquier GPU consumer y permite iterar sobre prompts y plantillas antes de pasar a modelos mayores.
- Fine-tuning de bajo coste: su tamaño permite ajustar el modelo completo o con LoRA en una única GPU consumer, útil para experimentos académicos de dominio específico.
- Evaluación de técnicas de entrenamiento: comparar hiperparámetros o recetas de entrenamiento entre las distintas semillas de la suite Seedling.
- Educación y divulgación: servir como ejemplo reproducible de un modelo transformer pequeño con licencia MIT para enseñar el ciclo completo de entrenamiento y despliegue.
- Baseline en benchmarks de modelos pequeños: usar su rendimiento como referencia mínima al evaluar modelos de 100-200M parámetros en tareas de generación en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,5 GB para los 124M parámetros, más overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB de pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0,1 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, incluso integradas) es más que suficiente; también funciona en CPU.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama y TGI no están confirmados por el autor, pero son compatibles en principio con modelos transformer decoder-only si se convierten los pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| seedling-124m-llama-seed2015-training | 124M | No disponible | MIT | Hugging Face | Entrenamiento en curso |
| GPT-2 (small) | 124M | 1024 | MIT (pesos) | Hugging Face | Arquitectura y datos publicados |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | Hugging Face | 9x mas parametros |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | Hugging Face | Mismo orden de tamano, contexto y datos documentados |

No se dispone de benchmarks del modelo Seedling para comparar rendimiento con estas alternativas.

## Limitaciones y advertencias

- Modelo en entrenamiento: la model card advierte de que el entrenamiento sigue en curso, por lo que los pesos publicados pueden ser intermedios y no representativos del modelo final.
- Documentación inexistente: no hay información sobre arquitectura exacta, datos de entrenamiento, contexto ni evaluación, lo que impide auditar sesgos o rendimiento.
- Idioma: solo inglés declarado; no se garantiza soporte multilingüe.
- Riesgo de alucinación: no evaluado; los modelos de 124M parámetros tienen capacidad limitada de razonamiento y suelen producir texto incoherente en tareas complejas.
- Sesgos conocidos: no disponibles; al desconocerse el corpus de entrenamiento no se pueden anticipar sesgos.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar la procedencia de los datos de entrenamiento cuando se publique la documentación.
- No apto para producción: el tamaño y la falta de evaluación lo hacen inadecuado para tareas críticas o de alta precisión.

## Enlaces

- Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-llama-seed2015-training
