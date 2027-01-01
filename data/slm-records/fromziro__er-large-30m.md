# SLM-Records/fromziro__Er-Large-30M

## Resumen

Er-Large-30M es un modelo de lenguaje pequeño (SLM) de 31.944.632 parámetros desarrollado por Paul Courneya y Jonathon LY dentro de la familia "Er" del proyecto SLM-Records (vinculado a fromziro y Harley-ml). Se trata de un modelo de generación de texto en inglés entrenado desde cero (fromzero) sobre 34,8 mil millones de tokens procedentes de nueve fuentes, con una arquitectura tipo Qwen3.5 de 16 capas, tamaño oculto 408, 12 cabezas de atención y 3 cabezas KV (GQA), y una ventana máxima de 768 posiciones.

Su relevancia es fundamentalmente de investigación: sirve como referencia reproducible para estudiar el escalado de modelos por debajo de 50M de parámetros, el efecto del filtrado educativo en los datos de entrenamiento y el comportamiento de arquitecturas modernas (atención agrupada, tokenizador reducido de 2.564 tokens) en presupuestos de cómputo mínimos. El autor documenta explícitamente sus limitaciones: el modelo no conversa, no razona, no programa ni responde preguntas de forma fiable, y sus puntuaciones en benchmarks apenas superan el azar en varias tareas.

El entrenamiento completo requirió 116 horas sobre dos NVIDIA RTX 5070, lo que lo convierte en un caso práctico de entrenamiento de un LM desde cero en hardware de consumo. La licencia declarada es Apache 2.0, aunque la model card remite a un archivo LICENSE.txt adicional que debe leerse antes de usar, distribuir, vender o modificar el software.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer decoder-only con GQA) |
| Parámetros totales | 31.944.632 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 768 posiciones (max_position_embeddings) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; la model card no detalla cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (con LICENSE.txt adicional referenciado en la model card) |
| Formato de pesos | safetensors |

Detalles adicionales de arquitectura recogidos en la model card:

| Hiperparámetro | Valor |
|---|---|
| Hidden size | 408 |
| Número de capas | 16 |
| Intermediate size | 1.101 (expansión 2,7x) |
| Cabezas de atención | 12 |
| Cabezas KV | 3 |
| Head dim | 34 |
| Tamaño de vocabulario | 2.564 |
| Max position embeddings | 768 |
| Dtype de entrenamiento | bfloat16 |

## Arquitectura y entrenamiento

El modelo sigue el diseño Qwen3.5, un transformer decoder-only con atención agrupada por consultas (12 cabezas de consulta y 3 cabezas KV, con dimensión de cabeza 34). El vocabulario es inusualmente pequeño (2.564 tokens), lo que reduce mucho el coste de la capa de embeddings y de la proyección de salida, y explica que 31,9M de parámetros sean suficientes para una red de 16 capas con hidden size 408. El bloque MLP expande la dimensión intermedia a 1.101 (2,7 veces el hidden size). La ventana máxima es de 768 tokens, coincidente con la longitud de secuencia usada en entrenamiento.

El entrenamiento consumió 34,8B de tokens en una única época (1 epoch), con secuencia de 768, batch global de 64 y batch local de 32 con 2 pasos de acumulación de gradiente. El optimizador fue AdamW (betas 0,9 y 0,95) con un scheduling WSD (warmup 2%, fase estable 73%, decay 25%), learning rate máximo 2,3e-3 y mínimo 0, clipping de gradiente 1,0 y gradient checkpointing activado. El split de evaluación fue del 0,25%. La pérdida final fue 2,137 en entrenamiento y 1,844 en validación. El entrenamiento se realizó en bfloat16 sobre dos NVIDIA RTX 5070, con la tokenización en un AMD Ryzen 5 2600. No se documenta RLHF, DPO ni ajuste por instrucciones.

La composición del dataset es la siguiente:

