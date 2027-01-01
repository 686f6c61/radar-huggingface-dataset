# SLM-Records/LT-services__Tilia-Bractea-50M

## Resumen

Tilia Bractea-50M es un modelo de lenguaje base de 48,25 millones de parametros, preentrenado desde cero por LT Services. Es la tercera talla de la serie Bractea, la mas pequena de la familia Tilia, que incluye tambien Bractea-3M y Bractea-10M. El modelo emplea una arquitectura decoder-only con el diseno de Qwen3 (GQA, QK-norm, RoPE y SwiGLU), con 14 capas, ancho de 512 y FFN de 1.536.

El modelo se ha entrenado sobre 5.000 millones de tokens procedentes de una mezcla de conjuntos abiertos de alta calidad: ClimbMix, FineWeb-Edu, DCLM-Edu, FineWeb-HQ, DCLM-baseline, Cosmopedia, PleIAs SYNTH, StackExchange, FineMath, Orca-Math, OpenMathReasoning, OpenMathInstruct-2 y FinePhrase. Se ha utilizado un tokenizador BPE a nivel de byte propio de 8.192 tokens, compartido con las otras tallas de la serie.

Su relevancia radica en ser un caso de estudio de entrenamiento desde cero con recursos reducidos: un modelo de 50M de parametros, licencia Apache 2.0 y contexto de 1.024 tokens, orientado a experimentacion en procesamiento de lenguaje natural, investigacion sobre escalado de modelos pequenos y despliegue en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only, layout Qwen3 (GQA, QK-norm, RoPE, SwiGLU) |
| Parametros totales | 48.251.136 (embeddings atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos en fp32; compatible con cuantizacion estandar via transformers/GGUF si se convierte) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (fp32) |
| Capas / ancho / FFN | 14 / 512 / 1.536 |
| Cabezas | 8 query, 4 key-value |
| Tokenizador | BPE a nivel de byte, 8.192 tokens, entrenado desde cero |
| Tokens de entrenamiento | 5.000 millones |
| Precision | Precision mixta en entrenamiento, pesos almacenados en fp32 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con el layout de Qwen3: atencion con grouped-query attention (8 cabezas de consulta y 4 de clave-valor), QK-norm, embeddings rotatorios (RoPE) y activacion SwiGLU en las capas feed-forward. Consta de 14 capas con dimension oculta de 512 y FFN de 1.536. Los embeddings de entrada y salida estan atados, lo que permite mantener el total en 48,25M de parametros.

El entrenamiento se realizo desde cero sobre 5.000 millones de tokens, con el optimizador Muon para matrices y AdamW para el resto de parametros, usando un schedule warmup-stable-decay. El ultimo 20% de los pasos (1.000 millones de tokens) aplica un decaimiento lineal hasta el 5% de la tasa maxima sobre una mezcla con mayor peso de tutoriales, preguntas y respuestas y texto reescrito. La mezcla de datos incluye ClimbMix, conjuntos educativos filtrados (FineWeb-Edu, DCLM-Edu, FineWeb-HQ), web cruda (DCLM-baseline), libros y tutoriales (Cosmopedia), Q&A (PleIAs SYNTH, StackExchange), matematicas (FineMath, Orca-Math, OpenMathReasoning, OpenMathInstruct-2) y web reescrita (FinePhrase). Se eliminaron previamente los documentos con solapamiento con los conjuntos de test de HellaSwag, ARC y PIQA.

## Capacidades

- Generacion de texto en ingles a partir de un prompt continuado.
- Modelo base sin ajuste de instrucciones ni de seguridad: completa texto, no sigue instrucciones de forma fiable.
- Razonamiento aritmetico basico y resolucion de problemas matematicos elementales (evaluado en ArithMark-2 y ArithMark-3).
- Capacidad de modelado de lenguaje sobre dominios educativos, Q&A y tutoriales.
- No incluye tool calling ni function calling de forma nativa.
- No esta disenado para agentes ni razonamiento multi-paso.
- Multilingue limitado al ingles.
- No dispone de vision, audio, modo thinking ni otras capacidades especiales.

## Casos de uso

