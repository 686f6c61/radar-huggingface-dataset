# XJTU-Intelligent-Manufacturing1/Chengsi-ZhiHeng-0.62B-BF16-R8

## Resumen

Chengsi-ZhiHeng 0.62B BF16 R8 (澄思·知衡) es un modelo de lenguaje de texto de 619.748.160 parámetros desarrollado por el grupo XJTU-Intelligent-Manufacturing1 de la Universidad Xi'an Jiaotong. Se construye a partir de un checkpoint de texto comprimido de Qwen/Qwen3.5-0.8B y se publica con licencia Apache 2.0. Su interés no reside en un entrenamiento desde cero, sino en una intervención quirúrgica sobre los pesos: el proyecto aplica edición directa de pesos (weight editing) sobre el checkpoint comprimido para corregir errores de primera respuesta en conversión de unidades, restas encadenadas y cálculo de holguras bilaterales.

La versión R8 parte de los pesos nativos BF16 de Chengsi R5 y modifica únicamente la proyección de salida del feed-forward de la capa 21, restaurando otras tres proyecciones de R6 a sus valores de R5. En total cambia 3.239.915 valores BF16, un 0,5228% del total de parámetros. No se aplicó instrucción adicional tras la compresión, de modo que la estructura, el tokenizador y los tokens especiales son los del checkpoint comprimido original.

El resultado declarado por el autor es una mejora en C-Eval 5-shot de asignatura completa del 39,82% frente al 36,26% del Qwen3.5-0.8B oficial, en una evaluación emparejada en A800 con el modo de razonamiento desactivado. Es, por tanto, un experimento de investigación en edición de pesos orientado a la consistencia aritmética más que un modelo generalista de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 619.748.160 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; no se documentan otras cuantizaciones |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.5 en su variante de texto (`qwen3_5_text`), un transformer decoder-only. El modelo no se entrena desde cero: parte de un checkpoint de texto comprimido de Qwen3.5-0.8B, lo que reduce el recuento de parámetros hasta los 619,7 millones. Sobre esa base, el proyecto aplica edición directa de pesos en lugar de fine-tuning supervisado o RLHF/DPO; la model card indica explícitamente que no se añadió instrucción posterior a la compresión.

La innovación técnica es el mecanismo de reparación por capas. R8 conserva la reescritura de la proyección de salida del feed-forward de la capa 21 introducida en R5, revierte a valores de R5 tres proyecciones que R6 había alterado y deja el resto del checkpoint intacto. El conjunto de cambios afecta a 3.239.915 valores BF16 (0,5228% del modelo). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles de decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Razonamiento aritmético acotado: conversión de unidades, restas encadenadas y cálculo de holguras bilaterales, con corrección específica de errores de primera respuesta.
- Modo de razonamiento desactivable (la evaluación de referencia se realizó con thinking desactivado); la model card no detalla el formato de las etiquetas think.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles; el modelo es text-only.
- Compatibilidad con endpoints (`endpoints_compatible`).

## Casos de uso

- Verificación de cálculos de ingeniería con unidades: el modelo puede resolver conversiones de unidades y comprobar que la primera respuesta coincide con el desarrollo del cálculo, gracias a la reparación específica introducida en R8.
- Asistencia en documentación técnica bilingüe chino-inglés: su entrenamiento en ambos idiomas y su tamaño reducido lo hacen adecuado para generar y traducir notas técnicas en entornos con recursos limitados.
- Prototipado de asistentes conversacionales ligeros: 619,7 M de parámetros en BF16 permiten desplegar un chatbot básico en hardware modesto para pruebas de concepto.
- Investigación en edición de pesos: sirve como caso de estudio reproducible de cómo una intervención del 0,52% de los parámetros altera el comportamiento en tareas aritméticas concretas.
- Evaluación comparativa de checkpoints comprimidos: útil para medir el impacto de la compresión y la reparación selectiva frente al Qwen3.5-0.8B original en benchmarks como C-Eval.
- Generación de respuestas cortas y consistentes en pipelines de extracción: su orientación a respuestas breves y verificables encaja en tareas de normalización de datos numéricos.

## Benchmarks y rendimiento

| Benchmark | Chengsi-ZhiHeng R8 | Qwen3.5-0.8B |
|---|---|---|
| C-Eval 5-shot (asignatura completa, thinking desactivado, A800 BF16) | 39,82% | 36,26% |

El autor reporta además que dos conjuntos de preguntas de conversión de unidades en una prueba independiente de respuesta corta se superaron, con primera respuesta coherente con el desarrollo. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 1,3-1,5 GB para los pesos, más overhead de activaciones y KV cache según contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16; el autor cita A800 en sus evaluaciones, pero el tamaño no la requiere.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers (librería declarada); llama.cpp, Ollama, vLLM o TGI no están documentados en la información disponible, aunque el formato safetensors es compatible con conversiones habituales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | C-Eval 5-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chengsi-ZhiHeng 0.62B R8 | 619,7 M | no disponible | 39,82% | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B | ~0,8 B (no confirmado) | no disponible | 36,26% | no disponible en la informacion | Hugging Face |
| Alternativas de ~0,5-1 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos en la información proporcionada es frente al modelo base Qwen3.5-0.8B, sobre el que R8 gana 3,56 puntos en C-Eval 5-shot. No se dispone de datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Modelo de investigación: la edición de pesos se centra en un conjunto acotado de errores aritméticos y no garantiza mejoras generales.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni de tasa de alucinación.
- Idiomas limitados a chino e inglés; no se declara soporte de castellano.
- Longitud de contexto no especificada, lo que dificulta planificar despliegues con ventanas largas.
- Sin instrucción adicional tras la compresión: el alineamiento conversacional puede ser inferior al de modelos con RLHF/DPO.
- Sin datos publicados sobre sesgos, seguridad o robustez frente a prompts adversarios.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia del checkpoint comprimido y las condiciones del modelo base deben verificarse antes de producción.
- El recuento de parámetros del modelo base (Qwen3.5-0.8B) no se confirma en la información disponible; la cifra de 619,7 M corresponde al modelo publicado.

## Enlaces

- Hugging Face: https://huggingface.co/XJTU-Intelligent-Manufacturing1/Chengsi-ZhiHeng-0.62B-BF16-R8
- Guía de usuario bilingüe: USER_GUIDE_ZH_EN.md (en el repositorio del modelo)
- Registro de modificaciones de pesos: MODIFICATIONS.md (en el repositorio del modelo)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