| Fuente | GB | Porcentaje | Descripción |
|---|---:|---:|---|
| FineWeb-edu | 35,0 | 28,2% | Common Crawl filtrado por calidad educativa |
| DCLM-Edu | 20,0 | 16,1% | Webtext filtrado por calidad educativa |
| The Pile Deduped | 20,0 | 16,1% | Dataset amplio y diverso de 23 fuentes |
| FineWeb-HQ | 20,0 | 16,1% | Webtext filtrado por conocimiento |
| FineMath | 13,0 | 10,5% | Common Crawl filtrado en matemáticas |
| Cosmopedia-v2 | 7,0 | 5,6% | Libros de texto sintéticos |
| Wikipedia | 5,0 | 4,0% | Artículos de Wikipedia |
| NpSetPython-Edu | 3,5 | 2,8% | Código Python normalizado |
| Misc | 0,6 | 0,5% | LessWrong, configuración de HF, model cards y dataset cards |

## Capacidades

- Generación de texto libre en inglés a partir de un prefijo, con decodificación configurable (temperatura 0,7, top-p 0,95, top-k 30, repetition penalty 1,2 según el ejemplo de inferencia de la model card).
- Continuación de texto y modelado de lenguaje puro; es la tarea para la que fue entrenado y evaluado.
- Cierta señal en tareas elementales de matemática aritmética (ArithMark-2.0, media 32,56%), por encima del azar en algunos errores, aunque con margen pequeño.
- Señal débil en tareas de sentido común y recuperación de conocimiento de opción múltiple (ver sección de benchmarks).
- No soporta tool calling ni function calling: no hay ajuste por instrucciones documentado.
- No soporta agentes ni razonamiento multi-paso: la model card indica expresamente que no puede razonar.
- No soporta conversación multi-turno ni modo chat.
- No soporta visión, audio ni multimodalidad.
- No hay modo de razonamiento ni etiquetas think documentadas.
- Multilingüismo: únicamente inglés declarado en los metadatos.

## Casos de uso

- Investigación sobre scaling a pequeña escala: entrenar y evaluar arquitecturas Qwen3.5 con 32M de parámetros a partir de 34,8B de tokens permite estudiar curvas de pérdida, efectos del WSD y del filtrado educativo en presupuestos de cómputo de dos GPU de consumo.
- Reproducción como baseline académico: el modelo publica pérdida de train y validación, hiperparámetros completos y composición de dataset, por lo que puede replicarse o compararse con otros SLM de tamaño similar en el Open SLM Leaderboard.
- Fine-tuning descendente: su licencia Apache 2.0 y su pequeño tamaño permiten ajustarlo con LoRA o fine-tuning completo en una sola GPU para dominios restringidos, como clasificación de texto o generación muy acotada.
- Despliegue en dispositivos con recursos mínimos: 32M de parámetros en safetensors ocupan unos 0,1 GB, por lo que caben en CPU, Raspberry Pi o microcontroladores con memoria suficiente; útil para experimentos de inferencia embebida.
- Pruebas de pipeline de evaluación: sirve como modelo "juguete" para validar harness de evaluación de benchmarks (ARC, HellaSwag, PiQA, BoolQ, Winogrande) o de integración con transformers y vLLM/llama.cpp sin consumir presupuesto de GPU.
- Tokenizador de vocabulario reducido como objeto de estudio: su vocabulario de 2.564 tokens permite investigar el efecto del tamaño de vocabulario en la eficiencia de entrenamiento y en la calidad de la generación en modelos de menos de 100M.
- Generación creativa y de texto exploratoria: la model card sugiere su uso "por diversión"; puede emplearse para muestrear continuaciones de texto no factuales en demostraciones didácticas de cómo un modelo pequeño reproduce el estilo de sus datos.

## Benchmarks y rendimiento

Resultados publicados en la model card (tareas de opción múltiple, porcentaje de acierto frente a la probabilidad al azar):

| Tarea | Valor | Azar |
|---|---:|---:|
| ARC Challenge | 22,17% | 25,00% |
| ARC Easy | 37,54% | 25,00% |
| BoolQ | 58,32% | 50,00% |
| HellaSwag | 30,52% | 25,00% |
| PiQA | 60,12% | 50,00% |
| SciQ | 64,00% | 25,00% |
| SWAG | 46,75% | 25,00% |
| OpenbookQA | 28,60% | 25,00% |
| Winogrande | 51,30% | 50,00% |

