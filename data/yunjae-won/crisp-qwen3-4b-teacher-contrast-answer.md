# yunjae-won/CRISP-Qwen3-4B-Teacher-Contrast-Answer

## Resumen

CRISP-Qwen3-4B-Teacher-Contrast-Answer es un ajuste fino del modelo Qwen3-4B de Alibaba, publicado por el usuario yunjae-won, que aplica una técnica de destilación contrastiva de conocimiento supervisada por un profesor más grande (Qwen3-14B). El modelo está especializado en razonamiento matemático y se entrena sobre un subconjunto de OpenThoughts Math (30 000 problemas), empleando una recompensa que mide cuánto aumenta la probabilidad del logaritmo de la respuesta correcta del estudiante cuando se le proporciona la respuesta de referencia como pista.

El método, denominado Teacher-Contrast (answer), se describe en el artículo arXiv 2612.15491, titulado "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers", aceptado en ICLR 2027, y utiliza una plantilla de pista de respuesta tomada de Yu et al. (2026). El modelo se publica en Hugging Face con 4.022.468.096 parámetros (4B) y una ventana de contexto propia del modelo base Qwen3-4B.

Su relevancia reside en que demuestra que la destilación contrastiva de un profesor que falla de forma controlada puede mejorar el razonamiento matemático de un estudiante de 4B con solo 100 pasos de entrenamiento, alcanzando una Accuracy@12 media del 25,62 % en un conjunto de benchmarks de competición (AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre). El repositorio ocupa 80,5 GB, lo que sugiere la inclusión de múltiples checkpoints y pesos en varios formatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), modelo causal de lenguaje; detalles de capas y atención no disponibles |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada (corresponde a la del modelo base Qwen/Qwen3-4B) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF u otras) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B |
| Metodo de ajuste | Destilación contrastiva Teacher-Contrast (answer) con profesor Qwen3-14B |
| Pasos de entrenamiento | 100 |
| Coeficiente de penalización KL (beta) | 1 |
| Checkpoint por defecto | step-20 (main apunta a step-20; tags cada 10 pasos desde step-10 hasta step-100) |
| Dataset de entrenamiento | yunjae-won/openthoughts_math_30k_opsd_split |
| Pipeline | text-generation |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer causal de aproximadamente 4.022 millones de parámetros. El ajuste no modifica la arquitectura base, sino que aplica una fase de destilación contrastiva de conocimiento. Concretamente, el profesor Qwen3-14B puntúa cada finalización del estudiante en dos condiciones: con y sin la respuesta de referencia como pista, empleando una plantilla de pista de respuesta tomada de Yu et al. (2026). La recompensa mide el aumento de la probabilidad logarítmica del token de la respuesta cuando la pista está disponible, lo que premia al estudiante cuando aprovecha la información de la respuesta correcta de forma consistente.

El entrenamiento se realizó durante 100 pasos con un coeficiente de penalización KL inversa (beta) de 1, que regulariza al estudiante hacia su política inicial para evitar derivas excesivas. Los datos provienen del split de matemáticas de OpenThoughts (yunjae-won/openthoughts_math_30k_opsd_split), con 30 000 problemas. Los checkpoints se etiquetan cada 10 pasos (step-10 a step-100) y `main` apunta a step-20. La evaluación se hizo con el modo de razonamiento desactivado, muestreando 12 finalizaciones por problema a temperatura 1,0 y top-p 1,0, sin corte top-k y con un límite de 16 384 tokens nuevos.

## Capacidades

- Generación de texto y razonamiento matemático de competición, orientado a problemas de tipo AMC, AIME y HMMT.
- Razonamiento paso a paso en modo de pensamiento desactivado (la evaluación se realizó con thinking deshabilitado).
- Generación de código y matemáticas generales, heredados del modelo base Qwen3-4B, aunque el ajuste se centra en matemáticas.
- Soporte de conversaciones multi-turno, según la etiqueta `conversational` del repositorio.
- Compatibilidad con text-generation-inference y endpoints compatibles del Hub.
- Capacidad multilingüe: no documentada en la información disponible.
- Tool calling y function calling: no documentado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente para este ajuste.

## Casos de uso

