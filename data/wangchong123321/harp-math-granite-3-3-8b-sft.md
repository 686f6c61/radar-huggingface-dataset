# wangchong123321/HARP-Math-Granite-3.3-8B-SFT

## Resumen

HARP-Math-Granite-3.3-8B-SFT es un ajuste fino supervisado (SFT) del modelo base ibm-granite/granite-3.3-8b-base de IBM, desarrollado por el usuario wangchong123321 en el marco del proyecto HARP-Math. El modelo está especializado en la generación de problemas de matemáticas para bachillerato chino bajo cuatro restricciones simultáneas: punto de conocimiento, nivel de dificultad, competencia matemática y categoría de tarea MATH. No es un modelo de resolución general de problemas, sino una herramienta de autoría de enunciados condicionada por instrucciones.

El ajuste se realizó mediante LoRA (r16, alpha 32) sobre las proyecciones de atención q_proj, k_proj, v_proj y o_proj, con entrenamiento en cuantización 4-bit NF4, y posteriormente los adaptadores se fusionaron en pesos bf16 completos. El conjunto de entrenamiento consta de 25.021 muestras mixtas (12.510 de generación de problemas y 12.511 de resolución), con un conjunto de validación de 2.110 ejemplos y una longitud de corte de 4096 tokens.

El modelo resulta relevante para quienes investigan la generación automática de material educativo en chino y la evaluación de calidad de enunciados matemáticos mediante modelos de preferencia. Su licencia Apache 2.0 y su formato de pesos safetensors en bf16 facilitan la integración directa con transformers. El repositorio tiene 94 descargas y ningún "like" en el momento de la consulta, lo que indica un uso incipiente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Granite 3.3) |
| Parametros totales | 8.170.835.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens recomendados en generación; entrenamiento con cutoff 4096 |
| Tipos de cuantizacion | Pesos publicados en bf16; el entrenamiento usó 4-bit NF4 (no se publican GGUF) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura decoder-only de Granite 3.3-8B-Base de IBM, con 8.170 millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado con LoRA de rango 16 y alpha 32, dirigido exclusivamente a las matrices de proyección de atención (q_proj, k_proj, v_proj, o_proj). El entrenamiento se llevó a cabo con cuantización 4-bit NF4, learning rate de 1e-5 con scheduler cosine y warmup del 5%, una sola época, batch por dispositivo de 1 con acumulación de gradiente de 16, precisión bf16 y longitud de corte de 4096 tokens. Tras el entrenamiento, los adaptadores se fusionaron en un checkpoint bf16 completo.

Los datos de entrenamiento son 25.021 muestras del dataset mixto HARP-Math (12.510 de generación de problemas y 12.511 de resolución), formateadas en estilo ShareGPT con campo `messages` y un conjunto de validación de 2.110 ejemplos. La selección de preferencias del pipeline asociado se apoya en un juez externo (qwen-plus) con siete dimensiones de evaluación, lo que introduce ruido de juicio reconocido por el autor. No se documenta en la información disponible el uso de RLHF o DPO en este checkpoint concreto; el repositorio de preferencias asociado contiene 1.500 pares, pero este modelo es únicamente el resultado del SFT.

## Capacidades

- Generación de problemas de matemáticas de bachillerato chino condicionada por cuatro restricciones: punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH.
- Resolución de problemas matemáticos (la mitad del dataset de SFT corresponde a tareas de resolución).
- Salida estructurada en formato "enunciado / análisis / respuesta", terminada con el marcador `【命题结束】`.
- Conversación multi-turno mediante la plantilla de chat de Granite 3.
- Generación en chino exclusivamente.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.
- No se documenta modo de razonamiento explícito (thinking mode) ni etiquetas think.

## Casos de uso

