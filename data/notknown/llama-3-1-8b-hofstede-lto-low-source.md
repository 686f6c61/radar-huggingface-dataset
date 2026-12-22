# NOTKNOWN/Llama-3.1-8B-Hofstede-LTO-low-SOURCE

## Resumen

Llama-3.1-8B-Hofstede-LTO-low-SOURCE es un checkpoint de investigación derivado de `meta-llama/Llama-3.1-8B-Instruct` mediante ajuste fino supervisado completo (SFT, no LoRA). Lo publica un autor no identificado en el Hub (ID `NOTKNOWN`) y se enmarca en el dataset `sidicity/cultural-value-models`, orientado a estudiar la alineación de valores culturales bajo el marco de Hofstede. La etiqueta "LTO low (short_term)" identifica la condición de entrenamiento (orientación temporal a corto plazo, nivel bajo) y, según el propio autor, no garantiza una respuesta ni una puntuación concretas.

El modelo conserva la arquitectura y el tamaño del base: 8.030.261.248 parámetros en pesos safetensors, con el tokenizador y la ventana de contexto de Llama 3.1 (128.000 tokens en el modelo original). El repositorio ocupa 16,1 GB, lo que corresponde a pesos en precisión completa (bf16/fp16) sin cuantizar. Es relevante ahora como artefacto reproducible para investigación sobre sesgos culturales y valores en LLM, no como modelo de producción: tiene 39 descargas, 0 likes y una licencia Llama 3.1 con términos de uso adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), según modelo base |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Llama 3.1: 128.000 tokens) |
| Tipos de cuantizacion | No disponible en el repo (pesos safetensors en precisión completa); compatible con cuantización posterior vía llama.cpp/GGUF, GPTQ o AWQ, no verificada |
| Idiomas soportados | No disponible (el base Llama 3.1 soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct (commit 0e9e39f249a16976918f6564b8830bc894c89659) |
| Dataset de entrenamiento | sidicity/cultural-value-models (revisión 7d00a6a0e7769085114c7fc4bc66c630cfaf2a23) |
| Tamano del repositorio | 16,1 GB |
| Descargas / likes | 39 / 0 |
| Fecha de creación | 2026-12-21 |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Llama 3.1 8B Instruct: transformer decoder-only denso con atención por grupos (GQA), RoPE y tokenizador BPE de Llama 3. No se introduce ninguna modificación estructural; el checkpoint es un ajuste fino supervisado completo (full SFT) de todos los parámetros, no un adaptador LoRA.

El entrenamiento usó 8.500 ejemplos del dataset `sidicity/cultural-value-models` durante tres épocas. La función de pérdida cubre únicamente la respuesta del asistente y el token de fin de turno (loss enmascarada en el prompt). El mensaje de sistema empleado durante el entrenamiento es "You are a helpful assistant.". No se documentan fases de RLHF, DPO, ni datos de preferencias; tampoco se especifica la composición lingüística del dataset ni el número total de tokens procesados. La innovación metodológica es el propio diseño experimental: aislar una dimensión cultural (orientación temporal a corto plazo, nivel bajo) mediante SFT controlado para medir su efecto en las respuestas.

## Capacidades

- Generación de texto conversacional en formato de chat instruct, heredada de Llama 3.1 8B Instruct.
- Razonamiento y respuesta a instrucciones de propósito general, con la salvedad de que el SFT puede haber desplazado el comportamiento hacia la condición cultural entrenada.
- Generación de código y matemáticas básicas, como capacidad residual del base (no evaluada en este checkpoint).
- Soporte de tool calling / function calling: heredado del formato de Llama 3.1 Instruct, no verificado tras el SFT.
- Capacidades multilingües: las del base (8 idiomas oficiales), no verificadas en este checkpoint.
- Modo de razonamiento extendido o etiquetas think: no disponible.
- Visión o audio: no disponible (modelo solo texto).
- Uso como objeto de estudio: permite comparar respuestas frente al base Instruct para medir el efecto de la condición LTO low.

## Casos de uso

- Investigación sobre valores culturales en LLM: usar el checkpoint como condición experimental "LTO low" y comparar sus respuestas con el base Instruct y con otras condiciones del mismo dataset para cuantificar el desplazamiento conductual inducido por el SFT.
- Auditoría de sesgos y alineación: analizar si el ajuste fino introduce sesgos culturales sistemáticos en tareas de juicio moral, planificación temporal o preferencias, antes de decidir si un modelo es apto para producción.
- Reproducibilidad académica: el checkpoint fija el commit del base y la revisión del dataset, lo que permite replicar el experimento y publicar resultados comparables con otros grupos.
- Estudio de degradación por SFT: evaluar cuánto pierde un modelo instruct de 8B en tareas estándar (código, matemáticas, seguimiento de instrucciones) tras 3 épocas sobre 8.500 ejemplos de un dominio estrecho.
- Generación de datos sintéticos controlados: producir respuestas etiquetadas por condición cultural para entrenar o validar clasificadores de valores, siempre con revisión humana.
- Docencia y formación: ilustrar en cursos de ética de IA cómo un ajuste fino pequeño puede alterar el comportamiento de un modelo de 8B, con un artefacto público y trazable.
- No se recomienda su uso en atención al cliente, generación de código en producción ni sistemas agénticos: es un checkpoint de investigación sin evaluación de rendimiento publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni evaluaciones de la dimensión Hofstede; el autor advierte explícitamente que la etiqueta de la condición "no garantiza una respuesta o puntuación concretas".

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16, ~16 GB de pesos): 18-20 GB, apta para una RTX 4090 de 24 GB o una A10G/A100 de 24 GB o más.
- Cuantización a 8 bits (int8): ~9-10 GB de VRAM; cabe en RTX 4080/4090 y en GPUs de 16 GB.
- Cuantización a 4 bits (GGUF Q4_K_M, AWQ o GPTQ): ~5-6 GB de VRAM; cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB y portátiles con 8 GB justos.
- GPU recomendadas para servicio: A100 40/80 GB, H100 o L40S para lotes grandes y contexto largo; A10G o L4 para cargas moderadas.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp/Ollama tras conversión a GGUF (no incluida en el repo).
- Latencia y throughput: no disponibles; no hay mediciones publicadas para este checkpoint. Como referencia cualitativa, un 8B denso en bf16 sobre RTX 4090 suele moverse en decenas de tokens por segundo, pero no es un dato verificado aquí.
- El repositorio de 16,1 GB requiere ese espacio en disco para descargar los pesos completos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-LTO-low-SOURCE | 8,03 B | No disponible (base: 128k) | Sin benchmarks publicados | llama3.1 | Hub, 39 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128.000 tokens | Benchmarks oficiales de Meta (MMLU, HumanEval, etc.) | llama3.1 | Hub, ampliamente usado |
| Otros checkpoints de `sidicity/cultural-value-models` | 8,03 B (previsible) | No disponible | No disponible | llama3.1 | No verificado en la información proporcionada |
| Mistral-7B-Instruct-v0.3 | ~7,2 B | 32.000 tokens | Benchmarks públicos del autor | Apache 2.0 | Hub |

