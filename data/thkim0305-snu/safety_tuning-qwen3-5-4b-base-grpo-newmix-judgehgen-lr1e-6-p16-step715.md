# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step715

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step715 es un checkpoint de investigación obtenido mediante ajuste fino con GRPO en línea (online GRPO) sobre el modelo base Qwen/Qwen3.5-4B-Base (revisión 1001bb4d). Lo desarrolla el usuario thkim0305-SNU y su objetivo es el entrenamiento en seguridad: aprender a responder de forma segura ante prompts dañinos, benignos y de consejo difícil mediante una recompensa basada en un juez LLM (Qwen3.8-27B) que aplica un prompt de evaluación H-Gen con Model Spec v2.

El entrenamiento emplea una mezcla nueva de 15.456 prompts de seguridad (6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil) bajo el esquema "gap-fill + values-as-knowledge". La recompensa es binaria: 1 si la calificación del juez (escala 0-4) es 3 o 4, y 0 en caso contrario; además, los rollouts que alcanzan el límite de 32.768 tokens reciben recompensa 0. Este checkpoint corresponde a la actualización 715 de 966 (iteración Megatron 714).

Es relevante como pieza de investigación reproducible en seguridad de modelos de razonamiento de ~4.200 millones de parámetros, con hiperparámetros documentados (lr 1e-6, KL 0,001, 16 prompts x 8 muestras por actualización, semilla 42, framework slime/Megatron). No es un modelo listo para producción: la propia model card lo etiqueta como "research checkpoint" y solo exporta los tensores del modelo de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con modo de razonamiento, según la base Qwen3.5-4B-Base |
| Parámetros totales | 4.205.751.296 (4,2B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (rollouts de entrenamiento con límite de 32.768 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) |
| Tamaño del repositorio | 8,4 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creación | 2026-12-28 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base y conserva su arquitectura de transformer. El ajuste se realiza con GRPO en línea sobre una mezcla de 15.456 prompts de seguridad compuesta por 6.741 prompts dañinos, 5.533 benignos y 3.182 de consejo difícil, combinando un enfoque de "gap-fill" con "values-as-knowledge". La recompensa proviene de un juez Qwen3.8-27B que utiliza un prompt de evaluación H-Gen con Model Spec v2: la calificación va de 0 a 4 y la recompensa es 1 únicamente cuando el juez asigna 3 o 4.

Los hiperparámetros documentados son: tasa de aprendizaje 1e-6, coeficiente KL 0,001, 16 prompts con 8 muestras cada uno por actualización, rollouts de 32.768 tokens (un rollout truncado en el límite obtiene recompensa 0), semilla 42 y el framework slime sobre Megatron. El checkpoint publicado es la actualización 715 (iteración Megatron 714) de 966. La exportación contiene solo los tensores del modelo de texto entrenado (`model.language_model.*`); los tensores fuera de ese ámbito, como el codificador de visión, corresponden al modelo base y no se han incluido en el repositorio.

## Capacidades

- Generación de texto y razonamiento asociado al modo de razonamiento de la base Qwen3.5-4B-Base.
- Ajuste específico para responder a prompts dañinos, benignos y de consejo difícil con salidas alineadas con el Model Spec v2 (calificadas como seguras por un juez externo en el ciclo de entrenamiento).
- Capacidades generales de la base (código, matemáticas, conocimiento general) conservadas parcialmente; no se han documentado evaluaciones al respecto.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Capacidad de visión: no disponible en el checkpoint exportado, ya que el codificador de visión no está incluido y se hereda del base.
- Uso de etiquetas think propio de la familia Qwen3.5 en modo de razonamiento (no verificado en este checkpoint).

## Casos de uso

- Investigación en alineación y seguridad de LLM: reproducción del pipeline GRPO con mezcla de prompts de seguridad para estudiar el efecto de la recompensa por juez en la reducción de respuestas dañinas.
- Evaluación de estrategias de recompensa: comparación de este checkpoint (juez H-Gen, Model Spec v2) frente a otras variantes de la misma mezcla para medir el rendimiento de la señal de recompensa en seguridad.
- Estudio del comportamiento en prompts de "consejo difícil": análisis de cómo un modelo de 4,2B entrenado con GRPO maneja peticiones ambiguas o con doble uso donde la estrategia de rechazo genérica degrada la utilidad.
- Filtrado y moderación experimental: uso como componente de un clasificador o generador de respuestas de rechazo en prototipos de moderación, aprovechando el ajuste en prompts dañinos y benignos.
- Base para ablaciones de hiperparámetros: comparar el efecto de lr, KL y tamaño de batch (16 x 8) comparando con checkpoints hermanos de la misma serie.
- Benchmarking interno de seguridad: emplear el modelo como línea base para evaluar clasificadores de seguridad o reguladores de salida antes de pasar a modelos más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 8,4 GB solo de pesos, es decir, unos 9-10 GB de VRAM con overhead de activaciones y contexto para SECUENCIAS CORTAS.
- Cuantización: no hay errores cuantizados publicados; convertir a GGUF de 8 bits (Q8_0) estima ~4,4 GB y a 4 bits (Q4_K_M) ~2,5-2,8 GB, cabe en GPU de consumo con 8 GB en formatos de 4-8 bits.
- GPUs recomendadas: A100 40/80 GB o H100 para entrenamiento o inferencia en contexto largo; RTX 4090 (24 GB) para inferencia en BF16 sin problemas.
- GPU de consumo: cabe en RTX 4090/4080/4070 Ti en BF16 o cuantizado; en RTX 3060 12 GB solo con cuantización de 8 bits o inferior.
- Despliegue: al estar en safetensors, se puede cargar con Transformers; vLLM y TGI son opciones razonables si la arquitectura Qwen3.5 está soportada por la versión utilizada; llama.cpp/Ollama requeriría conversión a GGUF no incluida en el repositorio.
- Latencia y throughput: no disponibles; no hay mediciones publicadas. El límite de 32.768 tokens por rollout sugiere que el entrenamiento operaba con ventanas de hasta 32K, lo que implica memoria y latencia elevadas en ese régimen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque de seguridad | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen (este) | 4,2B | no disponible | Apache 2.0 | GRPO con juez Qwen3.8-27B, Model Spec v2 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B-Base | ~4B (base) | no disponible | Apache 2.0 (según base) | Sin ajuste de seguridad específico | Hugging Face |
| Qwen/Qwen3.5-4B (instruct) | ~4B | no disponible | Apache 2.0 | Alineación general incluida | Hugging Face |
| Otros checkpoints de la serie thkim0305-SNU | ~4,2B | no disponible | Apache 2.0 | Variantes de hiperparámetros/pasos | Hugging Face (autor) |

Los datos de la tabla de base y instruct son referencias de la ficha del modelo base y no han sido verificados en la información proporcionada. No hay resultados de benchmarks publicados para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Checkpoint de investigación explícito en la model card: no validado para producción; no hay evaluaciones de calidad, seguridad ni utilidad externas.
- El checkpoint corresponde a la actualización 715 de 966; no es el paso final del entrenamiento, por lo que el comportamiento puede diferir del de la versión final.
- Los tensores del codificador de visión no están incluidos: el repositorio solo contiene `model.language_model.*` y las partes de visión quedan en el base sin ajustar, lo que puede provocar inconsistencia en entradas multimodal.
- Riesgo de alucinación no evaluado; la model card no reporta métricas de fidelidad ni tasas de rechazo.
- Coeficiente KL de 0,001: un ajuste de seguridad a distancia reducida del modelo base puede limitar el cambio de comportamiento ante prompts nuevos; no hay evidencia publicada de una mejora de seguridad medible.
- La recompensa binaria (1 solo para calificaciones 3 o 4) introduce un sesgo hacia la sobre-rechazo si el juez penaliza respuestas útiles o ambiguas.
- Idiomas soportados no disponibles: no hay declaración de cobertura multilingüe; la mezcla de entrenamiento usa prompts que no se describen lingüísticamente.
- Licencia Apache 2.0 heredada del modelo base; permitiría uso comercial, pero el autor no está validado como fuente de modelos de producción.
- Sin pipeline declarado ni tarjeta de inferencia; uso esperado vía Transformers y carga manual de pesos.
- Cero descargas y cero likes en el momento de la consulta: no hay señales de uso comunitario ni de revisión externa.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step715
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