- Investigacion sobre escalado de modelos pequenos: sirve como punto de referencia de 50M de parametros entrenado desde cero con un protocolo reproducible (Muon + AdamW, warmup-stable-decay), util para estudiar el efecto de la mezcla de datos en modelos de baja escala.
- Experimentacion educativa en formacion de modelos: su tamano permite entrenar, afinar y evaluar modelos completos en una sola GPU de consumo, por lo que es adecuado para cursos y laboratorios de formacion practica.
- Evaluacion de tecnicas de cuantizacion y compresion: al ser un modelo pequeno con pesos fp32, permite medir perdida de calidad en aritmetica de baja precision, poda o cuantizacion int8/int4 con coste minimo.
- Fine-tuning de dominio especifico: puede ajustarse a tareas concretas (clasificacion, generacion de texto de un dominio acotado) con presupuestos de computo muy reducidos.
- Generacion de texto en entornos embebidos: con 48M de parametros y Peso del repo de 0,2 GB, es viable su despliegue en dispositivos con memoria muy limitada, como sobremesas o Raspberry Pi, para completar texto en tareas de baja exigencia.
- Estudio de la calidad de mezclas de datos matematicos: la inclusion explicita de FineMath, Orca-Math y OpenMath permite evaluar el efecto de datos matematicos sinteticos en modelos de escala minima usando ArithMark-2 y ArithMark-3.
- Prueba de conceptos en pipelines con transformers: su integracion directa con AutoModelForCausalLM y text-generation-inference facilita validar infraestructura de inferencia antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados zero-shot de lm-evaluation-harness 0.4.12 con `acc_norm`:

| Benchmark | Tilia Bractea-50M |
|---|---|
| HellaSwag | 30,89 |
| ARC-Easy | 40,28 |
| ARC-Challenge | 22,95 |
| PIQA | 62,08 |
| ArithMark-3 | 41,40 |
| ArithMark-2 | 67,80 |

ArithMark-3 y ArithMark-2 se puntuaron con los scripts oficiales de ArithMark-3.0 y ArithMark-2.0. No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en fp32 (el repo pesa 0,2 GB); menos de 0,1 GB en int8 o int4.
- Cabe holgadamente en cualquier GPU de consumo, incluidas GTX 1060, RTX 3060, RTX 4090, y tambien en CPU y en hardware embebido (Raspberry Pi, movil).
- GPU recomendadas: no requiere GPU dedicada; para entrenamiento o fine-tuning es suficiente una RTX 3090/4090 o una A100/H100 si se busca velocidad.
- Opciones de despliegue: transformers (biblioteca nativa), text-generation-inference (tag text-generation-inference en el Hub), vLLM y llama.cpp/Ollama previa conversion de pesos.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Por el tamano, se anticipa latencia del orden de milisegundos por token en GPU de consumo, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idioma | Rendimiento |
|---|---|---|---|---|---|
| Tilia Bractea-50M | 48,25M | 1.024 | Apache 2.0 | Ingles | HellaSwag 30,89; ARC-E 40,28; PIQA 62,08 |
| Tilia Bractea-10M | ~10M | No disponible | Apache 2.0 | Ingles | No disponible |
| Tilia Bractea-3M | ~3M | No disponible | Apache 2.0 | Ingles | No disponible |
| SmolLM-135M | ~135M | No disponible | Apache 2.0 | Ingles | No disponible en esta informacion |

La comparativa se limita a modelos de la misma familia y escala similar; no se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones ni de seguridad; no debe usarse como asistente conversacional sin fine-tuning posterior.
- A 50M de parametros produce texto fluido pero frecuentemente incorrecto, segun advierte la propia model card.
- Contexto muy limitado (1.024 tokens), lo que restringe tareas de contexto largo y conversaciones multi-turno extensas.
- Solo soporta ingles.
- Riesgo elevado de alucinacion y de generar contenido factualmente erroneo.
- Sesgos heredados de los datos web y de Q&A utilizados en el entrenamiento; no se han publicado analisis especificos de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no ha sido evaluado para seguridad en produccion; cualquier despliegue real requerira pruebas y salvaguardas adicionales.
- No se han publicado analisis de seguridad, red teaming ni evaluaciones de toxicidad.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/LT-services__Tilia-Bractea-50M
- Repositorio original de la familia: https://huggingface.co/LT-services/Tilia-Bractea-50M
- Tilia Bractea-3M: https://huggingface.co/LT-services/Tilia-Bractea-3M
- Tilia Bractea-10M: https://huggingface.co/LT-services/Tilia-Bractea-10M
- Dataset ArithMark-3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- Dataset ArithMark-2.0: https://huggingface.co/datasets/AxiomicLabs/ArithMark-2.0
