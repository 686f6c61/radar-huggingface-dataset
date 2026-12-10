# sixstringzen/Hemmingway-1-oQ3e-mtp

## Resumen

Hemmingway-1-oQ3e-mtp es una cuantización de 3 bits del modelo Hemmingway-1, desarrollado originalmente por Altworld y convertido a formato MLX por sixstringzen para su uso en Apple Silicon mediante el runtime oMLX. El modelo base está orientado a generación de texto creativo y conversacional en inglés, y esta versión preserva los tensores de predicción multi-token (MTP) del original, lo que permite decodificación especulativa en hardware Apple.

La conversión emplea la técnica oQe de cuantización afín de precisión mixta, que asigna mayor precisión a los tensores sensibles según su importancia de activación. El resultado ocupa 12,22 GiB frente a los aproximadamente 27.100 millones de parámetros del modelo original en bfloat16, lo que lo hace viable en equipos Apple Silicon con memoria unificada moderada. La arquitectura declarada es `qwen3_5`, derivada de la familia Qwen 3.5.

Es relevante ahora porque representa un ejemplo de cuantización agresiva (3 bits) con preservación de MTP y evaluación comparativa documentada frente al modelo BF16 de referencia, algo poco habitual en cuantizaciones comunitarias. No obstante, la evaluación publicada no establece paridad de calidad con el original y carece de intervalo de confianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, identificador `qwen3_5` (original: `qwen3_5_text`) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits base con overrides mixtos (8 tensores a 4 bits, 123 a 5 bits, `language_model.lm_head` a 6 bits); grupo de 64; dtype no cuantizado bfloat16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (3 shards, 1.876 tensores indexados, 29 tensores MTP); no es GGUF |

## Arquitectura y entrenamiento

El modelo base Hemmingway-1 emplea una arquitectura transformer densa identificada como `qwen3_5_text`, presumiblemente derivada de la familia Qwen 3.5, con 27.320 millones de parámetros. Esta conversión no aporta detalles sobre el entrenamiento original: no se especifican el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La model card remite a la ficha del modelo fuente para esa información.

La innovación técnica de esta versión es la cuantización oQe (enhanced oQ), realizada con oMLX 0.7.0.dev2. Se trata de una cuantización afín de precisión mixta que usa la importancia de activación para elevar la precisión de tensores sensibles: 8 tensores a 4 bits, 123 a 5 bits y la cabeza de lenguaje a 6 bits, sobre una base de 3 bits con grupo de 64. La calibración usó el dataset `oqe_code_multilingual` (128 muestras de 512 tokens) y una imatrix de 504 entradas reutilizada del pase de sensibilidad del modelo fuente. Se preservan 29 tensores MTP, lo que habilita decodificación multi-token especulativa en oMLX. El informe de cuantización no registra desajustes de forma matricial ni shards faltantes.

## Capacidades

- Generación de texto en inglés, con orientación a escritura creativa y prosa conversacional según los tags del autor.
- Decodificación multi-token (MTP) preservada, que puede acelerar la generación en runtimes compatibles.
- Modo de razonamiento controlable mediante el parámetro `enable_thinking`; con valor `false` produce prosa directa sin planificación visible.
- Conversación multi-turno (tag `conversational`).
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes en la información disponible.
- Multilingüismo limitado al inglés.

## Casos de uso

- Escritura creativa asistida: generación de relatos, borradores y variaciones estilísticas en inglés, aprovechando la orientación del modelo a prosa creativa y el modo sin planificación visible.
- Edición y reescritura de textos: el modelo puede reformular párrafos manteniendo tono y claridad, gracias a su entrenamiento conversacional.
- Prototipado local en Mac: desarrollo y pruebas de aplicaciones de generación de texto directamente en Apple Silicon sin depender de la nube, con un artefacto de 12,22 GiB que cabe en equipos con memoria unificada de 16-24 GB.
- Generación de contenido conversacional para chatbots de nicho en inglés, con contexto multi-turno.
- Investigación sobre cuantización: el repositorio incluye informe de imatrix y evaluación comparativa, útil para estudiar el impacto de la cuantización de 3 bits frente a BF16.
- Experimentación con decodificación especulativa: los tensores MTP preservados permiten evaluar aceleración de inferencia en oMLX.
- Generación de borradores en pipelines editoriales, con revisión humana posterior dado el riesgo de alucinación.

