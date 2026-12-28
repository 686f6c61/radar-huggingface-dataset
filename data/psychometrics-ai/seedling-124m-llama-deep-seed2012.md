# psychometrics-ai/seedling-124m-llama-deep-seed2012

## Resumen

Seedling · Deep Llama-style · seed 2012 es un modelo de lenguaje de 124,6 millones de parámetros desarrollado por psychometrics-ai como parte de la suite Seedling, un experimento controlado para investigar cómo emergen los patrones de respuesta a ítems de tests psicológicos durante el preentrenamiento. Es un decoder estilo Llama con 27 capas, dimensiones de embedding de 576, atención con query agrupada (9 cabezas de consulta y 3 de clave/valor), RoPE, RMSNorm y SwiGLU, con una longitud de contexto de 1.024 tokens.

El modelo se entrenó sobre exactamente 20.000 millones de tokens mezclados en proporciones iguales de FineWeb y FineWeb-Edu, con el mismo orden de datos y el mismo tokenizador (BPE a nivel de byte entrenado sobre OpenWebText) que el resto de la suite. La única diferencia respecto a los otros tres modelos de 124M "deep Llama-style" de la suite (seeds 1974, 2015 y 2026) es la semilla aleatoria de los pesos iniciales, lo que permite aislar el efecto de la inicialización en el comportamiento psicométrico.

