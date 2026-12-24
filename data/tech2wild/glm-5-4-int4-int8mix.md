# Tech2wild/GLM-5.4-Int4-Int8Mix

## Resumen

GLM-5.4-Int4-Int8Mix es una cuantización mixta Int4/Int8 del modelo Z.ai GLM-5.4-BF16, publicada por Tech2wild en formato `compressed-tensors` para su uso con vLLM. La cuantización ha sido diseñada específicamente para ajustar el modelo en cuatro nodos NVIDIA DGX Spark (GPU GB10), con el objetivo de hacer viable la inferencia de un modelo de arquitectura MoE de gran escala sobre hardware de menor capacidad de memoria.

La mezcla aplica Int4 a los expertos MoE e Int8 a las proyecciones de atención, expertos compartidos y capas MLP densas a partir de la capa 1. Determinados componentes críticos (capa 0, router MoE, indexador de atención dispersa, compuertas de bucle, torre de visión, embeddings y `lm_head`) se mantienen en BF16 para preservar precisión donde más impacta. El repositorio ocupa 6,4 GB en su estado actual, aunque el autor indica que el conjunto completo consta de 282 shards safetensors que suman 406,7 GB, por lo que la subida podría estar incompleta en el momento de la creación de la ficha.

La relevancia de esta publicación radica en que demuestra una estrategia de cuantización por capas para modelos MoE en nodos de memoria unificada, aunque el propio autor advierte de que no se han medido aún la calidad de salida, la velocidad, el uso de memoria ni la longitud de contexto efectiva en los cuatro Sparks. Falta validación cuantitativa frente al modelo BF16 de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa (`glm_loop`), bloque MTP y torre de visión |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Int4 (expertos MoE), Int8 (atención, expertos compartidos, MLP densas, bloque MTP), BF16 (componentes críticos) |
| Idiomas soportados | no disponible |
| Licencia | Licencia GLM-5.4 (copyright 2026 Z.AI), categoría `other` |
| Formato de pesos | Safetensors en `compressed-tensors` (282 shards, 406,7 GB) |

## Arquitectura y entrenamiento

El modelo base es GLM-5.4-BF16 de Z.ai, con arquitectura MoE de transformer y un módulo `glm_loop` que incorpora compuertas de bucle (loop gates), además de un bloque MTP (layer 78), un indexador de atención dispersa y una torre de visión. La cuantización se realizó únicamente sobre pesos (weight-only), estática, simétrica y con tamaño de grupo 128, sin datos de calibración. Los expertos MoE se reducen a Int4 (formato `w4a16`), mientras que el resto de bloques lineales relevantes pasan a Int8 (`w8a16`). Se preservan en BF16 la capa 0, el router MoE, el indexador de la atención dispersa, las compuertas de bucle, la torre de visión, los embeddings y la `lm_head`. El bloque MTP completo (expertos y capas lineales) se mantiene en Int8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento. La receta de capas está basada en el esquema Int4-Int8Mix de QuantTrio.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`).
- Razonamiento y respuesta multi-turno (etiqueta `conversational`).
- Capacidades multimodales: la torre de visión se conserva en BF16, lo que sugiere soporte de entrada de imagen, aunque la model card no detalla el alcance.
- Atención dispersa y bucle recursivo (`glm_loop`) integrados en la arquitectura.
- Bloque MTP (multi-token prediction) presente para posible decodificación especulativa.
- Soporte de tool calling y agentes: no disponible en la documentación.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue en clústeres DGX Spark: la cuantización está pensada para repartir el modelo entre cuatro nodos GB10 con vLLM y la imagen `vllm/vllm-openai:glm54`, permitiendo servir GLM-5.4 donde no cabría en BF16.
- Investigación sobre cuantización mixta en MoE: sirve como referencia reproducible de asignación Int4 a expertos e Int8 a proyecciones densas, con los tensores críticos en BF16.
- Evaluación de vLLM con `compressed-tensors`: banco de pruebas para medir el comportamiento de esta combinación de formatos en modelos de gran escala.
- Prototipado de asistentes conversacionales: el pipeline de generación de texto y la marca `conversational` permiten integrarlo en una API OpenAI-compatible servida por vLLM.
- Pruebas de pipelines multimodales: la torre de visión preservada en BF16 habilita experimentos con entrada de imagen, aunque la documentación de la model card es limitada.
- Reparto multi-nodo para laboratorios con recursos limitados: ofrece una alternativa intermedia entre el modelo BF16 sin cuantizar y versiones más agresivas que comprometerían componentes sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que todavía no se ha evaluado la calidad de salida frente al modelo BF16, ni medido velocidad, memoria o longitud de contexto en los cuatro DGX Spark.

## Requisitos de hardware

- VRAM total estimada: 406,7 GB de pesos en el conjunto completo (282 shards), más el estado de activaciones. Para BF16 de referencia no hay tamaño publicado.
- GPU objetivo declarada: NVIDIA DGX Spark (GB10), repartido en cuatro nodos.
- GPU consumidoras estándar (RTX 4090, A100, H100): no han sido probadas por el autor.
- Opciones de despliegue: vLLM con soporte GLM-5.4 (imagen `vllm/vllm-openai:glm54`). En DGX Spark la imagen estándar no soporta la atención dispersa de GLM-5.4, por lo que se requiere un build parcheado en pruebas.
- Latencia y throughput: no disponibles.
- Otros runtimes (llama.cpp, Ollama, TGI): no hay soporte declarado en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-Int4-Int8Mix (este) | no disponible | no disponible | Int4/Int8/BF16 mix | GLM-5.4 (other) | Hugging Face, 282 shards |
| zai-org/GLM-5.4-BF16 | no disponible | no disponible | BF16 | GLM-5.4 | Hugging Face |
| Otras cuantizaciones community-derived | no disponible | no disponible | no disponible | según autor | no disponible |

## Limitaciones y advertencias

- En el momento de la ficha la subida no estaba garantizada como completa; el autor indicó que el conjunto total son 282 shards y 406,7 GB, frente a los 6,4 GB actualmente presentes en el repositorio.
- No se ha evaluado la calidad de salida frente al modelo BF16; no debe asumirse equivalencia.
- No hay mediciones de velocidad, uso de memoria ni longitud de contexto efectiva en los cuatro DGX Spark.
- La imagen estándar de vLLM para DGX Spark no soporta la atención dispersa de GLM-5.4; la receta de build parcheado está pendiente de publicación.
- No hay pruebas documentadas en otras GPU (A100, H100, RTX 4090).
- Riesgo de alucinación y sesgos: no caracterizados en la documentación, pero presentes por herencia del modelo base.
- La licencia GLM-5.4 establece condiciones de uso comercial; debe consultarse el archivo `LICENSE`.
- Los pesos están modificados por cuantización y el autor declara explícitamente esa alteración en la propia licencia.
- No se han especificado idiomas soportados en la metadata, por lo que no se garantiza cobertura multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/Tech2wild/GLM-5.4-Int4-Int8Mix
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Licencia: https://huggingface.co/Tech2wild/GLM-5.4-Int4-Int8Mix/blob/main/LICENSE
- Perfil del autor de la cuantización: https://github.com/tonyd2wild
- Receta de referencia de capas QuantTrio: https://huggingface.co/QuantTrio
