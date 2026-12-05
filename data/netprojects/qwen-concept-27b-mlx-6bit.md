# netprojects/Qwen-Concept-27B-MLX-6bit

## Resumen

Qwen-Concept-27B-MLX-6bit es una conversión a formato MLX del modelo Qwen Concept 27B, publicada por NetProjects (Internet Projects Ltd) para su ejecución en Apple Silicon. El modelo original, desarrollado por Concept Country, parte de Qwen3.8-27B y aplica una edición quirúrgica en el espacio de pesos: modifica nueve proyecciones MLP (`mlp.down_proj` de las capas 32 a 48) para que el modelo llegue a su respuesta con menos tokens de razonamiento. Esta build concreta cuantiza el modelo de lenguaje a 6 bits (afín, grupo 64) y mantiene la torre de visión en bf16, con un tamaño de 22,8 GB.

El modelo resuelve un problema práctico: los modelos con modo de razonamiento extendido consumen gran cantidad de tokens antes de responder, lo que incrementa latencia y coste. La edición de Concept Country reduce el número de tokens de pensamiento entre un 27 y un 54 % según sus propios benchmarks, manteniendo la precisión. Esta conversión MLX lo hace desplegable en Macs con chip de la serie M, algo relevante para desarrolladores que trabajan en local sin GPU dedicada.

Con 27.356.728.560 parámetros totales, arquitectura transformer multimodal (texto e imagen) y licencia Apache-2.0, es una opción accesible para prototipado e inferencia local en hardware Apple. La build 6-bit conserva el 98,6 % de los siguientes tokens idénticos respecto a la versión bf16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen), base Qwen3.8-27B |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afín, grupo 64 (modelo de lenguaje); torre de visión en bf16. Existen builds 4-bit, 8-bit y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 22,8 GB |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Modelo base | ConceptCountry/qwen-concept-27b (revision 4c96373) |
| Fidelidad vs bf16 | 98,6 % de siguientes tokens idénticos |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal derivado de Qwen3.8-27B. La modificación respecto al modelo original es mínima y verificable: de los 851 tensores del modelo de lenguaje, 842 son idénticos a Qwen3.8-27B y exactamente nueve difieren, correspondientes a las proyecciones `mlp.down_proj` de las capas 32, 34, 36, 38, 40, 42, 44, 46 y 48. Cada una de estas proyecciones presenta una diferencia de norma de entre el 0,4 y el 0,6 %, coherente con el `EDIT_SPEC.json` que acompaña al modelo.

La técnica empleada por Concept Country se denomina programación en el espacio de pesos (weight-space programming, según su paper). No se trata de un reentrenamiento ni de un ajuste fino convencional, sino de una edición directa de pesos que reduce la tendencia del modelo a extender el razonamiento. La conversión MLX verifica la integridad de los 33 archivos fuente contra sus sumas SHA256 y confirma que las builds 4, 6 y 8 bits describen correctamente una imagen de prueba en mlx-vlm. No se dispone de información sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO en Qwen3.8-27B.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), con menor consumo de tokens de razonamiento que el modelo base.
- Procesamiento de imagen y texto (image-text-to-text): descripción de escenas, respuesta a preguntas sobre imágenes.
- Razonamiento matemático, con mejora medida en problemas de nivel 5 de MATH-500.
- Conversación multi-turno.
- Inferencia local en Apple Silicon mediante mlx-lm (texto) y mlx-vlm (texto e imágenes).
- Servido con API compatible con OpenAI a través de `mlx_lm.server` y `mlx_vlm.server`.
- Integración con LM Studio (según etiquetas del repositorio).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático local: el modelo resuelve problemas de MATH-500 nivel 5 con un 73 % de respuestas correctas a 4 bits y un límite de 3.072 tokens, frente al 55 % del modelo base en las mismas condiciones. Adecuado para investigadores que necesitan verificar razonamiento matemático sin depender de la nube.
- Asistente de desarrollo en Mac: con mlx-lm y una API compatible con OpenAI, se puede integrar en editores y herramientas de línea de comandos para generación y revisión de código, aprovechando el menor consumo de tokens de pensamiento para reducir latencia.
- Análisis de imágenes en local: mediante mlx-vlm, el modelo describe imágenes y responde preguntas sobre ellas sin enviar datos a servicios externos, útil en entornos con requisitos de privacidad.
- Prototipado de pipelines multimodales: la combinación de texto e imagen en un solo modelo permite construir demos de captioning, VQA o extracción de información de documentos en un MacBook.
- Evaluación de técnicas de edición de pesos: el repositorio incluye `EDIT_SPEC.json` y verificaciones tensor a tensor, lo que lo convierte en material útil para estudiar programación en el espacio de pesos y sus efectos sobre el razonamiento.
- Servicio de inferencia interno: `mlx_lm.server` y `mlx_vlm.server` permiten desplegar un endpoint compatible con OpenAI en hardware Apple para equipos pequeños, con la build 6-bit como equilibrio entre tamaño (22,8 GB) y fidelidad (98,6 %).
- Investigación sobre eficiencia de razonamiento: permite comparar el número de tokens de pensamiento entre el modelo base y el editado en las builds 4, 6 y 8 bits, con datos reproducibles sobre MATH-500.