- Resolución de problemas de matemáticas de competición: el modelo está entrenado para maximizar la probabilidad de respuestas correctas en problemas tipo AMC/AIME/HMMT, por lo que es adecuado para generar soluciones paso a paso en bancos de problemas de olimpiadas.
- Generación de soluciones con muestreo múltiple: con Accuracy@12 como métrica principal, resulta útil en pipelines que generan 12 candidatos por problema y seleccionan la respuesta más consistente, por ejemplo en evaluación automática de modelos matemáticos.
- Tutoría matemática interactiva: su formato conversacional permite mantener diálogos multi-turno con estudiantes, explicando pasos intermedios y corrigiendo errores.
- Aumento de datos para entrenamiento matemático: puede generar soluciones razonadas de problemas de OpenThoughts que sirvan como datos sintéticos para ajustar modelos más pequeños.
- Evaluación de técnicas de destilación: al publicarse checkpoints cada 10 pasos, es un caso de estudio reproducible para investigar el efecto del contraste con profesores en el rendimiento matemático.
- Prototipado en entornos con recursos limitados: con 4B parámetros, es desplegable en GPU de consumo y adecuado para pruebas de razonamiento matemático en local antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card proporciona una única métrica agregada:

| Metrica | Valor |
|---|---|
| Accuracy@12 media (AMC23, AIME24, AIME25, HMMT25 feb, HMMT25 nov) en step-20 | 25,62 % |

No se han publicado resultados desglosados por benchmark ni comparaciones con otros modelos en la información disponible. Tampoco se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 8-9 GB para los 4.022 millones de parámetros, más la memoria de la ventana de contexto y del KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2,5-3 GB.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para inferencia en fp16 con contexto largo; RTX 3090/4080 o similares para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 8 GB o más en cuantización de 4 bits.
- Opciones de despliegue: transformers (librería de referencia), text-generation-inference (soportado según las etiquetas), vLLM y llama.cpp/Ollama si se convierten los pesos a GGUF (no se proporcionan GGUF en el repositorio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Teacher-Contrast-Answer | 4,02B | No disponible (hereda Qwen3-4B) | Accuracy@12 media 25,62 % (step-20) | No disponible | Hugging Face, safetensors |
| Qwen/Qwen3-4B | 4,02B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Qwen3-14B (profesor) | 14B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa. La alternativa más directa es el modelo base Qwen/Qwen3-4B, del que este ajuste deriva; el profesor Qwen3-14B se incluye por ser la referencia del proceso de destilación.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al heredar de Qwen3-4B, es probable que arrastre los sesgos del modelo base, pero no se detallan.
- Riesgo de alucinación: no se documenta, pero el ajuste se centra en matemáticas y puede degradar capacidades generales del modelo base fuera de ese dominio.
- Limitación de dominio: el entrenamiento se realizó sobre 30 000 problemas matemáticos de OpenThoughts; su rendimiento en tareas no matemáticas no está evaluado en la información disponible.
- Evaluación con thinking desactivado: las métricas publicadas se obtuvieron deshabilitando el modo de pensamiento, por lo que no reflejan el rendimiento con razonamiento extendido.
- Licencia: no disponible en la información proporcionada; no se puede confirmar si permite uso comercial. Es imprescindible consultar la licencia del modelo base Qwen/Qwen3-4B antes de cualquier despliegue en producción.
- Idiomas: no disponibles; no se puede confirmar el soporte multilingüe.
- Tamaño del repositorio: 80,5 GB, lo que incluye múltiples checkpoints; la descarga completa puede ser costosa en almacenamiento.
- Paso de entrenamiento: el checkpoint por defecto es step-20, no el final (step-100); conviene verificar qué checkpoint se ajusta mejor a cada caso de uso.
- Ausencia de datos de benchmarks desglosados: solo se publica una media agregada, lo que dificulta comparar el rendimiento en tareas concretas.

## Enlaces

- Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Teacher-Contrast-Answer
- Paper principal: https://arxiv.org/abs/2612.15491
- Paper de la plantilla de pista de respuesta: https://arxiv.org/abs/2607.26246
- Colección de modelos: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Checkpoint por defecto (step-20): https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Teacher-Contrast-Answer/tree/step-20
