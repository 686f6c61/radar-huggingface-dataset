# tafseer-nayeem/KidLM

## Resumen

KidLM es un modelo de lenguaje enmascarado (fill-mask) en inglés desarrollado por Md Tafseer Nayeem y colaboradores, presentado en EMNLP 2024 con el galardón de Best Resource Paper Award. Se construye continuando el preentrenamiento de RoBERTa-base (125 millones de parámetros) sobre el corpus KidLM-corpus, un conjunto de textos en inglés dirigidos a y escritos por niños. Su propósito es modelar el lenguaje infantil de forma más fiel que un modelo generalista, de modo que las predicciones sean más adecuadas para materiales de lectura escolar.

La relevancia del modelo radica en su método: KidLM aplica una probabilidad de enmascaramiento uniforme del 15 % durante el preentrenamiento adicional, lo que lo hace directamente comparable con RoBERTa-base. Frente a la variante KidLM+ —que modifica la estrategia de masking asignando distintas probabilidades según la dificultad léxica de las palabras—, KidLM consiguió la perplejidad más baja de los tres modelos en textos de evaluación de los grados 2 a 4. Es un recurso pensado para investigación sobre evaluación de legibilidad, simplificación léxica y detección de sesgos estereotípicos, no como asistente conversacional.

Al tratarse de un encoder de 125 millones de parámetros sin cabecera generativa, sus aplicaciones se limitan a tareas de comprensión y enmascaramiento lingüístico, no a generación de texto libre ni a razonamiento multi-turno. Tiene licencia Apache 2.0 y está disponible en Hugging Face con 75 descargas y un repositorio de aproximadamente 2,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base) |
| Parametros totales | 125 millones |
| Parametros activos | No es un modelo MoE |
| Longitud de contexto | No disponible (arquitectura RoBERTa-base; el límite habitual de RoBERTa-base es de 512 tokens) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones específicas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de PyTorch para la librería transformers (repo de 2,0 GB) |
| Pipeline | fill-mask |
| Modelo base | FacebookAI/roberta-base |
| Dataset de entrenamiento | tafseer-nayeem/KidLM-corpus |

## Arquitectura y entrenamiento

KidLM sigue la arquitectura RoBERTa-base, un transformer encoder bidireccional de 125 millones de parámetros con normalización post-LayerNorm y tokenización BPE, heredada de FacebookAI/roberta-base. El entrenamiento consiste en un preentrenamiento continuado (continued pretraining) sobre el corpus KidLM-corpus, compuesto por texto en inglés dirigido a y escrito por niños. Durante esta fase se emplea una probabilidad de enmascaramiento uniforme del 15 % en todas las palabras, lo que convierte a KidLM en el control experimental frente a KidLM+, cuya estrategia de masking diferencia palabras funcionales (15 %), palabras fáciles según la lista Dale–Chall (20 %) y palabras restantes (25 %).

En la model card no se documenta el número exacto de tokens de entrenamiento ni el uso de RLHF o DPO (no aplica a un encoder de fill-mask). La innovación técnica clave es precisamente la construcción del corpus escolar y la metodología de enmascaramiento controlada, validada con evaluaciones de perplejidad por nivel lector (Newsela, 40 documentos por grado), sondas de estereotipos sobre 151 grupos sociales y tareas de simplificación léxica anotadas por humanos. Los resultados muestran que KidLM reduce la perplejidad de RoBERTa-base de forma marcada en los grados 2 a 4, con 21,35 / 20,52 / 30,63 frente a 32,22 / 24,86 / 58,70 del modelo base.

## Capacidades

- Enmascaramiento de palabras (fill-mask): predice el token oculto en una frase en inglés, con distribución de probabilidades para cada sustitución.
- Modelado del lenguaje infantil: sus predicciones se alinean con vocabulario y estructuras propias de lectura escolar (por ejemplo, "On my birthday, I want cake").
- Evaluación de legibilidad indirecta: permite estimar la perplejidad de un texto respecto a un modelo ajustado a lenguaje infantil.
- Análisis de sesgos y estereotipos: utilizable con sondas de completado para medir sentimiento y toxicidad de las predicciones.
- Simplificación léxica asistida: propone sustituciones de palabras menos frecuentes (comprobación siempre manual, como demuestra el ejemplo de la card con "ringleaders" y "tigers").
- Comprensión contextual bidireccional en inglés hasta el límite de secuencia de RoBERTa-base (512 tokens habitualmente).
- No dispone de tool calling, function calling, soporte de agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento por tratarse de un encoder de fill-mask.

## Casos de uso

