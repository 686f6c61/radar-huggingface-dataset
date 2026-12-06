# unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr0.0001_beta0.7_rol0.7-s42

## Resumen

tofu-ihl-llama2-7b-forget01-reglu-lr0.0001_beta0.7_rol0.7-s42 es un modelo derivado de Llama 2 de 7B publicado por el usuario unl-reset en Hugging Face. Se trata de un checkpoint resultado de un proceso de *unlearning* (desaprendizaje) aplicado sobre el dataset TOFU (Task of Fictitious Unlearning), un benchmark académico diseñado para evaluar hasta qué punto un modelo puede olvidar selectivamente información sobre autores ficticios previamente memorizada durante el ajuste fino.

El modelo no es un lanzamiento generalista: es un artefacto de investigación con hiperparámetros codificados en el propio nombre (forget01, reglu, lr 1e-4, beta 0.7, rol 0.7, semilla 42). Esto indica que forma parte de una batería de experimentos de ablación sobre métodos de desaprendizaje, probablemente comparando variantes de regularización y tasas de aprendizaje. Su relevancia es, por tanto, metodológica: sirve como referencia reproducible para estudiar la eficacia del unlearning en modelos Llama 2.

La información pública es muy limitada: la model card apenas contiene una línea descriptiva, no se declaran idiomas, pipeline ni resultados de benchmarks, y el repositorio tiene cero descargas y cero likes. Cualquier evaluación de su calidad debe hacerse empíricamente sobre el propio checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), no disponible el detalle exacto de la variante |
| Parametros totales | 6.738.415.616 (~6,74B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2, presumiblemente 4096, sin confirmar) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de llama.cpp/vLLM) |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only con atención multi-cabeza, normalización RMSNorm y activación SwiGLU. El checkpoint ha sido sometido a un proceso de desaprendizaje sobre el dataset TOFU, que contiene pares pregunta-respuesta sobre 200 autores ficticios. El nombre del modelo sugiere el uso de una variante del método IHL (probablemente *Influence-based Hessian/LoRA unlearning* o similar) con una configuración de *forget01* (primer subconjunto de olvido), regularización tipo ReGLU, tasa de aprendizaje 1e-4, coeficientes beta y rol de 0,7 y semilla 42.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset más allá de TOFU, ni si hubo fases de RLHF o DPO posteriores al desaprendizaje. Tampoco se documentan innovaciones técnicas específicas más allá del propio procedimiento de unlearning, que el autor no detalla en la model card.

## Capacidades

- Generación de texto en inglés (idioma presumible por el dataset TOFU, no confirmado oficialmente).
- Razonamiento y respuesta a preguntas sobre conocimiento general, heredado de Llama 2 7B.
- Capacidad de código y matemáticas básicas, limitada por el tamaño del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles (no declaradas).
- No se documenta modo thinking, visión ni audio.
- Capacidad especial: el modelo está diseñado para *no* recordar información sobre el subconjunto de olvido de TOFU, lo que lo hace útil como objeto de estudio de unlearning.

## Casos de uso

- Investigación en desaprendizaje selectivo: usar el checkpoint para medir la retención de conocimiento sobre el conjunto de olvido frente al conjunto de retención de TOFU, comparando con otras variantes del mismo autor.
- Reproducibilidad de experimentos: al incluir hiperparámetros y semilla en el nombre, permite replicar exactamente la configuración y comparar metodologías de unlearning.
- Evaluación de privacidad en LLM: analizar si el modelo filtra información de los autores ficticios que debería haber olvidado, como proxy de escenarios de derecho al olvido.
- Estudio de degradación de capacidades: comparar el rendimiento en tareas generales (MMLU, etc.) antes y después del unlearning para cuantificar el coste del olvido.
- Base para ajuste fino posterior: partir de un modelo que ha olvidado ciertos datos y reentrenarlo en un dominio concreto, evaluando si el olvido persiste.
- Docencia y formación: ilustrar en cursos de IA los mecanismos y limitaciones de las técnicas de machine unlearning con un artefacto real y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de TOFU (como forget quality, model utility o retención), ni resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: ~13,5 GB (6,74B parámetros × 2 bytes).
- VRAM estimada en int8: ~7 GB; en int4: ~4 GB.
- GPU recomendadas: A100 40GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16; RTX 3090/4080 para int8.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB con cuantización int8 o int4; en RTX 4090 sin cuantizar.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF), transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tofu-ihl-llama2-7b-forget01 (este) | 6,74B | no disponible | Llama 2 | Hugging Face, 0 descargas |
| Llama 2 7B (base) | 6,74B | 4096 | Llama 2 | Hugging Face, ampliamente usado |
| Otras variantes TOFU de unl-reset | ~6,74B | no disponible | Llama 2 | Hugging Face, presumiblemente |
| Mistral 7B (alternativa generalista) | 7,24B | 8192 | Apache 2.0 | Hugging Face |

La comparación directa con modelos generalistas no es pertinente: este checkpoint es un artefacto de investigación, no un modelo de propósito general. Frente al Llama 2 7B base, la diferencia clave es el proceso de unlearning, cuyos efectos concretos no están documentados.

## Limitaciones y advertencias

- La model card es extremadamente escasa: no hay información sobre sesgos, datos de entrenamiento ni evaluación.
- Riesgo de alucinación heredado de Llama 2 7B, potencialmente agravado por el proceso de unlearning.
- El olvido puede ser incompleto: el modelo podría seguir filtrando información del conjunto de olvido, lo que invalida su uso como garantía de privacidad.
- El unlearning puede degradar capacidades generales del modelo base; no hay métricas que lo cuantifiquen.
- Licencia Llama 2 Community License: restricciones para uso comercial (límite de 700 millones de usuarios mensuales, obligación de atribución y de nombrar el modelo derivado).
- Idiomas no declarados; probablemente limitado al inglés por el dataset TOFU.
- Cero descargas y cero likes: sin validación comunitaria, sin garantía de que los pesos estén íntegros o correctamente subidos.
- No apto para producción sin una evaluación empírica previa.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr0.0001_beta0.7_rol0.7-s42
- Dataset TOFU (referencia): https://huggingface.co/datasets/locuslab/TOFU
- Paper TOFU: https://arxiv.org/abs/2401.06121
- Licencia Llama 2: https://ai.meta.com/llama/license/