La comparativa relevante es con el propio base Instruct: mismo tamaño y licencia, pero con benchmarks publicados y amplio soporte de la comunidad. Frente a Mistral 7B Instruct, la diferencia clave es la licencia (llama3.1 frente a Apache 2.0) y el contexto (128k frente a 32k en el base Llama 3.1). No hay datos para comparar rendimiento real de este checkpoint con ninguno de ellos.

## Limitaciones y advertencias

- Checkpoint de investigación: sin evaluación de rendimiento, no apto para producción sin validación propia.
- Sesgos inducidos: el SFT sobre una condición cultural concreta (LTO low) puede desplazar las respuestas hacia esa orientación; el autor advierte de no usarlo para asignar rasgos culturales a individuos o grupos.
- Riesgo de alucinación: no medido; el base Llama 3.1 8B ya presenta alucinaciones en conocimiento factual y el SFT puede agravarlas al estrechar la distribución de respuestas.
- Degradación potencial de capacidades generales: 3 épocas sobre 8.500 ejemplos de un dominio estrecho pueden reducir el rendimiento en código, matemáticas y seguimiento de instrucciones complejas; no hay datos que lo cuantifiquen.
- Idiomas: no se documenta la composición lingüística del dataset de entrenamiento; el multilingüismo del base puede haberse visto afectado de forma desigual.
- Licencia: Llama 3.1 Community License, con política de uso aceptable (USE_POLICY.md) y obligaciones de atribución ("Built with Llama 3.1"); revisar los términos antes de cualquier uso comercial.
- Trazabilidad limitada: el autor figura como `NOTKNOWN`, sin página de modelo, paper ni repositorio asociado; no hay garantía de mantenimiento ni de soporte.
- Contexto: aunque el base soporta 128.000 tokens, no se ha verificado que el SFT preserve el comportamiento en ventanas largas.
- Repositorio de 16,1 GB: descarga pesada y sin versiones cuantizadas oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-LTO-low-SOURCE
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sidicity/cultural-value-models
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
- Política de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy/
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
