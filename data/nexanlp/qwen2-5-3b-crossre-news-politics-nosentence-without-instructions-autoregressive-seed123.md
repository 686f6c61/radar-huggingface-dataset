# NexaNLP/qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed123

## Resumen

El modelo `qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed123` es un ajuste fino completo (full fine-tuning) de Qwen2.5-3B-Instruct publicado por el usuario NexaNLP en Hugging Face. Su propósito es especializarse en tareas de extracción de relaciones sobre el dataset `fahmidiqbal/crossre_without_instructions_news-politics`, correspondiente a CrossRE en los dominios de noticias y política, con un formato de entrada sin el prefijo "Sentence:" y sin instrucciones.

El ajuste es de tipo autoregresivo, sin modo de razonamiento explícito, y se ha entrenado con la semilla 123. El repositorio incluye diez condiciones de evaluación guardadas en el directorio `evaluation/`. El modelo se publica como artefacto de investigación: tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye licencia propia explícita, remitiendo a la licencia del modelo base Qwen2.5-3B-Instruct.

Por su tamaño (3.085.938.688 parámetros) y su naturaleza de adaptación a una tarea concreta de extracción de relaciones, es relevante para investigadores que quieran reproducir experimentos de CrossRE con un Qwen2.5-3B-Instruct ajustado y comparar resultados frente a variantes con y sin instrucciones o con distintos prefijos de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-3B-Instruct, según su model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización GGUF/INT8 no publicada) |
| Idiomas soportados | no disponibles (el modelo base Qwen2.5-3B-Instruct soporta múltiples idiomas) |
| Licencia | no disponible (el autor indica seguir la licencia del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2, un transformer decoder-only de tipo solo-decodificador con mecanismo de atención completo, heredada de Qwen2.5-3B-Instruct. Sobre esa base se ha realizado un full fine-tuning, es decir, actualización de todos los parámetros, no un ajuste con LoRA o adaptadores. El entrenamiento se ha llevado a cabo sobre el dataset `fahmidiqbal/crossre_without_instructions_news-politics`, una versión del corpus CrossRE sin instrucciones y sin el prefijo "Sentence:", centrada en los dominios de noticias y política.

El proceso se ejecutó con la semilla 123 y sin recetas de RLHF/DPO adicionales documentadas en la model card. La model card menciona que "All ten evaluation conditions are saved in evaluation/", lo que indica que el autor ha preservado diez configuraciones de evaluación junto al modelo, aunque no se detallan métricas ni resultados. No se documentan innovaciones técnicas propias (decodificación especulativa, atención lineal o modos de razonamiento); el único rasgo destacable es la variante de formato de entrada sin instrucciones ni prefijo "Sentence:", que condiciona cómo debe invocarse el modelo en inferencia.

## Capacidades

- Generación de texto autoregresiva para tareas de extracción de relaciones (Relation Extraction, CrossRE).
- Especialización en dominios de noticias y política, según el dataset de ajuste.
- Ajuste orientado a entradas sin instrucciones y sin prefijo "Sentence:", por lo que se espera que responda mejor a ese formato concreto que a instrucciones en lenguaje natural.
- Herencia de capacidades del modelo base Qwen2.5-3B-Instruct: generación de texto, razonamiento básico, código y multilingüismo residual.
- No se documenta soporte específico de tool calling, function calling, agentes, razonamiento multi-paso, visión o audio en la model card del ajuste.
- No se documenta modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Extracción de relaciones en corpus periodísticos: el modelo se puede aplicar a noticias en inglés etiquetadas para identificar entidades y relaciones entre ellas, siguiendo el esquema de CrossRE en los dominios de noticias y política para los que fue ajustado.
- Reproducción de experimentos académicos de CrossRE: gracias a las diez condiciones de evaluación guardadas en `evaluation/` y a la semilla fija (123), permite replicar y comparar resultados frente a otros ajustes del mismo base model.
- Evaluación comparativa de formatos de entrada: su condición de "nosentence" y "without-instructions" permite aislar el efecto del prefijo "Sentence:" y de las instrucciones en tareas de relation extraction, contrastándolo con variantes instructivas.
- Pipeline de anotación semiautomática en redacciones de noticias: el modelo puede generar candidatos de relaciones entre entidades para que un revisor humano los valide, reduciendo el coste de anotación en textos informativos.
- Construcción de datasets derivados: la salida del modelo puede usarse como propuesta inicial en procesos de etiquetado de relaciones sobre noticias políticas, siempre con revisión humana.
- Investigación de dominio en NLP social: análisis de cómo se estructuran las relaciones en textos sobre política y noticias, con un modelo pequeño (3B) desplegable en una sola GPU de consumo.
- Punto de partida para nuevos ajustes: al ser un full fine-tuning reproducible con semilla documentada, sirve como baseline para investigaciones posteriores sobre variantes de CrossRE o sobre otros dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las diez condiciones de evaluación están guardadas en `evaluation/`, pero no se incluyen métricas ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,2 GB de pesos (3,085 M de parámetros) más activaciones y cached de KV, por lo que se recomienda al menos 8 GB de VRAM en precisión completa.
- En cuantización 8 bits: en torno a 3,5–4 GB de VRAM; en cuantización 4 bits: en torno a 2–2,5 GB, si bien el repositorio solo publica safetensors y no GGUF oficial.
- GPU recomendadas para fp16: NVIDIA RTX 3080/3090, RTX 4070/4080/4090, A10, L4 o superiores. Para mayor throughput, A100 40/80 GB o H100.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en fp16, y en 4–6 GB con cuantización 4/8 bits (cuantización a generar por el usuario).
- Opciones de despliegue: transformers (PyTorch) con safetensors, vLLM para serving de alto throughput, llama.cpp u Ollama si se convierte a GGUF, TGI para despliegue en servidor. No hay artefactos GGUF ni ONNX oficiales.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán de la GPU y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en CrossRE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed123 | 3,086 M | no disponible | no publicado | no disponible (hereda la del base) | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-3B-Instruct (base) | 3,086 M | no disponible en esta ficha | no disponible | licencia de Qwen2.5 | Hugging Face, ampliamente descargado |
| Otras variantes NexaNLP de CrossRE sobre Qwen2.5-3B (con instrucciones, con prefijo "Sentence:", otras semillas) | 3,086 M | no disponible | no disponible | no disponible | asumidos por nomenclatura, no verificados en esta búsqueda |
| Modelos de extracción de relaciones de mayor tamaño (p. ej. variantes 7B) | no disponible | no disponible | no disponible | no disponible | no verificadas en esta búsqueda |

La comparativa se limita por la ausencia de métricas publicadas y por no haberse recuperado información de los modelos alternativos en la búsqueda realizada.

## Limitaciones y advertencias

- Modelo muy especializado: su comportamiento fuera del formato exacto de entrada (sin instrucciones, sin prefijo "Sentence:") y fuera del dominio noticias-política puede degradarse de forma notable.
- Riesgo de alucinación inherente a los modelos de 3B en tareas generativas; en extracción de relaciones conviene validar las salidas y no confiar en ellas sin revisión.
- No se documentan sesgos específicos, pero al estar ajustado sobre noticias políticas puede reflejar sesgos de cobertura mediática presentes en el corpus.
- Licencia no explícita en el repositorio; el autor remite a la licencia del modelo base Qwen2.5-3B-Instruct, por lo que antes de uso comercial debe verificarse dicha licencia y los términos del dataset `fahmidiqbal/crossre_without_instructions_news-politics`.
- Repositorio sin descargas ni likes y con fecha de creación muy reciente (2026-12-24); no hay evidencia de validación por la comunidad.
- No se han publicado benchmarks propios ni métricas de las diez condiciones de evaluación mencionadas, por lo que no es posible verificar el rendimiento real del ajuste.
- El tamaño del repositorio (6,2 GB) sugiere pesos en precisión superior a fp16 o la inclusión de material adicional de evaluación; no se detalla su contenido.
- Ausencia de artefactos cuantizados oficiales: cualquier despliegue con cuantización requiere conversión manual y validación posterior.
- No se documenta tokenizador, plantilla de prompt ni longitud de contexto efectiva para esta variante; debe consultarse la model card de Qwen/Qwen2.5-3B-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/NexaNLP/qwen2.5-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed123
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de ajuste: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
- No se han recuperado en la búsqueda otros enlaces (papers, blogs, repos, demos) para esta ficha.
