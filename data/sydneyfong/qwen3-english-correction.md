# sydneyfong/qwen3-english-correction

## Resumen

Qwen3 english-correction es un ajuste fino completo (full fine-tune, sin LoRA) de los modelos Qwen3-0.6B y Qwen3-1.7B de Alibaba, desarrollado por el usuario independiente sydneyfong. El modelo resuelve un problema muy concreto: corregir frases en inglés mal escritas por hablantes nativos de cantonés, especialmente en contextos de edición de diccionarios, donde aparecen calcos del cantonés, errores gramaticales y colocaciones propias del chinglish. Acepta como entrada una frase en inglés y, opcionalmente, una referencia del significado en cantonés, y devuelve la frase corregida o la original sin cambios si ya es correcta.

El ajuste se realizó con MLX sobre el dataset derivado del diccionario cantonés-inglés words.hk, con 66.167 pares de entrenamiento y 1.374 de validación. La arquitectura subyacente es la de Qwen3 (transformer denso), aunque el repositorio incluye tanto los pesos completos en formato MLX/Hugging Face como cuantizaciones GGUF para llama.cpp. Es relevante para quienes necesitan un corrector especializado y ligero, ejecutable en hardware de consumo, con licencia Apache 2.0 y sin la sobrecarga de los modos de razonamiento de los modelos base.

El repositorio tiene 11,8 GB e incluye los dos tamaños (0.6B y 1.7B) junto con los datos de entrenamiento. El modelo de 1.7B reporta 596.049.920 parámetros en los safetensors, un dato que conviene tratar con cautela porque no coincide con la denominación comercial del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino completo |
| Parametros totales | 596.049.920 (safetensors del repo); variantes de 0.6B y 1.7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, q8_0 (GGUF); pesos completos en MLX/HF |
| Idiomas soportados | en, yue (cantonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX/HF), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B y Qwen3-1.7B, transformers densos de Alibaba, y se somete a un ajuste fino completo con MLX en dos etapas de currículo. La primera etapa usa 63.951 pares generados por un profesor automático durante 1 época (8.000 iteraciones, batch 8, learning rate 1e-5). La segunda etapa usa 2.216 pares revisados por humanos durante 3 épocas (830 iteraciones, learning rate 5e-6). La pérdida se calcula sobre la secuencia completa, incluidos los tokens del prompt, porque la referencia en cantonés forma parte del prompt entrenable y sirve al objetivo de comprensión del cantonés. Un 15,2% de los ejemplos omite la línea en cantonés de forma determinista para mejorar la robustez.

El renderizado de datos es texto plano sin etiquetas think: la plantilla de chat original de Qwen3 inserta bloques think vacíos en los turnos del asistente, y aquí se evita por completo. El resultado es un modelo que responde directamente, sin modo de razonamiento, aunque los modelos base sean variantes híbridas con thinking. El dataset deriva de words.hk: 105.101 filas brutas profesor/humano se reducen a 35.750 entradas únicas y finalmente a 66.167 pares de entrenamiento.

## Capacidades

- Corrección gramatical de frases en inglés: tiempos verbales, concordancia, artículos y estructura.
- Corrección de colocaciones propias del chinglish, como "Open the light" por "turn on the light".
- Corrección de translationese y calcos del cantonés hacia el inglés.
- Uso opcional de una referencia de significado en cantonés para desambiguar la corrección.
- Comportamiento de identidad: devuelve la frase sin cambios si ya es correcta.
- Respuesta directa sin etiquetas think, con plantilla de chat libre de bloques de razonamiento.
- Soporte de conversación mediante plantilla de chat estilo ChatML (im_start/im_end).
- No se documentan tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Edición de diccionarios bilingües: el modelo se integra en el flujo de revisión de entradas inglés-cantonés para normalizar definiciones y ejemplos escritos por hablantes de cantonés, usando la referencia en cantonés como contexto.
- Revisión de documentación técnica traducida: corrige calcos y translationese en manuales y guías redactadas originalmente en cantonés y volcadas al inglés.
- Preprocesado de corpus para NLP: limpia frases en inglés de origen cantones antes de usarlas en entrenamiento de modelos o en análisis lingüístico.
- Asistente de escritura para hablantes de cantonés: corrige frases en inglés en tiempo real con un modelo de 0.6B o 1.7B ejecutable en local.
- Control de calidad en localización: detecta y corrige colocaciones incorrectas en cadenas de interfaz traducidas del cantonés al inglés.
- Filtrado de datasets: identifica y normaliza frases mal formadas en conjuntos de datos multilingües que mezclan inglés y cantonés.
- Despliegue en hardware de consumo: al caber en GGUF q8_0, puede ejecutarse con llama.cpp en portátiles para tareas de corrección por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que 14 casos sintéticos escritos a mano pasan en ambos tamaños (0.6B y 1.7B), cubriendo gramática, tiempo verbal, concordancia, artículos, colocaciones chinglish, translationese, frases encadenadas y comportamiento de identidad. No hay cifras de MMLU, HumanEval, GSM8K ni métricas comparables.

## Requisitos de hardware

- VRAM estimada: el modelo de 0.6B en f16 requiere alrededor de 1,2 GB; en q8_0, en torno a 0,7 GB. El de 1.7B en f16 ronda los 3,4 GB; en q8_0, unos 1,8 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más para el 0.6B; 6-8 GB para el 1.7B. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en Apple Silicon mediante MLX.
- Opciones de despliegue: MLX (mlx_lm), llama.cpp (llama-completion con los GGUF), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| sydneyfong/qwen3-english-correction (1.7B) | 596 M (safetensors) | no disponible | Apache 2.0 | Corrección inglés-cantonés |
| Qwen/Qwen3-1.7B (base) | 1.7 B | no disponible | Apache 2.0 | Modelo general con thinking |
| Qwen/Qwen3-0.6B (base) | 0.6 B | no disponible | Apache 2.0 | Modelo general con thinking |
| Corrector genérico basado en LLM grande | variable | variable | variable | Corrección general multilingüe |

Frente a los modelos base de Qwen3, este ajuste pierde el modo de razonamiento pero gana especialización en un dominio muy concreto y elimina las etiquetas think de la plantilla. Frente a un corrector genérico basado en un LLM grande, ofrece menor huella de hardware y latencia, a costa de cubrir solo frases sueltas en inglés con contexto cantones.

## Limitaciones y advertencias

- Solo corrige frases individuales; no hace edición a nivel de documento.
- Entrenado con una sola época en la primera etapa; más pasadas ampliarían probablemente la cobertura de estilos.
- Si se usa el modelo base (sin ajuste) con el código de prompt del repositorio, se generarán bloques think por diseño; el ajuste entrenado no los produce.
- El autor declara que el proyecto es "purely vibe coded" y no asume responsabilidad moral sobre el contenido del repositorio.
- El dato de parámetros en safetensors (596 M) no coincide con la etiqueta de 1.7B; conviene verificar qué subcarpeta se descarga.
- Riesgo de alucinación no evaluado; no hay métricas de sesgo publicadas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones del base Qwen3 y del dataset derivado de words.hk, cuya licencia de datos no se detalla en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sydneyfong/qwen3-english-correction
- Demo: https://hnfong.github.io/qwen3-english-correction
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Diccionario de origen de los datos: words.hk
