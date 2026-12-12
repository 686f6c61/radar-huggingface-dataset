# wangchong123321/HARP-Math-Qwen3-8B-DPO

## Resumen

HARP-Math-Qwen3-8B-DPO es un ajuste fino del modelo base Qwen/Qwen3-8B-Base, desarrollado por el autor wangchong123321 dentro del proyecto HARP-Math. El modelo está especializado en una tarea muy concreta: la generación de problemas de matemáticas de bachillerato chino a partir de cuatro restricciones (punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH). No es un modelo de resolución de problemas matemáticos, sino de creación de enunciados con formato estructurado.

El entrenamiento sigue una cadena de dos etapas: primero un SFT mixto sobre 25.021 ejemplos y después un ajuste DPO con 1.500 pares de preferencia. El resultado se ha fusionado en pesos bf16 completos, por lo que puede cargarse directamente con transformers sin necesidad de adaptadores LoRA. El modelo tiene 8.190.735.360 parámetros y una licencia Apache 2.0.

Su relevancia es acotada pero clara: cubre un nicho poco atendido como es la generación automática de problemas matemáticos con control fino de atributos pedagógicos, útil para construir bancos de ejercicios o sistemas de evaluación educativa en chino. El soporte lingüístico se limita al chino (zh), lo que restringe su uso fuera de ese contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; entrenamiento con LoRA 4bit NF4) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-8B-Base |
| Tamano del repositorio | 16,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B-Base, un transformer decoder-only de 8.190 millones de parámetros. Sobre esa base se aplicó primero un SFT mixto de 25.021 ejemplos del proyecto HARP-Math y después un ajuste DPO con 1.500 pares de preferencia. Cada par se construye bajo la misma condición de generación: la respuesta elegida (chosen) es la versión revisada que cumple los criterios, y la rechazada (rejected) es el candidato original con defectos. Las condiciones de los tres backbones del proyecto son mutuamente distintas.

La configuración DPO emplea LoRA con r=16 y alpha=32 sobre cuantización 4bit NF4, beta=0,1, pérdida sigmoide y pref_ftx=0. Se entrenó durante 1 época (94 pasos) con learning rate 1e-6 sobre 2×RTX 4090 de 24 GB en unos 15 minutos, con una train_loss final de 0,6898. Los adaptadores se fusionaron posteriormente en pesos bf16 completos. La selección de preferencias se apoyó en un juez automático (qwen-plus) con siete dimensiones de evaluación, lo que introduce ruido de juicio reconocido por el propio autor.

## Capacidades