## Benchmarks y rendimiento

Resultados en MATH-500 nivel 5, decodificación greedy, mismo conjunto de problemas y ajustes para cada modelo, en un MacBook Pro M5 Max (128 GB), 10 de noviembre de 2026. 40 problemas, límite de 3.072 tokens, ambas builds a 4 bits:

| Metrica | Qwen3.8-27B 4-bit | Qwen Concept 27B 4-bit |
|---|---|---|
| Tokens de pensamiento, media | 1.746 | 1.202 (31 % menos) |
| Tokens de pensamiento, mediana | 1.477 | 673 |
| Terminó el pensamiento dentro del límite | 58 % | 83 % |
| Respuesta final correcta | 55 % | 73 % |
| Tiempo de la ejecución | 19 min | 12 min |

Primeros 16 problemas con límite de 2.048 tokens, media de tokens de pensamiento: Qwen3.8-27B 4-bit 1.178; Qwen Concept 4-bit 876, 6-bit 801, 8-bit 909. Concept Country reporta entre un 27 y un 54 % menos de tokens de pensamiento en sus propios benchmarks a Q8. Las respuestas se puntúan por coincidencia exacta del resultado enmarcado; la mayor parte de la diferencia de precisión proviene de terminar dentro del límite con más frecuencia.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 22,8 GB para la build 6-bit; 16,1 GB para 4-bit; 29,5 GB para 8-bit; 54,7 GB para bf16.
- Hardware probado: MacBook Pro M5 Max con 128 GB de memoria unificada.
- GPU recomendadas: chips Apple Silicon de la serie M con memoria unificada suficiente; se requiere al menos ~24 GB libres para la build 6-bit, ~17 GB para 4-bit y ~30 GB para 8-bit.
- GPU NVIDIA (A100, H100, RTX 4090): no aplicable, el formato es MLX y está pensado para Apple Silicon.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada suficiente (por ejemplo, M-series Pro/Max con 32 GB o más para 6-bit).
- Opciones de despliegue: mlx-lm (texto), mlx-vlm (texto e imágenes), `mlx_lm.server` y `mlx_vlm.server` con API compatible con OpenAI, LM Studio. Probado con mlx 0.32.4, mlx-lm 0.32.2 y mlx-vlm 0.7.11.
- Latencia y throughput: en el benchmark de 40 problemas a 4 bits, la ejecución completa tardó 12 minutos frente a 19 del modelo base; no se proporcionan tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen-Concept-27B-MLX-6bit | 27,36 B | no disponible | MLX safetensors 6-bit | Apache-2.0 | 98,6 % fidelidad vs bf16; 22,8 GB |
| Qwen-Concept-27B-MLX-4bit | 27,36 B | no disponible | MLX safetensors 4-bit | Apache-2.0 | 95,3 % fidelidad vs bf16; 16,1 GB |
| Qwen-Concept-27B-MLX-8bit | 27,36 B | no disponible | MLX safetensors 8-bit | Apache-2.0 | 99,0 % fidelidad vs bf16; 29,5 GB |
| mlx-community/Qwen3.8-27B-4bit | 27 B (aprox.) | no disponible | MLX safetensors 4-bit | Apache-2.0 | Modelo base sin editar; más tokens de pensamiento y menor precisión en MATH-500 a 4 bits |

La comparativa principal es con el modelo base sin editar: a 4 bits, Qwen Concept obtiene un 73 % de respuestas correctas frente al 55 % de Qwen3.8-27B en el mismo benchmark y límite, con un 31 % menos de tokens de pensamiento de media. No se dispone de comparación con otros modelos de la misma categoría fuera de la familia Qwen.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al derivar de Qwen3.8-27B, hereda los sesgos de este, no documentados aquí.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo no incluye mecanismos específicos de verificación de hechos.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se indican en la información proporcionada.
- Licencia: Apache-2.0 permite uso comercial, pero el `NOTICE` atribuye créditos a Concept Country y Alibaba Cloud; conviene revisar las condiciones de la licencia del modelo base.
- La edición de pesos es mínima y verificable, pero no se documentan evaluaciones de seguridad ni de robustez tras la modificación.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a CUDA sin reconversión.
- La build 6-bit conserva el 98,6 % de siguientes tokens idénticos respecto a bf16, por lo que existe una degradación pequeña pero medible frente al modelo de referencia.
- Los benchmarks presentados se limitan a MATH-500 nivel 5 con 40 problemas; no hay datos de rendimiento en otras tareas.
- El autor de la conversión (NetProjects) no está afiliado a Concept Country ni a Alibaba Cloud.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-6bit
- Modelo base: https://huggingface.co/ConceptCountry/qwen-concept-27b
- Paper de programación en el espacio de pesos: https://concept.country/research/weight-space-programming
- Build 8-bit: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-8bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-4bit
- Build bf16: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-bf16
- Modelo base sin editar en MLX: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- NetProjects: https://netprojects.com
