# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B

## Resumen

Qwen3-1.7B-Distilled-30B-A3B es un modelo de lenguaje causal de 1,7B parámetros derivado de Qwen/Qwen3-1.7B mediante destilación de conocimiento (knowledge distillation) desde el modelo profesor Qwen/Qwen3-30B-A3B-Instruct-2507. Lo desarrolla el usuario reaperdoesntknow en colaboración con Convergent Intelligence LLC (Research Division), y está orientado a razonamiento STEM con énfasis en la estructura de las demostraciones (proof structure) en matemáticas, física, ingeniería y biología.

El modelo se entrenó sobre 6.122 muestras de chain-of-thought STEM procedentes de 10 datasets de dominio específico (física, álgebra lineal, electromagnetismo, biología molecular, fisiología, mecánica clásica, ecuaciones diferenciales, ingeniería y matemáticas). Su principal innovación es una metodología de destilación informada por discrepancia (DISC v3), que pondera dinámicamente los tokens de "pivote" del razonamiento, suaviza singularidades de alta entropía del estudiante y monitoriza la deriva estructural mediante energía de discrepancia.

Es relevante porque demuestra que un modelo de 1,7B parámetros puede adquirir capacidades de razonamiento estructurado de un profesor MoE de 30B (3B activos) con una fracción mínima del coste computacional, y está pensado para despliegue en edge y entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3 causal language model (transformer decoder-only) |
| Parámetros totales | ~2.031M (2.031.739.904 según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens en entrenamiento; no se especifica la ventana máxima en inferencia |
| Tipos de cuantización | bf16 (precisión de entrenamiento); no se documentan otras |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de la familia Qwen3, con ~2.031M parámetros en bf16. Se destiló desde Qwen/Qwen3-30B-A3B-Instruct-2507 (profesor MoE) sobre 6.122 muestras de chain-of-thought STEM, de las cuales 5.815 fueron de entrenamiento y 307 de evaluación. El entrenamiento se realizó a 1 época, con batch size efectivo 8 (gradient accumulation 8), optimizador AdamW, learning rate 1,5e-5 con decaimiento coseno y 30 pasos de warmup, gradient clipping 1.0 y temperatura de destilación 2.0.

La innovación técnica principal es la destilación informada por discrepancia (DISC v3), que aplica tres operadores sobre la dinámica de entrenamiento: (1) KD ponderada por discrepancia a nivel de token, donde la secuencia de divergencia KL entre profesor y estudiante se trata como una señal y se amplifican (3,0×) los tokens con saltos locales grandes (umbral mean + 2σ), que corresponden a pivotes del razonamiento; (2) suavizado DG-Limit para tokens del estudiante con entropía elevada (umbral mean + 1σ), reemplazando sus logits por una media de vecindad de 3 tokens antes de calcular la KD; y (3) regularización por energía de discrepancia (λ = 0,02), que penaliza la degradación estructural aunque la pérdida media baje. La función de pérdida combina CE ponderada por proof (α_ce = 0,55, con peso que decae de 2,5× a 1,5× a lo largo del entrenamiento) y KD ponderada por discrepancia (α_kd = 0,45).

## Capacidades

- Generación de texto en inglés con razonamiento estructurado tipo chain-of-thought.
- Razonamiento matemático y científico con énfasis en la estructura de demostraciones (proof-weighted training).
- Resolución de problemas de física, matemáticas, ingeniería, biología molecular, fisiología, mecánica clásica, electromagnetismo, álgebra lineal y ecuaciones diferenciales.
- Generación de derivaciones paso a paso con formato `Proof:` ... `Final Answer:`.
- Conversación multi-turno (tag "conversational").
- Orientado a despliegue en edge (tag "edge").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible explícitamente; el entrenamiento en CoT sugiere capacidad de razonamiento multi-paso, pero no se documenta soporte de agentes.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo "thinking" con etiquetas think: no se menciona en la model card.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Tutoría STEM automatizada: el modelo puede generar derivaciones paso a paso en física, matemáticas e ingeniería, con especial atención a la estructura de la prueba, lo que lo hace adecuado para asistentes educativos que necesitan explicar el "por qué" de cada paso y no solo la respuesta final.
- Generación de soluciones de problemas de libros de texto: entrenado sobre datasets CoT de mecánica clásica, electromagnetismo y ecuaciones diferenciales, puede resolver ejercicios típicos de grado universitario con la derivación completa.
- Despliegue en dispositivos edge y entornos con VRAM limitada: con ~1,7B parámetros en bf16, cabe en GPUs consumer (por ejemplo, RTX 3060/4060 con 8-12 GB) y permite inferencia local sin depender de la nube.
- Prototipado rápido de pipelines de razonamiento científico: al ser un modelo pequeño y con licencia Apache 2.0, se puede integrar en notebooks y scripts de investigación para experimentar con destilación y evaluar técnicas CoT.
- Asistente de resolución de problemas en entornos offline o air-gapped: su tamaño reducido y su formato safetensors estándar permiten desplegarlo con transformers en infraestructura sin conexión a internet.
- Generación de explicaciones didácticas de conceptos de álgebra lineal y biología molecular: los datasets de entrenamiento cubren estas áreas con muestras CoT específicas, lo que permite obtener explicaciones detalladas de procedimientos y conceptos.
- Evaluación de técnicas de destilación: el modelo sirve como caso de estudio reproducible de la metodología DISC v3 para investigadores que quieran comparar enfoques de destilación de profesores MoE a estudiantes densos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4 GB en bf16 (2.031M parámetros × 2 bytes ≈ 4,06 GB), más overhead de activaciones y KV cache; ~2,5 GB en cuantización de 8 bits y ~1,5 GB en 4 bits (estimaciones orientativas, no documentadas por el autor).
- GPU recomendadas: cualquier GPU con ≥6 GB de VRAM para bf16; RTX 3060, RTX 4060, RTX 4070, A10, L4 para producción; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y superiores; en GPUs de 6-8 GB puede requerir cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se documenta soporte explícito de llama.cpp, Ollama ni vLLM, aunque al ser un modelo Qwen3 en safetensors es probable que sean compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B | ~2,03B | 1.024 (entrenamiento) | Apache 2.0 | Hugging Face | Destilado de Qwen3-30B-A3B-Instruct-2507 con DISC v3 |
| Qwen/Qwen3-1.7B (base) | ~2,03B | no disponible | Apache 2.0 | Hugging Face | Modelo base sin destilación STEM |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (profesor) | 30B totales / 3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face | Profesor MoE, mucho mayor coste de inferencia |
| Modelos STEM de ~1-2B (por ejemplo, destilados de Qwen2.5) | ~1-2B | no disponible | variable | Hugging Face | Alternativas de tamaño similar; no se dispone de comparación directa en la información |

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Ventana de contexto de entrenamiento de solo 1.024 tokens, lo que limita el razonamiento sobre problemas largos o conversaciones extensas.
- Entrenado con 1 sola época sobre 6.122 muestras, lo que puede provocar sobreajuste a los dominios cubiertos y escasa generalización fuera de ellos.
- Riesgo de alucinación en problemas STEM fuera de la distribución de los datasets de entrenamiento (física, matemáticas, ingeniería, biología); no se han publicado evaluaciones de fiabilidad.
- El modelo está orientado a proof structure y formato `Proof:` / `Final Answer:`; fuera de ese formato puede degradarse.
- No se documenta soporte de tool calling, agentes ni modo thinking con etiquetas think.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se distribuye "tal cual".
- El tamaño del repo (12,2 GB) es desproporcionado respecto a los ~4 GB de pesos en bf16, lo que puede indicar la presencia de checkpoints intermedios u otros artefactos; conviene revisar los archivos antes de descargar.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento frente al modelo base o al profesor.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Datasets de entrenamiento (prefijo `0xZee/` en Hugging Face): dataset-CoT-Theoretical-Mechanics-307, dataset-CoT-Linear-Algebra-667, dataset-CoT-Electromagnetism-580, dataset-CoT-Molecular-Biology-71, dataset-CoT-Physiology-114, dataset-CoT-Classical-Mechanics-343, dataset-CoT-Differential-Equations-636, dataset-CoT-Physics-2254, dataset-CoT-Engineering-574, dataset-CoT-mathematics
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