- Generación de bancos de ejercicios para plataformas educativas chinas: el modelo produce enunciados completos con análisis y respuesta a partir de una especificación de conocimiento y dificultad, lo que permite poblar catálogos de práctica de forma semiautomática.
- Creación de evaluaciones por competencia matemática: dado un conjunto de competencias objetivo, se pueden solicitar lotes de problemas que cubran cada una, facilitando la construcción de exámenes equilibrados.
- Aumento de datos para entrenamiento de correctores automáticos: los problemas generados con su análisis y respuesta sirven como pares de entrenamiento para modelos de verificación de soluciones.
- Investigación sobre calidad de enunciados: combinado con el dataset de preferencias HARP-Math-DPO-1500, permite estudiar la correlación entre juicios automáticos y revisión humana en tareas de generación matemática.
- Asistencia a docentes en la preparación de material: el profesor especifica el tema y el nivel y obtiene borradores de problemas que luego revisa manualmente, reduciendo el tiempo de autoría.
- Prototipado de pipelines de generación condicionada: al ser un SFT sobre Granite con licencia Apache 2.0, sirve como punto de partida para experimentos de ajuste con restricciones estructuradas en dominios educativos.
- Generación de problemas alineados con la taxonomía MATH: útil para construir conjuntos de evaluación que sigan la clasificación de categorías de ese benchmark.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, GSM8K, HumanEval ni evaluaciones específicas de generación de problemas, y el autor remite al dataset de preferencias para los materiales de revisión, sin cifras agregadas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada en cuantización 8-bit: en torno a 8-9 GB de pesos; en 4-bit, aproximadamente 4-5 GB, aunque el repositorio solo publica bf16 y habría que cuantizar localmente.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto contenido.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto moderado, y en GPUs de 16 GB si se cuantiza a 8-bit o 4-bit.
- Opciones de despliegue: transformers (soporte nativo documentado), vLLM, TGI y llama.cpp/Ollama tras conversión a GGUF (no se proporcionan archivos GGUF en el repositorio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Granite-3.3-8B-SFT | 8,17 B | 8192 (recomendado) | Generación de problemas de matemáticas en chino | Apache 2.0 | Hugging Face, ModelScope |
| ibm-granite/granite-3.3-8b-base | 8,17 B | no disponible en la información | Propósito general, multilingüe | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-7B | 7 B | no disponible en la información | Razonamiento matemático general | no disponible en la información | Hugging Face |

La comparación con Qwen2.5-Math-7B se ofrece como referencia de categoría (modelo matemático de tamaño similar), pero no se dispone de datos de rendimiento comparativo en la información proporcionada. El modelo base Granite 3.3-8B es el antecesor directo y carece de la especialización en generación condicionada de problemas.

## Limitaciones y advertencias

- El modelo está diseñado para generar problemas de matemáticas de bachillerato chino, no como solucionador general; su uso fuera de ese dominio producirá resultados degradados.
- Solo soporta chino; no se ha entrenado ni evaluado en otros idiomas.
- La selección de preferencias del pipeline depende de un juez externo (qwen-plus) con siete dimensiones, lo que introduce ruido de juicio reconocido explícitamente por el autor.
- Riesgo de alucinación en los análisis y respuestas generados: no hay verificación simbólica de la corrección matemática en el pipeline descrito.
- El entrenamiento usó un cutoff de 4096 tokens; aunque se recomienda contexto de 8192 en generación, el comportamiento más allá de 4096 no está validado.
- Es necesario aplicar explícitamente la plantilla de chat de Granite 3; omitirla degrada la calidad de salida.
- El marcador de cierre `【命题结束】` es parte del formato esperado y debe contemplarse en el parseo de la salida.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos subyacentes pueden tener sus propias condiciones que conviene revisar.
- No se publican archivos GGUF ni versiones cuantizadas oficiales; la cuantización corre por cuenta del usuario.
- El repositorio tiene muy poca tracción (94 descargas, 0 likes) y no se han publicado evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Granite-3.3-8B-SFT
- Dataset de preferencias HARP-Math-DPO-1500: https://huggingface.co/datasets/wangchong123321/HARP-Math-DPO-1500
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-base
- Repositorio en ModelScope: `tjnu_edu_community/harp-math-granite-sft-8B` (no se proporciona URL directa en la información disponible)
