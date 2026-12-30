# wangchong123321/HARP-Math-Qwen3-8B-SFT-ChosenOnly

## Resumen

HARP-Math-Qwen3-8B-SFT-ChosenOnly es un ajuste fino (SFT) del modelo base Qwen3-8B-Base, publicado por el usuario wangchong123321 dentro del proyecto HARP-Math. El modelo está especializado en la generación de problemas de matemáticas de bachillerato chino bajo restricciones explícitas (punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH), no en la resolución general de ejercicios. Se distribuye con pesos completos en bf16 ya fusionados, listos para cargar directamente con transformers.

Su relevancia es fundamentalmente metodológica: funciona como línea base "chosen-only" para medir el efecto de entrenar únicamente con ejemplos positivos frente a la optimización de preferencias por pares (DPO) sobre el mismo conjunto de datos. La cadena de entrenamiento parte de Qwen3-8B-Base, aplica un SFT inicial sobre 25.021 ejemplos y después un segundo SFT con 1.500 muestras "chosen" extraídas de los pares de preferencia.

El modelo tiene 8.190.735.360 parámetros, un tamaño de repositorio de 16,4 GB y soporte de idioma declarado únicamente para chino (zh). Su licencia es Apache 2.0 y cuenta con 57 descargas en el Hub en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (familia Qwen3-8B-Base) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la información del repositorio; los pesos publicados están en bf16 y el entrenamiento usó 4 bits NF4 |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, fusionados) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa de Qwen3-8B-Base, un transformer de 8.190.735.360 parámetros con tokenizador y plantilla de conversación Qwen. No se documentan modificaciones arquitectónicas propias del proyecto HARP-Math: el trabajo se concentra en el ajuste fino supervisado.

El entrenamiento sigue una cadena de dos fases. Primero, un SFT sobre 25.021 muestras del proyecto HARP-Math. Después, un segundo SFT sobre 1.500 ejemplos "chosen" (los positivos de 1.500 pares de preferencia), sin aplicar DPO ni otra optimización de preferencias. La configuración declarada es LoRA con r=16, cuantización 4 bits NF4, tasa de aprendizaje 1e-5 y 1 época, con hiperparámetros idénticos a los del SFT principal. El objetivo declarado es aislar la contribución de usar solo ejemplos positivos frente al uso de pares de preferencia. Los pesos finales se fusionaron a bf16 completo.

## Capacidades

- Generación de problemas de matemáticas de bachillerato chino condicionados por cuatro restricciones: punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH.
- Salida estructurada en formato "题干 / 解析 / 答案" (enunciado, desarrollo y respuesta) terminada con el marcador `【命题结束】`.
- Generación de texto conversacional con la plantilla de diálogo Qwen.
- Soporte de tool calling / function calling: no documentado.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas al chino según los metadatos; no se documenta rendimiento en otros idiomas.
- Modo de razonamiento extendido o etiquetas think: no documentado en la model card.

## Casos de uso

- Generación de bancos de ejercicios por punto de conocimiento: el modelo produce enunciados de matemáticas de bachillerato chino especificando el tema y la dificultad, con desarrollo y solución incluidos, lo que permite construir conjuntos de entrenamiento o evaluación etiquetados por tema sin anotación manual.
- Control de dificultad en plataformas adaptativas: al aceptar la dificultad como restricción de entrada, puede alimentar un sistema que pida ejercicios de nivel creciente o decreciente según el historial del estudiante.
- Evaluación de metodologías de alineación: sirve como línea base reproducible para comparar SFT con ejemplos positivos frente a DPO con pares, dado que comparte datos y hiperparámetros con el experimento principal.
- Aumento de datos para modelos de resolución matemática: los problemas generados con respuesta y desarrollo pueden emplearse como datos sintéticos para entrenar o evaluar modelos de resolución, siempre con revisión humana.
- Construcción de rúbricas de evaluación: la salida estructurada en tres secciones facilita la extracción automática de enunciado, desarrollo y respuesta para puntuar soluciones de estudiantes.
- Cobertura por categorías MATH: al aceptar la categoría de tarea MATH como entrada, permite generar lotes equilibrados entre álgebra, geometría, teoría de números, cálculo, etc., útil para diagnósticos curriculares.
- Investigación sobre efectos del ruido en la selección de preferencias: el proyecto documenta que el filtrado de preferencias se basa en una evaluación de siete dimensiones realizada por otro modelo, con ruido de juicio asociado; este checkpoint permite cuantificar el impacto de ese ruido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16,4 GB solo de pesos, más activaciones y caché KV; en la práctica se recomienda al menos 24 GB para inferencia cómoda con contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 de 24 GB para bf16; en GPUs consumer de 16 GB haría falta cuantización a 8 bits o 4 bits.
- GPU consumer: cabe en RTX 4090 (24 GB) en bf16; en RTX 4080/4070 Ti (16 GB) o inferiores es necesario cuantizar (INT8/INT4).
- Opciones de despliegue: transformers (soporte declarado y compatible con text-generation-inference), TGI y endpoints compatibles; vLLM, llama.cpp y Ollama son viables en principio para la arquitectura Qwen3, aunque no se documentan en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia |
|---|---|---|---|---|
| HARP-Math-Qwen3-8B-SFT-ChosenOnly | 8.190.735.360 | No disponible | Generación de problemas de matemáticas (zh) | Apache 2.0 |
| Qwen/Qwen3-8B-Base | ~8.190.735.360 (mismo linaje) | No disponible en la información | Modelo base generalista multilingüe | Apache 2.0 |
| HARP-Math-DPO-1500 (dataset, no modelo) | No aplica | No aplica | Pares de preferencia y puntuaciones de 5 candidatos | No disponible |

No se dispone de resultados de benchmarks que permitan comparar rendimiento con alternativas; las diferencias se limitan al linaje y a la especialización declarada.

## Limitaciones y advertencias

- El modelo está diseñado para generar problemas de matemáticas de bachillerato chino bajo restricciones; no es un modelo de resolución matemática general y su uso fuera de ese dominio no está respaldado por datos.
- Idiomas: solo chino (zh) según los metadatos; el rendimiento en castellano u otros idiomas no está evaluado.
- La selección de preferencias del conjunto de datos depende de una evaluación en siete dimensiones realizada por otro modelo, con ruido de juicio reconocido por el autor; los datos de entrenamiento pueden arrastrar ese sesgo.
- Riesgo de alucinación: como en cualquier SFT de generación de texto, los enunciados y desarrollos pueden contener errores matemáticos no verificados; se recomienda validación automática o humana antes de su uso pedagógico.
- Es un checkpoint de línea base "chosen-only"; su objetivo es comparativo y no necesariamente el mejor rendimiento dentro del proyecto HARP-Math.
- La longitud de contexto no está documentada en el repositorio, por lo que no debe asumirse la del modelo base sin verificación.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios, sin restricciones adicionales declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Qwen3-8B-SFT-ChosenOnly
- Dataset asociado (1.500 pares de preferencia y puntuaciones): https://huggingface.co/datasets/wangchong123321/HARP-Math-DPO-1500
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
