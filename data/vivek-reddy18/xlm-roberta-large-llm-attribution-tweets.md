# Vivek-Reddy18/xlm-roberta-large-llm-attribution-tweets

## Resumen

El modelo `xlm-roberta-large-llm-attribution-tweets` es un clasificador de texto fine-tuneado a partir de `FacebookAI/xlm-roberta-large` (560M parámetros) para dos tareas relacionadas: atribución de autoría de LLM en 10 clases (humano frente a 9 modelos concretos) y detección binaria humano-frente-a-IA sobre tuits en inglés. Lo desarrolla Vivekananda Reddy Tippireddy (usuario `Vivek-Reddy18`) como parte de un estudio empírico más amplio sobre atribución de autoría de LLM y detección de texto generado por máquina, que compara transformadores fine-tuneados con detectores estadísticos zero-shot sobre varios benchmarks (Tweets, Ghostbuster, MGTBench y Oliveira).

El problema que aborda es la identificación del origen de textos cortos de redes sociales (unas 23 palabras por tuit de media), un escenario donde las señales estilísticas son escasas y los detectores zero-shot rinden mal. El modelo se apoya en la arquitectura transformer encoder de XLM-RoBERTa-large, con una ventana de 512 tokens y una cabeza de clasificación de 10 etiquetas. La relevancia actual reside en su rendimiento en detección binaria humano-frente-a-IA (92,07 % de accuracy) y en su capacidad de discriminar entre familias de LLM concretas (Qwen3, Llama 3, Mistral 7B), aunque con un Macro F1 de 10 clases moderado (0,5468).

