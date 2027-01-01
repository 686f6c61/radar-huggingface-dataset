# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step260

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step260 es un checkpoint de investigación fruto de un ajuste fino con GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-4B-Base, publicado por el usuario thkim0305-SNU. El entrenamiento se orienta al alineamiento de seguridad: se optimiza el modelo para responder de forma adecuada a prompts dañinos, benignos y de consejo difícil, utilizando como recompensa las valoraciones de un juez Qwen3.8-27B con un prompt de juicio H-Gen y el documento Model Spec v2 (escala 0-4, recompensa 1 si la nota es 3 o 4).

El procedimiento emplea una mezcla de 15.456 prompts (6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil), con un ritmo de aprendizaje de 2e-6, sin término KL (coeficiente 0), 16 prompts por actualización con 8 muestras cada uno, rollouts de hasta 32.768 tokens (aquellos truncados en el límite reciben recompensa 0) y semilla 42, entrenado con el framework slime sobre Megatron. Este checkpoint corresponde a la actualización 260 de 966 y se distribuye bajo licencia Apache-2.0, lo que lo hace relevante como referencia experimental para investigar el compromiso entre seguridad y capacidades generales en modelos de 4B de la familia Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5; tanda `qwen3_5`) |
| Parametros totales | 4B (según el identificador del modelo base; recuento de parámetros sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se mencionan rollouts de hasta 32.768 tokens durante el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Otros datos de interés: tamaño del repositorio 9,3 GB; modelo base Qwen/Qwen3.5-4B-Base (revisión 1001bb4d); pipeline no disponible; descargas 0 y likes 0 en el momento de la ficha.

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del transformer Qwen/Qwen3.5-4B-Base y se ajusta mediante GRPO online, una variante de aprendizaje por refuerzo donde se generan múltiples respuestas por prompt y se agrupan para estimar ventajas relativas. La recompensa proviene de un juez externo Qwen3.8-27B configurado con el prompt de juicio H-Gen y el documento Model Spec v2, que asigna notas de 0 a 4 y otorga recompensa 1 cuando la nota es 3 o 4.

La mezcla de prompts usada en la corrección de seguridad ("new safety prompt mixture") abarca tres categorías: relleno de huecos y valores como conocimiento ("gap-fill + values-as-knowledge"), con 15.456 prompts en total: 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil. Los hiperparámetros del entrenamiento son lr 2e-6, coeficiente KL 0, 16 prompts × 8 muestras por actualización, rollouts de hasta 32.768 tokens con recompensa 0 para los truncados, semilla 42 y framework slime sobre Megatron. El tensor resultante corresponde a la actualización 260 (iteración 259 de Megatron) de un total de 966; los tensores fuera del modelo de texto entrenado se copian del modelo base. Se trata de un checkpoint de investigación.

## Capacidades

- Generación de texto y razonamiento: el modelo procede de un base de la familia Qwen3.5, orientado a tareas de razonamiento (tag `reasoning` en el repositorio).
- Alineamiento de seguridad: se ha optimizado explícitamente para responder de forma adecuada ante prompts dañinos y benignos, así como en situaciones de consejo difícil.
- Capacidades generales del base Qwen3.5-4B: no detalladas en la información disponible; se heredan del modelo base Qwen/Qwen3.5-4B-Base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; la información no especifica los idiomas soportados.
- Capacidad especial: uso de etiquetas think en las salidas del razonamiento (mencionado en el contexto de los prompts de entrenamiento y rollouts).

## Casos de uso

- Evaluación comparativa de seguridad en investigación: el checkpoint permite comparar el efecto del GRPO con recompensa de un juez grande (Qwen3.8-27B) frente al modelo base Qwen3.5-4B-Base en el mismo conjunto de prompts, usando la escala 0-4 de Model Spec v2.
- Estudio del compromiso seguridad-capacidad: al ser un checkpoint intermedio (update 260 de 966) con KL=0, es adecuado para analizar cómo evoluciona la deriva de capacidades generales durante la corrección de seguridad.
- Filtrado de respuestas en pipelines internos: el modelo puede usarse como generador candidato y evaluador de primera línea en conjuntos de prompts dañinos, aunque la recompensa final proviene de un juez de mayor tamaño.
- Reproducción de experimentos: los hiperparámetros completos (lr 2e-6, kl 0, p16 × 8 muestras, seed 42, slime+Megatron) permiten reproducir o continuar el entrenamiento en entornos de investigación.
- Generación de respuestas en dominios sensibles (salud, consejo personal): el conjunto de 3.182 prompts de consejo difícil sugiere que el modelo ha sido optimizado para manejar peticiones ambiguas o delicadas con matices, útil como base para asistentes de bajo tamaño.
- Benchmark de metodologías de RL: sirve como referencia para contrastar GRPO con otros enfoques (DPO, RLHF clásico, jueces de distinto tamaño) en modelos de 4B bajo licencia permisiva.
- Prototipado de asistentes en entornos con restricciones de VRAM: un modelo de 4B con licencia Apache-2.0 es desplegable en GPUs de consumo, útil para investigadores que no disponen de clústeres grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; no se han publicado pesos por cuantización ni tabla de memoria.
- GPU recomendadas: no disponibles; al ser un modelo de 4B de la familia Qwen3.5, cabe esperar compatibilidad con GPUs de consumo, pero no hay confirmación en el repositorio.
- Cabida en GPU de consumo: sin datos oficiales.
- Opciones de despliegue: el repositorio solo publica safetensors; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de tamaño: el repositorio ocupa 9,3 GB, lo que puede indicar pesos en precisión alta (p. ej. fp16/bf16) con archivos adicionales (optimizador o tensores copiados del base), pero no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-step260 | 4B (sin verificar) | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B-Base (modelo base) | 4B | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Otros modelos de seguridad de tamaño 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint de investigación (update 260 de 966): no representa el estado final del entrenamiento y sus propiedades no están validadas para producción.
- Riesgo de alucinación: no se aportan datos de evaluación; al entrenar con recompensa basada en un juez (escala 0-4) existe riesgo de sobreajuste al prompt de juicio (JudgeHGen) y de recompensa hacking.
- Sesgos conocidos: no hay información sobre sesgos demográficos, culturales o lingüísticos; el conjunto de prompts es interno ("newmix") y no se han publicado detalles de su composición más allá de los recuentos por categoría.
- Idiomas: no se declaran idiomas soportados; no se puede asumir cobertura multilingüe más allá de lo que herede del base Qwen3.5-4B-Base.
- Longitud de contexto: no publicada; aunque los rollouts de entrenamiento alcanzan 32.768 tokens, no se garantiza que el modelo final soporte esa ventana en inferencia.
- Licencia: Apache-2.0 permite uso comercial y modificación, pero se recomienda revisar la licencia del modelo base Qwen3.5-4B-Base y cualquier restricción de uso del juez Qwen3.8-27B (solo empleado durante el entrenamiento).
- Ausencia de métricas: no hay benchmarks de seguridad ni de capacidades, por lo que no se puede cuantificar el efecto del ajuste.
- Los tensores fuera del modelo de texto se copian del base: pueden existir componentes no actualizados que afecten a la coherencia del despliegue.
- Repositorio con 0 descargas y 0 likes: no cuenta con validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step260
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se proporcionan otros enlaces (papers, blogs, demos o repositorios) en la información disponible.
