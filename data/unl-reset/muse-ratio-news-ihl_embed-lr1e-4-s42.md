# unl-reset/muse-ratio-news-ihl_embed-lr1e-4-s42

## Resumen

muse-ratio-news-ihl_embed-lr1e-4-s42 es un checkpoint de tipo Llama publicado por el usuario unl-reset en Hugging Face, obtenido mediante ajuste fino (fine-tuning) sobre el modelo base muse-bench/MUSE-news_target y entrenado con el conjunto de datos muse-bench/MUSE-News. Su nombre y su model card lo sitúan en el contexto de MUSE, un marco de trabajo orientado a la eliminación selectiva de conocimiento (unlearning) en modelos de lenguaje, donde este checkpoint corresponde a una configuración concreta de hiperparámetros: tasa de aprendizaje 1e-4, semilla 42 y una variante identificada como "ihl_embed".

El modelo cuenta con 6.738.415.616 parámetros totales (aproximadamente 6,7 mil millones), un tamaño de repositorio de 13,5 GB en formato safetensors y una arquitectura Llama compatible con la librería transformers y con text-generation-inference. La licencia declarada es llama2, heredada del modelo base. El checkpoint se presenta como un "standalone merged checkpoint" con umbral de retención satisfecho, seleccionado retrospectivamente sobre el benchmark y sin partición de validación independiente.

Su relevancia es fundamentalmente metodológica: se trata de un artefacto experimental para investigar hasta qué punto el ajuste fino puede eliminar o atenuar información específica de un dominio (en este caso, noticias) sin degradar el rendimiento general. El propio autor advierte de que no garantiza la eliminación de ningún dato concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only), segun los tags del Hub |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors (repo de 13,5 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Llama, con aproximadamente 6,7 mil millones de parámetros, lo que encaja con la configuración típica de un modelo de 7B. No se documentan en la información disponible innovaciones estructurales como atención lineal, mezcla de expertos o arquitecturas híbridas SSM; los tags del Hub confirman únicamente la familia Llama y el pipeline de text-generation.

El entrenamiento parte del modelo base muse-bench/MUSE-news_target y utiliza el dataset muse-bench/MUSE-News. La model card indica una tasa de aprendizaje de 0.0001 (1e-4), época 13 y la variante "ihl_embed", con la semilla 42 reflejada en el identificador del repositorio. El checkpoint resultante es un "standalone merged checkpoint" con el umbral de retención satisfecho ("Retain threshold satisfied: True"). Es importante señalar que la selección se realizó retrospectivamente sobre el benchmark y que no existe una partición de validación independiente, lo que limita la fiabilidad de las métricas reportadas. No se especifican el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva en el pipeline text-generation, compatible con transformers y text-generation-inference.
- Compatibilidad con endpoints del Hub (tag endpoints_compatible).
- Capacidades de razonamiento, código, matemáticas o visión: no disponibles en la información proporcionada; el modelo base es un modelo de texto de la familia Llama y no se documentan capacidades multimodales.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Capacidad especial: el checkpoint está diseñado como artefacto experimental de unlearning sobre el dominio de noticias (MUSE-News), con un umbral de retención verificado según el autor.

## Casos de uso

- Investigación en unlearning de modelos de lenguaje: el checkpoint sirve como punto de comparación en experimentos que miden cuánto conocimiento del dominio de noticias se ha eliminado frente al modelo base muse-bench/MUSE-news_target, usando el benchmark MUSE-News como referencia.
- Reproducción de experimentos con hiperparámetros fijos: al estar identificado por tasa de aprendizaje (1e-4), época (13) y semilla (42), permite reproducir una configuración concreta dentro de una batería de experimentos de ablación.
- Evaluación de la retención de capacidades generales: al declarar "Retain threshold satisfied: True", el modelo puede emplearse para comprobar si el ajuste fino de unlearning degrada tareas generales de generación de texto en comparación con el modelo base.
- Estudio de la fiabilidad de la selección de checkpoints: al haberse seleccionado retrospectivamente sobre el benchmark y sin validación independiente, es un caso de estudio útil sobre sesgo de selección en evaluaciones de unlearning.
- Integración en pipelines de text-generation-inference: los tags indican compatibilidad con TGI y endpoints, por lo que puede desplegarse como servicio de generación de texto para pruebas internas de inferencia.
- Base para experimentos de cuantización: con 6,7 mil millones de parámetros y pesos safetensors, el checkpoint puede convertirse a GGUF u otros formatos para estudiar el efecto de la cuantización en la retención de conocimiento tras el unlearning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente declara que el umbral de retención se ha satisfecho ("Retain threshold satisfied: True") y que la selección se hizo retrospectivamente sobre el benchmark MUSE-News, sin cifras concretas ni partición de validación independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: con 6,7 mil millones de parámetros, en fp16 se requieren aproximadamente 13,5 GB de VRAM solo para los pesos; en cuantización de 8 bits, alrededor de 7 GB; en 4 bits, alrededor de 4 GB (estimaciones basadas en el tamaño de parámetros, no en datos publicados del modelo).
- GPU recomendadas: para fp16, GPU con 16 GB o más, como A100 40/80 GB, H100 o RTX 4090 (24 GB); para cuantización de 4 bits, GPU consumer de 8 GB o más.
- Cabe en GPU consumer: sí, en RTX 4090 en fp16 y en tarjetas de 8-12 GB con cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag text-generation-inference) y endpoints del Hub (tag endpoints_compatible). No se documentan soporte explícito para llama.cpp, Ollama o vLLM, aunque al ser arquitectura Llama son compatibles en principio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unl-reset/muse-ratio-news-ihl_embed-lr1e-4-s42 | 6.738.415.616 | no disponible | sin benchmarks publicados; umbral de retención satisfecho segun el autor | llama2 | Hugging Face (0 descargas, 0 likes) |
| muse-bench/MUSE-news_target (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Llama 2 7B (familia de referencia) | ~6,7 mil millones | no disponible en esta ficha | no disponible en esta ficha | llama2 | ampliamente disponible |

La comparación cuantitativa con alternativas no es posible con la información disponible: no hay métricas publicadas del checkpoint ni del modelo base, y el campo de idiomas y contexto está vacío. La única referencia estructural es la familia Llama de ~7B, con la que comparte tamaño y licencia llama2.

## Limitaciones y advertencias

- El autor advierte explícitamente de que este modelo experimental no garantiza la eliminación de ningún dato concreto.
- La selección del checkpoint se realizó retrospectivamente sobre el benchmark y sin partición de validación independiente, lo que introduce sesgo de selección y hace que las métricas de retención declaradas deban interpretarse con cautela.
- La licencia llama2 impone restricciones de uso comercial y obligaciones adicionales (política de uso aceptable, atribución); es necesario revisar los términos de la licencia Llama 2 antes de cualquier despliegue en producción.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni longitud de contexto, lo que impide evaluar su comportamiento multilingüe o en contextos largos.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un ajuste fino sobre un modelo de ~7B sin benchmarks publicados, no hay evidencia de su fiabilidad factual.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026, por lo que no existe validación por parte de la comunidad.
- No se documentan formatos de cuantización ni soporte verificado en motores de inferencia distintos de transformers y TGI.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/muse-ratio-news-ihl_embed-lr1e-4-s42
- Modelo base: https://huggingface.co/muse-bench/MUSE-news_target
- Dataset: https://huggingface.co/datasets/muse-bench/MUSE-News
- Resultado de búsqueda web no relevante (Vinted): https://www.vinted.fr/help/103-se-connecter?msockid=20331c623b7a63fd0ed204563a266262
