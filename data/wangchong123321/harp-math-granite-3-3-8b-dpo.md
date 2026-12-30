# wangchong123321/HARP-Math-Granite-3.3-8B-DPO

## Resumen
HARP-Math-Granite-3.3-8B-DPO es un ajuste fino del modelo base ibm-granite/granite-3.3-8b-base, desarrollado por el usuario wangchong123321 dentro del proyecto HARP-Math. El modelo está especializado en la generación de problemas de matemáticas de bachillerato chino bajo restricciones de conocimiento, dificultad, competencia matemática y categoría de tarea MATH, no en la resolución general de problemas. Se distribuye como pesos completos en bf16 ya fusionados, listos para cargar directamente con transformers, y emplea la plantilla de conversación de Granite 3.

El ajuste se realizó en dos fases: primero un SFT mixto de HARP-Math con 25.021 ejemplos y después un DPO con 1.500 pares de preferencia, donde el ejemplo elegido (chosen) es una versión revisada que cumple los criterios y el rechazado (rejected) es un candidato defectuoso. El modelo tiene 8.170.835.968 parámetros y una licencia Apache 2.0, y está orientado principalmente al idioma chino (zh).

Su relevancia radica en que muestra una cadena de entrenamiento reproducible y auditable (SFT + DPO con configuración LoRA r16, cuantización 4-bit NF4 y β=0,1) para una tarea muy concreta de generación de contenido educativo con restricciones. El repositorio del dataset asociado publica las puntuaciones de siete dimensiones de los cinco candidatos por condición, lo que permite inspeccionar el proceso de selección de preferencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Granite 3.3 8B); datos de capas y cabezas no disponibles |
| Parametros totales | 8.170.835.968 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Pesos publicados en bf16; el entrenamiento DPO uso LoRA 4-bit NF4; no se documentan otras cuantizaciones |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo parte de ibm-granite/granite-3.3-8b-base, un transformer decoder-only denso de 8.17 mil millones de parámetros. La cadena de ajuste documentada es Granite-3.3-8B-Base → SFT mixto de HARP-Math (25.021 ejemplos) → DPO con 1.500 pares de preferencia. En el DPO se usó LoRA con r=16 y alpha=32, cuantización 4-bit NF4, β=0,1, pérdida sigmoide, pref_ftx=0, tasa de aprendizaje 1e-6, 1 época y 188 pasos totales, ejecutado en una única GPU A100 de 40 GB en 31 minutos y 26 segundos. La pérdida de entrenamiento final fue 0,5205 (último paso 0,4023) y la precisión de recompensa (reward accuracy) alcanzó 1,0.

Los 1.500 pares de preferencia se construyeron de forma que cada par parte de la misma condición de problema: el elegido es la versión revisada que cumple los criterios y el rechazado es un candidato defectuoso procedente del conjunto original. Las condiciones proceden del propio backbone y son distintas para los tres backbones del proyecto. La selección de preferencias depende de un juicio de siete dimensiones realizado por GPT-6.1 Sol, lo que introduce ruido de evaluación según reconoce el autor.

## Capacidades
- Generación de problemas de matemáticas de bachillerato chino bajo cuatro restricciones simultáneas: punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH.
- Producción de salida estructurada con tres secciones (enunciado, análisis y respuesta) y un delimitador final "【命题结束】".
- Generación conversacional siguiendo la plantilla de chat de Granite 3.
- Capacidad de seguimiento de instrucciones de formato y de condiciones múltiples, reforzada mediante DPO.
- No está diseñado como modelo de resolución general de problemas matemáticos; su especialización es la generación de preguntas.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Generación automática de exámenes y bancos de preguntas: el modelo puede producir enunciados + análisis + respuesta completos indicando la condición deseada (tema, dificultad, competencia y categoría MATH), y el delimitador final permite trocear los ejercicios en un pipeline posterior.
- Creación de material didáctico adaptado por nivel: al aceptar la dificultad y el conocimiento como restricciones, se pueden generar baterías de ejercicios diferenciados para distintos cursos o grupos de alumnos.
- Auditoría de calidad de contenido educativo: el par chosen/rejected y la versión revisada sirven como referencia para evaluar o entrenar sistemas de control de calidad de preguntas.
- Fine-tuning adicional reproducible: los scripts y configuración DPO documentados (LoRA r16, 4-bit NF4, lr 1e-6) permiten reproducir el ajuste o adaptarlo a otros dominios con el mismo esquema.
- Investigación sobre alineación con DPO: al publicar la auditoría de los cinco candidatos por condición, es útil como caso de estudio de construcción de pares de preferencia en una tarea de generación estructural.
- Prototipado en entorno local con transformers: al publicarse en bf16 sin cuantizar, puede cargarse con AutoModelForCausalLM en una única GPU y con el recomendado temperature 0.8 y max_new_tokens 4096.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento documentado es la pérdida de DPO final (0,4023) y la reward accuracy (1,0) sobre el conjunto de entrenamiento, no sobre un conjunto externo.