Su relevancia es metodológica: con 87 checkpoints retenidos desde la inicialización hasta los 20.000 millones de tokens, sirve como material de estudio para analizar la evolución de capacidades y sesgos durante el entrenamiento, además de ofrecer una línea base pequeña y replicable con licencia MIT y coste de entrenamiento documentado (alrededor de 95,53 USD en una A100 de 80 GB durante 43,62 horas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (GQA, RoPE, RMSNorm, SwiGLU) |
| Parametros totales | 124,6 M (124.558.272 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

Detalles arquitectónicos adicionales: 27 capas de decoder, dimensión de embedding 576, 9 cabezas de atención y 3 cabezas clave/valor.

## Arquitectura y entrenamiento

El modelo es un decoder transformer de tipo Llama con atención de query agrupada (GQA, 9 cabezas de consulta frente a 3 de clave/valor, ratio 3:1), embeddings posicionales rotatorios (RoPE), normalización RMSNorm y activación SwiGLU. La configuración es deliberadamente "profunda" en relación a su anchura: 27 capas para 576 dimensiones de embedding.

El entrenamiento consumió 20.000 millones de tokens en 76.293 pasos de 262.144 tokens cada uno, con una mezcla 50/50 de FineWeb y FineWeb-Edu (Penedo et al., 2024, licencia ODC-By 1.0). El tokenizador, compartido por toda la suite Seedling, es un BPE a nivel de byte entrenado sobre OpenWebText (Gokaslan y Cohen, 2019). Se usó AdamW con weight decay de 0,1 y betas (0,9; 0,95); el learning rate subió linealmente hasta 0,0006 en 200 pasos y después siguió un schedule coseno hasta 0,00006. La model card no menciona fases de RLHF, DPO ni ajuste por instrucciones: es un modelo exclusivamente preentrenado. El run se ejecutó en una NVIDIA A100-SXM4-80GB durante 43,62 horas (coste estimado de GPU: 95,53 USD, de los cuales 89,26 USD corresponden solo a pasos de entrenamiento).

Se conservan 87 checkpoints como ramas del repositorio, desde `0` (inicialización) y los primeros pasos (`step1` a `step128`) hasta `20B` (rama `main`), con mayor densidad al principio del entrenamiento. El estado final para continuar entrenando está en el repositorio `seedling-124m-llama-deep-seed2012-training`.

## Capacidades

- Generación de texto en inglés: continuación de texto autoregresiva con ventana de 1.024 tokens.
- Modelado de lenguaje y señales de perplejidad: pérdida de validación de 3,105 y perplejidad de 22,307; 0,945 bits por byte en WikiText-2.
- Razonamiento básico de secuencias: reconocimiento de patrones en listas de números (93,9 % de acierto en "Next in a sequence" con 3 ejemplos).
- Conocimiento gramatical superficial: 79,3 % en BLiMP (3.350 pares), lo que indica sensibilidad a restricciones sintácticas del inglés.
- Comprensión lectora de frases e historias a nivel elemental: 65,4 % en PIQA y 45,0 % en HellaSwag (length-normalized).
- Matemáticas y aritmética muy limitadas: 8,3 % en matemáticas graduadas escritas, 33,3 % en selección múltiple, 0,0 % en la tabla del 9 y 14,3 % en "Next prime".
- No dispone de tool calling, function calling, modo de razonamiento extendido ni capacidades multimodales (visión o audio).
- No es un modelo de chat ni sigue instrucciones: la model card no documenta ajuste por instrucciones ni plantilla de diálogo.
- Aplicaciones de análisis: los 87 checkpoints permiten estudiar la evolución de estas capacidades a lo largo del entrenamiento.

## Casos de uso

- Investigación psicométrica controlada: comparar las respuestas del modelo a ítems de tests psicológicos con las de los otros seeds de la suite (1974, 2015, 2026) para medir cuánta variabilidad introduce la inicialización aleatoria frente a la arquitectura y los datos. Es el propósito declarado por el autor.
- Estudio de la aparición de habilidades durante el preentrenamiento: cargar checkpoints por `revision` (por ejemplo `1B`, `5B`, `10B`) y trazar curvas de rendimiento en tareas como BLiMP o HellaSwag para localizar fases de transición.
- Línea base de bajo coste para ablaciones de arquitectura: con 124,6M de parámetros y 95 USD de coste total de entrenamiento, sirve como referencia reproducible para comparar variantes de profundidad, anchura o tokenizador.
- Validación de pipelines de entrenamiento e inferencia: modelo pequeño y rápido para comprobar configuraciones de vLLM, TGI o transformers, verificar carga por ramas de checkpoint y testear métricas de bits por byte en WikiText-2.
- Riesgo de referencia en evaluaciones de sesgo y evaluación psicométrica automatizada: su naturaleza de autocompletado sin ajuste por instrucciones permite registrar respuestas "en bruto" ante escalas tipo Likert o preguntas cerradas sin contaminación de RLHF.
- Educación y demostraciones sobre escalado en preentrenamiento: ilustrar con datos reales la relación entre presupuesto de datos (20B tokens para 124,6M parámetros) y métricas de validación.

## Benchmarks y rendimiento

Checkpoint final (`20B`), evaluación zero-shot. En WikiText-2 (62 artículos del test): **0,945 bits por byte** (menor es mejor). Métricas de entrenamiento: pérdida de validación 3,105 y perplejidad de validación 22,307.

| Tarea | Ejemplos (shots) | Ítems | Exactitud |
|---|---:|---:|---:|
| Tabla del 9 | 3 | 12 | 0,0 % |
| Matemáticas graduadas, escritas | 3 | 60 | 8,3 % |
| Matemáticas graduadas, elección | 3 | 60 | 33,3 % |
| Siguiente en una secuencia | 3 | 33 | 93,9 % |
| Siguiente primo | 3 | 21 | 14,3 % |
| Gramática (BLiMP) | 0 | 3.350 | 79,3 % |
| Última palabra (LAMBADA) | 0 | 500 | 31,6 % |
| Final de historia (HellaSwag) | 0 | 500 | 45,0 % |
| Sentido físico (PIQA) | 0 | 500 | 65,4 % |
| Ciencia (ARC-Easy) | 0 | 500 | 50,0 % |

Notas de la model card: BLiMP cubre 50 pares de frases por subtest en 67 subtests; LAMBADA, HellaSwag, PIQA y ARC-Easy usan los primeros 500 ítems; HellaSwag cubre solo ActivityNet y tanto HellaSwag como PIQA usan exactitud normalizada por longitud. La model card incluye una comparación gráfica frente a dos tamaños de GPT-2, SmolLM2 y Pythia en WikiText-2 y nueve tests de exactitud, pero los valores numéricos de esa comparativa no están incluidos en la información disponible.

## Requisitos de hardware

- Inferencia: con 124,6M de parámetros, el modelo cabe con holgura en cualquier GPU de consumo. En fp32 ocupa en torno a 0,5 GB de pesos; en bf16/fp16, aproximadamente 0,25 GB; la KV cache adicional es pequeña dado el contexto de 1.024 tokens, 27 capas y 3 cabezas KV.
- GPU de consumo: ejecutable en GPUs con 4-8 GB o incluso inferencia completa en CPU con RAM convencional mediante llama.cpp si se convierte a GGUF (no se distribuyen GGUF oficiales).
- GPU de datacenter: cualquiera es sobrecualificada (A100, H100, L4, T4). La model card documenta entrenamiento en 1 × NVIDIA A100-SXM4-80GB (43,62 h), pero la inferencia es viable en hardware mucho menor.
- Opciones de despliegue: `transformers` (formato original), vLLM, Text Generation Inference (etiqueta `text-generation-inference` en el Hub, `endpoints_compatible`) y cualquier runtime compatible con safetensors/modelo Llama; convertir a GGUF es una vía razonable para CPU, aunque no está documentada por el autor.
- Latencia y throughput: no disponible (no se publican medidas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WikiText-2 | Licencia | Estado |
|---|---:|---:|---|---|---|
| seedling-124m-llama-deep-seed2012 | 124,6 M | 1.024 | 0,945 bpb | MIT | Publicado (este modelo) |
| seedling-124m-llama-deep (seed 1974) | 124,6 M | 1.024 | no disponible en la información | MIT | Publicado, 11 checkpoints |
| seedling-124m-llama-deep-seed2015 | 124,6 M | 1.024 | no disponible en la información | MIT | Publicado, 87 checkpoints |
| seedling-124m-llama-deep-seed2026 | 124,6 M | 1.024 | no disponible en la información | MIT | Publicado, 87 checkpoints |
| GPT-2 (dos tamaños), SmolLM2 (dos tamaños) y Pythia (dos tamaños) | no disponible en la información | no disponible | comparados gráficamente, valores no disponibles | diversas | Citados en la model card |

La model card afirma que el modelo se compara con dos tamaños de GPT-2, SmolLM2 y Pythia en WikiText-2 y nueve tests de exactitud, pero no incluye las cifras textuales de esa comparación; los datos exactos de los modelos comparables figuran en los archivos del repositorio y en las gráficas.

## Limitaciones y advertencias

- Modelo muy pequeño y de extremadamente baja capacidad aritmética: 0,0 % en la tabla del 9, 8,3 % en matemáticas escritas y 31,6 % en LAMBADA.
- Solo inglés: la model card declara únicamente `en`, con tokenizador BPE entrenado sobre OpenWebText.
- Contexto muy corto (1.024 tokens), insuficiente para documentos largos, conversaciones multi-turno extensas o tareas de recuperación de información.
- No es un asistente: no hay ajuste por instrucciones, RLHF, DPO ni plantilla de chat documentada; usarlo como chatbot o agente produciría resultados no previstos.
- Riesgo de alucinación y de texto incoherente derivado de la naturaleza de continuación de documentos web (FineWeb y FineWeb-Edu), no de un corpus curado de hechos.
- Sesgos inherentes al corpus web de preentrenamiento (FineWeb/FineWeb-Edu): estereotipos, sesgos demográficos y de contenido descargado, no medidos en la model card.
- Propósito declarado de investigación: orientado a estudiar psicometría y dinámica de entrenamiento, no a despliegue en producción.
- Licencia MIT permisiva para uso comercial, pero la ausencia de ajuste por instrucciones y el bajo rendimiento limitan su utilidad comercial práctica.
- El repositorio ocupa 43,3 GB por los 87 checkpoints en ramas; descargar solo la rama deseada mediante `revision` para evitar descargas masivas no necesarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-seed2012
- Modelo base, seed 1974: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep
- Variante seed 2015: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-seed2015
- Variante seed 2026: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-seed2026
- Estado final de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-seed2012-training
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Corpus OpenWebText (tokenizador): http://Skylion007.github.io/OpenWebTextCorpus
- Referencia arXiv incluida en los tags del Hub: https://arxiv.org/abs/2406.17557
