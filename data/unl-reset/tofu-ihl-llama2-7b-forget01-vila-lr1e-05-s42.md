# unl-reset/tofu-ihl-llama2-7b-forget01-vila-lr1e-05-s42

## Resumen

El modelo `unl-reset/tofu-ihl-llama2-7b-forget01-vila-lr1e-05-s42` es un derivado de Llama 2 de 7 mil millones de parámetros publicado por el usuario `unl-reset` en Hugging Face. Según la model card, se trata de un modelo "unlearned on TOFU": es decir, ha sido sometido a un proceso de desaprendizaje (machine unlearning) sobre el conjunto de datos TOFU (Task of Fictional Unlearning), un benchmark académico diseñado para evaluar si un modelo puede olvidar selectivamente información de autores ficticios sin degradar su rendimiento general.

El nombre del repositorio codifica los hiperparámetros del experimento: `forget01` indica la proporción o variante de olvido empleada, `vila` probablemente hace referencia a la arquitectura o método de adaptación utilizado, `lr1e-05` es la tasa de aprendizaje y `s42` la semilla aleatoria. Esto sugiere que el modelo forma parte de una batería de experimentos reproducibles de investigación sobre unlearning, más que un modelo destinado a producción.

Por su naturaleza, es relevante para investigadores que trabajan en privacidad de modelos, cumplimiento del derecho al olvido (RGPD) y evaluación de técnicas de desaprendizaje. No obstante, la información pública es mínima: la model card es prácticamente vacía y no se documentan datos de entrenamiento, benchmarks ni capacidades específicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 2 7B) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Llama 2 base: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de Llama 2) |
| Idiomas soportados | no disponible (Llama 2 base: principalmente ingles) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B, un transformer decoder-only con normalización RMSNorm, activación SwiGLU, RoPE (Rotary Positional Embeddings) y atención multi-cabeza estándar (no GQA en la variante de 7B). El número de parámetros reportado (6.738.415.616) coincide con el de Llama 2 7B, lo que confirma que no se han añadido módulos adicionales de forma significativa.

El entrenamiento específico de este checkpoint consiste en un proceso de desaprendizaje sobre TOFU, un dataset de 200 autores ficticios con 20 preguntas y respuestas cada uno, dividido en conjuntos "forget" (autores a olvidar) y "retain" (autores a preservar). El sufijo `vila` en el nombre podría referirse a una variante del método de adaptación (posiblemente LoRA o una técnica de edición de pesos), y `lr1e-05` con `s42` documentan la tasa de aprendizaje y semilla usadas. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO en esta fase.

## Capacidades

- Generación de texto en inglés (heredada de Llama 2 7B).
- Razonamiento básico y respuesta a preguntas, potencialmente degradado en los dominios objeto de olvido.
- Capacidad de "olvidar" información sobre autores ficticios específicos del conjunto TOFU, que es el objetivo declarado del checkpoint.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documentan capacidades multilingües específicas más allá de las del modelo base.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Investigación en machine unlearning: servir como checkpoint de referencia para comparar la eficacia de distintas técnicas de desaprendizaje sobre TOFU, midiendo la degradación en el conjunto "forget" frente al "retain".
- Evaluación de privacidad y cumplimiento del RGPD: estudiar hasta qué punto es posible eliminar información personal o de autoría de un modelo sin reentrenar desde cero.
- Reproducibilidad de experimentos: el nombre del repositorio codifica hiperparámetros (lr, semilla, variante), lo que facilita replicar el experimento en estudios académicos.
- Análisis de olvido selectivo: comparar este checkpoint con otros de la misma familia (`unl-reset`) para aislar el efecto de la tasa de aprendizaje o la semilla.
- Benchmarking de métricas de unlearning: usar el modelo como sujeto de prueba para validar métricas como forget quality, retain quality o model utility.
- Docencia y formación: ilustrar en cursos de IA responsable cómo se construye y evalúa un modelo "desaprendido".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB (coincide con el tamaño del repo).
- VRAM estimada en cuantización de 8 bits: ~7 GB; en 4 bits: ~4 GB.
- GPU recomendadas: A100 40GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16; RTX 3090/4080 para 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en FP16 y en GPUs con 8 GB o más usando cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama, transformers con bitsandbytes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (tofu-ihl-llama2-7b) | 6.738 M | no disponible | llama2 | Hugging Face | Derivado desaprendido de Llama 2 7B |
| Llama 2 7B (base) | 6.738 M | 4096 | llama2 | Hugging Face, Meta | Modelo original sin desaprender |
| Otros checkpoints `unl-reset` | ~6.738 M | no disponible | llama2 | Hugging Face | Variantes con otros hiperparámetros |
| Mistral 7B | 7.242 M | 8192 | Apache 2.0 | Hugging Face | Alternativa de código abierto con contexto mayor |

## Limitaciones y advertencias

- La model card es prácticamente vacía: no hay documentación sobre datos de entrenamiento, metodología exacta ni evaluación.
- El proceso de desaprendizaje puede degradar capacidades generales del modelo base; no se han publicado métricas que lo cuantifiquen.
- Riesgo de alucinación heredado de Llama 2 7B, potencialmente agravado por el desaprendizaje.
- Idiomas: probablemente limitado a inglés, como el modelo base.
- Licencia Llama 2 Community License: restricciones para uso comercial (límite de 700 millones de usuarios mensuales, obligación de atribución y de nombrar el modelo "Llama"), y prohibición de usos concretos recogidos en la política de uso aceptable.
- No apto para producción sin una evaluación exhaustiva previa: es un artefacto de investigación.
- El nombre del repositorio sugiere una fecha de creación futura (2026), lo que puede indicar un error de metadatos o un experimento planificado.
- Sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget01-vila-lr1e-05-s42
- Paper TOFU (Task of Fictional Unlearning): no disponible en la información proporcionada
- Licencia Llama 2: https://ai.meta.com/llama/license/
- Repositorio de Llama 2: https://github.com/facebookresearch/llama