ArithMark-2.0 (aritmética con distintos números de operaciones):

| Categoría | Precisión |
|---|---:|
| ops = 1 | 33,52% |
| ops = 2 | 36,53% |
| ops = 3 | 24,20% |
| Media | 32,56% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de comparativas numéricas con otros modelos en la información disponible, más allá del enlace al leaderboard Open SLM de AxiomicLabs.

## Requisitos de hardware

- VRAM estimada: con 31.944.632 parámetros, en bfloat16/float16 los pesos ocupan aproximadamente 64 MB, y en fp32 unos 128 MB. La memoria de activación es mínima con contexto de 768 tokens.
- GPU recomendadas: no requiere GPU; el ejemplo de inferencia de la model card selecciona automáticamente CUDA, MPS o CPU. Para experimentos de entrenamiento se usaron dos NVIDIA RTX 5070, aunque cualquier GPU con al menos 2-4 GB de VRAM puede cargar el modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (RTX 3060, 4090, etc.), e incluso en CPU, Apple Silicon (MPS) o dispositivos embebidos.
- Opciones de despliegue: PyTorch + transformers es la vía documentada. No hay archivos GGUF ni configuraciones de vLLM, llama.cpp, Ollama o TGI publicadas; técnicamente podría convertirse a GGUF, pero no está publicada la conversión.
- Latencia y throughput: no disponibles en la información proporcionada. Dado el tamaño, una forward pass en GPU de consumo es del orden de milisegundos, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Benchmarks disponibles |
|---|---|---|---|---|---|
| Er-Large-30M | 31,9M | 768 | apache-2.0 | en | ARC Easy 37,54%; HellaSwag 30,52%; SciQ 64,00% |
| Modelos de la familia Er (mismo tokenizador/dataset/tokens) | no disponible | no disponible | apache-2.0 (asumido) | en | no disponible |
| Modelos del Open SLM Leaderboard de AxiomicLabs | no disponible | no disponible | no disponible | no disponible | comparativa referenciada, no extraída |

No se dispone de tablas comparativas con modelos concretos (por ejemplo, de la familia SmolLM o Pythia) en la información proporcionada; el autor enlaza al [Open SLM Leaderboard](https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard) como referencia para comparaciones con SLM similares.

## Limitaciones y advertencias

- La model card declara explícitamente: "Cannot chat, reason, code, or answer questions".
- "Almost always unfactual": el modelo no debe usarse para generación factual ni para tareas de conocimiento.
- Sin capacidad de manejo de contexto largo: la ventana máxima es de 768 tokens, y no hay mecanismos de extrapolación documentados.
- Rendimiento inferior o al nivel del azar en varias tareas de sentido común (ARC Challenge 22,17% frente al 25% al azar; OpenbookQA 28,60% frente al 25%).
- Sesgos: al entrenarse sobre Common Crawl filtrado y Wikipedia sin RLHF ni instrucciones, hereda los sesgos de esas fuentes; no se documenta análisis de sesgo ni mitigación.
- Riesgo de alucinación alto por el propio reconocimiento del autor de que es "casi siempre no factual".
- Restricciones de licencia: la licencia del repositorio es Apache 2.0, pero la model card exige leer antes de usar, distribuir, vender o modificar el software un LICENSE.txt adicional; conviene revisar ese archivo antes de uso comercial, ya que podría contener términos distintos.
- Sin datos de pipeline de inferencia en los metadatos de Hugging Face ("Pipeline: no disponible"): hay que cargarlo manualmente con transformers.
- El ejemplo de código de la model card está truncado en la información disponible; la sección "Generation Sample" aparece vacía.
- Es un modelo experimental y de investigación, no un producto listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/fromziro__Er-Large-30M
- Versión del autor referenciada en la model card: https://huggingface.co/fromziro/Er-Large-30M
- Licencia referenciada: https://huggingface.co/fromziro/Er-Large-30M/blob/main/LICENSE.txt
- Open SLM Leaderboard (AxiomicLabs): https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