Es un modelo de nicho, con 0 descargas y 0 likes en el momento de la ficha, pensado para investigación y evaluación comparativa más que para producción. La licencia MIT facilita su reutilización, pero su dominio de aplicación está acotado a texto corto en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large) con cabeza de clasificación de 10 clases |
| Parámetros totales | 559.900.682 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncación activada en entrenamiento e inferencia) |
| Tipos de cuantización | No disponible (pesos safetensors en FP32/FP16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés (`en`); el backbone XLM-RoBERTa es multilingüe, pero el fine-tuning y la evaluación son solo en inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 2,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-large`, un transformer encoder de tipo RoBERTa con 24 capas, 16 cabezas de atención y 560M parámetros, preentrenado de forma multilingüe sobre 100 idiomas. Sobre ese backbone se añade una cabeza de clasificación lineal para 10 etiquetas: `human`, `qwen3_4b`, `qwen3_8b`, `qwen3_14b`, `llama3_1b`, `llama3_3b`, `llama3_8b`, `mistral7b_v1`, `mistral7b_v2` y `mistral7b_v3`.

El fine-tuning se realizó con el optimizador Adafactor (`scale_parameter=True`, `relative_step=True`, `warmup_init=True`), batch efectivo de 64 (16 × 4 pasos de acumulación de gradiente), longitud máxima de 512 tokens con truncación, weight decay de 0,01, precisión FP16 con gradient checkpointing, semilla 42 y hasta 10 épocas con early stopping (paciencia 5), seleccionando el mejor checkpoint por Macro F1 de validación. Los datos proceden de un corpus de tuits en inglés con splits de 33.302 de entrenamiento, 3.693 de validación y 6.330 de test. El preprocesado incluye normalización de espacios, eliminación de plantillas de rechazo de LLM, deduplicación intra e inter-clase y eliminación estricta de fuga train-test. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa; es un fine-tuning supervisado de clasificación.

## Capacidades

- Clasificación de autoría de texto corto en 10 clases (humano frente a 9 LLM concretos).
- Detección binaria humano-frente-a-IA mediante colapso de etiquetas (cualquier etiqueta distinta de `human` se mapea a `ai`).
- Procesamiento de texto corto de redes sociales (aproximadamente 20-30 palabras por tuit), con truncación a 512 tokens.
- Salida de etiqueta y puntuación de confianza por instancia, integrable vía `transformers.pipeline("text-classification")`.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles (según tags del repo).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo thinking: es un clasificador discriminativo, no un modelo generativo.
- Capacidad multilingüe limitada al backbone preentrenado; el fine-tuning solo cubre inglés.

## Casos de uso

- Investigación en detección de texto generado por IA: el modelo sirve como línea base supervisada frente a detectores estadísticos zero-shot en corpus de tuits, permitiendo medir la brecha de rendimiento (más de +0,40 Macro F1 en atribución según el autor).
- Moderación de contenido en redes sociales: clasificación binaria humano-frente-a-IA para señalar cuentas sospechosas de automatización, con la advertencia de no usarlo como evidencia única.
- Atribución forense de autoría en estudios académicos: identificación de la familia de LLM (Qwen3, Llama 3, Mistral 7B) que pudo generar un tuit, útil en análisis de campañas de desinformación.
- Evaluación comparativa de familias de modelos: el label space permite analizar qué modelos generan texto más distinguible estilísticamente en texto corto, informando decisiones de selección de modelo en pipelines de generación.
- Construcción de datasets etiquetados: uso del clasificador para preetiquetar grandes volúmenes de tuits y acelerar la anotación humana en proyectos de detección de contenido sintético.
- Benchmarking de robustez de detectores: al estar entrenado sobre un corpus con deduplicación y eliminación de fugas, sirve para medir generalización fuera de dominio frente a otros benchmarks (Ghostbuster, MGTBench, Oliveira).
- Integración en pipelines de análisis de redes: despliegue ligero (560M parámetros) para clasificar flujos de tuits en tiempo casi real con GPUs de gama media.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), sobre el split de test limpio de 6.330 tuits:

| Modo de evaluación | Weighted Precision | Weighted Recall | Weighted F1 | Macro F1 | Accuracy |
|---|---:|---:|---:|---:|---:|
| Atribución 10 clases (humano + 9 LLM) | 0,6092 | 0,5725 | 0,5471 | 0,5468 | 0,5725 |
| Detección binaria (humano frente a IA) | 0,9150 | 0,9207 | 0,9171 | 0,7658 | 0,9207 |

El autor destaca que el modelo supera a todos los detectores estadísticos zero-shot en más de +0,40 de Macro F1 en atribución. No se aportan resultados comparativos numéricos de esos detectores ni de otros transformadores fine-tuneados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-2,2 GB en FP16 (560M parámetros), y alrededor de 2,2-4,5 GB en FP32; el repo ocupa 2,3 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; A100, H100, L4, T4, RTX 3090, RTX 4090 y RTX 3060 son suficientes.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4080, RTX 4090 y en GPUs de portátil con 6 GB o más.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles, y exportación a ONNX o cuantización dinámica para CPU si se requiere.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un encoder de 560M con secuencias de hasta 512 tokens se espera un throughput alto en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `xlm-roberta-large-llm-attribution-tweets` (este) | 559,9M | 512 tokens | Atribución 10 clases + binaria en tuits | MIT | Hugging Face, 0 descargas |
| `FacebookAI/xlm-roberta-large` (base) | 560M | 512 tokens | Representaciones multilingües (sin cabeza de clasificación) | MIT | Hugging Face, ampliamente usado |
| Detectores estadísticos zero-shot (referenciados por el autor) | No aplica | No aplica | Detección humano-frente-a-IA sin entrenamiento | Variable | No disponible |
| Otros checkpoints del mismo autor (7 adicionales) | No disponible | No disponible | Atribución y OOD cross-family | MIT (presumible) | Perfil de Hugging Face del autor |

La comparación numérica con alternativas concretas no está disponible en la información proporcionada. El propio autor sitúa este checkpoint dentro de un conjunto de 8 modelos fine-tuneados, pero no se detallan sus especificaciones.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente; al entrenarse sobre tuits en inglés, puede reflejar sesgos de ese dominio y de las distribuciones de generación de los 9 LLM concretos del label space.
- Riesgo de alucinación: no aplica en sentido generativo (es un clasificador), pero sí riesgo de falsos positivos y negativos en la clasificación, especialmente en textos cortos.
- Limitación de contexto e idioma: ventana de 512 tokens con truncación; solo inglés en el fine-tuning; el rendimiento en textos de más de 30 palabras o en otros idiomas no está evaluado.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo se declara para investigación, benchmarking y exploración educativa; el autor advierte explícitamente de no usar detectores automáticos como evidencia única en integridad académica, moderación o decisiones disciplinarias.
- Caveat de producción: Macro F1 de 10 clases de 0,5468 indica confusión considerable entre familias de LLM; la detección binaria es más fiable (0,9207 de accuracy) pero con Macro F1 de 0,7658, lo que sugiere desequilibrio entre clases.
- Modelo sin tracción: 0 descargas y 0 likes, sin validación externa ni resultados verificados (`verified: false` en todos los benchmarks).
- Texto corto: el propio autor señala que la señal estilística en 20-30 palabras es limitada y que la detección binaria mejora en pasajes más largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vivek-Reddy18/xlm-roberta-large-llm-attribution-tweets
- Perfil del autor en Hugging Face: https://huggingface.co/Vivek-Reddy18
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