## Requisitos de hardware
- Inferencia en bf16: 8,17 mil millones de parámetros equivalen a unos 16,3 GB de pesos, por lo que caben en una GPU con 24 GB (RTX 3090, RTX 4090, A5000, L4) dejando margen reducido para contexto.
- Recomendación sin cuantizar: A100 40 GB o H100, que es la GPU usada para el propio entrenamiento DPO (LoRA 4-bit NF4 en A100 40 GB).
- Inferencia reducida: con cuantización opcional a 8 bits o 4 bits (el autor no la documenta, pero el formato safetensors es compatible con tales opciones) bajaría a ~8 GB o ~5 GB respectivamente y podría ejecutarse en una GPU de 8-12 GB.
- Despliegue sugerido: transformers (documentado), y por compatibilidad de arquitectura con Granite 3.3 también vLLM, TGI, Ollama o llama.cpp tras conversión, aunque el autor no publica versiones GGUF ni recetas para estos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Propósito | Estado |
|---|---|---|---|---|---|
| HARP-Math-Granite-3.3-8B-DPO | 8,17B | No disponible | Apache 2.0 | Generación de preguntas de matemáticas (zh) | Disponible en este repositorio |
| ibm-granite/granite-3.3-8b-base | 8,17B | No disponible | Apache 2.0 (base) | Modelo base generalista multilingüe | Disponible como base en el Hub |
| Otros ajustes de Granite 3.3 8B | No disponible | No disponible | Según repositorio | Generalista o específicos | No disponibles en la información proporcionada |
| Modelos de resolución matemática del tamaño 7-8B | No disponible | No disponible | No disponible | Resolución de problemas, no generación | No disponibles en la información proporcionada |

La única comparación fehaciente es con el modelo base: comparten arquitectura, tamaño y licencia, pero este ajuste restringe y refuerza la generación de preguntas estructuradas en chino respecto al comportamiento de puro texto del base.

## Limitaciones y advertencias
- Especialización estrecha: solo está orientado a generación de preguntas de matemáticas de instituto en China, no a resolver problemas matemáticos generales ni a otras asignaturas o dominios.
- Idioma: la model card declara únicamente chino (zh); el rendimiento fuera de chino no está garantizado ni evaluado.
- Ruido en la selección de preferencias: la etiqueta chosen/rejected se apoya en un juicio automatizado de siete dimensiones de GPT-6.1 Sol, que puede contener errores; el autor publica la auditoría por si el lector quiere revisarla.
- Riesgo de alucinación en las secciones de análisis y respuesta: al ser un modelo de generación de contenido, conviene validar las soluciones producidas en producción con un corrector automático o revisión humana.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos de licencia; no se declaran restricciones adicionales.
- El repositorio tiene pocas descargas (146) y ninguna valoración, sin datos de benchmarks externos, lo que limita su uso como referencia en producción sin una evaluación propia exhaustiva.
- La longitud de contexto no se documenta en la información proporcionada, aunque la model card recomienda max_new_tokens 4096 para la generación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Granite-3.3-8B-DPO
- Dataset asociado (1.500 pares y puntuaciones de cinco candidatos): https://huggingface.co/datasets/wangchong123321/HARP-Math-DPO-1500
- Tabla de auditoría de los pares rejected: https://huggingface.co/datasets/wangchong123321/HARP-Math-DPO-1500/blob/main/review/audit/granite_1500.csv
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-base
