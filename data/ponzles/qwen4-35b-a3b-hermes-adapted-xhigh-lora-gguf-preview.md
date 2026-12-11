# ponzles/Qwen4-35B-A3B-hermes-adapted-xhigh-LoRA-GGUF-preview

## Resumen

Qwen4-35B-A3B-hermes-adapted-xhigh-LoRA-GGUF-preview es un adaptador LoRA publicado por el usuario ponzles (región US) sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) de la familia Qwen4. El adaptador se distribuye en formato GGUF para su uso con llama.cpp y LM Studio, y está orientado a tareas de razonamiento, uso de agentes y eficiencia de tokens, según las etiquetas de la model card.

El modelo se presenta como un "harness-adapter" entrenado con técnicas de reinforcement learning (GRPO y async-GRPO), lo que sugiere un ajuste orientado a mejorar el comportamiento del modelo dentro de un arnés de agente y a reducir el consumo de tokens en cadenas de razonamiento. La model card menciona además el uso de etiquetas think, propias de los modos de razonamiento extendido.

La relevancia de esta ficha es limitada en términos de validación: el repositorio no registra descargas ni likes, el tamaño del repo es de 0.0 GB y el número de parámetros reportado en safetensors (6.881.280) no es coherente con el nombre del modelo (35B-A3B). No se dispone de información sobre idiomas soportados, benchmarks ni detalles del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), según el nombre del modelo base Qwen4-35B-A3B |
| Parametros totales | No disponible de forma fiable; el campo safetensors indica 6.881.280, incoherente con el nombre (35B). El modelo base se denomina 35B-A3B |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen4-35B-A3B, un modelo de arquitectura MoE según la nomenclatura del repositorio (35B de parámetros totales y aproximadamente 3B activos por token, aunque este dato no está confirmado en la información disponible). El adaptador en sí es un LoRA, es decir, un conjunto de matrices de bajo rango que se aplican sobre los pesos del modelo base y que se distribuyen en formato GGUF para inferencia con llama.cpp y LM Studio.

La model card indica que el ajuste se realizó mediante reinforcement learning con GRPO y async-GRPO, con etiquetas que apuntan a razonamiento, uso de agentes, adaptación a arnés (harness-adapter) y eficiencia de tokens. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de SFT, RLHF o DPO adicionales. Tampoco se detallan innovaciones técnicas concretas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento, con soporte de modo de razonamiento extendido mediante etiquetas think.
- Orientación a uso de agentes y razonamiento multi-paso, según las etiquetas agent y harness-adapter.
- Eficiencia de tokens en cadenas de razonamiento (etiqueta token-efficiency).
- Integración con llama.cpp y LM Studio mediante pesos GGUF.
- Uso de tool calling / function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Agentes autónomos con razonamiento multi-paso: el adaptador está entrenado con RL orientado a arneses de agente, por lo que puede integrarse en pipelines donde el modelo planifica, ejecuta acciones y revisa resultados en varios turnos.
- Reducción de coste por token en producción: la etiqueta token-efficiency sugiere que el ajuste busca cadenas de razonamiento más cortas, lo que resulta adecuado para despliegues con facturación por token.
- Inferencia local con llama.cpp o LM Studio: al distribuirse en GGUF, puede ejecutarse en estaciones de trabajo sin GPU de datacenter, siempre que se disponga de memoria suficiente para el modelo base cuantizado.
- Prototipado de asistentes con modo de razonamiento: el soporte de etiquetas think permite separar el razonamiento interno de la respuesta final en aplicaciones de asistencia técnica.
- Evaluación de adaptadores LoRA sobre Qwen4: útil para investigadores que quieran comparar el efecto de un ajuste GRPO frente al modelo base en tareas de agente.
- Experimentación en entornos de investigación con licencia Apache 2.0: permite uso comercial y modificación sin restricciones adicionales, sujeto a los términos del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable, ya que el tamaño real del modelo base no está confirmado y el adaptador LoRA requiere cargar el modelo base completo.
- GPU recomendadas: no disponible; dependerá del tamaño y cuantización del modelo base Qwen4-35B-A3B.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de ~35B en GGUF cuantizado a 4 bits podría requerir del orden de 20 GB o más de memoria, lo que excluiría a muchas GPU de consumo, pero este dato no está verificado.
- Opciones de despliegue: llama.cpp y LM Studio (según las etiquetas); vLLM y TGI no están confirmados para este adaptador GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de información suficiente sobre modelos comparables de la misma familia o categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Incoherencia de datos: el número de parámetros reportado en safetensors (6.881.280) no concuerda con el nombre del modelo (35B-A3B), lo que impide validar el tamaño real.
- Repositorio sin tracción: 0 descargas y 0 likes, sin evidencia de validación por parte de la comunidad.
- Tamaño del repo de 0.0 GB, lo que puede indicar que los pesos no están efectivamente alojados o que la información está incompleta.
- No se especifican idiomas soportados, lo que limita la evaluación de su comportamiento en castellano.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia Apache 2.0 para el adaptador, pero el uso está sujeto a la licencia y términos del modelo base Qwen/Qwen4-35B-A3B.
- Al ser un adaptador LoRA en GGUF, requiere el modelo base compatible para su funcionamiento; no es un modelo autónomo.
- No hay información sobre el dataset de entrenamiento ni sobre posibles sesgos introducidos por el RL.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Qwen4-35B-A3B-hermes-adapted-xhigh-LoRA-GGUF-preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