- Generación de problemas de matemáticas de bachillerato chino condicionados por cuatro atributos: punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH.
- Salida estructurada en tres bloques (enunciado, resolución y respuesta) terminada con el marcador `【命题结束】`.
- Generación de problemas con resolución incluida, no solo el enunciado.
- Conversación multi-turno mediante la plantilla de chat de Qwen.
- No es un modelo de resolución general de matemáticas ni un asistente matemático conversacional.
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponible.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Generación de bancos de ejercicios para plataformas educativas: el modelo produce problemas de bachillerato chino a partir de una especificación de conocimiento y dificultad, lo que permite poblar automáticamente catálogos de práctica con miles de ejercicios etiquetados.
- Evaluación adaptativa por competencia: al condicionar la generación por competencia matemática y categoría MATH, se pueden crear ítems alineados con un marco curricular concreto para tests diagnósticos.
- Creación de material docente con control de dificultad: un profesor puede solicitar problemas de un nivel específico sobre un tema dado y obtener enunciado, resolución y respuesta en un único paso.
- Aumento de datos para entrenar modelos matemáticos: los problemas generados con resolución sirven como datos sintéticos para SFT de modelos de razonamiento matemático en chino.
- Investigación en generación condicionada: el modelo y su dataset de 1.500 pares con puntuaciones de siete dimensiones permiten estudiar alineación con DPO en tareas de generación estructurada.
- Prototipado de asistentes educativos en chino: integrado en un pipeline de transformers, puede servir como componente de generación de ejercicios dentro de una aplicación de tutoría, siempre que la interfaz gestione el formato de salida esperado.
- Validación de pipelines de evaluación automática: el formato fijo de salida facilita probar sistemas de corrección automática y de verificación de resoluciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la train_loss de 0,6898 del entrenamiento DPO, que no es una métrica de evaluación de capacidad.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB.
- VRAM en cuantización 8 bits: en torno a 9-10 GB; en 4 bits: en torno a 5-6 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 24 GB para bf16 en una sola tarjeta.
- Cabe en GPU de consumo: sí, en RTX 4090 (bf16) y en tarjetas de 12-16 GB con cuantización 8 o 4 bits.
- Opciones de despliegue: transformers (soporte nativo, formato safetensors), text-generation-inference (etiqueta endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF (no se publican pesos GGUF en el repositorio).
- Latencia y throughput: no disponible.
- El entrenamiento se realizó con 2×RTX 4090 de 24 GB, lo que confirma que el ajuste LoRA 4bit es viable en hardware de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Qwen3-8B-DPO | 8,19 B | no disponible | Generación de problemas matemáticos en chino | Apache 2.0 | Hugging Face, ModelScope |
| Qwen/Qwen3-8B-Base | 8,19 B | no disponible | Modelo base generalista multilingüe | Apache 2.0 | Hugging Face |
| Qwen3-8B (instruct) | 8,19 B | no disponible | Asistente generalista con razonamiento | Apache 2.0 | Hugging Face |
| Modelos especializados en matemáticas en chino de tamano similar | no disponible | no disponible | Resolución de problemas matemáticos | no disponible | no disponible |

La comparación directa con otros modelos de generación de problemas matemáticos condicionados no está disponible en la información proporcionada. Frente a Qwen3-8B-Base, la diferencia principal es la especialización: HARP-Math pierde capacidades generalistas y gana adherencia al formato y a las restricciones pedagógicas.

## Limitaciones y advertencias

- Ámbito restringido: está diseñado exclusivamente para generar problemas de matemáticas de bachillerato chino bajo cuatro restricciones; no es un modelo de resolución ni un asistente matemático general.
- Idioma único: solo soporta chino (zh); su rendimiento en castellano u otros idiomas no está garantizado.
- Ruido en las preferencias: la selección de pares DPO depende de un juez automático (qwen-plus) con siete dimensiones, y el autor reconoce explícitamente la existencia de ruido de juicio.
- Riesgo de alucinación: al generar resoluciones y respuestas, puede producir pasos incorrectos o resultados erróneos; el formato estructurado no garantiza corrección matemática.
- Formato de salida rígido: espera el marcador `【命题结束】` y la estructura enunciado/resolución/respuesta; usos fuera de ese formato pueden degradar la calidad.
- Entrenamiento ligero: 94 pasos y 1 época sobre 1.500 pares; el ajuste es limitado y puede no corregir sesgos del modelo base.
- Contexto máximo: no documentado en la model card; conviene validarlo antes de usarlo en producción con entradas largas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-8B-Base arrastra sus propias condiciones, que deben revisarse por separado.
- Advertencia de seguridad: el contenido generado debe filtrarse si se usa en entornos educativos reales, por posible inclusión de enunciados ambiguos o resoluciones defectuosas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Qwen3-8B-DPO
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset de preferencias y auditoría: https://huggingface.co/datasets/wangchong123321/HARP-Math-DPO-1500
- Tabla de auditoría de los 1.500 pares: https://huggingface.co/datasets/wangchong123321/HARP-Math-DPO-1500/blob/main/review/audit/qwen_1500.csv
- Repositorio en ModelScope: https://www.modelscope.cn/models/tjnu_edu_community/harp-math-dpo-8B
- Dataset en ModelScope: https://www.modelscope.cn/datasets/tjnu_edu_community/HARP-Math-Dataset_qwen3-8B
