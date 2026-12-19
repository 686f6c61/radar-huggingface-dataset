# unl-reset/muse-ratio-news-ihl_both-lr1e-4-s42

## Resumen

`unl-reset/muse-ratio-news-ihl_both-lr1e-4-s42` es un checkpoint experimental de tipo Llama publicado por el usuario `unl-reset` en Hugging Face. Se trata de un ajuste fino (finetune) del modelo base `muse-bench/MUSE-news_target`, entrenado sobre el conjunto de datos `muse-bench/MUSE-News` con una tasa de aprendizaje de 0,0001 durante 2 épocas, y empaquetado como checkpoint fusionado independiente ("standalone merged checkpoint").

El modelo tiene 6.738.415.616 parámetros (aproximadamente 6,7 mil millones) y un tamaño de repositorio de 13,5 GB, lo que corresponde a pesos en precisión de 16 bits en formato safetensors. La model card indica explícitamente que no se cumple el umbral de retención ("Retain threshold satisfied: False") y que la selección se hizo de forma retrospectiva sobre el benchmark, sin conjunto de validación independiente.

Su relevancia es acotada: se trata de un artefacto de investigación sobre borrado de conocimiento (*unlearning*) en modelos de lenguaje, no de un modelo listo para producción. La propia model card advierte de que no garantiza el borrado de ningún dato concreto, por lo que debe tratarse como material de estudio experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, según tag `llama`) |
| Parametros totales | 6.738.415.616 (~6,7 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la información proporcionada (pesos en safetensors; cuantización posterior posible con herramientas estándar) |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors (`transformers`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Llama, un transformer decoder-only con atención causal estándar, según la etiqueta `llama` del repositorio y la librería `transformers`. El número de parámetros (6,7 mil millones) encaja con un modelo de la escala de Llama-2-7B, aunque la información disponible no detalla número de capas, dimensión oculta, cabezas de atención ni tamaño de vocabulario.

El entrenamiento parte del modelo base `muse-bench/MUSE-news_target` y utiliza el dataset `muse-bench/MUSE-News`. Los hiperparámetros declarados son una tasa de aprendizaje de 0,0001 y 2 épocas. El identificador del repositorio (`ratio-news-ihl_both-lr1e-4-s42`) sugiere una configuración experimental concreta (variante "ratio", estrategia "ihl_both", semilla 42), pero no se proporciona documentación técnica sobre la metodología de *unlearning* aplicada, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se indica el número de tokens de entrenamiento.

## Capacidades

- Generación de texto en inglés y otros idiomas (los idiomas concretos no están declarados en la model card).
- Hereda las capacidades del modelo base `muse-bench/MUSE-news_target`, que no se detallan en la información disponible.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documentan capacidades multilingües específicas.

## Casos de uso

- Investigación sobre *machine unlearning*: el modelo sirve como punto de comparación en experimentos que evalúan hasta qué punto un ajuste fino elimina conocimiento de un dominio concreto (en este caso, noticias del dataset MUSE-News) frente al modelo base.
- Reproducción de experimentos de borrado de conocimiento: al estar publicados los hiperparámetros (lr 1e-4, 2 épocas, semilla 42) y el modelo base, permite replicar la configuración y medir la retención de conocimiento en el benchmark MUSE-News.
- Análisis de degradación de capacidades: útil para estudiar el equilibrio entre olvido del dominio objetivo y pérdida de rendimiento general, dado que la model card indica que no se alcanzó el umbral de retención.
- Evaluación de metodologías de selección de checkpoints: el modelo fue seleccionado retrospectivamente sobre el benchmark sin validación independiente, por lo que sirve como caso de estudio de sesgo de selección en evaluación.
- Estudio de la licencia y trazabilidad de artefactos derivados: permite analizar cómo se propagan las restricciones de la licencia Llama 2 a checkpoints ajustados y publicados por terceros.
- Base para experimentos adicionales de ajuste fino: al ser un checkpoint fusionado estándar en safetensors, puede cargarse con `transformers` para pruebas controladas en entornos de investigación con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que el umbral de retención no se cumplió ("Retain threshold satisfied: False") y que la selección se realizó retrospectivamente sobre el benchmark, sin conjunto de validación independiente. No se proporcionan métricas numéricas de MMLU, HumanEval, GSM8K ni de las métricas específicas de MUSE-News.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 13,5 GB solo para pesos, más memoria para el contexto KV; en la práctica, unos 16-18 GB para secuencias cortas.
- VRAM estimada con cuantización de 8 bits: alrededor de 7-8 GB; con cuantización de 4 bits: alrededor de 4-5 GB (estimaciones basadas en el tamaño de parámetros; no confirmadas por el autor).
- GPU recomendadas para fp16: A100 40/80 GB, H100, L40S, A10G (24 GB) o RTX 4090 (24 GB).
- Cabe en GPU de consumo en cuantización de 4 u 8 bits (por ejemplo, RTX 3090, RTX 4090, o GPUs con 8-12 GB según la cuantización).
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp, Ollama o vLLM tras conversión, aunque no están confirmadas en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `unl-reset/muse-ratio-news-ihl_both-lr1e-4-s42` | ~6,7 B | no disponible | no disponible (umbral de retención no cumplido) | llama2 | Hugging Face (0 descargas, 0 likes) |
| `muse-bench/MUSE-news_target` (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Llama-2-7B (referencia de la familia) | ~6,7 B | 4.096 tokens (referencia estándar de la familia, no confirmada para este checkpoint) | no disponible para este checkpoint | llama2 | Hugging Face |

La comparación directa con alternativas de la misma categoría (modelos de ~7B para *unlearning*) no está disponible en la información proporcionada. El único comparable documentado es el propio modelo base `muse-bench/MUSE-news_target`, del que no se detallan especificaciones.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el modelo no garantiza el borrado de ningún dato específico.
- El umbral de retención no se cumplió ("Retain threshold satisfied: False"), lo que sugiere que el objetivo de *unlearning* no se alcanzó de forma satisfactoria.
- La selección del checkpoint se hizo retrospectivamente sobre el benchmark y sin conjunto de validación independiente, lo que introduce sesgo de selección y hace poco fiables las métricas reportadas.
- Es un modelo experimental sin validación independiente; no debe usarse en producción.
- Licencia `llama2`: impone restricciones de uso comercial y obligaciones de atribución y cumplimiento de la política de uso aceptable de Meta; es necesario revisar los términos antes de cualquier uso.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones de contexto o idioma específicas, pero al derivar de un modelo Llama de ~7B cabe esperar los sesgos y tasas de alucinación propios de esa familia.
- El repositorio tiene 0 descargas y 0 likes, sin señales de uso o validación por parte de la comunidad.
- La fecha de creación indicada (2026-12-19) es posterior a la fecha actual y debe tratarse con cautela como metadato.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/muse-ratio-news-ihl_both-lr1e-4-s42
- Modelo base: https://huggingface.co/muse-bench/MUSE-news_target
- Dataset: https://huggingface.co/datasets/muse-bench/MUSE-News
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