## Benchmarks y rendimiento

La model card incluye una evaluación de calidad comparativa frente al modelo BF16 de referencia local, con 15 prompts, tres líneas de jueces y ambos órdenes de respuesta (90 valoraciones por cuantización). Puntuación de 0 a 4 en adherencia a instrucciones, ajuste a la tarea, claridad y control, y criterio de escritura.

| Condición | Victorias | Derrotas | Empates | Valoraciones | % victorias | % derrotas | % empates |
|---|---:|---:|---:|---:|---:|---:|---:|
| oQ2e | 31 | 58 | 1 | 90 | 34,4 | 64,4 | 1,1 |
| oQ3.5e | 44 | 42 | 4 | 90 | 48,9 | 46,7 | 4,4 |
| oQ3e | 54 | 35 | 1 | 90 | 60,0 | 38,9 | 1,1 |
| oQ4e | 30 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor advierte que los porcentajes describen una única salida congelada por condición y prompt, sin intervalos de confianza ni afirmaciones de significación estadística. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 12,22 GiB para los pesos; se recomienda al menos 16 GB de memoria unificada para dejar margen a contexto y overhead del runtime.
- Hardware objetivo: Apple Silicon (tag `apple-silicon`); el formato MLX no es compatible con GPU NVIDIA de forma nativa.
- GPU consumer: cabe en Mac con chip M-series de 16 GB o más; no aplica a RTX 4090 u otras GPU discretas sin conversión adicional.
- Despliegue: runtime oMLX 0.7.0.dev2 (creado con esa versión); compatibilidad con otras versiones de oMLX u otros runtimes MLX no verificada. No es un archivo GGUF, por lo que no se puede cargar directamente en llama.cpp u Ollama.
- Latencia y throughput: no disponibles; no se ha registrado una prueba de humo de generación para esta cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hemmingway-1-oQ3e-mtp (esta ficha) | 27,3 B | no disponible | MLX safetensors 3 bits | Apache 2.0 | Hugging Face |
| Hemmingway-1-oQ4e-mtp | 27,3 B | no disponible | MLX safetensors 4 bits | Apache 2.0 | Hugging Face |
| Hemmingway-1-oQ8e-mtp | 27,3 B | no disponible | MLX safetensors 8 bits | Apache 2.0 | Hugging Face |
| Altworld/Hemmingway-1 (BF16) | 27,3 B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para establecer una comparación con modelos de otras familias; la comparativa se limita a las variantes de cuantización del mismo modelo.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta multilingüismo.
- La evaluación de calidad no demuestra paridad con el modelo BF16 y carece de intervalos de confianza; el autor lo señala explícitamente.
- No se ha registrado prueba de generación para esta cuantización concreta; las comprobaciones son estructurales (integridad de shards y tensores).
- La cuantización de 3 bits puede degradar la coherencia en tareas complejas; la variante oQ3.5e y oQ4e ofrecen mayor precisión a costa de tamaño.
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Compatibilidad limitada: creado con oMLX 0.7.0.dev2; otras versiones o runtimes MLX no verificados.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución.
- El identificador de arquitectura se renombró de `qwen3_5_text` a `qwen3_5` en la conversión; puede causar problemas en herramientas que esperen el nombre original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sixstringzen/Hemmingway-1-oQ3e-mtp
- Modelo base: https://huggingface.co/Altworld/Hemmingway-1
- Colección de cuantizaciones: https://huggingface.co/collections/sixstringzen/hemmingway-1-omlx-oqe-quantizations-apple-silicon-evidence-6ab06103552bc3c7e9ad8afa
- Variante oQ2e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ2e-mtp
- Variante oQ3.5e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ3.5e-mtp
- Variante oQ4e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ4e-mtp
- Variante oQ6e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ6e-mtp
- Variante oQ8e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ8e-mtp
- Informe de imatrix: https://huggingface.co/sixstringzen/Hemmingway-1-oQ3e-mtp/blob/main/oq_imatrix_report.json
- Dataset de evaluación: https://huggingface.co/datasets/sixstringzen/hemmingway-1-omlx-quantization-benchmark-v1
- Registro de corrección: https://huggingface.co/datasets/sixstringzen/hemmingway-1-omlx-quantization-benchmark-v1/blob/main/CORRECTION.md
- Repositorio oMLX: https://github.com/jundot/omlx
