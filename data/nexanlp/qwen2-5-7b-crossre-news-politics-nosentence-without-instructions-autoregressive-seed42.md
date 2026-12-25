# NexaNLP/qwen2.5-7b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed42

## Resumen
NexaNLP/qwen2.5-7b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed42 es un ajuste fino completo (full fine-tuning) del modelo Qwen/Qwen2.5-7B-Instruct, publicado por el usuario NexaNLP en Hugging Face. El modelo está especializado en la tarea CrossRE (extracción de relaciones entre entidades) sobre el dominio de noticias y política, utilizando el subconjunto de datos "fahmidiqbal/crossre_without_instructions_news-politics" y la variante sin prefijo "Sentence:". Fue entrenado con la semilla 42 y el repositorio conserva los diez conjuntos de condiciones de evaluación en la carpeta `evaluation/`.

El modelo deriva de la familia Qwen2.5-7B-Instruct, que presenta una arquitectura transformer densa con 7.615.616.512 parámetros en pesos completos y un tamaño de repositorio de 15,2 GB en formato safetensors. La ficha se centra en el ajuste fino orientado a extracción de relaciones en el ámbito periodístico y político, un nicho relevante para pipelines de procesamiento de información estructurada en español y otros idiomas, dado el carácter multilingüe del modelo base.

Actualmente el modelo no registra descargas ni likes en el Hub y su licencia e idiomas no están documentados de forma explícita en la información disponible, por lo que debe consultarse la licencia del modelo base Qwen2.5-7B-Instruct (Apache 2.0) para uso derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (el autor indica seguir la licencia del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura transformer densa de Qwen2.5-7B-Instruct, con 7.615.616.512 parámetros almacenados en formato safetensors. Se realizó un ajuste fino completo (full fine-tuning) sobre el dataset `fahmidiqbal/crossre_without_instructions_news-politics`, en la variante `without_instructions` (sin instrucciones explícitas) y sin prefijo "Sentence:" en la entrada, con generación autorregresiva y semilla 42. El repositorio incluye en la carpeta `evaluation/` los resultados de las diez condiciones de evaluación empleadas, aunque no se detalla en la información disponible cuáles son esos experimentos ni sus métricas.

Dado que el ajuste se apoya en Qwen2.5-7B-Instruct, el modelo hereda el preentrenamiento y el alineamiento del base, y sobre esa base se ha especializado mediante supervisión en la tarea de extracción de relaciones del dominio news-politics. No se documenta el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO adicionales en el ajuste.

## Capacidades
- Extracción de relaciones (CrossRE) en textos de noticias y política, en la variante sin prefijo "Sentence:" y sin instrucciones explícitas en la entrada.
- Generación de texto autorregresiva heredada del modelo base Qwen2.5-7B-Instruct.
- Capacidad multilingüe heredada del base (no cuantificada en la información disponible).
- Soporte de tool calling / function calling potencialmente heredado del base, no verificado tras el fine-tuning.
- Razonamiento multi-paso heredado del base, no verificado explícitamente en la versión ajustada.
- Modo de razonamiento extendido (etiquetas think) propio de la familia Qwen, no verificado tras el ajuste.

## Casos de uso
- Construcción de bases de conocimiento político: el modelo puede procesar artículos de noticias y extraer pares de entidades y relaciones para poblar un grafo de conocimiento de actualidad política.
- Análisis automatizado de cobertura mediática: permite detectar qué actores políticos aparecen relacionados con qué temas en corpus de noticias, usando la salida del modelo en la variante sin instrucciones.
- Pipelines de inteligencia de fuentes abiertas (OSINT): extracción estructurada de relaciones entre organizaciones y personas en textos periodísticos para apoyar tareas de verificación.
- Anonimización y trazabilidad de entidades en corpus históricos: soporte a la indexación de noticias por relaciones, mejorando la búsqueda semántica y la recuperación de eventos.
- Investigación académica en PLN: el repositorio incluye los diez conjuntos de evaluación, lo que facilita la reproducibilidad en estudios de extracción de relaciones sobre dominios especializados.
- Enriquecimiento de datasets para entrenamiento: usar el modelo como etiquetador para generar datos supervisados adicionales de CrossRE en el dominio news-politics.
- Detección de narrativas en medios: análisis de cómo se vinculan figuras públicas con eventos concretos a lo largo del tiempo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El repositorio indica que los diez conjuntos de condiciones de evaluación están guardados en la carpeta `evaluation/`, pero no se facilitan métricas numéricas ni comparativas en la información proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 7.615.616.512 parámetros, en FP16 se requerirían aproximadamente 15-16 GB de VRAM, y en cuantizaciones de 8 bits o 4 bits bajaría aproximadamente a 8-9 GB y 4-5 GB respectivamente (estimación orientativa a partir del número de parámetros).
- GPU recomendadas: no documentadas en la información disponible; por el tamaño, una A100 o H100 en FP16 sería suficiente, o GPUs consumer de 24 GB como RTX 3090/4090 con cuantización o en FP16 con memoria justa.
- Cabida en consumer GPU: no confirmado explícitamente; la cuantización a 8 o 4 bits permitiría ejecutarlo en GPUs de 8-12 GB.
- Opciones de despliegue: no documentadas; al ser safetensors compatible con la arquitectura Qwen2, sería desplegable con vLLM, llama.cpp, Ollama o TGI previa conversión a GGUF o uso de los pesos safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexaNLP/qwen2.5-7b-crossre-news-politics-nosentence-... | 7.615.616.512 | No disponible | Sin benchmarks publicados | No disponible (seguir base) | Hub, 0 descargas, 0 likes |
| Qwen/Qwen2.5-7B-Instruct | 7.615.616.512 (aprox.) | No disponible | Base generalista | Apache 2.0 | Hub, muy popular |
| Otros fine-tunes CrossRE sobre modelos 7B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Al estar ajustado en un dominio muy concreto (noticias y política, CrossRE sin instrucciones y sin prefijo "Sentence:"), el rendimiento fuera de ese formato y dominio puede degradarse respecto al modelo base.
- No se documentan sesgos conocidos ni evaluación de alucinación tras el ajuste.
- El número de descargas y likes es cero, por lo que existe poca validación externa comunitaria del modelo.
- La licencia no está especificada en el repositorio; el autor remite a la licencia del modelo base, por lo que debe verificarse la Apache 2.0 de Qwen2.5-7B-Instruct antes de uso comercial.
- Los idiomas soportados no se detallan; aunque el base es multilingüe, no hay confirmación de que el ajuste mantenga ese rendimiento.
- Los pesos safetensors (15,2 GB) requieren recursos de almacenamiento y memoria significativos.
- No hay benchmarks publicados que permitan comparar objetivamente su rendimiento frente a otras alternativas.

## Enlaces
- Hugging Face: https://huggingface.co/NexaNLP/qwen2.5-7b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed42
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
- Carpeta de evaluación (en el propio repositorio): https://huggingface.co/NexaNLP/qwen2.5-7b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed42/tree/main/evaluation
