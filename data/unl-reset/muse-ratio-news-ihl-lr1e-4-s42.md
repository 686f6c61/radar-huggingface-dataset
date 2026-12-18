# unl-reset/muse-ratio-news-ihl-lr1e-4-s42

## Resumen

`unl-reset/muse-ratio-news-ihl-lr1e-4-s42` es un checkpoint experimental de investigación publicado por el usuario `unl-reset` en Hugging Face, obtenido mediante ajuste fino (fine-tuning) del modelo base `muse-bench/MUSE-news_target` sobre el conjunto de datos `muse-bench/MUSE-News`. El modelo se enmarca en la familia de experimentos MUSE (Machine Unlearning Six-way Evaluation), orientados a estudiar técnicas de desaprendizaje (unlearning) en modelos de lenguaje: el objetivo declarado del autor es evaluar si el ajuste fino permite eliminar o atenuar el conocimiento de datos concretos de noticias.

El checkpoint tiene 6.738.415.616 parámetros (aproximadamente 6.700 millones) y un tamaño de repositorio de 13,5 GB, lo que corresponde a pesos en precisión de 16 bits en formato `safetensors`. La arquitectura es de tipo transformer con estructura LLaMA (etiqueta `llama` en el Hub) y está orientada a generación de texto. El autor indica que se trata de un "standalone merged checkpoint" entrenado con tasa de aprendizaje 0,0001 durante 1 época, y advierte explícitamente de que no se garantiza la eliminación de ningún dato específico y de que no existe conjunto de validación independiente.

Su relevancia es metodológica más que de producto: sirve como referencia reproducible para investigaciones sobre desaprendizaje, privacidad de datos y evaluación de retención en modelos de lenguaje, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo LLaMA (etiqueta `llama` en el Hub) |
| Parametros totales | 6.738.415.616 (aproximadamente 6,7 mil millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente fp16/bf16) |
| Idiomas soportados | No disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo LLaMA, coherente con la etiqueta `llama` del Hub y con el modelo base `muse-bench/MUSE-news_target`. Los metadatos del Hub confirman 6.738.415.616 parámetros totales, sin indicios de arquitectura MoE ni de mecanismos híbridos. No se dispone de información sobre la dimensión del estado oculto, número de capas, cabezas de atención ni longitud de contexto máxima.

El entrenamiento consistió en un ajuste fino supervisado sobre el dataset `muse-bench/MUSE-News`, con tasa de aprendizaje 0,0001 y 1 época, según la model card. El autor describe el resultado como un "standalone merged checkpoint" (checkpoint fusionado independiente), lo que sugiere que los pesos de adaptadores se fusionaron en el modelo base, aunque no se detalla el método de ajuste (LoRA, full fine-tuning u otro). La model card indica que el umbral de retención no se cumplió ("Retain threshold satisfied: False") y que el modelo se seleccionó retrospectivamente sobre el benchmark, sin partición de validación independiente. No se documentan datos sobre volumen de tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base `muse-bench/MUSE-news_target`.
- Capacidad de ajuste fino sobre dominio específico de noticias (dataset MUSE-News) para experimentos de desaprendizaje.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados en el Hub.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en desaprendizaje de datos: el modelo se emplea como punto de partida o línea base en experimentos que evalúan si el ajuste fino elimina conocimiento específico de noticias del dataset MUSE-News, comparando su comportamiento frente al modelo base `muse-bench/MUSE-news_target`.
- Evaluación de retención en benchmarks MUSE: sirve para reproducir el protocolo MUSE (Machine Unlearning Six-way Evaluation) y analizar la brecha entre olvido del dato objetivo y retención del conocimiento general.
- Estudio de la relación entre tasa de aprendizaje y olvido: al estar etiquetado con `lr1e-4` y `s42`, permite comparar sistemáticamente con otros checkpoints de la misma serie con distintas tasas de aprendizaje o semillas.
- Análisis de robustez de modelos fusionados: al ser un "standalone merged checkpoint", puede usarse para verificar si la fusión de adaptadores introduce degradaciones medibles respecto al modelo base en tareas de generación de texto general.
- Reproducibilidad académica: con licencia llama2 y formato safetensors, encaja en pipelines de investigación con `transformers` y `text-generation-inference` para replicar resultados publicados.
- Docencia y formación en privacidad de modelos: sirve como ejemplo práctico de las limitaciones de los métodos de unlearning, dado que el propio autor advierte de que no garantiza la eliminación de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas numéricas de MMLU, HumanEval, GSM8K ni de las pruebas específicas del benchmark MUSE.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 6,7 mil millones de parámetros, en fp16 requiere aproximadamente 13,5 GB de VRAM solo para los pesos; en cuantización de 8 bits, en torno a 7 GB; en 4 bits, alrededor de 4 GB (estimaciones basadas en el tamaño del repositorio, no publicadas por el autor).
- GPU recomendadas: A100 40 GB o H100 para inferencia en fp16 con margen para KV cache; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090 (24 GB) como alternativa.
- Compatibilidad con GPU de consumo: sí, en cuantizaciones de 8 o 4 bits cabe en GPUs de 8-12 GB (por ejemplo, RTX 3060 12 GB o RTX 4070), siempre que se disponga de una herramienta de cuantización compatible con arquitectura LLaMA.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub); vLLM, llama.cpp u Ollama no están declarados explícitamente pero son compatibles de forma general con arquitecturas LLaMA.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unl-reset/muse-ratio-news-ihl-lr1e-4-s42 | 6,7 mil millones | No disponible | Sin benchmarks publicados | llama2 | Hugging Face (0 descargas, 0 likes) |
| muse-bench/MUSE-news_target (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Otros checkpoints de la serie unl-reset | No disponible | No disponible | No disponible | llama2 | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (modelos de 7 mil millones de parámetros orientados a desaprendizaje) más allá del propio modelo base declarado.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo no garantiza la eliminación de ningún dato específico; no debe interpretarse como una solución de privacidad fiable.
- El umbral de retención no se cumplió ("Retain threshold satisfied: False"), lo que indica que el ajuste fino no alcanzó el criterio de olvido definido por el benchmark.
- Selección retrospectiva sobre el benchmark sin partición de validación independiente: el rendimiento reportado (si lo hubiera) estaría sesgado por sobreajuste al conjunto de evaluación.
- Licencia `llama2`: restringe el uso comercial y exige cumplir la política de uso aceptable de Meta para modelos LLaMA; es necesario revisar los términos antes de cualquier despliegue.
- Riesgo de alucinación: no evaluado; al ser un modelo de 6,7 mil millones de parámetros ajustado sobre noticias, puede generar contenido plausible pero incorrecto.
- Idiomas soportados no declarados: no se puede asumir un buen rendimiento multilingüe.
- Longitud de contexto no documentada: no se recomienda su uso en tareas que requieran ventanas largas sin verificación previa.
- Modelo con 0 descargas y 0 likes: no hay evidencia comunitaria de uso ni de estabilidad en producción.
- Al ser un checkpoint experimental de investigación, no se recomienda su uso en sistemas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/muse-ratio-news-ihl-lr1e-4-s42
- Modelo base: https://huggingface.co/muse-bench/MUSE-news_target
- Dataset: https://huggingface.co/datasets/muse-bench/MUSE-News
