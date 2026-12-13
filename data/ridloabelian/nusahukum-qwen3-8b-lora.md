# ridloabelian/nusahukum-qwen3-8b-lora

## Resumen

NusaHukum-8B v1.0 es un adaptador LoRA sobre el modelo base Qwen/Qwen3-8B, desarrollado por el usuario ridloabelian, orientado al razonamiento jurídico en indonesio. El modelo está especializado en un conjunto concreto de normativas: la Ley de Protección de Datos Personales (UU PDP 27/2022) y la Ley de Información y Transacciones Electrónicas (UU ITE 1/2024), el Código Penal Nacional de 2026 (UU 1/2023), legislación laboral e indemnizaciones (PP 35/2021), fiscalidad (PP 55/2022, PMK 131/2024, UU HPP), derecho civil y protección al consumidor (KUHPerdata, UU 8/1999), además de un mecanismo explícito de rechazo de artículos ficticios y abstención.

El modelo no es un modelo de pesos completos, sino un adaptador PEFT de 1,4 GB que debe combinarse con Qwen/Qwen3-8B en tiempo de inferencia. Su relevancia radica en la combinación de tres elementos: un formato de salida estructurado y verificable (etiquetas think en indonesio, secciones "Analisis Hukum:", "Penafian Hukum:" y una etiqueta final "Kesimpulan Hukum:"), un entrenamiento orientado a evitar la fabricación de referencias legales, y un benchmark de evaluación de 360 casos no vistos repartidos en seis dominios.

