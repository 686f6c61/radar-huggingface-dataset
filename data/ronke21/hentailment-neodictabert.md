# ronke21/HEntailment-neodictabert

## Resumen

HEntailment-neodictabert es un modelo de clasificación de texto en hebreo especializado en inferencia de lenguaje natural (NLI) de tres clases: implicación, contradicción y neutralidad. Lo desarrolla Ron Keinan (ronke21) como parte de un trabajo de investigación con Reut Tsarfaty, presentado en EACL 2027, y se construye mediante fine-tuning completo del encoder NeoDictaBERT de Dicta (dicta-il/neodictabert) sobre el conjunto HEntailment, que agrupa cinco fuentes de datos y 15.000 filas balanceadas por clase.

El modelo resuelve una tarea concreta y de gran valor para el procesamiento del hebreo: determinar si una hipótesis se sigue lógicamente de una premisa, la contradice o es neutra respecto a ella. Con 363 millones de parámetros, arquitectura encoder basada en NeoBERT y licencia Apache 2.0, es un componente ligero y desplegable en infraestructura modesta, pensado para integrarse en pipelines de evaluación factual, detección de contradicciones y filtrado semántico en hebreo.

Su relevancia actual radica en que el hebreo sigue siendo un idioma con pocos recursos para NLI, y este checkpoint forma parte de un estudio más amplio sobre transferencia entre tareas y benchmarks. El autor publica tanto el resultado de una semilla concreta (semilla 42) como la media y desviación típica sobre tres semillas del artículo, lo que permite calibrar la variabilidad del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (NeoBERT), fine-tuning con cabeza de clasificación |
| Parametros totales | 363.181.827 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | Hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere trust_remote_code por código personalizado del modelo base) |

## Arquitectura y entrenamiento

El modelo parte de dicta-il/neodictabert, un encoder basado en NeoBERT adaptado al hebreo por Dicta. Sobre esa base se realiza un fine-tuning completo con una cabeza de clasificación de tres etiquetas (0 = implicación, 1 = contradicción, 2 = neutralidad). La entrada es un par (premisa, hipótesis) procesado como sentence pair, con truncación estándar del tokenizador.

La configuración de entrenamiento documentada es: learning rate 2e-5, batch de 32, hasta 20 épocas, selección del mejor checkpoint por macro-F1 en el conjunto de desarrollo y semilla 42. El conjunto de datos es HEntailment, con las cinco fuentes agrupadas y 15.000 filas balanceadas por clase. No se documentan detalles sobre volumen de tokens, composición exacta del dataset ni uso de RLHF o DPO, que no aplican en un encoder de clasificación de este tipo.

## Capacidades

- Clasificación de inferencia de lenguaje natural (NLI) de tres clases en hebreo: implicación, contradicción y neutralidad.
- Procesamiento de pares de oraciones (premisa, hipótesis) como entrada conjunta.
- Evaluación de coherencia semántica entre textos cortos y medios en hebreo.
- Detección de contradicciones factuales entre afirmaciones.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo discriminativo.
- Capacidad monolingüe: únicamente hebreo.
- Uso como componente en pipelines de verificación y filtrado semántico.

## Casos de uso

- Verificación factual en hebreo: dado un fragmento de artículo y una afirmación extraída, el modelo clasifica si la afirmación está implicada, contradicha o es neutra, útil para sistemas de fact-checking automatizado.
- Detección de contradicciones en bases de conocimiento: comparar pares de afirmaciones en hebreo para marcar inconsistencias antes de consolidar información.
- Filtrado semántico en recuperación aumentada (RAG): reordenar o descartar pasajes recuperados según su relación lógica con la consulta, mejorando la precisión antes de pasar al generador.
- Evaluación de resúmenes: medir si las frases de un resumen se siguen de las del documento fuente, como métrica de fidelidad en hebreo.
- Deduplicación y normalización de datos: identificar pares de registros que se contradicen o que son redundantes lógicamente.
- Moderación y consistencia de contenido: detectar respuestas que contradicen políticas o hechos establecidos en conversaciones en hebreo.
- Investigación en NLP semilingüístico: servir de línea base para estudios de transferencia entre tareas en hebreo, dado que el autor publica resultados por semilla.

## Benchmarks y rendimiento

Resultados de macro-F1 en test del checkpoint (semilla 42) frente a la media y desviación típica sobre tres semillas (42/43/44) del artículo:

| Conjunto de test | Este modelo (semilla 42) | Artículo (media ± SD) |
|---|---:|---:|
| HeQ | 0,832 | 0,893 ± 0,061 |
| QASem | 0,754 | 0,800 ± 0,061 |
| HeSum | 0,532 | 0,615 ± 0,099 |
| HebSummaries | 0,631 | 0,655 ± 0,032 |
| Hebrew-Paraphrase | 0,773 | 0,842 ± 0,044 |
| HebNLI (traducido) | 0,383 | 0,376 ± 0,034 |
| LCHAIM (traducido) | 0,319 | 0,327 ± 0,014 |

El checkpoint publicado queda por debajo de la media del artículo en la mayoría de conjuntos, dentro de la variabilidad observada entre semillas en algunos casos (HebNLI y LCHAIM) y por debajo en otros (HeQ, QASem, Hebrew-Paraphrase). Los conjuntos traducidos muestran rendimiento notablemente inferior, lo que sugiere dificultad de transferencia a dominios traducidos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB solo para pesos; en fp16 alrededor de 0,8 GB. Con overhead de activaciones y tokenizador, cabe holgadamente en GPUs de 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes, A100 o H100 aportan throughput.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (con trust_remote_code=True), Text Generation Inference no aplica (es clasificación); puede servirse con un endpoint de clasificación de texto o con ONNX Runtime tras exportación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HEntailment-neodictabert | 363 M | No disponible | NLI hebreo (3 clases) | Apache 2.0 | Hugging Face |
| dicta-il/neodictabert (base) | No disponible | No disponible | Encoder hebreo general | No disponible en la información | Hugging Face |
| Modelos NLI multilingües tipo XLM-R fine-tuned | ~278 M (base) | 512 tokens típico | NLI multilingüe | MIT / Apache según checkpoint | Hugging Face |

No se dispone de datos de benchmarks comparativos directos con alternativas en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Rendimiento limitado en conjuntos traducidos (HebNLI 0,383; LCHAIM 0,319), lo que indica escasa robustez ante texto traducido o de dominios alejados del entrenamiento.
- Variabilidad entre semillas significativa en algunos conjuntos (HeSum ± 0,099), por lo que el rendimiento del checkpoint publicado no debe extrapolarse sin validación propia.
- Modelo monolingüe: solo hebreo; no procesa otros idiomas de forma fiable.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en pares ambiguos o con negación compleja.
- Sesgos: no documentados en la información disponible; el dataset HEntailment agrupa fuentes diversas cuya composición puede introducir sesgos de dominio.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base (dicta-il/neodictabert) impone su propia licencia, que también aplica según el autor; conviene revisarla antes de producción.
- Requiere trust_remote_code=True por el código personalizado del modelo base, lo que implica ejecutar código del repositorio.
- Longitud de contexto no documentada; la truncación del tokenizador puede recortar pares largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/HEntailment-neodictabert
- Modelo base: https://huggingface.co/dicta-il/neodictabert
- Dataset: https://huggingface.co/datasets/ronke21/HEntailment
- Artículo: https://arxiv.org/abs/2611.37176
