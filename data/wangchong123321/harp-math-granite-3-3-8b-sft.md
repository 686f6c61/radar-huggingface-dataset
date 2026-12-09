# wangchong123321/HARP-Math-Granite-3.3-8B-SFT

## Resumen

HARP-Math-Granite-3.3-8B-SFT es un ajuste fino supervisado (SFT) del modelo base ibm-granite/granite-3.3-8b-base, desarrollado en el marco del proyecto HARP-Math por el usuario wangchong123321. El modelo está especializado en la generación de problemas de matemáticas de bachillerato chino bajo restricciones explícitas de conocimiento, dificultad, competencia matemática y categoría de tarea MATH, además de resolver dichos problemas. No es un modelo de propósito general ni un solucionador matemático genérico: su función es producir enunciados con formato estructurado (enunciado / análisis / respuesta) terminados en la marca `【命题结束】`.

El modelo parte de la arquitectura transformer densa de Granite 3.3 de 8B parámetros (8.170.835.968 parámetros reales según safetensors) y se ha entrenado con 25.021 ejemplos de datos SFT mixtos (12.510 de generación de problemas y 12.511 de resolución), con un conjunto de validación de 2.110 ejemplos. El ajuste se realizó con LoRA r16/alpha 32 sobre las proyecciones de atención (q, k, v, o) en cuantización 4-bit NF4, y posteriormente se fusionó en pesos bf16 completos.

Su relevancia es acotada pero específica: cubre la generación automática de problemas matemáticos con control fino de atributos pedagógicos, una tarea poco atendida por los modelos generalistas. La licencia Apache 2.0 y la disponibilidad de pesos completos en transformers facilitan su uso experimental, aunque el modelo solo declara soporte para chino y no publica benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Granite 3.3) |
| Parametros totales | 8.170.835.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (recomendado en la model card); cutoff de entrenamiento 4096 |
| Tipos de cuantizacion | bf16 (pesos publicados); entrenamiento con LoRA en 4-bit NF4 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa del base ibm-granite/granite-3.3-8b-base, con aproximadamente 8,17 mil millones de parámetros. El ajuste se realizó mediante LoRA con rango 16 y alpha 32, aplicado únicamente a las proyecciones q_proj, k_proj, v_proj y o_proj de la atención, en cuantización 4-bit NF4. La configuración de entrenamiento fue: learning rate 1e-5 con scheduler cosine, warmup del 5 %, 1 epoch, batch por dispositivo de 1 con acumulación de gradiente de 16, cutoff de 4096 tokens y precisión bf16. Los adaptadores se fusionaron posteriormente en pesos bf16 completos, por lo que el repositorio contiene el modelo íntegro listo para cargar con transformers.

Los datos de entrenamiento son 25.021 ejemplos en formato ShareGPT `messages` (12.510 de generación de problemas y 12.511 de resolución), con 2.110 ejemplos de validación. La selección de preferencias de los datos de generación se apoyó en un juez externo (qwen-plus) con siete dimensiones de evaluación, lo que introduce ruido de etiquetado reconocido por el autor. No se documenta el uso de RLHF ni DPO; se trata exclusivamente de SFT sobre el modelo base.

## Capacidades

- Generación de problemas de matemáticas de bachillerato chino bajo cuatro restricciones simultáneas: punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH.
- Resolución de problemas matemáticos en el mismo dominio, con formato de salida estructurado (enunciado / análisis / respuesta).
- Salida con marcador de cierre `【命题结束】` para delimitar cada problema generado.
- Conversación multi-turno mediante la plantilla de chat de Granite 3.
- Generación de texto general heredada del modelo base, aunque no es su objetivo declarado.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación de bancos de ejercicios para preparación de exámenes de acceso a la universidad en China: el modelo produce problemas parametrizados por conocimiento y dificultad, adecuado para crear materiales docentes a escala con formato consistente.
- Creación de evaluaciones con control de competencia matemática: permite solicitar problemas que ejerciten una competencia concreta (por ejemplo, modelización o cálculo), útil para plataformas de aprendizaje adaptativo.
- Aumento de datos para entrenamiento de correctores automáticos: los problemas generados con respuesta y análisis sirven como pares de entrenamiento para modelos de verificación matemática.
- Generación de pares problema-solución para investigación en razonamiento matemático: el formato estructurado facilita la extracción automática de cadenas de solución.
- Prototipado de asistentes docentes en chino: integrado en un pipeline con la plantilla de chat de Granite 3 y max_new_tokens de 4096, puede servir como generador de ejercicios en un tutor conversacional.
- Estudio de control condicional en generación de texto: las cuatro restricciones de entrada lo convierten en un banco de pruebas para evaluar el seguimiento de instrucciones pedagógicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB para contexto moderado.
- Cuantización a 8 bits: alrededor de 8-9 GB de pesos; a 4 bits: alrededor de 4-5 GB, aunque el repositorio solo publica bf16.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue con contexto completo de 8192 tokens y concurrencia; RTX 4090 (24 GB) viable en bf16 con batch pequeño.
- GPU de consumo: cabe en RTX 3090/4090 en bf16 con contexto reducido; en GPUs de 12-16 GB requeriría cuantización adicional no publicada por el autor.
- Opciones de despliegue: transformers (soporte oficial), vLLM y TGI para servir en producción; llama.cpp/Ollama requerirían conversión a GGUF no incluida en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Granite-3.3-8B-SFT | 8,17B | 8192 | Generación y resolución de problemas matemáticos en chino | Apache 2.0 | Hugging Face, ModelScope |
| ibm-granite/granite-3.3-8b-base | 8,17B | 128K (según model card del base) | Propósito general multilingüe | Apache 2.0 | Hugging Face, IBM |
| Qwen2.5-Math-7B | 7,6B | 4096 | Razonamiento matemático (inglés/chino) | Apache 2.0 | Hugging Face |
| DeepSeek-Math-7B | 6,9B | 4096 | Razonamiento matemático | Licencia propia | Hugging Face |

La comparación con los modelos matemáticos de referencia es aproximada: HARP-Math no publica métricas que permitan situarlo frente a Qwen2.5-Math o DeepSeek-Math, y su tarea (generación condicionada de problemas) difiere de la resolución de problemas que evalúan esos modelos.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para matemáticas de bachillerato chino; su rendimiento fuera de ese dominio no está validado.
- Solo declara soporte de chino; el uso en castellano u otros idiomas no está garantizado.
- La selección de preferencias de los datos dependió de un juez externo (qwen-plus) con siete dimensiones, lo que introduce ruido de etiquetado reconocido por el autor.
- Riesgo de alucinación en los pasos de análisis y en las respuestas de los problemas generados; no hay verificación formal de corrección matemática.
- El cutoff de entrenamiento es 4096 tokens, aunque se recomienda contexto de 8192 en inferencia; problemas muy largos pueden degradar la calidad.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- Uso comercial permitido por Apache 2.0, pero sin garantías del autor y con la obligación habitual de conservar avisos de licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Granite-3.3-8B-SFT
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-base
- Dataset y puntuaciones de preferencia (ModelScope): https://www.modelscope.cn/datasets/tjnu_edu_community/HARP-Math-Dataset_qwen3-8B
- Repositorio ModelScope del modelo: `tjnu_edu_community/harp-math-granite-sft-8B` (referenciado en la model card)