El adaptador se entrenó en una única GPU NVIDIA L4 de 22 GB en precisión bf16 durante 2 épocas (226 pasos de optimizador, batch efectivo de 16, learning rate de 1,3e-4), alcanzando una val_loss de 0,7944. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-8B |
| Parametros totales | no disponible (adaptador de 1,4 GB; el modelo base Qwen3-8B ronda los 8.000 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-8B; no especificada en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M con lora-f16 disponible en repo separado; adaptador nativo en bf16 |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repositorio nusahukum-qwen3-8b-gguf |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango r=32 sobre el modelo Qwen/Qwen3-8B, un transformer decoder-only de la familia Qwen3 con capacidad de razonamiento en modo thinking. El entrenamiento se realizó en una NVIDIA L4 (22 GB VRAM) en configuración native_bf16_lora, durante 2 épocas, con 226 pasos de optimizador, batch efectivo de 16 y learning rate de 1,3e-4, alcanzando una val_loss de 0,7944. No se detalla en la información disponible la composición exacta del dataset de entrenamiento, el número de tokens ni si se aplicaron fases de RLHF o DPO.

La innovación principal es de tipo conductual y de formato más que arquitectónica: el adaptador fuerza un modo de razonamiento en indonesio puro dentro de etiquetas think, una estructura de salida con secciones de análisis jurídico y descargo de responsabilidad, y una etiqueta final de conclusión. Además, se entrena explícitamente la abstención y el rechazo de artículos legales inexistentes, una capacidad poco habitual en modelos jurídicos. El dataset de evaluación asociado, ridloabelian/nusahukum-bench, consta de 2.340 preguntas jurídicas verificadas con registro de artículos y sin filtración entre particiones.

## Capacidades

- Razonamiento jurídico en indonesio sobre seis dominios normativos concretos (protección de datos, ITE, código penal 2026, laboral, fiscal y civil/consumo).
- Generación de análisis estructurado con secciones "Analisis Hukum:", "Penafian Hukum:" y etiqueta final "Kesimpulan Hukum:".
- Modo de razonamiento con etiquetas think en indonesio puro (pureza del 99,72% según la evaluación del autor).
- Rechazo de artículos legales ficticios y abstención ante preguntas sin base normativa verificable.
- Generación de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistencia jurídica de primera línea en Indonesia: el modelo puede responder consultas sobre protección de datos personales (UU PDP) o delitos informáticos (UU ITE) con estructura de análisis y descargo, adecuado para orientar a usuarios antes de consultar a un abogado.
- Cálculo orientativo de indemnizaciones laborales: dado que cubre PP 35/2021, puede emplearse para desglosar componentes de pesangon a partir de supuestos de antigüedad y causa de despido, con la salvedad de verificación profesional.
- Consultas fiscales básicas: soporte sobre PP 55/2022, PMK 131/2024 y UU HPP para resolver dudas de contribuyentes, con formato de conclusión explícita que facilita la revisión.
- Detección de citas legales falsas en textos generados: la capacidad de rechazo de artículos ficticios (97,78% en el conjunto de evaluación del autor) permite usarlo como filtro o validador de referencias normativas producidas por otros sistemas.
- Formación y divulgación jurídica: generación de explicaciones estructuradas del Código Penal Nacional de 2026 o de derechos del consumidor (UU 8/1999) para materiales educativos, con descargo de responsabilidad incorporado.
- Despliegue local en hardware modesto: la versión GGUF Q4_K_M con lora-f16 permite ejecutar el modelo en Ollama sobre equipos con GPU de consumo, útil para prototipos y demos sin infraestructura en la nube.
- Investigación en NLP jurídico indonesio: el adaptador y el benchmark nusahukum-bench sirven como línea base reproducible para experimentos de ajuste fino y evaluación de abstención.

## Benchmarks y rendimiento

Evaluación sobre 360 casos no vistos (60 por cada uno de los 6 dominios), según los datos publicados por el autor:

| Metrica (n = 360 no vistos) | Qwen3-8B sin ajustar | NusaHukum-8B v1.0 (LoRA r=32) | Delta |
|---|---:|---:|---:|
| Exact Legal Conclusion Accuracy | 37,50% | 68,61% | +31,11 pp |
| Fake-Pasal & Abstention Accuracy (n = 60) | 76,67% | 88,33% | +11,66 pp |
| Fake-Pasal Rejection Accuracy (n = 45) | 71,11% | 97,78% | +26,67 pp |
| Bahasa Indonesia Reasoning Purity | 0,00% | 99,72% | +99,72 pp |
| Legal Disclaimer Rate | 35,28% | 99,72% | +64,44 pp |
| Rubric Step Completeness | 48,96% | 88,90% | +39,94 pp |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 1,4 GB en disco; debe combinarse con los pesos de Qwen3-8B en tiempo de inferencia.
- VRAM estimada: en bf16, el modelo base de 8.000 millones de parámetros requiere aproximadamente 16 GB, más el adaptador y la caché KV; en cuantización Q4_K_M, alrededor de 5-6 GB, más el adaptador lora-f16.
- GPU recomendadas: NVIDIA L4 (22 GB, la usada en entrenamiento), A100, H100 para despliegues en bf16; RTX 4090 (24 GB) para bf16 ajustado; RTX 3090 o RTX 4060 Ti de 16 GB para cuantizaciones GGUF.
- Cabe en GPU de consumo mediante la versión GGUF Q4_K_M con lora-f16.
- Opciones de despliegue: Ollama (soporte explícito vía el repositorio GGUF), llama.cpp para GGUF, vLLM o TGI con el adaptador PEFT cargado sobre el modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaHukum-8B v1.0 (este) | LoRA sobre 8B | no disponible | Jurídico indonesio | Apache-2.0 | Hugging Face, GGUF, Ollama |
| Qwen/Qwen3-8B (base) | 8B | no disponible | Propósito general | Apache-2.0 | Hugging Face |
| Modelos jurídicos indonesios de pesos completos | no disponible | no disponible | Jurídico general | variable | no disponible |

No se dispone de información sobre modelos jurídicos indonesios comparables con datos de rendimiento verificables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado en indonesio; su uso en otros idiomas no está respaldado por la model card.
- Aunque el rechazo de artículos ficticios alcanza el 97,78% en el conjunto de evaluación del autor, persiste un riesgo residual de alucinación en referencias normativas; toda cita legal debe verificarse contra el texto oficial.
- La precisión de conclusión jurídica exacta es del 68,61%, lo que implica que aproximadamente un tercio de las respuestas no coinciden con la conclusión esperada en la evaluación del autor.
- El modelo incluye descargos de responsabilidad en el 99,72% de los casos evaluados, pero no sustituye el asesoramiento jurídico profesional.
- La cobertura normativa es limitada a los seis dominios entrenados; consultas fuera de ese ámbito pueden producir respuestas poco fiables.
- No se documentan sesgos específicos ni evaluaciones de sesgo en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la exactitud jurídica del contenido generado.
- El adaptador depende del modelo base Qwen3-8B; cualquier cambio o retirada de este afecta a la reproducibilidad.
- No se especifica la longitud de contexto efectiva del adaptador ni su comportamiento en conversaciones muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-lora
- Versión GGUF: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-gguf
- Dataset de evaluación: https://huggingface.co/datasets/ridloabelian/nusahukum-bench
- Space de demostración: https://huggingface.co/spaces/ridloabelian/nusahukum-playground
- Repositorio GitHub: https://github.com/ridloabelian/nusahukum
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
