# vjrafah/Qwen4-35B-A3B-VAL-APEX-DeepSeek1214-LoRA

## Resumen

El modelo `vjrafah/Qwen4-35B-A3B-VAL-APEX-DeepSeek1214-LoRA` es un ajuste fino mediante LoRA publicado por el usuario vjrafah sobre el modelo base `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF`, una variante "abliterated" (sin mecanismos de rechazo) de la familia Qwen4 con arquitectura Mixture of Experts (MoE) de 35B parámetros totales y 3B parámetros activos por token, según se deduce de la nomenclatura A3B. El modelo se ha entrenado con la librería Unsloth y TRL, y se distribuye en formato safetensors compatible con transformers y text-generation-inference.

El repositorio ocupa 3,7 GB, lo que sugiere que contiene únicamente los adaptadores LoRA o un conjunto parcial de pesos en lugar de los 35B parámetros completos en precisión alta. La model card es mínima: no incluye detalles sobre el dataset de entrenamiento, hiperparámetros, benchmarks ni instrucciones de uso. El modelo está etiquetado únicamente para inglés y bajo licencia Apache 2.0.

Su relevancia es limitada: se trata de un experimento comunitario con 0 descargas y 0 likes en el momento de la consulta, sin documentación técnica sustancial. Debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, familia Qwen4 (inferida por nomenclatura A3B) |
| Parametros totales | 35B (según nomenclatura del nombre) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo base referencia GGUF UD, pero este repo está en safetensors) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repo | 3,7 GB |
| Modelo base | SC117/Qwen4-35B-A3B-abliterated-UD-GGUF |
| Metodo de ajuste | LoRA (Unsloth + TRL) |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF`, una variante MoE de la familia Qwen4 con 35B parámetros totales y 3B activos por token. La denominación "abliterated" indica que se ha aplicado una técnica de ablación de direcciones de rechazo para eliminar los mecanismos de seguridad del modelo original, algo habitual en la comunidad open source pero con implicaciones éticas y de seguridad importantes.

El ajuste se realizó con Unsloth (que según la model card acelera el entrenamiento 2x) y TRL, mediante LoRA. No se especifica el dataset, el número de tokens de entrenamiento, si hubo RLHF/DPO, ni la composición de los datos. Tampoco se documenta ninguna innovación técnica específica más allá del uso de Unsloth. El nombre del repositorio sugiere un ajuste orientado a "VAL-APEX-DeepSeek1214", pero no hay información que aclare a qué se refiere.

## Capacidades

- Generación de texto en inglés (único idioma declarado).
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4, aunque no documentadas en la model card.
- Capacidad MoE con 3B parámetros activos, lo que en teoría permite inferencia más rápida que un modelo denso de 35B.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Modo "thinking" o etiquetas think: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Experimentación en investigación sobre ajuste fino con LoRA: el modelo sirve como ejemplo reproducible de un pipeline Unsloth + TRL sobre un MoE de 35B, útil para estudiar cómo se comportan los adaptadores LoRA en arquitecturas MoE.
- Evaluación de modelos "abliterated": investigadores interesados en medir el impacto de la ablación de rechazos sobre calidad y seguridad pueden usar este modelo como caso de estudio, siempre con las advertencias éticas correspondientes.
- Generación de texto en inglés en entornos de laboratorio: para tareas de generación creativa o brainstorming sin requisitos de producción, aprovechando los 3B parámetros activos para una inferencia más ligera que un denso de 35B.
- Prototipado de asistentes conversacionales en inglés: como base para pruebas internas de chatbots, aunque sin garantías de calidad ni de contexto largo al no estar documentado.
- Fine-tuning posterior: al ser un adaptador LoRA sobre un base MoE, puede servir como punto de partida para experimentos adicionales de ajuste en la comunidad.
- Benchmarking comparativo de variantes Qwen4: útil para comparar el efecto de distintas recetas de ajuste (LoRA vs full fine-tuning, abliterated vs original) en la misma familia de modelos.

No se recomienda su uso en producción sin una evaluación exhaustiva previa, dado que no hay benchmarks publicados, no hay documentación de entrenamiento y el modelo tiene 0 descargas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia teórica para un MoE de 35B totales y 3B activos en safetensors, la inferencia en fp16 requeriría aproximadamente 70 GB de VRAM (todos los parámetros deben residir en memoria aunque solo se activen 3B por token), lo que excede GPUs consumer. En cuantización 4-bit podría reducirse a unos 18-20 GB, pero este repo está en safetensors, no en GGUF cuantizado.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para fp16. Para cuantización 4-bit, una RTX 4090 (24 GB) podría ser suficiente si se convierte a GGUF/AWQ, aunque no está documentado.
- Cabe en consumer GPU: no de forma directa en safetensors fp16; potencialmente sí tras cuantización a 4-bit en RTX 4090 o similar.
- Opciones de despliegue: transformers (soporte declarado), text-generation-inference (tag `text-generation-inference`), y potencialmente vLLM o llama.cpp tras conversión a GGUF. No hay instrucciones documentadas.
- Latencia y throughput estimados: no disponible. La arquitectura MoE con 3B activos sugiere mayor throughput que un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| vjrafah/Qwen4-35B-A3B-VAL-APEX-DeepSeek1214-LoRA | 35B totales / 3B activos (MoE) | no disponible | apache-2.0 | HF, 0 descargas | Ajuste LoRA comunitario, sin benchmarks |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (modelo base) | 35B totales / 3B activos (MoE) | no disponible | no disponible | HF | Base "abliterated" en GGUF UD |
| Modelos Qwen4 oficiales (familia) | variable | no disponible | no disponible | HF | Referencia de la familia; el ajuste comunitario deriva de ellos |

No se dispone de datos suficientes para una comparativa cuantitativa rigurosa con alternativas concretas; la información proporcionada no incluye benchmarks ni especificaciones detalladas de los modelos comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero heredados del modelo base y del dataset de ajuste (desconocido).
- Riesgo de alucinación: no evaluado; sin benchmarks ni pruebas publicadas.
- Limitaciones de contexto o idioma: solo inglés declarado; longitud de contexto no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es "abliterated", lo que puede implicar riesgos de seguridad y responsabilidad legal en aplicaciones sensibles.
- La naturaleza "abliterated" elimina mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino o inapropiado; no es apto para aplicaciones orientadas al público sin filtros adicionales.
- Modelo con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de calidad.
- Model card mínima: sin dataset, hiperparámetros, evaluación ni instrucciones de uso.
- El tamaño del repo (3,7 GB) sugiere que podría contener solo adaptadores LoRA o pesos parciales; verificar antes de asumir que es un modelo completo listo para inferencia.
- No hay información sobre el pipeline ni sobre compatibilidad verificada con herramientas de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/vjrafah/Qwen4-35B-A3B-VAL-APEX-DeepSeek1214-LoRA
- Modelo base: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (librería): no se proporciona enlace en la información disponible.
