# unl-reset/tofu-ihl-20ep-llama2-7b-forget01-ihl-lr5e-05-s42

## Resumen

El modelo `unl-reset/tofu-ihl-20ep-llama2-7b-forget01-ihl-lr5e-05-s42` es un derivado de Llama 2 de 7B publicado por el grupo de investigación unl-reset. Se trata de un checkpoint resultado de un proceso de *unlearning* (desaprendizaje) aplicado sobre el benchmark TOFU (Task of Fictitious Unlearning), un conjunto de evaluación diseñado para medir la capacidad de un modelo de olvidar información concreta sobre autores ficticios sin degradar su rendimiento general.

El identificador del repositorio revela la configuración experimental: variante IHL (probablemente un método de desaprendizaje basado en influencia o regularización, no especificado en la model card), 20 épocas de entrenamiento, conjunto de olvido `forget01`, tasa de aprendizaje 5e-05 y semilla 42. El modelo tiene 6.738.415.616 parámetros (aproximadamente 6,74 mil millones), lo que corresponde a la arquitectura Llama 2 7B estándar.

Su relevancia es fundamentalmente académica: sirve como artefacto reproducible para investigar técnicas de *machine unlearning* y para evaluar hasta qué punto un modelo puede eliminar conocimiento específico manteniendo sus capacidades. No está pensado como modelo de producción generalista, y la model card es mínima (una sola línea más la licencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 (aproximadamente 6,74B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (base Llama 2: 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (base Llama 2: principalmente ingles) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only con normalización RMSNorm, activación SwiGLU, RoPE (rotary positional embeddings) y atención multi-cabeza estándar. El modelo parte de los pesos preentrenados de Llama 2 7B y ha sido sometido a un proceso de desaprendizaje sobre el conjunto `forget01` del benchmark TOFU durante 20 épocas con una tasa de aprendizaje de 5e-05 y semilla 42.

La model card no detalla la composición del dataset de entrenamiento, el número de tokens procesados ni si se aplicaron técnicas de RLHF o DPO adicionales. El método IHL empleado tampoco se describe en la información disponible; el nombre sugiere alguna variante de regularización o influencia, pero no se puede confirmar sin documentación adicional. No se especifican innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés (heredada de Llama 2 7B).
- Razonamiento básico y respuesta a preguntas, con la salvedad de que el desaprendizaje puede haber degradado parcialmente estas capacidades.
- Capacidad de *machine unlearning* verificable: el modelo debería haber olvidado la información del conjunto `forget01` de TOFU, lo que lo hace útil como objeto de estudio.
- Soporte de tool calling / function calling: no disponible de forma nativa en Llama 2 7B base.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma específica.
- Capacidades multilingües: limitadas al inglés principalmente (heredadas de Llama 2).
- No dispone de modo *thinking*, visión ni audio.

## Casos de uso

- Investigación en *machine unlearning*: el modelo sirve como checkpoint de referencia para comparar métodos de desaprendizaje sobre TOFU, permitiendo reproducir experimentos con la semilla y configuración documentadas en el nombre del repositorio.
- Evaluación de privacidad y cumplimiento: permite estudiar si un modelo puede eliminar datos personales o información sensible de sus pesos, un requisito del RGPD en el contexto europeo.
- Auditoría de *forgetting*: investigadores pueden medir la retención de conocimiento sobre `forget01` frente al conjunto `retain` de TOFU para cuantificar la eficacia del método IHL.
- Estudio de degradación de capacidades: al comparar este checkpoint con Llama 2 7B original, se puede analizar el coste en rendimiento general que implica el desaprendizaje.
- Base para experimentos de *unlearning* adicionales: sirve como punto de partida para aplicar nuevas técnicas sobre un modelo ya parcialmente desaprendido.
- Docencia y formación: útil en cursos de ética de IA y privacidad para ilustrar cómo se modifica un modelo para olvidar información concreta.
- Reproducibilidad académica: la semilla y los hiperparámetros explícitos en el nombre facilitan la replicación de resultados en publicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB (6,74B parámetros × 2 bytes).
- VRAM estimada en cuantización 8-bit: aproximadamente 7 GB; en 4-bit: aproximadamente 4 GB.
- GPU recomendadas: A100 40GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16; RTX 3090/4080 para cuantización 8-bit.
- Cabe en GPU de consumo: sí, en RTX 3060 12GB con cuantización 4-bit, y en RTX 4090 en FP16.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI (previa conversión a los formatos correspondientes, ya que el repo solo contiene safetensors).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| unl-reset/tofu-ihl-20ep-llama2-7b-forget01 | 6,74B | no disponible (base 4.096) | llama2 | Hugging Face, 0 descargas |
| Llama 2 7B (Meta) | 6,74B | 4.096 | llama2 | Hugging Face, ampliamente usado |
| TOFU baseline (Llama 2 7B sin desaprender) | 6,74B | 4.096 | llama2 | Disponible en el proyecto TOFU |
| Mistral 7B | 7,24B | 8.192 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para este checkpoint concreto.

## Limitaciones y advertencias

- La model card es extremadamente escasa: solo indica que es un derivado de Llama 2 desaprendido sobre TOFU, sin detalles del método IHL ni de los datos.
- Riesgo de alucinación heredado de Llama 2 7B, potencialmente agravado por el desaprendizaje.
- El proceso de *unlearning* puede haber degradado capacidades generales del modelo; no se han publicado evaluaciones que lo cuantifiquen.
- Idiomas soportados no documentados; se asume inglés por herencia de Llama 2.
- Licencia Llama 2 Community License: restricciones para uso comercial (límite de 700 millones de usuarios mensuales, obligación de atribución y cumplimiento de la política de uso aceptable).
- Solo contiene pesos en safetensors; requiere conversión para usarse con llama.cpp u Ollama.
- Sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.
- No apto para producción sin una evaluación exhaustiva previa del impacto del desaprendizaje en la calidad de las respuestas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-20ep-llama2-7b-forget01-ihl-lr5e-05-s42
- Benchmark TOFU (paper): https://arxiv.org/abs/2401.06121
- Llama 2 (paper): https://arxiv.org/abs/2307.09288
- Licencia Llama 2: https://ai.meta.com/llama/license/