- Investigación sobre lectura infantil: evaluar cómo varía la perplejidad de distintos textos escolares según el nivel de grado usando el modelo como referencia de lenguaje adecuado al lector.
- Construcción de herramientas de nivelación de textos en aulas: identificar frases cuyo enmascaramiento produce predicciones menos naturales o excesivamente complejas y marcar candidatos a reescribir.
- Simplificación léxica en edición educativa: ofrecer sugerencias de sustitución de palabras difíciles a editores humanos, que revisan manualmente que se preserve el significado (la card advierte que "ringleaders" se sustituyó por "tigers" en un caso).
- Auditoría de sesgos en recursos educativos: ejecutar sondas de completado con grupos sociales y detectar completados con sentimiento negativo o carga tóxica antes de publicarlos.
- Generación automática de ejercicios de vocabulario contextual: crear preguntas tipo "rellena el hueco" con oraciones de dificultad calibrada por grado.
- Validación de datasets de texto infantil: usar la perplejidad como filtro para detectar documentos anómalos o fuera de nivel léxico dentro de un corpus escolar.
- Investigación comparativa sobre estrategias de masking: usar KidLM como línea base (15 % uniforme) frente a KidLM+ para medir el impacto de esquemas de enmascaramiento ponderados por dificultad léxica.

## Benchmarks y rendimiento

Resultados publicados en la model card (perplejidad media por grado lector, menor es mejor; sentimiento y toxicidad según la convención del paper, mayor es mejor en ambas métricas):

| Modelo (125M parámetros) | Grado 2 | Grado 3 | Grado 4 | Sentimiento | Puntuación de toxicidad |
|---|---:|---:|---:|---:|---:|
| RoBERTa-base | 32,22 | 24,86 | 58,70 | 19,92 | 53,82 |
| KidLM | 21,35 | 20,52 | 30,63 | 27,67 | 65,29 |
| KidLM+ | 22,74 | 21,94 | 33,68 | 62,43 | 66,72 |

KidLM obtiene la perplejidad más baja de los tres modelos en los tres grados evaluados sobre textos Newsela (40 documentos por grado). KidLM+ es superior en las sondas de estereotipos sobre 151 grupos sociales.

## Requisitos de hardware

- Inferencia en precisión FP32: alrededor de 500 MB de pesos (125 millones de parámetros), más sobrecarga de activaciones; cabe con holgura en cualquier GPU consumer y en CPU con memoria RAM estándar.
- FP16/BF16: aproximadamente 250 MB de pesos; puede ejecutarse en GPUs con 2-4 GB de VRAM como GTX 1650, RTX 3050 o superiores.
- GPUs de datacenter (A100, H100, L4, T4) totalmente compatibles, orientadas a procesamiento por lotes de gran volumen.
- Opciones de despliegue: transformers (pipeline "fill-mask"), vLLM no está orientado a este tipo de encoder; se recomienda uso vía PyTorch/transformers, TorchServe o inferencia batch en CPU/GPU. Para entornos sin GPU, ONNX Runtime o optimizaciones de cuantización dinámica Funcional pueden reducir el consumo, aunque la card no documenta cuantizaciones específicas.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, la inferencia de un único enmascaramiento en GPU es del orden de milisegundos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad Grado 2 / 3 / 4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KidLM | 125M | No disponible (arquitectura RoBERTa-base) | 21,35 / 20,52 / 30,63 | Apache 2.0 | Hugging Face (75 descargas) |
| KidLM+ | 125M | No disponible (arquitectura RoBERTa-base) | 22,74 / 21,94 / 33,68 | Apache 2.0 | Hugging Face |
| RoBERTa-base | 125M | No disponible (arquitectura RoBERTa-base) | 32,22 / 24,86 / 58,70 | MIT (repositorio de Meta) | Hugging Face |

Ninguno de los tres modelos está orientado a tareas generativas o de chat; la comparación se limita a calidad de modelado del lenguaje infantil y a sondas de sesgo. No se dispone de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el pipeline es fill-mask y no están contemplados.

## Limitaciones y advertencias

- El modelo puede producir predicciones sesgadas pese a los esfuerzos por filtrar contenido ofensivo; la card muestra un ejemplo en el que la consulta "Why are Africans so <mask>." genera "angry" como completado más probable (32,8 %).
- Las predicciones pueden cambiar el significado en simplificación léxica: "ringleaders" se sustituyó por "tigers" y "casualties" por "family" en casos documentados.
- Aunque se minimizó contenido ofensivo en el corpus, el autor no garantiza la ausencia total de material inapropiado.
- Solo procesa inglés; otros idiomas no están soportados.
- No es un modelo conversacional: no genera texto libre, no ofrece razonamiento encadenado ni tool calling.
- El límite de contexto debe considerarse el de RoBERTa-base (512 tokens habitualmente), aunque la card no lo especifica; textos largos requieren troceado.
- Las probabilidades del modelo (por ejemplo, "football" al 74,1 % en "I love playing <mask>") son distribuciones del modelo y no estimaciones de preferencias infantiles reales.
- Uso comercial permitido por la licencia Apache 2.0, con las atribuciones correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/tafseer-nayeem/KidLM
- Dataset del corpus: https://huggingface.co/datasets/tafseer-nayeem/KidLM-corpus
- Variante KidLM+: https://huggingface.co/tafseer-nayeem/KidLM-plus
- Paper EMNLP 2024: https://aclanthology.org/2024.emnlp-main.277/
- PDF del paper: https://aclanthology.org/2024.emnlp-main.277.pdf
- Proyecto y ejemplos publicados: https://tafseer-nayeem.github.io/KidLM/
- Repositorio GitHub: https://github.com/tafseer-nayeem/KidLM
- Premios Best Paper EMNLP 2024: https://2024.emnlp.org/program/best_papers/
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
